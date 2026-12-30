"""Locate every NAP site inside official CAOP concelho polygons and cross-check
the concelho/distrito implied by the site_id code (errors.md item 11).

Usage: python concelho_check.py

Downloads CAOP concelho boundaries (jotanmiguel/caop_GeoJSON fork, geograficas
WGS84 variants) into data/caop_cache/ on first run. Assigns each site a concelho by
point-in-polygon, derives the concelho implied by each site_id code by majority
vote over all sites sharing that code, then reports the sites whose real
concelho differs. The distance shown is the great-circle km from the code
concelho's centroid to the site's actual coordinates.

Writes:
  data/concelho_check.csv      every site + real and code-implied concelho/distrito
  data/concelhos.csv           all 308 concelhos (concelho, distrito or ilha, region)
  data/concelho_mismatches.md  errors.md fragment: 11a (wrong district) + 11b (right
                          district, wrong concelho) tables with distances
"""
import json
import os
import urllib.request

import pandas as pd
from geo import haversine_km

CAOP_DIR = 'data/caop_cache'
CAOP_FILES = [
    ('continente', 'geograficas/ContinenteConcelhos.geojson', 'Concelho', 'Distrito'),
    ('acores', 'geograficas/A%C3%A7ores/A%C3%A7oresConcelhos.geojson', 'MUNICIPIO', 'ILHA'),
    ('madeira', 'geograficas/Madeira/MadeiraConcelhos.geojson', 'Municipio', 'Ilha'),
]
BASE = 'https://raw.githubusercontent.com/jotanmiguel/caop_GeoJSON/master/'
STOP = {'A', 'À', 'DE', 'DA', 'DO', 'DAS', 'DOS', 'E', 'EM'}


def fetch_caop():
    os.makedirs(CAOP_DIR, exist_ok=True)
    # sentinel: de que origem veio esta cache. Se o BASE mudar (ex. troca de
    # mirror), a cache antiga é descartada — senão os runners reaproveitavam
    # para sempre os polígonos do mirror anterior sem ninguém notar.
    sentinel = os.path.join(CAOP_DIR, '.source')
    try:
        cached = open(sentinel, encoding='utf-8').read().strip()
    except OSError:
        cached = None
    if cached != BASE:
        for name in os.listdir(CAOP_DIR):
            if name == '.source':
                continue
            p = os.path.join(CAOP_DIR, name)
            if os.path.isfile(p):
                os.remove(p)
    with open(sentinel, 'w', encoding='utf-8') as fh:
        fh.write(BASE + '\n')
    paths = {}
    for key, rel, _nk, _dk in CAOP_FILES:
        dest = os.path.join(CAOP_DIR, os.path.basename(rel))
        if not os.path.exists(dest):
            print(f'  downloading {rel}')
            urllib.request.urlretrieve(BASE + rel, dest)
        paths[key] = dest
    return paths


def pretty(name):
    words = str(name).split()
    res = []
    for wi, w in enumerate(words):
        joined = []
        for si, s in enumerate(w.split('-')):
            t = s.title()
            if not (wi == 0 and si == 0) and t.upper() in STOP:
                t = t.lower()
            joined.append(t)
        res.append('-'.join(joined))
    return ' '.join(res)


def pip(lon, lat, ring):
    inside = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def centroid(ring):
    a = cx = cy = 0.0
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        cross = xj * yi - xi * yj
        a += cross
        cx += (xj + xi) * cross
        cy += (yj + yi) * cross
        j = i
    if abs(a) < 1e-12:
        return None
    a /= 2.0
    return (cx / (6.0 * a), cy / (6.0 * a))


def muncode(site_id):
    p = site_id.split('-')
    if len(p) >= 3:
        return p[2] if p[1] == 'MOBI' else p[1]
    return site_id


