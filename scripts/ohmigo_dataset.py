"""Constrói data/ohmigo_chargers.json: o modelo da rede, o retrato estático de cada posto.

É o único sítio onde se decide o que é verdade sobre um posto (a potência, a
tomada, o cabo, as taxas do OPC, o regime). Leem-no os dois:
  - o ohmigo, um servidor MCP (o protocolo que deixa o ChatGPT, o Claude e
    outros assistentes chamarem ferramentas) que responde a "quanto me custa
    carregar aqui?" e "onde é mais barato carregar perto de mim?";
  - o site deste repositório: o build_dashboard.py tira daqui o que mostra de
    cada posto e de cada tomada em "Procurar".
Antes o site fazia as suas próprias contas sobre os mesmos CSVs, e os dois
começaram a discordar (taxas por minuto, potências arredondadas, a potência do
OSM que só o ohmigo aplicava). O model_parity.py confirma, a cada refresh,
que o site mostra o que está aqui.

O JSON (~10 MB, ~0,8 MB com gzip) é publicado no R2 em
https://proximacentauri.ocarroeletrico.com/chargers.json, refeito quatro vezes por
dia pelo refresh.yml. O ohmigo descarrega-o quando arranca e volta a vê-lo de
hora a hora.

Do OpenStreetMap vem o bloco `osm` de cada local (nome, marca, horário, se é
num parque subterrâneo...). A marca é muitas vezes o dono dos postos, não o
OPC: os do Lidl são do Lidl e operados pela Galp, por isso o NAP diz Galp e o
OSM diz Lidl. É o que deixa o ohmigo encontrar "o posto do Lidl
de Coimbra" ou "o Continente de Leiria": ninguém sabe o id de um posto, e o
NAP só tem o nome jurídico do operador e a morada.

O que NÃO está aqui, de propósito:
  - o estado dos postos (livre, a carregar, avariado): muda de minuto a minuto,
    o ohmigo lê-o diretamente do feed dinâmico do NAP quando alguém pergunta;
  - o preço da energia (a parte do CEME): é o ceme-v2 que o calcula.

Entradas (todas produzidas por fetch_data.sh + nap_etl.py):
  data/nap_static_sites.csv     locais: coordenadas, morada, operador
  data/nap_static_points.csv    pontos de carregamento: tomada, potência
  data/nap_dynamic_pricing.csv  o preço que o NAP publica por ponto (só para
                                os postos fora da MOBI.E, como último recurso)
  data/mobie_tarifas.csv        as tarifas OPC oficiais da MOBI.E
  data/umap_cache/todos.json    o dump OSM que o osm_umap.py descarrega
                                (opcional: sem ele os locais saem sem `osm`)

As taxas do OPC vêm do opc_tariffs.py, o mesmo join que o mobie_join.py usa
para as estatísticas, mas aqui com todos os escalões: uma tomada com
"0 €/min" + "0,18 €/min após 30 min" precisa dos dois para a conta de uma
sessão.

Os problemas que as regras só-NAP do nap_static_checks.py encontram numa
tomada (750 V de reserva em DC, tensão em falta ou impossível, falso
trifásico) vão em `issues`, para quem lê o modelo saber que esse valor
declarado não é de confiança. Do tracker de erros PCVE e do catálogo de
modelos de carregadores (hardware_checks.py) nada vem para aqui: são de
terceiros, sem licença de reutilização, e este ficheiro é público.

Uso:  python scripts/ohmigo_dataset.py [pasta_de_dados] [saída.json]
      (por omissão: data  data/ohmigo_chargers.json)
"""
import json
import os
import re
import sys
from datetime import datetime, timezone

import pandas as pd

import charger_models
import concelho_check
import drop_private
from feed_safe import clip_text, fit_text
import nap_static_checks
import station_areas
import motorway_stops
import osm_places
from charger_photos import usable_index
import osm_planned
import operator_table
from opc_tariffs import Tariffs, has_ceme, regime
import price_kinds
from osm_tags import OSM_NUMBERS, evse_key, evse_sites, osm_by_code, osm_for_point, resolve, sane_osm, takes_turns
from pay_facts import pay_asks

# Sobe quando o formato do JSON mudar de forma incompatível; o ohmigo recusa
# versões que não conhece em vez de ler dados errados.
SCHEMA = 2  # 2: no `hubs` (docs/data-consumers.md); readers must accept it first

DATA = sys.argv[1] if len(sys.argv) > 1 else 'data'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'data/ohmigo_chargers.json'

