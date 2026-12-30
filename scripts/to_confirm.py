"""The chargers people can go and check: the data of the "Por confirmar" page.

Two sources, never mixed in one row (`src`):

  osm   a `fixme` on a charger: someone has a doubt about it. Being built or planned
        is no doubt, only a stage every charger goes through: those sites are here
        when they have a `fixme` too, and `life` says so.
  umap  Alexandre Moleiro's "Caça aos Postos de Carregamento" map, layer "Possíveis
        novos postos": leads drawn by hand, which OSM rightly does not have (nothing
        is there to map yet). His work, published with his permission (2026-12-15)
        and credited on the page.

Both sources write free text, in two spellings and with typos ("Possívle",
"exacto"/"exata", "2026-07-31"/"31-Jul-2026"). Nothing here rewrites it: `tasks` and
`lead` are what we understood, as codes the page translates (PT/EN), and `raw` is
the text as it was written, always published beside them.

Reads data/ohmigo_chargers.json (the network model), data/umap_cache/todos.json (the
OSM copy) and the umap layer that osm_umap.py cached; from the web, olh'o'posto's
pages and the list this site has now, for the ids of the leads (lead_ids). Writes data/to_confirm.json,
which build_site.py copies to site/data/confirmar.json. Shape: docs/pipeline.md.
Adds to the network model, for olh'o'posto's import (docs/network-model.md): `toConfirm`,
the sites of the page that it has no page for yet, and `questions`, what is asked about
each station. It keeps them on the station and makes the trip game's list from them.

    venv/bin/python scripts/to_confirm.py
"""
import hashlib
import http.client
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date

import charger_photos
from osm_planned import CODE_RE, codes_of, osm_address
from osm_tags import evse_key, evse_sites

MODEL = 'data/ohmigo_chargers.json'
DUMP = 'data/umap_cache/todos.json'
CACHE = 'data/umap_cache'   # osm_umap.py: map_<map>.json and datalayer_<map>_<layer>.json
CACA_MAP = 1386222
LEADS_LAYER = 'ddeacf80-cc0c-4d1a-8739-79e8a28b89fc'   # "Possíveis novos postos", the one we have permission for
PUBLISHED = 'site/data/confirmar.json'   # the weekly copy in git
PUBLISHED_URL = 'https://postos.ocarroeletrico.com/data/confirmar.json'
PAGES_URL = 'https://olhaoposto.ocarroeletrico.com/api/v1/sites'
OUT = 'data/to_confirm.json'
CLUSTER_M = 40    # doubts this close, of one operator, are one site
MATCH_M = 1000    # past this, a shared code is a wrong `ref`
SAME_M = 5        # a lead this close to a page made for one is that lead
NEAR_M = 50       # a lead this close to a site being built on OSM is probably it
CITY_M = 8000

# What a `fixme` asks for: (code, group, pattern). A text can ask several things.
# The groups are the page's filters. Order is the order the page lists them in.
TASKS = (
    ('exists', 'exists', r'(ainda|continuam a|se) exist(?!\w*\W+(?:\w+\W+)?(?:chademo|type ?2))'),
    ('service', 'exists', r'ao servi|est[áa] operacional'),
    ('works', 'exists', r'\bobras?\b|constru|montad'),
    ('spot', 'place', r'\bmov[ea]|ex[a]c?t[ao]\b|exact|localiza|correct location|coordenad|onde fica'),
    ('floor', 'place', r'\bandar\b|exterior ou interior|interior ou exterior'),
    ('card', 'pay', r'cart(?:ão|ões|ao|oes) banc|forma de pagamento|m[ée]todo de pagamento'),
    ('mobie', 'pay', r'cart(?:ão|ões) mobi'),
    ('terminal', 'pay', r'\btpa\b'),
    ('qr', 'pay', r'\bqr\b'),
    ('start', 'pay', r'se ac?tivam?\b|forma de ac?tiv'),
    ('price', 'pay', r'\bpre[çc]o'),
    ('sockets', 'tech', r'tomadas?\b|chademo|type ?2|plugs|quantidade|n[úu]mero|\d+ ou \d+ postos'),
    ('power', 'tech', r'pot[êe]ncia'),
    ('current', 'tech', r'corrente|\d+ ?a\b'),
    ('voltage', 'tech', r'tens[ãa]o'),
    ('model', 'tech', r'modelo|\bmarca\b'),
    ('operator', 'access', r'operador'),
    ('access', 'access', r'\bacesso'),
    ('hours', 'access', r'hor[áa]rio|24 ?h\b|horas de abertura'),
    ('code', 'access', r'c[óo]digos?\b|refer[êe]ncia'),
    ('parking', 'access', r'estacionamento'),
)
GROUP = {code: group for code, group, _ in TASKS} | {'details': 'tech'}
# What to tell whoever answers, where the question alone gets the wrong answer: "takes
# bank cards?" gets a yes from who paid on a website. Published in the file (`hints`)
# and in the model (`questionHints`), so every reader shows it without a copy.
_PAY = {
    'pt': 'Diz o que viste: um terminal multibanco (leitor de cartões no posto), um QR code, ou os dois. '
          'Escrever os dados do cartão num site, depois de ler o QR code, não conta como terminal.',
    'en': 'Say what you saw: a bank card terminal (a card reader at the charger), a QR code, or both. '
          'Typing your card into a website after scanning the QR code does not count as a terminal.',
}
HINTS = {'card': _PAY, 'terminal': _PAY, 'qr': _PAY}
_TASKS = [(code, re.compile(rx, re.I)) for code, _, rx in TASKS]


