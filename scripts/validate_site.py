#!/usr/bin/env python3
"""Valida o site gerado (site/) antes de o commitar ou publicar.

    python3 scripts/validate_site.py          # valida site/
    python3 scripts/validate_site.py DIR      # valida outra cópia (testes)

Corre no refresh.yml a seguir ao build, antes do artifact e do commit, no
pr-checks.yml em cada PR e no pages.yml antes de cada deploy (sobre as páginas
que gera com os dados do artifact network). Falha
(exit != 0) se:
  1. faltar um ficheiro esperado (páginas, js, css, fonte, ícones, dados) ou
     houver em site/ um ficheiro ou link fora da lista fechada (o pages.yml
     publica a pasta inteira);
  2. uma cópia de assets/ ou brand/ em site/ estiver desatualizada (falta correr
     scripts/build_site.py);
  3. algum site/data/*.json não fizer parse ou tiver NaN/Infinity;
  4. site_data.check() encontrar erros (chaves ou campos em falta);
  5. uma página tiver <script> inline, atributos on*=, URLs javascript:,
     marcadores <!--PANEL/SNAPSHOT/CHROME/GROUP--> por substituir, CSP em falta (ou
     depois do primeiro <script>), ou script-src diferente de 'self';
  6. um painel pré-renderizado (site/data/panels.json, que vai para
     rede.html/operadores.html) tiver <script, on*= ou javascript:;
  7. algum site/*.js usar innerHTML, outerHTML, insertAdjacentHTML,
     document.write, eval( ou new Function (texto de terceiros, como nomes do
     OSM, só entra no DOM como nó de texto);
  8. a lista SITE_FILES do refresh.yml (o que o job publish aceita) não for
     igual à lista de ficheiros esperados;
  9. algum js falhar `node --check`, ou o teste de comportamento em node de
     boot.js + common.js falhar (NAP.applyLive com dados sintéticos).

Sem node: falha no GitHub Actions (como o antigo validate_dashboard.py, que
falhava sempre); em local avisa e salta só os passos 9.

Só usa stdlib + node.
"""
import html.parser
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_site  # noqa: E402
import price_kinds  # noqa: E402
import site_data  # noqa: E402

errors = []


def fail(msg):
    errors.append(msg)
    print(f'FAIL: {msg}', file=sys.stderr)


def expected_files():
    files = set(build_site.PAGES) | set(build_site.PAGES_EN) | set(build_site.STATIC) | set(build_site.EXTRA) | set(build_site.CHROME_EXTRA)
    files |= {'data/' + f for f in site_data.FILES}
    files.add('data/opc.json')
    files.add('data/' + build_site.HISTORY)
    files.add('data/' + build_site.YEARS)
    files.add('data/' + build_site.CONFIRM)
    files |= {'data/' + n for n in build_site.DATA_COPY.values()}
    return files


# ---------------------------------------------------------------------------
# 1. lista fechada
def check_file_set(site, expected):
    found = set()
    for dirpath, dirnames, filenames in os.walk(site, followlinks=False):
        for name in dirnames + filenames:
            p = os.path.join(dirpath, name)
            rel = os.path.relpath(p, site).replace(os.sep, '/')
            if os.path.islink(p):
                fail(f'{rel}: link simbólico em site/')
            elif os.path.isfile(p):
                found.add(rel)
            elif not os.path.isdir(p):
                fail(f'{rel}: não é ficheiro normal nem pasta')
    for rel in sorted(expected - found):
        fail(f'{rel}: ficheiro esperado em falta')
    for rel in sorted(found - expected):
        fail(f'{rel}: ficheiro fora da lista (build_site.PAGES/STATIC/EXTRA, '
             f'site_data.FILES); o pages.yml publicava-o sem validação')
    print(f'lista fechada: {len(found & expected)}/{len(expected)} ficheiros')


# 2. cópias de assets/ e brand/ em dia
def check_copies(site):
    pairs = [(rel, os.path.join(ROOT, build_site.source(rel))) for rel in build_site.STATIC]
    pairs += [(rel, os.path.join(ROOT, 'assets', rel)) for rel in build_site.EXTRA]
    n = 0
    for rel, src in pairs:
        dst = os.path.join(site, rel)
        if not (os.path.isfile(src) and os.path.isfile(dst)):
            continue  # falta já reportada no passo 1
        with open(src, 'rb') as a, open(dst, 'rb') as b:
            if a.read() != b.read():
                fail(f'{rel}: diferente de {os.path.relpath(src, ROOT)}; '
                     f'correr python3 scripts/build_site.py')
            else:
                n += 1
    print(f'cópias de assets/ e brand/: {n} em dia')


# 3. + 4. dados
def _no_constant(name):
    raise ValueError(f'{name} não é JSON válido')


def check_data(site):
    ok = True
    for name in list(site_data.FILES) + ['opc.json', build_site.CONFIRM] + list(build_site.DATA_COPY.values()):
        p = os.path.join(site, 'data', name)
        if not os.path.isfile(p):
            ok = False
            continue
        try:
            with open(p, encoding='utf-8') as fh:
                json.load(fh, parse_constant=_no_constant)
        except ValueError as e:
            fail(f'data/{name}: {e}')
            ok = False
    if not ok:
        return
    try:
        data = site_data.load(site)
    except ValueError as e:
        fail(f'site_data.load: {e}')
        return
    errs = site_data.check(data)
    for e in errs:
        fail(f'site_data.check: {e}')
    if not errs:
        print(f'dados OK: {len(data["sites"])} locais, {len(data["points"])} pontos, '
              f'snapshot {data.get("snapshot")}')


