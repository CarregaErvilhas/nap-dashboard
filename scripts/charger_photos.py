"""Fotos dos postos e dos modelos de carregador, para ajudar a reconhecê-los.

Dois tipos, e quem as mostra diz sempre qual é:
  - foto do local: as do olh'o'posto (olhaoposto.ocarroeletrico.com, fotos
    de postos moderadas, publicadas no nosso Panoramax: a principal primeiro,
    depois as outras do posto e das tomadas), e as que a
    comunidade põe no OpenStreetMap (`panoramax=`, `mapillary=`,
    `wikimedia_commons=`, `image=`; o tema de postos de carregamento do
    MapComplete grava as fotos no Panoramax). Um `panoramax=` procura-se na
    pesquisa federada (`api.panoramax.xyz`, que já inclui o Panoramax do
    olh'o'posto) e, se ainda lá não estiver ou a federação falhar, no Panoramax
    do olh'o'posto. Mostra aquele posto, onde está no parque.
  - foto do modelo: uma foto livre do Wikimedia Commons de um carregador do
    mesmo modelo (assets/charger_model_photos.json, escolhida à mão, por
    chave do catálogo de charger_models.py). Ajuda a saber qual é o
    carregador rápido num parque com vários, mas não é deste posto.

Escreve data/photos.json com, por referência, a miniatura (`src`), o autor, a
licença e a página de origem (o crédito que a licença pede). O
ohmigo_dataset.py liga-as aos locais.

As do olh'o'posto não se copiam: `src` é o link direto. A principal de um
posto, de uma tomada ou de um local é o link estático no R2
(pictures.ocarroeletrico.com/<alvo>.thumb.jpg), que nunca muda mesmo quando a
comunidade escolhe outra; leva `?v=<id da foto>`, para o browser largar a
antiga (a cache da Cloudflare ignora a query). As outras são a miniatura do
nosso Panoramax. O site postos pede também as fotos ao vivo ao olh'o'posto
quando alguém abre um posto (find.js): este índice é o que vale até lá, e o
que o ohmigo e as pré-visualizações de partilha usam.

As outras (OSM: Panoramax federado, Commons; modelos: Commons) são de
terceiros: este script descarrega a miniatura de cada uma (500 px de largura)
para data/photos/<id>.jpg, e o refresh publica-as com o modelo da rede (o
pages.yml serve-as em /photos/), por isso o browser de quem lê não pede nada a
terceiros. Do Mapillary não se descarrega nada (a API pede uma chave): fica só
o link. O que já está em data/photos/ não se volta a pedir (o refresh guarda a
pasta em cache). Uma foto que deixa de estar no OSM sai do índice.

As do olh'o'posto vêm do /api/v1/main-photos (ref `olhaoposto:<id do posto>`,
a principal do posto) e do /api/v1/photos.json (ref `olhaoposto-photo:<id da
foto>`, com `site` = o id do posto). Uma foto de um local (categoria «Local»:
um hub HUB-… ou uma estação EST-… como um todo) leva também `location` = o id
do local, e `main` quando é a principal dele: o ohmigo_dataset.py põe-na no
local, não no posto onde foi tirada.

Uso:  python scripts/charger_photos.py [dump OSM] [fotos dos modelos]
Só stdlib.
"""
import hashlib
import html
import http.client
import ipaddress
import json
import os
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse

from osm_tags import photo_refs

DUMP = sys.argv[1] if len(sys.argv) > 1 else 'data/umap_cache/todos.json'
MODEL_PHOTOS = sys.argv[2] if len(sys.argv) > 2 else 'assets/charger_model_photos.json'
DIR = 'data/photos'
INDEX = 'data/photos.json'
WIDTH = 500
MAX_BYTES = 400_000  # uma miniatura de 500 px nunca chega perto; acima disto não é uma
UA = {'User-Agent': 'nap-dashboard (https://postos.ocarroeletrico.com)'}
PANORAMAX_API = 'https://api.panoramax.xyz/api'
COMMONS_API = 'https://commons.wikimedia.org/w/api.php'
OLHAOPOSTO_API = 'https://olhaoposto.ocarroeletrico.com/api/v1/main-photos'
OLHAOPOSTO_ALL = 'https://olhaoposto.ocarroeletrico.com/api/v1/photos.json'
PANORAMAX_OOP = 'https://panoramax.ocarroeletrico.com'
# As miniaturas do olh'o'posto que se aceitam (ligadas, não copiadas): os links
# estáticos e o Panoramax dele. O ohmigo só aceita estes dois (clean.js).
OOP_THUMBS = ('https://pictures.ocarroeletrico.com/', PANORAMAX_OOP + '/')
RE_PANO_PIC = re.compile(r'^https://(?:panoramax\.ocarroeletrico\.com|api\.panoramax\.xyz)/.*[#?&]pic=([^&#]+)')


