#!/usr/bin/env python3
"""Deterministic per-OPC anomaly detection and churn report for Postos PT.

Replaces the legacy LLM-driven anomaly report with a single deterministic
module that combines:
  - NAP static inventory rules (Ohm's law, physical plug/power caps, AC/DC
    mode compatibility, XSD enums, duplicates, counts, eMI3 suffix, metadata)
  - data/nap_static_findings.csv (8a-8d: placeholder V, fake 3-phase, missing/impossible V)
  - data/hardware_findings.csv (800 V class mismatches & voltage diffs vs OSM/catalogue)
  - data/concelho_check.csv (official CAOP district/municipality mismatches)
  - data/nap_dynamic_status.csv (points marked 'removed' still in static inventory)
  - data/site_history.json (AmpereArchive prolonged outages >= 80% down)
  - network-census.json (OPC churn against HEAD or --prev-census)

Always writes `data/opc_report.json` (consumed by `scripts/build_site.py` to
produce `site/data/opc.json`). When `--write-reports` is passed, also writes
reference deliverables under `Agents-outputs/`:
  - `Agents-outputs/anomalias-results.md`
  - `Agents-outputs/anomalias-evidence.csv`
  - `Agents-outputs/anomalias-details.md`
  - `Agents-outputs/opc-anomalies-snapshot.json`

Usage (from repo root):
  python3 scripts/opc_anomalies.py
  python3 scripts/opc_anomalies.py --write-reports
"""
import argparse
import csv
import datetime as dt
import io
import json
import math
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xml_safe import safe_parse_xml  # noqa: E402
import site_operator  # noqa: E402

XS = 'http://www.w3.org/2001/XMLSchema'
XSD_PATH = 'assets/schemas/energyInfrastructure.xsd'

SITES_CSV = 'data/nap_static_sites.csv'
POINTS_CSV = 'data/nap_static_points.csv'
STATIC_FINDINGS_CSV = 'data/nap_static_findings.csv'
HARDWARE_CSV = 'data/hardware_findings.csv'
CONCELHO_CSV = 'data/concelho_check.csv'
DYNAMIC_CSV = 'data/nap_dynamic_status.csv'
HISTORY_JSON = 'data/site_history.json'
MODEL_JSON = 'data/ohmigo_chargers.json'
REGISTRY_CSV = 'data/opc_registry_authority.csv'
CENSUS_FILE = 'network-census.json'

OUT_REPORT_JSON = 'data/opc_report.json'
OUT_DIR = 'Agents-outputs'
OUT_MD = os.path.join(OUT_DIR, 'anomalias-results.md')
OUT_CSV = os.path.join(OUT_DIR, 'anomalias-evidence.csv')
OUT_DETAILS = os.path.join(OUT_DIR, 'anomalias-details.md')
OUT_SNAPSHOT = os.path.join(OUT_DIR, 'opc-anomalies-snapshot.json')

REPO_BLOB = 'https://github.com/CarregaErvilhas/nap-dashboard/blob/main'
REPORT_URL = f'{REPO_BLOB}/Agents-outputs/anomalias-results.md'
EVIDENCE_URL = f'{REPO_BLOB}/Agents-outputs/anomalias-evidence.csv'
DETAILS_URL = f'{REPO_BLOB}/Agents-outputs/anomalias-details.md'

SAMPLE_MAX = 8
MAX_GLOBAL_W = 1_500_000
MAX_DC_V = 1500
PROLONGED_DOWN_PCT = 80.0
OPC_MIN_PTS = 20
OPC_MIN_FRAC = 0.20
ARCHIVE_MAX_AGE_DAYS = 3
# The refresh publisher rejects any file over 20 MB for the whole batch, so the exhaustive
# evidence files stay well under it and are truncated (with a warning) instead.
EVIDENCE_MAX_BYTES = 15_000_000

AC_ONLY_PLUGS = (
    'domestic', 'cee3', 'cee5', 'iec60309x2', 'iec62196t1', 'yazaki',
    'iec62196t2', 'iec62196t3a', 'iec62196t3c',
)
DC_ONLY_PLUGS = (
    'chademo', 'iec62196t1combo', 'iec62196t2combo',
    'pantographtopdown', 'pantographbottomup', 'mcs',
)
AC_MODES = ('mode1', 'mode2', 'mode3')
DC_MODES = ('mode4dc', 'ccs')

# Max plausible power (W) by connector family.
AC_PLUG_CAPS_W = (
    ('domestic', 7_400),
    ('iec62196t1', 20_000),
    ('yazaki', 20_000),
    ('iec62196t3', 25_000),
    ('iec62196t2', 50_000),
    ('cee', 125_000),
    ('iec60309x2', 125_000),
)
DC_PLUG_CAPS_W = (
    ('chademo', 400_000),
    ('iec62196t1combo', 500_000),
    ('iec62196t2combo', 500_000),
    ('tesla', 500_000),
    ('pantograph', 1_500_000),
)

CP7_RE = re.compile(r'^\d{4}-\d{3}$')
UUID_RE = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$', re.I)