S = pd.read_csv(f'{DATA}/nap_static_sites.csv', dtype=str)
# Um point_id só é único dentro do seu local: há operadores que publicam
# números simples ("19", "160") que se repetem noutros locais.
P = pd.read_csv(f'{DATA}/nap_static_points.csv', dtype=str).drop_duplicates(['site_id', 'point_id'])
DP = pd.read_csv(f'{DATA}/nap_dynamic_pricing.csv', dtype=str)
# As taxas do OPC de cada tomada, com todos os escalões: ver opc_tariffs.py.
T = Tariffs(f'{DATA}/mobie_tarifas.csv')

# O preço que o NAP publica para os postos fora da MOBI.E (sem CEME). É um
# único pricePerDeliveryUnit, sem IVA como todos os preços do NAP (confirmado
# com o NAP): o ohmigo soma-lhe o IVA da região do posto, que é mais baixo na
# Madeira e nos Açores. Fica aqui só como recurso para quando o feed
# dinâmico não responde. Se o CSV já trouxer site_id, a chave é (local, ponto);
# senão, só os point_id que não se repetem entre locais.
DPU = DP[DP.pricing_policy == 'pricePerDeliveryUnit']
if 'site_id' in DPU.columns:
    nap_price = DPU.drop_duplicates(['site_id', 'point_id']).set_index(['site_id', 'point_id']).min_fee
    nap_price_of = lambda site, pid: nap_price.get((site, pid))
else:
    shared = set(P.point_id[P.point_id.duplicated(keep=False)])
    nap_price = DPU.drop_duplicates('point_id').set_index('point_id').min_fee
    nap_price_of = lambda site, pid: None if pid in shared else nap_price.get(pid)

# As taxas que o NAP publica (por kWh, por minuto, fixa), para as tomadas MOBI.E
# que faltam no ficheiro de tarifas da MOBI.E (regime mobie_sem_tarifa): é o
# único sítio onde alguém diz quanto custam. Nas outras o NAP não entra: onde a
# MOBI.E tem plano ad hoc, o valor do NAP é esse e não a taxa (price_kinds.py).
_fee_key = ['site_id', 'point_id'] if 'site_id' in DP.columns else ['point_id']
_fee_rows = {}
for _row in DP[_fee_key + ['pricing_policy', 'min_fee']].itertuples(index=False):
    _fee_rows.setdefault(tuple(_row[:len(_fee_key)]), []).append(_row[-2:])
if 'site_id' in DP.columns:
    nap_fees_of = lambda site, pid: price_kinds.nap_fees(_fee_rows.get((site, pid), ()))
else:
    _shared = set(P.point_id[P.point_id.duplicated(keep=False)])
    nap_fees_of = lambda site, pid: None if pid in _shared else price_kinds.nap_fees(_fee_rows.get((pid,), ()))

# Os problemas que as regras só-NAP encontram em cada tomada, os mesmos que o
# errors.md (item 8) lista para os donos dos dados: `tensao_placeholder` (750
# ou 600 V num conector DC, um valor de reserva, não a tensão real),
# `trifasico_sem_3p` (declarado trifásico com tensão e potência de monofásico),
# `tensao_em_falta` (DC sem tensão) e `tensao_impossivel` (acima de 1500 V).
issues = {}
for f in nap_static_checks.findings(P):
    found = issues.setdefault((f['site'], f['entity']), [])
    if f['check'] not in found:
        found.append(f['check'])


# --- OpenStreetMap: ver osm_tags.py ---------------------------------------

# Quando o OSM discorda do NAP numa tomada, quem ganha: ver osm_tags.resolve.
# Números do OSM postos de parte por implausíveis (osm_tags.sane_osm), por campo.
ignored_osm = {}


def region(lat, lon):
    """CONT, MAD ou AZO: muda o IVA, o fuso e os horários de vazio no ceme-v2."""
    if lon < -24:
        return 'AZO'
    if lat < 33.5 and lon < -15:
        return 'MAD'
    return 'CONT'


# Os nomes DATEX II das fichas -> os nomes que um condutor conhece.
CONNECTOR = {'iec62196T2': 'T2', 'iec62196T2COMBO': 'CCS', 'chademo': 'CHADEMO',
             'domestic': 'SCHUKO', 'domesticF': 'SCHUKO', 'iec62196T1': 'T1',
             'iec62196T1COMBO': 'CCS1', 'iec60309x2three16': 'CEE',
             'mcs': 'MCS'}


def fnum(x):
    try:
        v = float(x)
        return v if v == v else None
    except (TypeError, ValueError):
        return None


def nint(x):
    """Inteiro positivo ou None: tensão/corrente vazias, NaN ou 0 não dizem nada."""
    v = fnum(x)
    return round(v) if v and v > 0 else None


def text(x, max_len=300):
    return clip_text(x, max_len)


