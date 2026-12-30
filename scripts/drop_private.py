"""Takes the private chargers out of everything this repo publishes.

A charger OSM maps with `access=private` (a company's car park, a condominium)
is no use to a driver, even when the operator publishes it on the NAP. This runs
right after nap_etl.py and rewrites the inputs of every later step, so the
model, the pages, the statistics and the error lists never see one:

  data/nap_static_sites.csv, data/nap_static_points.csv,
  data/nap_dynamic_status.csv, data/nap_dynamic_pricing.csv   without those sites
  data/umap_cache/todos.json                             their elements lose their tags

A NAP site is private when that is the `access` the model would give it
(osm_tags.osm_by_code: the commonest value of its elements). `customers` stays:
those are open to the customers of the place, and Postos PT shows them.

It writes data/private_sites.json, `{sites: [{id, code}], ids: [...], codes: [...]}`.
`ids` (the NAP ids and the `OSM-n123` ones) is the model's `private`: a reader that
had one of them can tell "it is private" from "it left the NAP". `codes` (the model's
`privateCodes`) are their codes, plus those of the private chargers on OSM that the
NAP no longer has: the archive still does (private_sites.py).

Without the OSM dump nobody knows what is private, so it fails, and the run
publishes nothing.

Usage: python scripts/drop_private.py   (after concelho_check.py)
"""
import json
import math
import os
import sys
from collections import Counter

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concelho_check import code_guard, pip  # noqa: E402
from osm_planned import LIFE, element, same_network  # noqa: E402
from osm_tags import OSM_LIFECYCLE, OSM_MAX_KM, evse_key, evse_sites, km, osm_by_code  # noqa: E402

CSVS = ('data/nap_static_sites.csv', 'data/nap_static_points.csv',
        'data/nap_dynamic_status.csv', 'data/nap_dynamic_pricing.csv')
OUT = 'data/private_sites.json'
KEPT = 'private_tags'     # where a private element's tags go, so a second run still finds them
MARK = 'privateDropped'   # on the dump, once done: osm_umap.py then never downloads it over this
MIN_CODE = 6              # characters of a ref: under this it is a number, not a code
MIN_MATCHED = 0.5         # of the NAP sites, with OSM tags: under this the dump is broken

PREFIXES = ('', *(f'{p}:' for p in dict.fromkeys((*OSM_LIFECYCLE, *(k for k, _ in LIFE)))))


def is_charger(tags):
    return any(tags.get(f'{p}amenity') == 'charging_station' or tags.get(f'{p}man_made') == 'charge_point'
               for p in PREFIXES)


def restore(els):
    """The dump as it was before an earlier run of this script."""
    for e in els:
        if KEPT in e:
            e['tags'] = e.pop(KEPT)


def refs_of(tags):
    return [r.strip() for r in str(tags.get('ref', '')).split(';') if r.strip()]


def keys_of(tags):
    return [k for k in map(evse_key, str(tags.get('ref:EU:EVSE', '')).split(';')) if k]


def place(e, xy):
    """(lat, lon) of an element, the middle of a way; None without coordinates."""
    pts = [(e['lat'], e['lon'])] if 'lat' in e else [xy[n] for n in e.get('nodes', []) if n in xy]
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None


def left_nap(els, xy, known):
    """The private codes on OSM that the NAP does not have (any more), and where:
    {code: [(lat, lon)]} of the chargers that say so. Private is what most of the
    chargers with the code and an `access` say, as in the model; one without
    `access` says nothing against it. A short ref is the number of the bay or of the
    post, not a code."""
    says, at = {}, {}
    for e in els:
        t = e.get('tags') or {}
        if not t.get('access') or not is_charger(t):
            continue
        for r in refs_of(t):
            if r in known or len(r) < MIN_CODE:
                continue
            says.setdefault(r, Counter())[t['access']] += 1
            if t['access'] == 'private' and place(e, xy):
                at.setdefault(r, []).append(place(e, xy))
    return {r: at.get(r, []) for r, n in says.items() if n['private'] > max((c for a, c in n.items() if a != 'private'), default=0)}


def matcher(by_code, xy, far_ok=None):
    """matches(code, element): whether osm_by_code gives this element to that site,
    by where it is. A code with no site of its own there (on two of them) counts."""
    def matches(code, e):
        site = by_code.get(code)
        if not site:
            return True
        at = place(e, xy)
        if not at:
            return False
        lat, lon = at
        return km(lat, lon, site['lat'], site['lon']) <= OSM_MAX_KM or bool(far_ok and far_ok(code, lat, lon))
    return matches


def children(els, xy, known, evse_known):
    """The charge points of the private station areas that say nothing of their own: on
    the outline of the area or inside it, of the same network, without `access` and
    without a code or socket of the NAP. Being near is not enough."""
    areas = []
    for e in els:
        t = e.get('tags') or {}
        if e['type'] == 'way' and t.get('access') == 'private' and is_charger(t):
            ring = [(xy[n][1], xy[n][0]) for n in e.get('nodes', []) if n in xy]
            if ring:
                areas.append((e, set(e['nodes']), ring))
    out = []
    for e in els if areas else []:
        t = e.get('tags') or {}
        if e['type'] != 'node' or 'lat' not in e or t.get('access') or not is_charger(t):
            continue
        if any(t.get(f'{p}amenity') == 'charging_station' for p in PREFIXES):
            continue
        if any(r in known for r in refs_of(t)) or any(k in evse_known for k in keys_of(t)):
            continue
        if any((e['id'] in nodes or pip(e['lon'], e['lat'], ring)) and same_network(a['tags'], t)
               for a, nodes, ring in areas):
            out.append(e)
    return out


