"""A camada «Rede elétrica» do mapa detalhado: do export do osmium às features do tippecanoe.

basemap-tiles.yml filtra o extrato de Portugal do OpenStreetMap (Geofabrik) para
os elementos `power=*`, exporta-os com `osmium export` (scripts/power_osmium.json)
e passa o resultado por aqui. Cada elemento que o mapa desenha sai numa linha
GeoJSON com a sua camada, o zoom a partir do qual aparece e só as etiquetas de
que o mapa precisa; o tippecanoe faz o resto (power-AAAAMMDD.pmtiles).

Camadas (mapa.mjs desenha-as):
- `lines`: power=line, minor_line e cable. Em Portugal a média tensão (10, 15,
  30 kV) está quase toda como minor_line, por isso o zoom e a cor vêm da
  tensão (`kv`), nunca do tipo de linha.
- `towers`: postes e torres, só de perto.
- `areas`: o contorno das subestações e das centrais.
- `points`: um ponto por subestação e central, onde vão o símbolo, o nome e o
  clique. Guarda `ref` e `nat_ref`: são o código E-REDES da instalação (o
  import da E-REDES no OSM pôs lá o `cod_instalacao`), a chave para juntar os
  dados abertos da E-REDES por subestação sem refazer os tiles.

Só stdlib.

Uso:  python scripts/power_tiles.py data/power.geojsonseq data/power_tiles.geojsonseq
"""
import json
import re
import sys
from collections import Counter

LINES = {'line': 'line', 'minor_line': 'line', 'cable': 'cable'}
TOWERS = {'tower': 'tower', 'pole': 'pole', 'transformer': 'transformer'}
AREAS = {'substation', 'plant'}
# Fora de serviço: não desenhar. `disused=yes` é a forma antiga de o dizer.
GONE = re.compile(r'^(disused|abandoned|demolished|removed|razed|construction|proposed):power$')

# A partir de que zoom aparece uma linha, pela tensão (kV): o transporte
# (400/220/150 kV) vê-se no país todo, a média tensão só ao nível da vila.
LINE_Z = ((200, 4), (100, 6), (45, 8), (20, 10), (1, 11))
LINE_Z_LOW = 13      # baixa tensão (400 V) e linhas sem tensão
BAY_Z = 14           # barramentos e painéis dentro das subestações
TOWER_Z = {'tower': 13, 'pole': 14, 'transformer': 14}
SUB_Z = {'transmission': 6, 'distribution': 9, 'minor_distribution': 13}
SUB_Z_OTHER = 11     # seccionamento, tração, industrial, geração, sem tipo
PLANT_Z = 10
AREA_Z_MIN = 12      # o contorno só se distingue do ponto de perto


def volts(raw):
    """'60000;15000' -> [60000, 15000]; valores sem número ficam de fora."""
    out = []
    for part in re.split(r'[;,/]', raw or ''):
        m = re.match(r'^\s*(\d+(?:\.\d+)?)\s*$', part)
        if m:
            v = float(m.group(1))
            if v > 0:
                out.append(v)
    return out


def kv_max(vs):
    return round(max(vs) / 1000, 3) if vs else 0


def kv_label(vs):
    """[400000, 220000] -> '400/220 kV'; [400] -> '400 V'; decimal com vírgula."""
    if not vs:
        return ''
    def num(x):
        s = ('%.1f' % x).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    uniq = sorted(set(vs), reverse=True)
    if all(v >= 1000 for v in uniq):
        return '/'.join(num(v / 1000) for v in uniq) + ' kV'
    return ' / '.join(num(v / 1000) + ' kV' if v >= 1000 else num(v) + ' V' for v in uniq)


def line_zoom(kv, p):
    if p.get('line') in ('bay', 'busbar'):
        return BAY_Z
    for floor, z in LINE_Z:
        if kv >= floor:
            return z
    return LINE_Z_LOW


def osm_id(p):
    t = {'node': 'n', 'way': 'w', 'relation': 'r'}.get(p.get('@type'), '')
    return t + str(p.get('@id', '')) if t else ''


def gone(p):
    if p.get('disused') == 'yes' or p.get('abandoned') == 'yes':
        return True
    return any(GONE.match(k) for k in p)


