"""Tags OSM por local NAP, a partir do dump Overpass (data/umap_cache/todos.json).

Partilhado por ohmigo_dataset.py (bloco `osm` de cada local, e quem ganha
quando o OSM discorda do NAP numa tomada: resolve) e build_dashboard.py
(fabricante e modelo do carregador no site), para que os dois mostrem o mesmo
valor para o mesmo posto. Só stdlib.
"""
import json
import math
import re
import urllib.parse
from collections import Counter
from feed_safe import clip_text, fit_text, load_json
from geo import haversine_km

# --- OpenStreetMap ------------------------------------------------------------
# O dump Overpass do autor do mapa "Postos de Carregamento v2.1" (ver
# osm_umap.py, que o descarrega para data/umap_cache/). Cada estação OSM tem o
# código MOBI.E em `ref` ("LRA-00156", às vezes "MOBI-LRA-00156" ou vários
# separados por ";"), que é o external_id do NAP. Um local pode ter vários
# elementos (a estação e cada carregador): por campo, fica o valor mais comum.
# Só valem elementos a menos de 1 km do NAP, ou mais longe quando o ponto do OSM
# cai no concelho do código (far_ok): um ref trocado não pode dar a um posto o
# nome de outro, mas o NAP tem postos a quilómetros do sítio (no mar, noutro
# concelho), e o OSM, mapeado no local, é que está certo.
OSM_DUMP = 'data/umap_cache/todos.json'
OSM_MAX_KM = 1.0
# tag OSM -> campo no JSON. O que ajuda a encontrar o posto (name, brand,
# operator), o que o condutor quer saber antes de lá ir (horário, acesso,
# parque pago, piso, coberto) e a quem ligar se não arrancar (phone, email:
# no OSM é quase sempre a linha de apoio do operador). manufacturer/model
# (Alpitronic HYC_400, Tesla V4...) dizem que carregador é.
OSM_TAGS = {'name': 'name', 'brand': 'brand', 'operator': 'operator',
            'opening_hours': 'openingHours', 'location': 'location',
            'access': 'access', 'parking:fee': 'parkingFee', 'maxstay': 'maxstay',
            'level': 'level', 'covered': 'covered', 'indoor': 'indoor',
            'phone': 'phone', 'email': 'email',
            'manufacturer': 'manufacturer', 'model': 'model',
            # yes/limited/no: o condutor em cadeira de rodas chega à tomada.
            'wheelchair': 'wheelchair',
            # Quem o tinha antes ("KLC"): o autocolante antigo ainda o diz.
            'old_operator': 'oldOperator'}
# socket:<tipo> do OSM -> a tomada como o NAP a chama (CONNECTOR, abaixo).
# type2_cable é um T2 com cabo preso; tesla_destination é um T2 na Europa.
OSM_SOCKET = {'type2': 'T2', 'type2_cable': 'T2', 'tesla_destination': 'T2',
              'type2_combo': 'CCS', 'chademo': 'CHADEMO', 'schuko': 'SCHUKO',
              'type1': 'T1', 'type1_combo': 'CCS1', 'cee_blue': 'CEE',
              'mcs': 'MCS'}  # Megawatt Charging System (veículos pesados)
# payment:<isto>=yes no OSM = paga-se com cartão bancário no posto.
OSM_CARDS = {'cards', 'credit_cards', 'debit_cards', 'contactless', 'visa',
             'mastercard', 'maestro', 'visa_electron', 'american_express'}
# payment:qr_code (ou authentication:qr_code) = lê-se um QR code para ativar e pagar.
OSM_QR = {'qr_code'}
RE_NUM = re.compile(r'\d+(?:[.,]\d+)?')


def osm_num(v, unit=None):
    """'22 kW' -> 22; '150000' (W) -> 150; '500;1000' -> 1000 (o maior: com
    vários valores não se sabe qual é de qual tomada, e o máximo é o que o
    carregador consegue)."""
    nums = [float(x.replace(',', '.')) for x in RE_NUM.findall(str(v or ''))]
    if not nums:
        return None
    n = max(nums)
    # '1000 kW' (um MCS, ou um CCS de 1 MW) é kW; só um número sem unidade
    # (ou em W) a partir de 1000 vem escrito em W.
    if unit == 'kw' and re.search(r'\d\s*MW', str(v)):
        n *= 1000
    elif unit == 'kw' and n >= 1000 and not re.search(r'[kK]\s*[wW]', str(v)):
        n /= 1000
    return round(n, 1) if unit == 'kw' else round(n)


