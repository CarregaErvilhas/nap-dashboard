#!/usr/bin/env python3
"""Operator names and codes the operator table does not cover (docs/pipeline.md).

Every source names the operators its own way; assets/site/operators.js is the
one table that says who is who. This checks it against what this run read: the
NAP, MOBI.E, OSM and DGEG, plus what Procurar's filter would split or leave
empty. Finding cases is not an error: the exit code is 0, and refresh.yml turns
the report into an issue.

Run from the root, after the build:  python3 scripts/operator_names.py
Writes data/operator_names.md, empty when there is nothing to review.
Stdlib only.
"""
import csv
import json
import os
import re
from collections import Counter, defaultdict

import operator_table
from feed_safe import MB, load_json

SITES = 'site/data/sites.json'
OUT = 'data/operator_names.md'

# Filter entries (operators.js keys) with nothing in the NAP that were checked: no NAP
# operator is the same company. The reason is for whoever reads this next.
REVIEWED = {
    'gaprei': 'only under construction, no namesake in the NAP',
    'unknown': 'what OSM has where nobody knows the operator',
}
# NAP codes that really are several operators: code -> the entries (their keys)
# checked. Another name under the same code is reported again.
REVIEWED_SPLIT = {}
# Names OSM has as operator at NAP sites that are no operator of ours.
REVIEWED_OSM = {
    'lidl': 'owns the place; the NAP says who operates the charger',
    'unknown': 'what OSM has where nobody knows the operator',
}
OSM_MIN = 3  # NAP sites with a name in OSM before it counts
# First words too common to suggest that two names are the same operator.
GENERIC = {'energia', 'green', 'mobi', 'mobilidade', 'municipio', 'parques', 'via'}


def group_keys(sites):
    """The filter entry of each site (operators.js group(), in Python)."""
    return [operator_table.group_key(s.get('op'), s.get('oop')) if s.get('op') else '' for s in sites]


def rows_of(path):
    """A pipeline CSV's rows; none when this run did not make it."""
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def new_in_sources(data='data', skipped=None):
    """What each source calls an operator and the table does not know:
    [(source, code or name)]. A source this run did not fetch is skipped.
    If `skipped` is a list, sources that exist but failed to read/parse are appended."""
    out = []
    nap = {((r.get('operator_id') or '').strip(), (r.get('operator_name') or '').strip())
           for r in rows_of(f'{data}/nap_static_sites.csv')}
    out += [('NAP (`operatorId`)', i) for i in sorted({i for i, _ in nap} - set(operator_table.BY_ID) - {''})]
    # A new spelling of a known operator still groups by its id, but the archive
    # keeps names alone: without it here the history of that operator breaks.
    out += [(f'NAP (nome de `{i}`)', n) for i, n in sorted(nap)
            if n and i in operator_table.BY_ID and operator_table.find(n) is not operator_table.BY_ID[i]]
    # A supplied name with no operator_id (e.g. lone site where filter checks find nothing).
    out += [('NAP (nome sem `operatorId`)', n) for n in sorted({n for i, n in nap if n and not i})
            if not operator_table.find(n)]
    try:
        stations = load_json(f'{data}/mobie_stations.json', 64 * MB)['stations']
        parties = {str(s.get('partyId') or '').strip() for s in stations} - {''}
    except FileNotFoundError:
        parties = set()
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        parties = set()
        if skipped is not None:
            skipped.append('data/mobie_stations.json')
    out += [('MOBI.E (`partyId`)', c) for c in sorted(parties - set(operator_table.BY_CODE))]
    try:
        sites = load_json(f'{data}/ohmigo_chargers.json', 128 * MB)['sites']
        names = Counter((s.get('osm') or {}).get('operator') for s in sites)
    except FileNotFoundError:
        names = Counter()
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        names = Counter()
        if skipped is not None:
            skipped.append('data/ohmigo_chargers.json')
    # One site alone may be a mapping slip; a name in use shows up on more.
    out += [('OSM (`operator`)', n) for n, c in sorted(names.items(), key=lambda x: str(x[0]))
            if n and c >= OSM_MIN and not operator_table.find(n) and operator_table.norm(n) not in REVIEWED_OSM]
    companies = {operator_table.norm(r.get('entidade')) for r in rows_of(f'{data}/dgeg_opc.csv')}
    if companies:
        out += [('DGEG (`legal` que já não está na lista)', r['legal']) for r in operator_table.ROWS
                if r.get('legal') and operator_table.norm(r['legal']) not in companies]
    return out


