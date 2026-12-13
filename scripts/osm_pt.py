"""OSM de Portugal: bootstrap pelo PBF do Geofabrik + diffs de replicação.

Substitui o dump do avataranedotas/umap_postos (12-26 h de atraso) por um
Cópia própria do OSM de Portugal, atualizada ao minuto. O estado guarda os elementos com tags de
carregamento que estão em Portugal (polígono de assets/pt_area.json, o mesmo
recorte do PBF do Geofabrik) e os nós referenciados pelas ways mantidas, para a
geometria sobreviver aos diffs.

O export tem o mesmo formato do dump do Alexandre (JSON da Overpass:
{"elements": [...]}) para o osm_umap.py não mudar. Só nós e ways: é o que o
osm_umap.py consome, e as relations de carregamento são raras (1 em 24 h no
spike).

Uso (da raiz do repo):
  python scripts/osm_pt.py bootstrap --pbf data/geofabrik/portugal.osm.pbf
  python scripts/osm_pt.py update
  python scripts/osm_pt.py export --out data/umap_cache/osm_pt.json
  python scripts/osm_pt.py status

  bootstrap  lê o PBF (pyosmium só aqui), filtra a área e grava o estado
  update     aplica os diffs de replicação em falta e grava o estado
  export     converte o estado no JSON da Overpass que o osm_umap.py lê
  status     imprime sequência, idade e contagens do estado

Sem estado, corrompido ou atrasado mais de --max-diffs minutos, o update recusa
e pede um bootstrap novo (o PBF do Geofabrik já está em cache no refresh.yml).
"""
import argparse
import gzip
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AREA = os.path.join(ROOT, 'assets', 'pt_area.json')
STATE = 'data/umap_cache/osm_pt_state.json'
REPLICATION = 'https://planet.openstreetmap.org/replication/minute'
OSM_API = 'https://api.openstreetmap.org/api/0.6'
USER_AGENT = 'nap-dashboard/1.0 (OSM PT; github.com/CarregaErvilhas/nap-dashboard)'

# As mesmas tags de carregamento da query do umap_postos e do osm_umap.py.
CHARGER_TAGS = {
    'amenity': 'charging_station',
    'construction:amenity': 'charging_station',
    'disused:amenity': 'charging_station',
    'removed:amenity': 'charging_station',
    'man_made': 'charge_point',
    'construction:man_made': 'charge_point',
    'disused:man_made': 'charge_point',
    'removed:man_made': 'charge_point',
}


def is_charger(tags):
    return any(tags.get(k) == v for k, v in CHARGER_TAGS.items())


# --- Filtro de área ---------------------------------------------------------

class Outline:
    """Área de Portugal: o polígono de recorte do Geofabrik (assets/pt_area.json).

    É o mesmo polígono com que o PBF de Portugal é cortado, por isso o estado do
    bootstrap e os diffs usam exatamente o mesmo critério. Cobre a costa (e os
    pontões, que a CAOP deixa de fora) e não apanha Espanha nem o mar alto entre
    ilhas. Regra par-ímpar, como osm_places.inside."""

    def __init__(self, path=AREA):
        with open(path) as fh:
            data = json.load(fh)
        self.rings = [[(float(p[0]), float(p[1])) for p in data['ring']]]

    def contains(self, lon, lat):
        for ring in self.rings:
            if len(ring) < 4:
                continue
            hit = False
            for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
                if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
                    hit = not hit
            if hit:
                return True
        return False


# --- Estado ----------------------------------------------------------------

def new_state(sequence, timestamp, source, elements):
    return {'sequence': sequence, 'timestamp': timestamp, 'source': source,
            'saved_at': now_iso(), 'elements': elements}


def now_iso():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def load_state(path):
    with open(path) as fh:
        return json.load(fh)


