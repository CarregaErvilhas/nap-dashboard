#!/usr/bin/env python3
"""Operators that Procurar's filter splits or leaves empty (docs/pipeline.md).

The NAP and OSM write one operator in several ways, and find.js groups them by
name with a list of aliases. A new or renamed operator is not on that list, so
its sites end up under an entry of their own. Groups the sites with find.js's
own code and reports what a person has to decide. Finding cases is not an error:
the exit code is 0, and refresh.yml turns the report into an issue.

Run from the root, after the build:  python3 scripts/operator_names.py
Writes data/operator_names.md, empty when there is nothing to review.
Stdlib + node only.
"""
import json
import re
import subprocess
from collections import defaultdict

FIND_JS = 'assets/site/find.js'
SITES = 'site/data/sites.json'
OUT = 'data/operator_names.md'

# Entries (find.js keys) with nothing in the NAP that were checked: no NAP
# operator is the same company. The reason is for whoever reads this next.
REVIEWED = {
    'chargingtogether': 'only under construction, no namesake in the NAP',
    'gaprei': 'only under construction, no namesake in the NAP',
    'logicalgravity': 'only under construction, no namesake in the NAP',
    'truekare': 'only under construction, no namesake in the NAP',
    'unknown': 'what OSM has where nobody knows the operator',
}
# NAP codes that really are several operators: code -> the entries (find.js keys)
# checked. Another name under the same code is reported again.
REVIEWED_SPLIT = {}
# First words too common to suggest that two names are the same operator.
GENERIC = {'energia', 'green', 'mobi', 'mobilidade', 'municipio', 'parques', 'via'}


def group_keys(sites, find_js=FIND_JS):
    """The filter entry of each site, from find.js's own opOf()."""
    with open(find_js, encoding='utf-8') as f:
        m = re.search(r'// <operator-names>[^\n]*\n(.*?)// </operator-names>', f.read(), re.S)
    if not m:
        raise SystemExit(f'{find_js}: no <operator-names> block')
    js = (m.group(1) + "\nprocess.stdout.write(JSON.stringify("
          "JSON.parse(require('fs').readFileSync(0, 'utf8')).map(opOf)));")
    slim = [{'op': s.get('op'), 'oop': s.get('oop')} for s in sites]
    r = subprocess.run(['node', '-e', js], input=json.dumps(slim), capture_output=True,
                       encoding='utf-8', check=True)
    return json.loads(r.stdout)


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


def report(split, empty, orphan):
    """No counts: refresh.yml comments on the issue when this text changes."""
    if not (split or empty or orphan):
        return ''
    out = ['Operadores novos ou renomeados que o filtro «Operador» do Procurar não junta. '
           'Se for o mesmo operador, acrescentar o nome a `OP_ALIAS` em `assets/site/find.js`; '
           'se não for, a `REVIEWED` (ou `REVIEWED_SPLIT`, para um código com vários operadores) '
           'em `scripts/operator_names.py`, com o motivo.']
    if split:
        out += ['', '### Um código do NAP, várias opções no filtro', '']
        out += [f'- {code(c)}: ' + ', '.join(map(code, split[c])) for c in sorted(split)]
    if empty:
        out += ['', '### Opções sem nenhum posto do NAP (escolhê-las não lista nada)', '']
        out += [f'- {code(n)}' + (': talvez ' + ', '.join(map(code, empty[n])) if empty[n] else '')
                for n in sorted(empty)]
    if orphan:
        out += ['', '### Postos do NAP sem operador, fora de todas as opções', '',
                'Juntar o código em `opOf()`, em `assets/site/find.js`.', '']
        out += [f'- {code(c)}' for c in orphan]
    return '\n'.join(out) + '\n'


def main():
    with open(SITES, encoding='utf-8') as f:
        sites = json.load(f)['sites']
    found = findings(sites, group_keys(sites))
    text = report(*found)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(text)
    n = sum(map(len, found))
    print(f'::warning::operator_names: {n} case(s) to review, see {OUT}' if n else 'operator_names OK')


if __name__ == '__main__':
    main()
