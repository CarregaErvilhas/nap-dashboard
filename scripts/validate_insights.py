#!/usr/bin/env python3
"""Validate Agents-outputs/insights-results.json and render insights-results.md.

Checks:
  - valid JSON without NaN/Infinity
  - schema == 1, valid ISO date, non-empty summary_pt and summary_en
  - 3 <= len(insights) <= 6 with valid kind/impact
  - PT-PT terminology check (never 'voltagem', use 'tensão')
  - no placeholders (TODO, TBD, LOREM, [...])
  - strict grounding: every OPC in `opcs`, every site in `sites`, and every
    ID-shaped backtick token in text exists in data/insights-brief.json
    (or data/nap_static_sites.csv / data/nap_static_points.csv if present)

When valid, renders `Agents-outputs/insights-results.md` deterministically.

Usage (from repo root):
  python3 scripts/validate_insights.py [--model <ref>]
"""
import argparse
import csv
import json
import os
import re
import sys

RESULTS_JSON = 'Agents-outputs/insights-results.json'
RESULTS_MD = 'Agents-outputs/insights-results.md'
BRIEF_JSON = 'data/insights-brief.json'
SITES_CSV = 'data/nap_static_sites.csv'
POINTS_CSV = 'data/nap_static_points.csv'

VALID_KINDS = {'pattern', 'delta', 'driver_impact', 'long_tail', 'network_shift'}
VALID_IMPACTS = {'high', 'medium'}
PLACEHOLDERS = ('TODO', 'TBD', 'LOREM', '[...]')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
ID_SHAPE = re.compile(r'^[A-Za-z0-9_-]+$')

KIND_LABELS_PT = {
    'pattern': 'Padrão sistémico',
    'delta': 'Evolução semanal',
    'driver_impact': 'Impacto no condutor',
    'long_tail': 'Sinal emergente',
    'network_shift': 'Mudança na rede',
}
KIND_LABELS_EN = {
    'pattern': 'Systemic pattern',
    'delta': 'Week-over-week',
    'driver_impact': 'Driver impact',
    'long_tail': 'Emerging signal',
    'network_shift': 'Network shift',
}


def _no_nan(c):
    raise ValueError(f'JSON constant not allowed: {c}')