def osm_sockets(tags):
    """As tomadas que um elemento OSM descreve: [{type, count, kw, v, a}]."""
    out = []
    for k, n in tags.items():
        m = re.fullmatch(r'socket:([a-z0-9_]+)', k)
        if not m or m.group(1) not in OSM_SOCKET:
            continue
        pre = f'socket:{m.group(1)}'
        # type2_cable / tesla_destination = cabo preso ao posto; type2 = tomada
        # (sem cabo). Para os outros tipos (CCS, CHAdeMO) o OSM não distingue,
        # fica None (sem comparação com o NAP).
        if m.group(1) in ('type2_cable', 'tesla_destination'):
            cable = True
        elif m.group(1) == 'type2':
            cable = False
        else:
            cable = None
        out.append({'type': OSM_SOCKET[m.group(1)], 'count': osm_num(n),
                    'kw': osm_num(tags.get(f'{pre}:output'), 'kw'),
                    'v': osm_num(tags.get(f'{pre}:voltage')), 'a': osm_num(tags.get(f'{pre}:current')),
                    'cable': cable})
    return out


def merge_sockets(groups, add):
    """Junta as tomadas de vários elementos pela chave (tipo, kW, V, A).
    add=True soma as quantidades (um charge_point por poste); add=False fica
    com a maior (estações repetidas do mesmo local não são o dobro)."""
    acc = {}
    for socks in groups:
        for x in socks:
            key = (x['type'], x['kw'], x['v'], x['a'])
            if key not in acc:
                acc[key] = dict(x)
            elif x['count'] is not None:
                c = acc[key]['count'] or 0
                acc[key]['count'] = c + x['count'] if add else max(c, x['count'])
    return sorted(acc.values(), key=lambda x: (x['type'], -(x['kw'] or 0)))


def osm_for_point(pt, sockets):
    """kW/V/A que o OSM dá para esta tomada do NAP: entre as tomadas OSM do
    mesmo tipo no local, a de potência mais próxima da declarada no NAP (dois
    CCS de 50 e 150 kW no mesmo local). Um campo só vem se não houver empate
    com valores diferentes."""
    same = [x for x in sockets if x['type'] == pt['connector']]
    if not same:
        return None
    if pt['kw'] is not None and any(x['kw'] for x in same):
        d = lambda x: abs(x['kw'] - pt['kw']) if x['kw'] else math.inf
        best = min(d(x) for x in same)
        same = [x for x in same if d(x) == best]
    out = {}
    for f in ('kw', 'v', 'a'):
        vals = {x[f] for x in same if x[f] is not None}
        if len(vals) == 1:
            out[f] = vals.pop()
    # cabo: só quando todos os candidatos concordam (como kw/v/a).
    cables = {x.get('cable') for x in same if x.get('cable') is not None}
    if len(cables) == 1:
        out['cable'] = cables.pop()
    return out or None
# Nomes que são só o código ("LRA-00156") ou um código por saber ("LRA-?????").
CODE_NAME = re.compile(r'^(?:MOBI-)?[A-Z]{3}-[\d?]{4,5}\b')


def site_name(nap_name, code, osm_name):
    """O nome a mostrar: o do NAP, se o operador lhe deu um; senão o do OSM.
    O Continente publica o código no lugar do nome ("A0107PL0001"), e o OSM tem
    "Maxmat Tapada das Mercês". Sem nenhum dos dois fica o que veio do NAP."""
    if isinstance(nap_name, str) and nap_name.strip() and nap_name != code:
        return nap_name
    return osm_name or nap_name


def operator_of(tags):
    """Quem opera o posto, segundo o OSM: `operator`, senão `brand`, senão
    `network`; None se nenhum o disser. `unknown` é o que os mapeadores escrevem
    quando ninguém sabe: não é o nome de ninguém."""
    for k in ('operator', 'brand', 'network'):
        v = (tags.get(k) or '').strip()
        if v and v.lower() != 'unknown':
            return v
    return None