def oop_viewer(pic_id):
    return f'{PANORAMAX_OOP}/viewer?focus=map&pic={urllib.parse.quote(pic_id)}'


def panoramax_pic_id(url):
    """O id da foto num link do Panoramax (o nosso ou o catálogo federado)."""
    m = RE_PANO_PIC.match(url or '')
    return urllib.parse.unquote(m.group(1)).lower() if m else None


def dedupe_osm_photos(oop, osm, extra_maps=()):
    """Tira das fotos do OSM as que repetem uma foto do olh'o'posto.

    Uma foto do olh'o'posto e um `panoramax=` do OSM podem ser a mesma foto
    (o link «Acrescentar ao OSM» da página de crédito): compara o URL (`map` vs
    `page`) e também o id da foto (`pic=`), para apanhar tanto o nosso
    visualizador como o catálogo federado (`api.panoramax.xyz`)."""
    ours = {e['map'] for e in oop if e.get('map')} | set(extra_maps)
    ours_pics = {p for p in (panoramax_pic_id(u) for u in ours) if p}
    return [e for e in osm if e.get('page') not in ours and panoramax_pic_id(e.get('page')) not in ours_pics]


def versioned(thumb, photo_id):
    """O link estático com `?v=`: muda quando muda a foto principal por trás dele."""
    v = re.sub(r'[^A-Za-z0-9-]', '', str(photo_id or ''))[:8]
    return f'{thumb}?v={v}' if v else thumb


# O que o índice guarda de cada foto.
KEEP = ('src', 'credit', 'license', 'page', 'taken', 'map', 'published', 'site', 'location', 'main', 'thumb')


# Teto de qualquer resposta (o /api/v1/photos.json do olh'o'posto é o maior, bem abaixo).
MAX_RESPONSE = 50_000_000
MAX_REDIRECTS = 5


def _global_ip(addr):
    ip = ipaddress.ip_address(str(addr).split('%', 1)[0])
    v4 = getattr(ip, 'ipv4_mapped', None)
    return ip.is_global and not ip.is_multicast and (v4 is None or (v4.is_global and not v4.is_multicast))


def safe_url(url):
    """Só https na porta padrão, sem credenciais e só para IPs públicos: as
    miniaturas vêm de catálogos de terceiros e não devem levar o runner a redes
    internas nem a outros esquemas. Devolve (urlsplit, host, [(af, ip), ...])
    para a ligação usar um IP já validado sem nova resolução DNS."""
    s = str(url)
    if re.search(r'[\r\n\x00-\x1f\x7f]', s):
        raise ValueError(f'URL recusado: {s[:80]}')
    u = urllib.parse.urlsplit(s)
    if u.scheme.lower() != 'https' or u.username is not None or u.password is not None or u.port not in (None, 443):
        raise ValueError(f'URL recusado: {s[:80]}')
    host = (u.hostname or '').rstrip('.').lower()
    if not host or '%' in host or host == 'localhost' or host.endswith(('.localhost', '.local', '.internal')):
        raise ValueError(f'host recusado: {host[:80]}')
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        ip = None
    if ip is not None:
        if not _global_ip(ip):
            raise ValueError(f'IP privado recusado: {host}')
        af = socket.AF_INET6 if ip.version == 6 else socket.AF_INET
        return u, host, [(af, str(ip))]
    addrs = []
    for info in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM):
        addr_ip = str(info[4][0]).split('%', 1)[0]
        if not _global_ip(addr_ip):
            raise ValueError(f'host resolve para IP privado: {host}')
        pair = (info[0], addr_ip)
        if pair not in addrs:
            addrs.append(pair)
    if not addrs:
        raise ValueError(f'host sem endereços: {host}')
    return u, host, addrs


