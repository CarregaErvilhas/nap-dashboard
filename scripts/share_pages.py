"""Write one small page per site, /posto-<id>.html, and per location,
/local-<id>.html, so a shared link has a preview.

    python3 scripts/share_pages.py site public     # pages.yml, after "Stage site"

Social networks read a link's Open Graph tags without running JavaScript, and
the site opens a charger with `/?posto=<id>` in find.js, so every such link got
the home page's tags. Each page here carries the site's own title, description
and photo (its first own photo, the one the detail shows first; `og.png` when it
has none), then `posto.js` sends people on to `/?posto=<id>`. Crawlers don't run
the script and stay on the tags. Not a <meta refresh>: some crawlers follow it
and would read the home page's tags instead. find.js puts the same address in
the address bar while a site is open, so copying it or the browser's own share
gives this page. That is why the pages sit at the root and not in a folder: the
app's paths are relative, and from /posto/<id>/ they would all break.

Only sites with an olh'o'posto id (`oop`, the NAP site id or the OSM id of a
site under construction) get a page: it is the id `?posto=` takes and the one
olh'o'posto uses. Pages go to the deploy folder only (like `photos/`), never to
site/: they follow the data, and site/ is a closed, committed list. Each page is
checked with validate_site's scanner before anything is written.

A location (sites.json `locs`: a hub `HUB-…` or a station area `EST-…`) gets a
page when two or more sites have it as their location, the same rule as
find.js's location card: its name, the counts of sites and sockets, the top
power and the operators, and the first own photo of one of its sites. Then
`local.js` sends people on to `/?local=<id>`. No live status in the tags:
social networks keep a preview for days. Data without `locs` gives no location
pages.
"""
import glob
import hashlib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_site  # noqa: E402

PREFIX = 'posto-'
SCRIPT = '/posto.js'
LOC_PREFIX = 'local-'
LOC_SCRIPT = '/local.js'
ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$')
PHOTO = re.compile(r'^photos/[0-9a-f]{16}\.jpg$')
# olh'o'posto's photos are linked, not copied (charger_photos.py). A main photo's
# static link has a 1024 px size next to the thumbnail, better for a preview;
# its ?v= already changes with the photo. The Panoramax thumbnail stays as it is.
OOP_MAIN = re.compile(r'^(https://pictures\.ocarroeletrico\.com/[A-Za-z0-9*._-]{1,80})\.thumb\.jpg(\?v=[A-Za-z0-9-]{1,40})?$')
OOP_PANO = re.compile(r'^https://panoramax\.ocarroeletrico\.com/api/pictures/[0-9a-f-]{36}/thumb\.jpg$')
CSP = "default-src 'none'; script-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'"


def page_name(oop, prefix=PREFIX):
    return f'{prefix}{oop}.html'


def page_url(oop, prefix=PREFIX):
    return f'{build_site.SITE_URL}/{page_name(oop, prefix)}'


def licence(code):
    """CC-BY-SA-4.0 -> CC BY-SA 4.0; anything else as it is."""
    parts = (code or '').split('-')
    if len(parts) >= 3 and parts[0] == 'CC':
        return f'CC {"-".join(parts[1:-1])} {parts[-1]}'
    return code or ''


def photo_of(site):
    return next((p for p in site.get('ph') or [] if PHOTO.match(p.get('src') or '')
                 or OOP_MAIN.match(p.get('src') or '') or OOP_PANO.match(p.get('src') or '')), None)


def file_hash(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:10]


def image(site, public, what=None):
    """(url, alt, is_photo). The hash in the URL makes X re-fetch a photo that changed
    under the same name (an olh'o'posto main photo keeps its file name). `what`
    names the photo in the alt (a site's own photo by default)."""
    p = photo_of(site)
    if not p:
        return None
    who = p.get('credit') or '?'
    lic = licence(p.get('license'))
    alt = f'{what or "Foto do posto " + site["ext"]} · © {who}' + (f', {lic}' if lic else '')
    m = OOP_MAIN.match(p['src'])
    if m:
        return f'{m.group(1)}.jpg{m.group(2) or ""}', alt, True
    if OOP_PANO.match(p['src']):
        return p['src'], alt, True
    path = os.path.join(public, p['src'])
    if os.path.isfile(path):
        return f'{build_site.SITE_URL}/{p["src"]}?v={file_hash(path)}', alt, True
    return None


def og_png():
    return f'{build_site.SITE_URL}/og.png?v={file_hash(build_site.OG_IMAGE)}', build_site.OG_ALT, False


def texts(site):
    name = site.get('name') or site['ext']
    title = name if name == site['ext'] else f'{name} ({site["ext"]})'
    bits = [site.get('op'), site.get('city')]
    if site.get('npts'):
        bits.append(f'{site["npts"]} tomada' + ('s' if site['npts'] != 1 else ''))
    if site.get('kw'):
        bits.append(f'até {site["kw"]:g} kW')
    desc = ' · '.join(str(b) for b in bits if b)
    return f'{title} · Postos PT', desc or 'Posto de carregamento em Portugal'


def render(site, public):
    title, desc = texts(site)
    return page(title, desc, page_url(site['oop']), '/?posto=' + site['oop'],
                image(site, public) or og_png(), SCRIPT)


def loc_name(loc):
    """An unnamed hub (a car park) goes by its address, as in find.js locName."""
    return loc.get('n') or ', '.join(x for x in (loc.get('a'), loc.get('c')) if x) or 'Local de carregamento'


