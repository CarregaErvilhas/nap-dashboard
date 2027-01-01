"""ETL: convert NAP MOBI.E DATEX II XML (static + dynamic) into clean CSVs.

Usage:
    python nap_etl.py data/evChargingInfra_latest.xml data/evActualStatus_latest.xml [outdir]
"""
import csv
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from feed_safe import clip_text, fit_text  # noqa: E402
from xml_safe import safe_iterparse  # noqa: E402
import site_operator  # noqa: E402

EI = 'http://datex2.eu/schema/3/energyInfrastructure'
F = 'http://datex2.eu/schema/3/facilities'
LR = 'http://datex2.eu/schema/3/locationReferencing'
LE = 'http://datex2.eu/schema/3/locationExtension'
CE = 'http://datex2.eu/schema/3/commonExtension'
C = 'http://datex2.eu/schema/3/common'

EI_T, F_T, LR_T, LE_T = '{' + EI + '}', '{' + F + '}', '{' + LR + '}', '{' + LE + '}'
q = lambda ns, tag: '{' + ns + '}' + tag


def text_of(el, tag, ns=EI):
    if el is None:
        return None
    for e in el.iter(q(ns, tag)):
        return (e.text or '').strip() or None
    return None


# DATEX II 3.3 has no MCS value: a Megawatt Charging System socket comes as
# connectorType=other with the name in otherConnector. Keep it as 'mcs' so the
# rest of the pipeline sees a plug type, not 'other'.
RE_MCS = re.compile(r'\bmcs\b|megawatt', re.I)


def connector_type(cn):
    t = text_of(cn, 'connectorType', EI)
    if t in ('other', 'otherCable') and RE_MCS.search(text_of(cn, 'otherConnector', EI) or ''):
        return 'mcs'
    return t


def all_texts(el, tag, ns=EI):
    if el is None:
        return []
    return [ (e.text or '').strip() for e in el.iter(q(ns, tag)) if (e.text or '').strip() ]


def first_pt_text(el):
    if el is None:
        return None
    t = (el.text or '').strip()
    return t or None


def value_of(el):
    """The first non-empty value of a multilingualString, whitespace collapsed."""
    if el is None:
        return None
    for v in el.iter(q(C, 'value')):
        t = ' '.join((v.text or '').split())
        if t:
            return t
    return None


def value_pt(el):
    """O texto em português de um multilingualString, ou o primeiro que houver.
    A descrição do local vem às vezes em en + pt ("underground parking" +
    "parque subterrâneo"); value_of devolveria só o primeiro."""
    if el is None:
        return None
    vals = [(v.get('lang') or '', ' '.join((v.text or '').split())) for v in el.iter(q(C, 'value'))]
    vals = [(lang, t) for lang, t in vals if t]
    for lang, t in vals:
        if lang.startswith('pt'):
            return t
    return vals[0][1] if vals else None


OSM_DAY = {'monday': 'Mo', 'tuesday': 'Tu', 'wednesday': 'We', 'thursday': 'Th',
           'friday': 'Fr', 'saturday': 'Sa', 'sunday': 'Su'}


def hhmm(t):
    """'07:30:00.000' -> '07:30'; o fim do dia (00:00 ou 23:59) passa a 24:00."""
    t = (t or '')[:5]
    return t if len(t) == 5 else None


def operating_hours(el):
    """O horário do local (DATEX II operatingHours) na sintaxe opening_hours do
    OpenStreetMap, para o ohmigo ler um só formato nas duas fontes:
      OpenAllHours                       -> '24/7'
      um período por dia da semana       -> 'Mo-Fr 07:30-21:00; Sa 09:00-13:00'
    Os dias sem período estão fechados ('off'). Um OperatingHoursSpecification
    só com a data de início (sem validPeriod) não diz horário nenhum -> None."""
    if el is None:
        return None
    xsi_type = el.get('{http://www.w3.org/2001/XMLSchema-instance}type') or ''
    if xsi_type.endswith('OpenAllHours'):
        return '24/7'
    days = {}
    for vp in el.iter(q(C, 'validPeriod')):
        ranges = []
        for tp in vp.iter(q(C, 'recurringTimePeriodOfDay')):
            a, b = hhmm(text_of(tp, 'startTimeOfPeriod', C)), hhmm(text_of(tp, 'endTimeOfPeriod', C))
            if a and b:
                if b in ('00:00', '23:59'):
                    b = '24:00'
                ranges.append(f'{a}-{b}')
        for d in all_texts(vp, 'applicableDay', C) or list(OSM_DAY):
            if d in OSM_DAY and ranges:
                days.setdefault(OSM_DAY[d], []).extend(ranges)
    if not days:
        return None
    spec = {d: ','.join(sorted(set(days.get(d, [])))) or 'off' for d in OSM_DAY.values()}
    if set(spec.values()) == {'00:00-24:00'}:
        return '24/7'
    # Dias seguidos com o mesmo horário juntam-se: Mo,Tu,We,Th,Fr -> Mo-Fr.
    order, parts, i = list(OSM_DAY.values()), [], 0
    while i < 7:
        j = i
        while j + 1 < 7 and spec[order[j + 1]] == spec[order[i]]:
            j += 1
        d = order[i] if i == j else f'{order[i]}-{order[j]}'
        parts.append(f'{d} {spec[order[i]]}')
        i = j + 1
    return '; '.join(parts)


