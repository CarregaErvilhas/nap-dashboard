"""Cross-reference NAP sites with community-maintained OSM/umap data.

Sources:
  1. "Caça aos Postos de Carregamento" (umap map 1386222) — community-doubt
     layer "Possíveis novos postos": points the community is hunting/verifying
     (possible new posts, "nada no local" flags, under-construction sites).
  2. Raw Overpass dump "Todos.json" from the author of the "Postos de
     Carregamento v2.1" map (avataranedotas/umap_postos). Contains every OSM
charging_station node/way (or man_made=charge_point node) in Portugal with ref
    codes (MOBI.E ids), payment/authentication tags and exact coordinates — richer
    and wider than
     the umap's own Areas.geojson export (7.9k vs 3.7k matched NAP sites).

Usage: python scripts/osm_umap.py        (run from repo root)

Fetches the umap map settings (GeoJSON endpoint) + its datalayers, and the raw
Overpass dump; caches them in data/umap_cache/. Joins against data/nap_static_sites.csv
by the MOBI.E ref code as written (MOBI- is part of the code: MOBI-ALM-00018 and
ALM-00018 are different sites; multi-code refs "A;B;C" are expanded; way polygons use the centroid).

Writes:
  data/osm_umap.csv            OSM stations matched to NAP sites (+dist, operator,
                          access, fee, payment/auth divergence)
  data/osm_caca.csv            Caça points with nearest NAP site + doubt category
  data/osm_umap_findings.md    errors.md fragment (item 12): community-doubt flags
                          close to live NAP sites + operator/payment divergence
"""
import http.client
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request

import numpy as np
import pandas as pd
from feed_safe import load_json, read_http_capped
from geo import haversine_km, haversine_km_np
from md_safe import md_cell, md_code

CACHE = 'data/umap_cache'
CACA_MAP = 1386222        # Caça aos Postos de Carregamento
OSM_RAW = 'https://raw.githubusercontent.com/avataranedotas/umap_postos/main/Todos.json'
USER_AGENT = 'nap-dashboard/1.0 (data cross-reference)'
CODE_RE = re.compile(r'^(?:MOBI-)?[A-Z]{3}-\d{4,5}$')
_MAP_ID_RE = re.compile(r'^[0-9]+$')
_LAYER_ID_RE = re.compile(
    r'^(?:[0-9]+|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})$'
)
ADHOC_KEYS = ('creditCard', 'debitCard', 'nfc', 'pinpad')
MAX_HTTP_BYTES = 64 * 1024 * 1024
RETRYABLE_HTTP = (429, 500, 502, 503, 504)


def _retry_delay(err, attempt):
    if isinstance(err, urllib.error.HTTPError) and err.code == 429:
        ra = err.headers.get('Retry-After') if err.headers else None
        if ra and ra.isdigit():
            return min(max(int(ra), 1), 60)
    return 5 * (attempt + 1)


def _atomic_write(path, data, mode='wb', encoding=None):
    d = os.path.dirname(path) or '.'
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=d, prefix='.osm_umap.')
    try:
        with os.fdopen(fd, mode, encoding=encoding) as fh:
            fh.write(data)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def _safe_id(value, pattern, kind):
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f'id de {kind} inválido: {value!r}')
    s = str(value)
    if not pattern.fullmatch(s):
        raise ValueError(f'id de {kind} inválido: {value!r}')
    return s


def _cache_path(name):
    if (not isinstance(name, str) or not name or name in ('.', '..')
            or '\x00' in name or '/' in name or '\\' in name
            or os.path.basename(name) != name):
        raise ValueError(f'nome de ficheiro de cache inválido: {name!r}')
    os.makedirs(CACHE, exist_ok=True)
    root = os.path.realpath(CACHE)
    joined = os.path.join(root, name)
    if os.path.islink(joined):
        raise ValueError(f'caminho de cache é symlink: {name!r}')
    path = os.path.realpath(joined)
    if os.path.commonpath([root, path]) != root or path == root:
        raise ValueError(f'caminho de cache fora de {CACHE}: {name!r}')
    return path


