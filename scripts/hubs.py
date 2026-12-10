"""Estações e hubs: agrupar os postos do NAP por sítio.

As regras estão no Architecture, Docs/hubs.md (a cópia única do grupo); este
script é a parte do nap-dashboard, o único que decide os dois níveis.

  - Estação (`EST-w…`): a área `amenity=charging_station` que os mapeadores do
    OSM desenham à volta dos carregadores de um operador. Membros pelo `ref` da
    área e pelos nós `man_made=charge_point` dentro do contorno. Só agrupa com
    dois ou mais postos do NAP.
  - Hub (`HUB-w…`): um lugar do OSM (centro comercial, área de serviço,
    parque...) que contém duas ou mais unidades. Uma unidade é uma estação, ou
    um posto que não está em nenhuma estação.

Importado pelo ohmigo_dataset.py, depois de as posições dos postos serem as do
OSM: build() devolve as `stationAreas`, os `hubs` e, por posto, o `stationArea`
e o `hub`. Lê o dump do Overpass (data/umap_cache/todos.json, do osm_umap.py),
os contornos dos lugares (data/umap_cache/places.json, do osm_places.py) e as
exceções à mão (assets/hubs_manual.json). Sem o dump ou sem os lugares,
build() devolve None e o modelo sai sem as chaves: quem lê fica com o que
tinha. Só estações, sem hubs, seria pior do que nada: o olh'o'posto e o ohmigo
mudariam milhares de postos de local, e voltariam a mudá-los na corrida
seguinte (e cada mudança gasta escritas da D1 do olh'o'posto).

As discordâncias entre o `ref` de uma área e os nós dentro dela vão para
data/station_area_findings.md (item 15 do errors.md), para a comunidade do
OSM. Nunca se corrigem aqui.

Uso à mão, sobre um modelo já publicado:
    python scripts/hubs.py data/ohmigo_chargers.json
"""
import json
import math
import re
import sys

import osm_places
from md_safe import md_code

TODOS = 'data/umap_cache/todos.json'
PLACES = 'data/umap_cache/places.json'
MANUAL = 'assets/hubs_manual.json'
FINDINGS = 'data/station_area_findings.md'

# Uma unidade dentro de um lugar grande (campus, aeroporto) cujas unidades
# fiquem a mais do que isto umas das outras passa para o lugar seguinte, mais
# pequeno, quando o há.
SPREAD_M = 300
# Dois hubs com o mesmo nome a menos disto: o pipeline_guard.py avisa.
SAME_NAME_M = 1000

LIFECYCLE = ('', 'disused:', 'construction:')
# A forma de um código MOBI.E (a mesma do osm_umap.CODE_RE).
NAP_CODE = re.compile(r'^(?:MOBI-)?[A-Z]{3}-\d{4,5}$')
# Os prefixos dos ids: o elemento do OSM com uma letra (w = way, r = relation).
PREFIX = {'way': 'w', 'relation': 'r', 'node': 'n'}


def loc_id(level, element):
    """('EST', 'way/123') -> 'EST-w123'."""
    kind, num = element.split('/')
    return f'{level}-{PREFIX[kind]}{num}'


def _xy(lat, lon, lat0):
    return (lon * 111320 * math.cos(math.radians(lat0)), lat * 110540)


def metres(a, b):
    """Distância (m) entre dois (lat, lon), à escala de um sítio."""
    return math.dist(_xy(*a, a[0]), _xy(*b, a[0]))


def centroid(ring):
    """O centro de um anel fechado [(lat, lon), ...] (fórmula da área com
    sinal); a média dos vértices quando a área é zero."""
    a = cx = cy = 0.0
    for (y1, x1), (y2, x2) in zip(ring, ring[1:]):
        c = x1 * y2 - x2 * y1
        a += c
        cx += (x1 + x2) * c
        cy += (y1 + y2) * c
    if abs(a) < 1e-12:
        return (sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring))
    return (cy / (3 * a), cx / (3 * a))


