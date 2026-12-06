#!/usr/bin/env python3
"""Build a compact multi-source weekly briefing for the LLM insights agent.

Reads deterministic outputs from the weekly pipeline:
  - data/opc_report.json (current per-OPC anomalies & churn)
  - Agents-outputs/opc-anomalies-snapshot.json (HEAD or --prev-snapshot, for WoW deltas)
  - novidades.md (weekly debuts/exits/reactivations)
  - data/archive_stats.json (optional: reliability, repair time, stale/flapping telemetry)
  - data/hardware_findings.csv (optional: 800 V class errors by OPC/hardware model)
  - data/osm_operating.csv (optional: operating OSM stations missing from NAP)
  - data/nap_static_sites.csv + data/nap_static_points.csv (long-tail signals outside fixed rules)

Writes compact `data/insights-brief.json` (allow_nan=False). Pure stdlib.

Usage (from repo root):
  python3 scripts/insights_brief.py
"""
import argparse
import csv
import json
import math
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from opc_anomalies import RULE_META  # noqa: E402

REPORT_JSON = 'data/opc_report.json'
PREV_SNAPSHOT = 'Agents-outputs/opc-anomalies-snapshot.json'
NOVIDADES_MD = 'novidades.md'
ARCHIVE_JSON = 'data/archive_stats.json'
HARDWARE_CSV = 'data/hardware_findings.csv'
MODEL_JSON = 'data/ohmigo_chargers.json'
OSM_OP_CSV = 'data/osm_operating.csv'
SITES_CSV = 'data/nap_static_sites.csv'
POINTS_CSV = 'data/nap_static_points.csv'
OUT_JSON = 'data/insights-brief.json'

# Rules whose display source is CAOP but which are evaluated on the NAP site CSV alone.
OBS_SRC = {'outside_pt': 'nap', 'nuts_mismatch': 'nap'}


def _num(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def _read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh))


def _load_json(path):
    if not os.path.exists(path):
        return None
    try:
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def _load_prev_snapshot(prev_path=None):
    if prev_path:
        return _load_json(prev_path)
    try:
        r = subprocess.run(
            ['git', 'show', f'HEAD:{PREV_SNAPSHOT}'],
            capture_output=True, text=True, check=False,
        )
        if r.returncode == 0 and r.stdout.strip():
            return json.loads(r.stdout)
    except (OSError, ValueError):
        pass
    return None