def _load_grounding_pools(brief_path, sites_csv, points_csv):
    opcs = set()
    sites = set()
    all_ids = set()

    if os.path.exists(brief_path):
        with open(brief_path, encoding='utf-8') as fh:
            b = json.load(fh)
        opcs |= set(b.get('known_opcs') or [])
        sites |= set(b.get('known_sites') or [])
        all_ids |= opcs | sites
        for o in b.get('top_opcs') or []:
            for f in o.get('top_rules') or []:
                all_ids |= set(f.get('examples') or [])

    if os.path.exists(sites_csv):
        with open(sites_csv, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                for c in ('site_id', 'external_id', 'operator_id'):
                    v = (r.get(c) or '').strip()
                    if v:
                        all_ids.add(v)
                        if c == 'operator_id':
                            opcs.add(v)
                        else:
                            sites.add(v)

    if os.path.exists(points_csv):
        with open(points_csv, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                for c in ('point_id', 'point_external_id', 'site_id', 'site_external_id', 'operator_id'):
                    v = (r.get(c) or '').strip()
                    if v:
                        all_ids.add(v)

    return opcs, sites, all_ids


def _looks_like_id(tok):
    return (
        len(tok) >= 8
        and '-' in tok
        and '.' not in tok
        and '/' not in tok
        and any(c.isdigit() for c in tok)
        and bool(ID_SHAPE.match(tok))
    )


def validate_doc(doc, known_opcs, known_sites, all_ids):
    errs = []
    if not isinstance(doc, dict):
        return ['root must be a JSON object']
    if doc.get('schema') != 1:
        errs.append(f'schema must be 1, got {doc.get("schema")!r}')
    if not DATE_RE.match(str(doc.get('date') or '')):
        errs.append(f'invalid ISO date: {doc.get("date")!r}')
    for k in ('summary_pt', 'summary_en'):
        val = str(doc.get(k) or '').strip()
        if len(val) < 20:
            errs.append(f'{k} too short or missing')
        if 'voltagem' in val.lower():
            errs.append(f'{k} uses "voltagem" instead of "tensão"')

    insights = doc.get('insights')
    if not isinstance(insights, list) or not (3 <= len(insights) <= 6):
        n = len(insights) if isinstance(insights, list) else type(insights).__name__
        errs.append(f'insights must have 3 to 6 items, got {n}')
        return errs

    seen_ids = set()
    for idx, item in enumerate(insights):
        tag = f'insights[{idx}]'
        if not isinstance(item, dict):
            errs.append(f'{tag} must be an object')
            continue
        iid = str(item.get('id') or '').strip()
        if not iid or iid in seen_ids:
            errs.append(f'{tag}: missing or duplicate id {iid!r}')
        seen_ids.add(iid)

        if item.get('kind') not in VALID_KINDS:
            errs.append(f'{tag}: invalid kind {item.get("kind")!r}')
        if item.get('impact') not in VALID_IMPACTS:
            errs.append(f'{tag}: invalid impact {item.get("impact")!r}')

        for tk in ('title_pt', 'title_en'):
            tv = str(item.get(tk) or '').strip()
            if not (8 <= len(tv) <= 140):
                errs.append(f'{tag}: {tk} length {len(tv)} outside [8, 140]')
            if 'voltagem' in tv.lower():
                errs.append(f'{tag}: {tk} uses "voltagem"')

        for bk in ('body_pt', 'body_en'):
            bv = str(item.get(bk) or '').strip()
            if not (50 <= len(bv) <= 900):
                errs.append(f'{tag}: {bk} length {len(bv)} outside [50, 900]')
            if 'voltagem' in bv.lower():
                errs.append(f'{tag}: {bk} uses "voltagem"')

        ev = str(item.get('evidence') or '').strip()
        if len(ev) < 8:
            errs.append(f'{tag}: evidence missing or too short')

        # Placeholders
        blob = ' '.join(str(item.get(k) or '') for k in ('title_pt', 'title_en', 'body_pt', 'body_en', 'evidence'))
        for ph in PLACEHOLDERS:
            if ph in blob:
                errs.append(f'{tag}: contains placeholder {ph!r}')

        # Grounding: OPCs
        opcs = item.get('opcs')
        if not isinstance(opcs, list):
            errs.append(f'{tag}: opcs must be a list')
        elif known_opcs:
            bad_opcs = [o for o in opcs if o not in known_opcs]
            if bad_opcs:
                errs.append(f'{tag}: unknown opcs {bad_opcs}')

        # Grounding: sites
        sites = item.get('sites')
        if not isinstance(sites, list):
            errs.append(f'{tag}: sites must be a list')
        elif known_sites:
            bad_sites = [s for s in sites if s not in known_sites]
            if bad_sites:
                errs.append(f'{tag}: unknown sites {bad_sites}')

        # Grounding: backticked IDs in prose
        if all_ids:
            tokens = {t for t in re.findall(r'`([^`]+)`', blob) if _looks_like_id(t)}
            fake = sorted(t for t in tokens if t not in all_ids)
            if fake:
                errs.append(f'{tag}: ungrounded backtick IDs {fake[:5]}')

    return errs


def render_markdown(doc):
    lines = [
        f"# Destaques da semana — Postos PT ({doc['date']})",
        '',
        f"Snapshot: `{doc.get('snapshot') or '?'}`"
        + (f" · Modelo: `{doc['model']}`" if doc.get('model') else ''),
        '',
        '## Resumo (PT)',
        '',
        doc['summary_pt'].strip(),
        '',
        '## Summary (EN)',
        '',
        doc['summary_en'].strip(),
        '',
        '## Insights',
        '',
    ]
    for ins in doc['insights']:
        kpt = KIND_LABELS_PT.get(ins['kind'], ins['kind'])
        ken = KIND_LABELS_EN.get(ins['kind'], ins['kind'])
        imp = ins['impact'].upper()
        opcs = ', '.join(f'`{o}`' for o in ins.get('opcs') or []) or '—'
        sites = ', '.join(f'`{s}`' for s in ins.get('sites') or []) or '—'
        lines.extend([
            f"### [{imp}] {ins['title_pt']} ({kpt})",
            f"*{ins['title_en']} ({ken})*",
            '',
            f"- **OPCs:** {opcs} · **Sites:** {sites}",
            f"- **PT:** {ins['body_pt'].strip()}",
            f"- **EN:** {ins['body_en'].strip()}",
            f"- **Evidência:** {ins['evidence'].strip()}",
            '',
        ])
    return '\n'.join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--input', default=RESULTS_JSON)
    ap.add_argument('--output-md', default=RESULTS_MD)
    ap.add_argument('--brief', default=BRIEF_JSON)
    ap.add_argument('--model', help='stamp model reference into validated JSON')
    args = ap.parse_args(argv)

    if not os.path.exists(args.input):
        print(f'FAIL: {args.input} not found', file=sys.stderr)
        return 1
    try:
        with open(args.input, encoding='utf-8') as fh:
            doc = json.load(fh, parse_constant=_no_nan)
    except ValueError as e:
        print(f'FAIL: invalid JSON in {args.input}: {e}', file=sys.stderr)
        return 1

    known_opcs, known_sites, all_ids = _load_grounding_pools(args.brief, SITES_CSV, POINTS_CSV)
    errs = validate_doc(doc, known_opcs, known_sites, all_ids)
    if errs:
        print(f'FAIL ({len(errs)}):', file=sys.stderr)
        for e in errs:
            print(f' - {e}', file=sys.stderr)
        return 1

    if args.model:
        doc['model'] = args.model
        with open(args.input, 'w', encoding='utf-8') as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2, allow_nan=False)
            fh.write('\n')

    if args.output_md:
        os.makedirs(os.path.dirname(args.output_md) or '.', exist_ok=True)
        with open(args.output_md, 'w', encoding='utf-8') as fh:
            fh.write(render_markdown(doc))

    print(f"OK: {len(doc['insights'])} insights validated -> {args.output_md}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