def tasks_of(text):
    """The codes of what a fixme asks to check; ['details'] when none is known."""
    return [c for c, rx in _TASKS if rx.search(text or '')] or ['details']


MONTHS = {m: i for i, ms in enumerate(
    (('jan',), ('fev', 'feb'), ('mar',), ('abr', 'apr'), ('mai', 'may'), ('jun',), ('jul',),
     ('ago', 'aug'), ('set', 'sep'), ('out', 'oct'), ('nov',), ('dez', 'dec')), 1) for m in ms}
DATE = re.compile(r'\b(?:(\d{4})-(\d{1,2})-(\d{1,2})|(\d{1,2})[-/. ]([a-zç]{3})[a-zç]*\.?[-/. ](\d{4})|(\d{1,2})[/.-](\d{1,2})[/.-](\d{4}))\b', re.I)


def date_of(text):
    """(ISO date, the text it came from) of the last date in `text`, or (None, None).

    Day first in 09/12/2026, as it is written in Portugal. A date that does not
    exist is no date."""
    for m in reversed(list(DATE.finditer(text or ''))):
        y, mo, d, d2, mon, y2, d3, mo3, y3 = m.groups()
        try:
            if y:
                v = date(int(y), int(mo), int(d))
            elif mon:
                v = date(int(y2), MONTHS[mon.lower()], int(d2))
            else:
                v = date(int(y3), int(mo3), int(d3))
        except (KeyError, ValueError):
            continue
        return v.isoformat(), m.group()
    return None, None


# Where the lead says it is: what follows "na/no/junto às". The names people write
# for the same thing get one spelling.
PLACE = re.compile(r'\b(?:postos?|PCN|novos?|lentos?|r[áa]pidos?)\s+(?:na|no|nas|nos|junto\s+(?:[àa]s?|aos?))\s+(.+)$', re.I)
PLACES = {'aldi': 'Aldi', 'galp': 'Galp', 'prio': 'Prio', 'bomba': 'Bomba de combustível',
          'shopping': 'Centro comercial', 'supermercado': 'Supermercado', 'hotel': 'Hotel',
          'padaria': 'Padaria', 'estacionamento': 'Estacionamento'}
BESIDE = re.compile(r',?\s*(?:além|sem ser)\s+(?:d?os?)\s+(.+?)(?=,\s|$)', re.I)
EMPTY = re.compile(r'nada no local', re.I)
WORKS = re.compile(r'\bobras\s+no\s+local|escava|em constru', re.I)
CHECK_WORKS = re.compile(r'se h[áa] (?:algumas? )?obras?(?: no local)?', re.I)   # to look for, not seen


def found_of(text):
    """What the last visit found, as date_of() takes the last date."""
    text = CHECK_WORKS.sub('', text)
    seen = [(m.start(), v) for v, rx in (('empty', EMPTY), ('works', WORKS)) for m in rx.finditer(text)]
    return max(seen)[1] if seen else None