# Ordered rule registry: code -> metadata (titles/descriptions in PT for MD;
# site UI renders bilingual PT/EN strings keyed by `code`).
RULES = [
    # CRÍTICO (imp)
    {'code': 'ohm_over', 'sev': 'CRÍTICO', 'kind': 'imp', 'unit': 'conn', 'src': 'nap',
     'title': 'Potência declarada acima da física (sobredeclaração)',
     'rule': '`ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25'},
    {'code': 'power_cap_global', 'sev': 'CRÍTICO', 'kind': 'imp', 'unit': 'conn', 'src': 'nap',
     'title': 'Potência acima do teto físico global (> 1500 kW)',
     'rule': '`max_power_w > 1 500 000 W` ou `available_charging_power > 1 500 000 W`'},
    {'code': 'voltage_impossible', 'sev': 'CRÍTICO', 'kind': 'imp', 'unit': 'conn', 'src': 'nap',
     'title': 'Tensão acima de 1500 V (limite da baixa tensão)',
     'rule': '`voltage > 1500 V`'},
    {'code': 'vi_nonpositive', 'sev': 'CRÍTICO', 'kind': 'imp', 'unit': 'conn', 'src': 'nap',
     'title': 'Tensão, corrente ou potência zero ou negativa',
     'rule': '`voltage <= 0`, `max_current <= 0` ou `max_power_w <= 0`'},
    {'code': 'mode_connector', 'sev': 'CRÍTICO', 'kind': 'imp', 'unit': 'conn', 'src': 'nap',
     'title': 'Conector incompatível com o modo de carga (AC/DC)',
     'rule': 'Tomada só-AC em `mode4DC`/`ccs` ou só-DC em `mode1`/`mode2`/`mode3`'},
    {'code': 'plug_cap_ac', 'sev': 'CRÍTICO', 'kind': 'imp', 'unit': 'conn', 'src': 'nap',
     'title': 'Teto físico da tomada AC excedido',
     'rule': 'Potência declarada excede o máximo físico da família de tomada AC'},
    {'code': 'dup_connector', 'sev': 'CRÍTICO', 'kind': 'imp', 'unit': 'conn', 'src': 'nap',
     'title': 'Conector duplicado no mesmo ponto',
     'rule': 'Chave `(site_id, point_id, connector_type)` repetida'},

    # ALTO (sus)
    {'code': 'dc_800v_class', 'sev': 'ALTO', 'kind': 'sus', 'unit': 'point', 'src': 'hardware',
     'title': 'Classe de tensão DC errada para carros de 800 V',
     'rule': 'NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V'},
    {'code': 'dc_placeholder_v', 'sev': 'ALTO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': 'Tensão predefinida (750 V / 600 V) em conector DC',
     'rule': 'Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)'},
    {'code': 'outside_pt', 'sev': 'ALTO', 'kind': 'sus', 'unit': 'site', 'src': 'caop',
     'title': 'Coordenadas fora dos limites de Portugal',
     'rule': 'Latitude/longitude fora dos retângulos do Continente, dos Açores e da Madeira'},
    {'code': 'nuts_mismatch', 'sev': 'ALTO', 'kind': 'sus', 'unit': 'site', 'src': 'caop',
     'title': 'NUTS1 em desacordo com as coordenadas',
     'rule': '`nuts1` (`PT1`/`PT2`/`PT3`) contradiz a região das coordenadas'},
    {'code': 'enum_invalid', 'sev': 'ALTO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': 'Valor fora dos enums do schema DATEX II 3.3',
     'rule': '`charging_mode`, `connector_type`, `connector_format` ou `usage_type` fora do XSD'},
    {'code': 'removed_in_static', 'sev': 'ALTO', 'kind': 'sus', 'unit': 'point', 'src': 'dynamic',
     'title': 'Ponto marcado `removed` no dinâmico ainda no inventário estático',
     'rule': 'Estado dinâmico `removed` enquanto ativo no inventário estático'},
    {'code': 'caop_district', 'sev': 'ALTO', 'kind': 'sus', 'unit': 'site', 'src': 'caop',
     'title': 'Coordenadas fora do distrito implicado pelo código do posto',
     'rule': 'O polígono oficial da CAOP é de um distrito diferente do indicado pelo código no `site_id`'},

    # MÉDIO (sus)
    {'code': 'ohm_under', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': 'Potência declarada abaixo da física (subdeclaração)',
     'rule': '`ratio = max_power_w / esperada < 0,75`'},
    {'code': 'plug_cap_dc', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': 'Teto de potência da tomada DC excedido',
     'rule': 'Potência declarada acima do limite da família de tomada DC'},
    {'code': 'fake_3p', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': 'Ponto declarado trifásico sem potência trifásica',
     'rule': '`mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`'},
    {'code': 'dc_missing_v', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': 'Conector DC sem tensão declarada',
     'rule': 'Conector DC sem `voltage` numérico positivo'},
    {'code': 'format_mode', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': 'Formato `socket` em carregamento DC',
     'rule': '`connector_format = socket` em `mode4DC` ou `ccs`'},
    {'code': 'caop_concelho', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'site', 'src': 'caop',
     'title': 'Coordenadas noutro concelho do mesmo distrito',
     'rule': 'Polígono oficial CAOP diverge do concelho do código (mesmo distrito)'},
    {'code': 'prolonged_outage', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'site', 'src': 'archive',
     'title': 'Posto com avaria prolongada no AmpereArchive (>= 80%)',
     'rule': 'Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela'},
    {'code': 'counts_mismatch', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'site', 'src': 'nap',
     'title': 'Contagem `n_points` incoerente com os pontos publicados',
     'rule': '`n_points = 0`, sem linhas de ponto ou diferente de `point_id` distintos'},
    {'code': 'emi3_suffix', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'point', 'src': 'nap',
     'title': 'Sufixo de tomada eMI3 diverge do `point_id`',
     'rule': 'Último segmento de `point_external_id` difere do sufixo numérico de `point_id`'},
    {'code': 'point_site_op_mismatch', 'sev': 'MÉDIO', 'kind': 'sus', 'unit': 'point', 'src': 'nap',
     'title': 'Operador do ponto diverge do operador do site',
     'rule': '`operator_id` do ponto difere do `operator_id` do site'},

    # BAIXO (sus)
    {'code': 'missing_operator', 'sev': 'BAIXO', 'kind': 'sus', 'unit': 'site', 'src': 'nap',
     'title': 'Site sem `operator_id` declarado no NAP',
     'rule': '`operator_id` vazio ou nulo no NAP (também quando o site o deduz pelo EVSE)'},
    {'code': 'name_fragmentation', 'sev': 'BAIXO', 'kind': 'sus', 'unit': 'site', 'src': 'nap',
     'title': 'Grafias fragmentadas do nome do operador',
     'rule': 'Mesmo `operator_id` publicado com várias grafias de `operator_name`'},
    {'code': 'usage_missing', 'sev': 'BAIXO', 'kind': 'sus', 'unit': 'conn', 'src': 'nap',
     'title': '`usage_type` em falta',
     'rule': '`usage_type` vazio ou nulo'},
    {'code': 'postcode_format', 'sev': 'BAIXO', 'kind': 'sus', 'unit': 'site', 'src': 'nap',
     'title': 'Código postal fora do formato CP7 ou cidade em falta',
     'rule': '`city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`'},
    {'code': 'metadata_missing', 'sev': 'BAIXO', 'kind': 'sus', 'unit': 'site', 'src': 'nap',
     'title': '`auth_methods` vazio ou `last_updated` inválido',
     'rule': '`auth_methods` vazio ou `last_updated` omisso, futuro ou anterior a 2020'},
    {'code': 'dc_voltage_diff', 'sev': 'BAIXO', 'kind': 'sus', 'unit': 'point', 'src': 'hardware',
     'title': 'Tensão DC difere do OSM na mesma classe',
     'rule': 'Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM'},
]

RULE_META = {r['code']: r for r in RULES}
RULE_ORDER = {r['code']: i for i, r in enumerate(RULES)}

LEGACY_CATEGORY_MAP = {
    'sobre-declaração': 'ohm_over',
    'sub-declaração': 'ohm_under',
}

EVIDENCE_COLS = [
    'operator_id', 'operator_name', 'rule', 'severity', 'source', 'unit',
    'site_external_id', 'point_id', 'evse_id', 'detail', 'detetado_em',
]


def num(val):
    try:
        v = float(val)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(v):
        return None
    return v


def expected_power(v, i, mode):
    """Expected electrical power (W): sqrt(3)*V*I for mode3AC3p, else V*I."""
    v, i = num(v), num(i)
    if v is None or i is None or v <= 0 or i <= 0:
        return None
    if str(mode or '').strip() == 'mode3AC3p':
        return math.sqrt(3) * v * i
    return v * i


def ohm_ratio(v, i, p_w, mode):
    """Return (expected_w, declared_w / expected_w) or (None, None)."""
    exp = expected_power(v, i, mode)
    dec = num(p_w)
    if exp is None or exp <= 0 or dec is None or dec <= 0:
        return None, None
    return exp, dec / exp


def enums_from_xsd(path=XSD_PATH):
    if not os.path.exists(path):
        return {}
    tree = safe_parse_xml(path)
    out = {}
    for el in tree.iter('{%s}simpleType' % XS):
        vals = [e.get('value') for e in el.iter('{%s}enumeration' % XS) if e.get('value')]
        if vals:
            out[el.get('name')] = set(vals)
    return out


