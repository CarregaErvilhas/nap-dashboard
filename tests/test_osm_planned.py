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

from osm_planned import codes_of, in_service_units, not_in_nap, operating_findings_md, removed_elements, to_rows, unit  # noqa: E402
import pandas as pd  # noqa: E402
import tempfile  # noqa: E402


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
        self.assertEqual(codes_of('MOBI-CHV-00002', ''), ['MOBI-CHV-00002'])
        self.assertEqual(codes_of('MOBI-CHV-00002/3'), ['MOBI-CHV-00002', 'MOBI-CHV-00003'])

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

    def test_a_way_counts_only_stalls_inside_its_box(self):
        box = (39.0, -9.0, 39.0005, -8.9995)
        site = way(10, box, **OPEN, operator='Galp')
        outside = node(11, 38.9999, -8.9998, man_made='charge_point', operator='Galp')     # ~11 m south
        self.assertEqual(self.ids([site, outside]), [])
        inside_ = node(12, 39.0002, -8.9998, man_made='charge_point', operator='Galp')
        other = node(13, 38.9999, -8.9997, man_made='charge_point', operator='EDP')       # another chain's, outside
        units = in_service_units([site, outside, inside_, other], set())
        self.assertEqual(units[0]['els'], ['node/11', 'node/12'])

    def test_an_untagged_stall_outside_the_box_is_not_the_ways(self):
        box = (39.0, -9.0, 39.0005, -8.9995)
        units = in_service_units([way(10, box, **OPEN, operator='Galp'),
                                  node(12, 39.0002, -8.9998, man_made='charge_point'),
                                  node(13, 38.9999, -8.9997, man_made='charge_point')], set())
        self.assertEqual(units[0]['els'], ['node/12'])

    def test_a_construction_sites_stall_is_not_taken(self):
        stall = node(2, 39.0001, -9.0, man_made='charge_point')
        units = in_service_units([node(1, 39.0, -9.0, **OPEN), stall], {('node', 2)})
        self.assertEqual(units[0]['els'], [])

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


class ToRows(unittest.TestCase):
    """The NAP codes that drop a site: as written, and old_ref expanded."""

    SITES = pd.DataFrame({'site_id': ['X-1', 'X-2'], 'external_id': ['MOBI-CHV-00002', 'ALM-00155'],
                          'latitude': ['41.0', '38.0'], 'longitude': ['-8.0', '-9.0'], 'city': ['Chaves', 'Almada']})

    def rows(self, tags, stall_tags=(), stall_codes=True):
        site = node(1, 39.5, -8.5, **tags)
        stalls = [node(10 + i, 39.5, -8.5, man_made='charge_point', **t) for i, t in enumerate(stall_tags)]
        return to_rows([unit(site, 'operating', stalls, 1)], self.SITES, stall_codes=stall_codes)

    def test_mobi_is_part_of_the_code(self):
        # The NAP has MOBI-CHV-00002 and ALM-00155: neither is the other form's site.
        for ref, skipped in (('MOBI-CHV-00002', 1), ('CHV-00002', 0), ('ALM-00155', 1), ('MOBI-ALM-00155', 0)):
            self.assertEqual(self.rows({**OPEN, 'ref': ref})[1], skipped, ref)

    def test_old_ref_is_expanded(self):
        df, skipped = self.rows(OPEN, [{'old_ref': 'ALM-00114/155'}])
        self.assertEqual((len(df), skipped), (0, 1))
        # Construction sites read it only to be dropped, never as their own code.
        df, skipped = self.rows({**OPEN, 'old_ref': 'ALM-00114/155'}, stall_codes=False)
        self.assertEqual(skipped, 1)

    def test_a_dropped_old_code_is_named(self):
        df, _ = self.rows({**OPEN, 'old_ref': 'PTL-00007'})
        self.assertEqual(df.codes.tolist(), ['PTL-00007'])

    def test_unknown_is_no_operator(self):
        for tags, op in (({'operator': 'unknown'}, ''), ({'operator': ' Unknown '}, ''), ({}, ''),
                         ({'operator': 'unknown', 'brand': 'Galp'}, 'Galp'), ({'operator': 'EDP', 'network': 'Mobi.e'}, 'EDP'),
                         ({'network': 'Mobi.e'}, 'Mobi.e')):
            self.assertEqual(self.rows({**OPEN, **tags})[0].op.tolist(), [op], tags)

    def test_address_is_extracted_and_bare_code_name_is_cleared(self):
        df, _ = self.rows({**OPEN, 'name': 'AGD-00036', 'operator': 'DTE', 'addr:street': 'Rua Principal', 'addr:housenumber': '12'})
        self.assertEqual(df.name.tolist(), [''])
        self.assertEqual(df.addr.tolist(), ['Rua Principal, 12'])
        self.assertEqual(df.codes.tolist(), ['AGD-00036'])
        df2, _ = self.rows({**OPEN, 'addr:street': '   ', 'addr:place': 'Aldeia'})
        self.assertEqual(df2.addr.tolist(), ['Aldeia'])


