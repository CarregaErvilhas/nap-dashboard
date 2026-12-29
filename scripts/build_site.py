"""Render the multi-page site into `site/` from the dashboard payload.

    python scripts/build_site.py            # re-render from site/data (no CSVs needed)

`build_dashboard.py` calls `render(data)` at the end of the weekly pipeline.
Pages are static files from `assets/site/`; the only build-time substitutions
are the pre-rendered panels (`<!--PANEL:name-->`), the snapshot date, the
live-status origin and the group page's cards (brand_kit.py). The mascots,
install.js and the font come from the brand/ submodule. Everything else is
fetched from `site/data/*.json`.
"""
import hashlib
import html as html_esc
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand_kit
import dashboard_payload
import site_data

SRC = 'assets/site'
PAGES = ('index.html', 'rede.html', 'explorar.html', 'operadores.html', 'grupo.html', 'estados.html', 'confirmar.html', 'volta.html')


# The English version of a page is a file of its own, for the search engines: same
# page, <html lang="en">, English title, description and links. The front end puts
# the text in English, as after the toggle. At the root and not in en/: the app's
# paths are relative. Names, titles and descriptions are read from common.js.
def _page_en():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, SRC, 'common.js'), encoding='utf-8') as fh:
        js = fh.read()
    names = re.search(r'var PAGE_EN = \{([^}]*)\};', js)
    names = dict(re.findall(r"(\w+): '([\w-]+\.html)'", names.group(1) if names else ''))
    text = r"'((?:[^'\\]|\\.)*)'"
    heads = {k: tuple(re.sub(r'\\(.)', r'\1', v) for v in (title, desc)) for k, title, desc in
             re.findall(rf'^    (\w+): \[{text}, {text}\]', js, re.M)}
    if not names or names.keys() - heads.keys():
        raise SystemExit('common.js: PAGE_EN ou HEAD_EN mudou de forma; ver _page_en()')
    return {f'{k}.html': (name, *heads[k]) for k, name in names.items()}


PAGE_EN = _page_en()  # 'rede.html' -> ('network.html', title, description)
PAGES_EN = tuple(v[0] for v in PAGE_EN.values())
# Copied as they are, from assets/site/ (or from brand/, see source()). privacidade/404/icons
# live in assets/ and keep their names.
STATIC = ('app.css', 'boot.js', 'common.js', 'operators.js', 'find.js', 'posto.js', 'local.js', 'uso.js', 'energia.js', 'paragens.js', 'rede.js', 'operadores.js', 'estados.js', 'confirmar.js', 'confirmar.css', 'volta-redirect.js',
          'explorar.js', 'explorar.css', 'grupo.js', 'grupo.css',
          # "Mapa detalhado" (mapa.mjs, loaded on demand) and the libraries it
          # imports, as published on npm; validate_site.VENDOR pins their sha256.
          'mapa.mjs',
          'vendor/maplibre/maplibre-gl.mjs', 'vendor/maplibre/maplibre-gl-worker.mjs',
          'vendor/maplibre/maplibre-gl.css', 'vendor/maplibre/LICENSE.txt',
          'vendor/pmtiles/pmtiles.js', 'vendor/pmtiles/LICENSE.txt',
          'vendor/basemaps/basemaps.mjs', 'vendor/basemaps/LICENSE.txt',
          # From the group's kit: install.js, the mascots (grupo.html) and Nunito.
          *brand_kit.FILES)
EXTRA = ('favicon.svg', 'favicon.ico',
         'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png',
         'llms.txt', 'og.png', 'site.webmanifest')
