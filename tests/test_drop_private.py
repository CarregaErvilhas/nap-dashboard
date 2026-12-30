"""scripts/drop_private.py: a private charger leaves every input, and only it."""
import json
import os
import sys
import tempfile
import unittest

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import drop_private as dp  # noqa: E402
import network_24h  # noqa: E402
import network_news  # noqa: E402

ST = {'amenity': 'charging_station'}


def node(i, lat, **tags):
    return {'type': 'node', 'id': i, 'lat': lat, 'lon': -9.0, 'tags': tags}


class Drop(unittest.TestCase):
    CODES = ('LSB-00001', 'LSB-00002', 'LSB-00003')

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = tmp.name
        os.makedirs(f'{self.d}/data/umap_cache')
        self.els = [
            node(1, 38.70, **ST, ref='LSB-00001', access='private'),
            node(2, 38.71, **ST, ref='LSB-00002', access='customers'),
            node(3, 38.72, **ST, ref='LSB-00003', access='yes'),
            node(4, 38.70, man_made='charge_point', ref='LSB-00001'),     # of the private site, without saying it
            node(5, 38.75, **ST, access='private', operator='X'),         # only on OSM
            node(6, 38.76, amenity='parking', access='private'),          # no charger
            node(7, 38.77, **{'construction:amenity': 'charging_station'}, access='private'),
            node(8, 38.71, **ST, ref='LSB-00001;LSB-00002'),              # of both: stays
            node(9, 38.72, **{**ST, 'ref:EU:EVSE': 'PT*EDP*E*LSB-00001*1'}, ref='LSB-00003'),   # the ref wins
            node(10, 38.70, **{**ST, 'ref:EU:EVSE': 'PT*EDP*E*LSB-00001*1'}, ref='73;74'),      # bays: the socket id says it
        ]
        self.etl()

    def etl(self):
        lat = {'LSB-00001': 38.70, 'LSB-00002': 38.71, 'LSB-00003': 38.72}
        pd.DataFrame([{'site_id': f'EDP-{c}', 'external_id': c, 'latitude': lat[c], 'longitude': -9.0} for c in self.CODES]
                     ).to_csv(f'{self.d}/data/nap_static_sites.csv', index=False)
        pd.DataFrame([{'point_id': '1', 'point_external_id': f'PT*EDP*E*{c}*1', 'site_id': f'EDP-{c}', 'site_external_id': c}
                      for c in self.CODES]).to_csv(f'{self.d}/data/nap_static_points.csv', index=False)
        for n in ('nap_dynamic_status.csv', 'nap_dynamic_pricing.csv'):
            pd.DataFrame([{'point_id': '1', 'site_id': f'EDP-{c}'} for c in self.CODES]).to_csv(f'{self.d}/data/{n}', index=False)

    def run_it(self, els=None):
        return dp.main(self.d, load_dump=lambda: {'elements': self.els if els is None else els})

    def dump(self):
        with open(f'{self.d}/data/umap_cache/todos.json') as fh:
            return json.load(fh)

    def test_out_of_every_input(self):
        self.assertEqual(self.run_it(), 0)
        for n in dp.CSVS:
            self.assertEqual(sorted(pd.read_csv(f'{self.d}/{n}').site_id), ['EDP-LSB-00002', 'EDP-LSB-00003'], n)
        self.assertEqual([e['id'] for e in self.dump()['elements'] if e.get('tags')], [2, 3, 6, 8, 9])
        self.assertEqual(dp.private(f'{self.d}/data'), {'sites': [{'id': 'EDP-LSB-00001', 'code': 'LSB-00001'}],
                                              'ids': ['EDP-LSB-00001', 'OSM-n1', 'OSM-n5', 'OSM-n7']})

    def test_a_second_run_over_its_own_dump_finds_them_again(self):
        self.run_it()
        first = dp.private(f'{self.d}/data')
        self.etl()
        self.assertEqual(self.run_it(self.dump()['elements']), 0)
        self.assertEqual(dp.private(f'{self.d}/data'), first)

    def test_one_that_opens_comes_back(self):
        self.run_it()
        self.etl()
        els = [node(1, 38.70, **ST, ref='LSB-00001', access='yes'), *self.els[1:3]]
        self.assertEqual(self.run_it(els), 0)
        self.assertEqual(dp.private(f'{self.d}/data')['ids'], [])
        self.assertEqual(len(pd.read_csv(f'{self.d}/data/nap_static_sites.csv')), 3)

    def test_a_charger_also_of_a_code_on_two_sites_stays(self):
        path = f'{self.d}/data/nap_static_sites.csv'
        twice = [{'site_id': f'{op}-LSB-00009', 'external_id': 'LSB-00009', 'latitude': 38.70, 'longitude': -9.0}
                 for op in ('EDP', 'GLP')]
        pd.concat([pd.read_csv(path), pd.DataFrame(twice)]).to_csv(path, index=False)
        self.els.append(node(11, 38.70, **ST, ref='LSB-00001;LSB-00009'))
        self.assertEqual(self.run_it(), 0)
        self.assertIn(11, [e['id'] for e in self.dump()['elements'] if e.get('tags')])

    def test_without_osm_data_it_fails_and_touches_no_csv(self):
        self.assertEqual(self.run_it([]), 1)
        self.assertEqual(len(pd.read_csv(f'{self.d}/data/nap_static_sites.csv')), 3)
        self.assertFalse(os.path.exists(f'{self.d}/{dp.OUT}'))


class Readers(unittest.TestCase):
    def test_the_weekly_news_do_not_call_it_an_exit(self):
        sites = {'A': {'op': 'GLP', 'npts': 2}, 'B': {'op': 'GLP', 'npts': 3}, 'C': {'op': 'X', 'npts': 1}}
        opcs = {'GLP': {'sites': 2, 'points': 5}, 'X': {'sites': 1, 'points': 1}}
        total = {'sites': 3, 'points': 6}
        network_news.drop_codes(sites, opcs, total, {'A', 'C', 'Z'})
        self.assertEqual((list(sites), opcs, total), (['B'], {'GLP': {'sites': 1, 'points': 3}}, {'sites': 1, 'points': 3}))

    def test_the_hourly_job_reads_the_ids_from_the_model_or_stops(self):
        self.assertEqual(network_24h.private_ids(lambda u: b'{"private":["A"]}'), {'A'})
        self.assertEqual(network_24h.private_ids(lambda u: b'{"sites":[]}'), frozenset())   # an older model
        with self.assertRaises(OSError):
            network_24h.private_ids(lambda u: None)


if __name__ == '__main__':
    unittest.main()