class _PinnedHTTPS(http.client.HTTPSConnection):
    """Liga ao IP já validado mantendo Host, SNI e validação do certificado."""

    def __init__(self, host, addrs, timeout=60, context=None):
        super().__init__(host, 443, timeout=timeout, context=context or ssl.create_default_context())
        self._addrs = addrs

    def connect(self):
        err = None
        for af, ip in self._addrs:
            sock = None
            try:
                sock = socket.socket(af, socket.SOCK_STREAM)
                if self.timeout is not socket._GLOBAL_DEFAULT_TIMEOUT:
                    sock.settimeout(self.timeout)
                sock.connect((ip, 443))
                self.sock = self._context.wrap_socket(sock, server_hostname=self.host)
                return
            except OSError as e:
                err = e
                if sock is not None:
                    sock.close()
        if err is not None:
            raise err
        raise OSError(f'sem endereços para {self.host}')


def _fetch_once(url, timeout=60):
    for _ in range(MAX_REDIRECTS + 1):
        u, host, addrs = safe_url(url)
        target = (u.path or '/') + (f'?{u.query}' if u.query else '')
        conn = _PinnedHTTPS(host, addrs, timeout=timeout)
        try:
            conn.request('GET', target, headers=UA)
            r = conn.getresponse()
            if r.status in (301, 302, 303, 307, 308):
                loc = r.getheader('Location')
                if not loc:
                    raise urllib.error.HTTPError(url, r.status, r.reason, r.headers, None)
                url = urllib.parse.urljoin(url, loc)
                continue
            if r.status < 200 or r.status >= 300:
                raise urllib.error.HTTPError(url, r.status, r.reason, r.headers, None)
            cl_raw = None if getattr(r, 'chunked', False) else r.getheader('Content-Length')
            cl = None
            if isinstance(cl_raw, str):
                try:
                    cl = int(cl_raw.strip())
                except ValueError:
                    cl = None
                if cl is not None and cl > MAX_RESPONSE:
                    raise ValueError(f'resposta acima de {MAX_RESPONSE} bytes: {url[:80]}')
            b = r.read(MAX_RESPONSE + 1)
            if len(b) > MAX_RESPONSE:
                raise ValueError(f'resposta acima de {MAX_RESPONSE} bytes: {url[:80]}')
            if cl is not None and len(b) < cl:
                raise http.client.IncompleteRead(b, cl - len(b))
            return b
        finally:
            conn.close()
    raise urllib.error.HTTPError(url, 310, 'demasiados redirects', None, None)


def get(url, tries=3):
    for i in range(tries):
        try:
            return _fetch_once(url)
        except urllib.error.HTTPError as e:
            # O Commons responde 429 a quem pede depressa: espera e tenta outra vez.
            if e.code not in (429, 500, 502, 503) or i == tries - 1:
                raise
            time.sleep(10 * (i + 1))


def kept(m, src=None):
    """Os campos de KEEP com valor, `src` primeiro. `page` e `map` vão para um
    href no site: só ficam se forem https sem espaços nem caracteres de controlo."""
    out = {'src': src} if src else {}
    for k in KEEP:
        v = m.get(k)
        if not v or k in out:
            continue
        if k in ('page', 'map') and (not str(v).startswith('https://') or re.search(r'[\s\x00-\x1f]', str(v))):
            continue
        out[k] = v
    return out


def file_id(ref):
    return hashlib.sha1(ref.encode()).hexdigest()[:16]


def is_jpeg(b):
    return b[:3] == b'\xff\xd8\xff'


def text(x):
    """Texto simples do HTML que o Commons dá no autor ("<a href=...>Nome</a>")."""
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', str(x or '')))).strip()[:120] or None


def search(api, ids):
    """As features STAC de `ids` num servidor Panoramax, 50 de cada vez."""
    out = []
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        q = urllib.parse.urlencode({'ids': ','.join(chunk), 'limit': len(chunk)})
        out += json.loads(get(f'{api}/search?{q}')).get('features', [])
    return out


def semantic(f, key):
    """O valor de uma etiqueta `chave=valor` da foto (`properties.semantics`)."""
    for t in (f.get('properties') or {}).get('semantics') or []:
        if t.get('key') == key and t.get('value'):
            return str(t['value'])[:120]
    return None