def lead_of(text):
    """What a "Caça aos Postos" note says, in fields:

    found   'empty' (someone went: nothing there) | 'works' (works seen) | None
    seen    the day they went, ISO
    speed   'fast' | 'slow' | None
    kind    'tesla' | None
    place   'Rua João de Deus', 'Aldi'… | None
    beside  the charger already there, which is not the one to look for | None
    """
    text = ' '.join((text or '').split())
    seen, _ = date_of(text)
    # What was seen goes; what stays is the lead itself.
    body = re.split(r',\s*(?:,\s*)?(?=nada no local|verificado em|em \d{4}-)', text, flags=re.I)[0]
    beside = BESIDE.search(body)
    street = re.search(r'\bna ((?:Rua|R\.|Av|Pra[çc]|Largo|Estrada)[^,]*)$', body)
    body = BESIDE.sub('', body, count=1).strip(' ,')
    m = PLACE.search(body)
    place = m.group(1).strip() if m else street.group(1).strip() if street else None
    if place:
        place = PLACES.get(place.lower(), place[:1].upper() + place[1:])
    return {
        'found': found_of(text), 'seen': seen,
        'speed': 'fast' if re.search(r'r[áa]pid', body, re.I) else 'slow' if re.search(r'lent', body, re.I) else None,
        'kind': 'tesla' if re.search(r'tesla|supercharger', body, re.I) else None,
        'place': place,
        'beside': re.sub(r'^PCN (?:existente da )?|\s*existente$', '', beside.group(1)).strip() if beside else None,
    }


def dist_m(a, b):
    k = math.cos(math.radians((a[0] + b[0]) / 2))
    return 111320 * math.hypot(a[0] - b[0], (a[1] - b[1]) * k)


class Near:
    """The closest NAP site, from a 0.1° grid (and everything, when that is empty)."""

    def __init__(self, sites):
        self.all, self.grid = sites, defaultdict(list)
        for s in sites:
            self.grid[self.cell(s['lat'], s['lon'])].append(s)

    @staticmethod
    def cell(lat, lon):
        return math.floor(lat * 10), math.floor(lon * 10)

    def __call__(self, ll):
        a, b = self.cell(*ll)
        c = [s for i in (-1, 0, 1) for j in (-1, 0, 1) for s in self.grid.get((a + i, b + j), ())] or self.all
        s = min(c, key=lambda x: dist_m(ll, (x['lat'], x['lon'])))
        return s, dist_m(ll, (s['lat'], s['lon']))


def elements(dump):
    """{'node/1': {tags, ll, ts}} of the tagged elements of an Overpass dump. A way's
    place is the middle of its nodes, or its `center` when the dump has it."""
    nodes = {e['id']: (e['lat'], e['lon']) for e in dump if e['type'] == 'node' and 'lat' in e}
    out = {}
    for e in dump:
        if not e.get('tags'):
            continue
        if e['type'] == 'node':
            ll = nodes.get(e['id'])
        elif e.get('center'):
            ll = (e['center']['lat'], e['center']['lon'])
        else:
            pts = [nodes[n] for n in e.get('nodes', ()) if n in nodes]
            ll = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None
        if ll:
            out[f"{e['type']}/{e['id']}"] = {'tags': e['tags'], 'll': ll, 'ts': (e.get('timestamp') or '')[:10] or None}
    return out


def life(tags):
    for prefix, st in (('construction', 'works'), ('planned', 'planned'), ('proposed', 'planned'), ('disused', 'disused')):
        if tags.get(f'{prefix}:amenity') == 'charging_station' or tags.get(f'{prefix}:man_made') == 'charge_point':
            return st
    return None


def asks(els):
    """(`tasks`, `raw`) of the fixmes of a site's elements, each once."""
    raw = list(dict.fromkeys(' '.join(e['tags']['fixme'].split()) for e in els if e['tags'].get('fixme')))
    known = {t for r in raw for t in tasks_of(r)}
    if len(known) > 1:
        known.discard('details')
    return [c for c in GROUP if c in known], raw


def last(els):
    return max((e['ts'] for e in els if e['ts']), default=None)