def drop_elements(els, codes, evses, known, matches=lambda code, e: True):
    """Takes the tags off the private chargers in `els`: the ones that say so, the
    charge points of a private area (children), and the ones that are only of private
    sites (`codes`; by `evses`, socket -> code of every NAP site, only when the `ref`
    is no NAP code, `known`). Only the sites an element really is of count (`matches`):
    a wrong `ref` far away does not hide it. One without `access` whose codes are all
    private and not in the NAP (left_nap) goes too, beside the one that says so.
    Without tags no step reads them; the nodes stay, they draw the ways. Returns the
    ids of the ones that are private by OSM alone, and those codes."""
    xy = {e['id']: (e['lat'], e['lon']) for e in els if e['type'] == 'node' and 'lat' in e}
    kids = {id(e) for e in children(els, xy, known, evses)}
    left = left_nap(els, xy, known)
    ids = []

    def beside(e, t):
        refs = [r for r in refs_of(t) if len(r) >= MIN_CODE]
        at = place(e, xy)
        return bool(refs and at and not t.get('access')) and all(
            any(km(*at, *p) <= OSM_MAX_KM for p in left.get(r, ())) for r in refs)
    for e in els:
        t = e.get('tags') or {}
        if not is_charger(t):
            continue
        private = t.get('access') == 'private' or id(e) in kids or beside(e, t)
        if private and e['type'] in ('node', 'way'):
            ids.append(f"OSM-{element(e)[0]}{e['id']}")
        nap = [r for r in refs_of(t) if r in known]
        # A socket the NAP does not have says nothing, as in the model.
        of = nap or [evses[k] for k in keys_of(t) if k in evses]
        of = [c for c in of if matches(c, e)]
        if private or (of and all(c in codes for c in of)):
            e[KEPT] = e.pop('tags')
    return ids, set(left)


def save_json(path, data):
    was = os.stat(path) if os.path.exists(path) else None
    with open(path + '.tmp', 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(',', ':'))
    if was:   # the dump's age is when it was downloaded (osm_umap.load_dump), not this
        os.utime(path + '.tmp', (was.st_atime, was.st_mtime))
    os.replace(path + '.tmp', path)


def main(root='.', load_dump=None):
    if load_dump is None:
        from osm_umap import load_dump
    dump_path = f'{root}/data/umap_cache/todos.json'
    sites = pd.read_csv(f'{root}/data/nap_static_sites.csv', dtype=str)
    points = pd.read_csv(f'{root}/data/nap_static_points.csv', dtype=str)
    dump = load_dump()
    restore(dump['elements'])
    save_json(dump_path, dump)

    # A code on two sites is nobody's, as in the model, which leaves out first the
    # sites without coordinates.
    by_code = {}
    for r in sites.dropna(subset=['external_id']).itertuples():
        try:
            lat, lon = float(r.latitude), float(r.longitude)
        except (TypeError, ValueError):
            continue
        if math.isfinite(lat) and math.isfinite(lon):
            by_code[r.external_id] = None if r.external_id in by_code else {'id': r.site_id, 'lat': lat, 'lon': lon}
    by_code = {c: s for c, s in by_code.items() if s}
    evse_of = evse_sites(zip(points.point_external_id, points.site_external_id))
    far_ok = code_guard(by_code, f'{root}/data/concelho_check.csv')
    osm = osm_by_code(by_code, dump_path, evse_of, far_ok=far_ok)
    if len(osm) < MIN_MATCHED * len(by_code):
        print(f'FAIL: só {len(osm)} de {len(by_code)} locais do NAP com dados do OSM: '
              'não se sabe quais são privados', file=sys.stderr)
        return 1
    codes = {c for c, o in osm.items() if o.get('access') == 'private'}
    gone = {by_code[c]['id'] for c in codes}

    # `known` has the codes on two sites too: a charger that is also of one of them stays.
    xy = {e['id']: (e['lat'], e['lon']) for e in dump['elements'] if e['type'] == 'node' and 'lat' in e}
    osm_ids, left = drop_elements(dump['elements'], codes, evse_of, set(sites.external_id.dropna()),
                                  matcher(by_code, xy, far_ok))
    dump[MARK] = True
    save_json(dump_path, dump)
    for name in CSVS:
        df = pd.read_csv(f'{root}/{name}', dtype=str, keep_default_na=False)
        df[~df.site_id.isin(gone)].to_csv(f'{root}/{name}.tmp', index=False)
        os.replace(f'{root}/{name}.tmp', f'{root}/{name}')
    save_json(f'{root}/{OUT}', {'sites': [{'id': by_code[c]['id'], 'code': c} for c in sorted(codes)],
                                'ids': sorted(gone) + sorted(osm_ids), 'codes': sorted(codes | left)})
    print(f'{len(gone)} locais do NAP de acesso privado fora de tudo, {len(osm_ids)} elementos privados no OSM')
    return 0


def private(data='data'):
    """What main() wrote, from the data folder. Raises without it: a step after it must not run alone."""
    with open(f'{data}/{os.path.basename(OUT)}', encoding='utf-8') as fh:
        return json.load(fh)


if __name__ == '__main__':
    sys.exit(main())