def not_in_tracker(data='data'):
    """The table's ids that the PCVE tracker's CPO tab has under neither code.
    Only our own ids leave this function: the tracker's data is not ours to
    publish, so this goes to the run's log and not to the issue."""
    known = {(r.get(k) or '').strip() for r in rows_of(f'{data}/opc_registry_authority.csv')
             for k in ('party_id', 'party_code')} - {''}
    return [r['id'] for r in operator_table.ROWS if not known & {r['id'], r['code']}] if known else []


def first_word(name):
    w = re.findall(r'\w+', name.lower())
    return w[0] if w and len(w[0]) >= 3 and w[0] not in GENERIC else None


def findings(sites, keys, reviewed=REVIEWED, reviewed_split=REVIEWED_SPLIT):
    """(split, empty, orphan): NAP code -> its entries' names; names of an entry
    with no NAP site -> likely NAP names; NAP codes of sites with no entry."""
    names, in_nap = defaultdict(set), set()
    by_code, orphan = defaultdict(set), set()
    for s, k in zip(sites, keys):
        if s.get('op'):
            names[k].add(s['op'])
        if s.get('lc'):  # planned or under construction: OSM's, not in the NAP
            continue
        code = (s.get('oop') or '').split('-')[0]
        if not k:
            orphan.add(code or s['ext'])
            continue
        in_nap.add(k)
        if code:
            by_code[code].add(k)
    names = dict(names)  # a lookup must not add entries from here on
    split = {c: sorted(min(names.get(k, {k})) for k in ks) for c, ks in by_code.items()
             if len(ks) > 1 and not ks <= set(reviewed_split.get(c, ()))}
    empty = {}
    for k in names:
        if k and k not in in_nap and k not in reviewed:
            words = {first_word(n) for n in names[k]} - {None}
            empty[min(names[k])] = sorted(
                min(names[o]) for o in in_nap if o in names and words & {first_word(n) for n in names[o]})
    return split, empty, sorted(orphan)


def code(s):
    """Third-party text in an issue: one line, in a code span it cannot leave."""
    return '`' + ' '.join(str(s).replace('`', "'").split())[:120] + '`'


def report(split, empty, orphan, new=()):
    """No counts: refresh.yml comments on the issue when this text changes."""
    if not (split or empty or orphan or new):
        return ''
    out = ['Nomes ou códigos de operadores que a tabela `assets/site/operators.js` não conhece. '
           'Se for um operador que já lá está, acrescentar o nome ao `also` da linha dele; se for novo, uma linha nova. '
           'Se não for um operador, ou for mesmo outro, acrescentar a `REVIEWED`, `REVIEWED_SPLIT` ou `REVIEWED_OSM` '
           'em `scripts/operator_names.py`, com o motivo.']
    if new:
        out += ['', '### Nas fontes, mas fora da tabela', '']
        out += [f'- {src}: {code(x)}' for src, x in new]
    if split:
        out += ['', '### Um código do NAP, várias opções no filtro', '']
        out += [f'- {code(c)}: ' + ', '.join(map(code, split[c])) for c in sorted(split)]
    if empty:
        out += ['', '### Opções sem nenhum posto do NAP (escolhê-las não lista nada)', '']
        out += [f'- {code(n)}' + (': talvez ' + ', '.join(map(code, empty[n])) if empty[n] else '')
                for n in sorted(empty)]
    if orphan:
        out += ['', '### Postos do NAP sem operador, fora de todas as opções', '',
                'A regra do código no EVSE (`scripts/site_operator.py`) não os resolveu.', '']
        out += [f'- {code(c)}' for c in orphan]
    return '\n'.join(out) + '\n'


def main():
    with open(SITES, encoding='utf-8') as f:
        sites = json.load(f)['sites']
    found = findings(sites, group_keys(sites))
    skipped = []
    new = new_in_sources(skipped=skipped)
    if skipped:
        print(f"::warning::operator_names: incomplete check, failed to read {', '.join(skipped)}")
        raise SystemExit(2)
    text = report(*found, new)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(text)
    n = sum(map(len, found)) + len(new)
    missing = not_in_tracker()
    if missing:
        print('operator_names: not in the tracker under either code: ' + ', '.join(missing))
    print(f'::warning::operator_names: {n} case(s) to review, see {OUT}' if n else 'operator_names OK')


if __name__ == '__main__':
    main()