def compute_wow_deltas(report, prev_snap):
    """Compare current OPC anomalies against previous week's snapshot.

    Only rules whose source was observed in BOTH snapshots are compared, so a
    temporarily unavailable feed (e.g. archive) never masquerades as a fix.
    """
    if not prev_snap or not isinstance(prev_snap.get('opcs'), dict):
        return {
            'prev_date': None,
            'prev_snapshot': None,
            'comparable_sources': report.get('sources') or ['nap'],
            'unavailable_sources': [],
            'entity_comparison': {'imp': 'unavailable', 'sus': 'unavailable'},
            'biggest_fixes': [],
            'biggest_regressions': [],
            'rule_deltas': [],
        }

    cur_sources = set(report.get('sources') or ['nap'])
    prev_sources = set(prev_snap.get('sources') or [])
    if prev_sources:
        common_sources = cur_sources & prev_sources
        unavailable_sources = sorted(cur_sources ^ prev_sources)
    else:
        prev_sources = {'nap'}
        common_sources = {'nap'}
        unavailable_sources = sorted(cur_sources - {'nap'})
    unavailable = set(unavailable_sources)

    prev_opcs = prev_snap['opcs']
    cur_opcs = {o['id']: o for o in report.get('opcs') or []}

    def _rule_src(code):
        # Observation dependency (what must have been read to evaluate the rule),
        # which can differ from the display source in RULE_META.
        return OBS_SRC.get(code) or (RULE_META.get(code) or {}).get('src')

    def _rule_kind(code):
        return (RULE_META.get(code) or {}).get('kind', 'sus')

    # Entity totals (`imp` / `sus`) are stored per OPC without a per-source split, so a
    # kind is comparable only when no rule of that kind depends on a source seen in one
    # week only.
    entity_ok = {
        kind: not any(
            _rule_src(m['code']) in unavailable for m in RULE_META.values() if m.get('kind', 'sus') == kind
        )
        for kind in ('imp', 'sus')
    }

    opc_deltas = []
    cur_rule_tot = Counter()
    prev_rule_tot = Counter()

    for oid, cur in cur_opcs.items():
        cur_r = {
            f['code']: f['n']
            for f in cur.get('findings') or []
            if _rule_src(f['code']) in common_sources
        }
        for code, n in cur_r.items():
            cur_rule_tot[code] += n

        prev = prev_opcs.get(oid)
        if not prev:
            continue
        prev_r = {
            code: int(n or 0)
            for code, n in (prev.get('by_rule') or {}).items()
            if _rule_src(code) in common_sources
        }

        # Rank on distinct affected entities, not on summed rule hits.
        d_imp = int(cur.get('imp') or 0) - int(prev.get('imp') or 0) if entity_ok['imp'] else 0
        d_sus = int(cur.get('sus') or 0) - int(prev.get('sus') or 0) if entity_ok['sus'] else 0

        rule_changes = []
        for code in sorted(set(cur_r) | set(prev_r)):
            dr = cur_r.get(code, 0) - prev_r.get(code, 0)
            if dr != 0:
                rule_changes.append({'rule': code, 'delta': dr, 'now': cur_r.get(code, 0)})
        if d_imp == 0 and d_sus == 0 and not rule_changes:
            continue
        rule_changes.sort(key=lambda x: -abs(x['delta']))
        opc_deltas.append({
            'id': oid,
            'name': cur['name'],
            'delta_imp': d_imp if entity_ok['imp'] else None,
            'delta_sus': d_sus if entity_ok['sus'] else None,
            'imp_now': int(cur.get('imp') or 0),
            'sus_now': int(cur.get('sus') or 0),
            'top_rule_changes': rule_changes[:4],
        })

    for prev in prev_opcs.values():
        for code, n in (prev.get('by_rule') or {}).items():
            if _rule_src(code) in common_sources:
                prev_rule_tot[code] += int(n or 0)

    def _d(d, k):
        return d[k] or 0

    fixes = sorted(
        [d for d in opc_deltas
         if _d(d, 'delta_imp') < 0 or (_d(d, 'delta_imp') == 0 and _d(d, 'delta_sus') < -5)],
        key=lambda d: (_d(d, 'delta_imp'), _d(d, 'delta_sus')),
    )[:8]
    regressions = sorted(
        [d for d in opc_deltas
         if _d(d, 'delta_imp') > 0 or (_d(d, 'delta_imp') == 0 and _d(d, 'delta_sus') > 5)],
        key=lambda d: (-_d(d, 'delta_imp'), -_d(d, 'delta_sus')),
    )[:8]

    rule_deltas = []
    for code in sorted(set(cur_rule_tot) | set(prev_rule_tot)):
        dr = cur_rule_tot[code] - prev_rule_tot[code]
        if dr != 0:
            rule_deltas.append({
                'rule': code,
                'prev': prev_rule_tot[code],
                'now': cur_rule_tot[code],
                'delta': dr,
            })
    rule_deltas.sort(key=lambda x: -abs(x['delta']))

    return {
        'prev_date': prev_snap.get('date'),
        'prev_snapshot': prev_snap.get('snapshot'),
        'comparable_sources': sorted(common_sources),
        'unavailable_sources': unavailable_sources,
        'entity_comparison': {k: ('available' if v else 'unavailable') for k, v in entity_ok.items()},
        'biggest_fixes': fixes,
        'biggest_regressions': regressions,
        'rule_deltas': rule_deltas[:12],
    }