def pt_region(lon, lat):
    lo, la = num(lon), num(lat)
    if lo is None or la is None:
        return 'no_coords'
    if -9.8 < lo < -5.5 and 36.5 < la < 42.5:
        return 'mainland'
    if -32 < lo < -24 and 36.5 < la < 40:
        return 'azores'
    if -17.5 < lo < -16 and 32 < la < 33.5:
        return 'madeira'
    return 'OUTSIDE'


def is_dc_plug(connector_type):
    ct = str(connector_type or '').strip().lower()
    return any(ct.startswith(p) for p in DC_ONLY_PLUGS)


def is_ac_plug(connector_type):
    if is_dc_plug(connector_type):
        return False
    ct = str(connector_type or '').strip().lower()
    return any(ct.startswith(p) for p in AC_ONLY_PLUGS)


def plug_cap(connector_type, caps):
    ct = str(connector_type or '').strip().lower()
    for prefix, cap_w in caps:
        if ct.startswith(prefix):
            return cap_w
    return None


def fmt_kw(w):
    kw = w / 1000.0
    if abs(kw - round(kw)) < 0.005:
        return f'{int(round(kw))} kW'
    return f'{kw:.2f} kW'.replace('.', ',')


def fmt_num(x, dec=2):
    return f'{x:.{dec}f}'.replace('.', ',')


def _read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh))


def _csv_has_columns(path, cols):
    """True when `path` exists and its header has every column in `cols` (rows not required)."""
    if not os.path.exists(path):
        return False
    with open(path, encoding='utf-8', newline='') as fh:
        header = next(csv.reader(fh), None) or []
    return all(c in header for c in cols)


def _load_oop_map(path=MODEL_JSON):
    """Map site external code -> olh'o'posto id (from data/ohmigo_chargers.json)."""
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return {}
    out = {}
    for s in doc.get('sites') or []:
        code = (s.get('code') or '').strip()
        sid = (s.get('id') or '').strip()
        if code and sid:
            out[code] = sid
    return out


def _norm_name(s):
    return re.sub(r'[^a-z0-9]', '', str(s or '').lower())


def _load_prev_census(prev_path=None):
    if prev_path:
        try:
            with open(prev_path, encoding='utf-8') as fh:
                return json.load(fh)
        except (OSError, ValueError):
            return None
    try:
        r = subprocess.run(
            ['git', 'show', f'HEAD:{CENSUS_FILE}'],
            capture_output=True, text=True, check=False,
        )
        if r.returncode == 0 and r.stdout.strip():
            return json.loads(r.stdout)
    except (OSError, ValueError):
        pass
    return None


def compute_churn(opc_counts, prev_census):
    """Compute OPC churn (new, left, growth, drop, rename) vs previous network-census.json."""
    if not prev_census or not isinstance(prev_census.get('opcs'), dict):
        return {'since': None, 'items': []}
    since = prev_census.get('snapshot_date') or '?'
    prev_opcs = prev_census['opcs']

    gone = {}
    new = {}
    items = []

    for oid, cur in opc_counts.items():
        if not oid or oid == 'SEM_OPC':
            continue
        p = prev_opcs.get(oid)
        if p is None:
            new[oid] = cur
        else:
            p_pts = int(p.get('points') or 0)
            c_pts = int(cur['points'])
            p_sites = int(p.get('sites') or 0)
            c_sites = int(cur['sites'])
            delta = c_pts - p_pts
            if p_pts > 0 and abs(delta) >= OPC_MIN_PTS and abs(delta) / p_pts >= OPC_MIN_FRAC:
                state = 'growth' if delta > 0 else 'drop'
                items.append({
                    'id': oid,
                    'name': cur['name'],
                    'state': state,
                    'sites_prev': p_sites,
                    'sites_now': c_sites,
                    'points_prev': p_pts,
                    'points_now': c_pts,
                    'note': f'{delta:+d} ({delta * 100 / p_pts:+.0f}%)',
                })

    for oid, p in prev_opcs.items():
        if not oid or oid == 'SEM_OPC':
            continue
        if oid not in opc_counts:
            gone[oid] = p

    # Match departed vs new by normalized name -> probable rename
    new_by_norm = {}
    for oid, cur in new.items():
        nn = _norm_name(cur.get('name'))
        if len(nn) >= 4:
            new_by_norm.setdefault(nn, []).append(oid)

    matched_gone = set()
    matched_new = set()
    for g_oid, g in sorted(gone.items()):
        gn = _norm_name(g.get('name'))
        cands = [n_oid for n_oid in new_by_norm.get(gn, []) if n_oid not in matched_new]
        if cands:
            n_oid = cands[0]
            cur = new[n_oid]
            matched_gone.add(g_oid)
            matched_new.add(n_oid)
            items.append({
                'id': n_oid,
                'name': cur['name'],
                'state': 'rename',
                'sites_prev': int(g.get('sites') or 0),
                'sites_now': int(cur['sites']),
                'points_prev': int(g.get('points') or 0),
                'points_now': int(cur['points']),
                'note': f'{g_oid} -> {n_oid}',
            })

    for oid in sorted(new):
        if oid in matched_new:
            continue
        cur = new[oid]
        items.append({
            'id': oid,
            'name': cur['name'],
            'state': 'new',
            'sites_prev': 0,
            'sites_now': int(cur['sites']),
            'points_prev': 0,
            'points_now': int(cur['points']),
            'note': '',
        })

    for oid in sorted(gone):
        if oid in matched_gone:
            continue
        g = gone[oid]
        items.append({
            'id': oid,
            'name': g.get('name') or '',
            'state': 'left',
            'sites_prev': int(g.get('sites') or 0),
            'sites_now': 0,
            'points_prev': int(g.get('points') or 0),
            'points_now': 0,
            'note': '',
        })

    order = {'new': 0, 'left': 1, 'rename': 2, 'drop': 3, 'growth': 4}
    items.sort(key=lambda x: (order.get(x['state'], 9), -abs(x['points_now'] - x['points_prev']), x['id']))
    return {'since': since, 'items': items}