def evse_key(x):
    """Id EVSE comparável entre o OSM e o NAP: só letras e algarismos, e o
    número da tomada sem zeros à esquerda (PT*EDP*E*LSB*90050*01 = ...*1)."""
    parts = str(x).upper().replace(' ', '').split('*')
    if len(parts) < 3:
        return None
    parts[-1] = parts[-1].lstrip('0') or '0'
    return re.sub(r'[^A-Z0-9]', '', ''.join(parts)) or None


# Fichas DC: um triplo (CCS + CHAdeMO + AC) para dois carros carrega um em DC e
# outro em AC, por isso as DC só se somam se o `capacity` der lugar a mais do que uma.
DC_SOCKETS = {'type2_combo', 'chademo', 'type1_combo', 'tesla_supercharger', 'tesla_supercharger_ccs', 'mcs'}


def shared_kw(tags):
    """A potência total declarada (charging_station:output / charge_point:output),
    que se divide pelas tomadas em uso (CCS, CHAdeMO ou AC), se for menor do que
    as que carregam ao mesmo tempo: as AC mais as DC que cabem no `capacity`, e
    pelo menos todas as do maior tipo DC. Partilham: 300 kW com dois CCS de 300;
    60 kW para dois carros com CCS de 60 e CHAdeMO de 50. Não partilha: um triplo
    de 93 kW para dois carros (50 em DC + 43 em AC)."""
    total = osm_num(tags.get('charging_station:output') or tags.get('charge_point:output'), 'kw')
    if not total:
        return None
    # Pares (kW, quantas): o número de tomadas vem do OSM e pode ser um disparate.
    dc, ac, same = [], [], 0
    for k, v in tags.items():
        m = re.fullmatch(r'socket:([a-z0-9_]+)(:output)?', k)
        if not m or (not m.group(2) and f'{k}:output' in tags):
            continue
        # Uma tomada sem potência ocupa na mesma um lugar do `capacity`.
        kw = osm_num(v, 'kw') or 0 if m.group(2) else 0
        n = osm_num(tags.get(f'socket:{m.group(1)}')) or (1 if m.group(2) or v == 'yes' else 0)
        if m.group(1) in DC_SOCKETS:
            dc.append((kw, n))
            same = max(same, kw * n)
        else:
            ac.append((kw, n))
    slots = max(0, (osm_num(tags.get('capacity')) or 0) - sum(n for _, n in ac))
    fit = 0
    for kw, n in sorted(dc, reverse=True):
        fit += kw * min(n, slots)
        slots -= min(n, slots)
    together = sum(kw * n for kw, n in ac) + max(same, fit)
    return total if total < together * 0.95 else None


def takes_turns(site):
    """True se o OSM e o arquivo discordam: o OSM diz que o total do local se
    divide (`sharedKw`), mas o CCS e o CHAdeMO têm carregado à vez (`pair`,
    socket_states.py) e o total chega para a maior das duas mais as AC. Fica o
    que o OSM diz; isto serve só para avisar."""
    total = (site.get('osm') or {}).get('sharedKw')
    dc = [p for p in site['points'] if p.get('dc')]
    if not total or len(dc) != 2 or dc[0]['connector'] == dc[1]['connector']:
        return False
    a, b = dc
    if b['id'] not in (a.get('pair') or []) and a['id'] not in (b.get('pair') or []):
        return False
    ac = sum(p.get('kw') or 0 for p in site['points'] if not p.get('dc'))
    return total >= (max(a.get('kw') or 0, b.get('kw') or 0) + ac) * 0.95


def hardware_label(make, model):
    """"Alpitronic HYC_400" a partir das tags; sem repetir a marca se o modelo já a diz."""
    make, model = (make or '').strip(), (model or '').strip()
    if make and model.lower().startswith(make.lower()):
        make = ''
    return ' '.join(x for x in (make, model) if x)[:80]


# Fotos do posto no OSM: o MapComplete (tema "charging stations") põe-nas no
# Panoramax e escreve `panoramax=<uuid>` no elemento; há também Mapillary e
# Wikimedia Commons. São referências, não imagens: charger_photos.py vai
# buscar a miniatura, o autor e a licença de cada uma.
RE_PHOTO_TAG = re.compile(r'^(panoramax|mapillary|wikimedia_commons|image)(?::\d+)?$')
RE_UUID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')


