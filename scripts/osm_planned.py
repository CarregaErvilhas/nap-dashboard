"""Charging sites that OpenStreetMap says are planned or under construction.

Reads the same Overpass dump as osm_umap.py (data/umap_cache/todos.json) and writes
data/osm_planned.csv, one row per site, which build_dashboard.py adds to the site list
with `lc` = 'construction' | 'planned' (the Procurar page hides them by default).

Three ways OSM says "not open yet", all handled here:
  1. the whole site is tagged: construction:amenity / planned:amenity / proposed:amenity
     = charging_station (node or way);
  2. the site is mapped as amenity=charging_station but every stall inside it is
     construction:man_made=charge_point (Tesla Superchargers are mapped like this: the
     site polygon is complete, the stalls are the part under construction);
  3. loose construction:man_made / planned:man_made stalls with no site around them:
     grouped within 40 m into one site.
A site one of whose codes is already in the NAP is dropped: the lifecycle tag is
stale, the charger exists. A NAP site within 30 m does not drop it: it is noted in
`nap` (the NAP site id) and `nap_m`, because a new fast charger beside an old AC one
is common. Procurar leaves those out, as it always did; olh'o'posto decides.

It also writes data/osm_operating.csv: the sites OSM maps as open and in service
(in_service_units: access=yes|customers, motorcar=yes; a way only with a charge_point
in service inside), minus those whose code the NAP has, with `access`. The network
model drops the ones the NAP is matched to by OSM element and publishes the rest as
`operating`: chargers that work but that the NAP never published or dropped.
Every row carries `stalls`, the charge_point elements of the site, because the NAP
is often matched to a stall rather than to the site.

Each site's `codes` are the NAP codes the community wrote on it, in `ref` and in the
name: mappers often put the future code only in the name ("ALM-00114/155"). That is
how ?posto=ALM-00114 finds a site that is not in the NAP yet, and how olh'o'posto
merges it into the NAP site when it arrives. The network model publishes them
(`planned` in ohmigo_dataset.py).

    venv/bin/python scripts/osm_planned.py
"""
import json
import os
import re
import sys

import numpy as np
import pandas as pd
from md_safe import md_code
from feed_safe import load_json

DUMP = 'data/umap_cache/todos.json'
OUT = 'data/osm_planned.csv'
OUT_OPERATING = 'data/osm_operating.csv'
FINDINGS_OPERATING = 'data/osm_operating_findings.md'
OPEN_ACCESS = ('yes', 'customers')
SITE_PAD = 0.0002      # ~20 m around a site polygon
CLUSTER_M = 40
NAP_M = 30
CODE_RE = re.compile(r'^(?:MOBI-)?[A-Z]{3}-\d{4,5}$')
# A NAP code anywhere in a text, with what mappers append to it: "/86" (another
# code, replacing the last digits: SXL-00085/86) and "…39" or "...39" (a range,
# inclusive: MLD-00036…39).
CODE_IN_TEXT = re.compile(r'(?<![A-Za-z0-9])(?:MOBI-)?([A-Z]{3})-(\d{4,5})((?:\s*(?:/|…|\.{2,3})\s*\d{1,5})*)(?![\d])')
CODE_TAIL = re.compile(r'(/|…|\.{2,3})\s*(\d{1,5})')
MAX_RANGE = 20   # a longer range is a typo or a whole street: keep only its first code
LIFE = (('construction', 'construction'), ('planned', 'planned'), ('proposed', 'planned'))
# The network model's connector names (ohmigo_dataset.CONNECTOR).
SOCKETS = {'type2_combo': 'CCS', 'type2': 'T2', 'type2_cable': 'T2',
           'chademo': 'CHADEMO', 'tesla_supercharger': 'CCS', 'mcs': 'MCS'}


