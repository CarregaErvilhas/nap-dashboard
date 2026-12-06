"""Testes da camada «Rede elétrica» do mapa detalhado.

power_tiles.convert decide que elementos `power=*` do OSM entram nos tiles, em
que camada e a partir de que zoom; tiles_pointer.merge muda o current.json sem
perder o ponteiro do outro job. As features são sintéticas, com as etiquetas
que o extrato de Portugal tem (a média tensão como minor_line, o código E-REDES
em `ref`/`nat_ref`). Corre com `venv/bin/python -m unittest discover -s tests`.
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import power_tiles as pt  # noqa: E402
from tiles_pointer import merge, read  # noqa: E402

LINE = {'type': 'LineString', 'coordinates': [[-8.43, 40.34], [-8.42, 40.35]]}
SQUARE = {'type': 'MultiPolygon', 'coordinates': [[[[0, 0], [2, 0], [2, 2], [0, 2], [0, 0]]]]}
POINT = {'type': 'Point', 'coordinates': [-8.42, 40.34]}


def f(geom, **tags):
    tags.setdefault('@type', 'way')
    tags.setdefault('@id', 1)
    return {'type': 'Feature', 'geometry': geom, 'properties': tags}


def one(feature, layer):
    out = [g for g in pt.convert(feature) if g['tippecanoe']['layer'] == layer]
    assert len(out) == 1, out
    return out[0]


class Voltage(unittest.TestCase):
    def test_volts_reads_every_circuit(self):
        self.assertEqual(pt.volts('60000;15000'), [60000, 15000])
        self.assertEqual(pt.volts('400'), [400])
        self.assertEqual(pt.volts('medium'), [])
        self.assertEqual(pt.volts(None), [])

    def test_label_in_kv_with_decimal_comma(self):
        self.assertEqual(pt.kv_label([400000, 220000]), '400/220 kV')
        self.assertEqual(pt.kv_label([60000, 15000, 60000]), '60/15 kV')
        self.assertEqual(pt.kv_label([6600]), '6,6 kV')
        self.assertEqual(pt.kv_label([400]), '400 V')
        self.assertEqual(pt.kv_label([15000, 400]), '15 kV / 400 V')


class Lines(unittest.TestCase):
    def test_medium_voltage_minor_line_is_a_line_from_z11(self):
        g = one(f(LINE, power='minor_line', voltage='15000', operator='E-REDES'), 'lines')
        self.assertEqual(g['properties']['k'], 'line')
        self.assertEqual(g['properties']['kv'], 15)
        self.assertEqual(g['properties']['v'], '15 kV')
        self.assertEqual(g['properties']['op'], 'E-REDES')
        self.assertEqual(g['tippecanoe']['minzoom'], 11)

    def test_zoom_follows_voltage(self):
        z = lambda v: one(f(LINE, power='line', voltage=v), 'lines')['tippecanoe']['minzoom']  # noqa: E731
        self.assertEqual(z('400000'), 4)
        self.assertEqual(z('150000'), 6)
        self.assertEqual(z('60000'), 8)
        self.assertEqual(z('30000'), 10)
        self.assertEqual(z('400'), 13)
        self.assertEqual(one(f(LINE, power='line'), 'lines')['tippecanoe']['minzoom'], 13)

    def test_cable_and_busbar(self):
        self.assertEqual(one(f(LINE, power='cable', voltage='15000'), 'lines')['properties']['k'], 'cable')
        bus = one(f(LINE, power='line', voltage='60000', line='busbar'), 'lines')
        self.assertEqual(bus['tippecanoe']['minzoom'], 14)
        self.assertEqual(bus['properties']['bay'], 1)

    def test_out_of_service_is_left_out(self):
        self.assertEqual(pt.convert(f(LINE, power='line', voltage='60000', disused='yes')), [])
        self.assertEqual(pt.convert(f(LINE, power='line', **{'abandoned:power': 'line'})), [])


class Points(unittest.TestCase):
    def test_poles_and_towers_only_up_close(self):
        self.assertEqual(one(f(POINT, power='pole', **{'@type': 'node'}), 'towers')['tippecanoe']['minzoom'], 14)
        self.assertEqual(one(f(POINT, power='tower', **{'@type': 'node'}), 'towers')['tippecanoe']['minzoom'], 13)

    def test_substation_area_gives_a_point_with_the_eredes_code(self):
        sub = f(SQUARE, power='substation', substation='distribution', voltage='60000;15000',
                name='Subestação da Pampilhosa', ref='0111S5006200', operator='E-REDES')
        p = one(sub, 'points')
        self.assertEqual(p['geometry']['coordinates'], [1.0, 1.0])
        self.assertEqual(p['properties']['ref'], '0111S5006200')
        self.assertEqual(p['properties']['v'], '60/15 kV')
        self.assertEqual(p['properties']['kv'], 60)
        self.assertEqual(p['properties']['id'], 'w1')
        self.assertEqual(p['tippecanoe']['minzoom'], 9)
        a = one(sub, 'areas')
        self.assertEqual(a['tippecanoe']['minzoom'], 12)
        self.assertEqual(set(a['properties']), {'k', 'kv'})

    def test_secondary_substation_node_reads_primary_voltage(self):
        ptd = f(POINT, power='substation', substation='minor_distribution', nat_ref='0312D2059000', ref='0590',
                rating='630 kVA', **{'@type': 'node', '@id': 7, 'voltage:primary': '15000', 'voltage:secondary': '400',
                                     'rating:load_level': '20%-39%', 'number_consumers': '86'})
        out = pt.convert(ptd)
        self.assertEqual([g['tippecanoe']['layer'] for g in out], ['points'])
        p = out[0]['properties']
        self.assertEqual((p['nat_ref'], p['load'], p['cons'], p['rating']), ('0312D2059000', '20%-39%', '86', '630 kVA'))
        self.assertEqual(p['v'], '15 kV / 400 V')
        self.assertEqual(p['id'], 'n7')
        self.assertEqual(out[0]['tippecanoe']['minzoom'], 13)

    def test_plant(self):
        p = one(f(SQUARE, power='plant', **{'plant:source': 'solar', 'plant:output:electricity': '10 MW'}), 'points')
        self.assertEqual((p['properties']['k'], p['properties']['src'], p['properties']['out']), ('plant', 'solar', '10 MW'))

    def test_what_the_map_does_not_draw(self):
        for kind in ('generator', 'insulator', 'terminal', 'portal', 'switch'):
            self.assertEqual(pt.convert(f(POINT, power=kind)), [], kind)
        self.assertEqual(pt.convert(f(POINT, building='yes')), [])


class Files(unittest.TestCase):
    def test_reads_rs_separated_lines_and_refuses_a_short_extract(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = os.path.join(d, 'in.geojsonseq'), os.path.join(d, 'out.geojsonseq')
            with open(src, 'w') as fh:
                fh.write('\x1e' + json.dumps(f(LINE, power='line', voltage='60000')) + '\n')
            self.assertEqual(len(list(pt.read(src))), 1)
            with self.assertRaises(SystemExit):
                pt.main(src, dst)


class Pointer(unittest.TestCase):
    CUR = {'pmtiles': 'portugal-20261203.pmtiles', 'build': '20261203.pmtiles'}

    def test_power_keeps_the_basemap(self):
        out = merge(self.CUR, ['power=power-20261206.pmtiles'])
        self.assertEqual(out, dict(self.CUR, power='power-20261206.pmtiles'))

    def test_basemap_keeps_power(self):
        out = merge(dict(self.CUR, power='power-20261206.pmtiles'), ['pmtiles=portugal-20270109.pmtiles', 'build=20270109.pmtiles'])
        self.assertEqual(out['power'], 'power-20261206.pmtiles')
        self.assertEqual(out['pmtiles'], 'portugal-20270109.pmtiles')

    def test_a_forced_rebuild_gets_its_own_key(self):
        out = merge(dict(self.CUR, power='power-20261206.pmtiles'), ['power=power-20261206-123456-2.pmtiles'])
        self.assertEqual(out['power'], 'power-20261206-123456-2.pmtiles')

    def test_refuses_bad_values_and_a_pointer_without_basemap(self):
        with self.assertRaises(ValueError):
            merge(self.CUR, ['power=../x.pmtiles'])
        with self.assertRaises(ValueError):
            merge(self.CUR, ['other=1'])
        with self.assertRaises(ValueError):
            merge({}, ['power=power-20261206.pmtiles'])

    def test_repair_turns_an_unreadable_pointer_into_an_empty_one(self):
        with tempfile.TemporaryDirectory() as d:
            for body in ('<html>', '[]'):
                p = os.path.join(d, 'current.json')
                with open(p, 'w', encoding='utf-8') as fh:
                    fh.write(body)
                with self.assertRaises(SystemExit):
                    read(p)
                with contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(read(p, repair=True), {})
                with self.assertRaises(ValueError):
                    merge({}, ['power=power-20261206.pmtiles'])
            self.assertEqual(merge({}, ['pmtiles=portugal-20270109.pmtiles', 'build=20270109.pmtiles'])['pmtiles'],
                             'portugal-20270109.pmtiles')


if __name__ == '__main__':
    unittest.main()