sites = {}
for s in S.itertuples(index=False):
    lat, lon = fnum(s.latitude), fnum(s.longitude)
    if lat is None or lon is None:
        continue
    sites[s.site_id] = {
        'id': s.site_id, 'code': s.external_id, 'lat': round(lat, 6), 'lon': round(lon, 6),
        'region': region(lat, lon), 'city': text(s.city, 200), 'address': text(s.address_line, 300),
        'operator': text(s.operator_name, 200),
        # O operator_id do NAP (ex. IONY, HORZ, ATLA) é a chave estável para o
        # ohmigo saber que operadores vendem também diretamente (app,
        # subscrição). O nome não serve: a Atlante aparece com 7 grafias.
        'operatorId': fit_text(s.operator_id, 64),
        'website': fit_text(s.operator_website, 300),
        # Como se pode pagar/autenticar no local (DATEX II
        # authenticationAndIdentificationMethods): apps, rfid, creditCard,
        # debitCard, nfc, pinpad, website. Cartão/pinpad/nfc = dá para pagar
        # no posto sem CEME; o ohmigo usa isto para descobrir operadores que
        # vendem diretamente e ainda não estão catalogados.
        'payment': [m for m in str(s.auth_methods).split('|') if m and m != 'nan'],
        'points': [],
    }
    # Só quando existem (ficheiro mais pequeno). getattr: um CSV do nap_etl.py
    # anterior não tem as duas últimas colunas.
    extra = {
        # O nome que o operador dá ao local ("Auchan Cascais", "Alameda
        # Shopping"): o ohmigo pesquisa-o, como o nome do OSM.
        'name': text(s.name, 200),
        # Horário na sintaxe opening_hours do OSM ('24/7', 'Mo-Su 09:00-21:00'),
        # convertido pelo nap_etl.py. Um horário acima do limite sai omitido
        # (nunca cortado a meio de uma regra).
        'hours': fit_text(getattr(s, 'operating_hours', None), 400),
        # "Parque Coberto - Piso -1".
        'locationDescription': text(getattr(s, 'location_description', None), 300),
        # Telefone do operador: para quando o posto não arranca.
        'phone': fit_text(s.operator_phone, 120),
        # DATEX II accessibility, como o operador o declara ("disabilityAccessible").
        # Quase ninguém o publica; o OSM `wheelchair` completa.
        'accessibility': fit_text(getattr(s, 'accessibility', None), 200),
        # 'evse' quando o NAP não publicou o operador e o nap_etl.py o deduziu
        # pelo código no id EVSE (site_operator.py). Ausente = publicado.
        'operatorSrc': 'evse' if fit_text(getattr(s, 'operator_src', None), 32) == 'evse' else None,
    }
    sites[s.site_id].update({k: v for k, v in extra.items() if v and v != s.external_id})

for p in P.itertuples(index=False):
    site = sites.get(p.site_id)
    if site is None:
        continue
    mode = str(p.charging_mode)
    kw = fnum(p.max_power_w)
    ceme = has_ceme(p.brands_accepted)
    t, lv = T.for_point(p.site_external_id, p.point_id, ceme)
    pt = {
        'id': p.point_id,
        # O id EVSE tal como o operador o publica no NAP (PT*EDP*E*LSB*90050*01),
        # o que está no autocolante da tomada. O `id` só é único dentro do local;
        # este é o que se pode pôr num link para uma tomada. Não é garantido
        # único: há operadores que repetem o mesmo id em dois locais.
        'evse': text(p.point_external_id),
        'kw': round(kw / 1000, 1) if kw else None,
        # Ficha em branco no NAP: None, não o texto "nan" que str(NaN) daria.
        'connector': CONNECTOR.get(text(p.connector_type), text(p.connector_type)),
        'dc': 'DC' in mode,
        'phases': 1 if mode.endswith('1p') else 3 if mode.endswith('3p') else None,
        # cableMode3 = o cabo está preso ao posto; socket = levas o teu cabo.
        'cable': {'cableMode3': True, 'socket': False}.get(str(p.connector_format)),
        # Tensão (V) e corrente máxima (A) do conector, tal como o operador as
        # declara no NAP. Deixam o ohmigo responder a "postos acima de 500 V"
        # (carros de 800 V). Não confundir com `level` (abaixo), que é o nível
        # de tensão da *rede* (BTN/BTE/MT) e escolhe a TAR. Há valores de
        # reserva conhecidos (750/600 V em DC, ver nap_static_checks.py), por isso
        # o ohmigo diz sempre que são valores declarados.
        'v': nint(p.voltage),
        'a': nint(p.max_current),
        'level': lv,
        # mobie / mobie_sem_tarifa / sem_ceme: ver opc_tariffs.regime.
        'regime': regime(ceme, t),
        # Só para casar com o OSM (ref:EU:EVSE); sai antes de escrever.
        '_evse': evse_key(p.point_external_id),
    }
    if t:
        pt['opc'] = t
    found = issues.get((p.site_external_id, str(p.point_id)))
    if found:
        pt['issues'] = found
    if not ceme:
        v = fnum(nap_price_of(p.site_id, p.point_id))
        if v is not None:
            pt['napPrice'] = v
    elif pt['regime'] == 'mobie_sem_tarifa':
        nf = nap_fees_of(p.site_id, p.point_id)
        if nf:
            pt['napFees'] = nf
    site['points'].append(pt)