# 5. + 6. HTML
URL_ATTRS = {'href', 'src', 'action', 'formaction', 'xlink:href', 'data', 'poster', 'background'}
BAD_SCHEMES = ('javascript:', 'vbscript:')
PANEL_BAD_TAGS = {'script', 'iframe', 'frame', 'object', 'embed', 'base', 'meta', 'link',
                  'form', 'style'}
MARKER_RE = re.compile(r'<!--\s*(?:PANEL:\w*|SNAPSHOT|CHROME:\w*|GROUP:\w*)\s*-->')


def _scheme(v):
    # o parser já descodifica entidades; tira espaços e controlo como o browser
    return re.sub(r'[\x00-\x20]', '', v or '').lower()


class Scan(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.scripts = []      # (src, tem_corpo, posição)
        self.ldjson = []       # corpos de <script type="application/ld+json"> (dados, não correm)
        self._ld = None
        self.csp = []          # (content, posição)
        self.handlers = []     # (tag, atributo)
        self.bad_urls = []     # (tag, atributo, valor)
        self.styled = []       # tags com atributo style (a CSP não o deixa correr)
        self.tags = []
        self._in_script = None
        self._pos = 0

    def handle_starttag(self, tag, attrs):
        self._pos += 1
        self.tags.append(tag)
        a = {}
        for k, v in attrs:
            k = k.lower()
            a[k] = v
            if k == 'style':
                self.styled.append(tag)
            if k.startswith('on'):
                self.handlers.append((tag, k))
            if k in URL_ATTRS or k == 'srcdoc':
                if k == 'srcdoc' or _scheme(v).startswith(BAD_SCHEMES):
                    self.bad_urls.append((tag, k, (v or '')[:60]))
        if tag == 'meta' and (a.get('http-equiv') or '').lower() == 'content-security-policy':
            self.csp.append((a.get('content') or '', self._pos))
        if tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json' and not a.get('src'):
            self._ld = []
            self.ldjson.append(self._ld)
        elif tag == 'script':
            self._in_script = [a.get('src'), False, self._pos]
            self.scripts.append(self._in_script)

    handle_startendtag = handle_starttag

    def handle_endtag(self, tag):
        if tag == 'script':
            self._in_script = None
            self._ld = None

    def handle_data(self, data):
        if self._ld is not None:
            self._ld.append(data)
        if self._in_script is not None and data.strip():
            self._in_script[1] = True


def scan(text):
    s = Scan()
    s.feed(text)
    s.close()
    return s


def csp_directives(content):
    out = {}
    for part in content.split(';'):
        toks = part.split()
        if toks:
            out[toks[0].lower()] = toks[1:]
    return out


def check_pages(site, expected):
    js = {f for f in expected if f.endswith('.js')}
    html_files = sorted(f for f in expected if f.endswith('.html'))
    for rel in html_files:
        p = os.path.join(site, rel)
        if not os.path.isfile(p):
            continue
        with open(p, encoding='utf-8') as fh:
            text = fh.read()
        s = scan(text)
        strict = rel in build_site.PAGES + build_site.PAGES_EN + build_site.CHROME_EXTRA
        for tag, attr in s.handlers:
            fail(f'{rel}: atributo {attr}= em <{tag}> (handler inline)')
        for tag, attr, v in s.bad_urls:
            fail(f'{rel}: {attr} perigoso em <{tag}>: {v!r}')
        if not s.csp:
            fail(f'{rel}: sem <meta http-equiv="Content-Security-Policy">')
        if not strict:
            if any(body for _, body, _ in s.scripts):
                print(f'aviso: {rel} tem <script> inline (página fora de build_site.PAGES; '
                      f'não exige script-src \'self\')')
            continue
        for parts in s.ldjson:
            try:
                ld = json.loads(''.join(parts))
            except ValueError:
                fail(f'{rel}: JSON-LD inválido')
            else:
                if not isinstance(ld, dict) or ld.get('@context') != 'https://schema.org':
                    fail(f'{rel}: JSON-LD sem @context schema.org')
        if rel in ('index.html', 'rede.html', 'operadores.html') and not s.ldjson:
            fail(f'{rel}: sem JSON-LD')
        left = MARKER_RE.findall(text)
        if left:
            fail(f'{rel}: marcadores por substituir: {left}')
        if len(s.csp) > 1:
            fail(f'{rel}: {len(s.csp)} metas CSP (deve haver uma)')
        if s.csp:
            content, pos = s.csp[0]
            first_script = min((sp for _, _, sp in s.scripts), default=None)
            if first_script is not None and first_script < pos:
                fail(f'{rel}: a CSP vem depois do primeiro <script> (não o cobre)')
            if csp_directives(content).get('style-src') != ["'self'"]:
                fail(f'{rel}: style-src tem de ser exatamente \'self\' (sem unsafe-inline)')
            for tag in s.styled:
                fail(f'{rel}: atributo style em <{tag}> (a CSP não o deixa correr; usar uma classe)')
            ssrc = csp_directives(content).get('script-src')
            if ssrc != ["'self'"]:
                fail(f'{rel}: script-src tem de ser exatamente \'self\', é {ssrc}')
        for src, body, _ in s.scripts:
            if body:
                fail(f'{rel}: <script> com corpo inline')
            if not src:
                fail(f'{rel}: <script> sem src')
            elif src.removeprefix('/') not in js:  # só uma barra: //boot.js é outro domínio
                fail(f'{rel}: <script src="{src}"> fora dos js do site ({sorted(js)})')
    print(f'páginas verificadas: {", ".join(html_files)}')


def check_panels(site):
    p = os.path.join(site, 'data', 'panels.json')
    try:
        with open(p, encoding='utf-8') as fh:
            panels = json.load(fh)
    except (OSError, ValueError):
        return  # já reportado
    n = 0
    for key, blob in sorted(panels.items()):
        if not blob:
            continue
        if not isinstance(blob, str):
            fail(f'panels.json {key}: não é texto')
            continue
        n += 1
        if '<script' in blob.lower():
            fail(f'painel {key}: contém <script')
        s = scan(blob)
        for tag in sorted(set(s.tags) & PANEL_BAD_TAGS):
            fail(f'painel {key}: elemento <{tag}>')
        for tag, attr in s.handlers:
            fail(f'painel {key}: atributo {attr}= em <{tag}>')
        for tag, attr, v in s.bad_urls:
            fail(f'painel {key}: {attr} perigoso em <{tag}>: {v!r}')
    print(f'painéis pré-renderizados: {n} verificados')


# 7. sinks de HTML/código no JS
SINKS = [
    (re.compile(r'\binnerHTML\b'), 'innerHTML'),
    (re.compile(r'\bouterHTML\b'), 'outerHTML'),
    (re.compile(r'\binsertAdjacentHTML\b'), 'insertAdjacentHTML'),
    (re.compile(r'\bdocument\s*\.\s*write(ln)?\b'), 'document.write'),
    (re.compile(r'\beval\s*\('), 'eval('),
    (re.compile(r'\bnew\s+Function\b'), 'new Function'),
    (re.compile(r'\bFunction\s*\('), 'Function('),
]


# Third-party code copied as published (the "Mapa detalhado" libraries): the
# sink rule is for this site's own code, so these are exempt, but only byte for
# byte as reviewed. Updating one means a new hash here, in the same PR.
VENDOR = {
    'vendor/maplibre/maplibre-gl.mjs': 'e02cb08c572fd0950a75343cd558099c2a1dbbaf67f26b0c96f115431962d1ae',
    'vendor/maplibre/maplibre-gl-worker.mjs': '73d7a024a4efe1a46e49db193e18cfe33271e3ecc652ec7542c281a4ef5f0f04',
    'vendor/maplibre/maplibre-gl.css': 'a90798a1953017790e590f7e1bd35ff103a8a4263972cb47290b78adf86f8c20',
    'vendor/pmtiles/pmtiles.js': 'caf981bc46f6327ee7e65d5dc964d89d38a69f60edca2bd4c5c890c21b554c6c',
    'vendor/basemaps/basemaps.mjs': '9d6ee63bee82fd4af79bedaaab538f904341b35fbc1f6254b86166aa4ee24cf1',
}


def check_vendor(site):
    for rel, want in sorted(VENDOR.items()):
        p = os.path.join(site, rel)
        try:
            with open(p, 'rb') as fh:
                got = hashlib.sha256(fh.read()).hexdigest()
        except OSError:
            fail(f'{rel}: em falta')
            continue
        if got != want:
            fail(f'{rel}: sha256 {got} não é o revisto ({want}); atualizar VENDOR só com a nova versão revista')
    print(f'vendor: {len(VENDOR)} ficheiros iguais aos revistos')


def check_sinks(site, expected):
    for rel in sorted(f for f in expected if f.endswith(('.js', '.mjs')) and f not in VENDOR):
        p = os.path.join(site, rel)
        if not os.path.isfile(p):
            continue
        with open(p, encoding='utf-8') as fh:
            for lineno, line in enumerate(fh, 1):
                for rx, name in SINKS:
                    if rx.search(line):
                        fail(f'{rel}:{lineno}: usa {name} — texto de dados tem de '
                             f'entrar como nó de texto (NAP.el / textContent)')
    print('js sem innerHTML/outerHTML/insertAdjacentHTML/document.write/eval/Function')


# 8. lista do job publish
def check_publish_list(expected):
    p = os.path.join(ROOT, '.github', 'workflows', 'refresh.yml')
    try:
        with open(p, encoding='utf-8') as fh:
            lines = fh.read().splitlines()
    except OSError:
        print('aviso: .github/workflows/refresh.yml não existe; SITE_FILES não verificado')
        return
    listed = None
    for i, line in enumerate(lines):
        m = re.match(r'^(\s*)SITE_FILES:\s*>-?\s*$', line)
        if not m:
            continue
        ind = len(m.group(1))
        listed = []
        for nxt in lines[i + 1:]:
            if nxt.strip() and len(nxt) - len(nxt.lstrip()) <= ind:
                break
            listed += nxt.split()
        break
    if listed is None:
        fail('refresh.yml: bloco "SITE_FILES: >-" não encontrado')
        return
    got = set(listed)
    if len(got) != len(listed):
        fail('refresh.yml: SITE_FILES tem entradas repetidas')
    for rel in sorted(expected - got):
        fail(f'refresh.yml: SITE_FILES não tem {rel} (o publish recusava o refresh)')
    for rel in sorted(got - expected):
        fail(f'refresh.yml: SITE_FILES tem {rel}, que o build não produz')
    if got == expected:
        print(f'refresh.yml SITE_FILES = lista esperada ({len(got)})')


# 9. node
STUB = r"""
'use strict';
const nop = () => {};
function mkNode(tag) {
  return { nodeType: tag ? 1 : 3, tagName: tag, childNodes: [], attrs: {}, className: '',
    textContent: '', firstChild: null,
    appendChild(c) { this.childNodes.push(c); this.firstChild = this.childNodes[0]; return c; },
    removeChild(c) { this.childNodes.splice(this.childNodes.indexOf(c), 1); this.firstChild = this.childNodes[0] || null; return c; },
    replaceChildren(...kids) { this.childNodes = []; this.firstChild = null; kids.forEach((k) => this.appendChild(k)); },
    setAttribute(k, v) { this.attrs[k] = String(v); }, getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; },
    addEventListener: nop };
}
globalThis.window = globalThis;
globalThis.addEventListener = nop;
globalThis.NAP_NO_LIVE = true;
globalThis.document = {
  documentElement: { _a: {}, setAttribute(k, v) { this._a[k] = String(v); },
    getAttribute(k) { return k in this._a ? this._a[k] : null; }, removeAttribute(k) { delete this._a[k]; } },
  createElement: (t) => mkNode(t),
  createTextNode: (s) => { const n = mkNode(null); n.textContent = String(s); return n; },
  querySelector: () => null, querySelectorAll: () => [], getElementById: () => null,
  addEventListener: nop,
};
globalThis.location = { search: '', href: 'https://postos.ocarroeletrico.com/' };
// node >= 21 tem navigator/localStorage nativos só de leitura: a atribuição
// direta falha em silêncio, por isso instalam-se com defineProperty.
const stubNavigator = { language: 'pt-PT', languages: ['pt-PT', 'pt'] };
const stubStorage = { _s: {},
  getItem(k) { return Object.prototype.hasOwnProperty.call(this._s, k) ? this._s[k] : null; },
  setItem(k, v) { this._s[k] = String(v); }, removeItem(k) { delete this._s[k]; } };
Object.defineProperty(globalThis, 'navigator', { value: stubNavigator, configurable: true, writable: true });
Object.defineProperty(globalThis, 'localStorage', { value: stubStorage, configurable: true, writable: true });
"""

PROBE = r"""
function ok(c, msg) { if (!c) throw new Error(msg); }
ok(window.NAPAPP && window.NAPAPP.state.lang === 'pt', 'boot.js: idioma pt não detetado');
const NAP = window.NAP;
ok(NAP && typeof NAP.applyLive === 'function', 'common.js: NAP.applyLive em falta');
// texto de dados entra como nó de texto, nunca como HTML
const b = NAP.el('b', null, '<img src=x onerror=alert(1)>');
ok(b.childNodes.length === 1 && b.childNodes[0].nodeType === 3, 'NAP.el não criou nó de texto');

const now = Date.parse('2026-11-09T10:00:00Z');
const fresh = '2026-11-09T09:55:00Z';
const pts = () => [
  { point_id: '1', site_external_id: 'AMD-00051', status: 'available' },  // EZC-AMD-00051: acaba em -ext
  { point_id: '2', site_external_id: 'LSB-00002', status: 'available' },  // igual ao ext
  { point_id: '3', site_external_id: 'X-1', status: 'available' },        // ambíguo: A-X-1 e B-X-1
  { point_id: '4', site_external_id: 'Y-4', status: 'available' },        // estado fora da lista
  { point_id: '5', site_external_id: 'ABC-5', status: 'available' },      // XABC-5: sem '-' antes
];
const P = {
  'EZC-AMD-00051/1': { s: 'charging' }, 'LSB-00002/2': { s: 'outOfOrder' },
  'A-X-1/3': { s: 'charging' }, 'B-X-1/3': { s: 'charging' },
  'Y-4/4': { s: '<img src=x onerror=alert(1)>' }, 'XABC-5/5': { s: 'charging' },
};
const same = (ps) => ps.every((p) => p.status === 'available');

let ps = pts();
let r = NAP.applyLive({ publishedAt: fresh, points: P }, ps, now);
ok(r && r.stale === false && r.n === 2 && r.m === 5, 'resultado inesperado: ' + JSON.stringify(r));
ok(ps[0].status === 'charging', 'site id a acabar em -ext não casou');
ok(ps[1].status === 'outOfOrder', 'site id igual ao ext não casou');
ok(ps[2].status === 'available', 'ambíguo foi aplicado');
ok(ps[3].status === 'available', 'estado desconhecido foi aceite');
ok(ps[4].status === 'available', 'sufixo sem "-" casou');

ps = pts();
r = NAP.applyLive({ publishedAt: fresh, points: { 'Y-4/4': { s: 'bogus' } } }, ps, now);
ok(r === null && same(ps), 'só estado desconhecido: devia devolver null sem mexer');

ps = pts();
r = NAP.applyLive({ publishedAt: new Date(now - 181 * 60000).toISOString(), points: P }, ps, now);
ok(r && r.stale === true && same(ps), 'ficheiro com 181 min não marcado stale: ' + JSON.stringify(r));
ps = pts();
r = NAP.applyLive({ publishedAt: new Date(now - 179 * 60000).toISOString(), points: P }, ps, now);
ok(r && r.stale === false && r.n === 2, 'ficheiro com 179 min recusado');

const bad = [null, undefined, 'x', 42, [], {}, { points: P }, { publishedAt: 'lixo', points: P },
             { publishedAt: fresh }, { publishedAt: fresh, points: null }, { publishedAt: fresh, points: 'x' }];
bad.forEach((o, i) => {
  const q = pts();
  ok(NAP.applyLive(o, q, now) === null && same(q), 'entrada malformada #' + i + ' aceite');
});
ok(NAP.isLive({ t: now - 179 * 60000 }, now) && !NAP.isLive({ t: now - 181 * 60000 }, now) && !NAP.isLive(null, now), 'isLive: limite de 180 min');
const pr = () => [{ site_external_id: 'S', point_id: '1', status: 'available', pair: ['2'] }, { site_external_id: 'S', point_id: '2', status: 'charging' }];
let sp = pr(); NAP.applyLive({ publishedAt: fresh, points: { 'S/1': { s: 'outOfOrder' } } }, sp, now);
ok(sp[0].status === 'outOfOrder', 'o estado semanal do par não ocupa uma tomada avariada ao vivo');
sp = pr(); NAP.applyLive({ publishedAt: fresh, points: { 'S/1': { s: 'outOfOrder' }, 'S/2': { s: 'charging' } } }, sp, now);
ok(sp[0].status === 'shared', 'par ao vivo: a tomada está em uso');
console.log('applyLive OK');
"""


NOMINATIM_PROBE = r"""
import assert from 'node:assert/strict';
import { findPlace, mayAsk, readDirectional } from %s;

assert.equal(mayAsk('38.72N, 9.14W'), false);
assert.deepEqual(readDirectional('38.72N, 9.14W'), { name: '', lat: 38.72, lon: -9.14, bbox: null });
assert.deepEqual(readDirectional('38,72° N 9,14° O'), { name: '', lat: 38.72, lon: -9.14, bbox: null });
assert.equal(readDirectional('38.72N, 9.14'), null);
assert.equal(readDirectional('91N, 9W'), null);
assert.equal(readDirectional('Lisboa'), null);
assert.equal(mayAsk('Lisboa'), true);
assert.equal(mayAsk('Rua 5 de Outubro'), true);

const calls = [];
const get = async (url, init) => {
  calls.push({ at: Date.now(), url, init });
  return { ok: true, status: 200, json: async () => [{ lat: '38.7', lon: '-9.1', display_name: 'Lisboa, Portugal' }] };
};

const local = await findPlace('38.72N, 9.14W', { lang: 'pt', current: () => true, get });
assert.deepEqual(local, { name: '', lat: 38.72, lon: -9.14, bbox: null });
assert.equal(await findPlace('91N, 9W', { lang: 'pt', current: () => true, get }), null);
assert.equal(await findPlace('38.72N, 9.14', { lang: 'pt', current: () => true, get }), null);
assert.equal(calls.length, 0);

// A superseded lookup that has not been sent yet sends nothing.
assert.equal(await findPlace('Porto', { lang: 'pt', current: () => false, get }), undefined);
assert.equal(calls.length, 0);

// Two calls at once still respect the one-request-a-second gap.
const [a, b] = await Promise.all([
  findPlace('Lisboa', { lang: 'pt', current: () => true, get }),
  findPlace('Porto', { lang: 'pt', current: () => true, get }),
]);
assert.equal(a.name, 'Lisboa, Portugal');
assert.equal(b.name, 'Lisboa, Portugal');
assert.equal(calls.length, 2);
assert.ok(calls[1].at - calls[0].at >= 1000, 'gap entre pedidos: ' + (calls[1].at - calls[0].at));
assert.match(calls[0].url, /^https:\/\/nominatim\.openstreetmap\.org\/search\?.*countrycodes=pt/);
assert.equal(calls[0].init.credentials, 'omit');
assert.equal(calls[0].init.referrerPolicy, 'strict-origin');
console.log('nominatim.js OK');
"""


def check_node(site, expected):
    if not shutil.which('node'):
        if os.environ.get('GITHUB_ACTIONS'):
            fail('node não encontrado (necessário para node --check e o teste de applyLive)')
        else:
            print('aviso: node não encontrado; node --check e teste de applyLive saltados',
                  file=sys.stderr)
        return
    js = sorted(f for f in expected if f.endswith(('.js', '.mjs')))
    for rel in js:
        p = os.path.join(site, rel)
        if not os.path.isfile(p):
            continue
        r = subprocess.run(['node', '--check', p], capture_output=True, text=True)
        if r.returncode != 0:
            fail(f'{rel}: node --check: {r.stderr[-400:]}')
    print(f'node --check: {len(js)} ficheiros')
    try:
        with open(os.path.join(site, 'boot.js'), encoding='utf-8') as fh:
            boot = fh.read()
        with open(os.path.join(site, 'common.js'), encoding='utf-8') as fh:
            common = fh.read()
        with open(os.path.join(site, 'uso.js'), encoding='utf-8') as fh:
            uso = fh.read()
        with open(os.path.join(site, 'paragens.js'), encoding='utf-8') as fh:
            stops = fh.read()
    except OSError:
        return  # falta já reportada
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, 'probe.js')
        with open(path, 'w', encoding='utf-8') as fh:
            # boot.js e common.js correm no âmbito global do browser: cada um
            # vai num bloco próprio para os 'use strict' não se misturarem.
            fh.write(STUB + '\n;(0, eval)(' + json.dumps(boot) + ');\n'
                     ';(0, eval)(' + json.dumps(common) + ');\n;(0, eval)(' + json.dumps(uso) + ');\n'
                     ';(0, eval)(' + json.dumps(stops) + ');\n'
                     + PROBE + price_probe(site) + SESSION_PROBE + uso_probe() + STOPS_PROBE)
        r = subprocess.run(['node', path], capture_output=True, text=True, cwd=tmp)
    if r.returncode != 0:
        msg = next((ln.strip() for ln in r.stderr.splitlines() if re.match(r'\s*\w*Error\b', ln)),
                   r.stderr.strip()[-600:])
        fail(f'boot.js + common.js em node: {msg}')
    else:
        print(r.stdout.strip() or 'applyLive OK')
    nom = os.path.join(site, 'nominatim.js')
    if os.path.isfile(nom):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'nominatim_probe.mjs')
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(NOMINATIM_PROBE % json.dumps(pathlib.Path(nom).resolve().as_uri()))
            r = subprocess.run(['node', path], capture_output=True, text=True, cwd=tmp)
        if r.returncode != 0:
            msg = next((ln.strip() for ln in r.stderr.splitlines() if re.match(r'\s*\w*Error\b', ln)),
                       r.stderr.strip()[-600:])
            fail(f'nominatim.js em node: {msg}')
        else:
            print(r.stdout.strip() or 'nominatim.js OK')