def codes_of(*texts):
    """The NAP codes in `texts` (ref values, names), in order, without MOBI-.

    'ALM-00114/155' -> ALM-00114, ALM-00155; 'GDM-00074/75/76' -> three codes;
    'MLD-00036…39' -> 36 to 39. A ref like 'A;B' is two texts' worth of codes.
    """
    out = []
    for text in texts:
        for m in CODE_IN_TEXT.finditer(str(text or '')):
            pre, base, tail = m.group(1), m.group(2), m.group(3)
            found = [base]
            for sep, num in CODE_TAIL.findall(tail):
                if len(num) > len(base):
                    break
                nxt = base[:len(base) - len(num)] + num
                if sep == '/':
                    found.append(nxt)
                    continue
                start, end = int(found[-1]), int(nxt)
                if end > start and end - start + 1 <= MAX_RANGE:
                    found += [str(n).zfill(len(base)) for n in range(start + 1, end + 1)]
            for d in found:
                c = f'{pre}-{d}'
                if c not in out:
                    out.append(c)
    return out


def life_of(tags, what):
    """'construction' | 'planned' | None for tags like construction:<what>=..."""
    for prefix, st in LIFE:
        k = f'{prefix}:{what}'
        if k in tags and tags[k] not in ('no', ''):
            return st
    return None


def region(lon, lat):
    if -32 < lon < -24 and 36.5 < lat < 40:
        return 'azores'
    if -17.5 < lon < -16 and 32 < lat < 33.5:
        return 'madeira'
    return 'mainland' if -9.8 < lon < -5.5 and 36.5 < lat < 42.5 else 'OUTSIDE'


def dist_m(lat1, lon1, lat2, lon2):
    p1, p2 = np.radians(lat1), np.radians(lat2)
    a = (np.sin((p2 - p1) / 2) ** 2
         + np.cos(p1) * np.cos(p2) * np.sin(np.radians(lon2 - lon1) / 2) ** 2)
    return 12742000 * np.arcsin(np.sqrt(a))


def kw_of(tags):
    """Biggest per-socket output; charging_station:output only as a fallback, and
    never above 1000 kW (mappers sometimes put the whole site's total there)."""
    def num(v):
        m = re.search(r'\d+(?:[.,]\d+)?', str(v))
        return float(m.group().replace(',', '.')) if m else 0.0
    sock = [num(v) for k, v in tags.items() if re.match(r'^socket:[a-z0-9_]+:output$', k)]
    if sock:
        return max(sock)
    v = num(tags.get('charging_station:output', ''))
    return v if v <= 1000 else 0.0


def conns_of(tags):
    out = set()
    for k in tags:
        m = re.match(r'^socket:([a-z0-9_]+)$', k)
        if m and m.group(1) in SOCKETS and tags[k] not in ('no', '0'):
            out.add(SOCKETS[m.group(1)])
    return out


def load():
    els = load_json(DUMP)['elements']
    nodes = {e['id']: (e['lat'], e['lon']) for e in els if e['type'] == 'node' and 'lat' in e}
    items = []
    for e in els:
        tags = e.get('tags') or {}
        if e['type'] == 'node':
            if 'lat' not in e:
                continue
            lat, lon = e['lat'], e['lon']
            box = (lat, lon, lat, lon)
        elif e['type'] == 'way':
            pts = [nodes[n] for n in e.get('nodes', []) if n in nodes]
            if not pts:
                continue
            la, lo = [p[0] for p in pts], [p[1] for p in pts]
            lat, lon = sum(la) / len(la), sum(lo) / len(lo)
            box = (min(la), min(lo), max(la), max(lo))
        else:
            continue
        items.append({'type': e['type'], 'id': e['id'], 'lat': lat, 'lon': lon, 'box': box, 'tags': tags})
    return items


def inside(box, it, pad=SITE_PAD):
    return box[0] - pad <= it['lat'] <= box[2] + pad and box[1] - pad <= it['lon'] <= box[3] + pad