def save_state(state, path):
    """Escrita atómica: um leitor nunca vê um estado a meio."""
    d = os.path.dirname(path) or '.'
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=d, prefix='.osm_pt_state.')
    try:
        with os.fdopen(fd, 'w') as fh:
            json.dump(state, fh, ensure_ascii=False, separators=(',', ':'))
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def prune(elements):
    """Nós sem tags que nenhuma way mantida referencia deixam de ocupar espaço."""
    refs = set()
    for key, el in elements.items():
        if key.startswith('way/'):
            refs.update(el.get('nodes', ()))
    dead = [k for k, el in elements.items()
            if k.startswith('node/') and 'tags' not in el and int(k.split('/')[1]) not in refs]
    for k in dead:
        del elements[k]
    return len(dead)


# --- Bootstrap -------------------------------------------------------------

def bootstrap(pbf, outline, source=None):
    """Lê o PBF e devolve (elements, timestamp). O pyosmium só é usado aqui."""
    import osmium  # no caminho bootstrap, como o osm_places.py

    wanted = list(CHARGER_TAGS.items())
    fp = (osmium.FileProcessor(pbf)
          .with_locations()
          .with_filter(osmium.filter.TagFilter(*wanted)))
    elements = {}
    kept = Counter()
    for o in fp:
        tags = {t.k: t.v for t in o.tags}
        if not is_charger(tags):
            continue
        if o.is_node():
            if not outline.contains(o.location.lon, o.location.lat):
                continue
            elements[f'node/{o.id}'] = {'v': o.version, 'lat': o.location.lat,
                                        'lon': o.location.lon, 'tags': tags}
            kept['nodes'] += 1
        elif o.is_way():
            nodes = [nr.ref for nr in o.nodes]
            coords = [(nr.location.lon, nr.location.lat) for nr in o.nodes if nr.location.valid()]
            if not any(outline.contains(lon, lat) for lon, lat in coords):
                continue
            elements[f'way/{o.id}'] = {'v': o.version, 'nodes': nodes, 'tags': tags}
            for nr in o.nodes:
                if nr.location.valid():
                    elements.setdefault(f'node/{nr.ref}', {
                        'v': 0, 'lat': nr.location.lat, 'lon': nr.location.lon})
            kept['ways'] += 1
    header = osmium.io.Reader(pbf).header()
    timestamp = header.get('osmosis_replication_timestamp') or header.get('timestamp') or None
    print(f'bootstrap: {kept["nodes"]} nós e {kept["ways"]} ways de carregamento em PT '
          f'(estado {len(elements)} elementos, header {timestamp})')
    return elements, timestamp


# --- Replicação ------------------------------------------------------------

def fetch(url, retries=3, timeout=120):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 404 and attempt + 1 < retries:
                time.sleep(5)  # a sequência ainda pode estar a ser publicada
                continue
            raise
        except OSError as e:
            last = e
            if attempt + 1 < retries:
                time.sleep(5 * (attempt + 1))
    raise last


def parse_state_txt(text):
    """state.txt da replicação: comentários com # e propriedades escapadas (\\:)."""
    props = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        k, _, v = line.partition('=')
        props[k] = v.replace('\\:', ':').replace('\\=', '=')
    return int(props['sequenceNumber']), props['timestamp']


def latest_state(base=REPLICATION):
    return parse_state_txt(fetch(f'{base}/state.txt').decode())


def diff_url(base, seq):
    n = f'{seq:09d}'
    return f'{base}/{n[:3]}/{n[3:6]}/{n[6:]}.osc.gz'


def state_url(base, seq):
    n = f'{seq:09d}'
    return f'{base}/{n[:3]}/{n[3:6]}/{n[6:]}.state.txt'


def sequence_at(timestamp, base=REPLICATION):
    """Última sequência de replicação com timestamp <= ao dado (busca binária).

    O header do PBF do Geofabrik traz a sequência dele, não a do planeta; só o
    timestamp é comparável. ~23 pedidos, uma vez por bootstrap."""
    latest, _ = latest_state(base)
    target = timestamp.rstrip('Z')
    lo, hi = 1, latest
    while lo < hi:
        mid = (lo + hi + 1) // 2
        _, ts = parse_state_txt(fetch(state_url(base, mid)).decode())
        if ts.rstrip('Z') <= target:
            lo = mid
        else:
            hi = mid - 1
    return lo