def keep(p, *pairs):
    """As etiquetas pedidas, com nomes curtos, só se tiverem valor."""
    out = {}
    for short, key in pairs:
        v = p.get(key)
        if v not in (None, ''):
            out[short] = v
    return out


def centroid(geom):
    """Centroide de área do maior polígono (anel exterior); média se degenerado."""
    if geom['type'] == 'Point':
        return geom['coordinates']
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    best, best_a = None, -1.0
    for poly in polys:
        ring = poly[0]
        a = cx = cy = 0.0
        for (x0, y0), (x1, y1) in zip(ring, ring[1:]):
            c = x0 * y1 - x1 * y0
            a += c
            cx += (x0 + x1) * c
            cy += (y0 + y1) * c
        if abs(a) > best_a:
            best_a = abs(a)
            if a:
                best = [cx / (3 * a), cy / (3 * a)]
            else:
                best = [sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)]
    return [round(best[0], 7), round(best[1], 7)]


def feature(layer, geom, props, minzoom):
    return {'type': 'Feature', 'geometry': geom, 'properties': props,
            'tippecanoe': {'layer': layer, 'minzoom': minzoom}}


def convert(f):
    """Uma feature do osmium -> lista de features para o tippecanoe (vazia se não entra)."""
    p = f.get('properties') or {}
    g = f.get('geometry') or {}
    kind, gt = p.get('power'), g.get('type')
    if not kind or gone(p):
        return []
    vs = volts(p.get('voltage'))
    if kind in LINES and gt in ('LineString', 'MultiLineString'):
        kv = kv_max(vs)
        props = {'k': LINES[kind], 'kv': kv, 'id': osm_id(p)}
        if vs:
            props['v'] = kv_label(vs)
        props.update(keep(p, ('name', 'name'), ('ref', 'ref'), ('op', 'operator'), ('circ', 'circuits')))
        if p.get('line') in ('bay', 'busbar'):
            props['bay'] = 1
        return [feature('lines', g, props, line_zoom(kv, p))]
    if kind in TOWERS and gt == 'Point':
        return [feature('towers', g, {'k': TOWERS[kind]}, TOWER_Z[kind])]
    if kind in AREAS and gt in ('Point', 'Polygon', 'MultiPolygon'):
        if kind == 'substation':
            sub = p.get('substation') or ''
            z = SUB_Z.get(sub, SUB_Z_OTHER)
            if not vs:
                vs = volts(p.get('voltage:primary')) + volts(p.get('voltage:secondary'))
            props = {'k': 'substation', 'kv': kv_max(vs), 'id': osm_id(p)}
            if sub:
                props['sub'] = sub
            props.update(keep(p, ('name', 'name'), ('ref', 'ref'), ('nat_ref', 'nat_ref'), ('op', 'operator'),
                              ('rating', 'rating'), ('load', 'rating:load_level'), ('cons', 'number_consumers')))
        else:
            z = PLANT_Z
            props = {'k': 'plant', 'kv': kv_max(vs), 'id': osm_id(p)}
            props.update(keep(p, ('name', 'name'), ('op', 'operator'), ('src', 'plant:source'),
                              ('out', 'plant:output:electricity')))
        if vs:
            props['v'] = kv_label(vs)
        out = [feature('points', {'type': 'Point', 'coordinates': centroid(g)}, props, z)]
        if gt != 'Point':
            out.append(feature('areas', g, {'k': props['k'], 'kv': props['kv']}, max(z, AREA_Z_MIN)))
        return out
    return []


def read(path):
    """GeoJSON por linha; aceita o separador RS (0x1E) do RFC 8142."""
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            line = line.strip().lstrip('\x1e')
            if line:
                yield json.loads(line)


def main(src, dst):
    n = Counter()
    with open(dst, 'w', encoding='utf-8') as out:
        for f in read(src):
            for g in convert(f):
                n[g['tippecanoe']['layer']] += 1
                out.write(json.dumps(g, ensure_ascii=False, separators=(',', ':')) + '\n')
    print('power_tiles: ' + ', '.join('%s %d' % kv for kv in sorted(n.items())))
    # Um extrato vazio ou cortado não deve chegar ao bucket.
    if n['lines'] < 1000 or n['points'] < 1000:
        sys.exit('power_tiles: poucas linhas ou subestações; extrato incompleto?')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
