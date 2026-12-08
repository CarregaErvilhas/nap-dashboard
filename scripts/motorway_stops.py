"""Áreas de serviço de autoestrada onde parar para carregar é um erro, e onde parar em vez disso.

Numa autoestrada o condutor não anda à procura: pára onde há uma placa. Se lá
houver um só carregador, de 50 ou 60 kW e a dividir por dois, basta um carro à
frente para ficar mais de uma hora. Este script classifica cada lado de cada
área de serviço e, para os maus, procura boas alternativas mais à frente.

Dois passos, como no osm_places.py:
  1. fetch (python scripts/motorway_stops.py <extrato.osm.pbf>): lê as estradas
     do extrato do Geofabrik e guarda um grafo em data/geofabrik/roads.json.gz.
     Estradas terciárias ou maiores em todo o país; ruas e vias de serviço só
     perto dos carregadores. Assim os percursos fazem-se aqui, sem perguntar
     nada a um serviço de rotas.
  2. build(sites, ...) (importado por ohmigo_dataset.py): a lista
     `motorwayStops` do modelo da rede. Sem o grafo avisa e devolve None.

A regra (docs/network-model.md#motorwaystops). Tempo para meter 40 kWh na
bateria (uns 200 km) num carro que carrega a 97 kW de média, no melhor lugar,
quando já lá está UM carro: usar outro carregador, dividir a potência ou
esperar que o outro acabe, o que for mais rápido. Mais de SLOW_MIN é `slow`,
mais de TIGHT_MIN é `tight`, o resto é `good`. Sem CCS é sempre `slow`.

Só stdlib; o pyosmium só é preciso para o fetch, por isso é importado lá dentro.
"""
import gzip
import heapq
import json
import math
import os
import re
import sys
import time
import zlib
from collections import Counter, defaultdict

from osm_tags import osm_num

CACHE = 'data/geofabrik/roads.json.gz'      # ao lado do extrato: o refresh.yml guarda os dois
VERSION = 1         # sobe quando o fetch() muda: um grafo de outra versão é refeito
TTL = 7 * 86400

# ---------------------------------------------------------------- a regra

KWH_METER = 43      # 40 kWh na bateria mais as perdas da carga
CAR_KW = 97         # média de um carro atual dos 10 aos 80 %
NOMINAL_FACTOR = 0.95
SLOW_MIN = 60
TIGHT_MIN = 40


def minutes(kw, flat=False):
    """Minutos para os 40 kWh, com menos 5 % sobre a potência nominal."""
    return KWH_METER / min(CAR_KW, kw if flat else kw * NOMINAL_FACTOR) * 60


def chargers_of(site):
    """Os carregadores com CCS do local: potência nominal, potência efetiva
    com dois ligados, número de CCS e âmbito da partilha.

    As tomadas juntam-se pelo `unit` (o poste do OSM). Um local sem `unit` conta
    como um carregador se tem dois CCS, que é como o NAP publica a maior parte,
    ou se o OSM diz que o total se divide (`sharedKw`)."""
    ccs = [p for p in site['points'] if p.get('dc') and p.get('connector') == 'CCS' and p.get('kw')]
    groups = defaultdict(list)
    for p in ccs:
        groups[('u', p['unit']) if 'unit' in p else ('p', p['id'])].append(p)
    shared = (site.get('osm') or {}).get('sharedKw')
    if (len(ccs) == 2 or (ccs and shared)) and not any('unit' in p for p in ccs):
        groups = {'one': ccs}
    models = site.get('models') or []
    out = []
    for ps in groups.values():
        # Com o melhor ocupado fica a tomada a seguir, que pode ser mais fraca.
        (kw, *rest), full = sorted((p['kw'] for p in ps), reverse=True), None
        if rest:
            mi = ps[0].get('model')
            if mi is not None and mi < len(models):
                two = [c[1] for v in models[mi]['variants'] for c in v['cars'] if c[0] == 2 and c[1]]
                full = max(two) if two else None
            if full is None and shared:
                full = shared / 2
        socket_kw = (rest[0] if rest else kw) * NOMINAL_FACTOR
        out.append({'kw': kw, 'full': min(full, socket_kw) if full is not None else socket_kw,
                    'n': len(ps), 'site': site['id'], 'unit': ps[0].get('unit'), 'shared': shared})
    return out