# --- Apply -----------------------------------------------------------------

def parse_change(raw):
    """Elementos de um osmChange, pela ordem do documento. Suporta .osc e .osc.gz.

    Um osmChange pode ter mais do que um bloco da mesma ação (create, modify,
    create...): itera-se cada bloco, nunca só o primeiro.
    """
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    root = ET.fromstring(raw)
    for block in root:
        if block.tag not in ('create', 'modify', 'delete'):
            continue
        for el in block:
            yield block.tag, el


def tags_of(el):
    return {t.get('k'): t.get('v') for t in el.findall('tag')}


def fetch_nodes(ids):
    """Coordenadas em falta via API do OSM (lotes de 50).

    None quando nenhum lote respondeu (API em baixo): quem chama não pode
    decidir e tem de repetir. Um dicionário (mesmo parcial) quando houve resposta.
    """
    out = {}
    ids = [i for i in ids if i]
    answered = False
    for i in range(0, len(ids), 50):
        url = f'{OSM_API}/nodes?nodes={",".join(str(n) for n in ids[i:i + 50])}'
        try:
            root = ET.fromstring(fetch(url))
        except (OSError, ET.ParseError):
            continue
        answered = True
        for node in root.findall('node'):
            # Um nó apagado vem com visible="false" e sem coordenadas.
            if node.get('visible') == 'false' or node.get('lon') is None or node.get('lat') is None:
                continue
            out[int(node.get('id'))] = (float(node.get('lon')), float(node.get('lat')))
    return out if answered else None


class IncompleteWay(Exception):
    """Uma way sem geometria nenhuma e sem resposta da API: não se decide."""


def recheck_moved(elements, outline, moved):
    """Uma way não é editada quando um nó dela se move.

    Se todos os nós conhecidos saíram de PT, a way fica inativa no estado (fora
    do export, mas com tags e geometria) para poder voltar se um nó regressar.
    Devolve quantas ficaram inativas agora."""
    if not moved:
        return 0
    deactivated = 0
    for key, way in elements.items():
        if not key.startswith('way/') or not moved.intersection(way['nodes']):
            continue
        known = [(elements[f'node/{n}']['lon'], elements[f'node/{n}']['lat'])
                 for n in way['nodes'] if f'node/{n}' in elements]
        complete = all(f'node/{n}' in elements for n in way['nodes'])
        if any(outline.contains(lon, lat) for lon, lat in known):
            way.pop('inactive', None)
        elif complete and known and not way.get('inactive'):
            way['inactive'] = True
            deactivated += 1
    return deactivated