def key(i):
    return (i['type'], i['id'])


def element(i):
    return f"{i['type']}/{i['id']}"


def capacity(tags):
    try:
        return int(tags.get('capacity', ''))
    except ValueError:
        return 0


def unit(src, st, stalls, npts):
    """A site: its element, life cycle and stalls (tags for kW and plugs, elements
    for the reader's merge: the NAP often matches a stall, not the site)."""
    return {'src': src, 'st': st, 'npts': npts,
            'stalls': [s['tags'] for s in stalls], 'els': [element(s) for s in stalls]}


def in_service_units(items, used):
    """Sites OSM maps as open and in service, whether or not the NAP has them.

    The rule the OSM community uses (Postos de Carregamento): an
    amenity=charging_station with access=yes (public) or access=customers
    (hotels, shops, Tesla Destination) and motorcar=yes. A node is in service as
    it is; a way only with at least one man_made=charge_point in service inside
    it, because an area alone may be only the parking spaces. Elements already in
    a planned or construction site (`used`) are left out. A way needs a stall
    inside its box; its stalls are those, plus the ones up to 20 m out that
    share an operator, brand or network value with it (same_network, shared).
    Charge_points already in a construction site are left out too. A node's stalls are the
    charge_point nodes within 40 m of the same network (same_network): the NAP
    may be matched to one of them.
    """
    # A charge_point already in a site under construction is that site's.
    stalls_o = [i for i in items if i['tags'].get('man_made') == 'charge_point' and key(i) not in used]
    # Arrays, not a loop over every stall per site: thousands of each.
    la = np.array([s['lat'] for s in stalls_o])
    lo = np.array([s['lon'] for s in stalls_o])
    out = []
    for p in items:
        t = p['tags']
        if t.get('amenity') != 'charging_station' or key(p) in used:
            continue
        if t.get('access') not in OPEN_ACCESS or t.get('motorcar') != 'yes':
            continue
        if p['type'] == 'node':
            near = np.flatnonzero(dist_m(p['lat'], p['lon'], la, lo) <= CLUSTER_M) if len(la) else []
            inc = [stalls_o[k] for k in near if same_network(t, stalls_o[k]['tags'])]
        else:
            # Inside the way's box; up to 20 m out only of the same network
            # (mappers put a post on the pavement edge, beside another chain's).
            b = p['box']
            box = lambda pad: ((la >= b[0] - pad) & (la <= b[2] + pad) & (lo >= b[1] - pad) & (lo <= b[3] + pad))
            strict, padded = (box(0), box(SITE_PAD)) if len(la) else ([], [])
            inc = [stalls_o[k] for k in np.flatnonzero(padded)
                   if strict[k] or same_network(t, stalls_o[k]['tags'], shared=True)]
            if not any(strict):
                continue
        out.append(unit(p, 'operating', inc, max(capacity(t), len(inc), 1)))
    return out


def same_network(a, b, shared=False):
    """Whether two elements may be the same charger's: one operator, brand or
    network value in common, or (unless `shared`) none of the three on one of
    them. A Prio node 30 m from a Continente's charge_points is another charger."""
    va = {a[k].strip().lower() for k in ('operator', 'brand', 'network') if a.get(k)}
    vb = {b[k].strip().lower() for k in ('operator', 'brand', 'network') if b.get(k)}
    return bool(va & vb) or (not shared and (not va or not vb))


def not_in_nap(rows, sites):
    """`rows` (model entries, {osm: {element, stalls}}) minus those a NAP site in
    `sites` is matched to: the site's own element or one of its stalls."""
    taken = {(s.get('osm') or {}).get('element') for s in sites} - {None}
    return [r for r in rows
            if r['osm']['element'] not in taken and not taken.intersection(r['osm'].get('stalls', []))]


