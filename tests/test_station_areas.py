"""Testes das estações (scripts/station_areas.py).

As regras estão em scripts/station_areas.py e docs/network-model.md. Os dados são sintéticos: um
centro comercial com duas áreas `amenity=charging_station` e um posto solto,
uma área com um só posto, e uma área de serviço de cada lado de uma estrada.
Corre com `venv/bin/python -m unittest discover -s tests`.
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import station_areas  # noqa: E402


def square(lat, lon, d):
    """Um anel fechado [(lat, lon)] de lado 2·d graus."""
    return [(lat - d, lon - d), (lat - d, lon + d), (lat + d, lon + d), (lat + d, lon - d), (lat - d, lon - d)]


def site(sid, code, lat, lon, op='EDP', name=None, kw=50):
    return {'id': sid, 'code': code, 'lat': lat, 'lon': lon, 'operator': op, 'name': name,
            'address': 'Rua A', 'city': 'Lisboa', 'points': [{'kw': kw}, {'kw': 22}]}


class Fixture:
    """Escreve o dump do Overpass, os lugares e o ficheiro à mão num diretório
    temporário, e corre station_areas.build sobre eles."""

    def __init__(self):
        self.els, self.places, self.manual, self.nid = [], [], {'entries': []}, 1

    def node(self, lat, lon, **tags):
        self.nid += 1
        self.els.append({'type': 'node', 'id': self.nid, 'lat': lat, 'lon': lon, 'tags': tags})
        return self.nid

    def area(self, wid, ring, **tags):
        ids = [self.node(*p) for p in ring[:-1]]
        self.els.append({'type': 'way', 'id': wid, 'nodes': ids + ids[:1],
                         'tags': {'amenity': 'charging_station', **tags}})

    def place(self, pid, kind, ring, name=None):
        self.places.append({'id': pid, 'name': name, 'kind': kind, 'rings': [ring]})

    def build(self, sites, planned=None):
        with tempfile.TemporaryDirectory() as d:
            paths = [os.path.join(d, n) for n in ('todos.json', 'places.json', 'manual.json')]
            for p, data in zip(paths, ({'elements': self.els}, {'places': self.places}, self.manual)):
                with open(p, 'w') as f:
                    json.dump(data, f)
            return station_areas.build(sites, *paths, planned=planned)


def mall():
    """Centro comercial: área EDP (2 postos pelo ref), área Galp (2 postos pela
    geometria, mais um lugar sem código) e um posto CapWatt solto."""
    fx = Fixture()
    fx.place('way/100', 'mall', square(38.75, -9.19, 0.002), 'Centro Comercial X')
    fx.area(200, square(38.7495, -9.1905, 0.0002), ref='LSB-00001;LSB-00002', level='-1')
    fx.area(300, square(38.7505, -9.1895, 0.0002))
    fx.node(38.7505, -9.1895, man_made='charge_point', ref='LSB-00003')
    fx.node(38.7506, -9.1895, man_made='charge_point', ref='LSB-00004')
    fx.node(38.7504, -9.1895, man_made='charge_point')
    sites = [site('S1', 'LSB-00001', 38.7495, -9.1905), site('S2', 'LSB-00002', 38.7496, -9.1905),
             site('S3', 'LSB-00003', 38.7505, -9.1895, op='Galp'),
             site('S4', 'LSB-00004', 38.7506, -9.1895, op='Galp'),
             site('S5', 'LSB-00005', 38.7500, -9.1890, op='CapWatt', kw=150)]
    return fx, sites


class StationAreas(unittest.TestCase):
    def test_members_by_ref_and_by_geometry(self):
        fx, sites = mall()
        r = fx.build(sites)
        a = {x['id']: x for x in r['stationAreas']}
        self.assertEqual(a['EST-w200']['sites'], ['S1', 'S2'])
        self.assertEqual(a['EST-w200']['level'], '-1')
        self.assertEqual(a['EST-w300']['sites'], ['S3', 'S4'])
        self.assertEqual(a['EST-w300']['stalls'], 1)
        self.assertEqual(r['of']['S1'], {'stationArea': 'EST-w200'})

    def test_an_area_with_one_site_is_not_a_station(self):
        fx = Fixture()
        fx.area(400, square(40.0, -8.0, 0.0002), ref='PRT-00001')
        r = fx.build([site('S1', 'PRT-00001', 40.0, -8.0)])
        self.assertEqual(r['stationAreas'], [])
        self.assertEqual(r['of'], {})

    def test_name_comes_from_the_place_then_the_nap(self):
        fx, sites = mall()
        r = fx.build(sites)
        self.assertEqual({x['nameFrom'] for x in r['stationAreas']}, {'place'})
        fx = Fixture()
        fx.area(400, square(40.0, -8.0, 0.0002), ref='PRT-00001;PRT-00002')
        r = fx.build([site('S1', 'PRT-00001', 40.0, -8.0, name='Posto Y'),
                      site('S2', 'PRT-00002', 40.0, -8.0, name='Posto Y')])
        self.assertEqual((r['stationAreas'][0]['name'], r['stationAreas'][0]['nameFrom']), ('Posto Y', 'nap'))

    def test_name_from_osm_when_the_sites_that_have_one_agree(self):
        def area(*names, nap=None):
            fx = Fixture()
            fx.area(400, square(40.0, -8.0, 0.0002), ref='PRT-00001;PRT-00002;PRT-00003')
            sites = [site(f'S{i}', f'PRT-0000{i}', 40.0, -8.0, name=nap) for i in (1, 2, 3)]
            for s, n in zip(sites, names):
                s['osm'] = {'name': n} if n else {}
            (a,) = fx.build(sites)['stationAreas']
            return a['name'], a['nameFrom']
        self.assertEqual(area('Loja X', 'Loja X', None), ('Loja X', 'osm'))
        self.assertEqual(area('Loja X', 'Loja Y', None)[1], 'address')
        self.assertEqual(area(None, None, None)[1], 'address')
        self.assertEqual(area('Loja X', 'Loja X', 'Loja X', nap='Posto Y'), ('Posto Y', 'nap'))

    def test_ref_without_node_is_a_finding_only_when_nodes_have_codes(self):
        fx = Fixture()
        fx.area(400, square(40.0, -8.0, 0.0002), ref='PRT-00001;PRT-00002')
        fx.node(40.0, -8.0, man_made='charge_point', ref='PRT-00001')
        fx.node(40.0001, -8.0, man_made='charge_point', ref='PRT-00099')
        r = fx.build([site('S1', 'PRT-00001', 40.0, -8.0), site('S2', 'PRT-00002', 40.1, -8.1)])
        (f,) = r['findings']['areas']
        self.assertEqual(f['missing'], ['S2'])
        self.assertEqual(f['unknown'], ['PRT-00099'])

    def test_planned_codes_are_not_findings(self):
        fx = Fixture()
        fx.area(400, square(40.0, -8.0, 0.0002), ref='PRT-00001;PRT-00002')
        fx.node(40.0, -8.0, man_made='charge_point', ref='PRT-00001')
        fx.node(40.0001, -8.0, man_made='charge_point', ref='PRT-00002')
        fx.node(40.0001, -8.0001, man_made='charge_point', ref='PRT-00050')
        r = fx.build([site('S1', 'PRT-00001', 40.0, -8.0), site('S2', 'PRT-00002', 40.0, -8.0)],
                     planned=[{'id': 'OSM-n1', 'codes': ['PRT-00050'], 'lat': 40.0001, 'lon': -8.0001}])
        self.assertEqual(r['findings']['areas'], [])


class MobiCode(unittest.TestCase):
    def test_an_area_does_not_take_the_site_without_mobi(self):
        # MOBI-ALM-00018 e ALM-00018 são postos diferentes.
        lookup = station_areas.Lookup([site('GLP-ALM-00018', 'ALM-00018', 38.66, -9.2)])
        self.assertIsNone(lookup('MOBI-ALM-00018'))
        self.assertEqual(lookup('ALM-00018')['id'], 'GLP-ALM-00018')


class NoHubs(unittest.TestCase):
    def test_a_place_with_two_station_areas_names_them_and_groups_nothing(self):
        # Os hubs saíram do modelo: o centro comercial só dá o nome às suas
        # estações, e o posto solto fica sozinho.
        fx, sites = mall()
        r = fx.build(sites)
        self.assertNotIn('hubs', r)
        self.assertEqual([a['name'] for a in r['stationAreas']], ['Centro Comercial X'] * 2)
        self.assertTrue(all('hub' not in a for a in r['stationAreas']))
        self.assertNotIn('S5', r['of'])

    def test_one_service_area_per_side(self):
        fx = Fixture()
        fx.place('way/10', 'services', square(39.0, -8.5, 0.001), 'Área de Serviço Z')
        fx.place('way/11', 'services', square(39.0, -8.49, 0.001), 'Área de Serviço Z')
        fx.area(20, square(39.0, -8.5, 0.0002), ref='GDL-00001;GDL-00002')
        fx.area(21, square(39.0, -8.49, 0.0002), ref='GDL-00003;GDL-00004')
        r = fx.build([site('A', 'GDL-00001', 39.0, -8.5), site('B', 'GDL-00002', 39.0, -8.5),
                      site('C', 'GDL-00003', 39.0, -8.49), site('D', 'GDL-00004', 39.0, -8.49)])
        self.assertEqual([a['name'] for a in r['stationAreas']], ['Área de Serviço Z'] * 2)

    def test_manual_exclude_and_name(self):
        fx, sites = mall()
        fx.manual['entries'] = [
            {'id': 'EST-w200', 'name': 'Outro nome', 'source': 'teste', 'checkedAt': '2000-01-01'},
            {'id': 'EST-w300', 'exclude': ['S4'], 'source': 'teste', 'checkedAt': '2000-01-01'},
            {'id': 'EST-w300', 'name': 'sem fonte'},
        ]
        r = fx.build(sites)
        # S4 fora da área Galp: a área fica com um posto e deixa de ser estação.
        (a,) = r['stationAreas']
        self.assertEqual((a['id'], a['name'], a['nameFrom']), ('EST-w200', 'Outro nome', 'manual'))
        self.assertNotIn('S4', r['of'])

    def test_planned_site_outside_any_area_is_listed_nowhere(self):
        fx, sites = mall()
        r = fx.build(sites, planned=[{'id': 'OSM-n9', 'codes': [], 'lat': 38.7500, 'lon': -9.1880},
                                     {'id': 'OSM-n8', 'codes': [], 'lat': 38.7495, 'lon': -9.1905}])
        a = {x['id']: x for x in r['stationAreas']}
        self.assertEqual(a['EST-w200']['planned'], ['OSM-n8'])
        self.assertNotIn('planned', a['EST-w300'])

    def test_no_dump_means_no_keys(self):
        self.assertIsNone(station_areas.build([], '/nonexistent/todos.json'))

    def test_no_places_means_no_keys(self):
        # Without the places the station areas would lose their place names for
        # one run (and get them back on the next): keep what readers had.
        with tempfile.TemporaryDirectory() as d:
            todos = os.path.join(d, 'todos.json')
            with open(todos, 'w') as f:
                json.dump({'elements': []}, f)
            self.assertIsNone(station_areas.build([], todos, os.path.join(d, 'missing.json')))


if __name__ == '__main__':
    unittest.main()
