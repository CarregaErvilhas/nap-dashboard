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

It writes data/private_sites.json, `{sites: [{id, code}], ids: [...]}`. `ids` (the
NAP ids and the `OSM-n123` ones) is the model's `private`: a reader that had one of
them can tell "it is private" from "it left the NAP".

Without the OSM dump nobody knows what is private, so it fails, and the run
publishes nothing.

Usage: python scripts/drop_private.py   (after concelho_check.py)
"""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concelho_check import code_guard  # noqa: E402
from osm_planned import LIFE, element  # noqa: E402
from osm_tags import OSM_LIFECYCLE, evse_key, evse_sites, osm_by_code  # noqa: E402

CSVS = ('data/nap_static_sites.csv', 'data/nap_static_points.csv',
        'data/nap_dynamic_status.csv', 'data/nap_dynamic_pricing.csv')
OUT = 'data/private_sites.json'
KEPT = 'private_tags'     # where a private element's tags go, so a second run still finds them
MARK = 'privateDropped'   # on the dump, once done: osm_umap.py then never downloads it over this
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


def drop_elements(els, codes, evses, known):
    """Takes the tags off the private chargers in `els`: the ones that say so, and the
    ones that are only of private sites (`codes`; by `evses` only when the `ref` is no
    NAP code, `known`). Without tags no step reads them; the nodes stay, they draw the ways.
    Returns the ids of the ones that say they are private."""
    ids = []
    for e in els:
        t = e.get('tags') or {}
        if not is_charger(t):
            continue
        private = t.get('access') == 'private'
        if private and e['type'] in ('node', 'way'):
            ids.append(f"OSM-{element(e)[0]}{e['id']}")
        refs = [r.strip() for r in str(t.get('ref', '')).split(';') if r.strip()]
        keys = [k for k in map(evse_key, str(t.get('ref:EU:EVSE', '')).split(';')) if k]
        nap = [r for r in refs if r in known]
        if private or (all(r in codes for r in nap) if nap else keys and all(k in evses for k in keys)):
            e[KEPT] = e.pop('tags')
    return ids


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

    # A code on two sites is nobody's, as in the model.
    coded = sites.dropna(subset=['external_id']).drop_duplicates('external_id', keep=False)
    by_code = {}
    for r in coded.itertuples():
        try:
            by_code[r.external_id] = {'id': r.site_id, 'lat': float(r.latitude), 'lon': float(r.longitude)}
        except (TypeError, ValueError):
            continue
    evse_of = evse_sites(zip(points.point_external_id, points.site_external_id))
    osm = osm_by_code(by_code, dump_path, evse_of, far_ok=code_guard(by_code, f'{root}/data/concelho_check.csv'))
    if len(osm) < MIN_MATCHED * len(by_code):
        print(f'FAIL: só {len(osm)} de {len(by_code)} locais do NAP com dados do OSM: '
              'não se sabe quais são privados', file=sys.stderr)
        return 1
    codes = {c for c, o in osm.items() if o.get('access') == 'private'}
    gone = {by_code[c]['id'] for c in codes}

    # `known` has the codes on two sites too: a charger that is also of one of them stays.
    osm_ids = drop_elements(dump['elements'], codes, {k for k, c in evse_of.items() if c in codes},
                            set(sites.external_id.dropna()))
    dump[MARK] = True
    save_json(dump_path, dump)
    for name in CSVS:
        df = pd.read_csv(f'{root}/{name}', dtype=str, keep_default_na=False)
        df[~df.site_id.isin(gone)].to_csv(f'{root}/{name}.tmp', index=False)
        os.replace(f'{root}/{name}.tmp', f'{root}/{name}')
    save_json(f'{root}/{OUT}', {'sites': [{'id': by_code[c]['id'], 'code': c} for c in sorted(codes)],
                                'ids': sorted(gone) + sorted(osm_ids)})
    print(f'{len(gone)} locais do NAP de acesso privado fora de tudo, {len(osm_ids)} elementos privados no OSM')
    return 0


def private(data='data'):
    """What main() wrote, from the data folder. Raises without it: a step after it must not run alone."""
    with open(f'{data}/{os.path.basename(OUT)}', encoding='utf-8') as fh:
        return json.load(fh)


if __name__ == '__main__':
    sys.exit(main())