def parse_static(path):
    sites = []
    points = []
    ctx = safe_iterparse(path, events=('end',))
    n = 0
    for event, elem in ctx:
        if elem.tag != EI_T + 'energyInfrastructureSite':
            continue
        n += 1
        sid = elem.get('id')
        # The site's own, not the first one inside it (a point's).
        ext_id = first_pt_text(elem.find(q(F, 'externalIdentifier')))
        name = clip_text(value_of(elem.find(q(F, 'name'))), 200)
        last_updated = text_of(elem, 'lastUpdated', F)

        # location
        loc = elem.find(q(F, 'locationReference'))
        lat = lon = postcode = city = country = addr_line = loc_desc = None
        nuts1 = nuts2 = nuts3 = None
        if loc is not None:
            coords = loc.find('.//' + q(LR, 'pointCoordinates'))
            if coords is not None:
                lat = first_pt_text(coords.find(q(LR, 'latitude')))
                lon = first_pt_text(coords.find(q(LR, 'longitude')))
            fl = loc.find('.//' + q(LR, 'facilityLocation'))
            if fl is not None:
                addr = fl.find(q(LE, 'address'))
                if addr is not None:
                    postcode = first_pt_text(addr.find(q(LE, 'postcode')))
                    city = clip_text(value_of(addr.find(q(LE, 'city'))), 200)
                    country = first_pt_text(addr.find(q(LE, 'countryCode')))
                    for al in addr.findall(q(LE, 'addressLine')):
                        if text_of(al, 'type', LE) == 'street':
                            addr_line = clip_text(value_of(al), 300)
                            break
            # "Parque Coberto - Piso -1": onde fica o posto dentro do parque.
            loc_desc = clip_text(value_pt(loc.find('.//' + q(LR, 'locationDescription'))), 300)
            # NUTS
            for na in loc.findall('.//' + q(LR, 'namedArea')):
                nutscode = text_of(na, 'nutsCode', LR)
                ntype = text_of(na, 'nutsCodeType', LR)
                if ntype == 'nuts1Code':
                    nuts1 = nutscode
                elif ntype == 'nuts2Code':
                    nuts2 = nutscode
                elif ntype == 'nuts3Code':
                    nuts3 = nutscode

        # operator
        op = elem.find(q(F, 'operator'))
        op_id = op_name = op_web = op_phone = None
        if op is not None:
            op_id = text_of(op, 'nationalOrganisationNumber', F)
            op_name = clip_text(value_of(op.find(q(F, 'name'))), 200)
            op_web = fit_text(text_of(op, 'linkToGeneralInformation', F), 300)
            op_phone = fit_text(text_of(op, 'telephoneNumber', F), 120)

        hours = fit_text(operating_hours(next(elem.iter(q(F, 'operatingHours')), None)), 400)
        # DATEX II accessibility (wheelChairAccessible, disabilityAccessible...):
        # quase nenhum operador o publica, mas é a fonte oficial.
        access = fit_text('|'.join(sorted({(x.text or '').strip() for x in elem.iter(q(F, 'accessibility')) if (x.text or '').strip()})), 200) or ''
        applicable_vehicles = all_texts(elem, 'applicableForVehicles', EI)
        auth_methods = []
        stations = elem.findall(EI_T + 'energyInfrastructureStation')
        n_points = 0
        station_ids = []
        for st in stations:
            sid_st = st.get('id')
            station_ids.append(sid_st)
            auth_methods += all_texts(st, 'authenticationAndIdentificationMethods', EI)
            # No id or a slash in it: SITE/POINT can't key it.
            pts = [rp for rp in st.findall(EI_T + 'refillPoint') if rp.get('id') and '/' not in rp.get('id')]
            n_points += len(pts)
            for rp in pts:
                rpid = rp.get('id')
                pt_ext = text_of(rp, 'externalIdentifier', F)
                usage = text_of(rp, 'usageType', EI)
                green = text_of(rp, 'isGreenEnergy', EI)
                avail_power = text_of(rp, 'availableChargingPower', EI)

                brands = []
                for b in rp.iter(q(F, 'brandsAccepted')):
                    bt = (b.text or '').strip()
                    if bt:
                        brands.append(bt)

                conns = rp.findall(EI_T + 'connector')
                if not conns:
                    points.append((rpid, pt_ext, sid, ext_id, sid_st, op_id, usage, green,
                                   avail_power, '|'.join(sorted(set(brands))),
                                   None, None, None, None, None, None))
                for cn in conns:
                    points.append((
                        rpid, pt_ext, sid, ext_id, sid_st, op_id, usage, green,
                        avail_power, '|'.join(sorted(set(brands))),
                        connector_type(cn),
                        text_of(cn, 'chargingMode', EI),
                        text_of(cn, 'connectorFormat', EI),
                        text_of(cn, 'maxPowerAtSocket', EI),
                        text_of(cn, 'voltage', EI),
                        text_of(cn, 'maximumCurrent', EI),
                    ))

        sites.append((sid, ext_id, name, last_updated, lat, lon, postcode, city, country,
                      addr_line, nuts1, nuts2, nuts3,
                      op_id, op_name, op_web, op_phone,
                      '|'.join(sorted(set(auth_methods))),
                      '|'.join(sorted(set(applicable_vehicles))),
                      n_points, '|'.join(station_ids), hours, loc_desc, access))
        # clear() alone keeps the element attached to the document root; detach it
        # so iterparse memory stays bounded on the 190 MB XML.
        while elem.getprevious() is not None:
            del elem.getparent()[0]
        if n % 2000 == 0:
            print(f'  static: {n} sites parsed', flush=True)
    print(f'  static: done, {n} sites, {len(points)} point-connector rows')
    return sites, points