def rate(sites):
    """A nota de um conjunto de locais (um lado da área de serviço, um hub)."""
    ch = sorted((c for s in sites for c in chargers_of(s)), key=lambda c: -c['kw'])
    if not ch:
        dc = any(p.get('dc') for s in sites for p in s['points'])
        return {'tier': 'slow', 'how': 'noccs' if dc else 'ac', 'ccs': 0, 'chargers': 0,
                'kw': max((p.get('kw') or 0 for s in sites for p in s['points']), default=0) or None}
    best = ch[0]
    alone = minutes(best['kw'])
    opts = [('other', minutes(c['kw'])) for c in ch[1:]]
    if best['n'] > 1:
        split = best['full'] < best['kw'] * NOMINAL_FACTOR
        opts.append(('share' if split else 'other', minutes(best['full'], flat=True)))
    opts.append(('wait', 2 * alone))
    how, second = min(opts, key=lambda o: o[1])
    r = {'tier': 'slow' if second > SLOW_MIN else 'tight' if second > TIGHT_MIN else 'good', 'how': how,
         'ccs': sum(c['n'] for c in ch), 'chargers': len(ch), 'kw': best['kw'],
         'alone': round(alone), 'second': round(second)}
    # nextKw fica em nominal: o leitor aplica-lhe os mesmos 5 %.
    left = max([c['kw'] for c in ch[1:]] + ([best['full'] / NOMINAL_FACTOR] if best['n'] > 1 else []), default=0)
    if how == 'share':
        r['fullKw'] = round(best['full'], 1)
    elif 0 < left < best['kw']:
        r['nextKw'] = round(left, 1)
    # Uma só CCS, mas quem usar o CHAdeMO ou o AC tira da mesma potência.
    if len(ch) == 1 and best['n'] == 1 and best['shared']:
        r['sharedKw'] = best['shared']
    if 'fullKw' in r or 'sharedKw' in r:
        if best['shared']:
            r['sharing'] = {'site': best['site']}
        elif best['unit'] is not None:
            r['sharing'] = {'site': best['site'], 'unit': best['unit']}
    return r


# ---------------------------------------------------------------- o grafo

CLASSES = ['motorway', 'motorway_link', 'trunk', 'trunk_link', 'primary', 'primary_link', 'secondary',
           'secondary_link', 'tertiary', 'tertiary_link', 'unclassified', 'residential', 'living_street', 'service']
MOTORWAY, LINK, SERVICE, BORDER = 0, 1, 13, 14
LOCAL = 10          # daqui para baixo só perto dos carregadores
# km/h sem `maxspeed`. Com ele, uma parte do limite: ninguém vai sempre no máximo.
SPEED = [110, 50, 85, 45, 65, 35, 55, 30, 45, 30, 30, 25, 10, 15]
CELL = 0.01         # ~1 km: a vizinhança de um carregador são 9 quadrículas
FINE = 0.002        # ~200 m: aqui ficam todos os nós, para encaixar o posto na via


def _speed(cls, maxspeed):
    try:
        v = int(str(maxspeed).split(';')[0].split()[0])
    except (ValueError, IndexError):
        return SPEED[cls]
    if not 5 <= v <= 130:
        return SPEED[cls]
    if cls == SERVICE:
        return min(v, SPEED[cls])
    return v * (0.92 if cls in (0, 2) else 0.7)      # fora delas há rotundas e semáforos


def _metres(a, b):
    return math.hypot((a[0] - b[0]) * 110540, (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0])))


def _cell(lat, lon, size):
    return (math.floor(lat / size), math.floor(lon / size))


def _around(cells):
    return {(i + di, j + dj) for i, j in cells for di in (-1, 0, 1) for dj in (-1, 0, 1)}


def _direction(tags, cls):
    """1 = só no sentido da via, -1 = só ao contrário, 0 = os dois."""
    v = tags.get('oneway')
    if v in ('yes', '1', 'true'):
        return 1
    if v == '-1':
        return -1
    if v != 'no' and (cls == MOTORWAY or tags.get('junction') in ('roundabout', 'circular')):
        return 1
    return 0


def _open(tags):
    for k in ('motorcar', 'motor_vehicle', 'vehicle', 'access'):
        if k in tags:
            return tags[k] not in ('no', 'private', 'agricultural', 'forestry', 'delivery', 'emergency', 'military')
    return True