# O código MOBI.E (external_id) é único por local no NAP; se não for, o OSM
# desse código fica de fora em vez de ir parar ao local errado.
by_code = {}
for site in sites.values():
    by_code[site['code']] = None if site['code'] in by_code else site


osm = osm_by_code({c: s for c, s in by_code.items() if s and isinstance(c, str)},
                  f'{DATA}/umap_cache/todos.json',
                  evse_sites(zip(P.point_external_id, P.site_external_id)),
                  far_ok=concelho_check.code_guard(by_code, f'{DATA}/concelho_check.csv'))
# A posição: a do OSM, mapeada no local pela comunidade, ganha sempre à que o
# NAP declara (o NAP tem postos no mar e noutros concelhos). A do NAP fica em
# napLat/napLon quando é diferente.
moved = 0
for code, tags in osm.items():
    pos = tags.pop('pos', None)
    site = by_code[code]
    if pos and (pos[0], pos[1]) != (site['lat'], site['lon']):
        site['napLat'], site['napLon'] = site['lat'], site['lon']
        site['lat'], site['lon'] = pos
        site['region'] = region(*pos)
        moved += 1
print(f'{moved} locais na posição do OSM em vez da do NAP')
for code, tags in osm.items():
    site = by_code[code]
    site['osm'] = tags
    # Perguntas em aberto sobre como se paga (terminal, QR code). Um `cards` false
    # é o valor por omissão no OSM: nenhum terminal conhecido (pay_facts.py).
    if asks := pay_asks(tags.pop('fixmeFull', None)):
        tags['payAsks'] = asks
    # O que o OSM diz de cada tomada (kW, V, A), lido na chapa pela comunidade:
    # costuma estar mais certo do que o NAP (750/600 V de reserva em DC, ou
    # potências acima do que V×I permite), por isso substitui-o (resolve(),
    # acima). Em `osm` ficam os campos em que o OSM discorda do NAP (onde
    # concorda, o valor do NAP já é o certo), e a lista de tomadas do local
    # fica por aqui: com ela o ficheiro crescia um terço.
    # `osmSame` lista os campos em que o OSM confirma o NAP (["a", "v"]): sem
    # ele, um valor sem `osm` tanto podia estar confirmado como não ter sido
    # mapeado. O ohmigo usa-o para dizer se a corrente de uma tomada DC (que
    # decide a potência que um carro de 400 V recebe) foi verificada no posto
    # ou só declarada pelo operador.
    # O elemento OSM com o id EVSE desta tomada, se houver; senão, as tomadas
    # de todos os elementos do local (também quando esse elemento não tem a
    # ficha desta tomada: o id EVSE está mapeado no poste errado).
    evse = tags.pop('evse', {})
    # Que tomadas são do mesmo carregador (osm_tags: um poste do OSM com os ids
    # EVSE de várias). `unit` numera-os no local (0, 1, ...), só os que têm duas
    # ou mais tomadas deste local: com outro carro ligado à mesma unidade, cada
    # um recebe menos (o valor para 2 carros de `models`). O site e o ohmigo
    # juntam-lhe o estado ao vivo ("a do lado está a carregar").
    unit_of = {}
    for u, keys in enumerate(tags.pop('units', [])):
        for k in keys:
            unit_of.setdefault(k, u)
    # Só DC: num poste AC (2 × 22 kW) cada tomada tem o seu circuito, e a
    # potência não se divide. Numerados pela ordem da primeira tomada de cada um.
    members = {}
    for pt in site['points']:
        u = unit_of.get(pt.get('_evse'))
        if u is not None and pt.get('dc'):
            members.setdefault(u, []).append(pt)
    shared = [pts for pts in members.values() if len(pts) >= 2]
    shared.sort(key=lambda pts: site['points'].index(pts[0]))
    for n, pts in enumerate(shared):
        for pt in pts:
            pt['unit'] = n
    for pt in site['points']:
        mapped = (osm_for_point(pt, evse.get(pt.pop('_evse', None), []))
                  or osm_for_point(pt, tags.get('sockets', [])) or {})
        o = {k: v for k, v in mapped.items() if v != pt.get(k)}
        # Um número do OSM que não se acredita (gralha, vandalismo) sai já:
        # nunca chega a substituir o NAP, e quem lê o modelo não o vê.
        for k in OSM_NUMBERS:
            if k in o and not sane_osm(k, o[k], pt.get(k)):
                del o[k]
                ignored_osm[k] = ignored_osm.get(k, 0) + 1
        if o:
            pt['osm'] = o
        same = [k for k, v in mapped.items() if v == pt.get(k)]
        if same:
            pt['osmSame'] = same
    tags.pop('sockets', None)