def customers_only(els, sites=()):
    """'customers' when the NAP sites say so (the model's `osm.access`), or without
    any, the elements; else None. The trip game (Cabo Solto) and olh'o'posto leave them out."""
    said = [(s.get('osm') or {}).get('access') for s in sites] or [e['tags'].get('access') for e in els]
    said = [a for a in said if a]
    return 'customers' if said and all(a == 'customers' for a in said) else None


def kw_of(els):
    v = [float(x.replace(',', '.')) for e in els for k, t in e['tags'].items()
         if re.match(r'socket:\w+:output$', k) for x in re.findall(r'(?<![\d.,])(\d+(?:[.,]\d+)?) ?kW', t)]
    return max(v, default=None)


def site_fields(sites):
    """What a row takes from the NAP sites it is about."""
    pts = [p for s in sites for p in s.get('points') or []]
    return {'op': sites[0].get('operator'), 'n': len(pts), 'kw': max((p['kw'] for p in pts if p.get('kw')), default=None),
            'conns': sorted({p['connector'] for p in pts if p.get('connector')}),
            'codes': [s['code'] for s in sites if s.get('code')], 'nap': sites[0]['id']}


def osm_rows(model, els):
    """One row per site OSM has a doubt about, and per site it says is not open yet
    (build() leaves out the ones with no doubt, after umap_rows looked at them)."""
    sites = model['sites']
    near = Near(sites)
    by_el = {s['osm']['element']: s for s in sites if (s.get('osm') or {}).get('element')}
    by_code = {s['code']: s for s in sites if s.get('code')}
    by_id = {s['id']: s for s in sites}
    by_evse = evse_sites((p['evse'], s['id']) for s in sites for p in s.get('points') or [] if p.get('evse'))
    # `oop`: the id of the site's page on olh'o'posto. It has the NAP's sites, the ones
    # being built (not the planned ones) and the ones in service that only OSM has.
    open_on_osm = {el: o['id'] for o in model.get('operating') or [] for el in (o['osm']['element'], *o['osm'].get('stalls', ()))}
    rows, used = [], set()

    for p in model.get('planned') or []:
        ids = [p['osm']['element'], *p['osm'].get('stalls', ())]
        own = [els[i] for i in ids if i in els]
        used.update(ids)
        tasks, raw = asks(own)
        rows.append({'id': p['id'], 'el': ids[0], 'life': 'works' if p['lifecycle'] == 'construction' else 'planned',
                     'name': p['name'], 'address': p.get('address'), 'op': p['operator'], 'city': p['city'], 'lat': p['lat'], 'lon': p['lon'],
                     'n': p['npts'], 'kw': p['kw'], 'conns': p['connectors'], 'codes': p['codes'], 'tasks': tasks, 'raw': raw,
                     'access': customers_only(own), 'ts': last(own), 'by': p.get('nap'), 'byM': p.get('napM'),
                     'oop': p['id'] if p['lifecycle'] == 'construction' else None})

    def site_at(key, e):
        s = by_el.get(key)
        for c in re.split(r'[;, ]+', e['tags'].get('ref') or ''):
            s = s or by_code.get(c)
        # A `ref` that is no NAP code (bay numbers, "73;74"): the sockets' ids say
        # which site it is, as in the model (osm_tags.osm_by_code).
        for k in map(evse_key, re.split(r'[;, ]+', e['tags'].get('ref:EU:EVSE') or '')):
            s = s or by_id.get(by_evse.get(k))
        return s if s and dist_m(e['ll'], (s['lat'], s['lon'])) <= MATCH_M else None

    groups = []
    for key, e in els.items():
        if key in used or not e['tags'].get('fixme'):
            continue
        s = site_at(key, e)
        op = e['tags'].get('operator') or e['tags'].get('brand') or e['tags'].get('network')
        for g in groups:
            # One trip answers both: the same NAP site, or the same operator's next bay
            # (a station is often several NAP sites, one per charger).
            if (s and s['id'] in g['sites']) or (op == g['op'] and dist_m(e['ll'], g['els'][0]['ll']) <= CLUSTER_M):
                g['keys'].append(key)
                g['els'].append(e)
                break
        else:
            g = {'keys': [key], 'els': [e], 'op': op, 'sites': {}}
            groups.append(g)
        if s:
            g['sites'][s['id']] = s
    for g in groups:
        # The whole site's element before a stall's: it is the one to open and edit.
        i = min(range(len(g['keys'])), key=lambda k: (not any(t.endswith('amenity') for t in g['els'][k]['tags']), k))
        key, e, here = g['keys'][i], g['els'][i], list(g['sites'].values())
        n_site, d = near(e['ll'])
        # Part of it being built is news; one disused bay does not close the site.
        lives = {life(x['tags']) for x in g['els']}
        state = next((x for x in ('works', 'planned') if x in lives), 'disused' if lives == {'disused'} else None)
        tasks, raw = asks(g['els'])
        # A code the NAP has is here only when its site is too far: a wrong `ref` (MATCH_M).
        codes = [c for c in codes_of(*(x['tags'].get(k) for x in g['els'] for k in ('ref', 'name'))) if c not in by_code]
        raw_name = (e['tags'].get('name') or '').strip() or (e['tags'].get('ref') or '').strip() or None
        code_cleared = bool(raw_name and (CODE_RE.match(raw_name) or raw_name in codes))
        if code_cleared:
            raw_name = None
        row = {'id': f"OSM-{key[0]}{key.split('/')[1]}", 'el': key, 'life': state,
               'name': raw_name, 'address': osm_address(e['tags']) or None, 'op': g['op'], 'city': n_site['city'] if d <= CITY_M else None,
               'lat': e['ll'][0], 'lon': e['ll'][1], 'n': len(g['els']), 'kw': kw_of(g['els']), 'conns': [], 'codes': codes,
               'tasks': tasks, 'raw': raw, 'access': customers_only(g['els'], here), 'ts': last(g['els']), 'oop': next((open_on_osm[k] for k in (key, *g['keys']) if k in open_on_osm), None)}
        if here:
            row.update({k: v for k, v in site_fields(here).items() if v})
            row.update(city=here[0]['city'], oop=here[0]['id'])
            if len(here) > 1:   # one trip, but each has its own page there: the visitor says which
                row['sites'] = [{'id': s['id'], 'code': s.get('code') or s['id']} for s in here]
            if code_cleared or row.get('name') in row.get('codes', []):   # the code is shown anyway
                row['name'] = here[0].get('address')
        rows.append(row)
    return rows