class Findings(unittest.TestCase):
    """errors.md item 16: OSM text cannot bring its own Markdown into the report."""

    def test_community_text_is_escaped(self):
        rows = [{'id': 'OSM-n1', 'osm': {'element': 'node/1'}, 'codes': [], 'access': 'yes',
                 'name': '[clica](https://x) *já*', 'operator': 'A|B', 'city': None},
                {'id': 'OSM-n2', 'osm': {'element': 'node/2'}, 'codes': ['PTL-00007'], 'access': 'customers',
                 'name': None, 'operator': 'Powerdot', 'city': None},
                {'id': 'OSM-n3', 'osm': {'element': 'node/3'}, 'codes': [], 'access': 'customers'}]
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'item16.md')
            operating_findings_md(rows, path)
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
        self.assertIn('\\[clica\\](https://x) \\*já\\*', text)
        self.assertIn('| A/B |', text)
        self.assertIn('`PTL-00007`', text)        # a dropped code is listed whatever the access
        self.assertIn('Mais 1 só para clientes e sem código', text)

    def test_a_line_break_cannot_split_a_row(self):
        rows = [{'id': 'OSM-n1', 'osm': {'element': 'node/1'}, 'codes': [], 'access': 'yes',
                 'name': 'Linha 1\nLinha 2', 'operator': None, 'city': None}]
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'item16.md')
            operating_findings_md(rows, path)
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
        self.assertIn('| Linha 1 Linha 2 |', text)


class Removed(unittest.TestCase):
    @staticmethod
    def el(n, **tags):
        return {'type': 'node', 'id': n, 'lat': 41.0, 'lon': -8.0, 'tags': {k.replace('__', ':'): v for k, v in tags.items()}}

    def test_a_removed_charge_point_keeps_the_codes_it_had(self):
        got = removed_elements([self.el(1, removed__man_made='charge_point', old_ref='0001PL0003'),
                                self.el(2, removed__amenity='charging_station', ref='ALM-00114/155'),
                                self.el(3, removed__man_made='charge_point')])
        self.assertEqual(got[0], {'osm': {'element': 'node/1'}, 'codes': ['0001PL0003'], 'lat': 41.0, 'lon': -8.0})
        self.assertEqual(got[1]['codes'], ['ALM-00114', 'ALM-00155'])
        self.assertEqual(got[2]['codes'], [])

    def test_mobi_is_part_of_the_code(self):
        got = removed_elements([self.el(1, removed__man_made='charge_point', ref='MOBI-ALM-00018/19'),
                                self.el(2, removed__man_made='charge_point', ref='ALM-00020'),
                                self.el(3, man_made='charge_point', ref='MOBI-ALM-00020')])
        self.assertEqual([r['codes'] for r in got],
                         [['MOBI-ALM-00018', 'MOBI-ALM-00019'], ['ALM-00020']])
        # Each code has its own prefix.
        for ref in ('MOBI-ALM-00018/ALM-00020', 'ALM-00018/MOBI-ALM-00020'):
            got = removed_elements([self.el(1, removed__man_made='charge_point', ref=ref)])
            self.assertEqual(got[0]['codes'], ref.split('/'))

    def test_text_beside_a_code_does_not_keep_it_removed(self):
        live = self.el(2, man_made='charge_point', ref='ALM-00114')
        old = lambda ref: self.el(1, removed__man_made='charge_point', ref=ref)
        self.assertEqual(removed_elements([old('Posto ALM-00114'), live]), [])
        self.assertEqual(removed_elements([old('Posto 7'), live])[0]['codes'], ['Posto 7'])

    def test_a_grouped_ref_split_over_new_nodes_is_not_removed(self):
        old = self.el(1, removed__man_made='charge_point', ref='ALM-00114/155')
        new = [self.el(2, man_made='charge_point', ref='ALM-00114'), self.el(3, man_made='charge_point', ref='ALM-00155')]
        self.assertEqual(removed_elements([old, *new]), [])
        self.assertEqual(removed_elements([old, new[0]])[0]['codes'], ['ALM-00155'])

    def test_the_ref_of_an_area_does_not_keep_a_charger(self):
        # Continente Matosinhos: the area still listed the code of the one taken away.
        area = {**self.el(9, amenity='charging_station', ref='0001PL0003;0001PL0011'), 'type': 'way'}
        got = removed_elements([area, self.el(1, removed__man_made='charge_point', old_ref='0001PL0003')])
        self.assertEqual([r['codes'] for r in got], [['0001PL0003']])

    def test_a_charger_there_again_or_drawn_anew_is_not_removed(self):
        got = removed_elements([self.el(1, removed__man_made='charge_point', man_made='charge_point'),
                                self.el(2, removed__man_made='charge_point', old_ref='A1'),
                                self.el(3, man_made='charge_point', ref='A1'),
                                self.el(4, disused__man_made='charge_point', ref='A2')])
        self.assertEqual(got, [])


if __name__ == '__main__':
    unittest.main()