def apply_change(elements, raw, outline, node_fetch=fetch_nodes):
    """Aplica um osmChange ao dicionário do estado (mutação), devolve contagens.

    Idempotente pela version: repetir um diff já aplicado não muda nada. Um
    delete vem sem tags e só pode ser casado por id contra o estado."""
    stats = Counter()
    moved = set()
    for action, el in parse_change(raw):
        kind = el.tag
        key = f'{kind}/{el.get("id")}'
        version = int(el.get('version') or 0)
        tags = tags_of(el)
        if action == 'delete':
            if key in elements:
                del elements[key]
                stats['deleted'] += 1
            else:
                stats['deleted_unseen'] += 1
            continue
        old = elements.get(key)
        if old is not None and old['v'] >= version:
            stats['stale'] += 1
            continue
        if kind == 'node':
            lon, lat = float(el.get('lon')), float(el.get('lat'))
            if is_charger(tags):
                if outline.contains(lon, lat):
                    elements[key] = {'v': version, 'lat': lat, 'lon': lon, 'tags': tags}
                    stats['kept'] += 1
                else:
                    # fora de PT: perde as tags, mas as coordenadas ficam enquanto
                    # uma way mantida o referenciar (o prune no fim do diff decide).
                    if old is not None:
                        old.pop('tags', None)
                        old.update({'v': version, 'lat': lat, 'lon': lon})
                        moved.add(int(el.get('id')))
                    stats['outside'] += 1
            elif old is not None:
                # nó de geometria de uma way: perde as tags e só mudam as coordenadas
                old.pop('tags', None)
                old.update({'v': version, 'lat': lat, 'lon': lon})
                moved.add(int(el.get('id')))
                stats['moved'] += 1
            elif outline.contains(lon, lat):
                # sem tags: fica só como geometria até ao prune do fim do diff (pode
                # ser um nó de uma way que vem no mesmo bloco, antes ou depois)
                elements[key] = {'v': version, 'lat': lat, 'lon': lon}
                stats['geometry'] += 1
        elif kind == 'way':
            if not is_charger(tags):
                if key in elements:
                    del elements[key]
                    stats['dropped'] += 1
                continue
            nodes = [int(nd.get('ref')) for nd in el.findall('nd')]
            coords = {int(k.split('/')[1]): (e['lon'], e['lat'])
                      for k, e in elements.items()
                      if k.startswith('node/') and 'lon' in e}
            missing = [n for n in nodes if n not in coords]
            failed = False
            if missing:
                got = node_fetch(missing)
                failed = got is None
                coords.update(got or {})
            inside = any(outline.contains(lon, lat) for lon, lat in
                         (coords[n] for n in nodes if n in coords))
            if inside:
                # chega um nó dentro: a way é de PT mesmo que falte geometria
                elements[key] = {'v': version, 'nodes': nodes, 'tags': tags}
                for n in nodes:
                    if n in coords:
                        elements.setdefault(f'node/{n}', {'v': 0, 'lon': coords[n][0],
                                                          'lat': coords[n][1]})
                stats['kept'] += 1
            elif all(n in coords for n in nodes):
                if key in elements:
                    del elements[key]
                stats['outside'] += 1
            elif failed:
                # sem resposta da API e sem nenhum nó dentro não dá para decidir:
                # falha o update (sem checkpoint) para o diff ser repetido
                raise IncompleteWay(f'way/{el.get("id")}: sem coordenadas para {len(missing)} nós')
            else:
                # a API respondeu mas não conhece alguns nós: não apaga uma
                # decisão anterior com geometria a menos
                stats['incomplete'] += 1
        else:
            stats['relations_ignored'] += 1
    stats['ways_deactivated'] = recheck_moved(elements, outline, moved)
    stats['pruned'] = prune(elements)
    return stats


def update(state, base=REPLICATION, max_diffs=2000, outline=None):
    """Aplica os diffs em falta. Devolve as contagens totais.

    Só avança `sequence` depois de aplicar; um erro a meio deixa o estado velho
    e a próxima corrida re-aplica (idempotente pela version)."""
    outline = outline or Outline()
    latest, latest_ts = latest_state(base)
    start = state['sequence']
    if latest <= start:
        print(f'sem diffs novos (sequência {start})')
        return Counter()
    gap = latest - start
    if gap > max_diffs:
        print(f'FAIL: {gap} diffs em atraso (>{max_diffs}); faz bootstrap com o PBF '
              f'do Geofabrik em vez de os aplicar um a um.', file=sys.stderr)
        sys.exit(3)  # código próprio: o workflow faz bootstrap só neste caso
    stats = Counter()
    for seq in range(start + 1, latest + 1):
        stats.update(apply_change(state['elements'], fetch(diff_url(base, seq)), outline))
        state['sequence'] = seq
        if seq % 100 == 0 or seq == latest:
            print(f'  {seq - start}/{gap} diffs, {len(state["elements"])} elementos')
    state['timestamp'] = latest_ts
    state['saved_at'] = now_iso()
    return stats


# --- Export ----------------------------------------------------------------