def _refs(tags, *keys):
    """The codes of `keys` as written (Continente's 0001PL0003), and the MOBI.E ones expanded.

    MOBI- is part of the code: MOBI-ALM-00018 and ALM-00018 are different sites."""
    raw = [r.strip() for k in keys for r in str(tags.get(k) or '').split(';') if r.strip()]
    pre = 'MOBI-'
    more = [pre + c.removeprefix(pre) if r.startswith(pre) else c for r in raw for c in codes_of(r)]
    return list(dict.fromkeys(raw + more))


def removed_elements(items):
    """The chargers OSM says were taken away (`removed:`), with the codes they had.

    An element that also has a charger in any other state is not one: a charger was
    put there again. Nor is one whose codes are all on another node now: it was drawn
    anew, not taken away. An area does not count: its `ref` lists every code of the
    place, and keeps those of chargers long gone."""
    kinds = (('amenity', 'charging_station'), ('man_made', 'charge_point'))
    states = ('', 'disused:', 'construction:', 'planned:', 'proposed:')
    gone, still = [], set()
    for i in items:
        t = i['tags']
        if any(t.get(p + k) == v for p in states for k, v in kinds):
            if i['type'] == 'node':
                still.update(_refs(t, 'ref'))
        elif any(t.get('removed:' + k) == v for k, v in kinds):
            gone.append(i)
    out = []
    for i in gone:
        had = _refs(i['tags'], 'ref', 'old_ref', 'removed:ref')
        codes = [c for c in had if c not in still]
        if had and not codes:
            continue
        out.append({'osm': {'element': element(i)}, 'codes': codes, 'lat': round(i['lat'], 6), 'lon': round(i['lon'], 6)})
    return out


def operating_findings_md(rows, path=FINDINGS_OPERATING):
    """O item 16 do errors.md: os postos que o OSM dá como ao serviço e o NAP não
    publica (`rows`, o `operating` do modelo). Os que têm código MOBI.E saíram do
    NAP ou nunca lá entraram; os públicos sem código são, quase todos, redes fora
    do MOBI.E. Os só para clientes (hotéis, Tesla Destination) ficam só contados."""
    coded = sorted((r for r in rows if r['codes']), key=lambda r: r['codes'][0])
    public = sorted((r for r in rows if not r['codes'] and r.get('access') == 'yes'),
                    key=lambda r: (r.get('operator') or '', r['id']))
    # A MOBI.E code the NAP dropped matters whatever the access: those are all in 16a.
    customers = sum(1 for r in rows if not r['codes'] and r.get('access') == 'customers')
    # OSM text is the community's: no Markdown or HTML of its own in our report.
    cell = lambda v: re.sub(r'([\\`*_\[\]<>#])', r'\\\1', ' '.join(str(v or '—').split())).replace('|', '/')
    lines = ['## 16. Postos ao serviço no OSM que o NAP não publica', '',
             'Postos que o OpenStreetMap mapeia como abertos e ao serviço (`amenity=charging_station` com '
             '`access=yes` ou `customers` e `motorcar=yes`; uma área só com um `man_made=charge_point` ao '
             'serviço lá dentro) e que nenhum local do NAP tem, nem pelo código nem pelo elemento OSM. '
             f'Mais {customers} só para clientes e sem código (hotéis, Tesla Destination), que aqui só se contam.', '']
    lines += [f'### 16a. Com código MOBI.E que o NAP não publica ({len(coded)})', '',
              'Saíram do NAP ou nunca lá entraram; ou o código no OSM está errado.', '']
    if coded:
        lines += ['| código | elemento OSM | operador | acesso |', '|---|---|---|---|']
        lines += [f'| {", ".join(f"`{md_code(c)}`" for c in r["codes"])} | `{md_code(r["osm"]["element"])}` | {cell(r.get("operator"))} '
                  f'| {cell(r.get("access"))} |' for r in coded]
        lines.append('')
    lines += [f'### 16b. Públicos, sem código ({len(public)})', '']
    if public:
        lines += ['| elemento OSM | nome | operador | concelho |', '|---|---|---|---|']
        lines += [f'| `{md_code(r["osm"]["element"])}` | {cell(r.get("name"))} | {cell(r.get("operator"))} | {cell(r.get("city"))} |'
                  for r in public]
        lines.append('')
    with open(path + '.tmp', 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))
    os.replace(path + '.tmp', path)