def loc_texts(loc, members):
    title = f'{loc_name(loc)} · Postos PT'
    ops = sorted({s['op'] for s in members if s.get('op')})
    npts = sum(s.get('npts') or 0 for s in members)
    kw = max((s.get('kw') or 0 for s in members), default=0)
    bits = [loc.get('c') if loc.get('n') else None, f'{len(members)} postos']
    if npts:
        bits.append(f'{npts} tomada' + ('s' if npts != 1 else ''))
    if kw:
        bits.append(f'até {kw:g} kW')
    if ops:
        bits.append(', '.join(ops[:3]) + (f' e mais {len(ops) - 3}' if len(ops) > 3 else ''))
    return title, ' · '.join(str(b) for b in bits if b)


def render_loc(key, loc, members, public):
    title, desc = loc_texts(loc, members)
    # The location's own photo (olh'o'posto's «Local», sites.json locs[k].ph)
    # first, then the first site photo of one of its sites, saying whose.
    img = image({'ph': loc.get('ph')}, public, f'Foto do local {loc_name(loc)}')
    if not img:
        img = next((i for i in (image(s, public) for s in members) if i), None) or og_png()
        if img[2]:
            img = (img[0], f'{loc_name(loc)}: {img[1]}', True)
    return page(title, desc, page_url(key, LOC_PREFIX), '/?local=' + key, img, LOC_SCRIPT)


def page(title, desc, url, target, img, script):
    e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
    img, alt, photo = img
    return f'''<!DOCTYPE html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="robots" content="noindex">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Postos PT">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:locale" content="pt_PT">
<meta property="og:image" content="{e(img)}">
<meta property="og:image:type" content="image/{'jpeg' if photo else 'png'}">
<meta property="og:image:alt" content="{e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(img)}">
<meta name="twitter:image:alt" content="{e(alt)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script src="{script}"></script>
</head>
<body>
<p><a href="{e(target)}">{e(title)}</a></p>
</body>
</html>
'''


def pages(sites, public):
    """{oop: html} for every site with a usable, unique olh'o'posto id."""
    out, skipped = {}, 0
    for s in sites:
        oop = s.get('oop')
        if not oop:
            continue
        if not ID.match(oop) or oop in out:
            skipped += 1
            continue
        out[oop] = render(s, public)
    if skipped:
        print(f'::warning::share_pages: {skipped} id(s) de posto inválidos ou repetidos, sem página')
    return out


def loc_pages(sites, locs, public):
    """{location id: html} for every location two or more sites have as theirs
    (their hub, else their station area, when sites.json describes it)."""
    by = {}
    for s in sites:
        k = s.get('hub') or s.get('sa')
        if k and k in locs:
            by.setdefault(k, []).append(s)
    out, skipped = {}, 0
    for k, members in by.items():
        if len(members) < 2:
            continue
        if not ID.match(k):
            skipped += 1
            continue
        out[k] = render_loc(k, locs[k], members, public)
    if skipped:
        print(f'::warning::share_pages: {skipped} id(s) de local inválidos, sem página')
    return out


def check(rel, text, script=SCRIPT):
    """The same rules as validate_site.check_pages for the site's own pages."""
    import validate_site
    s = validate_site.scan(text)
    bad = [f'{rel}: atributo {a}= em <{t}>' for t, a in s.handlers]
    bad += [f'{rel}: {a} perigoso em <{t}>: {v!r}' for t, a, v in s.bad_urls]
    bad += [f'{rel}: atributo style em <{t}>' for t in s.styled]
    if len(s.csp) != 1:
        bad.append(f'{rel}: {len(s.csp)} metas CSP (deve haver uma)')
    else:
        content, pos = s.csp[0]
        if validate_site.csp_directives(content).get('script-src') != ["'self'"]:
            bad.append(f'{rel}: script-src tem de ser exatamente \'self\'')
        if any(sp < pos for _, _, sp in s.scripts):
            bad.append(f'{rel}: a CSP vem depois do primeiro <script>')
    for src, body, _ in s.scripts:
        if body or src != script:
            bad.append(f'{rel}: <script> que não é só src="{script}"')
    return bad


def write(site_dir, public):
    with open(os.path.join(site_dir, 'data', 'sites.json'), encoding='utf-8') as fh:
        data = json.load(fh)
    sites, locs = data['sites'], data.get('locs') or {}
    for script in (SCRIPT, LOC_SCRIPT):
        if not os.path.isfile(os.path.join(public, script.lstrip('/'))):
            raise SystemExit(f'share_pages: falta {script} em {public} (build_site.STATIC)')
    kinds = [(PREFIX, SCRIPT, pages(sites, public)), (LOC_PREFIX, LOC_SCRIPT, loc_pages(sites, locs, public))]
    bad = [m for prefix, script, made in kinds for k, text in made.items()
           for m in check(page_name(k, prefix), text, script)]
    if bad:
        for m in bad:
            print(f'FAIL: {m}', file=sys.stderr)
        raise SystemExit(f'share_pages: {len(bad)} erro(s); nenhuma página escrita')
    for prefix, _, made in kinds:
        for old in glob.glob(os.path.join(public, f'{prefix}*.html')):  # sites and locations that left
            os.remove(old)
        for k, text in made.items():
            with open(os.path.join(public, page_name(k, prefix)), 'w', encoding='utf-8') as fh:
                fh.write(text)
        with_photo = sum(1 for text in made.values() if 'content="image/jpeg"' in text)
        print(f'share_pages: {len(made)} páginas {prefix}*.html, {with_photo} com foto')
    return kinds[0][2]


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    write(sys.argv[1], sys.argv[2])