def export_elements(elements):
    """JSON da Overpass como o do umap_postos: nós (com ou sem tags) e ways.

    As ways inativas (saíram de PT por movimento de nós) ficam no estado mas não
    saem, e os nós que só elas referenciam também não."""
    active_refs = set()
    for key, el in elements.items():
        if key.startswith('way/') and not el.get('inactive'):
            active_refs.update(el.get('nodes', ()))
    out = []
    for key, el in elements.items():
        kind, sid = key.split('/')
        if kind == 'way' and el.get('inactive'):
            continue
        if kind == 'node' and 'tags' not in el and int(sid) not in active_refs:
            continue
        item = {'type': kind, 'id': int(sid), 'version': el['v']}
        if kind == 'node':
            item.update({'lat': el['lat'], 'lon': el['lon']})
        else:
            item['nodes'] = el['nodes']
        if 'tags' in el:
            item['tags'] = el['tags']
        out.append(item)
    out.sort(key=lambda e: (e['type'], e['id']))
    return out


# --- CLI -------------------------------------------------------------------

def cmd_bootstrap(args):
    outline = Outline()
    elements, timestamp = bootstrap(args.pbf, outline)
    if not timestamp:
        sys.exit('FAIL: o PBF não traz osmosis_replication_timestamp; sem âncora '
                 'para os diffs.')
    seq = sequence_at(timestamp, args.replication)
    save_state(new_state(seq, timestamp, f'geofabrik:{os.path.basename(args.pbf)}', elements),
               args.state)
    print(f'estado gravado em {args.state}: sequência {seq} ({timestamp})')


def cmd_update(args):
    state = load_state(args.state)
    stats = update(state, args.replication, args.max_diffs)
    save_state(state, args.state)
    print(f'sequência {state["sequence"]} ({state["timestamp"]}); {len(state["elements"])} elementos')
    if stats:
        print(' '.join(f'{k}={v}' for k, v in sorted(stats.items()) if v))


def cmd_export(args):
    state = load_state(args.state)
    out = {'elements': export_elements(state['elements'])}
    os.makedirs(os.path.dirname(args.out) or '.', exist_ok=True)
    with open(args.out, 'w') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
    tagged = sum(1 for e in out['elements'] if 'tags' in e)
    print(f'{tagged} elementos com tags ({len(out["elements"])} no total) em {args.out}')


def cmd_status(args):
    state = load_state(args.state)
    elements = state['elements']
    tagged = sum(1 for e in elements.values() if 'tags' in e)
    kinds = Counter(k.split('/')[0] for k, e in elements.items() if 'tags' in e)
    print(f'sequência {state["sequence"]} em {state["timestamp"]} (gravado {state.get("saved_at")})')
    print(f'{tagged} com tags {dict(kinds)}; {len(elements)} elementos no total')


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--state', default=STATE, help=f'estado (default {STATE})')
    sub = p.add_subparsers(dest='cmd', required=True)

    b = sub.add_parser('bootstrap', help='ler o PBF do Geofabrik e criar o estado')
    b.add_argument('--pbf', required=True)
    b.add_argument('--replication', default=REPLICATION)
    b.set_defaults(func=cmd_bootstrap)

    u = sub.add_parser('update', help='aplicar os diffs de replicação em falta')
    u.add_argument('--replication', default=REPLICATION)
    u.add_argument('--max-diffs', type=int, default=2000,
                   help='acima disto pede bootstrap em vez de aplicar (default 2000)')
    u.set_defaults(func=cmd_update)

    e = sub.add_parser('export', help='escrever o JSON da Overpass para o osm_umap.py')
    e.add_argument('--out', default='data/umap_cache/osm_pt.json')
    e.set_defaults(func=cmd_export)

    s = sub.add_parser('status', help='resumo do estado')
    s.set_defaults(func=cmd_status)

    args = p.parse_args(argv)
    args.func(args)


if __name__ == '__main__':
    main()
