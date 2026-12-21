"""Tests of the operator table: assets/site/operators.js and scripts/operator_table.py.

Run with `venv/bin/python -m unittest discover -s tests`.
"""
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import duckdb

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import operator_table as ot  # noqa: E402

FIELDS = {'id', 'code', 'name', 'also', 'legal', 'group'}


class Table(unittest.TestCase):
    def test_rows_are_well_formed(self):
        for r in ot.ROWS:
            self.assertLessEqual(set(r), FIELDS, r)
            self.assertRegex(r['id'], r'^[A-Z0-9]{4}$')
            self.assertRegex(r['code'], r'^[A-Z]{3}$')
            self.assertTrue(r['name'])

    def test_no_id_code_or_name_twice(self):
        for col in ('id', 'code'):
            self.assertEqual(len({r[col] for r in ot.ROWS}), len(ot.ROWS), col)
        names = [(ot.norm(n), r['id']) for r in ot.ROWS for n in [r['name'], *r.get('also', [])]]
        self.assertEqual([n for n, _ in names if [m for m, _ in names].count(n) > 1], [])
        self.assertNotIn('', [n for n, _ in names])

    def test_the_id_wins_then_the_name_then_the_site(self):
        self.assertEqual(ot.find('Tesla', 'VIAV')['id'], 'VIAV')
        self.assertEqual(ot.find('Kilometer Low Cost II Serviços, SA')['id'], 'KLCS')
        self.assertEqual(ot.find('Nome Novo', site='VIA-MOBI-CSC-00188')['id'], 'VIAV')
        self.assertIsNone(ot.find('Nome Novo', site='CNT-00012'))
        self.assertIsNone(ot.find(None, site='VIA-OER-00285'))

    def test_a_name_outside_the_table_stays_as_it_is(self):
        self.assertEqual(ot.label('Maksu'), 'Maksu')
        self.assertEqual(ot.label(None, 'XPTO'), 'XPTO')
        self.assertIsNone(ot.label(float('nan'), float('nan')))

    def test_one_group_is_still_two_operators(self):
        self.assertEqual(ot.group_key('REMO'), ot.group_key('Mota Engil II'))
        self.assertNotEqual(ot.key('REMO'), ot.key('Mota Engil II'))

    @unittest.skipUnless(shutil.which('node'), 'needs node')
    def test_the_browser_gives_the_same_answers(self):
        names = [n for r in ot.ROWS for n in [r['name'], r['id'], *r.get('also', []), r.get('legal')] if n]
        for f in ('years.json', 'history.json'):
            with open(os.path.join(ROOT, 'site/data', f), encoding='utf-8') as fh:
                names += [n for n in json.load(fh)['ops'] if n]
        cases = [[n, s] for n in names for s in (None, 'VIA-OER-00285', 'CNT-00012')]
        js = """const fs = require('fs'); eval(fs.readFileSync(process.argv[1], 'utf8'));
          const c = JSON.parse(fs.readFileSync(0, 'utf8')), O = globalThis.NAP_OPS;
          process.stdout.write(JSON.stringify(c.map(([n, s]) => [O.norm(n), (O.find(n, s) || {}).id || null, O.group(n, s).key])));"""
        r = subprocess.run(['node', '-e', js, ot.TABLE_JS], input=json.dumps(cases), capture_output=True, encoding='utf-8', check=True)
        want = [[ot.norm(n), (ot.find(n, site=s) or {}).get('id'), ot.group_key(n, s)] for n, s in cases]
        self.assertEqual(json.loads(r.stdout), want)

    def test_rename_in_duckdb(self):
        con = duckdb.connect()
        con.execute("CREATE TABLE t (o VARCHAR)")
        con.executemany("INSERT INTO t VALUES (?)", [['VVTE'], ['Via Verde Transição Energética, S.A.'], ['Grafia Nova'], ['Galp Electric'], ['Maksu'], [None]])
        con.execute("CREATE TABLE a (n VARCHAR, i VARCHAR)")
        con.executemany("INSERT INTO a VALUES (?, ?)", [['Grafia Nova', 'VIAV'], ['Galp Electric', 'GLPG'], ['Maksu', 'MAKS']])
        ot.rename(con, 't', 'o', 'SELECT n, i FROM a')
        self.assertEqual(con.execute('SELECT o, count(*) FROM t GROUP BY 1 ORDER BY 1 NULLS LAST').fetchall(),
                         [('Galpgeste', 1), ('Maksu', 1), ('Via Verde', 3), (None, 1)])

    def test_public_adds_a_company_number_and_never_a_persons(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'dgeg_opc.csv')
            with open(path, 'w', encoding='utf-8', newline='') as f:
                csv.writer(f).writerows([['entidade', 'nif'], [ot.BY_ID['VIAV']['legal'], '500 000 000'], [ot.BY_ID['ATLA']['legal'], '200000000']])
            rows = {r['id']: r for r in ot.public(path)}
        self.assertEqual(rows['VIAV']['nif'], '500000000')
        self.assertNotIn('nif', rows['ATLA'])
        self.assertEqual(len(rows), len(ot.ROWS))
        self.assertNotIn('nif', ot.BY_ID['VIAV'])


if __name__ == '__main__':
    unittest.main()