for site in sites.values():
    for pt in site['points']:
        pt.pop('_evse', None)
        resolve(pt)

# Que carregador é, e quanto dá a cada carro: o catálogo de modelos do
# Alexandre Moleiro (charger_models.py) ligado ao `hardware` que o OSM mapeia
# no local. Fica no local (`models`: as versões do modelo que batem com as
# tomadas) e em cada tomada que se consegue atribuir (`model`, o índice):
# diz ao ohmigo o que um carro de 400 V ou de 800 V recebe e quanto desce com
# outro carro ligado, o que a placa (kw) não diz. Depois do resolve(): as
# versões escolhem-se pelos kW e A finais. Sem o catálogo, nada muda.
catalog = charger_models.load(f'{DATA}/charger_models.txt')
catalog_meta = None
if catalog:
    cidx = charger_models.index(catalog)
    for site in sites.values():
        found, assign = charger_models.site_models((site.get('osm') or {}).get('hardware'),
                                                   site['points'], catalog, cidx)
        if found:
            site['models'] = found
            for j, i in assign.items():
                site['points'][j]['model'] = i
    catalog_meta = {'author': charger_models.AUTHOR, 'title': charger_models.TITLE, 'url': charger_models.SOURCE_URL}

# Fotos (charger_photos.py), só as do olh'o'posto: a principal primeiro (foi
# moderada e é deste posto), depois as outras. `src` é o link direto (o
# estático no pictures.*, com ?v=, ou a miniatura do Panoramax dele), nunca uma
# cópia. Cada uma leva o autor, a licença e a página de origem: a licença
# (CC BY-SA, quase sempre) pede o crédito.
try:
    with open(f'{DATA}/photos.json', encoding='utf-8') as fh:
        photo_index, bad_photos = usable_index(json.load(fh))
except (OSError, ValueError):
    photo_index, bad_photos = {}, 0
if bad_photos:
    print(f'::warning::ohmigo_dataset: {bad_photos} entradas do data/photos.json ignoradas, com a forma errada')
# As outras fotos do olh'o'posto (do posto e das tomadas) por posto, pela data.
# As de um local (`location`) vão para o local, a principal primeiro, depois
# das estações (mais abaixo); fica só o que quem mostra precisa.
oop_others, loc_photos = {}, {}
PHOTO_KEYS = ('src', 'credit', 'license', 'page', 'taken', 'map', 'published')
for r, e in sorted(photo_index.items(), key=lambda kv: (not kv[1].get('main'), kv[1].get('published') or '', kv[0])):
    if r.startswith('olhaoposto-photo:') and e.get('site'):
        ph = {k: e[k] for k in PHOTO_KEYS if e.get(k)}
        if isinstance(e.get('location'), str):
            loc_photos.setdefault(e['location'], []).append((e['site'], ph))
        else:
            oop_others.setdefault(e['site'], []).append(ph)
for site in sites.values():
    # As fotos que o OSM aponta (osm_tags) são de terceiros: nem elas nem as
    # referências vão para o modelo.
    (site.get('osm') or {}).pop('photoRefs', None)
    main = [{k: v for k, v in photo_index[r].items() if k in PHOTO_KEYS}
            for r in ['olhaoposto:' + site['id']] if r in photo_index]
    found = main + oop_others.get(site['id'], [])
    if found:
        site['photos'] = found

# Parque subterrâneo: muitas vezes sem rede móvel, e a app do CEME não arranca
# a sessão. Diz-o o OSM (osm_tags.underground) ou a descrição do local no NAP
# ("Parque Coberto - Piso -1", "Parque Subterrâneo"). `underground` diz quem.
RE_UNDERGROUND = re.compile(r'piso\s*-\s*\d|\bcave\b|subterr|sub-?solo|n[ií]vel\s*-\s*\d|underground', re.I)
for site in sites.values():
    if (site.get('osm') or {}).pop('underground', None):
        site['underground'] = 'osm'
    elif RE_UNDERGROUND.search(site.get('locationDescription') or ''):
        site['underground'] = 'nap'

# Em que centro comercial, hospital, parque... fica o posto: o OSM não o diz
# num posto, só o dá por geometria (ponto dentro de polígono), por isso fazemo-lo
# aqui (osm_places.py). Deixa o ohmigo encontrar "os postos do Mar Shopping" sem
# que nenhum posto tenha esse nome. `m` = metros ao contorno (0 = dentro).
places = osm_places.places_for({c: s for c, s in by_code.items() if s and isinstance(c, str)},
                               f'{DATA}/umap_cache/places.json')