def _previous_dates(path):
    """Return {(operator_id, site_external_id, point_id, rule): [dates desc]}."""
    if not os.path.exists(path):
        return {}
    prev = {}
    try:
        with open(path, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                d = (r.get('detetado_em') or '').strip()
                if not d:
                    continue
                rule = (r.get('rule') or r.get('categoria') or '').strip()
                rule = LEGACY_CATEGORY_MAP.get(rule, rule)
                key = (
                    (r.get('operator_id') or '').strip(),
                    (r.get('site_external_id') or '').strip(),
                    (r.get('point_id') or '').strip(),
                    rule,
                )
                prev.setdefault(key, []).append(d)
    except OSError:
        return {}
    for ds in prev.values():
        ds.sort(reverse=True)
    return prev


def _emi3_mismatch(evse_id, point_id):
    """True when EVSE ID socket suffix disagrees with point_id numeric suffix."""
    ev = str(evse_id or '').strip()
    pid = str(point_id or '').strip()
    if not ev or not pid or UUID_RE.match(pid):
        return False
    if '*' not in ev:
        return False
    ev_last = ev.rsplit('*', 1)[-1].strip()
    if not ev_last.isdigit() or len(ev_last) > 2:
        return False
    m = re.search(r'(\d+)$', pid)
    if not m:
        return False
    pid_num = m.group(1)
    # Only compare when point_id has a separator before the socket suffix or is bare digits
    if len(pid_num) > 2 and pid != pid_num:
        return False
    return int(ev_last) != int(pid_num)


def analyze(
    sites_csv=SITES_CSV,
    points_csv=POINTS_CSV,
    xsd_path=XSD_PATH,
    static_findings_csv=STATIC_FINDINGS_CSV,
    hardware_csv=HARDWARE_CSV,
    concelho_csv=CONCELHO_CSV,
    dynamic_csv=DYNAMIC_CSV,
    history_json=HISTORY_JSON,
    model_json=MODEL_JSON,
    prev_census_path=None,
    now_utc=None,
):
    """Run all deterministic anomaly checks and return structured report dict + evidence rows."""
    for req in (sites_csv, points_csv):
        if not os.path.exists(req):
            raise FileNotFoundError(f'Missing required static CSV: {req}')
    sites = _read_csv(sites_csv)
    points = _read_csv(points_csv)
    if not sites and not points:
        raise ValueError(f'No rows in static CSVs: {sites_csv}, {points_csv}')

    now = now_utc or dt.datetime.now(dt.timezone.utc)
    day = now.strftime('%F')
    enums = enums_from_xsd(xsd_path)
    oop_map = _load_oop_map(model_json)

    sources = ['nap']
    site_by_id = {}
    site_by_ext = {}
    names_by_op = defaultdict(Counter)
    sites_by_op = defaultdict(list)

    for s in sites:
        sid = (s.get('site_id') or '').strip()
        ext = (s.get('external_id') or '').strip()
        oid = (s.get('operator_id') or '').strip() or 'SEM_OPC'
        oname = (s.get('operator_name') or '').strip()
        s['_oid'] = oid
        if sid:
            site_by_id[sid] = s
        if ext:
            site_by_ext[ext] = s
        if oname:
            names_by_op[oid][oname] += 1
        sites_by_op[oid].append(s)

    op_name = {}
    for oid, cnt in names_by_op.items():
        op_name[oid] = cnt.most_common(1)[0][0]
    op_name.setdefault('SEM_OPC', 'Sem OPC no NAP')

    # Points grouped by operator and site
    points_by_op = defaultdict(list)
    distinct_pts_by_op = defaultdict(set)
    pts_per_site = defaultdict(set)
    site_has_rows = set()

    for idx, p in enumerate(points):
        sid = (p.get('site_id') or '').strip()
        pid = (p.get('point_id') or '').strip()
        site_rec = site_by_id.get(sid)
        oid = (p.get('operator_id') or '').strip() or (site_rec['_oid'] if site_rec else 'SEM_OPC')
        p['_oid'] = oid
        p['_row_idx'] = idx
        p['_site_ext'] = (p.get('site_external_id') or '').strip() or (site_rec.get('external_id', '').strip() if site_rec else '')
        points_by_op[oid].append(p)
        if sid and pid:
            distinct_pts_by_op[oid].add((sid, pid))
            pts_per_site[sid].add(pid)
        if sid:
            site_has_rows.add(sid)

    all_op_ids = sorted(set(sites_by_op) | set(points_by_op))

    # Finding collector per OPC -> per rule -> list of finding records
    # Record: (sort_key, entity_key, site_ext, point_id, evse_id, detail, member_keys)
    findings = defaultdict(lambda: defaultdict(list))

    def add_finding(oid, code, entity_key, site_ext, point_id='', evse_id='', detail='', sort_val=0.0, member_keys=None):
        findings[oid][code].append((sort_val, entity_key, site_ext, point_id, evse_id, detail, member_keys))

    # --- 1. Connector-level checks on NAP points ---
    dup_rows = defaultdict(list)
    for p in points:
        sid = (p.get('site_id') or '').strip()
        pid = (p.get('point_id') or '').strip()
        ct = (p.get('connector_type') or '').strip()
        if sid and pid and ct:
            dup_rows[(sid, pid, ct)].append((p['_oid'], f'row:{p["_row_idx"]}'))

    dup_emitted = set()
    for p in points:
        oid = p['_oid']
        sid = (p.get('site_id') or '').strip()
        pid = (p.get('point_id') or '').strip()
        sext = p['_site_ext']
        evse = (p.get('point_external_id') or '').strip()
        ct = (p.get('connector_type') or '').strip()
        cm = (p.get('charging_mode') or '').strip()
        cf = (p.get('connector_format') or '').strip()
        ut = (p.get('usage_type') or '').strip()
        row_key = f'row:{p["_row_idx"]}'
        pt_key = f'pt:{sid}/{pid}'

        v = num(p.get('voltage'))
        i = num(p.get('max_current'))
        pw = num(p.get('max_power_w'))
        avail_pw = num(p.get('available_charging_power'))

        # Ohm's law
        exp, ratio = ohm_ratio(v, i, pw, cm)
        if ratio is not None:
            if ratio > 1.25:
                add_finding(
                    oid, 'ohm_over', row_key, sext, pid, evse,
                    f'{ct or "?"} {cm or "?"}: {v:g} V / {i:g} A / {fmt_kw(pw)} (ratio {fmt_num(ratio)})',
                    sort_val=-ratio,
                )
            elif ratio < 0.75:
                add_finding(
                    oid, 'ohm_under', row_key, sext, pid, evse,
                    f'{ct or "?"} {cm or "?"}: {v:g} V / {i:g} A / {fmt_kw(pw)} (ratio {fmt_num(ratio)})',
                    sort_val=ratio,
                )

        # Global power cap
        if (pw is not None and pw > MAX_GLOBAL_W) or (avail_pw is not None and avail_pw > MAX_GLOBAL_W):
            bad_w = max(x for x in (pw, avail_pw) if x is not None)
            add_finding(
                oid, 'power_cap_global', row_key, sext, pid, evse,
                f'{ct or "?"}: {fmt_kw(bad_w)} (> 1500 kW)',
                sort_val=-bad_w,
            )

        # Impossible voltage
        if v is not None and v > MAX_DC_V:
            add_finding(
                oid, 'voltage_impossible', row_key, sext, pid, evse,
                f'{ct or "?"}: {v:g} V (> {MAX_DC_V} V)',
                sort_val=-v,
            )

        # Non-positive V/I/P
        if (v is not None and v <= 0) or (i is not None and i <= 0) or (pw is not None and pw <= 0):
            add_finding(
                oid, 'vi_nonpositive', row_key, sext, pid, evse,
                f'V={p.get("voltage") or "?"} I={p.get("max_current") or "?"} P={p.get("max_power_w") or "?"}',
            )

        # Mode vs connector AC/DC compatibility
        cm_low = cm.lower()
        if cm_low and ct:
            if is_ac_plug(ct) and cm_low in DC_MODES:
                add_finding(oid, 'mode_connector', row_key, sext, pid, evse, f'{ct} em {cm}')
            elif is_dc_plug(ct) and cm_low.startswith(AC_MODES):
                add_finding(oid, 'mode_connector', row_key, sext, pid, evse, f'{ct} em {cm}')

        # Physical plug caps
        if pw is not None and pw > 0 and ct:
            if is_ac_plug(ct):
                ac_cap = plug_cap(ct, AC_PLUG_CAPS_W)
                if ac_cap is not None and pw > ac_cap:
                    add_finding(
                        oid, 'plug_cap_ac', row_key, sext, pid, evse,
                        f'{ct}: {fmt_kw(pw)} > teto AC {fmt_kw(ac_cap)}',
                        sort_val=-(pw - ac_cap),
                    )
            elif is_dc_plug(ct) or ct.lower().startswith('tesla'):
                dc_cap = plug_cap(ct, DC_PLUG_CAPS_W)
                if dc_cap is not None and pw > dc_cap:
                    add_finding(
                        oid, 'plug_cap_dc', row_key, sext, pid, evse,
                        f'{ct}: {fmt_kw(pw)} > teto DC {fmt_kw(dc_cap)}',
                        sort_val=-(pw - dc_cap),
                    )

        # Duplicate connector
        dkey = (sid, pid, ct)
        if sid and pid and ct and len(dup_rows[dkey]) > 1 and (dkey, oid) not in dup_emitted:
            dup_emitted.add((dkey, oid))
            # Each member row is credited to its own OPC; one evidence record per OPC.
            add_finding(
                oid, 'dup_connector', f'dup:{sid}/{pid}/{ct}', sext, pid, evse,
                f'{ct} repetido {len(dup_rows[dkey])}x no ponto',
                sort_val=-len(dup_rows[dkey]),
                member_keys=[k for o, k in dup_rows[dkey] if o == oid],
            )

        # Fake 3-phase (mirrors nap_static_checks 8b)
        if cm == 'mode3AC3p' and v in (230.0, 240.0) and pw is not None and 1 <= pw < 11_000:
            add_finding(
                oid, 'fake_3p', row_key, sext, pid, evse,
                f'{fmt_kw(pw)} a {v:g} V em mode3AC3p',
            )

        # DC placeholder / missing voltage (mirrors nap_static_checks 8a/8c)
        if is_dc_plug(ct):
            if v in (750.0, 600.0):
                add_finding(oid, 'dc_placeholder_v', row_key, sext, pid, evse, f'{ct}: {int(v)} V')
            elif v is None or v <= 0:
                add_finding(oid, 'dc_missing_v', row_key, sext, pid, evse, f'{ct}: sem tensão')

        # Socket format on DC
        if cf == 'socket' and cm_low in DC_MODES:
            add_finding(oid, 'format_mode', row_key, sext, pid, evse, f'socket em {cm}')

        # XSD enums
        if enums:
            bad_enums = []
            for col, ename in (
                ('charging_mode', 'ChargingModeEnum'),
                ('connector_type', 'ConnectorTypeEnum'),
                ('connector_format', 'ConnectorFormatTypeEnum'),
                ('usage_type', 'ChargingPointUsageTypeEnum'),
            ):
                val = (p.get(col) or '').strip()
                if val and ename in enums and val not in enums[ename]:
                    bad_enums.append(f'{col}={val}')
            if bad_enums:
                add_finding(oid, 'enum_invalid', row_key, sext, pid, evse, ', '.join(bad_enums))

        # usage_type missing
        if not ut:
            add_finding(oid, 'usage_missing', row_key, sext, pid, evse, f'{ct or "?"}: usage_type vazio')

        # Point vs site operator_id mismatch
        p_op = (p.get('operator_id') or '').strip()
        s_rec = site_by_id.get(sid)
        s_op = (s_rec.get('operator_id') or '').strip() if s_rec else ''
        if p_op and s_op and p_op != s_op:
            add_finding(
                oid, 'point_site_op_mismatch', pt_key, sext, pid, evse,
                f'ponto={p_op} != site={s_op}',
            )

        # eMI3 suffix vs point_id
        if _emi3_mismatch(evse, pid):
            add_finding(oid, 'emi3_suffix', pt_key, sext, pid, evse, f'{evse} vs {pid}')

    # --- 2. Site-level checks ---
    now_iso = now.isoformat()
    for s in sites:
        oid = s['_oid']
        sid = (s.get('site_id') or '').strip()
        sext = (s.get('external_id') or '').strip() or sid
        skey = f'site:{sid or sext}'

        # Missing operator_id. A site whose operator nap_etl.py inferred from the
        # EVSE code (site_operator.py, operator_src 'evse') still lacks it in the
        # NAP: the finding stays, now under the operator it belongs to.
        if oid == 'SEM_OPC' or (s.get('operator_src') or '').strip() == 'evse':
            add_finding(oid, 'missing_operator', skey, sext, detail=s.get('name') or sext)

        # Name fragmentation (flag non-modal spellings)
        if oid != 'SEM_OPC' and len(names_by_op[oid]) > 1:
            oname = (s.get('operator_name') or '').strip()
            if oname and oname != op_name[oid]:
                add_finding(
                    oid, 'name_fragmentation', skey, sext,
                    detail=f'«{oname}» (modal: «{op_name[oid]}»)',
                )

        # Coordinates & NUTS1
        reg = pt_region(s.get('longitude'), s.get('latitude'))
        if reg == 'OUTSIDE':
            add_finding(
                oid, 'outside_pt', skey, sext,
                detail=f'lat={s.get("latitude")} lon={s.get("longitude")}',
            )
        nuts1 = (s.get('nuts1') or '').strip()
        if reg != 'no_coords' and nuts1:
            if ((nuts1 == 'PT2' and reg != 'azores')
                    or (nuts1 == 'PT3' and reg != 'madeira')
                    or (nuts1 == 'PT1' and reg in ('azores', 'madeira'))):
                add_finding(oid, 'nuts_mismatch', skey, sext, detail=f'nuts1={nuts1} vs {reg}')

        # Counts mismatch
        n_dec = num(s.get('n_points'))
        n_real = len(pts_per_site.get(sid, set()))
        if sid not in site_has_rows or n_dec == 0 or (n_dec is not None and int(n_dec) != n_real):
            add_finding(
                oid, 'counts_mismatch', skey, sext,
                detail=f'n_points={s.get("n_points") or "?"} vs reais={n_real}',
            )

        # Postcode / city
        city = (s.get('city') or '').strip()
        pc = (s.get('postcode') or '').strip()
        if not city or not pc or not CP7_RE.match(pc):
            add_finding(
                oid, 'postcode_format', skey, sext,
                detail=f'city={city or "—"} postcode={pc or "—"}',
            )

        # Metadata (auth_methods / last_updated)
        auth = (s.get('auth_methods') or '').strip()
        lu = (s.get('last_updated') or '').strip()
        bad_lu = not lu or lu[:4] < '2020' or lu > now_iso
        if not auth or bad_lu:
            reasons = []
            if not auth:
                reasons.append('auth_methods vazio')
            if bad_lu:
                reasons.append(f'last_updated={lu or "—"}')
            add_finding(oid, 'metadata_missing', skey, sext, detail=', '.join(reasons))

    # --- 3. Hardware checks (OSM + catalogue 800 V) ---
    hw_rows = _read_csv(hardware_csv)
    # hardware_checks.py writes the header even when it finds nothing, so a header-only file is
    # a successful clean scan (comparable); a missing file or foreign header is an unavailable one.
    if _csv_has_columns(hardware_csv, ('check', 'site', 'point')):
        sources.append('hardware')
        seen_hw = set()
        for r in hw_rows:
            chk = (r.get('check') or '').strip()
            if chk not in ('classe_errada', 'valor_diferente'):
                continue
            code = 'dc_800v_class' if chk == 'classe_errada' else 'dc_voltage_diff'
            raw_site = (r.get('site') or '').strip()
            pid = (r.get('point') or '').strip()
            s_rec = site_by_id.get(raw_site) or site_by_ext.get(raw_site)
            oid = s_rec['_oid'] if s_rec else 'SEM_OPC'
            sext = (s_rec.get('external_id') or '').strip() if s_rec else raw_site
            # Internal site id, so the key matches the NAP-side findings for the same point.
            ikey = (s_rec.get('site_id') or '').strip() if s_rec else ''
            ikey = ikey or raw_site
            key = (code, ikey, pid)
            if key in seen_hw:
                continue
            seen_hw.add(key)
            add_finding(
                oid, code, f'pt:{ikey}/{pid}', sext, pid,
                detail=(r.get('evidence') or f'NAP {r.get("nap_v")} V vs OSM {r.get("osm_v")} V').strip(),
            )

    # --- 4. CAOP concelho checks ---
    caop_rows = _read_csv(concelho_csv)
    if caop_rows:
        sources.append('caop')
        for r in caop_rows:
            sid = (r.get('site_id') or '').strip()
            c_real = (r.get('conc_real') or '').strip()
            c_code = (r.get('conc_code') or '').strip()
            d_real = (r.get('dist_real') or '').strip()
            d_code = (r.get('dist_code') or '').strip()
            if not c_real or not c_code or c_real == c_code:
                continue
            s_rec = site_by_id.get(sid)
            oid = s_rec['_oid'] if s_rec else 'SEM_OPC'
            sext = (s_rec.get('external_id') or '').strip() if s_rec else sid
            km = (r.get('km') or '').strip()
            if d_real and d_code and d_real != d_code:
                add_finding(
                    oid, 'caop_district', f'site:{sid}', sext,
                    detail=f'{c_code} ({d_code}) -> {c_real} ({d_real})' + (f' ({km} km)' if km else ''),
                )
            else:
                add_finding(
                    oid, 'caop_concelho', f'site:{sid}', sext,
                    detail=f'{c_code} -> {c_real}' + (f' ({km} km)' if km else ''),
                )

    # --- 5. Dynamic status ('removed' still in static) ---
    dyn_rows = _read_csv(dynamic_csv)
    if dyn_rows:
        sources.append('dynamic')
        static_pts = {(p.get('site_id', '').strip(), p.get('point_id', '').strip()): p for p in points}
        seen_rem = set()
        for r in dyn_rows:
            if (r.get('status') or '').strip() != 'removed':
                continue
            sid = (r.get('site_id') or '').strip()
            pid = (r.get('point_id') or '').strip()
            if (sid, pid) in static_pts and (sid, pid) not in seen_rem:
                seen_rem.add((sid, pid))
                p = static_pts[(sid, pid)]
                add_finding(
                    p['_oid'], 'removed_in_static', f'pt:{sid}/{pid}',
                    p['_site_ext'], pid, (p.get('point_external_id') or '').strip(),
                    detail='status=removed no feed dinâmico',
                )

    # --- 6. AmpereArchive prolonged outages ---
    if os.path.exists(history_json):
        try:
            with open(history_json, encoding='utf-8') as fh:
                hist = json.load(fh)
        except (OSError, ValueError):
            hist = {}
        cov = hist.get('coverage') if isinstance(hist, dict) and isinstance(hist.get('coverage'), dict) else {}
        end = str(cov.get('end') or '')[:10]
        try:
            fresh = (now.date() - dt.date.fromisoformat(end)).days <= ARCHIVE_MAX_AGE_DAYS
        except ValueError:
            fresh = False
        # A cached copy from an earlier run (archive step failed) is not a current observation.
        if hist and fresh:
            sources.append('archive')
            site_map = hist.get('sites') if isinstance(hist.get('sites'), dict) else hist
            cov_days = (hist.get('coverage') or {}).get('days', '?') if isinstance(hist.get('coverage'), dict) else '?'
            for sid, info in site_map.items():
                if not isinstance(info, dict):
                    continue
                down = num(info.get('down'))
                if down is not None and down >= PROLONGED_DOWN_PCT:
                    s_rec = site_by_id.get(sid)
                    if not s_rec:
                        continue
                    sext = (s_rec.get('external_id') or '').strip() or sid
                    days_obs = info.get('days', cov_days)
                    add_finding(
                        s_rec['_oid'], 'prolonged_outage', f'site:{sid}', sext,
                        detail=f'{fmt_num(down, 1)}% avariado em {days_obs} dias',
                        sort_val=-down,
                    )

    # --- Build per-OPC summaries & evidence rows ---
    prev_dates = _previous_dates(OUT_CSV)
    # keyed like the evidence: external_id, else site_id
    inferred = {(s.get('external_id') or '').strip() or (s.get('site_id') or '').strip():
                ((s.get('operator_id') or '').strip(), (s.get('operator_name') or '').strip())
                for s in sites if (s.get('operator_src') or '').strip() == 'evse'}
    opcs_out = []
    evidence_rows = []
    census_counts = {}

    # Build census counts matching network_news.py (unique external_id sites,
    # points with a max_power_w, zero included, no empty/SEM_OPC key): the
    # previous census comes from there, so both sides count the same points.
    census_sites = {}
    for s in sites:
        ext = (s.get('external_id') or '').strip()
        if not ext or ext in census_sites:
            continue
        census_sites[ext] = (
            (s.get('operator_id') or '').strip(),
            (s.get('operator_name') or '').strip(),
        )
    census_pts_by_site = defaultdict(set)
    for p in points:
        if num(p.get('max_power_w')) is None:
            continue
        sext = p['_site_ext']
        sid = (p.get('site_id') or '').strip()
        pid = (p.get('point_id') or '').strip()
        if sext and sid and pid:
            census_pts_by_site[sext].add((sid, pid))
    census_counts = {}
    for ext, (c_oid, c_oname) in census_sites.items():
        if not c_oid:
            continue
        c = census_counts.setdefault(c_oid, {'name': c_oname or op_name.get(c_oid, c_oid), 'sites': 0, 'points': 0})
        c['sites'] += 1
        c['points'] += len(census_pts_by_site.get(ext, set()))
        if not c['name'] and c_oname:
            c['name'] = c_oname

    for oid in all_op_ids:
        n_sites = len(sites_by_op[oid])
        n_points = len(distinct_pts_by_op[oid])
        n_conns = len(points_by_op[oid])
        name = op_name.get(oid, oid)

        op_findings = findings.get(oid, {})
        imp_entities = set()
        sus_entities = set()
        rules_list = []

        for meta in RULES:
            code = meta['code']
            recs = op_findings.get(code)
            if not recs:
                continue
            # Deduplicate by entity_key keeping best sort_val
            by_ent = {}
            for rec in recs:
                ekey = rec[1]
                if ekey not in by_ent or rec[0] < by_ent[ekey][0]:
                    by_ent[ekey] = rec
            uniq = sorted(by_ent.values(), key=lambda x: (x[0], x[2], x[3]))

            target_set = imp_entities if meta['kind'] == 'imp' else sus_entities
            for u in uniq:
                mkeys = u[6]
                if mkeys:
                    target_set.update((meta['unit'], mk) for mk in mkeys)
                else:
                    target_set.add((meta['unit'], u[1]))

            denom = {'conn': n_conns, 'point': n_points, 'site': n_sites}[meta['unit']]
            samples = []
            for _, _, sext, pid, evse, detail, _ in uniq[:SAMPLE_MAX]:
                samples.append({
                    'site': sext,
                    'evse': evse or pid,
                    'oop': oop_map.get(sext),
                    'detail': detail,
                })

            rules_list.append({
                'code': code,
                'sev': meta['sev'],
                'src': meta['src'],
                'unit': meta['unit'],
                'n': len(uniq),
                'tot': denom,
                'samples': samples,
            })

            for _, _, sext, pid, evse, detail, _ in uniq:
                ds = prev_dates.get((oid, sext, pid, code))
                if not ds and sext in inferred:
                    # registado antes sob "sem OPC", quando o operador não era deduzido
                    ds = prev_dates.get(('SEM_OPC', sext, pid, code))
                evidence_rows.append({
                    'operator_id': oid,
                    'operator_name': name,
                    'rule': code,
                    'severity': meta['sev'],
                    'source': meta['src'],
                    'unit': meta['unit'],
                    'site_external_id': sext,
                    'point_id': pid,
                    'evse_id': evse,
                    'detail': detail,
                    'detetado_em': ds.pop() if ds else day,
                })

        opcs_out.append({
            'id': oid,
            'name': name,
            'sites': n_sites,
            'points': n_points,
            'conns': n_conns,
            'imp': len(imp_entities),
            'sus': len(sus_entities),
            'anchor': f'opc-{oid}',
            'findings': rules_list,
        })

    opcs_out.sort(key=lambda o: (-o['imp'], -o['sus'], o['id']))

    # Snapshot timestamp from sites.last_updated
    lu_vals = [s.get('last_updated') or '' for s in sites if s.get('last_updated')]
    snapshot = max(lu_vals) if lu_vals else day

    # Locais com operador deduzido pelo EVSE já estavam no censo anterior sem
    # operador: contam no deduzido também lá (como em network_news.py).
    prev_census = _load_prev_census(prev_census_path)
    if prev_census and isinstance(prev_census.get('opcs'), dict):
        prev_census = dict(prev_census, opcs=site_operator.carry_inferred(
            prev_census['opcs'], prev_census.get('sites'), inferred))
    churn = compute_churn(census_counts, prev_census)

    report = {
        'schema': 2,
        'date': day,
        'snapshot': snapshot,
        'sources': sources,
        'url': REPORT_URL,
        'evidence_url': EVIDENCE_URL,
        'details_url': DETAILS_URL,
        'totals': {
            'sites': len(sites),
            'points': sum(len(v) for v in distinct_pts_by_op.values()),
            'conns': len(points),
            'opcs': len([o for o in opcs_out if o['id'] != 'SEM_OPC']),
            'imp': sum(o['imp'] for o in opcs_out),
            'sus': sum(o['sus'] for o in opcs_out),
        },
        'churn': churn,
        'opcs': opcs_out,
    }
    return report, evidence_rows


def _render_results_md(report):
    tot = report['totals']
    lines = [
        f"# Anomalias — dados multi-fonte ({report['date']}, snapshot {report['snapshot']})",
        '',
        f"Gerado deterministicamente por `scripts/opc_anomalies.py` a partir das fontes ativas: "
        f"`{', '.join(report['sources'])}`. "
        f"Totais: **{tot['sites']} sites**, **{tot['points']} pontos distintos** ({tot['conns']} conectores), "
        f"**{tot['opcs']} OPCs**, **{tot['imp']} entidades impossíveis** e **{tot['sus']} suspeitas**. "
        f"Evidência completa em [anomalias-evidence.csv](./anomalias-evidence.csv) e "
        f"[anomalias-details.md](./anomalias-details.md).",
        '',
        '## Resumo por OPC',
        '',
        '| OPC (id — nome) | sites | pontos | impossíveis | suspeitos | categorias |',
        '|---|---|---|---|---|---|',
    ]
    for o in report['opcs']:
        cats = ', '.join(f['code'] for f in o['findings'][:6])
        if len(o['findings']) > 6:
            cats += f' (+{len(o["findings"]) - 6})'
        nm = o['name'].replace('|', '\\|')
        lines.append(f"| {o['id']} — {nm} | {o['sites']} | {o['points']} | {o['imp']} | {o['sus']} | {cats} |")

    with_findings = [o for o in report['opcs'] if o['findings']]
    lines.extend(['', '<a id="indice"></a>', '', '## Índice', ''])
    for o in with_findings:
        sev_cnt = Counter(f['sev'] for f in o['findings'])
        badge = ', '.join(f'{sev_cnt[s]} {s}' for s in ('CRÍTICO', 'ALTO', 'MÉDIO', 'BAIXO') if sev_cnt[s])
        lines.append(f"- [{o['id']} — {o['name']} ({o['sites']} sites, {o['points']} pontos)](#{o['anchor']}) · {badge}")

    for idx, o in enumerate(with_findings):
        sev_cnt = Counter(f['sev'] for f in o['findings'])
        badge = ', '.join(f'{sev_cnt[s]} {s}' for s in ('CRÍTICO', 'ALTO', 'MÉDIO', 'BAIXO') if sev_cnt[s])
        open_attr = ' open' if idx < 5 else ''
        lines.extend([
            '',
            f'<a id="{o["anchor"]}"></a>',
            '',
            f'<details{open_attr}>',
            f'<summary><b>{o["id"]} — {o["name"]} ({o["sites"]} sites, {o["points"]} pontos)</b> · {badge}</summary>',
            '',
        ])
        for f in o['findings']:
            meta = RULE_META[f['code']]
            pct = (100.0 * f['n'] / f['tot']) if f['tot'] else 0.0
            ex = ', '.join(f"`{s['evse'] or s['site']}`" for s in f['samples'][:3])
            lines.append(f"### [{f['sev']}] {meta['title']}")
            lines.append(f"- **Regra (`{f['code']}`, `{f['src']}`):** {meta['rule']}")
            lines.append(f"- **Afetados:** {f['n']} de {f['tot']} ({pct:.1f}%). Exemplos: {ex}")
            lines.append('')
            lines.append('| site | tomada | detalhe |')
            lines.append('|---|---|---|')
            for s in f['samples'][:10]:
                det = str(s['detail']).replace('|', '\\|')
                lines.append(f"| `{s['site']}` | `{s['evse']}` | {det} |")
            if f['n'] > len(f['samples'][:10]):
                rem = f['n'] - len(f['samples'][:10])
                lines.append(f"| … | … | +{rem} restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#{o['anchor']})) |")
            lines.append('')
        lines.extend(['[↑ índice](#indice)', '', '</details>'])

    churn = report['churn']
    since = churn.get('since') or 'baseline'
    lines.extend(['', f'## Mudanças de OPCs (desde {since})', ''])
    if not churn.get('items'):
        lines.append('Sem alterações significativas de OPCs desde o censo anterior.' if churn.get('since') else 'Baseline inicial (sem censo anterior).')
    else:
        lines.append('| OPC | estado | sites (antes→agora) | pontos (antes→agora) | nota |')
        lines.append('|---|---|---|---|---|')
        for c in churn['items']:
            cname = c['name'].replace('|', '\\|')
            lines.append(
                f"| {c['id']} — {cname} | {c['state']} | "
                f"{c['sites_prev']} → {c['sites_now']} | {c['points_prev']} → {c['points_now']} | {c['note']} |"
            )

    lines.extend([
        '',
        '## Metodologia',
        '',
        '- Gerado deterministicamente por `scripts/opc_anomalies.py` (sem LLM).',
        '- Evidência completa por linha em `Agents-outputs/anomalias-evidence.csv` e `Agents-outputs/anomalias-details.md`.',
        *([f"- **Evidência truncada:** o CSV tem {report['evidence_truncated']['kept']} de "
           f"{report['evidence_truncated']['total']} registos (limite de tamanho); os totais acima contam tudo. "
           f"O detalhe tem o seu próprio limite e diz no fim se foi cortado."]
          if report.get('evidence_truncated') else []),
        '- Os destaques editoriais semanais são gerados separadamente por `Agents/insights.md` em `Agents-outputs/insights-results.md`.',
        '',
    ])
    return '\n'.join(lines)


def _render_details_md(report, evidence_rows):
    by_opc = defaultdict(list)
    for r in evidence_rows:
        by_opc[r['operator_id']].append(r)

    lines = [
        f"# Anomalias — evidência exaustiva ({report['date']})",
        '',
        f"{len(evidence_rows)} registos de anomalia em {len(by_opc)} OPCs. "
        f"Gerado por `scripts/opc_anomalies.py`.",
        '',
        '[← voltar ao resumo](./anomalias-results.md) · máquina: [anomalias-evidence.csv](./anomalias-evidence.csv)',
        '',
        '<a id="indice"></a>',
        '',
        '## Índice',
        '',
    ]
    for oid in sorted(by_opc):
        nm = by_opc[oid][0]['operator_name'] or oid
        lines.append(f'- [{oid} — {nm} ({len(by_opc[oid])})](#opc-{oid})')
    lines.append('')

    for idx, oid in enumerate(sorted(by_opc)):
        grp = by_opc[oid]
        nm = grp[0]['operator_name'] or oid
        open_attr = ' open' if idx < 5 else ''
        lines.extend([
            f'<a id="opc-{oid}"></a>',
            '',
            f'<details{open_attr}>',
            f'<summary><b>{oid} — {nm} ({len(grp)})</b></summary>',
            '',
            '| severidade | regra | site | tomada | detalhe | detetado_em |',
            '|---|---|---|---|---|---|',
        ])
        for r in grp:
            det = str(r['detail']).replace('|', '\\|')
            ev = r['evse_id'] or r['point_id'] or '—'
            lines.append(
                f"| {r['severity']} | `{r['rule']}` | `{r['site_external_id']}` | `{ev}` | {det} | {r['detetado_em']} |"
            )
        lines.extend(['', '[↑ índice](#indice)', '', '</details>', ''])
    return '\n'.join(lines)


def _write_evidence_csv(path, rows, max_bytes=None):
    """Write evidence rows until the byte budget is reached; warn when rows are left out.

    Each row is serialized with the same CSV rules as the file (quoting included) and its
    UTF-8 length counted before it is accepted."""
    budget = EVIDENCE_MAX_BYTES if max_bytes is None else max_bytes
    buf = io.StringIO(newline='')
    bw = csv.DictWriter(buf, fieldnames=EVIDENCE_COLS)
    bw.writeheader()
    size = len(buf.getvalue().encode('utf-8'))
    kept = 0
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        fh.write(buf.getvalue())
        for r in rows:
            buf.seek(0)
            buf.truncate()
            bw.writerow(r)
            chunk = buf.getvalue()
            n = len(chunk.encode('utf-8'))
            if size + n > budget:
                break
            fh.write(chunk)
            size += n
            kept += 1
    if kept < len(rows):
        print(f'::warning::{path}: {len(rows) - kept} of {len(rows)} evidence rows left out (byte budget)',
              file=sys.stderr)
    return kept


def _cap_text(text, max_bytes, label):
    """Cut `text` at a line boundary under `max_bytes`, with a closing note and a warning."""
    raw = text.encode('utf-8')
    if len(raw) <= max_bytes:
        return text
    cut = raw[:max_bytes - 512].decode('utf-8', 'ignore')
    cut = cut[:cut.rfind('\n')] if '\n' in cut else cut
    print(f'::warning::{label}: truncated to fit the byte budget', file=sys.stderr)
    return cut + '\n\n_Truncado: o resto da evidência está em anomalias-evidence.csv (também limitado)._\n'


def write_outputs(report, evidence_rows, write_reports=False):
    os.makedirs(os.path.dirname(OUT_REPORT_JSON), exist_ok=True)
    with open(OUT_REPORT_JSON, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, separators=(',', ':'), allow_nan=False)
    print(f"wrote {OUT_REPORT_JSON}: {len(report['opcs'])} OPCs, "
          f"{report['totals']['imp']} imp, {report['totals']['sus']} sus")

    if not write_reports:
        return

    os.makedirs(OUT_DIR, exist_ok=True)
    kept = _write_evidence_csv(OUT_CSV, evidence_rows)
    if kept < len(evidence_rows):
        report['evidence_truncated'] = {'kept': kept, 'total': len(evidence_rows)}

    with open(OUT_MD, 'w', encoding='utf-8') as fh:
        fh.write(_render_results_md(report))

    details = _cap_text(_render_details_md(report, evidence_rows), EVIDENCE_MAX_BYTES, OUT_DETAILS)
    with open(OUT_DETAILS, 'w', encoding='utf-8') as fh:
        fh.write(details)

    snapshot = {
        'date': report['date'],
        'snapshot': report['snapshot'],
        'sources': report['sources'],
        'totals': report['totals'],
        'opcs': {
            o['id']: {
                'name': o['name'],
                'sites': o['sites'],
                'points': o['points'],
                'imp': o['imp'],
                'sus': o['sus'],
                'by_rule': {f['code']: f['n'] for f in o['findings']},
            }
            for o in report['opcs']
        },
    }
    with open(OUT_SNAPSHOT, 'w', encoding='utf-8') as fh:
        json.dump(snapshot, fh, ensure_ascii=False, indent=2, allow_nan=False)
        fh.write('\n')

    print(f'wrote {OUT_MD}, {OUT_CSV} ({kept} rows), {OUT_DETAILS}, {OUT_SNAPSHOT}')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--write-reports', action='store_true',
                    help='also write Agents-outputs/anomalias-* and opc-anomalies-snapshot.json')
    ap.add_argument('--prev-census', help='optional path to previous network-census.json')
    args = ap.parse_args(argv)
    report, evidence_rows = analyze(prev_census_path=args.prev_census)
    write_outputs(report, evidence_rows, write_reports=args.write_reports)
    return 0


if __name__ == '__main__':
    sys.exit(main())
