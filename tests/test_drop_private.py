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
import private_sites  # noqa: E402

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
                                              'ids': ['EDP-LSB-00001', 'OSM-n1', 'OSM-n5', 'OSM-n7'],
                                              'codes': ['LSB-00001']})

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

    def test_a_wrong_ref_far_away_does_not_hide_a_charger(self):
        self.els.append(node(12, 41.0, **ST, ref='LSB-00001', fixme='x'))
        self.run_it()
        self.assertIn(12, [e['id'] for e in self.dump()['elements'] if e.get('tags')])

    def test_a_socket_the_nap_does_not_have_does_not_keep_a_charger(self):
        ev = 'PT*EDP*E*LSB-0000{}*1'.format
        self.els += [node(13, 38.70, **{**ST, 'ref:EU:EVSE': f'{ev(1)};{ev(8)}'}),   # of the private site, and one unknown
                     node(14, 38.70, **{**ST, 'ref:EU:EVSE': ev(8)}),                # only the unknown one
                     node(15, 38.71, **{**ST, 'ref:EU:EVSE': f'{ev(1)};{ev(2)}'})]   # also of a public site
        self.run_it()
        left = [e['id'] for e in self.dump()['elements'] if e.get('tags')]
        self.assertEqual([i in left for i in (13, 14, 15)], [False, True, True])

    def test_a_code_twice_counts_only_the_sites_with_coordinates(self):
        path = f'{self.d}/data/nap_static_sites.csv'
        pd.concat([pd.read_csv(path), pd.DataFrame([{'site_id': 'GLP-LSB-00001', 'external_id': 'LSB-00001'}])]).to_csv(path, index=False)
        self.run_it()
        self.assertNotIn('EDP-LSB-00001', list(pd.read_csv(path).site_id))

    def test_the_charge_points_of_a_private_area_go_with_it(self):
        cp = {'construction:man_made': 'charge_point'}
        corners = [node(20 + i, lat) for i, lat in enumerate((38.80, 38.80, 38.81, 38.81))]
        for n, lon in zip(corners, (-9.00, -9.01, -9.01, -9.00)):
            n['lon'] = lon
        mid = {'lon': -9.005}
        self.els += [*corners, {'type': 'way', 'id': 30, 'nodes': [20, 21, 22, 23, 20], 'tags': {**ST, 'access': 'private', 'operator': 'X'}},
                     {**node(31, 38.805, **cp, fixme='x'), **mid},
                     {**node(32, 38.805, **cp, access='customers'), **mid},      # says it is open to some
                     {**node(33, 38.805, **cp, operator='Y'), **mid},            # another network's
                     {**node(34, 38.805, **cp, ref='LSB-00003'), **mid},         # a public site of the NAP
                     {**node(35, 38.8101, **cp), **mid}]                         # beside it, not in it
        self.run_it()
        self.assertEqual([e['id'] for e in self.dump()['elements'] if e.get('tags') and e['id'] > 30], [32, 33, 34, 35])
        self.assertIn('OSM-n31', dp.private(f'{self.d}/data')['ids'])

    def test_a_private_charger_the_nap_dropped_keeps_its_code(self):
        self.els += [node(40, 38.9, **ST, ref='LSB-00040;LSB-00041', access='private'), node(41, 38.9, **ST, ref='LSB-00041', access='yes')]
        self.run_it()
        self.assertEqual(dp.private(f'{self.d}/data')['codes'], ['LSB-00001', 'LSB-00040'])

    def test_a_charge_point_without_access_does_not_open_a_code(self):
        # Node 1 (private) and node 4 (no `access`) share LSB-00001, and the site leaves the NAP.
        path = f'{self.d}/data/nap_static_sites.csv'
        sites = pd.read_csv(path)
        sites[sites.external_id != 'LSB-00001'].to_csv(path, index=False)
        self.els += [node(50, 41.0, man_made='charge_point', ref='LSB-00001')]   # the same ref, far away
        self.run_it()
        out = dp.private(f'{self.d}/data')
        self.assertEqual((out['sites'], out['codes']), ([], ['LSB-00001']))
        self.assertIn('EDP-LSB-00001', private_sites.load(f'{self.d}/{dp.OUT}'))
        self.assertIn('OSM-n4', out['ids'])
        left = [e['id'] for e in self.dump()['elements'] if e.get('tags')]
        self.assertNotIn(4, left)
        self.assertIn(50, left)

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
        p = network_24h.private_ids(lambda u: b'{"private":["A"],"privateCodes":["LSB-00001"]}')
        self.assertEqual([x in p for x in ('A', 'EDP-LSB-00001', 'B')], [True, True, False])
        self.assertNotIn('A', network_24h.private_ids(lambda u: b'{"sites":[]}'))   # an older model
        with self.assertRaises(OSError):
            network_24h.private_ids(lambda u: None)

    def test_by_code_also_the_ids_of_the_archive(self):
        p = private_sites.Private(['GLP-GDM-00060', 'OSM-n1'], ['GDM-00060', 'MOBI-FIG-00002'])
        for sid, want in {'GLP-GDM-00060': True, 'GDM-00060': True, 'EDP-GDM-00060': True, 'MOBI-FIG-00002': True, 'GLP-MOBI-FIG-00002': True,
                          'MOBI-GDM-00060': False, 'GLP-MOBI-GDM-00060': False, 'FIG-00002': False, 'EDP-FIG-00002': False, 'GLP-GDM-0006': False}.items():
            self.assertEqual(sid in p, want, sid)
        self.assertEqual(p.key(), private_sites.Private(['GLP-GDM-00060', 'OSM-n2'], ['MOBI-FIG-00002', 'GDM-00060']).key())
        self.assertNotEqual(p.key(), private_sites.Private(['GLP-GDM-00060'], ['GDM-00060']).key())


if __name__ == '__main__':
    unittest.main()