def _label(tags, cls):
    """O que fica escrito em cada troço: a via ("A7") na autoestrada, e na saída
    "número|destinos|vias" ("12|Braga Norte;Estádio|EN 14"), para a placa."""
    if cls == MOTORWAY:
        return next((r.replace(' ', '') for r in tags.get('ref', '').split(';') if r.strip().startswith('A')), '')
    if cls == LINK:
        x = [tags.get(k, '').replace('|', '') for k in ('junction:ref', 'destination', 'destination:ref')]
        return '|'.join(x) if any(x) else ''
    return ''


def _fast(tags):
    """Um carregador do OSM que pode servir de alternativa (MIN_KW ou mais)."""
    if tags.get('amenity') != 'charging_station' and tags.get('man_made') != 'charge_point':
        return False
    kw = [osm_num(tags.get(f'socket:{x}:output'), 'kw') for x in ('type2_combo', 'tesla_supercharger_ccs', 'tesla_supercharger')
          if f'socket:{x}' in tags]
    return any(k is None or k >= MIN_KW for k in kw)


def current(pbf, path=CACHE):
    """True se o grafo guardado foi feito deste extrato, por esta versão."""
    try:
        with gzip.open(path, 'rt', encoding='utf-8') as f:
            data = json.load(f)
        return data.get('v') == VERSION and data.get('fetchedAt', 0) >= os.path.getmtime(pbf)
    except (OSError, EOFError, zlib.error, ValueError):
        return False


def fetch(pbf, path=CACHE):
    """Lê as estradas do extrato e escreve o grafo. Só ficam os nós a que se
    chega e de onde se sai (a maior componente forte): as ilhas e os troços
    soltos saem sozinhos."""
    import osmium
    near = set()
    for o in osmium.FileProcessor(pbf).with_locations().with_filter(osmium.filter.KeyFilter('amenity', 'man_made', 'highway')):
        t = o.tags
        if t.get('highway') != 'services' and not _fast(t):
            continue
        try:
            if o.is_node():
                near.add((o.location.lat, o.location.lon))
            elif o.is_way():
                near |= {(n.location.lat, n.location.lon) for n in o.nodes}
        except osmium.InvalidLocationError:
            continue
    local = _around({_cell(*p, CELL) for p in near})
    fine = _around({_cell(*p, FINE) for p in near})
    cls_of = {c: i for i, c in enumerate(CLASSES)}
    ways, pos, uses = [], {}, Counter()
    for w in osmium.FileProcessor(pbf).with_locations().with_filter(osmium.filter.KeyFilter('highway')):
        if not w.is_way() or w.tags.get('highway') not in cls_of:
            continue
        cls, tags = cls_of[w.tags.get('highway')], dict(w.tags)
        if not _open(tags) or len(w.nodes) < 2:
            continue
        try:
            pts = [(n.ref, n.location.lat, n.location.lon) for n in w.nodes]
        except osmium.InvalidLocationError:
            continue
        if cls >= LOCAL and not any(_cell(la, lo, CELL) in local for _, la, lo in pts):
            continue
        ids = [p[0] for p in pts]
        for i, la, lo in pts:
            pos[i] = (la, lo)
        uses.update(ids)
        uses.update((ids[0], ids[-1]))      # as pontas ficam sempre
        ways.append((ids, cls, _speed(cls, tags.get('maxspeed')), _direction(tags, cls), _label(tags, cls)))
    labels, lab = [''], {'': 0}
    edges = []
    for ids, cls, v, way, text in ways:
        if text not in lab:
            lab[text] = len(labels)
            labels.append(text)
        a, m = ids[0], 0
        for prev, b in zip(ids, ids[1:]):
            m += _metres(pos[prev], pos[b])
            if uses[b] < 2 and _cell(*pos[b], FINE) not in fine:
                continue
            s = m / v * 3.6
            if way >= 0:
                edges.append((a, b, s, m, cls, lab[text]))
            if way <= 0:
                edges.append((b, a, s, m, cls, lab[text]))
            a, m = b, 0
    edges += _borders(edges, pos)
    keep = _component(edges)
    edges = [e for e in edges if e[0] in keep and e[1] in keep]
    order = {n: i for i, n in enumerate(sorted(keep))}
    if len(order) < 100000:
        sys.exit(f'FAIL: só {len(order)} nós de estrada em {pbf}; a cache não é escrita.')
    out = {'v': VERSION, 'fetchedAt': int(time.time()), 'labels': labels,
           'nodes': [[round(pos[n][0], 5), round(pos[n][1], 5)] for n in sorted(keep)],
           'edges': [[order[a], order[b], round(s, 1), round(m), c, t] for a, b, s, m, c, t in edges]}
    # A cache anterior fica até a nova estar completa.
    with gzip.open(path + '.tmp', 'wt', encoding='utf-8', compresslevel=6) as f:
        json.dump(out, f, separators=(',', ':'), ensure_ascii=False)
    os.replace(path + '.tmp', path)
    print(f'{len(order)} nós e {len(edges)} troços de estrada -> {path}')
    return out