def umap_rows(features, model, works):
    """One row per lead on the "Caça aos Postos" map. `works`: the OSM sites being
    built; the element of one within NEAR_M goes in `by`: the lead may be that one."""
    near = Near(model['sites'])
    out = []
    for f in features:
        g = f.get('geometry') or {}
        text = str((f.get('properties') or {}).get('name') or '').strip()
        if g.get('type') != 'Point' or not text:
            continue
        lon, lat = g['coordinates'][:2]
        s, d = near((lat, lon))
        row = {'id': f"UMAP-{f['id']}", 'lat': lat, 'lon': lon, 'city': s['city'] if d <= CITY_M else None,
               'lead': {k: v for k, v in lead_of(text).items() if v}, 'raw': [text]}
        w = min(((dist_m((lat, lon), (r['lat'], r['lon'])), r['el']) for r in works), default=(1e9, None))
        if w[0] <= NEAR_M:
            row.update(by=w[1], byM=round(w[0]))
        out.append(row)
    return out


def region(lat, lon):
    return 'azores' if lon < -24 else 'madeira' if lon < -15 else 'mainland'


def finish(row, src):
    if str(row.get('op')).lower() == 'unknown':
        row['op'] = None
    if re.search(r'\?|^[\d;\s]+$|^unknown$', row.get('name') or '', re.I):   # 'HRT-?????', '71;72': no name
        row['name'] = None
    row.update(src=src, lat=round(row['lat'], 6), lon=round(row['lon'], 6), region=region(row['lat'], row['lon']))
    return {k: v for k, v in row.items() if v not in (None, '', [], {})}


def build(model, dump, features=()):
    osm = osm_rows(model, elements(dump))
    rows = [finish(r, 'osm') for r in osm if r['tasks']]
    rows += [finish(r, 'umap') for r in umap_rows(features, model, [r for r in osm if r.get('life') == 'works'])]
    return {'generated': model.get('generatedAt'), 'groups': GROUP, 'hints': HINTS, 'rows': rows}