# uso.js encontra o histórico de um posto em data/sites/<xx>.json.gz pelo mesmo
# hash que o scripts/site_history.py usa ao escrever (shard_of): se divergirem, o
# detalhe pede o ficheiro errado e diz "sem histórico" a todos os postos.
USO_IDS = ['GLP-GDM-00060', 'EZC-AMD-00051', 'MOBI-AMD-00001', 'CNT-0002PL0012', 'á', 'LSB-00380']


def uso_probe():
    from site_history import shard_of
    want = {i: shard_of(i) for i in USO_IDS}
    return '''
;(function () {
  var want = %s;
  Object.keys(want).forEach(function (id) {
    var got = NAP_USO.shardOf(id);
    if (got !== want[id]) throw new Error('uso.js shardOf(' + id + ') = ' + got + ', site_history.py escreve em ' + want[id]);
  });
  var ref = { hours: { from: '2026-01-01T02:00:00Z', n: 3 }, days: { from: '2026-01-01', n: 2 }, months: { list: ['2025-12', '2026-01'] } };
  var old = { hours: { from: '2026-01-01T00:00:00Z', n: 3 }, days: { from: '2025-12-31', n: 2 }, months: { list: ['2025-12'] } };
  var a = JSON.stringify(NAP_USO.align(ref, old, { h: [[1], [2], [3]], d: [[4], [5]], m: [[6]] }));
  if (a !== '{"h":[[3],0,0],"d":[[5],0],"m":[[6],0]}') throw new Error('uso.js align: ' + a);
  console.log('uso.js shardOf = site_history.shard_of em ' + Object.keys(want).length + ' casos');
})();
''' % json.dumps(want)