for code, found in places.items():
    by_code[code]['places'] = found

# O que há perto para a espera (osm_places.nearby_for): cafés, restaurantes,
# casas de banho, lojas e bombas a menos de 150 m, do extrato do Geofabrik.
nearby = osm_places.nearby_for({c: s for c, s in by_code.items() if s and isinstance(c, str)},
                               f'{DATA}/umap_cache/amenities.json')
for code, found in nearby.items():
    by_code[code]['nearby'] = found

# O histórico de cada posto no AmpereArchive (archive_stats.site_stats, escrito
# pelo archive_history.py): % do tempo avariado e ocupação por hora, em dias
# úteis e ao fim de semana. Estados declarados pelos operadores. `history.days`
# diz quantos dias há por trás; sem o ficheiro, os locais saem sem `history`.
# Tomadas partilhadas (scripts/socket_states.py): `pair` = as tomadas do mesmo
# local com que esta partilha a potência. O operador declara-a fora de serviço
# enquanto uma delas carrega; quem lê o estado ao vivo (ohmigo, o site) deve
# lê-la como ocupada pela outra. Aprendidos pelo archive_history.py; sem o
# ficheiro, nenhuma tomada tem `pair`.
try:
    with open(f'{DATA}/archive_stats.json', encoding='utf-8') as f:
        _pairs = (json.load(f).get('states') or {}).get('pairs_list') or []
    _pair_of = {}
    for _sid, _pid, _q in _pairs:
        _pair_of.setdefault((_sid, _pid), []).append(_q)
    for site in sites.values():
        for pt in site['points']:
            pr = _pair_of.get((site['id'], pt['id']))
            if pr:
                pt['pair'] = sorted(pr)
except (OSError, ValueError) as e:
    print(f'aviso: sem pares de tomadas partilhadas ({DATA}/archive_stats.json: {e})')

history_meta = None
try:
    with open(f'{DATA}/site_history.json', encoding='utf-8') as f:
        hist = json.load(f)
    for site in sites.values():
        h = hist['sites'].get(site['id'])
        if h:
            site['history'] = h
    history_meta = hist.get('coverage')
except (OSError, ValueError, KeyError) as e:
    print(f'aviso: sem histórico por posto ({DATA}/site_history.json: {e})')

_private = drop_private.private(DATA)
out = {
    'schema': SCHEMA,
    'generatedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'),
    # Who each sites[].operatorId is: names, codes, company and group (docs/network-model.md).
    'operators': operator_table.public(f'{DATA}/dgeg_opc.csv'),
    'sites': [s for s in sites.values() if s['points']],
    # What drop_private.py took out: only ids, so a reader that had one knows why it went.
    'private': _private['ids'],
    # Their codes, and those of private chargers the NAP dropped: the archive has them.
    'privateCodes': _private['codes'],
}
# Não pode acontecer (drop_private.py tira-os antes): se acontecer, nada se publica.
leaked = [s['id'] for s in out['sites'] if (s.get('osm') or {}).get('access') == 'private']
if leaked:
    sys.exit(f'FAIL: {len(leaked)} locais de acesso privado no modelo: {", ".join(leaked[:10])}')


def planned_sites(path):
    """The sites OSM says are planned or under construction and the NAP does not
    have yet (osm_planned.py), or None when that script did not run.

    None and [] are different on purpose: without the CSV (no OSM dump this run)
    the key is left out, so a reader keeps what it had instead of taking every
    construction site as gone. The id is the OSM element ('OSM-w123'); `codes`
    are the NAP codes the community wrote on it, which is how a reader merges it
    into the NAP site once it is published (or matches `osm.element`). `nap` and
    `napM` name the NAP site within 30 m, when there is one.
    """
    try:
        rows = pd.read_csv(path, dtype=str, keep_default_na=False)
    except FileNotFoundError:
        return None
    except pd.errors.EmptyDataError:
        return []
    out = []
    for r in rows.itertuples():
        lat, lon = float(r.lat), float(r.lon)
        kw = fnum(r.kw)
        osm = {'element': r.osm}
        # The charge_point elements of the site: the NAP is often matched to one
        # of them, not to the site, and the reader's merge needs them.
        stalls = [e for e in getattr(r, 'stalls', '').split('|') if e]
        if stalls:
            osm['stalls'] = stalls
        out.append({
            'id': r.ext, 'osm': osm, 'lifecycle': r.lc,
            'codes': [c for c in r.codes.split('|') if c],
            'name': text(r.name, 200), 'address': text(getattr(r, 'addr', ''), 300), 'operator': text(r.op, 200), 'city': text(r.city, 200),
            'region': region(lat, lon), 'lat': lat, 'lon': lon,
            'npts': int(r.npts), 'kw': kw if kw else None,
            'connectors': [c for c in r.conns.split('|') if c],
        })
        # A NAP site within 30 m: maybe this one with a stale OSM tag, maybe an
        # old charger beside a new one. Said, not decided.
        if r.nap:
            out[-1]['nap'] = r.nap
            out[-1]['napM'] = int(r.nap_m)
        if getattr(r, 'access', '') and (r.lc == 'operating' or r.access == 'customers'):
            out[-1]['access'] = r.access
    return out