def main():
    if not os.path.exists(DUMP):
        print(f'{DUMP} em falta (corre scripts/osm_umap.py primeiro): sem planeados.', file=sys.stderr)
        # Nothing from an earlier run either: the model then leaves the keys
        # out, and errors.md item 16, instead of publishing stale rows.
        for path in (OUT, OUT_OPERATING, FINDINGS_OPERATING):
            if os.path.exists(path):
                os.remove(path)
        return 0
    items = load()
    stalls_c = [i for i in items if life_of(i['tags'], 'man_made')]
    stalls_o = [i for i in items if i['tags'].get('man_made') == 'charge_point']
    used = set()
    units = []   # unit(): {src, st, npts, stalls (tags), els (elements)}

    # 2. complete site polygon whose stalls are all under construction
    for p in items:
        if p['tags'].get('amenity') != 'charging_station':
            continue
        inc = [s for s in stalls_c if key(s) not in used and inside(p['box'], s)]
        if not inc or any(inside(p['box'], s) for s in stalls_o):
            continue
        st = 'planned' if all(life_of(s['tags'], 'man_made') == 'planned' for s in inc) else 'construction'
        used.update(key(s) for s in inc)
        used.add(key(p))
        units.append(unit(p, st, inc, len(inc)))

    # 1. whole site tagged as not built yet
    for i in items:
        st = life_of(i['tags'], 'amenity')
        if not st or key(i) in used:
            continue
        used.add(key(i))
        near = [s for s in stalls_c if key(s) not in used and dist_m(i['lat'], i['lon'], s['lat'], s['lon']) <= CLUSTER_M]
        used.update(key(s) for s in near)
        units.append(unit(i, st, near, max(capacity(i['tags']), len(near), 1)))

    # 3. loose stalls, grouped
    loose = [s for s in stalls_c if key(s) not in used]
    for s in loose:
        if key(s) in used:
            continue
        grp = [o for o in loose if key(o) not in used
               and dist_m(s['lat'], s['lon'], o['lat'], o['lon']) <= CLUSTER_M]
        used.update(key(o) for o in grp)
        st = 'planned' if all(life_of(o['tags'], 'man_made') == 'planned' for o in grp) else 'construction'
        units.append(unit(s, st, grp, len(grp)))

    operating = in_service_units(items, used)

    sites = pd.read_csv('data/nap_static_sites.csv', dtype=str)
    os.makedirs('data', exist_ok=True)
    df, skipped = to_rows(units, sites)
    # Whole files or none: a run cut half way must not leave an empty CSV that
    # the model would read as "no sites".
    df.to_csv(OUT + '.tmp', index=False)
    os.replace(OUT + '.tmp', OUT)
    print(f'{OUT}: {len(df)} locais ({int((df.lc == "construction").sum()) if len(df) else 0} em construção, '
          f'{int((df.lc == "planned").sum()) if len(df) else 0} planeados, '
          f'{int((df.nap != "").sum()) if len(df) else 0} a ≤{NAP_M} m de um local do NAP); '
          f'{skipped} ignorados por o NAP já ter o código')
    # Os postos ao serviço que o OSM tem: o modelo (ohmigo_dataset.operating_sites)
    # tira os que o NAP já liga a um elemento, o que aqui ainda não se sabe.
    od, oskipped = to_rows(operating, sites, stall_codes=True)
    od.to_csv(OUT_OPERATING + '.tmp', index=False)
    os.replace(OUT_OPERATING + '.tmp', OUT_OPERATING)
    print(f'{OUT_OPERATING}: {len(od)} postos ao serviço no OSM sem código no NAP '
          f'({int((od.access == "customers").sum()) if len(od) else 0} só para clientes); '
          f'{oskipped} ignorados por o NAP já ter o código')
    return 0