def _borders(edges, pos):
    """Na fronteira o extrato acaba e a autoestrada fica sem saída (ou sem
    entrada): um troço de uma hora liga as duas pontas, só para a última área
    de serviço não cair fora do grafo. Nenhum percurso o usa."""
    outs, ins = {e[0] for e in edges}, {e[1] for e in edges}
    ends = {e[1] for e in edges if e[4] <= 2} - outs
    starts = {e[0] for e in edges if e[4] <= 2} - ins
    out = []
    for a in sorted(ends):
        b = min(starts, key=lambda n: _metres(pos[a], pos[n]), default=None)
        if b is not None and _metres(pos[a], pos[b]) < 3000:
            out.append((a, b, 3600, 0, BORDER, 0))
    return out


def _component(edges):
    """A maior componente forte, a partir de um nó de autoestrada."""
    fwd, back = defaultdict(list), defaultdict(list)
    for a, b, *_ in edges:
        fwd[a].append(b)
        back[b].append(a)

    def reach(start, adj):
        seen, todo = {start}, [start]
        while todo:
            for n in adj[todo.pop()]:
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
        return seen

    best, starts = set(), [e[0] for e in edges if e[4] == MOTORWAY]
    for s in starts[::max(1, len(starts) // 20)]:
        if s not in best:
            c = reach(s, fwd) & reach(s, back)
            best = max(best, c, key=len)
        if len(best) * 2 > len(fwd):
            break
    return best


class Roads:
    """O grafo carregado: caminhos mais rápidos, encaixe de um ponto na via."""

    def __init__(self, data):
        self.pos, self.labels = data['nodes'], data['labels']
        self.out = [[] for _ in self.pos]
        self.back = [[] for _ in self.pos]
        for a, b, s, m, c, t in data['edges']:
            self.out[a].append((b, s, m, c, t))
            self.back[b].append((a, s, m, c, t))
        self.grid = defaultdict(list)
        for i, (la, lo) in enumerate(self.pos):
            self.grid[_cell(la, lo, CELL)].append(i)

    def snap(self, lat, lon, reach=500):
        """O nó mais perto de onde um carro está parado. A autoestrada e os
        ramais só servem se não houver mais nada: ninguém carrega na faixa."""
        best = (None, reach + 1000)
        for c in _around({_cell(lat, lon, CELL)}):
            for i in self.grid[c]:
                m = _metres((lat, lon), self.pos[i])
                if m <= reach and m < best[1]:
                    if all(e[3] <= 3 for e in self.out[i]):
                        m += 1000
                    if m < best[1]:
                        best = (i, m)
        return best[0]

    def times(self, start, limit, back=False, classes=None, stop=None):
        """Dijkstra: {nó: (segundos, metros, nó anterior, troço)} até `limit` s.
        `back` corre ao contrário (o tempo até `start`); `classes` limita as
        vias; `stop(troço)` acaba no primeiro troço que sirva, sem o percorrer."""
        adj = self.back if back else self.out
        done, heap = {}, [(0, 0, start, None, None)]
        while heap:
            s, m, n, prev, via = heapq.heappop(heap)
            if n in done:
                continue
            done[n] = (s, m, prev, via)
            for e in adj[n]:
                if stop and stop(e):
                    return done, (n, e)
                if e[0] not in done and s + e[1] <= limit and (classes is None or e[3] in classes):
                    heapq.heappush(heap, (s + e[1], m + e[2], e[0], n, e))
        return (done, None) if stop else done

    def motorway_from(self, node):
        """((nó, troço), (nó, troço)): onde quem sai daqui entra na autoestrada e
        onde a deixou para cá chegar, se for só por ramais e vias de serviço. É
        o que distingue uma área de serviço de autoestrada de uma bomba numa
        nacional ao lado. None se não for."""
        ok = {LINK, SERVICE, 10, 11}
        _, hit = self.times(node, 240, classes=ok, stop=lambda e: e[3] == MOTORWAY)
        _, came = self.times(node, 240, back=True, classes=ok, stop=lambda e: e[3] == MOTORWAY)
        return (hit, came) if hit and came else None

    def ahead(self, node, edge, metres, back=False):
        """(nó, metros) de quem segue a autoestrada em frente: a mesma via
        enquanto houver, depois a que menos vira. `back` segue-a para trás."""
        adj = self.back if back else self.out
        m, seen, ref = 0, {node}, self.labels[edge[4]]
        here, e = node, edge
        while True:
            m += e[2]
            prev, here = here, e[0]
            if m >= metres or here in seen:
                return here, m
            seen.add(here)
            nxt = [x for x in adj[here] if x[3] in (0, 2, 4) and x[0] != prev]
            same = [x for x in nxt if x[3] == MOTORWAY and self.labels[x[4]] == ref]
            if not (same or nxt):
                return here, m
            e = min(same or nxt, key=lambda x: (x[3], self._turn(prev, here, x[0])))

    def ends(self, start, on, came, reach, back=False):
        """Para onde pode ir quem segue a autoestrada (ou de onde pode vir, com
        `back`): um ponto a FAR_KM ou, se ela acaba antes num nó, um por cada
        caminho que sai dele. Só contam os pontos para os quais esta área fica
        em caminho a quem vem de 10 km atrás: se ir direto poupa mais de três
        minutos, passar por aqui seria dar meia volta."""
        far, m = self.ahead(*on, FAR_KM * 1000, back)
        if m >= FAR_KM * 600 or far not in reach:
            return [far]
        done = self.times(far, 2400, back, classes={0, 1, 2, 3})
        behind, _ = self.ahead(*came, 10000, not back)
        seen = self.times(behind, 6600, back)
        if start not in seen:
            return [far]
        out = []
        for n in sorted((n for n, d in done.items() if d[0] >= 1200 and d[3][3] in (0, 2)), key=lambda n: (-done[n][0], n)):
            if n in reach and n in seen and seen[start][0] + reach[n][0] <= seen[n][0] + 180 \
                    and all(_metres(self.pos[n], self.pos[x]) >= 20000 for x in out):
                out.append(n)
            if len(out) == 5:
                break
        return out or [far]

    def _turn(self, a, b, c):
        return _angle(self.bearing(a, b), self.bearing(b, c))

    def bearing(self, a, b):
        (la, lo), (la2, lo2) = self.pos[a], self.pos[b]
        return math.degrees(math.atan2((lo2 - lo) * math.cos(math.radians(la)), la2 - la)) % 360

    def turns_back(self, done, node):
        """O caminho até `node` volta a passar à porta: sai-se mais à frente e
        vem-se para trás pela outra faixa. Ninguém quer essa sugestão."""
        path = [node]
        while done[path[-1]][2] is not None:
            path.append(done[path[-1]][2])
        la0, lo0 = self.pos[path[-1]]
        c = math.cos(math.radians(la0))
        # Em metros, com esta área na origem.
        xy = [((lo - lo0) * 111320 * c, (la - la0) * 111320) for la, lo in (self.pos[n] for n in reversed(path))]
        away = False
        for (x, y), (x2, y2) in zip(xy, xy[1:]):
            dx, dy = x2 - x, y2 - y
            # O ponto do troço mais perto: na autoestrada os nós ficam a quilómetros uns dos outros.
            t = max(0, min(1, -(x * dx + y * dy) / (dx * dx + dy * dy or 1)))
            if away and math.hypot(x + t * dx, y + t * dy) < 500:
                return True
            away = away or math.hypot(x2, y2) > 1500
        return False

    def route(self, done, node):
        """Os troços de `start` até `node`, por ordem."""
        out = []
        while node is not None:
            _, _, prev, via = done[node]
            if via:
                out.append(via)
            node = prev
        return out[::-1]


# ---------------------------------------------------------------- as alternativas

AIR_KM = 70          # procura-se até aqui, em linha reta
FAR_KM = 90          # o ponto, já para lá da alternativa, contra que se mede o desvio
AHEAD_MIN = 40       # minutos de condução até à alternativa
DETOUR_MIN = 15      # minutos a mais no caminho
NEAR = 0.4           # quanto pesa cada minuto de condução até lá, ao ordenar
KEEP = 5             # quantas ficam no modelo: o estado ao vivo escolhe entre elas
MIN_CCS, MIN_KW, GOOD_MIN, MAX_DOWN = 4, 75, 30, 25


def strong(sites):
    """CCS que dão pelo menos MIN_KW a cada carro mesmo com dois ligados."""
    return [c for s in sites for c in chargers_of(s) if c['full'] >= MIN_KW]


def good_place(sites):
    """Um sítio para onde se pode mandar alguém: quatro lugares rápidos ou mais,
    que não costumem estar avariados."""
    r = rate(sites)
    if not r['ccs'] or r['second'] > GOOD_MIN or sum(c['n'] for c in strong(sites)) < MIN_CCS:
        return False
    return _history(sites).get('down', 0) <= MAX_DOWN


def exit_of(roads, route, road):
    """A saída da autoestrada onde vai: {'ref', 'to'} do primeiro ramal depois
    do último troço dela. Vazio se o OSM não diz o que a placa tem escrito."""
    last = max((i for i, e in enumerate(route) if e[3] == MOTORWAY and roads.labels[e[4]] == road), default=None)
    link = next((e for e in route[last + 1:] if roads.labels[e[4]] and e[3] == LINK), None) if last is not None else None
    if not link:
        return {}
    ref, to, via = roads.labels[link[4]].split('|')
    names = [x.strip() for x in (to or via).split(';') if x.strip()]
    return {k: v for k, v in (('ref', ref), ('to', names[:2])) if v}


def _angle(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def heading(deg):
    return 'NESW'[round(deg / 90) % 4]


def stop_name(name):
    """"Área de Serviço de Mangualde (Sul)" -> "Mangualde"."""
    n = re.sub(r'^([ÁA]rea|Estação) de [Ss]er?vi[çc]o\s*(d[aeo]s?\s+)?', '', name or '').strip()
    n = re.sub(r'\s*(-\s*[Ss]entido.*|\([^)]*\)|[NS]\s*/\s*[NS]|[EO]\s*-\s*[EO]|(Norte|Sul)-(Norte|Sul))\s*$', '', n)
    n = re.sub(r'^A\s?\d+\s+', '', n)
    return re.sub(r'\s+(Norte|Sul|Este|Oeste|Nascente|Poente)$', '', n).strip(' -') or (name or '')


def _history(sites):
    """A % do tempo fora de serviço dos locais com CCS (ou de todos, se não há)."""
    h = [s['history'] for s in ([s for s in sites if chargers_of(s)] or sites)
         if (s.get('history') or {}).get('down') is not None]
    if not h:
        return {}
    return {'down': round(sum(x['down'] for x in h) / len(h), 1), 'days': round(max(x.get('days') or 0 for x in h))}


def locations(sites, side_of):
    """Os locais candidatos: o lado da área de serviço, a estação ou o hub do
    modelo, ou o posto sozinho. Só com os postos abertos a todos."""
    loc = defaultdict(list)
    for s in sites:
        if (s.get('region') == 'CONT' and s.get('lat') is not None
                and (s.get('osm') or {}).get('access') in (None, 'yes', 'public', 'permissive')):
            loc[side_of.get(s['id']) or s.get('hub') or s.get('stationArea') or s['id']].append(s)
    return {k: v for k, v in loc.items() if good_place(v)}


def build(sites, areas=(), path=CACHE, max_age=3 * TTL):
    """`motorwayStops`: cada lado de área de serviço com carregadores, e nas
    lentas as alternativas à frente, da que custa menos tempo para a que custa
    mais. None (com aviso) sem o grafo das estradas."""
    try:
        with gzip.open(path, 'rt', encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, EOFError, zlib.error, ValueError) as e:
        print(f'aviso: sem paragens de autoestrada ({path}: {e})')
        return None
    if data.get('v') != VERSION:
        print(f'aviso: sem paragens de autoestrada ({path} é de outra versão)')
        return None
    if time.time() - data.get('fetchedAt', 0) > max_age:
        print('aviso: o grafo das estradas tem mais de 3 semanas')
    roads = Roads(data)
    names = {a['id']: a for a in areas}

    areas_of = defaultdict(list)
    for s in sites:
        pl = next((p for p in s.get('places') or [] if p['type'] == 'services'), None)
        if pl and s.get('lat') is not None and s.get('region') == 'CONT':
            node = roads.snap(s['lat'], s['lon'])
            on = roads.motorway_from(node) if node is not None else None
            if on:
                far, _ = roads.ahead(*on[0], 10000)
                areas_of[pl['osm']].append((s, pl['name'], node, on, roads.bearing(on[0][0], far)))
    stops = []
    for osm, found in sorted(areas_of.items()):
        # O OSM costuma ter um polígono por lado da via. Se um só tem os dois,
        # separam-se pelo sentido em que cada posto entra na autoestrada.
        first = found[0][4]
        halves = [[f for f in found if _angle(f[4], first) <= 90], [f for f in found if _angle(f[4], first) > 90]]
        for half in filter(None, halves):
            ss = [f[0] for f in half]
            _, name, node, on, deg = half[0]
            sid = 'MWS-' + osm[0] + osm.split('/')[1] + (f'-{heading(deg)}' if halves[1] else '')
            stops.append({'id': sid, 'name': stop_name(name), 'road': roads.labels[on[0][1][4]] or None, 'heading': heading(deg),
                          'lat': round(sum(s['lat'] for s in ss) / len(ss), 5), 'lon': round(sum(s['lon'] for s in ss) / len(ss), 5),
                          'sites': sorted(s['id'] for s in ss), **rate(ss), **_history(ss), '_node': node, '_on': on[0], '_from': on[1]})
    side_of = {i: st['id'] for st in stops for i in st['sites']}
    by_stop = {st['id']: st for st in stops}
    good = locations(sites, side_of)
    spot = {}
    for k, ss in good.items():
        best = max(ss, key=lambda s: (sum(c['n'] for c in strong([s])), s['id']))
        n = roads.snap(best['lat'], best['lon'])
        if n is not None:
            spot[k] = (n, best)
    for st in stops:
        if st['tier'] == 'slow':
            alts = (_alternatives(roads, st, good, spot, by_stop, names)
                    or _alternatives(roads, st, good, spot, by_stop, names, back=True))
            if alts:
                st['alternatives'] = alts
    for st in stops:
        del st['_node'], st['_on'], st['_from']
    return stops


def _alternatives(roads, st, good, spot, by_stop, names, back=False):
    """As boas paragens à frente desta (ou, com `back`, antes dela)."""
    here = (st['lat'], st['lon'])
    near = [k for k, (_, s) in spot.items()
            if k != st['id'] and _metres(here, (s['lat'], s['lon'])) <= AIR_KM * 1000]
    if not near:
        return []
    start = st['_node']
    on, came = (st['_from'], st['_on']) if back else (st['_on'], st['_from'])
    reach = roads.times(start, 5400, back)
    near = [k for k in near if spot[k][0] in reach and not roads.turns_back(reach, spot[k][0])]
    best, serves = {}, Counter()
    fars = [f for f in roads.ends(start, on, came, reach, back) if f in reach]
    for far in fars:
        direct = reach[far][0]
        rest = roads.times(far, direct + DETOUR_MIN * 60, not back)
        for k in near:
            n = spot[k][0]
            if n in rest and reach[n][0] <= AHEAD_MIN * 60:
                detour = max(0, reach[n][0] + rest[n][0] - direct)
                if detour <= DETOUR_MIN * 60:
                    best[k] = min(best.get(k, detour), detour)
                    serves[k] += 1
    end = reach.get(roads.ahead(*on, FAR_KM * 1000, back)[0], (1e9,))[0]
    out = []
    for k, detour in best.items():
        n, site = spot[k]
        s, m = reach[n][:2]
        ss, r = good[k], rate(good[k])
        top = strong(ss)
        total = detour / 60 + r['second']
        # Tem de ser melhor do que ficar com alguém à frente.
        if st.get('second') and total >= st['second']:
            continue
        a = {'sites': sorted(x['id'] for x in ss), 'at': site['id'],
             'name': by_stop[k]['name'] if k in by_stop else site.get('city') or (names.get(k) or {}).get('name') or site.get('name'),
             'km': round(m / 1000, 1), 'min': round(s / 60), 'detour': round(detour / 60),
             'charge': r['second'], 'ccs': sum(c['n'] for c in top),
             'kw': max(c['kw'] for c in top), 'minKw': min(c['kw'] for c in top)}
        if back:
            a['before'] = True
        elif serves[k] < len(fars) and s > end:
            a['fork'] = True        # a via acaba num nó: só serve a quem for para esse lado
        if k in by_stop:
            a['stop'] = k
        elif not back:
            a['exit'] = exit_of(roads, roads.route(reach, n), st['road'])
        # O mesmo tempo a mais perto vale mais: quem precisa de carregar não tem folga.
        out.append((total + s / 60 * NEAR, k, {x: v for x, v in a.items() if v not in (None, {})}))
    out.sort(key=lambda x: x[:2])
    return [x[2] for x in out[:KEEP]]


# ---------------------------------------------------------------- o site

def sketch(outline, roads, scale=143):
    """O mapa pequeno da Rede, em caminhos de SVG: o continente e as
    autoestradas, numa grelha grossa para caber em poucos KB. `k`, `c`, `lon` e
    `lat` são a projeção, para a página pôr os pontos no mesmo sítio."""
    lon0, lat0, c = -9.62, 42.22, 0.769

    def xy(lon, lat):
        return (lon - lon0) * c * scale, (lat0 - lat) * scale

    def path(pts, end=''):
        # Passos relativos: metade do tamanho das coordenadas absolutas.
        return (f'M{pts[0][0]} {pts[0][1]}l' + ' '.join(f'{b[0] - a[0]} {b[1] - a[1]}' for a, b in zip(pts, pts[1:])) + end).replace(' -', '-')

    # O contorno vem por município, com fronteiras que não coincidem. A esta
    # escala chega a costa oeste e a fronteira leste de cada faixa horizontal.
    span = {}
    for ring in outline:
        pts = [xy(*p) for p in ring]
        for (x, y), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            lo, hi = sorted((y, y2))
            for row in range(math.ceil(lo / 2), math.floor(hi / 2) + 1):
                at = x if y == y2 else x + (x2 - x) * (row * 2 - y) / (y2 - y)
                a, b = span.get(row, (at, at))
                span[row] = (min(a, at), max(b, at))
    rows = sorted(span)
    land = path([(round(span[r][0]), r * 2) for r in rows] + [(round(span[r][1]), r * 2) for r in reversed(rows)], 'z')
    # As duas faixas caem na mesma quadrícula: cada ligação desenha-se uma vez.
    seen, lines = set(), []
    for cls, line in roads:
        if cls != 0 or line[0] < -9.7 or line[1] < 36.8:
            continue
        q = []
        for lon, lat in zip(line[::2], line[1::2]):
            x, y = xy(lon, lat)
            n = (round(x / 2) * 2, round(y / 2) * 2)
            if not q or n != q[-1]:
                q.append(n)
        run = []
        for a, b in zip(q, q[1:]):
            if frozenset((a, b)) in seen:
                if len(run) > 1:
                    lines.append(run)
                run = []
                continue
            seen.add(frozenset((a, b)))
            run = run + [b] if run else [a, b]
        if len(run) > 1:
            lines.append(run)
    return {'land': land, 'roads': ''.join(map(path, lines)),
            'k': scale, 'c': c, 'lon': lon0, 'lat': lat0}


def site_payload(model, outline='assets/pt_outline.json', basemap='assets/pt_basemap.json'):
    """O `motorway` do stats.json: a lista do modelo tal como está e o mapa
    pequeno. None se o modelo não a tem (uma corrida sem o extrato do OSM)."""
    if not model.get('motorwayStops'):
        return None
    with open(outline, encoding='utf-8') as f:
        land = json.load(f)['outline']['mainland']
    with open(basemap, encoding='utf-8') as f:
        roads = json.load(f)['roads']
    return {'stops': model['motorwayStops'], 'map': sketch(land, roads)}


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('uso: python scripts/motorway_stops.py <extrato.osm.pbf>')
    if current(sys.argv[1]):
        print(f'{CACHE} já é deste extrato')
    else:
        fetch(sys.argv[1])