def operating_sites(path, sites):
    """The sites OSM maps as open and in service that the NAP does not publish
    (osm_planned.in_service_units), or None when that script did not run.

    osm_planned.py already dropped those with a NAP code; here go the ones a NAP
    site is matched to by OSM element (`osm.element` in `sites`), the site's own
    or one of its stalls: Continente and Tesla carry no code on OSM. What is left
    works, says OSM, but has no price or live status: a charger the NAP never
    published, or one it dropped (`codes` then names its old code).
    """
    rows = planned_sites(path)
    return None if rows is None else osm_planned.not_in_nap(rows, sites)


# Planeados e em construção (OSM, ainda fora do NAP): o olh'o'posto abre-lhes
# uma página para receberem fotos; o site mostra-os em Procurar.
planned = planned_sites(f'{DATA}/osm_planned.csv')
if planned is not None:
    out['planned'] = planned
    n_build = sum(1 for p in planned if p['lifecycle'] == 'construction')
    print(f'{len(planned)} locais planeados ou em construção ({n_build} em construção, '
          f'{sum(1 for p in planned if p["codes"])} com código NAP)')
# Ao serviço segundo o OSM, mas fora do NAP: o olh'o'posto abre-lhes uma
# página, como aos em construção. O site ainda não os mostra.
operating = operating_sites(f'{DATA}/osm_operating.csv', out['sites'])
if operating is None and os.path.exists(f'{DATA}/osm_operating_findings.md'):
    os.remove(f'{DATA}/osm_operating_findings.md')   # not an earlier run's item 16
if operating is not None:
    out['operating'] = operating
    osm_planned.operating_findings_md(operating, f'{DATA}/osm_operating_findings.md')
    print(f'{len(operating)} postos ao serviço no OSM e fora do NAP '
          f'({sum(1 for p in operating if p.get("access") == "customers")} só para clientes, '
          f'{sum(1 for p in operating if p["codes"])} com código MOBI.E que o NAP não publica)')
# Retirados do local, segundo o OSM (`removed:`): o olh'o'posto di-lo na página
# dos postos que saíram do NAP. Sem o dump, ou sem nenhum, a chave fica de fora: o
# dump de recurso (osm_umap.py) não traz os `removed:`, e uma lista vazia apagava as marcas.
_dump, _removed = f'{DATA}/umap_cache/todos.json', []
if os.path.exists(_dump):
    try:
        _removed = osm_planned.removed_elements(osm_planned.load(_dump))
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f'aviso: retirados do OSM por ler ({e})')
if _removed:
    out['removed'] = _removed
    print(f'{len(out["removed"])} carregadores retirados do local, segundo o OSM')
# Estações (scripts/station_areas.py, docs/network-model.md#stationareas). Aqui, e não
# num passo à parte, porque precisa das posições finais (as do OSM). Sem o dump
# do Overpass ou sem os lugares do Geofabrik a chave fica de fora: quem lê
# fica com o que tinha (station_areas.build). Sem `hubs`: os hubs saíram do
# modelo, e é a falta da chave que o diz ao olh'o'posto.
locs = station_areas.build(out['sites'], f'{DATA}/umap_cache/todos.json',
                           f'{DATA}/umap_cache/places.json', 'assets/station_areas_manual.json', planned)
if locs is not None:
    for s in out['sites']:
        s.update(locs['of'].get(s['id'], {}))
    out['stationAreas'] = locs['stationAreas']
    station_areas.findings_md(locs, {s['id']: s for s in out['sites']}, f'{DATA}/station_area_findings.md')
    print(f'{len(locs["stationAreas"])} estações, '
          f'{len(locs["findings"]["areas"])} áreas do OSM em desacordo')
# Áreas de serviço de autoestrada (scripts/motorway_stops.py, docs/network-model.md#motorwaystops):
# onde parar para carregar é um erro, e onde parar em vez disso. Depois das
# estações, porque as alternativas são locais inteiros. Sem o grafo das estradas a
# chave fica de fora.
stops = motorway_stops.build(out['sites'], out.get('stationAreas', []),
                             path=f'{DATA}/geofabrik/roads.json.gz')