def photo_refs(tags):
    """As fotos que um elemento OSM aponta, como 'panoramax:<uuid>',
    'mapillary:<id>' ou 'commons:File:<nome>'. Um `image` só conta se for de
    um destes três (um URL qualquer não se descarrega)."""
    out = []
    for k, v in tags.items():
        m = RE_PHOTO_TAG.match(k)
        if not m:
            continue
        for x in str(v).split(';'):
            x = x.strip()
            kind = m.group(1)
            if kind == 'image':
                if 'panoramax' in x and RE_UUID.search(x):
                    kind, x = 'panoramax', RE_UUID.search(x).group(0)
                elif 'mapillary.com' in x and re.search(r'pKey=(\d+)|/(\d{6,})', x):
                    g = re.search(r'pKey=(\d+)|/(\d{6,})', x)
                    kind, x = 'mapillary', g.group(1) or g.group(2)
                elif 'wikimedia.org' in x and re.search(r'(File:[^?#]+)', x):
                    kind, x = 'wikimedia_commons', urllib.parse.unquote(re.search(r'(File:[^?#]+)', x).group(1))
                else:
                    continue
            if kind == 'panoramax' and RE_UUID.fullmatch(x):
                out.append(f'panoramax:{x}')
            elif kind == 'mapillary' and x.isdigit():
                out.append(f'mapillary:{x}')
            elif kind == 'wikimedia_commons' and x.startswith('File:'):
                out.append('commons:' + x.replace('_', ' '))
    return out


# Num parque subterrâneo muitas vezes não há rede móvel: a app do CEME não
# arranca a sessão. O OSM diz-o em `location=underground`, ou com um piso
# (`level`) ou uma camada (`layer`) abaixo de zero.
def underground(tags):
    if tags.get('location') == 'underground':
        return True
    for k in ('level', 'layer'):
        nums = [osm_num(x) for x in str(tags.get(k, '')).split(';') if RE_NUM.search(x)]
        if nums and all(str(x).strip().startswith('-') for x in str(tags.get(k, '')).split(';') if x.strip()):
            return True
    return False


# Quando alguém da comunidade foi lá ver: `check_date` (e `survey:date`), em
# ISO. Ano ou ano-mês também valem ("2025", "2025-02").
RE_DATE = re.compile(r'^\d{4}(?:-\d{2}(?:-\d{2})?)?$')


def check_date(tags):
    dates = [str(tags.get(k, '')).strip() for k in ('check_date', 'survey:date')]
    dates = [d for d in dates if RE_DATE.match(d)]
    return max(dates) if dates else None


def km(lat1, lon1, lat2, lon2):
    return haversine_km(lat1, lon1, lat2, lon2)


# Um posto que o OSM dá como desativado ou em obra continua a ser o elemento
# desse local (o "Ver no OSM" abre-o), mas as tags dele não descrevem o posto
# de hoje: não entram em mais nada.
OSM_LIFECYCLE = ('disused', 'construction')


def lifecycle(t):
    """'disused'/'construction' se o elemento é um posto nesse estado, senão None."""
    for p in OSM_LIFECYCLE:
        if t.get(f'{p}:amenity') == 'charging_station' or t.get(f'{p}:man_made') == 'charge_point':
            return p
    return None


def evse_sites(pairs):
    """(point_external_id, external_id do local) -> {id EVSE normalizado: local}.
    Um id EVSE que o NAP dá a dois locais fica de fora."""
    out = {}
    for ev, code in pairs:
        k = evse_key(ev)
        if k:
            out[k] = code if out.get(k, code) == code else None
    return {k: c for k, c in out.items() if c}