def region(lon, lat):
    try:
        lon, lat = float(lon), float(lat)
    except (TypeError, ValueError):
        return None
    if -9.8 < lon < -5.5 and 36.5 < lat < 42.5:
        return 'mainland'
    if -32 < lon < -24 and 36.5 < lat < 40:
        return 'azores'
    if -17.5 < lon < -16 and 32 < lat < 33.5:
        return 'madeira'
    return None


# CAOP file key -> the region names the rest of the pipeline uses (nap_etl/ohmigo: 'azores').
CAOP_REGION = {'continente': 'mainland', 'acores': 'azores', 'madeira': 'madeira'}
# Portugal has 308 concelhos (278 mainland, 19 Azores, 11 Madeira): anything else
# means the CAOP mirror changed its layout and every per-concelho count is off.
N_CONCELHOS = {'mainland': 278, 'azores': 19, 'madeira': 11}


def load_concelhos():
    """CAOP concelhos as [((name, distrito_or_ilha), region, outer, holes)], names
    through pretty() so they match conc_real in data/concelho_check.csv. Each ring
    carries its bounding box: (minx, miny, maxx, maxy, ring)."""
    paths = fetch_caop()
    name_keys = {k: nk for k, _r, nk, _d in CAOP_FILES}
    dist_keys = {k: dk for k, _r, _n, dk in CAOP_FILES}
    conc_map = {}
    for key, path in paths.items():
        raw = json.load(open(path))
        nk, dk = name_keys[key], dist_keys[key]
        for f in raw['features']:
            name = str(f['properties'][nk]).strip()
            dist = str(f['properties'].get(dk) or '').strip()
            geom = f['geometry']
            polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
            entry = conc_map.setdefault((name, dist), {'region': CAOP_REGION[key], 'outer': [], 'holes': []})
            for poly in polys:
                entry['outer'].append(poly[0])
                entry['holes'].extend(poly[1:])

    def boxed(rings):
        out = []
        for ring in rings:
            xs = [p[0] for p in ring]
            ys = [p[1] for p in ring]
            out.append((min(xs), min(ys), max(xs), max(ys), ring))
        return out
    return [((pretty(name), pretty(dist)), v['region'], boxed(v['outer']), boxed(v['holes']))
            for (name, dist), v in conc_map.items()]


def locator(items):
    """locate(lon, lat) -> (concelho, distrito) or None, over load_concelhos() items."""
    def locate(lon, lat):
        for key, _region, outer, holes in items:
            for bx1, by1, bx2, by2, ring in outer:
                if not (bx1 <= lon <= bx2 and by1 <= lat <= by2):
                    continue
                if pip(lon, lat, ring):
                    inside = True
                    for hx1, hy1, hx2, hy2, hring in holes:
                        if hx1 <= lon <= hx2 and hy1 <= lat <= hy2 and pip(lon, lat, hring):
                            inside = False
                            break
                    if inside:
                        return key
        return None
    return locate


def code_guard(by_code, path='data/concelho_check.csv'):
    """far_ok for osm_tags.osm_by_code: an OSM element far from the NAP point counts
    when it lies in the concelho of the site's code (main(): the commonest
    concelho of the sites with that code), so a typo in an OSM ref can't move a
    site to another charger. `by_code`: code -> {'id': site_id}. None without the
    CAOP polygons or that CSV: then the 1 km limit holds."""
    try:
        # With the district: Lagoa and Calheta are two concelhos each.
        exp = {sid: (conc, dist) for sid, conc, dist in pd.read_csv(path, dtype=str, keep_default_na=False)
               [['site_id', 'conc_code', 'dist_code']].itertuples(index=False)}
        locate = locator(load_concelhos())
    except Exception as e:  # sem CAOP ou sem o CSV: fica o limite de 1 km
        print(f'aviso: sem concelhos ({e}); só valem elementos OSM a menos de 1 km')
        return None

    def far_ok(code, lat, lon):
        site = by_code.get(code)
        hit = locate(lon, lat) if site else None
        return bool(hit) and tuple(hit[:2]) == exp.get(site['id'])
    return far_ok