if stops is not None:
    out['motorwayStops'] = stops
    stop_of = {i: st['id'] for st in stops for i in st['sites']}
    for s in out['sites']:
        if s['id'] in stop_of:
            s['motorwayStop'] = stop_of[s['id']]
    n_tier = {t: sum(1 for st in stops if st['tier'] == t) for t in ('slow', 'tight', 'good')}
    print(f'{len(stops)} lados de área de serviço de autoestrada: {n_tier["slow"]} lentos, {n_tier["tight"]} apertados, '
          f'{n_tier["good"]} bons; {sum(1 for st in stops if st.get("alternatives"))} lentos com alternativa')
# As fotos de cada local («Local» no olh'o'posto): `photos` da estação, como as
# de um posto. Um local que o modelo já não tem (desfeito, um dos antigos hubs,
# ou sem o extrato do OSM nesta corrida) deixa-as no posto onde foram tiradas.
by_loc = {x['id']: x for x in out.get('stationAreas', [])}
by_site = {s['id']: s for s in out['sites']}
n_loc = n_back = 0
for lid, found in loc_photos.items():
    if lid in by_loc:
        by_loc[lid]['photos'] = [ph for _, ph in found]
        n_loc += 1
        continue
    for sid, ph in found:
        if sid in by_site:
            by_site[sid].setdefault('photos', []).append(ph)
            n_back += 1
if loc_photos:
    print(f'fotos de locais: {n_loc} locais com fotos, {n_back} fotos no posto (local fora do modelo)')
# De onde vêm os `models`, para quem os mostra dar o crédito.
if catalog_meta:
    out['modelsSource'] = catalog_meta
# A janela do histórico por posto (início, fim, dias observados).
if history_meta:
    out['historySource'] = {**history_meta, 'source': 'NAP via AmpereArchive'}
with open(OUT, 'w') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))

n_pts = sum(len(s['points']) for s in out['sites'])
n_opc = sum(1 for s in out['sites'] for p in s['points'] if 'opc' in p)
n_osm = sum(1 for s in out['sites'] if 'osm' in s)
n_places = sum(1 for s in out['sites'] if 'places' in s)
# Tomadas DC com a corrente vista no OSM (corrigida ou confirmada).
n_dc = sum(1 for s in out['sites'] for p in s['points'] if p.get('dc'))
n_dc_a = sum(1 for s in out['sites'] for p in s['points']
             if p.get('dc') and ('a' in p.get('osm', {}) or 'a' in p.get('osmSame', [])))
print(f'{len(out["sites"])} locais ({n_osm} com dados OSM, {n_places} com locais), {n_pts} pontos, {n_opc} com tarifa OPC da MOBI.E -> {OUT}')
print(f'{n_dc_a}/{n_dc} tomadas DC com a corrente vista no OSM')
n_resolved = sum(1 for s in out['sites'] for p in s['points']
                 if any(k in p for k in ('napKw', 'napV', 'napA', 'napCable')))
n_issues = sum(1 for s in out['sites'] for p in s['points'] if 'issues' in p)
print(f'{n_resolved} tomadas com valores do OSM em vez do NAP; números do OSM ignorados por implausíveis: {ignored_osm or 0}')
print(f'{n_issues} tomadas com problemas só-NAP (issues)')
n_models = sum(1 for s in out['sites'] if 'models' in s)
n_model_dc = sum(1 for s in out['sites'] for p in s['points'] if p.get('dc') and 'model' in p)
print(f'{n_models} locais com modelo de carregador do catálogo; {n_model_dc}/{n_dc} tomadas DC com modelo')
n_photo = sum(1 for s in out['sites'] if any(p.get('src') for p in s.get('photos', [])))
print(f'{n_photo} locais com foto do local')
n_under = sum(1 for s in out['sites'] if s.get('underground'))
n_check = sum(1 for s in out['sites'] if (s.get('osm') or {}).get('checkDate'))
print(f'{n_under} locais em parque subterrâneo, {n_check} com data de verificação no OSM')
n_unit = sum(1 for s in out['sites'] for p in s['points'] if 'unit' in p)
print(f'{n_unit} tomadas com o carregador (unidade) a que pertencem')
turns = [s['id'] for s in out['sites'] if takes_turns(s)]
if turns:
    print(f'aviso: {len(turns)} locais com potência partilhada no OSM, mas as duas fichas DC têm carregado '
          f'à vez (rever o capacity no OSM): {", ".join(turns)}')
n_near = sum(1 for s in out['sites'] if 'nearby' in s)
n_hist = sum(1 for s in out['sites'] if 'history' in s)
print(f'{n_near} locais com cafés/restaurantes/WC por perto, {n_hist} com histórico')

# Guarda: um upstream que mude de formato não pode publicar um ficheiro vazio
# que o ohmigo depois serviria como "não há postos aqui".
if len(out['sites']) < 5000 or n_opc < 10000:
    sys.exit(f'FAIL: dataset suspeito ({len(out["sites"])} locais, {n_opc} com tarifa); não publicar.')
