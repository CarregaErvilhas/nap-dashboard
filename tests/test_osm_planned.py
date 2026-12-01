"""Testes dos códigos NAP que a comunidade escreve num posto em construção.

osm_planned.codes_of lê-os no `ref` e no nome do OSM. É o que deixa o
?posto=ALM-00114 encontrar um posto que ainda não está no NAP, e o olh'o'posto
fundi-lo no posto do NAP quando ele chega. Os casos são nomes reais do dump.
Corre com `venv/bin/python -m unittest discover -s tests`.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from osm_planned import codes_of, in_service_units, not_in_nap  # noqa: E402


class Codes(unittest.TestCase):
    def test_slash_replaces_the_last_digits(self):
        self.assertEqual(codes_of('SXL-00085/86'), ['SXL-00085', 'SXL-00086'])
        self.assertEqual(codes_of('ALM-00114/155'), ['ALM-00114', 'ALM-00155'])
        self.assertEqual(codes_of('LSB-01181/1182'), ['LSB-01181', 'LSB-01182'])
        self.assertEqual(codes_of('GDM-00074/75/76'), ['GDM-00074', 'GDM-00075', 'GDM-00076'])

    def test_ellipsis_is_an_inclusive_range(self):
        self.assertEqual(codes_of('MLD-00036…39'), ['MLD-00036', 'MLD-00037', 'MLD-00038', 'MLD-00039'])
        self.assertEqual(len(codes_of('ABF-00100…108')), 9)
        self.assertEqual(codes_of('ABF-00100...102'), ['ABF-00100', 'ABF-00101', 'ABF-00102'])

    def test_a_long_range_keeps_only_its_first_code(self):
        self.assertEqual(codes_of('LSB-00100…199'), ['LSB-00100'])

    def test_ref_and_name_together_without_repeats(self):
        self.assertEqual(codes_of('ALM-00114', 'Posto ALM-00114/155'), ['ALM-00114', 'ALM-00155'])
        self.assertEqual(codes_of('MOBI-CHV-00002', ''), ['CHV-00002'])

    def test_text_without_a_code(self):
        self.assertEqual(codes_of('', None, 'Supercharger Leiria', 'A-1234', 'ABC-123456'), [])


def node(i, lat, lon, **tags):
    return {'type': 'node', 'id': i, 'lat': lat, 'lon': lon, 'box': (lat, lon, lat, lon), 'tags': tags}


def way(i, box, **tags):
    return {'type': 'way', 'id': i, 'lat': (box[0] + box[2]) / 2, 'lon': (box[1] + box[3]) / 2, 'box': box, 'tags': tags}


OPEN = {'amenity': 'charging_station', 'access': 'yes', 'motorcar': 'yes'}


class InService(unittest.TestCase):
    """O critério da comunidade OSM para um posto ao serviço (osm_planned.in_service_units)."""

    def ids(self, items, used=frozenset()):
        return [u['src']['id'] for u in in_service_units(items, set(used))]

    def test_a_public_node_is_in_service(self):
        self.assertEqual(self.ids([node(1, 39.0, -9.0, **OPEN)]), [1])

    def test_customers_count_other_access_does_not(self):
        items = [node(1, 39.0, -9.0, **{**OPEN, 'access': 'customers'}),
                 node(2, 39.1, -9.0, **{**OPEN, 'access': 'private'}),
                 node(3, 39.2, -9.0, **{k: v for k, v in OPEN.items() if k != 'access'})]
        self.assertEqual(self.ids(items), [1])

    def test_motorcar_must_be_yes(self):
        items = [node(1, 39.0, -9.0, **{**OPEN, 'motorcar': 'no'}),
                 node(2, 39.1, -9.0, **{k: v for k, v in OPEN.items() if k != 'motorcar'})]
        self.assertEqual(self.ids(items), [])

    def test_a_way_needs_a_charge_point_in_service_inside(self):
        box = (39.0, -9.0, 39.0005, -8.9995)
        empty = way(10, box, **OPEN)
        self.assertEqual(self.ids([empty]), [])
        building = node(11, 39.0002, -8.9998, **{'construction:man_made': 'charge_point'})
        self.assertEqual(self.ids([empty, building]), [])
        stall = node(12, 39.0002, -8.9998, man_made='charge_point')
        units = in_service_units([empty, stall], set())
        self.assertEqual([u['src']['id'] for u in units], [10])
        self.assertEqual(units[0]['els'], ['node/12'])

    def test_a_node_keeps_the_stalls_within_40_m(self):
        units = in_service_units([node(1, 39.0, -9.0, **OPEN),
                                  node(2, 39.0002, -9.0, man_made='charge_point'),     # ~22 m
                                  node(3, 39.001, -9.0, man_made='charge_point')], set())  # ~110 m
        self.assertEqual(units[0]['els'], ['node/2'])

    def test_a_node_ignores_another_networks_stalls(self):
        units = in_service_units([node(1, 39.0, -9.0, **OPEN, operator='Prio.E'),
                                  node(2, 39.0002, -9.0, man_made='charge_point', brand='Continente Plug&Charge'),
                                  node(3, 39.0001, -9.0, man_made='charge_point', operator='prio.e'),
                                  node(4, 39.0001, -9.0001, man_made='charge_point')], set())
        self.assertEqual(units[0]['els'], ['node/3', 'node/4'])

    def test_construction_sites_are_left_out(self):
        self.assertEqual(self.ids([node(1, 39.0, -9.0, **OPEN)], {('node', 1)}), [])


class NotInNap(unittest.TestCase):
    """O modelo tira os que o NAP já liga a um elemento OSM: o do posto ou um dos seus charge_points."""

    ROWS = [{'id': 'OSM-w1', 'osm': {'element': 'way/1', 'stalls': ['node/2', 'node/3']}},
            {'id': 'OSM-n4', 'osm': {'element': 'node/4'}},
            {'id': 'OSM-n5', 'osm': {'element': 'node/5'}}]

    def test_matched_by_site_or_stall(self):
        sites = [{'osm': {'element': 'node/3'}}, {'osm': {'element': 'node/4'}}, {'osm': None}, {}]
        self.assertEqual([r['id'] for r in not_in_nap(self.ROWS, sites)], ['OSM-n5'])

    def test_nothing_matched(self):
        self.assertEqual(len(not_in_nap(self.ROWS, [])), 3)


if __name__ == '__main__':
    unittest.main()