# A escolha que paragens.js faz ao abrir: o estado ao vivo tira as cheias, o
# histórico ordena as outras e só se diz "podes parar" com tudo livre.
STOPS_PROBE = r'''
;(function () {
  // 8 de janeiro de 2026, quinta-feira, 09:00 em Lisboa.
  var now = Date.UTC(2026, 0, 8, 9), q = function (h, x) { var a = new Array(49).join('1').split(''); a[h] = x; return a.join(''); };
  var sites = { S: { npts: 2, hb: q(9, '0') }, A: { npts: 4, hb: q(9, '0') }, B: { npts: 4, hb: q(9, '0') } }, st = {};
  var cx = { live: true, now: now, site: function (i) { return sites[i]; },
    pts: function (s) { var id = Object.keys(sites).filter(function (k) { return sites[k] === s; })[0]; return st[id].map(function (x) { return { connectors: 'CCS Combo2', kw: 150, status: x, live: x !== 'weekly' }; }); } };
  var stop = { sites: ['S'], how: 'share', alone: 43, second: 86, alternatives: [
    { sites: ['A'], at: 'A', name: 'A', km: 9, min: 8, detour: 4, charge: 27, ccs: 6 }, { sites: ['B'], at: 'B', name: 'B', km: 20, min: 14, detour: 4, charge: 27, ccs: 4 }] };
  var F = 'available', C = 'charging', O = 'outOfOrder', free = [F, F, F, F], full = [C, C, C, C];
  var is = function (what, got, want) { if (JSON.stringify(got) !== JSON.stringify(want)) throw new Error('paragens.js ' + what + ': ' + JSON.stringify(got) + ', esperado ' + JSON.stringify(want)); };
  var go = function (s, a, b) { st = { S: s, A: a, B: b }; var v = NAP_STOPS.advise(stop, cx); return [v.here, v.stop, v.best.a.name, v.best.full]; };
  is('a mais perto', go([F, C], free, free), ['busy', false, 'A', false]);
  is('a cheia sai', go([C, C], full, free), ['full', false, 'B', false]);
  is('todas cheias', go([O, O], full, full), ['down', false, 'A', true]);
  var U = 'unknown', none = [U, U, U, U], dead = [O, O, O, O];
  is('sem estado não é cheia', go([F, C], none, full), ['busy', false, 'A', false]);
  is('aqui sem estado não é cheio', go([C, U], free, free), [null, false, 'A', false]);
  is('avariada não é cheia', go([C, C], dead, full), ['full', false, 'B', true]);
  st = { S: [C, C], A: dead, B: dead };
  is('todas avariadas', NAP_STOPS.advise(stop, cx).best, null);
  st = { S: [C, C], A: full, B: [C, F] };
  is('o local com lugar', NAP_STOPS.goal({ sites: ['A', 'B'], at: 'A', kw: 150 }, cx) === sites.B, true);
  st.A = [F, C];
  is('o local principal, se tem lugar', NAP_STOPS.goal({ sites: ['A', 'B'], at: 'A', kw: 150 }, cx) === sites.A, true);
  is('estado semanal não é livre', go(['weekly', 'weekly'], free, free), [null, false, 'A', false]);
  var half = { kw: 50, fullKw: 25 };
  is('carga para lá chegar', [NAP_STOPS.topUp(half, { km: 20 }, true), NAP_STOPS.topUp(half, { km: 20 }, false),
    NAP_STOPS.topUp({ kw: 50, sharedKw: 50 }, { km: 20 }, false), NAP_STOPS.topUp({ kw: 50, nextKw: 22 }, { km: 20 }, false)], [9, 16, 16, 19]);
  var one = { sites: ['T', 'U'], kw: 50, sharedKw: 50, sharing: { site: 'T' } }, ac = C, dc = F, unit = 1;
  var trio = { live: true, now: now, site: function (id) { return { id: id }; }, pts: function (s) {
    return s.id === 'T' ? [{ connectors: 'CCS Combo2', kw: 50, status: F, live: true, u: 0 },
      { connectors: 'Type2', kw: 43, status: ac, live: true }, { connectors: 'CHAdeMO', status: dc, live: true, u: unit }]
      : [{ connectors: 'Type2', kw: 43, status: C, live: true }];
  } };
  var power = function () { return NAP_STOPS.topUp(one, { km: 20 }, NAP_STOPS.advise(one, trio).lone); };
  is('o AC no mesmo grupo tira potência', power(), 16);
  ac = F;
  is('o AC de outro local não tira potência', power(), 9);
  dc = C;
  one.sharing.unit = 0;
  is('o outro carregador do mesmo local não tira potência', power(), 9);
  unit = 0;
  is('o CHAdeMO no mesmo carregador tira potência', power(), 16);
  is('avaria e livre', go([F, O], free, free), [null, false, 'A', false]);
  is('livre, mas lenta', go([F, F], free, free), ['free', false, 'A', false]);
  stop.alone = 40;
  is('livre e quase igual', go([F, F], free, free), ['free', true, 'A', false]);
  sites.S.hb = q(9, '6');
  is('livre, mas costuma encher', go([F, F], free, free), ['free', false, 'A', false]);
  sites.A.hb = q(9, '9');
  is('hora de ponta', Math.round(NAP_STOPS.usual(['A'], cx, 0) * 10), 9);
  is('uma hora depois', Math.round(NAP_STOPS.usual(['A'], cx, 60) * 10), 1);
  cx.live = false;
  is('sem estado ao vivo', go([C, C], full, full), [null, false, 'B', false]);
  is('arredonda a 5 minutos', [NAP_STOPS.dur(43), NAP_STOPS.dur(86), NAP_STOPS.dur(58)], ['45 min', '1 h 25', '1 h']);
  console.log('paragens.js: escolhas e potência partilhada OK');
})();
'''