def osm_address(tags):
    """Best street/place address from OSM addr:* tags, or empty string."""
    street = str(tags.get('addr:street') or '').strip() or str(tags.get('addr:place') or '').strip()
    num = str(tags.get('addr:housenumber') or '').strip()
    if street:
        return f'{street}, {num}' if num else street
    return str(tags.get('addr:suburb') or '').strip()


def to_rows(units, sites, stall_codes=False):
    """The CSV rows of `units`, minus those with a code the NAP already has, and
    how many were dropped for it. `stall_codes`: also read the codes on the
    stalls (a station in service is often coded only on its charge_points)."""
    # The NAP also has codes with MOBI- (MOBI-CHV-00002): with or without, both ways.
    ext = set(sites.external_id.dropna())
    ext |= {e[5:] for e in ext if e.startswith('MOBI-')}
    slat = pd.to_numeric(sites.latitude, errors='coerce').to_numpy()
    slon = pd.to_numeric(sites.longitude, errors='coerce').to_numpy()
    scity = sites.city.fillna('').to_numpy()
    rows, skipped = [], 0
    for u in units:
        s = u['src']
        t = s['tags']
        own = [t] + (u['stalls'] if stall_codes else [])
        refs = [x.strip() for x_t in own for k in ('ref', 'old_ref') for x in str(x_t.get(k, '')).split(';')]
        # O NAP também tem códigos com MOBI- (MOBI-CHV-00002): vale com ou sem.
        refs = [r for r in refs if CODE_RE.match(r)]
        refs += [r[5:] for r in refs if r.startswith('MOBI-')]
        name = t.get('name') or ''
        # old_ref too, expanded like ref (ALM-00114/155): to drop a site the NAP
        # has, and, for one in service, to name a code the NAP dropped.
        ref = [r for x_t in own for r in str(x_t.get('ref', '')).split(';')]
        old = [r for x_t in own for r in str(x_t.get('old_ref', '')).split(';')]
        codes = codes_of(*ref, name, *(old if stall_codes else []))
        known = codes if stall_codes else codes_of(*ref, name, *old)
        d = dist_m(s['lat'], s['lon'], slat, slon)
        d = np.where(np.isnan(d), 1e12, d)
        if any(r in ext for r in refs + known):
            skipped += 1
            continue
        near = int(d.argmin())
        close = d[near] <= NAP_M
        tags = [t] + u['stalls']
        kw = max(kw_of(x) for x in tags)
        conns = set().union(*(conns_of(x) for x in tags))
        op = t.get('operator') or t.get('brand') or t.get('network') or ''
        if not name or '?' in name or CODE_RE.match(name.strip()) or name.strip() in codes:
            name = ''
        rows.append({
            'ext': f"OSM-{s['type'][0]}{s['id']}", 'name': name, 'addr': osm_address(t), 'op': op,
            'city': scity[near] if d[near] <= 3000 else '',
            'region': region(s['lon'], s['lat']), 'lat': round(s['lat'], 6), 'lon': round(s['lon'], 6),
            'lc': u['st'], 'npts': u['npts'], 'kw': kw, 'conns': '|'.join(sorted(conns)),
            'osm': element(s), 'stalls': '|'.join(u['els']), 'codes': '|'.join(codes),
            'access': t.get('access', ''),
            'nap': sites.site_id.iloc[near] if close else '', 'nap_m': int(round(d[near])) if close else '',
        })
    df = pd.DataFrame(rows)
    df = df[df.region != 'OUTSIDE'] if len(df) else df
    return df, skipped


if __name__ == '__main__':
    sys.exit(main())