def ring_area(ring):
    """Área (m²) de um anel, para escolher a área mais pequena."""
    lat0 = ring[0][0]
    pts = [_xy(a, b, lat0) for a, b in ring]
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:]))) / 2


def refs_of(value):
    return [c.strip() for c in str(value or '').split(';') if c.strip()]


def is_charger(tags):
    """'active', 'disused' ou 'construction' para um nó de carregador; None
    para o resto (e para os `removed:`, que já não estão lá)."""
    for pre in LIFECYCLE:
        if tags.get(pre + 'man_made') == 'charge_point' or tags.get(pre + 'amenity') == 'charging_station':
            return pre.rstrip(':') or 'active'
    return None


class Lookup:
    """O posto do modelo de um código do OSM: o código MOBI.E (com ou sem o
    prefixo MOBI-) ou o id do NAP (o dos Tesla). Um código de dois postos não
    serve a nenhum."""

    def __init__(self, sites):
        self.by = {}
        for s in sites:
            for k in {s['id'], s.get('code')}:
                if k:
                    self.by[k] = None if k in self.by and self.by[k] is not s else s

    def __call__(self, ref):
        for k in (ref, ref[5:] if ref.startswith('MOBI-') else None):
            if k and self.by.get(k):
                return self.by[k]
        return None


def load_manual(path):
    """{'names': {id: nome}, 'exclude': {id do local: {ids de postos}}}.
    Cada entrada leva `source` e `checkedAt`; sem eles não conta."""
    try:
        with open(path, encoding='utf-8') as f:
            raw = json.load(f)
    except (OSError, ValueError):
        return {'names': {}, 'exclude': {}}
    names, exclude = {}, {}
    for e in raw.get('entries', []):
        if not (e.get('source') and e.get('checkedAt')):
            print(f'aviso: {path}: entrada sem source/checkedAt ignorada: {e}')
            continue
        if e.get('name'):
            names[e['id']] = e['name']
        for site in e.get('exclude', []):
            exclude.setdefault(e['id'], set()).add(site)
    return {'names': names, 'exclude': exclude}


