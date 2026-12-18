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
  - every input within a size limit and the briefing in the expected shape: a
    bad file is a FAIL line, not a traceback

When valid, renders `Agents-outputs/insights-results.md` deterministically.

Usage (from repo root):
  python3 scripts/validate_insights.py [--model <ref>]
"""
import argparse
import csv
import datetime as dt
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from feed_safe import MB, read_capped  # noqa: E402

RESULTS_JSON = 'Agents-outputs/insights-results.json'
RESULTS_MD = 'Agents-outputs/insights-results.md'
BRIEF_JSON = 'data/insights-brief.json'
SITES_CSV = 'data/nap_static_sites.csv'
POINTS_CSV = 'data/nap_static_points.csv'

# Several times the real sizes (feed_safe.py).
MAX_RESULTS = 1 * MB
MAX_BRIEF = 8 * MB
MAX_CSV = 64 * MB

VALID_KINDS = {'pattern', 'delta', 'driver_impact', 'long_tail', 'network_shift'}
VALID_IMPACTS = {'high', 'medium'}
PLACEHOLDERS = ('TODO', 'TBD', 'LOREM', '[...]')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
ID_SHAPE = re.compile(r'^[A-Za-z0-9_-]+$')
EMI3_RE = re.compile(r'^[A-Z]{2}\*[A-Z0-9]+(?:\*[A-Za-z0-9]+)+$')
DOT_ID_RE = re.compile(r'^[A-Za-z0-9_-]*[A-Za-z][A-Za-z0-9_-]*\.\d{1,3}$')
# Compact EVSE id without separators, e.g. PTATLEFAR000991 (needs a digit: not a word).
COMPACT_EVSE_RE = re.compile(r'^PT[A-Z]{3}[A-Z0-9]{6,}$')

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


def _read_text(path, max_bytes):
    return read_capped(path, max_bytes).decode('utf-8')


def _str_list(v, label):
    """A list of strings; a missing one counts as empty."""
    if v is None:
        return []
    if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
        raise ValueError(f'{label} must be a list of strings')
    return v


def _dict_list(v, label):
    if v is None:
        return []
    if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
        raise ValueError(f'{label} must be a list of objects')
    return v


def _load_brief(path):
    """The briefing; ValueError when a part read here has the wrong shape."""
    brief = json.loads(_read_text(path, MAX_BRIEF))
    if not isinstance(brief, dict):
        raise ValueError('briefing root must be a JSON object')
    if not isinstance(brief.get('wow'), (dict, type(None))):
        raise ValueError('wow must be an object')
    return brief


def _load_grounding_pools(brief_path, sites_csv, points_csv):
    opcs = set()
    sites = set()
    all_ids = set()
    brief = None

    if brief_path and os.path.exists(brief_path):
        brief = _load_brief(brief_path)
        opcs |= set(_str_list(brief.get('known_opcs'), 'known_opcs'))
        sites |= set(_str_list(brief.get('known_sites'), 'known_sites'))
        all_ids |= opcs | sites
        for o in _dict_list(brief.get('top_opcs'), 'top_opcs'):
            for f in _dict_list(o.get('top_rules'), 'top_rules'):
                all_ids |= set(_str_list(f.get('examples'), 'examples'))

    if sites_csv and os.path.exists(sites_csv):
        with io.StringIO(_read_text(sites_csv, MAX_CSV), newline='') as fh:
            for r in csv.DictReader(fh):
                for c in ('site_id', 'external_id', 'operator_id'):
                    v = (r.get(c) or '').strip()
                    if v:
                        all_ids.add(v)
                        if c == 'operator_id':
                            opcs.add(v)
                        else:
                            sites.add(v)

    if points_csv and os.path.exists(points_csv):
        with io.StringIO(_read_text(points_csv, MAX_CSV), newline='') as fh:
            for r in csv.DictReader(fh):
                for c in ('point_id', 'point_external_id', 'site_id', 'site_external_id', 'operator_id'):
                    v = (r.get(c) or '').strip()
                    if v:
                        all_ids.add(v)

    return opcs, sites, all_ids, brief


def _looks_like_id(tok):
    if EMI3_RE.match(tok) or DOT_ID_RE.match(tok):
        return True
    if COMPACT_EVSE_RE.match(tok) and any(c.isdigit() for c in tok):
        return True
    return (
        len(tok) >= 8
        and '-' in tok
        and '.' not in tok
        and '/' not in tok
        and any(c.isdigit() for c in tok)
        and bool(ID_SHAPE.match(tok))
    )


def _check_prose(text, label, all_ids, errs):
    for ph in PLACEHOLDERS:
        if ph in text:
            errs.append(f'{label}: contains placeholder {ph!r}')
    tokens = {t for t in re.findall(r'`([^`]+)`', text) if _looks_like_id(t)}
    if tokens:
        if not all_ids:
            errs.append(f'{label}: cannot verify backtick IDs without grounding input (data/insights-brief.json or data/nap_static_sites.csv)')
        else:
            fake = sorted(t for t in tokens if t not in all_ids)
            if fake:
                errs.append(f'{label}: ungrounded backtick IDs {fake[:5]}')


def validate_doc(doc, known_opcs, known_sites, all_ids, brief=None):
    errs = []
    if not isinstance(doc, dict):
        return ['root must be a JSON object']
    if doc.get('schema') != 1:
        errs.append(f'schema must be 1, got {doc.get("schema")!r}')

    date_val = doc.get('date')
    if not isinstance(date_val, str) or not DATE_RE.match(date_val):
        errs.append(f'invalid ISO date: {date_val!r}')
    else:
        try:
            dt.date.fromisoformat(date_val)
        except ValueError:
            errs.append(f'invalid calendar date: {date_val!r}')

    snap = doc.get('snapshot')
    if snap is not None and not isinstance(snap, str):
        errs.append('snapshot must be a string')
    prev_snap = doc.get('prev_snapshot')
    if prev_snap is not None and not isinstance(prev_snap, str):
        errs.append('prev_snapshot must be a string or null')

    if isinstance(brief, dict):
        if snap != brief.get('snapshot'):
            errs.append(f'snapshot {snap!r} != briefing snapshot {brief.get("snapshot")!r}')
        want_prev = (brief.get('wow') or {}).get('prev_snapshot')
        if prev_snap != want_prev:
            errs.append(f'prev_snapshot {prev_snap!r} != briefing prev_snapshot {want_prev!r}')

    for k in ('summary_pt', 'summary_en'):
        raw = doc.get(k)
        if not isinstance(raw, str):
            errs.append(f'{k} must be a string')
            continue
        val = raw.strip()
        if len(val) < 20:
            errs.append(f'{k} too short or missing')
        if 'voltagem' in val.lower():
            errs.append(f'{k} uses "voltagem" instead of "tensão"')
        _check_prose(val, k, all_ids, errs)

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
        raw_id = item.get('id')
        if not isinstance(raw_id, str) or not raw_id.strip():
            errs.append(f'{tag}: id must be a non-empty string')
        else:
            iid = raw_id.strip()
            if iid in seen_ids:
                errs.append(f'{tag}: duplicate id {iid!r}')
            seen_ids.add(iid)

        kind = item.get('kind')
        if not isinstance(kind, str) or kind not in VALID_KINDS:
            errs.append(f'{tag}: invalid kind {kind!r}')
        impact = item.get('impact')
        if not isinstance(impact, str) or impact not in VALID_IMPACTS:
            errs.append(f'{tag}: invalid impact {impact!r}')

        prose_parts = []
        for tk in ('title_pt', 'title_en'):
            raw_t = item.get(tk)
            if not isinstance(raw_t, str):
                errs.append(f'{tag}: {tk} must be a string')
                continue
            tv = raw_t.strip()
            if not (8 <= len(tv) <= 140):
                errs.append(f'{tag}: {tk} length {len(tv)} outside [8, 140]')
            if 'voltagem' in tv.lower():
                errs.append(f'{tag}: {tk} uses "voltagem"')
            prose_parts.append(tv)

        for bk in ('body_pt', 'body_en'):
            raw_b = item.get(bk)
            if not isinstance(raw_b, str):
                errs.append(f'{tag}: {bk} must be a string')
                continue
            bv = raw_b.strip()
            if not (50 <= len(bv) <= 900):
                errs.append(f'{tag}: {bk} length {len(bv)} outside [50, 900]')
            if 'voltagem' in bv.lower():
                errs.append(f'{tag}: {bk} uses "voltagem"')
            prose_parts.append(bv)

        raw_ev = item.get('evidence')
        if not isinstance(raw_ev, str):
            errs.append(f'{tag}: evidence must be a string')
        else:
            ev = raw_ev.strip()
            if len(ev) < 8:
                errs.append(f'{tag}: evidence missing or too short')
            prose_parts.append(ev)

        _check_prose(' '.join(prose_parts), tag, all_ids, errs)

        # Grounding: OPCs
        opcs = item.get('opcs')
        if not isinstance(opcs, list) or not all(isinstance(o, str) for o in opcs):
            errs.append(f'{tag}: opcs must be a list of strings')
        elif opcs:
            if not known_opcs:
                errs.append(f'{tag}: cannot verify opcs without grounding input (data/insights-brief.json or data/nap_static_sites.csv)')
            else:
                bad_opcs = [o for o in opcs if o not in known_opcs]
                if bad_opcs:
                    errs.append(f'{tag}: unknown opcs {bad_opcs}')

        # Grounding: sites
        sites = item.get('sites')
        if not isinstance(sites, list) or not all(isinstance(s, str) for s in sites):
            errs.append(f'{tag}: sites must be a list of strings')
        elif sites:
            if not known_sites:
                errs.append(f'{tag}: cannot verify sites without grounding input (data/insights-brief.json or data/nap_static_sites.csv)')
            else:
                bad_sites = [s for s in sites if s not in known_sites]
                if bad_sites:
                    errs.append(f'{tag}: unknown sites {bad_sites}')

    return errs


def _stamped(doc):
    """The stamped result as the file's bytes, encoded piece by piece: past
    MAX_RESULTS (the publish job reads it back with that limit) it stops with
    ValueError, before the whole text exists. A NaN or a lone surrogate is a
    ValueError too."""
    out = bytearray()
    for part in json.JSONEncoder(ensure_ascii=False, indent=2, allow_nan=False).iterencode(doc):
        out += part.encode('utf-8')
        if len(out) >= MAX_RESULTS:
            raise ValueError(f'more than {MAX_RESULTS} bytes once stamped')
    return bytes(out + b'\n')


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
    ap.add_argument('--sites', default=SITES_CSV, help='NAP static sites CSV (grounding pool)')
    ap.add_argument('--points', default=POINTS_CSV, help='NAP static points CSV (grounding pool)')
    ap.add_argument('--model', help='stamp model reference into validated JSON')
    args = ap.parse_args(argv)

    if not os.path.exists(args.input):
        print(f'FAIL: {args.input} not found', file=sys.stderr)
        return 1
    try:
        doc = json.loads(_read_text(args.input, MAX_RESULTS), parse_constant=_no_nan)
    except (OSError, ValueError, RecursionError) as e:
        print(f'FAIL: invalid JSON in {args.input}: {e}', file=sys.stderr)
        return 1

    try:
        known_opcs, known_sites, all_ids, brief = _load_grounding_pools(args.brief, args.sites, args.points)
    except (OSError, ValueError, RecursionError, csv.Error) as e:
        print(f'FAIL: invalid grounding input: {e}', file=sys.stderr)
        return 1
    errs = validate_doc(doc, known_opcs, known_sites, all_ids, brief=brief)
    if errs:
        print(f'FAIL ({len(errs)}):', file=sys.stderr)
        for e in errs:
            print(f' - {e}', file=sys.stderr)
        return 1

    if args.model:
        doc['model'] = args.model
    md_text = render_markdown(doc) if args.output_md else None

    if args.model:
        try:
            data = _stamped(doc)
        except (ValueError, RecursionError) as e:
            print(f'FAIL: {args.input} can\'t be written back: {e}', file=sys.stderr)
            return 1
        with open(args.input, 'wb') as fh:
            fh.write(data)

    if args.output_md:
        os.makedirs(os.path.dirname(args.output_md) or '.', exist_ok=True)
        with open(args.output_md, 'w', encoding='utf-8') as fh:
            fh.write(md_text)

    print(f"OK: {len(doc['insights'])} insights validated -> {args.output_md}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
