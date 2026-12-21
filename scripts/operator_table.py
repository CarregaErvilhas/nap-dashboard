"""Who is who among the operators (OPC): the table of assets/site/operators.js.

One table for the site (which runs that file), the pipeline (this module) and
the other sites (the `operators` block ohmigo_dataset.py puts in the network
model). It says which names and codes are the same operator; site_operator.py
says who operates a site the NAP publishes without one. Stdlib only.
"""
import csv
import json
import os
import re
import unicodedata

TABLE_JS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'site', 'operators.js')


def load(path=TABLE_JS):
    """The rows of the table, the strict JSON between the <operators> marks."""
    with open(path, encoding='utf-8') as f:
        m = re.search(r'// <operators>[^\n]*\n\s*var TABLE = (\[.*?\]);\s*// </operators>', f.read(), re.S)
    if not m:
        raise SystemExit(f'{path}: no <operators> block')
    return json.loads(m.group(1))


def norm(name):
    """What two spellings of one name have in common: operators.js norm()."""
    s = unicodedata.normalize('NFD', str(name or ''))
    s = re.sub('[\u0300-\u036f]', '', s).lower()
    s = re.sub(r'[^a-z0-9]+', ' ', s)
    return re.sub(r'\b(lda|s a|sa|ltd|unipessoal|sociedade)\b', ' ', s).replace(' ', '')


ROWS = load()
BY_ID = {r['id']: r for r in ROWS}
BY_CODE = {r['code']: r for r in ROWS}
BY_NAME = {}
for _r in ROWS:
    for _n in [_r['name'], *_r.get('also', [])]:
        BY_NAME[norm(_n)] = _r
    if _r.get('legal'):
        BY_NAME.setdefault(norm(_r['legal']), _r)


def _text(x):
    """A name or id as text; None for the empty ones (pandas gives NaN)."""
    return x.strip() or None if isinstance(x, str) else None


def find(name=None, oid=None, site=None):
    """The row of an operator, or None. The NAP's operatorId decides; without a
    known one, the name; then the NAP id of the site (`site`), only when it has
    operator and municipality (VIA-OER-00285), as in operators.js."""
    name, oid = _text(name), _text(oid)
    if oid in BY_ID:
        return BY_ID[oid]
    if not name:
        return None
    m = re.match(r'([A-Z]{3})-(?:MOBI-)?[A-Z]{3}-\d', site or '')
    return BY_NAME.get(norm(name)) or (BY_CODE.get(m.group(1)) if m else None)


def label(name=None, oid=None):
    """The operator's name on the site; one that is not in the table keeps the
    name it came with (or its id)."""
    r = find(name, oid)
    return r['name'] if r else _text(name) or _text(oid)


def key(name=None, oid=None):
    """The same for two names or ids of one operator."""
    r = find(name, oid)
    return r['id'] if r else _text(oid) or norm(name)


def group_key(name, site=None):
    """The entry of Procurar's filter (operators.js group().key)."""
    r = find(name, site=site)
    return norm(r.get('group') or r['name']) if r else norm(name)


def rename(con, table, column, attrs=None):
    """In a DuckDB table, every name in `column` becomes the operator's label.
    `attrs`: a query of (name, operatorId) pairs; a single known ID wins over the name."""
    ids = {}
    for name, oid in con.execute(attrs).fetchall() if attrs else ():
        ids.setdefault(name, set()).add(oid)
    pairs = []
    for (name,) in con.execute(f'SELECT DISTINCT {column} FROM {table} WHERE {column} IS NOT NULL').fetchall():
        known = {i for i in ids.get(name, ()) if i in BY_ID}
        new = label(name, known.pop()) if len(known) == 1 else label(name) if find(name) else name
        if new != name:
            pairs.append((name, new))
    con.execute('CREATE OR REPLACE TEMP TABLE op_labels (old VARCHAR, new VARCHAR)')
    if pairs:
        con.executemany('INSERT INTO op_labels VALUES (?, ?)', pairs)
        con.execute(f'UPDATE {table} SET {column} = l.new FROM op_labels l WHERE {table}.{column} = l.old')
    return len(pairs)


def public(dgeg_csv='data/dgeg_opc.csv'):
    """The rows as the network model publishes them: with the company's tax
    number (NIF) from DGEG's list, when it was read. Only companies' and public
    bodies' numbers (5, 6 and 9), never a person's."""
    nif = {}
    if os.path.exists(dgeg_csv):
        with open(dgeg_csv, encoding='utf-8', newline='') as f:
            for r in csv.DictReader(f):
                n = re.sub(r'\D', '', r.get('nif') or '')
                if re.fullmatch(r'[569]\d{8}', n):
                    nif.setdefault(norm(r.get('entidade')), n)
    out = []
    for r in ROWS:
        n = nif.get(norm(r['legal'])) if r.get('legal') else None
        out.append({**r, 'nif': n} if n else dict(r))
    return out
