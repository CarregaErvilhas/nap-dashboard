"""Tests of scripts/operator_names.py: operators Procurar's filter splits or leaves empty.

Run with `venv/bin/python -m unittest discover -s tests`.
"""
import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import operator_names as on  # noqa: E402


def nap(op, oop):
    return {'ext': oop, 'op': op, 'oop': oop}


def osm(op):
    return {'ext': 'OSM-w1', 'op': op, 'oop': 'OSM-w1', 'lc': 'construction'}


@unittest.skipUnless(shutil.which('node'), 'needs node')
class OperatorNames(unittest.TestCase):
    def find(self, *sites):
        return on.findings(sites, on.group_keys(sites, os.path.join(ROOT, on.FIND_JS)), reviewed={'ok': ''})

    def test_continente_is_one_entry(self):
        # CNT-2 is one the NAP publishes with no operator: nap_etl.py already gave it
        # the one of its EVSE code (site_operator.py), so sites.json has it.
        sites = [nap('Modelo Continente Hipermercados, S.A.', 'CNT-1'),
                 nap('Modelo Continente Hipermercados, S.A.', 'CNT-2'), osm('Continente')]
        self.assertEqual(on.group_keys(sites, os.path.join(ROOT, on.FIND_JS)), ['continente'] * 3)
        self.assertEqual(self.find(*sites), ({}, {}, []))

    def test_osm_names_join_their_nap_operator(self):
        sites = [nap('Mota-Engil Renewing', 'MOT-1'), osm('Mota Engil II'), nap('REMO', 'REM-1'), osm('REMO'),
                 nap('Galp Power OPC', 'GLP-1'), osm('Galp Electric')]
        self.assertEqual(on.group_keys(sites, os.path.join(ROOT, on.FIND_JS)),
                         ['remomotaengil'] * 4 + ['galppower'] * 2)
        self.assertEqual(self.find(*sites), ({}, {}, []))

    def test_osm_names_proven_by_the_nap_code(self):
        sites = [nap('WOWPLUG', 'TRK-1'), osm('True Kare'), nap('uCharge', 'LOG-1'), osm('Logical Gravity'),
                 nap('Iberdrola | BP Pulse', 'FCT-1'), osm('Fast Charging Together'),
                 nap('Zunder', 'ZUN-1'), nap('Zunder Portugal', 'ZUP-1')]
        keys = on.group_keys(sites, os.path.join(ROOT, on.FIND_JS))
        self.assertEqual(keys[::2], keys[1::2])
        self.assertEqual(self.find(*sites), ({}, {}, []))

    def test_a_new_spelling_goes_by_the_nap_code(self):
        sites = [nap('Via Verde Transição Energética, S.A.', 'VIA-1'), nap('VVTE', 'VIA-2'),
                 nap('Nome Novo, S.A.', 'VIA-OER-00003'), nap('Nome Novo, S.A.', 'VIA-MOBI-CSC-00004')]
        self.assertEqual(on.group_keys(sites, os.path.join(ROOT, on.FIND_JS)), ['viaverde'] * 4)

    def test_a_code_that_may_be_a_municipality_joins_nothing(self):
        sites = [nap('Modelo Continente Hipermercados, S.A.', 'CNT-0001PL0001'), nap('Outro Operador', 'CNT-00012')]
        self.assertEqual(on.group_keys(sites, os.path.join(ROOT, on.FIND_JS)), ['continente', 'outrooperador'])
        self.assertEqual(self.find(*sites)[0], {'CNT': ['Modelo Continente Hipermercados, S.A.', 'Outro Operador']})

    def test_table_has_no_code_or_name_twice(self):
        with open(os.path.join(ROOT, on.FIND_JS), encoding='utf-8') as f:
            block = f.read().split('// <operator-names>')[1].split('\n', 1)[1].split('// </operator-names>')[0]
        js = block + """
          var codes = OPERATORS.flatMap(r => r[0].split(' '));
          var names = OPERATORS.flatMap(r => Array.from(new Set(r.slice(1).map(opNorm))));
          var twice = a => a.filter((x, i) => a.indexOf(x) !== i);
          process.stdout.write(JSON.stringify([twice(codes), twice(names), codes.length > 0]));"""
        r = subprocess.run(['node', '-e', js], capture_output=True, encoding='utf-8', check=True)
        self.assertEqual(json.loads(r.stdout), [[], [], True])

    def test_renamed_operator_keeps_its_code(self):
        split, _, _ = self.find(nap('Velha Marca', 'XYZ-1'), nap('Nova Marca, Lda', 'XYZ-2'))
        self.assertEqual(split, {'XYZ': ['Nova Marca, Lda', 'Velha Marca']})

    def test_reviewed_split_covers_only_the_names_checked(self):
        sites = [nap('Um', 'XYZ-1'), nap('Dois', 'XYZ-2')]
        ok = {'XYZ': {'um', 'dois'}}
        self.assertEqual(on.findings(sites, ['um', 'dois'], {}, ok)[0], {})
        sites.append(nap('Três', 'XYZ-3'))
        self.assertEqual(on.findings(sites, ['um', 'dois', 'tres'], {}, ok)[0], {'XYZ': ['Dois', 'Três', 'Um']})

    def test_a_nap_site_still_without_operator_is_an_orphan(self):
        # No special case for CNT any more: what the EVSE rule could not fill is reported.
        self.assertEqual(self.find(nap(None, 'CNT-1'), osm('Outra')), ({}, {'Outra': []}, ['CNT']))

    def test_brand_with_nothing_in_the_nap(self):
        _, empty, _ = self.find(nap('Faísca Serviços de Energia', 'FSC-1'), osm('Faísca'), osm('Outra'), osm('OK'))
        self.assertEqual(empty, {'Faísca': ['Faísca Serviços de Energia'], 'Outra': []})

    def test_nap_site_without_operator(self):
        self.assertEqual(self.find(nap(None, 'XYZ-1'), osm(None))[2], ['XYZ'])

    def test_report(self):
        self.assertEqual(on.report({}, {}, []), '')
        text = on.report({}, {'a`\n@b': []}, [])
        self.assertIn("- `a' @b`\n", text)


if __name__ == '__main__':
    unittest.main()
