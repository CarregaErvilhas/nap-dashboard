"""Fotos dos postos, para ajudar a reconhecê-los: só as do olh'o'posto.

São as do olh'o'posto (olhaoposto.ocarroeletrico.com): fotos de postos
moderadas, publicadas no nosso Panoramax, a principal primeiro e depois as
outras do posto e das tomadas. Não se usam fotos de terceiros (nem as que o
OpenStreetMap aponta, nem fotos de modelos de carregador) e não se copia
nenhuma: `src` é o link direto. A principal de um posto, de uma tomada ou de
um local é o link estático no R2 (pictures.ocarroeletrico.com/<alvo>.thumb.jpg),
que nunca muda mesmo quando a comunidade escolhe outra; leva `?v=<id da
foto>`, para o browser largar a antiga (a cache da Cloudflare ignora a query).
As outras são a miniatura do nosso Panoramax. O site postos pede também as
fotos ao vivo ao olh'o'posto quando alguém abre um posto (find.js): este índice
é o que vale até lá, e o que o ohmigo e as pré-visualizações de partilha usam.

Escreve data/photos.json com, por referência, a miniatura (`src`), o autor, a
licença e a página de origem (o crédito que a licença pede). O
ohmigo_dataset.py liga-as aos locais. Vêm do /api/v1/main-photos (ref
`olhaoposto:<id do posto>`, a principal do posto) e do /api/v1/photos.json
(ref `olhaoposto-photo:<id da foto>`, com `site` = o id do posto). Uma foto de
um local (categoria «Local»: uma estação EST-… como um todo, ou um dos antigos
hubs HUB-…, que o olh'o'posto guarda desfeitos)
leva também `location` = o id do local, e `main` quando é a principal dele: o
ohmigo_dataset.py põe-na no local, não no posto onde foi tirada.

Se um dos pedidos falhar, ficam as entradas desse pedido que já estavam num
data/photos.json anterior, quando há um (o refresh não o guarda entre corridas).

Uso:  python scripts/charger_photos.py
Só stdlib.
"""
import http.client
import ipaddress
import json
import re
import socket
import ssl
import time
import urllib.error
import urllib.parse

INDEX = 'data/photos.json'
UA = {'User-Agent': 'nap-dashboard (https://postos.ocarroeletrico.com)'}
OLHAOPOSTO_API = 'https://olhaoposto.ocarroeletrico.com/api/v1/main-photos'
OLHAOPOSTO_ALL = 'https://olhaoposto.ocarroeletrico.com/api/v1/photos.json'
PANORAMAX_OOP = 'https://panoramax.ocarroeletrico.com'
# As miniaturas que se aceitam (ligadas, não copiadas): os links estáticos e o
# Panoramax do olh'o'posto. O ohmigo só aceita estes dois (clean.js).
OOP_THUMBS = ('https://pictures.ocarroeletrico.com/', PANORAMAX_OOP + '/')


def oop_viewer(pic_id):
    return f'{PANORAMAX_OOP}/viewer?focus=map&pic={urllib.parse.quote(pic_id)}'


def versioned(thumb, photo_id):
    """O link estático com `?v=`: muda quando muda a foto principal por trás dele."""
    v = re.sub(r'[^A-Za-z0-9-]', '', str(photo_id or ''))[:8]
    return f'{thumb}?v={v}' if v else thumb


# O que o índice guarda de cada foto.
KEEP = ('src', 'credit', 'license', 'page', 'taken', 'map', 'published', 'site', 'location', 'main')


# Teto de qualquer resposta (o /api/v1/photos.json do olh'o'posto é o maior, bem abaixo).
MAX_RESPONSE = 50_000_000
MAX_REDIRECTS = 5


def _global_ip(addr):
    ip = ipaddress.ip_address(str(addr).split('%', 1)[0])
    v4 = getattr(ip, 'ipv4_mapped', None)
    return ip.is_global and not ip.is_multicast and (v4 is None or (v4.is_global and not v4.is_multicast))


def safe_url(url):
    """Só https na porta padrão, sem credenciais e só para IPs públicos: um
    redirect não deve levar o runner a redes internas nem a outros esquemas.
    Devolve (urlsplit, host, [(af, ip), ...])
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
            if e.code not in (429, 500, 502, 503) or i == tries - 1:
                raise
            time.sleep(10 * (i + 1))


def kept(m):
    """Os campos de KEEP com valor, `src` primeiro. `page` e `map` vão para um
    href no site: só ficam se forem https sem espaços nem caracteres de controlo."""
    out = {}
    for k in KEEP:
        v = m.get(k)
        if not v:
            continue
        if k in ('page', 'map') and (not str(v).startswith('https://') or re.search(r'[\s\x00-\x1f]', str(v))):
            continue
        out[k] = v
    return out


def usable_index(d):
    """As entradas do data/photos.json com a forma que o ohmigo_dataset.py espera, e
    quantas ficaram de fora: uma entrada estragada perde-se sozinha, não trava o
    refresh."""
    if not isinstance(d, dict):
        return {}, 1
    text = [k for k in KEEP if k != 'main']
    good = {r: e for r, e in d.items()
            if isinstance(e, dict) and all(isinstance(e.get(k), (str, type(None))) for k in text)}
    return good, len(d) - len(good)


OOP_SITE = 'https://olhaoposto.ocarroeletrico.com/'


def kept_oop(m):
    """kept(), mais o que vale só para as fotos do olh'o'posto: `src` num dos
    dois hosts dele, `page` no site dele e `map` no Panoramax dele. Um produtor
    estragado (ou uma cópia antiga) não põe no site uma ligação para outro
    lado. None quando a foto não fica."""
    out = kept(m)
    if not str(out.get('src', '')).startswith(OOP_THUMBS):
        return None
    if not str(out.get('page', OOP_SITE)).startswith(OOP_SITE):
        out.pop('page')
    if not str(out.get('map', PANORAMAX_OOP + '/')).startswith(PANORAMAX_OOP + '/'):
        out.pop('map')
    return out


def olhaoposto():
    """'olhaoposto:<id do posto>' -> {src, credit, license, page, map, published}.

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
            'src': versioned(p['thumb'], p.get('photoId') or p.get('panoramax')),
            'credit': p.get('credit') or "olh'o'posto",
            'license': lic,
            'page': p.get('page'),
            'map': oop_viewer(p['panoramax']) if p.get('panoramax') else None,
            'published': p.get('publishedAt'),
        }
    return out


def olhaoposto_others():
    """'olhaoposto-photo:<id>' -> {src, credit, license, page, map, published, site}.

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


def main():
    try:
        with open(INDEX, encoding='utf-8') as f:
            old = json.load(f)
    except (OSError, ValueError):
        old = {}
    index = {}
    for prefix, fetch in (('olhaoposto:', olhaoposto), ('olhaoposto-photo:', olhaoposto_others)):
        try:
            index.update({r: k for r, m in fetch().items() if (k := kept_oop(m)) is not None})
        except Exception as e:  # noqa: BLE001 — um pedido em baixo não trava o outro
            print(f"aviso: olh'o'posto ({prefix}) falhou ({e})")
            # A cópia da última vez passa outra vez pelas mesmas regras: não
            # se confia na validação de uma corrida antiga.
            index.update({r: k for r, o in old.items()
                          if r.startswith(prefix) and isinstance(o, dict) and (k := kept_oop(o)) is not None})
    index = {k: index[k] for k in sorted(index)}
    with open(INDEX, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
    print(f"{len(index)} fotos do olh'o'posto ligadas -> {INDEX}")


if __name__ == '__main__':
    main()