def fetch(url, name, ttl=0, stale_ok=False, retries=3, max_bytes=MAX_HTTP_BYTES):
    """stale_ok: when the download fails, the last copy in the cache will do."""
    path = _cache_path(name)
    if ttl and os.path.exists(path) and (time.time() - os.path.getmtime(path)) < ttl:
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)
    last = None
    raw = None
    try:
        for attempt in range(retries):
            req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT,
                                                       'Accept': 'application/json'})
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    raw = read_http_capped(r, url, max_bytes)
                break
            except urllib.error.HTTPError as e:
                last = e
                try:
                    e.close()
                except Exception:
                    pass
                if e.code in RETRYABLE_HTTP and attempt + 1 < retries:
                    time.sleep(_retry_delay(e, attempt))
                    continue
                raise
            except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError) as e:
                last = e
                if attempt + 1 < retries:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise
        if raw is None:
            raise last
        data = json.loads(raw)
    except (http.client.HTTPException, OSError, ValueError) as e:
        if stale_ok and os.path.exists(path):
            print(f'aviso: {url} falhou ({e}); uso a cópia de {path}', file=sys.stderr)
            with open(path, encoding='utf-8') as fh:
                return json.load(fh)
        raise
    _atomic_write(path, raw, mode='wb')
    return data


def map_settings(mid):
    mid = _safe_id(mid, _MAP_ID_RE, 'mapa')
    return fetch(f'https://umap.openstreetmap.fr/en/map/{mid}/geojson/',
                 f'map_{mid}.json', stale_ok=True)


def datalayer(mid, pk):
    mid = _safe_id(mid, _MAP_ID_RE, 'mapa')
    pk = _safe_id(pk, _LAYER_ID_RE, 'datalayer')
    return fetch(f'https://umap.openstreetmap.fr/en/datalayer/{mid}/{pk}/',
                 f'datalayer_{mid}_{pk}.json', stale_ok=True)


def load_dump():
    """The OSM dump, {elements: [...]}, as it comes from its source.

    The dump comes from OSM_SOURCE: 'local' (default) uses
    data/umap_cache/todos.json, which refresh.yml fills with our own PT OSM
    copy (updated every 15 min); 'alexandre' forces the umap_postos dump
    (always downloaded, never the local copy). A local file older than a day
    is not trusted: the remote dump is fetched and replaces it."""
    path = os.path.join(CACHE, 'todos.json')
    src = (os.environ.get('OSM_SOURCE') or 'local').strip()
    if src == 'alexandre':
        return fetch(OSM_RAW, 'todos.json', ttl=0)
    if os.path.exists(path) and time.time() - os.path.getmtime(path) < 86400:
        return load_json(path)
    return fetch(OSM_RAW, 'todos.json', ttl=86400)


def osm_raw_features():
    """Return list of dicts: {refs, lon, lat, tags} from the OSM dump that
    drop_private.py left without the private chargers."""
    o = load_json(os.path.join(CACHE, 'todos.json'))
    if not o.get('privateDropped'):
        sys.exit('FAIL: data/umap_cache/todos.json ainda com os postos privados: corre primeiro scripts/drop_private.py')
    els = o['elements']
    node_xy = {e['id']: (e['lon'], e['lat']) for e in els if e['type'] == 'node' and e.get('lat')}
    out = []
    for e in els:
        tags = e.get('tags') or {}
        if tags.get('amenity') != 'charging_station' and tags.get('man_made') != 'charge_point':
            continue
        if e['type'] == 'node':
            lon, lat = e.get('lon'), e.get('lat')
        elif e['type'] == 'way':
            pts = [node_xy[n] for n in e.get('nodes', []) if n in node_xy]
            if not pts:
                continue
            lon = sum(p[0] for p in pts) / len(pts)
            lat = sum(p[1] for p in pts) / len(pts)
        else:
            continue
        out.append({'refs': tags.get('ref', ''), 'lon': lon, 'lat': lat, 'tags': tags})
    return out


def caca_features():
    """The Caça aos Postos points, or None when umap is down and nothing is
    cached. They are community doubts for errors.md item 12 and Procurar's
    `doubt`: never worth failing the pipeline (and the network model) over."""
    try:
        return _caca_features()
    except (http.client.HTTPException, OSError, ValueError, KeyError) as e:
        print(f'aviso: sem a Caça aos Postos nesta corrida (umap: {e})', file=sys.stderr)
        return None


def _caca_features():
    settings = map_settings(CACA_MAP)
    out = []
    for dl in settings['properties'].get('datalayers', []) or []:
        if not isinstance(dl, dict):
            print(f'aviso: camada umap ignorada (entrada inválida): {dl!r}', file=sys.stderr)
            continue
        try:
            pk = _safe_id(dl.get('id'), _LAYER_ID_RE, 'datalayer')
        except ValueError as e:
            print(f'aviso: camada umap ignorada ({e})', file=sys.stderr)
            continue
        data = datalayer(CACA_MAP, pk)
        for f in data.get('features', []):
            g = f.get('geometry') or {}
            coords = g.get('coordinates') if g.get('type') == 'Point' else None
            if not coords:
                continue
            out.append({'id': f.get('id'),
                        'note': str(f.get('properties', {}).get('name') or ''),
                        'lon': coords[0], 'lat': coords[1]})
    return out