def picture(f, page):
    thumb = (f.get('assets') or {}).get('thumb', {}).get('href')
    if not thumb:
        return None
    producers = [p.get('name') for p in f.get('providers') or [] if 'producer' in (p.get('roles') or [])]
    return {
        'thumb': thumb,
        # O último produtor é a pessoa; o primeiro pode ser a app (mapcomplete).
        # No olh'o'posto o produtor é sempre a conta de serviço: o autor vem na
        # etiqueta `OlhaOPosto|author=`.
        'credit': semantic(f, 'OlhaOPosto|author') or (producers[-1] if producers else None),
        'license': (f.get('properties') or {}).get('license'),
        'page': page,
        'taken': ((f.get('properties') or {}).get('datetime') or '')[:10] or None,
    }


def panoramax(ids):
    """uuid -> {thumb, credit, license, page}: pela pesquisa do catálogo federado
    (que inclui o Panoramax do olh'o'posto, federado em api.panoramax.xyz). Uma
    foto alojada no nosso servidor fica com a página no nosso visualizador (onde
    tem os botões do posto e o formulário de remoção) e é ligada, não copiada.
    O que ainda não entrou no harvester (ou se a federação falhar) procura-se
    diretamente no Panoramax do olh'o'posto. Uma fonte em baixo não pára a outra."""
    out = {}
    try:
        for f in search(PANORAMAX_API, ids):
            m = picture(f, f'https://api.panoramax.xyz/#focus=pic&pic={urllib.parse.quote(f["id"])}')
            if m:
                if m['thumb'].startswith(PANORAMAX_OOP + '/'):
                    m['page'] = oop_viewer(f['id'])
                out[f['id']] = m
    except Exception as e:  # noqa: BLE001
        print(f'aviso: Panoramax federado falhou ({e})')
    rest = [i for i in ids if i not in out]
    if rest:
        try:
            for f in search(f'{PANORAMAX_OOP}/api', rest):
                m = picture(f, oop_viewer(f['id']))
                # Só miniaturas do próprio servidor: o resto do script descarrega-as.
                if m and m['thumb'].startswith(PANORAMAX_OOP + '/'):
                    out[f['id']] = m
        except Exception as e:  # noqa: BLE001
            print(f"aviso: Panoramax do olh'o'posto falhou ({e})")
    return out


def commons(files):
    """'File:x.jpg' -> {thumb, credit, license, page}, 50 de cada vez."""
    out = {}
    for i in range(0, len(files), 50):
        q = urllib.parse.urlencode({
            'action': 'query', 'format': 'json', 'prop': 'imageinfo', 'titles': '|'.join(files[i:i + 50]),
            'iiprop': 'url|extmetadata|mime', 'iiurlwidth': WIDTH,
            'iiextmetadatafilter': 'Artist|LicenseShortName|DateTimeOriginal'})
        d = json.loads(get(f'{COMMONS_API}?{q}'))
        norm = {n['to']: n['from'] for n in d.get('query', {}).get('normalized', [])}
        for p in d.get('query', {}).get('pages', {}).values():
            ii = (p.get('imageinfo') or [{}])[0]
            if ii.get('mime') not in ('image/jpeg', 'image/png') or not ii.get('thumburl'):
                continue
            m = ii.get('extmetadata') or {}
            out[norm.get(p['title'], p['title'])] = {
                'thumb': ii['thumburl'],
                'credit': text(m.get('Artist', {}).get('value')),
                'license': text(m.get('LicenseShortName', {}).get('value')),
                'page': ii.get('descriptionurl'),
                # Texto livre no Commons ("16 Februar 2024"): só se for uma data ISO.
                'taken': (re.match(r'\d{4}-\d{2}-\d{2}', text(m.get('DateTimeOriginal', {}).get('value')) or '')
                          or [None])[0],
            }
    return out


def olhaoposto():
    """'olhaoposto:<id do posto>' -> {thumb, credit, license, page, map, published}.

    Só a foto principal de cada posto (as das tomadas ficam no olh'o'posto).
    `map` abre a foto no mapa do Panoramax do olh'o'posto."""
    d = json.loads(get(OLHAOPOSTO_API))
    lic = 'CC BY-SA 4.0' if d.get('license') == 'CC-BY-SA-4.0' else d.get('license')
    out = {}
    for p in d.get('photos', []):
        st = p.get('station') or {}
        if p.get('target') != st.get('id') or not str(p.get('thumb', '')).startswith('https://pictures.ocarroeletrico.com/'):
            continue
        out[f'olhaoposto:{st["id"]}'] = {
            'thumb': p['thumb'],
            'src': versioned(p['thumb'], p.get('photoId') or p.get('panoramax')),
            'credit': p.get('credit') or "olh'o'posto",
            'license': lic,
            'page': p.get('page'),
            'map': oop_viewer(p['panoramax']) if p.get('panoramax') else None,
            'published': p.get('publishedAt'),
        }
    return out