# Os tipos de preço têm a regra em dois sítios, scripts/price_kinds.py e
# NAP.prices (common.js): correm os dois sobre os mesmos casos e têm de dar igual.
PRICE_CASES = [
    {'regime': 'mobie', 'fees': {'REGULAR': {'flat': [0.4], 'energy': [0.13],
                                             'time': [{'eur': 0.18, 'from': 30, 'to': None}, {'eur': 0, 'from': 0, 'to': 30}]},
                                 'AD_HOC_PAYMENT': {'energy': [0.55]}}, 'nap': None, 'nap_fees': None},
    {'regime': 'mobie', 'fees': {'REGULAR': {'time': [{'eur': 0.033, 'from': 0, 'to': None}]}}, 'nap': None},
    {'regime': 'mobie', 'fees': {'REGULAR': {'energy': [0.0], 'flat': [0.26]},
                                 'AD_HOC_PAYMENT': {'flat': [0.21], 'energy': [0.32], 'time': [{'eur': 0.02, 'from': 0, 'to': None}]}}},
    {'regime': 'sem_ceme', 'fees': None, 'nap': 0.37, 'nap_fees': None},
    {'regime': 'sem_ceme', 'fees': None, 'nap': None},
    # Fora da MOBI.E não há taxa do operador nem ad hoc, mesmo que venham no registo.
    {'regime': 'sem_ceme', 'fees': {'REGULAR': {'energy': [0.1]}}, 'nap': 0.45},
    {'regime': 'mobie_sem_tarifa', 'fees': None, 'nap': None, 'nap_fees': {'kwh': 0.1, 'min': 0.02, 'flat': 0.26}},
    {'regime': 'mobie_sem_tarifa', 'fees': None, 'nap': None, 'nap_fees': {'min': 0.12}},
    {'regime': 'mobie_sem_tarifa', 'fees': None, 'nap': None, 'nap_fees': None},
    # A taxa do NAP só conta onde a MOBI.E não tem tarifa.
    {'regime': 'mobie', 'fees': {'REGULAR': {'energy': [0.1]}}, 'nap_fees': {'kwh': 0.6}},
]
PRICE_PROBE = '''
;(function () {
  var cases = %s, norm = function (o) {
    var out = {}; Object.keys(o).sort().forEach(function (k) { out[k] = { kwh: o[k].kwh, min: o[k].min, flat: o[k].flat }; }); return JSON.stringify(out); };
  cases.forEach(function (c) {
    var got = norm(NAP.prices(c.p)), want = norm(c.want);
    if (got !== want) throw new Error('NAP.prices difere de price_kinds.kinds em ' + JSON.stringify(c.p) + ': ' + got + ' em vez de ' + want);
  });
  console.log('NAP.prices = price_kinds.kinds em ' + cases.length + ' casos');
})();
'''