CHROME_EXTRA = ('privacidade.html', 'condicoes.html', '404.html')
# A barra diz que os operadores precisam de licença; nesta página, para
# corrigirem os seus dados, não precisam.
NO_LICENSE_BAR = ('operadores.html',)
# Static data copied as it is (assets/ -> site/data/): the OSM places and roads
# for the map, built by scripts/make_pt_basemap.py.
DATA_COPY = {'pt_basemap.json': 'basemap.json'}
# The time series for "Explorar" (scripts/explore_history.py, from the
# AmpereArchive). Optional like the Histórico panel: when this run has no fresh
# file, the committed one stays; with neither, the page hides the section.
HISTORY_SRC = 'data/explore_history.json'
HISTORY = 'history.json'
# The monthly aggregate of the whole archive, also for "Explorar". It is its own
# state: scripts/explore_years.py reads it, adds the days it lacks and rewrites it
# in place, so the build never touches it (and must never replace it with an empty one).
YEARS = 'years.json'
# "Por confirmar" (scripts/to_confirm.py). Optional the same way.
CONFIRM_SRC = 'data/to_confirm.json'
CONFIRM = 'confirmar.json'
CONFIRM_EMPTY = {'generated': None, 'groups': {}, 'rows': []}
HISTORY_EMPTY = {'generated': None, 'ops': [], 'pw': [], 'regions': [],
                 'daily': {'days': [], 'combos': [], 'n': [], 'down': [], 'unk': [], 'kw': []},
                 'hourly': {'start': None, 'hours': 0, 'sample_min': 15, 'samples': [], 'combos': [],
                            'tot': [], 'act': [], 'chg': [], 'down': [],
                            'back': {'ts': [], 'combos': [], 'act': [], 'chg': []}}}


def source(rel):
    """Where a STATIC file is copied from."""
    return os.path.join(brand_kit.DIR if rel in brand_kit.FILES else SRC, rel)


def write_optional(outdir, src, name, empty):
    """This run's `src`, else the committed file, else `empty`."""
    dst = os.path.join(outdir, 'data', name)
    try:
        with open(src, encoding='utf-8') as fh:
            hist = json.load(fh)
    except (OSError, ValueError):
        if os.path.exists(dst):
            return
        hist = empty
    with open(dst, 'w', encoding='utf-8') as fh:
        json.dump(hist, fh, ensure_ascii=False, separators=(',', ':'), allow_nan=False)


PANELS = ('news', 'facts', 'errs', 'hubs', 'hist')
OPC_REPORT = 'data/opc_report.json'
INSIGHTS_REPORT = 'Agents-outputs/insights-results.json'
REPO_BLOB = 'https://github.com/CarregaErvilhas/nap-dashboard/blob/main'
REPORT_URL = f'{REPO_BLOB}/Agents-outputs/anomalias-results.md'
EVIDENCE_URL = f'{REPO_BLOB}/Agents-outputs/anomalias-evidence.csv'
DETAILS_URL = f'{REPO_BLOB}/Agents-outputs/anomalias-details.md'


def write_opc_json(outdir='site', report_path=OPC_REPORT, insights_path=INSIGHTS_REPORT):
    """Build `site/data/opc.json` from deterministic report + weekly insights.

    The published `insights` block in `site/data/opc.json` is carried forward on every
    rebuild, with or without a fresh report. When `data/opc_report.json` is absent (e.g.
    `python3 scripts/build_site.py` running without CSVs) the whole existing file is kept.
    A valid `Agents-outputs/insights-results.json` replaces the block; an absent,
    unreadable or empty one leaves it untouched (never withdraws it).
    """
    dst = os.path.join(outdir, 'data', 'opc.json')
    prior_insights = None
    if os.path.exists(dst):
        try:
            with open(dst, encoding='utf-8') as fh:
                prior = json.load(fh)
            if isinstance(prior, dict):
                prior_insights = prior.get('insights')
        except (OSError, ValueError):
            prior_insights = None
    base = None
    if os.path.exists(report_path):
        with open(report_path, encoding='utf-8') as fh:
            base = json.load(fh)
    elif os.path.exists(dst):
        try:
            with open(dst, encoding='utf-8') as fh:
                base = json.load(fh)
        except (OSError, ValueError):
            base = None
    if not isinstance(base, dict):
        base = {
            'schema': 2,
            'date': None,
            'snapshot': None,
            'sources': [],
            'url': REPORT_URL,
            'evidence_url': EVIDENCE_URL,
            'details_url': DETAILS_URL,
            'churn': {'since': None, 'items': []},
            'opcs': [],
        }

    if prior_insights:
        base['insights'] = prior_insights

    # A missing, unreadable or empty insights file means "no update": whatever the page
    # already carries stays. Only a valid insights file replaces the block.
    if os.path.exists(insights_path):
        try:
            with open(insights_path, encoding='utf-8') as fh:
                ins = json.load(fh)
            if isinstance(ins, dict) and ins.get('insights'):
                base['insights'] = {
                    'date': ins.get('date'),
                    'snapshot': ins.get('snapshot'),
                    'model': ins.get('model'),
                    'summary_pt': ins.get('summary_pt'),
                    'summary_en': ins.get('summary_en'),
                    'insights': ins.get('insights'),
                }
        except (OSError, ValueError) as e:
            print(f'aviso: insights ignorados ({insights_path}: {e})', file=sys.stderr)

    os.makedirs(os.path.dirname(dst), exist_ok=True)
    _dump_capped(base, dst)
    return base