def osm_by_code(sites_by_code, dump=OSM_DUMP, evse_to_code=None, far_ok=None):
    """external_id do NAP -> {campo: valor} das tags OSM desse local.

    sites_by_code: external_id -> {'lat': ..., 'lon': ...}.
    evse_to_code: evse_sites() dos pontos do NAP. Um elemento cujo `ref` não é
    código de nenhum local casa pelo `ref:EU:EVSE` (os ids das tomadas).
    far_ok(code, lat, lon): aceita um elemento a mais de OSM_MAX_KM do NAP
    (o ponto do OSM no concelho do código). Sem ela, o limite vale sempre.
    `pos` é a posição do elemento escolhido para o link, quando é só deste
    local (um "A;B;C" é de vários e não é posição de nenhum)."""
    try:
        els = load_json(dump)['elements']
    except (OSError, ValueError, KeyError) as e:
        print(f'aviso: sem dados OSM ({dump}: {e}); os locais saem sem `osm`')
        return {}
    xy = {e['id']: (e['lat'], e['lon']) for e in els if e['type'] == 'node' and 'lat' in e}
    votes = {}  # código -> campo -> Counter de valores
    # código -> [tomadas por elemento], separados: um man_made=charge_point é
    # um poste (somam-se); uma amenity=charging_station é o local inteiro.
    points_socks, station_socks, capacity = {}, {}, {}
    hardware = {}  # código -> Counter de "fabricante modelo", um voto por elemento
    shared = {}    # código -> Counter da potência total declarada, quando é partilhada
    old_refs = {}  # código -> códigos antigos do local (autocolantes de outro operador)
    fixmes = {}    # código -> notas "fixme" da comunidade
    evse = {}      # código -> {id EVSE normalizado: tomadas desse elemento}
    elements = {}  # código -> [(prioridade, distância, "node/123")], para o link do site
    photos = {}    # código -> referências de fotos (photo_refs), pela ordem em que aparecem
    under = set()  # códigos com um elemento em parque subterrâneo
    units = {}     # código -> [[ids EVSE de um poste], ...]: tomadas do mesmo carregador
    checked = {}   # código -> a data mais recente em que alguém lá foi ver
    for e in els:
        t = e.get('tags') or {}
        lc = None
        if t.get('amenity') != 'charging_station' and t.get('man_made') != 'charge_point':
            lc = lifecycle(t)
            if not lc:
                continue
        if e['type'] == 'node':
            at = (e.get('lat'), e.get('lon'))
        else:
            pts = [xy[n] for n in e.get('nodes', []) if n in xy]
            at = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else (None, None)
        if at[0] is None:
            continue
        # O `ref` tal como está: MOBI- faz parte do código. MOBI-ALM-00018 e
        # ALM-00018 são postos diferentes, muitas vezes de operadores diferentes.
        refs = [r.strip() for r in str(t.get('ref', '')).split(';') if r.strip()]
        if evse_to_code and not any(r in sites_by_code for r in refs):
            refs = sorted({evse_to_code[k] for k in map(evse_key, str(t.get('ref:EU:EVSE', '')).split(';'))
                           if k in evse_to_code})
        socks = osm_sockets(t)
        is_point = (t.get(f'{lc}:man_made') if lc else t.get('man_made')) == 'charge_point'
        for code in refs:
            site = sites_by_code.get(code)
            dist = km(at[0], at[1], site['lat'], site['lon']) if site else None
            if not site or (dist > OSM_MAX_KM and not (far_ok and far_ok(code, at[0], at[1]))):
                continue
            # O elemento para onde o site aponta: primeiro um posto em serviço
            # antes de um desativado ou em obra, depois um só deste código antes
            # de um partilhado ("A;B;C", que é de vários locais), depois o local
            # inteiro (charging_station) antes de um poste, depois o mais perto
            # do ponto do NAP.
            elements.setdefault(code, []).append(
                ((lc is not None, len(refs) > 1, is_point), round(dist, 4), f"{e['type']}/{e['id']}", lc,
                 (round(at[0], 6), round(at[1], 6))))
            if lc:
                continue
            for tag, field in OSM_TAGS.items():
                v = t.get(tag)
                if not isinstance(v, str) or not v.strip() or (tag == 'name' and CODE_NAME.match(v)):
                    continue
                if field == 'openingHours':
                    v = fit_text(v, 400)
                elif field in ('phone', 'email'):
                    v = fit_text(v, 120 if field == 'phone' else 200)
                else:
                    v = clip_text(v, 200)
                if v:
                    votes.setdefault(code, {}).setdefault(field, Counter())[v] += 1
            hw = hardware_label(t.get('manufacturer'), t.get('model'))
            if hw:
                hardware.setdefault(code, Counter())[hw] += 1
            # payment:cards=yes, authentication:app=no... -> payment.cards = True.
            for k, v in t.items():
                grp, _, method = k.partition(':')
                if grp in ('payment', 'authentication') and method and v in ('yes', 'no'):
                    votes.setdefault(code, {}).setdefault(f'{grp}:{method}', Counter())[v == 'yes'] += 1
            if len(refs) == 1:
                kw = shared_kw(t)
                if kw:
                    shared.setdefault(code, Counter())[kw] += 1
                # Os ids EVSE (PT*EDP*E*LSB*90050*1) dizem a que tomadas do NAP
                # este elemento corresponde: assim um CCS de 50 kW e outro de
                # 150 kW no mesmo local não se confundem.
                if socks:
                    for x in str(t.get('ref:EU:EVSE', '')).split(';'):
                        if evse_key(x):
                            evse.setdefault(code, {})[evse_key(x)] = socks
                # Um poste (charge_point) com os ids de várias tomadas: são do
                # mesmo carregador, e com dois carros ligados a potência
                # divide-se entre eles (charger_models: o valor para 2 carros).
                keys = sorted({evse_key(x) for x in str(t.get('ref:EU:EVSE', '')).split(';')} - {None})
                if is_point and len(keys) >= 2:
                    units.setdefault(code, []).append(keys)
            for r in str(t.get('old_ref', '')).split(';'):
                r = r.strip()
                # Um código antigo que hoje é de outro local apontaria para o
                # posto errado: fica de fora.
                if r and r != code and r not in sites_by_code:
                    old_refs.setdefault(code, set()).add(r)
            if t.get('fixme', '').strip():
                fixmes.setdefault(code, set()).add(t['fixme'].strip())
            for r in photo_refs(t):
                if r not in photos.setdefault(code, []):
                    photos[code].append(r)
            if underground(t):
                under.add(code)
            d = check_date(t)
            if d and d > checked.get(code, ''):
                checked[code] = d
            if socks:
                # Um elemento com vários refs ("A;B;C") cobre vários locais:
                # os valores servem a todos, as quantidades não são de nenhum.
                s2 = socks if len(refs) == 1 else [{**x, 'count': None} for x in socks]
                (points_socks if is_point else station_socks).setdefault(code, []).append(s2)
            cap = osm_num(t.get('capacity'))
            if cap and len(refs) == 1:
                c = capacity.setdefault(code, {'point': 0, 'station': 0})
                if is_point:
                    c['point'] += cap
                else:
                    c['station'] = max(c['station'], cap)
    out = {}
    for code, fields in votes.items():
        o, yes, cards, qr = {}, set(), None, None
        for f, c in fields.items():
            grp, _, method = f.partition(':')
            if grp in ('payment', 'authentication') and method:
                v = c.most_common(1)[0][0]
                if v:
                    yes.add(method)
                # Terminal e QR code: basta um dos postos do local ter.
                if method in OSM_CARDS:
                    cards = bool(c[True] or cards)
                if method in OSM_QR:
                    qr = bool(c[True] or qr)
            else:
                o[f] = c.most_common(1)[0][0]
        # Como se paga/autentica, junto (app, membership_card, cards...): só os
        # sim. `cards` à parte, porque o "não" também interessa: true/false
        # quando o OSM diz se há terminal de cartão bancário, ausente se não diz.
        if yes:
            o['payment'] = sorted(yes)
        # `qr` é igual, para o QR code. São coisas diferentes: um "não" num deles
        # nada diz do outro.
        if cards is not None:
            o['cards'] = cards
        if qr is not None:
            o['qr'] = qr
        out[code] = o
    # Todos os carregadores do local, o mais comum primeiro: uma estação com
    # Alpitronic e Efacec mostra os dois. "Alpitronic" sozinho sai quando outro
    # elemento diz o modelo ("Alpitronic HYC_400").
    for code, cnt in hardware.items():
        labels = [h for h, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))]
        labels = [h for h in labels if not any(o != h and o.lower().startswith(h.lower() + ' ') for o in labels)]
        out.setdefault(code, {})['hardware'] = labels
    # A potência total que um carregador declara, quando é menor do que as
    # tomadas juntas: com outro carro ligado, cada um recebe menos. Se o local
    # tem vários, fica a mais comum.
    for code, cnt in shared.items():
        out.setdefault(code, {})['sharedKw'] = sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    for code, refs in old_refs.items():
        out.setdefault(code, {})['oldRefs'] = sorted(refs)[:10]
    for code, notes in fixmes.items():
        o = out.setdefault(code, {})
        o['fixme'] = sorted({n[:200] for n in notes})[:5]   # o que se mostra
        # Inteiras, para se saber o que perguntam (pay_facts.pay_asks). Não se
        # publicam: o ohmigo_dataset.py tira-as.
        o['fixmeFull'] = sorted(notes)
    for code, ids in evse.items():
        out.setdefault(code, {})['evse'] = ids
    for code, refs in photos.items():
        out.setdefault(code, {})['photoRefs'] = refs[:6]
    for code in under:
        out.setdefault(code, {})['underground'] = True
    for code, u in units.items():
        out.setdefault(code, {})['units'] = u
    for code, d in checked.items():
        out.setdefault(code, {})['checkDate'] = d
    for code, els_ in elements.items():
        best = min(els_)
        out.setdefault(code, {})['element'] = best[2]
        if not best[0][1]:
            out[code]['pos'] = best[4]
        # Sem nenhum elemento em serviço, o OSM diz que o posto está desativado
        # ou em obra (o do elemento escolhido para o link). O OSM manda no
        # ciclo de vida; o estado ao vivo do operador, quando diz que carrega,
        # ganha a ambos (decide-se no site, que é quem o lê).
        if best[3]:
            out[code]['lifecycle'] = best[3]
    for code in set(points_socks) | set(station_socks) | set(capacity):
        o = out.setdefault(code, {})
        if code in points_socks:
            o['sockets'] = merge_sockets(points_socks[code], add=True)
        elif code in station_socks:
            o['sockets'] = merge_sockets(station_socks[code], add=False)
        cap = capacity.get(code)
        if cap and (cap['point'] or cap['station']):
            o['capacity'] = cap['point'] or cap['station']
    return out