def olhaoposto_others():
    """'olhaoposto-photo:<id>' -> {thumb, credit, license, page, map, published, site}.

    Todas as fotos publicadas pelo olh'o'posto menos a principal de cada posto
    (essa vem de olhaoposto()): as outras do posto e as das tomadas. `page` é a
    página de crédito da foto, `site` o id NAP do posto."""
    d = json.loads(get(OLHAOPOSTO_ALL))
    out = {}
    for p in d.get('photos', []):
        st = p.get('station') or {}
        thumb = ((p.get('sizes') or {}).get('thumb') or {}).get('url') or ''
        loc = p.get('location') if isinstance(p.get('location'), str) else None
        # A principal de um local está no link estático do local. A exportação
        # do olh'o'posto deu-lhe durante algum tempo o do posto onde foi tirada
        # (a foto principal desse posto, outra foto): não confiar nela.
        if loc and p.get('isMain') and re.fullmatch(r'(HUB|EST)-[nwr]\d+', loc):
            thumb = versioned(f'https://pictures.ocarroeletrico.com/{loc}.thumb.jpg', p.get('id'))
        elif p.get('isMain') and thumb.startswith(OOP_THUMBS[0]):
            thumb = versioned(thumb, p.get('id'))
        if p.get('origin') != 'olhaoposto' or not st.get('id') or not p.get('id') or not thumb.startswith(OOP_THUMBS):
            continue
        if p.get('isMain') and p.get('target') == st['id'] and not loc:
            continue
        # A chapa (placa de características de um carregador) não é foto do
        # local: fica no olh'o'posto, na galeria das chapas.
        if p.get('kind') == 'plate':
            continue
        lic = p.get('license')
        out[f'olhaoposto-photo:{p["id"]}'] = {
            'thumb': thumb,
            'src': thumb,
            'credit': p.get('credit') or "olh'o'posto",
            'license': 'CC BY-SA 4.0' if lic == 'CC-BY-SA-4.0' else lic,
            'page': p.get('creditPage') or p.get('page'),
            'map': oop_viewer(p['panoramaxId']) if p.get('panoramaxId') else None,
            'published': p.get('publishedAt'),
            'taken': (p.get('takenAt') or '')[:10] or None,
            'site': st['id'],
            'location': loc,
            'main': bool(loc and p.get('isMain')) or None,
        }
    return out


def refs_in_dump(path):
    try:
        els = json.load(open(path))['elements']
    except (OSError, ValueError, KeyError) as e:
        print(f'aviso: sem dump OSM ({path}: {e}): só as fotos dos modelos')
        return []
    out = []
    for e in els:
        for r in photo_refs(e.get('tags') or {}):
            if r not in out:
                out.append(r)
    return out