def main():
    sites = pd.read_csv('data/nap_static_sites.csv', dtype=str)
    # A site with no externalIdentifier of its own has none (nap_etl): no OSM code can match it.
    coded = sites.dropna(subset=['external_id'])
    ext = set(coded.external_id)
    smap = coded.set_index('external_id')

    # ---- OSM raw dump ----
    rows = []
    for f in osm_raw_features():
        refs = f['refs']
        codes = [c.strip() for c in str(refs).split(';') if CODE_RE.match(c.strip())]
        hits = [c for c in codes if c in ext]
        if not hits:
            continue
        t = f['tags']
        for code in hits:
            site = smap.loc[code]
            dist = haversine_km(f['lat'], f['lon'], float(site.latitude), float(site.longitude))
            rows.append({
                'code': code,
                'osm_ref': refs,
                'osm_lon': round(f['lon'], 6),
                'osm_lat': round(f['lat'], 6),
                'nap_lon': float(site.longitude),
                'nap_lat': float(site.latitude),
                'dist_km': round(float(dist), 3),
                'osm_operator': t.get('operator'),
                'osm_fee': t.get('fee'),
                'osm_access': t.get('access'),
                'osm_capacity': t.get('capacity'),
                'osm_name': t.get('name'),
                'pay_app': t.get('payment:app'),
                'pay_cards': t.get('payment:cards'),
                'pay_cash': t.get('payment:cash'),
                'pay_member': t.get('payment:membership_card'),
                'auth_none': t.get('authentication:none'),
            })
    v = pd.DataFrame(rows)
    # some codes appear twice (multi-code ref split + charge_point node overlap);
    # keep per code the row carrying the most payment/auth tags, tie-break by dist
    tagcols = ['pay_cards', 'pay_app', 'auth_none', 'pay_cash', 'pay_member']
    v['_info'] = v[tagcols].notna().sum(axis=1)
    v = v.sort_values(['_info', 'dist_km']).drop_duplicates('code', keep='last')
    v = v.drop(columns='_info').sort_values('code')
    v.to_csv('data/osm_umap.csv', index=False)

    single = v[v['osm_ref'].str.count(';') == 0].drop_duplicates('code')

    def op_div(r):
        a, b = str(r.nap_op).lower(), str(r.osm_operator or '').lower()
        if not b:
            return None
        return not (a in b or b in a)
    single['nap_op'] = single.code.map(smap.operator_name)
    single['op_div'] = single.apply(op_div, axis=1)
    div = single[single.op_div == True].sort_values('code')

    # ad-hoc payment divergence: OSM says cards available but NAP auth has none
    single['nap_auth'] = single.code.map(smap.auth_methods)
    def ad_hoc(r):
        am = str(r.nap_auth or '')
        has_card = any(k in am for k in ADHOC_KEYS)
        osm_ad = (r.pay_cards == 'yes') or (r.auth_none == 'yes')
        return bool(osm_ad and not has_card)
    single['ad_hoc_osm_only'] = single.apply(ad_hoc, axis=1)
    adhoc = single[single.ad_hoc_osm_only == True].sort_values('code')

    # ---- Caça community-doubt points ----
    cats = {'nothing_found': ['nada no local'],
            'under_construction': ['constru', 'obra'],
            'to_verify': ['procurar', 'investigar', 'verificar', 'confirmar'],
            'possible_new': ['possív', 'possibl', 'futuro']}

    scoords = sites[['external_id', 'city', 'operator_id', 'operator_name',
                     'longitude', 'latitude']].dropna(subset=['longitude', 'latitude']).copy()
    scoords['longitude'] = scoords.longitude.astype(float)
    scoords['latitude'] = scoords.latitude.astype(float)
    slon = scoords.longitude.values
    slat = scoords.latitude.values

    caca = []
    feats = caca_features()
    for f in feats or []:
        name = f['note']
        d = haversine_km_np(f['lat'], f['lon'], slat, slon)
        j = int(np.argmin(d))
        nl = name.lower()
        cat = 'other'
        for k, kw in cats.items():
            if any(w in nl for w in kw):
                cat = k
                break
        caca.append({
            'id': f['id'],
            'note': name,
            'lon': round(f['lon'], 6),
            'lat': round(f['lat'], 6),
            'cat': cat,
            'near_site': scoords.iloc[j].external_id,
            'near_dist_km': round(float(d[j]), 3),
            'near_city': scoords.iloc[j].city,
            'near_op': scoords.iloc[j].operator_id,
            'near_operator': scoords.iloc[j].operator_name,
        })
    c = pd.DataFrame(caca, columns=['id', 'note', 'lon', 'lat', 'cat', 'near_site', 'near_dist_km',
                                    'near_city', 'near_op', 'near_operator'])
    c.to_csv('data/osm_caca.csv', index=False)

    # ---- findings fragment (errors.md item 12) ----
    close = c[(c.cat == 'nothing_found') & (c.near_dist_km <= 0.5)].sort_values('near_dist_km')

    lines = []
    lines.append('## 12. Dúvidas da comunidade OSM/umap perto de sites ativos do NAP')
    lines.append('')
    if feats is None:
        lines.append('O mapa "Caça aos Postos de Carregamento" (umap) não respondeu nesta corrida e não havia cópia: as dúvidas da comunidade ficam para a próxima.')
        lines.append('')
    else:
        lines.append(f'O mapa "Caça aos Postos de Carregamento" (umap, OSM) registou **{len(c)} pontos** de dúvida da comunidade. Destes, **{len(close)}** são "nada no local" a ≤500 m de um site que o NAP lista como infraestrutura ativa — sinal de coordenadas erradas, site inexistente ou ainda não inaugurado:')
        lines.append('')
        lines.append('| ponto umap | dúvida | site NAP próximo | distância |')
        lines.append('|---|---|---|---|')
        for _, r in close.iterrows():
            lines.append(f"| `{md_code(r.id)}` | {md_cell(r.note, limit=90)} | `{md_code(r.near_site)}` ({md_cell(r.near_city)}, {md_cell(r.near_op)}) | {r.near_dist_km*1000:.0f} m |")
        if len(close):
            lines.append('')
            lines.append('> Nota: o umap é curado pela comunidade, não é fonte oficial; serve como pista para verificação no terreno.')
        lines.append('')
        lines.append(f'O mesmo mapa tem ainda **{int((c.cat == "under_construction").sum())}** postos em construção/obra e **{int((c.cat == "to_verify").sum())}** para verificar (lista completa em `data/osm_caca.csv`).')
        lines.append('')
    if len(adhoc):
        lines.append(f'Pagamento ad-hoc: em **{len(adhoc)}** sites o OSM indica pagamento por cartão ou sem autenticação, mas o `auth_methods` do NAP só lista app/rfid (ex. `BRR-00159`, `VFX-00136`, `ABT-00017`). Pode ser um posto novo com cartão ativo não registado, ou desatualização num dos lados.')
        lines.append('')
    if len(div):
        lines.append(f'Operador: **{len(div)}** sites com correspondência código-a-código têm operador OSM diferente do NAP. A maioria é variante de grafia ou rebranding; os pares mais frequentes:')
        lines.append('')
        lines.append('| sites | operador NAP | operador OSM |')
        lines.append('|---|---|---|')
        pairs = (div.groupby(['nap_op', 'osm_operator']).size()
                 .sort_values(ascending=False).head(15))
        for (nap, osm), n in pairs.items():
            lines.append(f'| {n} | {md_cell(nap)} | {md_cell(osm)} |')
        lines.append('')
    lines.append(f'Cobertura OSM (dump do autor do mapa v2.1): **{v.code.nunique()} sites NAP** ({v.code.nunique()*100//len(sites)}%) com código MOBI.E; {int((single.dist_km > 0.15).sum())} divergências de localização >150 m em correspondências de código único.')
    lines.append('')
    _atomic_write('data/osm_umap_findings.md', '\n'.join(lines), mode='w', encoding='utf-8')

    print(f'OSM raw: {len(v)} matches across {v.code.nunique()} NAP sites')
    print(f'Caça: {len(c)} points ({c.cat.value_counts().to_dict()})')
    print(f'operator divergence (single-code): {len(div)}')
    print(f'ad-hoc payment divergence: {len(adhoc)}')
    print(f'community "nothing_found" ≤500m from NAP site: {len(close)}')
    print('wrote data/osm_umap.csv, data/osm_caca.csv, data/osm_umap_findings.md')


if __name__ == '__main__':
    main()