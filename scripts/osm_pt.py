"""OSM de Portugal: bootstrap pelo PBF do Geofabrik + diffs de replicação.

Substitui o dump do avataranedotas/umap_postos (12-26 h de atraso) por uma
cópia própria do OSM de Portugal, atualizada ao minuto. O estado guarda os
elementos com tags de carregamento que estão em Portugal (polígono de
assets/pt_area.json, o mesmo recorte do PBF do Geofabrik) e os nós
referenciados pelas ways mantidas, para a geometria sobreviver aos diffs.

O export tem o mesmo formato do dump do Alexandre (JSON da Overpass:
{"elements": [...]}) para o osm_umap.py e os restantes consumidores não
mudarem. Só nós e ways: é o que o pipeline consome, e as relations de
carregamento são raras (1 em 24 h no spike).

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
import datetime as dt
import http.client
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

from feed_safe import TooBig, gunzip_capped

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AREA = os.path.join(ROOT, 'assets', 'pt_area.json')
STATE = 'data/umap_cache/osm_pt_state.json'
REPLICATION = 'https://planet.openstreetmap.org/replication/minute'
OSM_API = 'https://api.openstreetmap.org/api/0.6'
USER_AGENT = 'nap-dashboard/1.0 (OSM PT; github.com/CarregaErvilhas/nap-dashboard)'

# Tetos de segurança para downloads e diffs descomprimidos (alinhado com feed_safe.py).
MAX_HTTP_BODY = 64 * 1024 * 1024
MAX_OSC_BYTES = 256 * 1024 * 1024
# Folga em graus fora da bbox de PT para sondar ways desconhecidas (~50 km).
OUTLINE_NEAR_PAD = 0.5
# Margem de sobreposição (em diffs de 1 min) ao ancorar o bootstrap no planeta:
# o apply é idempotente pela version, por isso repetir 5 min garante zero lacunas.
BOOTSTRAP_OVERLAP = 5
# Mínimo de elementos com tags num bootstrap válido (Portugal tem >13 000).
MIN_BOOTSTRAP_ELEMENTS = 1000
NODE_FETCH_BATCH = 100

# Tags de carregamento consumidas pelo osm_umap.py, osm_tags.py, station_areas.py
# e osm_planned.py (inclui planned:/proposed: além das do dump umap_postos).
CHARGER_TAGS = {
    'amenity': 'charging_station',
    'construction:amenity': 'charging_station',
    'planned:amenity': 'charging_station',
    'proposed:amenity': 'charging_station',
    'disused:amenity': 'charging_station',
    'removed:amenity': 'charging_station',
    'man_made': 'charge_point',
    'construction:man_made': 'charge_point',
    'planned:man_made': 'charge_point',
    'proposed:man_made': 'charge_point',
    'disused:man_made': 'charge_point',
    'removed:man_made': 'charge_point',
}


# O que a página "Por confirmar" mostra com a data da última edição (to_confirm.py).
WATCHED = ('construction:', 'planned:', 'proposed:', 'disused:')


def watched(tags):
    return 'fixme' in tags or any(k.startswith(WATCHED) for k in tags)


def is_charger(tags):
    return any(tags.get(k) == v for k, v in CHARGER_TAGS.items())


# --- Filtro de área ---------------------------------------------------------

class Outline:
    """Área de Portugal: o polígono de recorte do Geofabrik (assets/pt_area.json).

    É o mesmo polígono com que o PBF de Portugal é cortado, por isso o estado do
    bootstrap e os diffs usam exatamente o mesmo critério. Cobre a costa (e os
    pontões, que a CAOP deixa de fora) e não apanha Espanha nem o mar alto entre
    ilhas. Regra par-ímpar com pré-filtro pela bounding box."""

    def __init__(self, path=AREA):
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
        ring = [(float(p[0]), float(p[1])) for p in data['ring']]
        self.rings = [ring]
        self._edges = []
        lons, lats = [], []
        for r in self.rings:
            if len(r) < 4:
                continue
            pts = r[:-1] if r[0] == r[-1] else r
            edges = tuple(
                (x1, y1, x2, y2)
                for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1])
                if y1 != y2
            )
            self._edges.append(edges)
            lons.extend(p[0] for p in pts)
            lats.extend(p[1] for p in pts)
        if lons:
            self.bbox = (min(lons), min(lats), max(lons), max(lats))
        else:
            self.bbox = (0.0, 0.0, -1.0, -1.0)

    def near(self, lon, lat, pad=OUTLINE_NEAR_PAD):
        x0, y0, x1, y1 = self.bbox
        return x0 - pad <= lon <= x1 + pad and y0 - pad <= lat <= y1 + pad

    def contains(self, lon, lat):
        x0, y0, x1, y1 = self.bbox
        if not (x0 <= lon <= x1 and y0 <= lat <= y1):
            return False
        for edges in self._edges:
            hit = False
            for ax, ay, bx, by in edges:
                if (ay > lat) != (by > lat) and lon < (bx - ax) * (lat - ay) / (by - ay) + ax:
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


def parse_iso(value):
    t = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def load_state(path):
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def save_json_atomic(obj, path, sort_keys=False):
    """Escrita atómica: um leitor nunca vê um ficheiro a meio."""
    d = os.path.dirname(path) or '.'
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=d, prefix='.osm_pt.')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as fh:
            json.dump(obj, fh, ensure_ascii=False, separators=(',', ':'), sort_keys=sort_keys)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def save_state(state, path):
    save_json_atomic(state, path)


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

def bootstrap(pbf, outline):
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
            if not o.location.valid() or not outline.contains(o.location.lon, o.location.lat):
                continue
            elements[f'node/{o.id}'] = {'v': o.version, 'lat': o.location.lat,
                                        'lon': o.location.lon, 'tags': tags,
                                        't': o.timestamp.strftime('%Y-%m-%dT%H:%M:%SZ')}
            kept['nodes'] += 1
        elif o.is_way():
            nodes = [nr.ref for nr in o.nodes]
            coords = [(nr.location.lon, nr.location.lat) for nr in o.nodes if nr.location.valid()]
            if not any(outline.contains(lon, lat) for lon, lat in coords):
                continue
            elements[f'way/{o.id}'] = {'v': o.version, 'nodes': nodes, 'tags': tags,
                                       't': o.timestamp.strftime('%Y-%m-%dT%H:%M:%SZ')}
            for nr in o.nodes:
                if nr.location.valid():
                    elements.setdefault(f'node/{nr.ref}', {
                        'v': 0, 'lat': nr.location.lat, 'lon': nr.location.lon})
            kept['ways'] += 1
    with osmium.io.Reader(pbf) as reader:
        header = reader.header()
    timestamp = header.get('osmosis_replication_timestamp') or header.get('timestamp') or None
    print(f'bootstrap: {kept["nodes"]} nós e {kept["ways"]} ways de carregamento em PT '
          f'(estado {len(elements)} elementos, header {timestamp})')
    return elements, timestamp


# --- Replicação ------------------------------------------------------------

def _retry_delay(err, attempt):
    if isinstance(err, urllib.error.HTTPError) and err.code == 429:
        ra = err.headers.get('Retry-After') if err.headers else None
        if ra and ra.isdigit():
            return min(max(int(ra), 1), 60)
    return 5 * (attempt + 1)


def fetch(url, retries=3, timeout=120, retry_404=False, max_bytes=MAX_HTTP_BODY):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read(max_bytes + 1)
                if len(body) > max_bytes:
                    raise TooBig(f'{url}: resposta passa de {max_bytes} bytes')
                if getattr(r, 'length', None):
                    raise http.client.IncompleteRead(body, r.length)
                return body
        except urllib.error.HTTPError as e:
            last = e
            try:
                e.close()
            except Exception:
                pass
            retryable = e.code in (429, 500, 502, 503, 504) or (retry_404 and e.code == 404)
            if retryable and attempt + 1 < retries:
                time.sleep(_retry_delay(e, attempt))
                continue
            raise
        except TooBig:
            raise
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError) as e:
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


def sequence_at(timestamp, base=REPLICATION, overlap=BOOTSTRAP_OVERLAP):
    """Última sequência de replicação com timestamp <= ao dado, menos `overlap`.

    O header do PBF do Geofabrik traz a sequência dele, não a do planeta; só o
    timestamp é comparável. Pesquisa exponencial para trás a partir de `latest`
    seguida de busca binária (~12 pedidos em vez de ~23, sem tocar em ficheiros
    de 2012). A margem de sobreposição garante zero lacunas na fronteira do PBF."""
    latest, latest_ts = latest_state(base)
    target = parse_iso(timestamp)
    if parse_iso(latest_ts) <= target:
        return max(1, latest - overlap)
    hi = latest
    step = 64
    lo = max(1, latest - step)
    while lo > 1:
        _, ts = parse_state_txt(fetch(state_url(base, lo)).decode())
        if parse_iso(ts) <= target:
            break
        hi = lo
        step *= 2
        lo = max(1, latest - step)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        _, ts = parse_state_txt(fetch(state_url(base, mid)).decode())
        if parse_iso(ts) <= target:
            lo = mid
        else:
            hi = mid - 1
    return max(1, lo - overlap)


# --- Apply -----------------------------------------------------------------

def parse_change(raw):
    """Elementos de um osmChange, pela ordem do documento. Suporta .osc e .osc.gz.

    Um osmChange pode ter mais do que um bloco da mesma ação (create, modify,
    create...): itera-se cada bloco, nunca só o primeiro.
    """
    if raw[:2] == b'\x1f\x8b':
        raw = gunzip_capped(raw, MAX_OSC_BYTES)
    elif len(raw) > MAX_OSC_BYTES:
        raise TooBig(f'osmChange passa de {MAX_OSC_BYTES} bytes')
    root = ET.fromstring(raw)
    for block in root:
        if block.tag not in ('create', 'modify', 'delete'):
            continue
        for el in block:
            yield block.tag, el


def tags_of(el):
    return {t.get('k'): t.get('v') for t in el.findall('tag')}


def _fetch_nodes_batch(batch):
    """Obtém um lote de nós da API do OSM. Devolve dict ou None se a API falhou.

    A API devolve 404 se algum id do lote nunca existiu (ou foi redigido):
    divide-se o lote para um id inexistente não esconder os restantes.
    """
    url = f'{OSM_API}/nodes?nodes={",".join(str(n) for n in batch)}'
    try:
        raw = fetch(url, retry_404=False)
    except urllib.error.HTTPError as e:
        try:
            e.close()
        except Exception:
            pass
        if e.code in (404, 410):
            if len(batch) == 1:
                return {}
            mid = len(batch) // 2
            left = _fetch_nodes_batch(batch[:mid])
            if left is None:
                return None
            right = _fetch_nodes_batch(batch[mid:])
            if right is None:
                return None
            left.update(right)
            return left
        return None
    except (OSError, http.client.HTTPException, TooBig):
        return None
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return None
    out = {}
    for node in root.findall('node'):
        # Um nó apagado vem com visible="false" e sem coordenadas.
        if node.get('visible') == 'false' or node.get('lon') is None or node.get('lat') is None:
            continue
        out[int(node.get('id'))] = (
            float(node.get('lon')),
            float(node.get('lat')),
            int(node.get('version') or 0),
        )
    return out


def fetch_nodes(ids):
    """Coordenadas e versão em falta via API do OSM (lotes de 100).

    Devolve dict {id: (lon, lat, version)}, ou None se algum lote falhou
    transitoriamente (rede, 429, 5xx): quem chama não decide e repete o diff.
    """
    unique = list(dict.fromkeys(i for i in ids if i))
    if not unique:
        return {}
    out = {}
    for i in range(0, len(unique), NODE_FETCH_BATCH):
        got = _fetch_nodes_batch(unique[i:i + NODE_FETCH_BATCH])
        if got is None:
            return None
        out.update(got)
    return out


def _unpack_coord(val):
    if len(val) == 2:
        return (val[0], val[1], 0)
    return val


class IncompleteWay(Exception):
    """Uma way com geometria em falta e sem resposta da API: não se decide."""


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


def stamp(el, when):
    if when:
        el['t'] = when


def apply_change(elements, raw, outline, node_fetch=fetch_nodes):
    """Aplica um osmChange ao dicionário do estado (mutação atómica por diff).

    Idempotente pela version (incluindo deletes): repetir um diff já aplicado
    não muda nada. Processa nós antes de ways (suporta ways antes dos seus nós
    no mesmo diff), guarda coordenadas de todos os nós do diff para evitar
    pedidos à API em ways criadas fora de PT, e sonda um único nó por way
    desconhecida antes de pedir o resto da geometria."""
    stats = Counter()
    node_ops = []
    way_ops = []
    moved = set()
    stamps = {}   # 'node/1', versão -> data da edição (os diffs antigos podem não a ter)
    for action, el in parse_change(raw):
        kind = el.tag
        if el.get('timestamp'):
            stamps[f"{kind}/{el.get('id')}", int(el.get('version') or 0)] = el.get('timestamp')
        if kind == 'node':
            nid = int(el.get('id'))
            version = int(el.get('version') or 0)
            if action == 'delete':
                node_ops.append((action, nid, version, None, None, None))
            else:
                node_ops.append((action, nid, version,
                                 float(el.get('lon')), float(el.get('lat')), tags_of(el)))
        elif kind == 'way':
            wid = int(el.get('id'))
            version = int(el.get('version') or 0)
            if action == 'delete':
                way_ops.append((action, wid, version, None, None))
            else:
                nodes = [int(nd.get('ref')) for nd in el.findall('nd')]
                way_ops.append((action, wid, version, nodes, tags_of(el)))
        else:
            stats['relations_ignored'] += 1

    # Estado simulado dos nós após este diff (para resolver ways sem mutar
    # `elements` antes de todos os pedidos à API sucederem).
    diff_nodes = {}
    deleted_nodes = set()
    for action, nid, version, lon, lat, _ in node_ops:
        if nid in diff_nodes:
            cur_v = diff_nodes[nid][2]
        elif nid not in deleted_nodes and f'node/{nid}' in elements:
            cur_v = elements[f'node/{nid}']['v']
        else:
            cur_v = -1
        if action == 'delete':
            if version and cur_v >= version:
                continue
            diff_nodes.pop(nid, None)
            deleted_nodes.add(nid)
        else:
            if cur_v >= version:
                continue
            deleted_nodes.discard(nid)
            diff_nodes[nid] = (lon, lat, version)

    def lookup_node(nid):
        if nid in diff_nodes:
            return diff_nodes[nid]
        if nid in deleted_nodes:
            return None
        el = elements.get(f'node/{nid}')
        if el is not None and 'lon' in el:
            return (el['lon'], el['lat'], el['v'])
        return None

    # Identifica as ways de carregamento que sobrevivem no fim do diff.
    final_ways = {}
    way_v = {}
    for action, wid, version, nodes, tags in way_ops:
        cur_v = way_v.get(wid, elements[f'way/{wid}']['v'] if f'way/{wid}' in elements else -1)
        if action == 'delete':
            if version and cur_v >= version:
                continue
            way_v[wid] = version or cur_v
            final_ways.pop(wid, None)
        else:
            if cur_v >= version:
                continue
            way_v[wid] = version
            if is_charger(tags):
                final_ways[wid] = nodes
            else:
                final_ways.pop(wid, None)

    # Fase de obtenção de nós em falta (em lote, antes de qualquer mutação).
    fetched = {}
    need_full = []
    probe_ways = []
    for wid, nodes in final_ways.items():
        known = []
        missing = []
        seen = set()
        for n in nodes:
            if n in seen:
                continue
            seen.add(n)
            c = lookup_node(n)
            if c is not None:
                known.append(c)
            else:
                missing.append(n)
        if not missing:
            continue
        if any(outline.contains(lon, lat) for lon, lat, _ in known):
            need_full.extend(missing)
        elif any(not outline.near(lon, lat) for lon, lat, _ in known):
            continue
        else:
            probe_ways.append((wid, missing))

    if probe_ways:
        probes = list(dict.fromkeys(m[0] for _, m in probe_ways))
        got = node_fetch(probes)
        if got is None:
            raise IncompleteWay(f'API indisponível ao sondar {len(probes)} nós para {len(probe_ways)} ways')
        for nid, val in got.items():
            fetched[nid] = _unpack_coord(val)
        for _, missing in probe_ways:
            probe = fetched.get(missing[0])
            if probe is not None and not outline.near(probe[0], probe[1]):
                continue
            need_full.extend(missing[1:])

    need = list(dict.fromkeys(n for n in need_full if n not in fetched))
    if need:
        got = node_fetch(need)
        if got is None:
            raise IncompleteWay(f'API indisponível ao obter {len(need)} nós de geometria')
        for nid, val in got.items():
            fetched[nid] = _unpack_coord(val)

    # Mutação: nós primeiro, depois ways, depois prune.
    for action, nid, version, lon, lat, tags in node_ops:
        key = f'node/{nid}'
        old = elements.get(key)
        if action == 'delete':
            if old is not None:
                if version and old['v'] >= version:
                    stats['stale'] += 1
                    continue
                del elements[key]
                stats['deleted'] += 1
            else:
                stats['deleted_unseen'] += 1
            continue
        if old is not None and old['v'] >= version:
            stats['stale'] += 1
            continue
        if is_charger(tags):
            if outline.contains(lon, lat):
                elements[key] = {'v': version, 'lat': lat, 'lon': lon, 'tags': tags}
                stamp(elements[key], stamps.get((key, version)))
                if old is not None:
                    moved.add(nid)
                stats['kept'] += 1
            else:
                # fora de PT: perde as tags, mas as coordenadas ficam enquanto
                # uma way mantida o referenciar (o prune no fim do diff decide).
                if old is not None:
                    old.pop('tags', None)
                    old.update({'v': version, 'lat': lat, 'lon': lon})
                    moved.add(nid)
                stats['outside'] += 1
        elif old is not None:
            # nó de geometria de uma way: perde as tags e só mudam as coordenadas
            old.pop('tags', None)
            old.update({'v': version, 'lat': lat, 'lon': lon})
            moved.add(nid)
            stats['moved'] += 1
        elif outline.contains(lon, lat):
            # sem tags: fica só como geometria até ao prune do fim do diff
            elements[key] = {'v': version, 'lat': lat, 'lon': lon}
            stats['geometry'] += 1

    for action, wid, version, nodes, tags in way_ops:
        key = f'way/{wid}'
        old = elements.get(key)
        if action == 'delete':
            if old is not None:
                if version and old['v'] >= version:
                    stats['stale'] += 1
                    continue
                del elements[key]
                stats['deleted'] += 1
            else:
                stats['deleted_unseen'] += 1
            continue
        if old is not None and old['v'] >= version:
            stats['stale'] += 1
            continue
        if not is_charger(tags):
            if key in elements:
                del elements[key]
                stats['dropped'] += 1
            continue
        resolved = {}
        for n in nodes:
            if n in resolved:
                continue
            el = elements.get(f'node/{n}')
            if el is not None and 'lon' in el:
                resolved[n] = (el['lon'], el['lat'], el['v'])
            elif n in diff_nodes:
                resolved[n] = diff_nodes[n]
            elif n in fetched:
                resolved[n] = fetched[n]
        inside = any(outline.contains(lon, lat) for lon, lat, _ in resolved.values())
        if inside:
            elements[key] = {'v': version, 'nodes': nodes, 'tags': tags}
            stamp(elements[key], stamps.get((key, version)))
            for n, (lon, lat, nv) in resolved.items():
                # Nós obtidos da API ao vivo ficam com v=0: a API pode estar
                # à frente da sequência de replicação e gravar a versão dela
                # faria um diff posterior com tags ser ignorado como stale.
                v = nv if n in diff_nodes else 0
                elements.setdefault(f'node/{n}', {'v': v, 'lon': lon, 'lat': lat})
            stats['kept'] += 1
        elif len(resolved) == len(set(nodes)) or any(not outline.near(lon, lat) for lon, lat, _ in resolved.values()):
            if key in elements:
                del elements[key]
            stats['outside'] += 1
        else:
            # fora, mas com nós por resolver (ex. nós apagados): não apaga decisão anterior
            stats['incomplete'] += 1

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
        stats.update(apply_change(state['elements'], fetch(diff_url(base, seq), retry_404=True), outline))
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
    saem, e os nós que só elas referenciam também não. Sem `version`: nenhum
    consumidor a lê, e omiti-la evita que edições sem efeito em nós de geometria
    mudem o hash do export. Com `timestamp` só os elementos que a página "Por
    confirmar" lista (watched), pela mesma razão."""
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
        item = {'type': kind, 'id': int(sid)}
        if kind == 'node':
            item.update({'lat': el['lat'], 'lon': el['lon']})
        else:
            item['nodes'] = el['nodes']
        if 'tags' in el:
            item['tags'] = el['tags']
            if el.get('t') and watched(el['tags']):
                item['timestamp'] = el['t']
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
    tagged = sum(1 for el in elements.values() if 'tags' in el)
    if tagged < args.min_elements:
        sys.exit(f'FAIL: só {tagged} elementos com tags no PBF (mín {args.min_elements}); '
                 f'o estado não é escrito.')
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
    save_json_atomic(out, args.out, sort_keys=True)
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
    b.add_argument('--min-elements', type=int, default=MIN_BOOTSTRAP_ELEMENTS,
                   help=f'mínimo de elementos com tags (default {MIN_BOOTSTRAP_ELEMENTS})')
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