OPC_MAX_BYTES = 15_000_000  # stage_network.py rejects any data member over 20 MB for the whole site


def _dump_capped(base, dst, max_bytes=None):
    """Write `base`, thinning per-rule samples (8 -> 3 -> 0) until it fits the byte budget.

    The OPC payload is optional for the site; it must never make the whole network artifact
    unstageable, so the samples degrade first and a warning says so."""
    limit = OPC_MAX_BYTES if max_bytes is None else max_bytes

    def dump(doc):
        return json.dumps(doc, ensure_ascii=False, separators=(',', ':'), allow_nan=False)

    text = dump(base)
    for keep in (3, 0):
        if len(text.encode('utf-8')) <= limit:
            break
        print(f'::warning::opc.json over {limit} bytes: keeping {keep} samples per rule', file=sys.stderr)
        for o in base.get('opcs') or []:
            for f in o.get('findings') or []:
                f['samples'] = (f.get('samples') or [])[:keep]
        text = dump(base)
    # Samples alone may not be enough: drop the findings, then the OPC list. The file
    # stays valid JSON (validate_site needs it) and always fits, so it never blocks staging.
    for step in ('findings', 'opcs'):
        if len(text.encode('utf-8')) <= limit:
            break
        print(f'::warning::opc.json still over {limit} bytes: dropping {step}', file=sys.stderr)
        if step == 'findings':
            for o in base.get('opcs') or []:
                o['findings'] = []
            base['findings_omitted'] = True  # the page shows "—", not 0 findings
        else:
            base['opcs'] = []
        base['truncated'] = True
        text = dump(base)
    with open(dst, 'w', encoding='utf-8') as fh:
        fh.write(text)


def _panel(data, name):
    """Ambos os idiomas lado a lado; o CSS mostra o que corresponde a <html lang>."""
    pt = data.get(f'{name}_html') or ''
    en = data.get(f'{name}_html_en') or pt
    if not pt.strip():
        return ''
    if name == 'errs':
        # Converte eventuais crases literais para <code> sem partir HTML.
        fix_ticks = lambda s: re.sub(r'`([^`<>\n]+)`', r'<code>\1</code>', s)
        return (f'<ol lang="pt-PT" data-lang="pt">{fix_ticks(pt)}</ol>'
                f'<ol lang="en" data-lang="en">{fix_ticks(en)}</ol>')
    return (f'<div lang="pt-PT" data-lang="pt">{pt}</div>'
            f'<div lang="en" data-lang="en">{en}</div>')


SITE_URL = 'https://postos.ocarroeletrico.com'
OG_IMAGE = 'assets/og.png'  # scripts/make_og_image.py
OG_ALT = ('Mapa de Portugal continental com um ponto por posto de carregamento, ao lado do título '
          '«Postos de carregamento em Portugal».')
OG_ALT_EN = ('Map of mainland Portugal with a dot per charging station, next to the title '
             '«Postos de carregamento em Portugal» (charging stations in Portugal).')


def page_url(name):
    return f'{SITE_URL}/' if name == 'index.html' else f'{SITE_URL}/{name}'