# DATEX II refillPointStatus values. Anything else (an empty or missing
# <status> included) becomes 'other', never 'unknown': 'unknown' counts as
# usable (tests/fixtures/datex/README.md).
STATUSES = {'available', 'charging', 'unknown', 'outOfOrder', 'inoperative', 'blocked', 'planned', 'removed'}


def fee_number(v):
    """The fee as a float, or None when it is empty or not a finite number.
    An empty <minimumDeliveryFee/> is no fee, not 0 €."""
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return f if math.isfinite(f) else None


def parse_dynamic(path):
    # data/archiveStatus_latest.json.gz: estado do AmpereArchive em vez do XML do
    # NAP (ver scripts/archive_status.py e NAP_STATUS_SOURCE em fetch_data.sh).
    if path.endswith(('.json', '.json.gz')):
        import archive_status
        return archive_status.parse_dynamic(path)
    # One entry per SITE/POINT, the later one wins (a point can repeat in a site).
    points = {}
    pub_time = None
    site_id = None
    ctx = safe_iterparse(path, events=('start', 'end'))
    n = 0
    for event, elem in ctx:
        if event == 'start':
            # A site with no <reference> must not inherit the previous site's id.
            if elem.tag == EI_T + 'energyInfrastructureSiteStatus':
                site_id = None
            continue
        if elem.tag == q(C, 'publicationTime'):
            # Only the payload's own: a site can carry one too.
            parent = elem.getparent()
            if parent is not None and parent.getparent() is None:
                pub_time = (elem.text or '').strip()
            continue
        # Point ids are only unique within a site (some OPCs publish bare "19",
        # "160"...), so carry the site: its <reference> closes before its points.
        if elem.tag == q(F, 'reference') and elem.getparent().tag == EI_T + 'energyInfrastructureSiteStatus':
            site_id = elem.get('id')
            continue
        if elem.tag != EI_T + 'refillPointStatus':
            continue
        n += 1
        ref = elem.find(q(F, 'reference'))
        pid = ref.get('id') if ref is not None else None
        # No id, no site or a slash in the id: SITE/POINT can't key it.
        if pid and site_id and '/' not in pid:
            status = text_of(elem, 'status', EI)
            if status not in STATUSES:
                status = 'other'
            pricing = []
            for ov in elem.findall(EI_T + 'electricEnergyMixOverride'):
                idx = ov.get('energyMixIndex')
                rates = ov.find(EI_T + 'rates')
                if rates is None:
                    continue
                cur = text_of(rates, 'applicableCurrency', F)
                for pp in rates.findall(F_T + 'energyPricingPolicy') or [rates]:
                    fee = text_of(pp, 'minimumDeliveryFee', EI)
                    if fee_number(fee) is None:
                        continue
                    pricing.append((pid, site_id, idx, text_of(pp, 'pricingPolicy', EI), fee, cur))
            points[(site_id, pid)] = (status, pricing)
        while elem.getprevious() is not None:
            del elem.getparent()[0]
        if n % 5000 == 0:
            print(f'  dynamic: {n} points', flush=True)
    rows_status = [(pid, sid, st, pub_time) for (sid, pid), (st, _) in points.items()]
    rows_pricing = [(*r, pub_time) for _, pr in points.values() for r in pr]
    print(f'  dynamic: done, {len(rows_status)} point statuses, {len(rows_pricing)} pricing rows')
    return rows_status, rows_pricing, pub_time