def extract_long_tail(sites, points):
    """Signals outside the 30 fixed rules: unit mixups, rare values, card pay gaps."""
    if not sites and not points:
        return {}

    # 1. available_charging_power unit mixup (kW vs W in a Watt-typed field)
    avail_vals = []
    avail_kw_like = 0
    avail_w_like = 0
    avail_ops = Counter()
    for p in points:
        av = _num(p.get('available_charging_power'))
        if av is None or av <= 0:
            continue
        avail_vals.append(av)
        if av < 1000:
            avail_kw_like += 1
        else:
            avail_w_like += 1
        avail_ops[(p.get('operator_id') or 'SEM_OPC').strip()] += 1

    # 2. Extreme site sizes & connector counts
    top_sites = []
    for s in sites:
        np = _num(s.get('n_points'))
        if np is not None and np >= 20:
            top_sites.append({
                'site': (s.get('external_id') or s.get('site_id') or '').strip(),
                'opc': (s.get('operator_id') or 'SEM_OPC').strip(),
                'city': (s.get('city') or '').strip(),
                'n_points': int(np),
            })
    top_sites.sort(key=lambda x: -x['n_points'])

    # 3. Rare raw voltages/currents
    v_cnt = Counter()
    i_cnt = Counter()
    for p in points:
        v = _num(p.get('voltage'))
        i = _num(p.get('max_current'))
        if v is not None and v > 0:
            v_cnt[int(round(v))] += 1
        if i is not None and i > 0:
            i_cnt[int(round(i))] += 1
    rare_v = [{'v': v, 'n': n} for v, n in v_cnt.items() if n <= 5 and v not in (230, 240, 400, 500, 800, 1000)]
    rare_v.sort(key=lambda x: -x['v'])

    # 4. Fast (>= 50 kW) sites missing bank card auth_methods
    fast_site_ids = set()
    for p in points:
        pw = _num(p.get('max_power_w'))
        if pw is not None and pw >= 50_000:
            fast_site_ids.add((p.get('site_id') or '').strip())
    fast_by_op = Counter()
    fast_no_card_by_op = Counter()
    for s in sites:
        sid = (s.get('site_id') or '').strip()
        if sid not in fast_site_ids:
            continue
        oid = (s.get('operator_id') or 'SEM_OPC').strip()
        fast_by_op[oid] += 1
        auth = (s.get('auth_methods') or '').lower()
        if 'creditcard' not in auth and 'debitcard' not in auth:
            fast_no_card_by_op[oid] += 1
    fast_card_gaps = [
        {'opc': oid, 'fast_sites': fast_by_op[oid], 'without_card_auth': fast_no_card_by_op[oid]}
        for oid in fast_by_op
        if fast_by_op[oid] >= 10 and fast_no_card_by_op[oid] == fast_by_op[oid]
    ]
    fast_card_gaps.sort(key=lambda x: -x['fast_sites'])

    return {
        'available_charging_power': {
            'total_rows': len(avail_vals),
            'kw_like_under_1000': avail_kw_like,
            'w_like_ge_1000': avail_w_like,
            'top_opcs': [{'opc': k, 'n': v} for k, v in avail_ops.most_common(5)],
        },
        'largest_sites_ge20': top_sites[:8],
        'rare_voltages': rare_v[:10],
        'fast_sites_no_bank_card_auth': fast_card_gaps[:8],
    }


def extract_hardware_summary(hw_rows):
    if not hw_rows:
        return None
    by_op = Counter()
    by_hw = Counter()
    samples = []
    for r in hw_rows:
        if (r.get('check') or '').strip() != 'classe_errada':
            continue
        op = (r.get('operator') or '?').strip()
        hw = (r.get('hardware') or '?').strip()
        by_op[op] += 1
        if hw and hw != '?':
            by_hw[hw] += 1
        if len(samples) < 6:
            samples.append({
                'site': (r.get('site') or '').strip(),
                'operator': op,
                'nap_v': (r.get('nap_v') or '').strip(),
                'osm_v': (r.get('osm_v') or '').strip(),
                'hardware': hw,
            })
    return {
        'classe_errada_total': sum(by_op.values()),
        'top_operators': [{'operator': k, 'n': v} for k, v in by_op.most_common(8)],
        'top_models': [{'hardware': k, 'n': v} for k, v in by_hw.most_common(8)],
        'samples': samples,
    }


def extract_osm_operating(model_doc=None, csv_rows=None):
    """Summarize OSM operating sites missing from NAP.

    Prefers the filtered `operating` list in data/ohmigo_chargers.json (which
    already excludes NAP sites matched by OSM element), falling back to
    data/osm_operating.csv (`op` / `codes`) if the model is absent.
    """
    if isinstance(model_doc, dict) and isinstance(model_doc.get('operating'), list):
        items = model_doc['operating']
        if not items:
            return None
        by_op = Counter()
        with_code = 0
        for item in items:
            op = (item.get('operator') or 'desconhecido').strip() or 'desconhecido'
            by_op[op] += 1
            if item.get('codes'):
                with_code += 1
        return {
            'total_missing_from_nap': len(items),
            'with_mobie_ref': with_code,
            'top_operators': [{'operator': k, 'n': v} for k, v in by_op.most_common(8)],
        }

    if not csv_rows:
        return None
    by_op = Counter()
    with_code = 0
    for r in csv_rows:
        op = (r.get('op') or r.get('operator') or 'desconhecido').strip() or 'desconhecido'
        by_op[op] += 1
        if (r.get('codes') or r.get('ref') or '').strip():
            with_code += 1
    return {
        'total_missing_from_nap': len(csv_rows),
        'with_mobie_ref': with_code,
        'top_operators': [{'operator': k, 'n': v} for k, v in by_op.most_common(8)],
    }