def write_concelhos(items, path='data/concelhos.csv'):
    """Every concelho, with or without chargers: the denominator for "concelhos
    sem carregador" (data/concelho_check.csv only has the ones with a site)."""
    df = pd.DataFrame([(k[0], k[1], region) for k, region, _o, _h in items],
                      columns=['concelho', 'distrito', 'region']).sort_values(['region', 'distrito', 'concelho'])
    counts = df.region.value_counts().to_dict()
    if counts != N_CONCELHOS:
        print('WARNING: CAOP has %s concelhos, expected %s' % (counts, N_CONCELHOS))
    df.to_csv(path, index=False)
    return df


def main():
    sites = pd.read_csv('data/nap_static_sites.csv', dtype=str)
    sites['mcode'] = sites.site_id.apply(muncode)

    print('Loading CAOP polygons...')
    items = load_concelhos()
    write_concelhos(items)
    centroids = {k: centroid(outer[0][4]) for k, _r, outer, _h in items}
    locate = locator(items)

    print('Point-in-polygon over %d concelhos...' % len(items))
    out = []
    for r in sites.itertuples(index=False):
        if region(r.longitude, r.latitude) is None:
            continue
        conc = locate(float(r.longitude), float(r.latitude))
        if conc is None:
            continue
        out.append((r.site_id, r.mcode, conc[0], conc[1],
                    r.longitude, r.latitude, None, None, None))

    df = pd.DataFrame(out, columns=['site_id', 'mcode', 'conc_real', 'dist_real',
                                    'longitude', 'latitude', 'conc_code', 'dist_code', 'km'])

    def mode_robust(s):
        s = s.dropna()
        return s.mode().iat[0] if not s.empty else None
    loc_mode = df.groupby('mcode').apply(
        lambda g: g.groupby(['conc_real', 'dist_real']).size().idxmax(), include_groups=False)
    df['conc_code'] = df.mcode.map(loc_mode.apply(lambda x: x[0]))
    df['dist_code'] = df.mcode.map(loc_mode.apply(lambda x: x[1]))
    def _dist_to_centroid(r):
        c = centroids.get((r.conc_code, r.dist_code))
        if not c:
            return None
        return round(haversine_km(float(r.latitude), float(r.longitude), c[1], c[0]), 0)

    df['km'] = df.apply(_dist_to_centroid, axis=1)
    df = df.sort_values(['mcode', 'site_id']).reset_index(drop=True)

    df.to_csv('data/concelho_check.csv', index=False)

    mis = df[df.conc_real != df.conc_code]
    cross = mis[mis.dist_real != mis.dist_code]
    same = mis[mis.dist_real == mis.dist_code]
    print('sites located: %d' % len(df))
    print('mismatches:    %d  (cross-district %d, same-district %d)'
          % (len(mis), len(cross), len(same)))

    with open('data/concelho_mismatches.md', 'w') as fh:
        fh.write('### 11a. Fora do distrito do código (%d)\n\n' % len(cross))
        fh.write('| site_id | código | concelho do código (distrito) | coordenadas em (distrito) | distância (km) |\n')
        fh.write('|---|---|---|---|---|\n')
        for r in cross.itertuples(index=False):
            fh.write('| `%s` | %s | %s (%s) | %s (%s) | %d |\n'
                     % (r.site_id, r.mcode, r.conc_code, r.dist_code,
                        r.conc_real, r.dist_real, r.km))
        fh.write('\n### 11b. Mesmo distrito, concelho trocado (%d)\n\n' % len(same))
        fh.write('| site_id | código | concelho do código | coordenadas em | distância (km) |\n')
        fh.write('|---|---|---|---|---|\n')
        for r in same.itertuples(index=False):
            fh.write('| `%s` | %s | %s | %s | %d |\n'
                     % (r.site_id, r.mcode, r.conc_code, r.conc_real, r.km))

    print('wrote data/concelho_check.csv, data/concelhos.csv, data/concelho_mismatches.md')


if __name__ == '__main__':
    main()