# Quando o OSM discorda do NAP numa tomada, quem ganha. Os kW/V/A do OSM são
# lidos na chapa do carregador pela comunidade e costumam estar mais certos do
# que a declaração do operador (DC com 750 V de reserva, potências que V×I não
# dá), por isso substituem-na; o valor do NAP fica em napKw/napV/napA/napCable,
# que só existem quando houve substituição (null = o NAP não declarava nada).
# Decide-se aqui, uma vez, para o ohmigo e para o site dizerem o mesmo.
#
# Mas o OSM edita-se sem conta paga e uma gralha ou um vandalismo não pode
# passar. Um número do OSM só conta se for plausível:
#   max    nenhuma tomada pública passa disto. Também denuncia um valor do NAP
#          que não pode estar certo (300 000 V, na unidade errada): aí não há
#          com que comparar.
#   ratio  quão longe de um valor plausível do NAP o OSM pode estar. Trava
#          lixo, não correções, por isso é largo: um NAP com 3,7 numa tomada de
#          22 kW, 50 numa de 350 ou 500 A numa de 25 kW é o que o OSM corrige.
# Os mesmos limites que o ohmigo usava (OSM_NUMBERS em src/clean.js) quando
# era ele a decidir.
OSM_NUMBERS = {'kw': (1000, 20), 'v': (1500, 10), 'a': (1500, 10)}


def sane_osm(key, value, nap):
    top, ratio = OSM_NUMBERS[key]

    def ok(x):
        return (isinstance(x, (int, float)) and not isinstance(x, bool)
                and math.isfinite(x) and 0 < x <= top)
    if not ok(value):
        return False
    return not ok(nap) or max(value / nap, nap / value) <= ratio


def resolve(pt):
    """Aplica o OSM (já filtrado por sane_osm) à tomada, guardando o do NAP."""
    # Uma tomada não dá 0 kW: no NAP isso é um campo em branco, não uma medição.
    if pt['kw'] is not None and pt['kw'] <= 0:
        pt['kw'] = None
    o = pt.get('osm', {})
    for k, nap in (('kw', 'napKw'), ('v', 'napV'), ('a', 'napA')):
        if (o.get(k) or 0) > 0:
            pt[nap] = pt[k]
            pt[k] = o[k]
    if isinstance(o.get('cable'), bool) and o['cable'] != pt['cable']:
        pt['napCable'] = pt['cable']
        pt['cable'] = o['cable']