def umap_features(cache=CACHE):
    """The leads' features, or None when umap was down and there is no copy of them.
    None of them when the map no longer has the layer (the cache keeps its file)."""
    try:
        with open(f'{cache}/map_{CACA_MAP}.json', encoding='utf-8') as fh:
            layers = json.load(fh)['properties']['datalayers']
        if LEADS_LAYER not in [layer['id'] for layer in layers]:
            print('aviso: o mapa Caça aos Postos já não tem a camada das pistas', file=sys.stderr)
            return []
        with open(f'{cache}/datalayer_{CACA_MAP}_{LEADS_LAYER}.json', encoding='utf-8') as fh:
            return list(json.load(fh)['features'])   # an answer without them is no empty layer
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f'aviso: sem as pistas do umap nesta corrida ({e!r}): ficam as do site', file=sys.stderr)
        return None


def fetched(url, read):
    """`read` of the JSON at `url`, or None when it does not answer or is not what we expect."""
    try:
        return read(json.loads(charger_photos.get(url)))
    except (OSError, ValueError, KeyError, TypeError, IndexError, http.client.HTTPException) as e:
        print(f'aviso: {url} sem resposta que sirva ({e!r})', file=sys.stderr)
        return None


def checked(published):
    """The published list, or an error when it is not one."""
    return {'generated': published['generated'], 'rows': [r for r in published['rows'] if (r['id'], r['lat'], r['lon'])]}


def committed(path=PUBLISHED):
    try:
        with open(path, encoding='utf-8') as fh:
            return checked(json.load(fh))
    except (OSError, ValueError, KeyError, TypeError):
        return None


def newest(*published):
    """The rows of the last list. The site can be behind git: leads whose author took
    them out must not come back from an older copy."""
    return max((p for p in published if p), key=lambda p: str(p['generated']), default={'rows': []})['rows']


REGIONS = {'mainland': 'CONT', 'madeira': 'MAD', 'azores': 'AZO'}


LEAD_ID = re.compile(r'CNF-[0-9a-f]{10}')


def new_id(row):
    """The id of a page olh'o'posto has yet to make: the OSM element, as in `planned`;
    a lead has none, and takes one from its umap id."""
    return row['id'] if row['src'] == 'osm' else 'CNF-' + hashlib.sha256(row['id'].encode()).hexdigest()[:10]


def lead_ids(leads, pages, before):
    """The page each lead has on olh'o'posto, for good: photos and comments hang on its id.

    umap's id cannot say it alone: the map can get new ones for every point at once. So a
    lead keeps the page it had in the last run, or the one made for its umap id, or the
    one at its spot; only then is it a new one. No page goes to two leads.
    `pages`: {id: (lat, lon)} of olh'o'posto, None when it did not answer. `before`: the
    last published rows, the only ones to know a page that was merged into another."""
    last = [r for r in before if r.get('src') == 'umap' and LEAD_ID.fullmatch(str(r.get('oop')))]
    had = {r['id']: r['oop'] for r in last}
    ids = {}

    def give(row, page):
        if row['id'] not in ids and page and page not in ids.values():
            ids[row['id']] = page

    def by_spot(at):
        near = sorted((d, r['id'], page, r) for r in leads if r['id'] not in ids
                      for page, ll in at.items() if (d := dist_m((r['lat'], r['lon']), ll)) <= SAME_M)
        for _, _, page, r in near:
            give(r, page)

    # One that is not its umap id's own was a page once, so when olh'o'posto no longer lists
    # it, it was merged and still answers. The other kind may never have been made.
    for r in leads:
        if had.get(r['id']) != new_id(r):
            give(r, had.get(r['id']))
    if pages is not None:
        made = {i: ll for i, ll in pages.items() if LEAD_ID.fullmatch(i)}
        for of in (lambda r: had.get(r['id']), new_id):
            for r in leads:
                if of(r) in made:
                    give(r, of(r))
        by_spot(made)
    for r in leads:
        give(r, had.get(r['id']))
    by_spot({r['oop']: (r['lat'], r['lon']) for r in last})
    for r in leads:
        give(r, new_id(r))
        give(r, new_id({**r, 'id': r['id'] + '#2'}))   # its own went to another lead
    return ids