def english_page(tmpl, page):
    """The English file of a rendered page, before social_tags()."""
    name, title, desc = PAGE_EN[page]
    for rx, new in ((r'<html lang="pt-PT">', '<html lang="en">'),
                    (r'<title>[^<]*</title>', f'<title>{html_esc.escape(title, quote=False)}</title>'),
                    (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html_esc.escape(desc)}">'),
                    (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{page_url(name)}">')):
        tmpl, n = re.subn(rx, lambda m, new=new: new, tmpl, count=1)
        if not n:
            raise SystemExit(f'{page}: sem {rx}, preciso dele para {name}')
    # privacidade and condicoes have both languages in one file: say which.
    return re.sub(r'href="(\w+\.html)(?:\?lang=en)?(?=[#"])',
                  lambda m: f'href="{PAGE_EN[m.group(1)][0]}' if m.group(1) in PAGE_EN else f'href="{m.group(1)}?lang=en', tmpl)


def structured_data(page, title, desc, canon, en=False):
    """schema.org JSON-LD for the page (a data block: the CSP's script-src does not run it).

    The home is a WebSite + Organization; Rede and Operadores are a Dataset (about the NAP, which
    stays the source: no licence is claimed here, THIRD-PARTY-NOTICES.md has them); every page
    but the home has a BreadcrumbList. `page` is the Portuguese file, also for its English version."""
    org = {'@type': 'Organization', 'name': 'O Carro Elétrico', 'url': 'https://ocarroeletrico.com/'}
    graph = []
    if page == 'index.html':
        graph.append({'@type': 'WebSite', 'name': 'Postos PT', 'url': canon,
                      'description': desc, 'inLanguage': ['pt-PT', 'en'], 'publisher': org})
        graph.append(dict(org, **{'@id': 'https://ocarroeletrico.com/#org'}))
    else:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Postos PT',
             'item': page_url(PAGE_EN['index.html'][0] if en else 'index.html')},
            {'@type': 'ListItem', 'position': 2, 'name': title, 'item': canon}]})
    if page in ('rede.html', 'operadores.html'):
        graph.append({'@type': 'Dataset', 'name': title, 'description': desc, 'url': canon,
                      'inLanguage': ['pt-PT', 'en'], 'creator': org,
                      'temporalCoverage': 'P1W',
                      'spatialCoverage': {'@type': 'Place', 'name': 'Portugal'}})
    doc = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)
    doc = doc.replace('<', '\\u003c').replace('&', '\\u0026')  # nothing can close the block
    return ('<link rel="alternate" type="text/plain" href="llms.txt" title="llms.txt">\n'
            f'<script type="application/ld+json">{doc}</script>')


def social_tags(tmpl, page='', en=False):
    """The Open Graph and X tags for a link preview, from the page's own title, description
    and canonical URL, put right after the canonical link.

    The image URL carries a hash of the file: X (and Facebook, LinkedIn) cache what they
    fetched per image URL for days, a failed fetch included (X then draws a grey box), so a
    new image gets a new URL and is fetched again."""
    def one(rx):
        m = re.search(rx, tmpl)
        if not m:
            raise SystemExit(f'página sem {rx}: precisa dele para as etiquetas de partilha')
        return m
    title = one(r'<title>([^<]*)</title>').group(1)
    desc = one(r'<meta name="description" content="([^"]*)">').group(1)
    canon = one(r'<link rel="canonical" href="([^"]*)">')
    with open(OG_IMAGE, 'rb') as fh:
        img = f'{SITE_URL}/og.png?v={hashlib.sha256(fh.read()).hexdigest()[:10]}'
    alt = html_esc.escape(OG_ALT_EN if en else OG_ALT)
    locales = ('en_GB', 'pt_PT') if en else ('pt_PT', 'en_GB')
    # Each language version lists both: a one-way hreflang is ignored.
    langs = [('pt-PT', page), ('en', PAGE_EN[page][0]), ('x-default', page)] if page in PAGE_EN else []
    tags = '\n'.join((
        *(f'<link rel="alternate" hreflang="{code}" href="{page_url(name)}">' for code, name in langs),
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Postos PT">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{canon.group(1)}">',
        f'<meta property="og:locale" content="{locales[0]}">',
        f'<meta property="og:locale:alternate" content="{locales[1]}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{alt}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{desc}">',
        f'<meta name="twitter:image" content="{img}">',
        f'<meta name="twitter:image:alt" content="{alt}">',
    ))
    tags += '\n' + structured_data(page, html_esc.unescape(title), html_esc.unescape(desc), canon.group(1), en)
    return tmpl[:canon.end()] + '\n' + tags + tmpl[canon.end():]