# NAP.sessionCost (common.js): o custo de uma sessão a um preço, contas feitas à mão.
# (preço, kWh, kW, custo esperado; None = sem custo)
SESSION_CASES = [
    # escalões fora de ordem e um escalão que começa a meio: 162,16 min, 0,18 nos últimos 132,16
    ({'regime': 'mobie', 'fees': PRICE_CASES[0]['fees']}, 'opc', 20, 7.4, 0.4 + 2.6 + 0.18 * (1200 / 7.4 - 30)),
    ({'regime': 'mobie', 'fees': PRICE_CASES[0]['fees']}, 'opc', 20, 22, 0.4 + 2.6 + 0.18 * (1200 / 22 - 30)),
    ({'regime': 'mobie', 'fees': PRICE_CASES[0]['fees']}, 'adhoc', 20, 7.4, 11.0),
    ({'regime': 'mobie', 'fees': PRICE_CASES[1]['fees']}, 'opc', 20, 11, 3.6),
    ({'regime': 'mobie', 'fees': PRICE_CASES[2]['fees']}, 'opc', 20, 3.7, 0.26),    # só a parte fixa
    ({'regime': 'mobie', 'fees': {'REGULAR': {'energy': [0], 'time': [{'eur': 0, 'from': 0, 'to': None}]}}}, 'opc', 20, 7.4, 0.0),
    ({'regime': 'mobie', 'fees': {'REGULAR': {'time': [{'eur': 0.1, 'from': 0, 'to': 10}, {'eur': 0.2, 'from': 10, 'to': None}]}}}, 'opc', 20, 60, 3.0),
    ({'regime': 'mobie_sem_tarifa', 'nap_fees': {'min': 0.12}}, 'napfee', 20, 50, 2.88),
    ({'regime': 'mobie', 'fees': {'REGULAR': {}}}, 'opc', 20, 7.4, None),   # sem componentes: não é 0 €
    ({'regime': 'mobie', 'fees': PRICE_CASES[1]['fees']}, 'opc', 20, 0, None),
]
SESSION_PROBE = '''
;(function () {
  var cases = %s;
  cases.forEach(function (c) {
    var got = NAP.sessionCost(NAP.prices(c[0])[c[1]], c[2], c[3]);
    if (c[4] === null ? got !== null : !(typeof got === 'number' && Math.abs(got - c[4]) < 1e-9))
      throw new Error('NAP.sessionCost(' + JSON.stringify(c.slice(0, 4)) + ') = ' + got + ' em vez de ' + c[4]);
  });
  console.log('NAP.sessionCost certo em ' + cases.length + ' casos');
})();
''' % json.dumps(SESSION_CASES)