def keyable(sites, points, rows_status, rows_pricing):
    """The rows without the sites whose id has a "/": SITE/POINT can't key
    them, the same rule the parsers apply to point ids. Done here, for both
    status sources: from the archive, "A/B/1" reads as point "B/1" of site "A"."""
    kept = [s for s in sites if '/' not in (s[0] or '')]
    if len(kept) < len(sites):
        print(f'::warning::nap_etl: {len(sites) - len(kept)} sites with a "/" in the id were left out')
    return (kept, [p for p in points if '/' not in (p[2] or '')],
            *([r for r in rows if '/' not in (r[0] or '') and '/' not in (r[1] or '')]
              for rows in (rows_status, rows_pricing)))


def write_csv(path, header, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    print(f'  wrote {path}: {len(rows)} rows')


def main():
    static_path, dyn_path = sys.argv[1], sys.argv[2]
    # fetch_data.sh em modo arquivo deixa o JSON em vez do XML dinâmico: se o
    # caminho habitual não existe mas o do arquivo sim, usa-se esse. Assim os
    # workflows continuam a passar sempre o mesmo argumento.
    archive_path = 'data/archiveStatus_latest.json.gz'
    if not os.path.exists(dyn_path) and os.path.exists(archive_path):
        dyn_path = archive_path
        print(f'  dinâmico: {dyn_path} (AmpereArchive)')
    outdir = sys.argv[3] if len(sys.argv) > 3 else '.'
    print('Parsing static...')
    sites, points = parse_static(static_path)
    # Locais sem <operator>: o operador do código no EVSE (site_operator.py),
    # aqui à entrada para todos os serviços verem o mesmo; `operator_src` diz
    # se foi publicado ('nap') ou deduzido ('evse').
    sites, points, n_inf = site_operator.fill_csv(sites, points)
    print(f'  operador deduzido pelo EVSE em {n_inf} locais sem <operator>')
    print('Parsing dynamic...')
    rows_status, rows_pricing, pub_time = parse_dynamic(dyn_path)
    # After fill_csv: a site left out still counts when the operator of an
    # EVSE code is worked out.
    sites, points, rows_status, rows_pricing = keyable(sites, points, rows_status, rows_pricing)

    write_csv(f'{outdir}/nap_static_sites.csv',
              ['site_id', 'external_id', 'name', 'last_updated', 'latitude', 'longitude',
               'postcode', 'city', 'country', 'address_line', 'nuts1', 'nuts2', 'nuts3',
               'operator_id', 'operator_name', 'operator_website', 'operator_phone',
               'auth_methods', 'applicable_vehicles', 'n_points', 'station_ids',
               'operating_hours', 'location_description', 'accessibility', 'operator_src'],
              sites)
    write_csv(f'{outdir}/nap_static_points.csv',
              ['point_id', 'point_external_id', 'site_id', 'site_external_id', 'station_id',
               'operator_id', 'usage_type', 'is_green_energy', 'available_charging_power',
               'brands_accepted', 'connector_type', 'charging_mode', 'connector_format',
               'max_power_w', 'voltage', 'max_current'],
              points)
    write_csv(f'{outdir}/nap_dynamic_status.csv',
              ['point_id', 'site_id', 'status', 'snapshot_time'], rows_status)
    write_csv(f'{outdir}/nap_dynamic_pricing.csv',
              ['point_id', 'site_id', 'energy_mix_index', 'pricing_policy', 'min_fee', 'currency',
               'snapshot_time'], rows_pricing)


if __name__ == '__main__':
    main()