def extract_archive_summary(arch):
    if not arch:
        return None
    rel = arch.get('reliability') or []
    susp = (arch.get('suspicious') or {}).get('operators') or []
    rep = arch.get('repair') if isinstance(arch.get('repair'), list) else []
    slowest_repair = [
        {
            'operator': r.get('operator'),
            'median_min': r.get('median_min'),
            'p75_min': r.get('p75_min'),
            'closed': r.get('closed'),
        }
        for r in sorted(
            (x for x in rep if isinstance(x, dict) and x.get('median_min') is not None),
            key=lambda x: -x['median_min'],
        )[:6]
    ]
    return {
        'coverage': arch.get('coverage'),
        'worst_reliability': [
            {'operator': r.get('operator'), 'pct_down': r.get('pct_down'), 'points': r.get('points')}
            for r in sorted(rel, key=lambda x: -(x.get('pct_down') or 0))[:6]
        ],
        'worst_frozen_telemetry': [
            {'operator': r.get('operator'), 'pct_frozen_window': r.get('pct_frozen_window'), 'points': r.get('points')}
            for r in susp[:6]
        ],
        'worst_flappers': [
            {'operator': r.get('operator'), 'unknown_flappers': r.get('unknown_flappers'), 'points': r.get('points')}
            for r in sorted(susp, key=lambda x: -(x.get('unknown_flappers') or 0))[:6]
            if (r.get('unknown_flappers') or 0) > 0
        ],
        'slowest_repair_min': slowest_repair,
    }


def build_brief(
    report_json=REPORT_JSON,
    prev_snapshot_path=None,
    novidades_md=NOVIDADES_MD,
    archive_json=ARCHIVE_JSON,
    hardware_csv=HARDWARE_CSV,
    model_json=MODEL_JSON,
    osm_op_csv=OSM_OP_CSV,
    sites_csv=SITES_CSV,
    points_csv=POINTS_CSV,
):
    report = _load_json(report_json)
    if not report:
        raise FileNotFoundError(f'Missing or invalid {report_json}; run opc_anomalies.py first')

    prev_snap = _load_prev_snapshot(prev_snapshot_path)
    wow = compute_wow_deltas(report, prev_snap)

    news_lines = []
    if os.path.exists(novidades_md):
        with open(novidades_md, encoding='utf-8') as fh:
            news_lines = [ln.strip() for ln in fh.read().splitlines() if ln.strip().startswith('- **')]

    sites = _read_csv(sites_csv)
    points = _read_csv(points_csv)

    # Compact top OPCs (top 15 by imp+sus)
    top_opcs = []
    for o in (report.get('opcs') or [])[:15]:
        top_opcs.append({
            'id': o['id'],
            'name': o['name'],
            'sites': o['sites'],
            'points': o['points'],
            'imp': o['imp'],
            'sus': o['sus'],
            'top_rules': [
                {
                    'code': f['code'],
                    'sev': f['sev'],
                    'n': f['n'],
                    'tot': f['tot'],
                    'examples': [s['site'] for s in f['samples'][:3]],
                }
                for f in o['findings'][:5]
            ],
        })

    # Rule totals across the whole network
    rule_totals = Counter()
    rule_opcs = defaultdict(int)
    for o in report.get('opcs') or []:
        for f in o.get('findings') or []:
            rule_totals[f['code']] += f['n']
            rule_opcs[f['code']] += 1

    known_opcs = sorted({o['id'] for o in report.get('opcs') or []})
    known_sites = sorted(
        {
            (s.get('external_id') or '').strip()
            for s in sites
            if (s.get('external_id') or '').strip()
        }
        | {
            (s.get('site_id') or '').strip()
            for s in sites
            if (s.get('site_id') or '').strip()
        }
        | {
            sample['site']
            for o in report.get('opcs') or []
            for f in o.get('findings') or []
            for sample in f.get('samples') or []
            if sample.get('site')
        }
    )

    brief = {
        'schema': 1,
        'date': report.get('date'),
        'snapshot': report.get('snapshot'),
        'sources': report.get('sources'),
        'totals': report.get('totals'),
        'churn': report.get('churn'),
        'wow': wow,
        'network_news': news_lines,
        'top_opcs': top_opcs,
        'rule_totals': [
            {'code': c, 'total': n, 'opcs': rule_opcs[c]}
            for c, n in rule_totals.most_common()
        ],
        'hardware_800v': extract_hardware_summary(_read_csv(hardware_csv)),
        'osm_operating_missing': extract_osm_operating(_load_json(model_json), _read_csv(osm_op_csv)),
        'archive': extract_archive_summary(_load_json(archive_json)),
        'long_tail': extract_long_tail(sites, points),
        'known_opcs': known_opcs,
        'known_sites': known_sites,
    }
    return brief


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--prev-snapshot', help='optional previous opc-anomalies-snapshot.json')
    ap.add_argument('--output', default=OUT_JSON)
    args = ap.parse_args(argv)
    brief = build_brief(prev_snapshot_path=args.prev_snapshot)
    os.makedirs(os.path.dirname(args.output) or '.', exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as fh:
        json.dump(brief, fh, ensure_ascii=False, separators=(',', ':'), allow_nan=False)
    print(f'wrote {args.output}: {os.path.getsize(args.output) / 1024:.1f} KB '
          f'({len(brief["known_opcs"])} OPCs, {len(brief["known_sites"])} sites)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