def station_areas(els, lookup, planned_codes=frozenset()):
    """As áreas `amenity=charging_station` do dump, cada uma com os postos do
    modelo que tem (pelo `ref` e pela geometria), os carregadores sem código do
    NAP (`stalls`) e as discordâncias entre os dois métodos."""
    node_xy = {e['id']: (e['lat'], e['lon']) for e in els if e['type'] == 'node' and 'lat' in e}
    chargers = []  # (lat, lon, estado, [refs], elemento)
    for e in els:
        if e['type'] != 'node' or 'lat' not in e:
            continue
        tags = e.get('tags') or {}
        state = is_charger(tags)
        if state:
            refs = refs_of(tags.get('ref')) + refs_of(tags.get('ref:EU:EVSE:site'))
            chargers.append((e['lat'], e['lon'], state, refs, f'node/{e["id"]}'))
    grid = {}
    for c in chargers:
        grid.setdefault((int(c[0] // osm_places.CELL), int(c[1] // osm_places.CELL)), []).append(c)

    areas = []
    for e in els:
        tags = e.get('tags') or {}
        if e['type'] != 'way' or tags.get('amenity') != 'charging_station':
            continue
        ring = [node_xy[n] for n in e.get('nodes', []) if n in node_xy]
        if len(ring) < 4 or ring[0] != ring[-1]:
            continue
        element = f'way/{e["id"]}'
        by_ref = {}
        for r in refs_of(tags.get('ref')):
            s = lookup(r)
            if s:
                by_ref[s['id']] = r
        inside, unknown, stalls, coded = {}, set(), 0, False
        cells = {c for c in osm_places._cells([ring])}
        for cell in cells:
            for lat, lon, state, refs, el in grid.get(cell, []):
                if not osm_places.inside([ring], lat, lon):
                    continue
                hit = [s for s in map(lookup, refs) if s]
                for s in hit:
                    inside.setdefault(s['id'], (refs, el))
                # Um código com a forma dos da MOBI.E que não existe no modelo:
                # um posto que o NAP não publica, ou uma gralha. Vai para as
                # discordâncias, e conta como lugar (o carregador está lá).
                typo = ([r for r in refs if NAP_CODE.match(r) and r.removeprefix('MOBI-') not in planned_codes]
                        if not hit and state == 'active' else [])
                unknown.update(typo)
                coded = coded or bool(hit or typo)
                # Um carregador sem código do NAP (os lugares da Tesla, um
                # Continente que o NAP ainda não publica) conta à parte. Só
                # os que funcionam: os em obra ou desativados não são lugares.
                if not hit and state == 'active':
                    stalls += 1
        # Discordâncias, só quando os mapeadores puseram os dois lados: uma
        # área sem nós com código lá dentro, ou sem `ref`, não discorda de nada.
        missing = sorted(set(by_ref) - set(inside)) if coded else []
        extra = sorted(set(inside) - set(by_ref)) if by_ref else []
        areas.append({
            'element': element, 'ring': ring, 'tags': tags,
            'sites': list(dict.fromkeys(list(by_ref) + list(inside))),
            'byRef': by_ref, 'inside': inside, 'stalls': stalls,
            'missing': missing, 'extra': extra, 'unknown': sorted(unknown), 'm2': ring_area(ring),
        })
    return areas


def place_index(places):
    """Os lugares com contorno (nós ficam de fora: não contêm nada), numa grelha."""
    grid = {}
    for pl in places:
        rings = [r for r in pl['rings'] if len(r) >= 4 and r[0] == r[-1]]
        if not rings:
            continue
        pl = {**pl, 'rings': rings}
        for c in osm_places._cells(rings):
            grid.setdefault(c, []).append(pl)
    return grid


def places_at(grid, pt):
    """Os lugares que contêm o ponto, do mais importante para o menos, e entre
    os do mesmo tipo do mais pequeno para o maior."""
    cell = (int(pt[0] // osm_places.CELL), int(pt[1] // osm_places.CELL))
    hits = {pl['id']: pl for pl in grid.get(cell, []) if osm_places.inside(pl['rings'], *pt)}
    return sorted(hits.values(), key=lambda pl: (osm_places.RANK[pl['kind']],
                                                 sum(ring_area(r) for r in pl['rings'])))


def build(sites, todos_path=TODOS, places_path=PLACES, manual_path=MANUAL, planned=None):
    """{'stationAreas', 'hubs', 'of', 'findings', 'warnings'}, ou None sem o
    dump ou sem os lugares.

    `sites`: os postos do modelo (id, code, lat, lon, operator, name, address,
    osm, points). `of`: {id do posto: {'stationArea': …, 'hub': …}}, só com o que
    existe. `planned`: os postos em construção do modelo (OSM-…), que ficam
    listados onde caem mas não contam para os dois postos nem para as duas
    unidades."""
    try:
        with open(todos_path, encoding='utf-8') as f:
            els = json.load(f)['elements']
    except (OSError, ValueError, KeyError) as e:
        print(f'aviso: sem estações nem hubs ({todos_path}: {e})')
        return None
    try:
        with open(places_path, encoding='utf-8') as f:
            places = json.load(f)['places']
    except (OSError, ValueError, KeyError) as e:
        print(f'aviso: sem estações nem hubs, por faltarem os lugares do OSM ({places_path}: {e})')
        return None
    manual = load_manual(manual_path)
    by_id = {s['id']: s for s in sites}
    lookup = Lookup(sites)
    pgrid = place_index(places)

    # --- Estações ----------------------------------------------------------
    # Os códigos dos postos em construção (osm_planned.py): ainda não estão no
    # NAP por estarem em obra, não por gralha.
    pcodes = {c.removeprefix('MOBI-') for p in planned or [] for c in p.get('codes', [])}
    raw = station_areas(els, lookup, pcodes)
    findings = [a for a in raw if a['missing'] or a['extra'] or a['unknown']]
    # Um posto em duas áreas (áreas sobrepostas): fica na que o tem no `ref`,
    # senão na mais pequena. O outro lado é uma discordância.
    owner = {}
    for a in sorted(raw, key=lambda a: a['m2']):
        aid = loc_id('EST', a['element'])
        for sid in a['sites']:
            if sid in manual['exclude'].get(aid, ()):
                continue
            cur = owner.get(sid)
            if cur is None or (sid in a['byRef'] and sid not in cur['byRef']):
                owner[sid] = a
    overlaps = sorted({(sid, loc_id('EST', a['element'])) for a in raw for sid in a['sites']
                       if owner.get(sid) is not None and owner[sid] is not a})
    members = {}
    for sid, a in owner.items():
        members.setdefault(a['element'], []).append(sid)

    areas = {}
    for a in raw:
        sids = members.get(a['element'], [])
        if len(sids) < 2:
            continue  # uma área à volta de um só posto é o elemento desse posto
        aid = loc_id('EST', a['element'])
        areas[aid] = {**a, 'id': aid, 'sites': sorted(sids), 'centre': centroid(a['ring'])}

    # --- Unidades e lugares --------------------------------------------------
    in_area = {sid: aid for aid, a in areas.items() for sid in a['sites']}
    units = [{'key': aid, 'pt': a['centre'], 'area': aid} for aid, a in areas.items()]
    units += [{'key': s['id'], 'pt': (s['lat'], s['lon']), 'site': s['id']}
              for s in sites if s['id'] not in in_area]
    for u in units:
        u['cands'] = places_at(pgrid, u['pt'])

    # Um lugar grande (campus, aeroporto) com unidades a mais de SPREAD_M umas
    # das outras perde as que estão também num lugar mais pequeno.
    while True:
        at = {}
        for u in units:
            if u['cands']:
                at.setdefault(u['cands'][0]['id'], []).append(u)
        moved = False
        for us in at.values():
            if len(us) < 2:
                continue
            spread = max(metres(a['pt'], b['pt']) for i, a in enumerate(us) for b in us[i + 1:])
            if spread > SPREAD_M:
                for u in us:
                    if len(u['cands']) > 1:
                        u['cands'] = u['cands'][1:]
                        moved = True
        if not moved:
            break
    place_of = {pl['id']: pl for u in units for pl in u['cands'][:1]}

    # --- Hubs --------------------------------------------------------------
    hubs = {}
    for pid, us in at.items():
        hid = loc_id('HUB', pid)
        # Excluir de um hub um posto que está numa estação tira a estação
        # inteira (a estação é a unidade); para tirar só o posto da estação,
        # exclui-se da estação.
        ex = manual['exclude'].get(hid, set())
        us = [u for u in us if u.get('site') not in ex
              and not ('area' in u and ex & set(areas[u['area']]['sites']))]
        if len(us) < 2:
            continue
        hubs[hid] = {'place': place_of[pid], 'units': us}
    hub_of = {}
    for hid, h in hubs.items():
        for u in h['units']:
            hub_of[u['key']] = hid

    # --- Saída -------------------------------------------------------------
    def stats(sids):
        pts = [p for sid in sids for p in by_id[sid]['points']]
        kws = [p['kw'] for p in pts if p.get('kw')]
        ops = {}
        for sid in sids:
            op = by_id[sid].get('operator')
            if op:
                ops[op] = ops.get(op, 0) + 1
        return {'ops': sorted(ops, key=lambda o: (-ops[o], o)), 'npts': len(pts),
                'kw': max(kws) if kws else None}

    def shared_name(sids):
        names = {by_id[sid].get('name') for sid in sids}
        return names.pop() if len(names) == 1 and None not in names else None

    def osm_name(sids):
        # Ao contrário do nome do NAP, basta que os postos que o têm concordem:
        # no OSM é normal faltar o nome num ou noutro poste do mesmo sítio.
        names = {(by_id[sid].get('osm') or {}).get('name') for sid in sids} - {None}
        return names.pop() if len(names) == 1 else None

    def first_place(pt):
        for pl in places_at(pgrid, pt):
            if pl.get('name'):
                return pl
        return None

    planned_at = {}
    for p in planned or []:
        pt = (p['lat'], p['lon'])
        for aid, a in areas.items():
            if osm_places.inside([a['ring']], *pt):
                planned_at.setdefault(aid, []).append(p['id'])
                break
        else:
            for u in [{'cands': places_at(pgrid, pt)}]:
                pl = next((c for c in u['cands'] if loc_id('HUB', c['id']) in hubs), None)
                if pl:
                    planned_at.setdefault(loc_id('HUB', pl['id']), []).append(p['id'])

    out_areas = []
    for aid, a in sorted(areas.items()):
        sids = a['sites']
        pl = first_place(a['centre'])
        name = manual['names'].get(aid)
        source = 'manual' if name else None
        if not name and pl:
            name, source = pl['name'], 'place'
        if not name:
            name = shared_name(sids)
            source = 'nap' if name else None
        if not name:
            name = osm_name(sids)
            source = 'osm' if name else None
        if not name:
            s0 = by_id[sids[0]]
            name = ', '.join(x for x in (s0.get('operator'), s0.get('address')) if x) or None
            source = 'address'
        e = {'id': aid, 'name': name, 'nameFrom': source, 'osm': {'element': a['element']},
             'lat': round(a['centre'][0], 6), 'lon': round(a['centre'][1], 6),
             **stats(sids), 'sites': sids, 'stalls': a['stalls']}
        if pl and source == 'place' and pl.get('en'):
            e['nameEn'] = pl['en']
        if a['tags'].get('level'):
            e['level'] = a['tags']['level']
        if aid in hub_of:
            e['hub'] = hub_of[aid]
        if planned_at.get(aid):
            e['planned'] = sorted(planned_at[aid])
        out_areas.append(e)

    out_hubs = []
    for hid, h in sorted(hubs.items()):
        pl = h['place']
        sids = sorted(sid for u in h['units']
                      for sid in (areas[u['area']]['sites'] if 'area' in u else [u['site']]))
        pts = [u['pt'] for u in h['units']]
        name = manual['names'].get(hid) or pl.get('name')
        e = {'id': hid, 'name': name, 'kind': pl['kind'], 'osm': {'element': pl['id']},
             'lat': round(sum(p[0] for p in pts) / len(pts), 6),
             'lon': round(sum(p[1] for p in pts) / len(pts), 6),
             'stationAreas': sorted(u['area'] for u in h['units'] if 'area' in u),
             'sites': sids, **stats(sids),
             'stalls': sum(areas[u['area']]['stalls'] for u in h['units'] if 'area' in u)}
        if pl.get('en') and not manual['names'].get(hid):
            e['nameEn'] = pl['en']
        if not name:
            # Sem nome no OSM: mostra-se pelo tipo e pela morada, com um link
            # para lhe pôr o nome no OSM.
            s0 = by_id[sids[0]]
            e['address'] = s0.get('address')
            e['city'] = s0.get('city')
        if planned_at.get(hid):
            e['planned'] = sorted(planned_at[hid])
        out_hubs.append(e)

    of = {}
    for sid in by_id:
        aid = in_area.get(sid)
        hid = hub_of.get(aid) if aid else hub_of.get(sid)
        if aid or hid:
            of[sid] = {k: v for k, v in (('stationArea', aid), ('hub', hid)) if v}

    # Dois hubs com o mesmo nome a menos de 1 km: alguém resolve no OSM ou no
    # ficheiro à mão (o pipeline_guard.py avisa).
    warnings = []
    named = [h for h in out_hubs if h['name']]
    for i, a in enumerate(named):
        for b in named[i + 1:]:
            if (a['name'].casefold() == b['name'].casefold()
                    and metres((a['lat'], a['lon']), (b['lat'], b['lon'])) < SAME_NAME_M):
                warnings.append(f'dois hubs «{a["name"]}» a menos de 1 km: {a["id"]} e {b["id"]}')

    return {'stationAreas': out_areas, 'hubs': out_hubs, 'of': of,
            'findings': {'areas': findings, 'overlaps': overlaps}, 'warnings': warnings}


def findings_md(result, by_id, path=FINDINGS):
    """O item 15 do errors.md: as áreas cujo `ref` e os nós lá dentro
    discordam, e os postos em duas áreas. Para a comunidade do OSM."""
    f = result['findings']
    code = lambda sid: md_code((by_id.get(sid) or {}).get('code') or sid)
    lines = ['## 15. Estações de carregamento do OSM: `ref` e geometria em desacordo', '',
             'Cada área `amenity=charging_station` do OpenStreetMap agrupa os seus postos de duas '
             'maneiras: pelo `ref` da área (a lista dos códigos) e pelos nós `man_made=charge_point` '
             'dentro do contorno. Aqui ficam as áreas em que as duas não batem certo (gralha no `ref`, '
             'nó fora do sítio, áreas sobrepostas), e os nós com um código MOBI.E que o NAP não publica, '
             'para a comunidade do OSM rever. Nada disto se '
             'corrige no modelo: as regras estão em `Architecture/Docs/hubs.md`.', '']
    if not f['areas'] and not f['overlaps']:
        lines += ['Nenhuma discordância nesta corrida.', '']
    if f['areas']:
        lines += [f'**{len(f["areas"])} áreas:**', '',
                  '| área OSM | no `ref`, sem nó dentro | nó dentro, fora do `ref` | nó dentro, código que o NAP não tem |',
                  '|---|---|---|---|']
        for a in sorted(f['areas'], key=lambda a: a['element']):
            lines.append(f'| `{md_code(a["element"])}` | {", ".join(f"`{code(s)}`" for s in a["missing"]) or "—"} '
                         f'| {", ".join(f"`{code(s)}`" for s in a["extra"]) or "—"} '
                         f'| {", ".join(f"`{md_code(c)}`" for c in a["unknown"]) or "—"} |')
        lines.append('')
    if f['overlaps']:
        lines += [f'**{len(f["overlaps"])} postos em duas áreas** (fica na que o tem no `ref`, senão na mais pequena):', '',
                  '| posto | também dentro de |', '|---|---|']
        for sid, aid in f['overlaps']:
            lines.append(f'| `{code(sid)}` | `way/{md_code(aid[5:])}` |')
        lines.append('')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))


if __name__ == '__main__':
    model = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'data/ohmigo_chargers.json'))
    r = build(model['sites'], planned=model.get('planned'))
    if r is None:
        sys.exit(1)
    by_id = {s['id']: s for s in model['sites']}
    findings_md(r, by_id)
    n_sa = sum(len(a['sites']) for a in r['stationAreas'])
    multi = sum(1 for a in r['stationAreas'] if len(a['ops']) > 1)
    print(f'{len(r["stationAreas"])} estações ({n_sa} postos, {multi} com mais de um operador), '
          f'{len(r["hubs"])} hubs ({sum(len(h["sites"]) for h in r["hubs"])} postos), '
          f'{len(r["findings"]["areas"])} áreas em desacordo, {len(r["findings"]["overlaps"])} sobreposições')
    for w in r['warnings']:
        print('aviso:', w)