def main():
    try:
        model_photos = json.load(open(MODEL_PHOTOS))['models']
    except (OSError, ValueError, KeyError) as e:
        print(f'aviso: sem fotos de modelos ({MODEL_PHOTOS}: {e})')
        model_photos = {}
    try:
        oop = olhaoposto()
    except Exception as e:  # noqa: BLE001 — sem o olh'o'posto ficam as do OSM
        print(f"aviso: olh'o'posto falhou ({e})")
        oop = None
    try:
        others = olhaoposto_others()
    except Exception as e:  # noqa: BLE001
        print(f"aviso: /api/v1/photos.json do olh'o'posto falhou ({e})")
        others = None
    refs = refs_in_dump(DUMP) + ['commons:' + f for f in model_photos.values() if f.startswith('File:')]
    try:
        old = json.load(open(INDEX))
    except (OSError, ValueError):
        old = {}
    # Com o olh'o'posto em baixo, guarda as que já tinha em vez de as tirar do site.
    refs += list(oop) if oop is not None else [r for r in old if r.startswith('olhaoposto:')]
    refs += list(others) if others is not None else [r for r in old if r.startswith('olhaoposto-photo:')]
    live = {**(oop or {}), **(others or {})}
    refs = list(dict.fromkeys(refs))
    os.makedirs(DIR, exist_ok=True)
    index, todo = {}, []
    for r in refs:
        # As do olh'o'posto: o link direto, nada a descarregar.
        if r in live and live[r].get('src'):
            index[r] = kept(live[r])
            continue
        # Com o olh'o'posto em baixo, a ligada que já tinha. Uma referência
        # `panoramax=` alojada no nosso servidor cuja página ficou em cache
        # como `api.panoramax.xyz` passa localmente para o nosso visualizador,
        # sem precisar de novo pedido à API.
        o, n = old.get(r) or {}, live.get(r) or {}
        old_src = str(o.get('src', ''))
        if r not in live and old_src.startswith(OOP_THUMBS):
            if (r.startswith('panoramax:') and old_src.startswith(PANORAMAX_OOP + '/')
                    and not str(o.get('page', '')).startswith(PANORAMAX_OOP + '/')):
                index[r] = {**o, 'page': oop_viewer(r.split(':', 1)[1])}
            else:
                index[r] = o
            continue
        # Volta a descarregar quando a foto muda (`published`), quando passa a
        # vir de outro link (`thumb`; uma entrada antiga sem ele conta como
        # igual) ou quando passa a ser de um local.
        stale = r in live and (o.get('published') != n['published'] or o.get('thumb', n['thumb']) != n['thumb']
                               or o.get('location') != n.get('location'))
        if r.startswith('mapillary:'):
            index[r] = {'page': f'https://www.mapillary.com/app/?pKey={r.split(":", 1)[1]}', 'credit': 'Mapillary'}
        elif not stale and r in old and (old_src.startswith(OOP_THUMBS)
                                         or o.get('src') and os.path.exists(os.path.join(DIR, os.path.basename(o['src'])))):
            index[r] = old[r]
        else:
            todo.append(r)
    meta = {r: live[r] for r in todo if r in live}
    pids = [r.split(':', 1)[1] for r in todo if r.startswith('panoramax:')]
    files = [r.split(':', 1)[1] for r in todo if r.startswith('commons:')]
    meta.update({f'panoramax:{k}': v for k, v in panoramax(pids).items()} if pids else {})
    try:
        meta.update({f'commons:{k}': v for k, v in commons(files).items()} if files else {})
    except Exception as e:  # noqa: BLE001
        print(f'aviso: Commons falhou ({e})')
    fails = 0
    for r in todo:
        m = meta.get(r)
        if not m:
            fails += 1
            continue
        # Um `panoramax=` do OSM que está no nosso Panoramax: ligada, como as do olh'o'posto.
        if m['thumb'].startswith(OOP_THUMBS):
            index[r] = kept(m, m['thumb'])
            continue
        try:
            b = get(m['thumb'])
        except Exception:  # noqa: BLE001
            fails += 1
            continue
        # Só JPEG, e pequeno: o pages.yml volta a verificar antes de publicar.
        if not is_jpeg(b) or len(b) > MAX_BYTES:
            fails += 1
            continue
        name = f'{file_id(r)}.jpg'
        with open(os.path.join(DIR, name), 'wb') as f:
            f.write(b)
        index[r] = kept(m, f'photos/{name}')
        time.sleep(0.5)
    # O que já não é referido sai da pasta: o artifact leva só o que se usa
    # (também as cópias antigas das do olh'o'posto, agora ligadas).
    keep = {os.path.basename(v['src']) for v in index.values() if str(v.get('src', '')).startswith('photos/')}
    for f in os.listdir(DIR):
        if f not in keep:
            os.remove(os.path.join(DIR, f))
    index = {k: index[k] for k in sorted(index)}
    with open(INDEX, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
    n_src = sum(1 for v in index.values() if str(v.get('src', '')).startswith('photos/'))
    n_oop = sum(1 for v in index.values() if str(v.get('src', '')).startswith(OOP_THUMBS))
    print(f"{len(refs)} fotos referidas, {n_src} miniaturas em {DIR}/, {n_oop} do olh'o'posto ligadas, "
          f'{fails} sem miniatura -> {INDEX}')


if __name__ == '__main__':
    main()