def render(data, outdir='site', archive_url=None):
    sizes = site_data.write(data, outdir)
    write_opc_json(outdir)
    write_optional(outdir, HISTORY_SRC, HISTORY, HISTORY_EMPTY)
    write_optional(outdir, CONFIRM_SRC, CONFIRM, CONFIRM_EMPTY)
    for src, name in DATA_COPY.items():
        shutil.copyfile(os.path.join('assets', src), os.path.join(outdir, 'data', name))
    for rel in STATIC:
        dst = os.path.join(outdir, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(source(rel), dst)
    for rel in EXTRA:
        src = os.path.join('assets', rel)
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(outdir, rel))
    # common.js writes the date in the page's language; the day alone is the no-script text.
    iso = html_esc.escape(str(data.get('snapshot', '')))
    # Without a publication time the snapshot is a sentence, shown whole.
    snap = f'<time datetime="{iso}" title="{iso}">{iso[:10]}</time>' if re.match(r'\d{4}-\d{2}-\d{2}T', iso) else iso

    def _apply_chrome(tmpl, page):
        for part in ('head', 'header', 'footer'):
            with open(os.path.join(SRC, f'_{part}.html'), encoding='utf-8') as fh:
                tmpl = tmpl.replace(f'<!--CHROME:{part}-->', fh.read().rstrip())
        if page in NO_LICENSE_BAR:
            tmpl = re.sub(r'\n[^\n]*\blicense-bar\.(?:css|js)\b[^\n]*', '', tmpl)
        tmpl = tmpl.replace(f'<a href="{page}" data-i18n', f'<a href="{page}" aria-current="page" data-i18n')
        try:  # uma variável mal formatada não pode partir a atualização semanal
            tmpl = dashboard_payload.apply_archive_origin(tmpl, archive_url)
        except ValueError as e:
            print(f'::warning::{e}; fica {dashboard_payload.ARCHIVE_ORIGIN_DEFAULT}')
        return tmpl

    for page in PAGES:
        with open(os.path.join(SRC, page), encoding='utf-8') as fh:
            tmpl = _apply_chrome(fh.read(), page)
        for name in PANELS:
            mark = f'<!--PANEL:{name}-->'
            if mark in tmpl:
                body = _panel(data, name)
                tmpl = tmpl.replace(mark, body)
                if not body:  # esconde a secção inteira, como no painel anterior
                    tmpl = tmpl.replace(f'data-panel="{name}"', f'data-panel="{name}" hidden')
        tmpl = tmpl.replace('<!--SNAPSHOT-->', snap)
        if page == 'grupo.html':
            tmpl = brand_kit.fill_group_page(tmpl)
        out = {page: social_tags(tmpl, page)}
        if page in PAGE_EN:
            out[PAGE_EN[page][0]] = social_tags(english_page(tmpl, page), page, en=True)
        left = re.findall(r'<!--(?:PANEL:\w+|SNAPSHOT|CHROME:\w+|GROUP:\w+)-->', tmpl)
        if left:
            raise SystemExit(f'{page}: marcadores por substituir: {left}')
        for name, text in out.items():
            with open(os.path.join(outdir, name), 'w', encoding='utf-8') as fh:
                fh.write(text)

    for page in CHROME_EXTRA:
        with open(os.path.join('assets', page), encoding='utf-8') as fh:
            tmpl = _apply_chrome(fh.read(), page)
        tmpl = tmpl.replace('<!--SNAPSHOT-->', snap)
        if page != '404.html':
            tmpl = social_tags(tmpl, page)
        else:
            tmpl = re.sub(
                r'((?:href|src)=")(app\.css|vizinho\.css|license-bar\.css|boot\.js|common\.js|install\.js|vizinho\.js|license-bar\.js|favicon\.\w+|apple-touch-icon\.png|icon-192\.png|site\.webmanifest|fonts/[^"]+|(?:index|rede|explorar|operadores|grupo|estados|confirmar|volta|privacidade|condicoes)\.html)(")',
                r'\1/\2\3', tmpl)
        left = re.findall(r'<!--(?:PANEL:\w+|SNAPSHOT|CHROME:\w+|GROUP:\w+)-->', tmpl)
        if left:
            raise SystemExit(f'{page}: marcadores por substituir: {left}')
        with open(os.path.join(outdir, page), 'w', encoding='utf-8') as fh:
            fh.write(tmpl)
    return sizes


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'site'
    sizes = render(site_data.load(out), out, os.environ.get('AMPERE_ARCHIVE_URL'))
    print('site/ escrito:', ', '.join(f'{n} {b // 1024} KB' for n, b in sizes.items()))