def to_confirm(rows, known=None, leads=None):
    """The model's `toConfirm`: the rows no other list of it has, shaped as `planned`.
    olh'o'posto makes their pages from it, so from here on every row has its `oop`.
    `leads`: the ids of lead_ids().
    `known`: in a run that publishes no `toConfirm`, only the pages olh'o'posto already
    has; a row new to this run gets no `oop` (the page offers to create its page instead)."""
    out = []
    for r in rows:
        page = (leads or {}).get(r['id']) or new_id(r)
        if r.get('oop') or (known is not None and page not in known):
            continue
        r['oop'] = page
        out.append({
            'id': page, **({'osm': {'element': r['el']}} if r.get('el') else {}), 'lifecycle': 'unconfirmed',
            'codes': r.get('codes', []), 'name': r.get('name') or r.get('lead', {}).get('place'), 'address': r.get('address'), 'operator': r.get('op'),
            'city': r.get('city'), 'region': REGIONS[r['region']], 'lat': r['lat'], 'lon': r['lon'],
            'npts': r.get('n'), 'kw': r.get('kw'), 'connectors': r.get('conns', []), 'notes': r['raw'],
            **({'access': r['access']} if r.get('access') else {}),
            # A site being built on OSM within NEAR_M: maybe this one.
            **({'near': r['by']} if r['src'] == 'umap' and r.get('by') else {})})
    return out


def questions(rows):
    """The model's `questions`: what each row asks, on the stations it is about (the ids of
    their pages, the main one first). Nothing is left out: `customers` is on the station,
    and `empty` says that someone went to see a lead and there was nothing."""
    return sorted(({
        'stations': [r['oop'], *(s['id'] for s in r.get('sites', ()) if s['id'] != r['oop'])],
        'text': r['raw'], 'tasks': r.get('tasks', []),
        **({'lead': True} if r['src'] == 'umap' else {}),
        **({'empty': True} if r.get('lead', {}).get('found') == 'empty' else {}),
    } for r in rows if r.get('oop')), key=lambda q: (q['stations'], q['text']))   # the same questions, the same file


def save(path, data):
    with open(path + '.tmp', 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(',', ':'), allow_nan=False)
    os.replace(path + '.tmp', path)


def main():
    missing = [p for p in (MODEL, DUMP) if not os.path.exists(p)]
    if missing:
        # Optional, like the history: build_site.py keeps the committed file.
        print(f'aviso: {", ".join(missing)} em falta: sem {OUT} nesta corrida', file=sys.stderr)
        return 0
    with open(MODEL, encoding='utf-8') as fh:
        model = json.load(fh)
    with open(DUMP, encoding='utf-8') as fh:
        dump = json.load(fh)['elements']
    features = umap_features()
    before = newest(fetched(PUBLISHED_URL, checked), committed())
    pages = fetched(PAGES_URL, lambda d: {str(s[0]): (float(s[1]), float(s[2])) for s in d['sites']}) or None
    data = build(model, dump, features or ())
    if features is None:
        data['rows'] += [{k: v for k, v in r.items() if k != 'oop'} for r in before if r.get('src') == 'umap']
    rows = data['rows']
    leads = lead_ids([r for r in rows if r['src'] == 'umap'], pages, before)
    # Without the leads of this run the keys stay out: a reader keeps what it had.
    for k in ('toConfirm', 'questions', 'questionHints'):
        model.pop(k, None)
    # Without the leads, no `toConfirm`: only the pages an earlier list made.
    unlisted = to_confirm(rows, None if features is not None else {r.get('oop') for r in before} | set(pages or ()), leads)
    if features is not None:
        model.update(toConfirm=unlisted, questions=questions(rows), questionHints=HINTS)
    save(MODEL, model)
    save(OUT, data)
    n = Counter(r['src'] for r in rows)
    print(f'{OUT}: {n["osm"]} postos com dúvidas no OSM '
          f'({sum(1 for r in rows if r.get("life") == "works")} em construção), {n["umap"]} pistas do umap; '
          f'{sum(1 for r in rows if r.get("tasks") == ["details"])} dúvidas por classificar')
    if pages is not None:
        print(f"pistas com página no olh'o'posto: {len(set(leads.values()) & set(pages))} de {len(leads)}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