def price_probe(site):
    cases = list(PRICE_CASES)
    try:   # e numa amostra das tomadas reais do site
        with open(os.path.join(site, 'data', 'points.json'), encoding='utf-8') as fh:
            pts = json.load(fh)['points']
        cases += [{k: p.get(k) for k in ('regime', 'fees', 'nap', 'nap_fees')} for p in pts[::37]]
    except (OSError, ValueError, KeyError) as e:
        print(f'aviso: price_probe sem amostra de points.json ({e})', file=sys.stderr)
    return PRICE_PROBE % json.dumps([{'p': p, 'want': price_kinds.kinds(p)} for p in cases])


def main(argv):
    site = argv[1] if len(argv) > 1 else os.path.join(ROOT, 'site')
    if not os.path.isdir(site):
        fail(f'{site} não existe; correr python3 scripts/build_site.py')
        return 1
    expected = expected_files()
    check_file_set(site, expected)
    check_copies(site)
    check_data(site)
    check_pages(site, expected)
    check_panels(site)
    check_vendor(site)
    check_sinks(site, expected)
    check_publish_list(expected)
    check_node(site, expected)
    if errors:
        print(f'\nvalidate_site: {len(errors)} erro(s)', file=sys.stderr)
        return 1
    print('\nvalidate_site OK')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
