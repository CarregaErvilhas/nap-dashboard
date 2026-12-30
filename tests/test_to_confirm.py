"""Testes da página "Por confirmar" (scripts/to_confirm.py): o que se lê no texto
livre das duas fontes, com notas reais, e como os elementos do OSM viram postos.
Corre com `venv/bin/python -m unittest discover -s tests`.
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import osm_pt  # noqa: E402
import to_confirm as tc  # noqa: E402


def lead(text):
    return {k: v for k, v in tc.lead_of(text).items() if v}


class Dates(unittest.TestCase):
    def test_the_ways_people_write_a_day(self):
        for text in ('em 2026-07-31', 'em 31-Jul-2026', 'em 31/07/2026', 'em 31 julho 2026', 'em 31.7.2026'):
            self.assertEqual(tc.date_of(text)[0], '2026-07-31', text)

    def test_day_comes_first(self):
        self.assertEqual(tc.date_of('09/12/2026')[0], '2026-12-09')

    def test_the_last_visit_counts(self):
        self.assertEqual(tc.date_of('nada em 2026-07-01, nada em 2026-09-02')[0], '2026-09-02')

    def test_no_date(self):
        for text in ('', None, 'MTA-00082', '2026-13-40', '31-Xyz-2026'):
            self.assertEqual(tc.date_of(text), (None, None), text)


class Leads(unittest.TestCase):
    def test_a_bare_lead_says_nothing_more(self):
        for text in ('Possível novo posto', 'Possivel novo posto', 'Procurar novo posto', 'Possível posto novo'):
            self.assertEqual(lead(text), {}, text)

    def test_visit_speed_and_place(self):
        self.assertEqual(lead('Possível novo posto rápido, , nada no local em 2026-10-07'),
                         {'found': 'empty', 'seen': '2026-10-07', 'speed': 'fast'})
        self.assertEqual(lead('Possívle novo posto lento'), {'speed': 'slow'})
        self.assertEqual(lead('Possível novo posto no ALDI, nada no local em 2026-06-27'),
                         {'found': 'empty', 'seen': '2026-06-27', 'place': 'Aldi'})
        self.assertEqual(lead('Possível novo posto na Av. Dr. João Esteves Simões ou Rua S. João de Deus')['place'],
                         'Av. Dr. João Esteves Simões ou Rua S. João de Deus')

    def test_the_charger_already_there_is_not_the_place(self):
        self.assertEqual(lead('Procurar novo posto, sem ser o MTA-00082, na Rua Fernando Pessoa, nada no local em 31-Jul-2026'),
                         {'found': 'empty', 'seen': '2026-07-31', 'place': 'Rua Fernando Pessoa', 'beside': 'MTA-00082'})
        self.assertEqual(lead('Possível novo posto além do PCN existente da Atlante, nada no local em 2026-10-07')['beside'], 'Atlante')

    def test_works_seen_and_works_to_look_for(self):
        self.assertEqual(lead('Possível novo posto, verificado em 2026-09-13, existem obras no local mas não é certo que sejam para posto de carregamento'),
                         {'found': 'works', 'seen': '2026-09-13'})
        self.assertEqual(lead('Verificar se há alguma obra, nada no local em 2026-07-06'), {'found': 'empty', 'seen': '2026-07-06'})

    def test_two_visits_the_last_one_counts(self):
        self.assertEqual(lead('Nada no local em 2026-07-01, obras no local em 2026-09-02'), {'found': 'works', 'seen': '2026-09-02'})
        self.assertEqual(lead('Obras no local em 2026-07-01, nada no local em 2026-09-02, ver se há obras no local'), {'found': 'empty', 'seen': '2026-09-02'})


class Tasks(unittest.TestCase):
    def test_one_text_several_questions(self):
        self.assertEqual(tc.tasks_of('Verificar se aceita pagamento com cartão bancário, mover para a posição exacta'), ['spot', 'card'])
        self.assertEqual(tc.tasks_of('Move to exact location, check number and type of plugs')[:1], ['spot'])

    def test_words_that_look_like_another_question(self):
        self.assertEqual(tc.tasks_of('Verificar se existe mesmo Chademo neste posto e tensão do CCS'), ['sockets', 'voltage'])
        self.assertEqual(tc.tasks_of('Verificar se ainda existe (subterrâneo)'), ['exists'])
        self.assertEqual(tc.tasks_of('Verificar se aceita activação do posto por QR Code'), ['qr'])
        self.assertEqual(tc.tasks_of('Verificar a corrente máxima na chapa de características'), ['current'])

    def test_what_is_not_understood_is_not_lost(self):
        self.assertEqual(tc.tasks_of('Faltam detalhes'), ['details'])


def node(i, lat, lon, ts='2026-12-01T10:00:00Z', **tags):
    return {'type': 'node', 'id': i, 'lat': lat, 'lon': lon, 'timestamp': ts, 'tags': {k.replace('__', ':'): v for k, v in tags.items()}}


def site(i, lat, lon, element=None, code=None):
    return {'id': i, 'code': code, 'lat': lat, 'lon': lon, 'city': 'Coimbra', 'operator': 'Op', 'address': 'Rua A',
            'points': [{'kw': 50.0, 'connector': 'CCS'}], **({'osm': {'element': element}} if element else {})}


class Power(unittest.TestCase):
    def test_a_number_nobody_can_read_does_not_stop_the_run(self):
        def kw(v):
            return tc.kw_of([{'tags': {'socket:type2:output': v}}])
        self.assertEqual([kw('22 kW'), kw('7,4 kW'), kw('11 kW;22kW'), kw('1.000,5 kW'), kw('muito')], [22.0, 7.4, 22.0, None, None])


class Rows(unittest.TestCase):
    def build(self, sites, dump, planned=(), features=(), operating=()):
        return tc.build({'sites': sites, 'planned': list(planned), 'operating': list(operating), 'generatedAt': 'x'}, dump, features)['rows']

    def test_neighbouring_bays_are_one_trip(self):
        rows = self.build([site('OPC-AAA-00001', 40, -8)], [
            node(1, 40.1, -8.1, man_made='charge_point', operator='X', fixme='Verificar se ainda existe', ts='2026-01-01T00:00:00Z'),
            node(2, 40.1001, -8.1, man_made='charge_point', operator='X', fixme='Verificar se ainda existe', ts='2026-02-01T00:00:00Z'),
            node(3, 40.1001, -8.1, man_made='charge_point', operator='Y', fixme='Verificar se ainda existe')])
        self.assertEqual([r.get('n') for r in rows], [2, 1])
        self.assertEqual((rows[0]['tasks'], rows[0]['raw'], rows[0]['ts']), (['exists'], ['Verificar se ainda existe'], '2026-02-01'))

    def test_unknown_is_no_operator(self):
        rows = self.build([site('OPC-AAA-00001', 40, -8)], [node(1, 40.1, -8.1, man_made='charge_point', operator='unknown', fixme='Verificar')])
        self.assertEqual([r.get('op') for r in rows], [None])

    def test_a_site_partly_being_built_is_being_built(self):
        rows = self.build([site('A', 40, -8)], [
            node(1, 40.1, -8.1, amenity='charging_station', operator='X', fixme='Verificar obras'),
            node(2, 40.1001, -8.1, construction__man_made='charge_point', operator='X', fixme='Verificar obras'),
            node(3, 40.1, -8.1001, planned__man_made='charge_point', operator='X', fixme='Verificar obras')])
        self.assertEqual([(r['n'], r['life']) for r in rows], [(3, 'works')])
        rows = self.build([site('A', 40, -8)], [
            node(1, 40.1, -8.1, amenity='charging_station', operator='X', fixme='x'),
            node(2, 40.1001, -8.1, disused__man_made='charge_point', operator='X', fixme='x')])
        self.assertEqual([(r['n'], r.get('life')) for r in rows], [(2, None)])   # one bay: the site is open

    def test_a_doubt_takes_the_nap_site_by_element_or_code(self):
        rows = self.build([site('OPC-AAA-00001', 40, -8, 'node/1'), site('OPC-AAA-00002', 41, -8, code='AAA-00002')], [
            node(1, 40, -8, amenity='charging_station', fixme='x'), node(2, 41, -8, amenity='charging_station', ref='AAA-00002', fixme='x'),
            node(3, 42, -8, amenity='charging_station', ref='AAA-00002', fixme='x')])
        self.assertEqual([r.get('nap') for r in rows], ['OPC-AAA-00001', 'OPC-AAA-00002', None])

    def test_a_bay_number_as_ref_leaves_it_to_the_socket_ids(self):
        nap = [{**site('IOY-ETR-00026', 40, -8, 'way/9', 'ETR-00026'), 'points': [{'id': '1', 'evse': 'PT*IOY*E*ETR*00026*01'}]},
               {**site('IOY-ETR-00027', 40, -8.001, code='ETR-00027'), 'points': [{'id': '1', 'evse': 'PT*IOY*E*ETR*00027*01'}]}]
        def nap_of(lat=40, **tags):
            row, = self.build(nap, [node(1, lat, -8, man_made='charge_point', fixme='x', **tags)])
            return row.get('nap')
        self.assertEqual(nap_of(ref='73;74', ref__EU__EVSE='PT*IOY*E*ETR*00026*1;PT*IOY*E*ETR*00026*2'), 'IOY-ETR-00026')
        self.assertEqual(nap_of(ref='ETR-00027', ref__EU__EVSE='PT*IOY*E*ETR*00026*1'), 'IOY-ETR-00027')   # the code wins
        self.assertIsNone(nap_of(ref='73;74', ref__EU__EVSE='PT*IOY*E*ETR*00099*1'))
        self.assertIsNone(nap_of(41, ref='73;74', ref__EU__EVSE='PT*IOY*E*ETR*00026*1'))   # 100 km away

    PLANNED = {'id': 'OSM-w9', 'osm': {'element': 'way/9', 'stalls': ['node/1']}, 'lifecycle': 'construction', 'codes': [], 'name': None,
               'operator': 'unknown', 'city': 'Coimbra', 'lat': 40, 'lon': -8, 'npts': 1, 'kw': None, 'connectors': []}

    def test_being_built_is_no_doubt(self):
        dump = [node(1, 40, -8, construction__man_made='charge_point'), node(2, 40.5, -8, construction__amenity='charging_station'),
                node(3, 41, -8, disused__amenity='charging_station')]
        self.assertEqual(self.build([site('A', 40.5, -8, 'node/2')], dump, [self.PLANNED]), [])

    def test_a_site_being_built_takes_the_doubts_of_its_stalls_once(self):
        rows = self.build([site('A', 40, -8)], [node(1, 40, -8, construction__man_made='charge_point', fixme='Verificar obras')], [self.PLANNED])
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]['tasks'], rows[0]['life'], rows[0].get('op')), (['works'], 'works', None))

    def test_the_page_on_olhoposto(self):
        rows = self.build([site('A', 40, -8, 'node/1')], [node(i, 40 + i / 10, -8, amenity='charging_station', fixme='x') for i in (1, 2, 3)],
                          operating=[{'id': 'OSM-w7', 'osm': {'element': 'way/7', 'stalls': ['node/2']}}])
        self.assertEqual([r.get('oop') for r in rows], [None, 'OSM-w7', None])
        rows = self.build([site('A', 40, -8, 'node/1')], [node(1, 40, -8, amenity='charging_station', fixme='x')])
        self.assertEqual(rows[0]['oop'], 'A')

    def test_several_nap_sites_in_one_row_are_all_there_to_pick(self):
        rows = self.build([site('A', 40, -8, 'node/1', code='AAA-00001'), site('B', 40.0001, -8, 'node/2')],
                          [node(i, 40 + (i - 1) / 1e4, -8, amenity='charging_station', operator='X', fixme='x') for i in (1, 2)])
        self.assertEqual([(r['oop'], r['sites']) for r in rows], [('A', [{'id': 'A', 'code': 'AAA-00001'}, {'id': 'B', 'code': 'B'}])])

    def test_the_page_of_any_of_its_bays(self):
        rows = self.build([site('A', 40, -8)], [node(1, 40.1, -8, disused__amenity='charging_station', operator='X', fixme='x'),
                                                node(2, 40.1001, -8, amenity='charging_station', operator='X', fixme='x')],
                          operating=[{'id': 'OSM-n2', 'osm': {'element': 'node/2'}}])
        self.assertEqual([(r['id'], r['oop']) for r in rows], [('OSM-n1', 'OSM-n2')])

    def test_the_codes_written_on_it(self):
        rows = self.build([site('A', 41, -8, code='AAA-00002')], [
            node(1, 40.1, -8, amenity='charging_station', name='Aldi', ref='MOBI-ABC-00114/155', fixme='x'),
            node(2, 42, -8, amenity='charging_station', ref='AAA-00002', fixme='x')])   # that one is 100 km away
        self.assertEqual([r.get('codes') for r in rows], [['MOBI-ABC-00114', 'MOBI-ABC-00155'], None])

    def test_a_lead_next_to_a_site_being_built_says_so(self):
        f = {'id': 'ab', 'geometry': {'type': 'Point', 'coordinates': [-8, 40.0001]}, 'properties': {'name': 'Possível novo posto'}}
        sites, dump = [site('A', 40, -8)], [node(1, 40, -8, construction__man_made='charge_point')]
        self.assertEqual(self.build(sites, dump, [self.PLANNED]), [])
        got, = self.build(sites, dump, [self.PLANNED], [f])   # the site being built is not a row, but the lead knows it
        self.assertEqual((got['id'], got['by'], got['byM'], got['raw']), ('UMAP-ab', 'way/9', 11, ['Possível novo posto']))

    def test_only_for_customers_is_said_on_the_page_and_in_the_feed(self):
        nap = [{**site('A', 40, -8, 'node/1'), 'osm': {'element': 'node/1', 'access': 'customers'}},
               {**site('B', 41, -8, 'node/2'), 'osm': {'element': 'node/2', 'access': 'yes'}}]
        rows = self.build(nap, [node(1, 40, -8, amenity='charging_station', fixme='x'), node(2, 41, -8, amenity='charging_station', fixme='x', access='customers'),
                                node(3, 42, -8, amenity='charging_station', fixme='x', access='customers'), node(4, 43, -8, amenity='charging_station', fixme='x')])
        self.assertEqual([r.get('access') for r in rows], ['customers', None, 'customers', None])   # the model's word counts first
        self.assertEqual({r['id']: r.get('access') for r in tc.to_confirm(rows)}, {'OSM-n3': 'customers', 'OSM-n4': None})

    def test_osm_address_is_kept_and_bare_code_is_not_used_as_name(self):
        rows = self.build([site('A', 40, -8, code='AAA-00001')], [
            node(1, 40.1, -8, amenity='charging_station', name='AGD-00002', operator='EVCE',
                 addr__street='Rua da República', addr__housenumber='5', fixme='Verificar se ainda existe'),
            node(2, 40.2, -8, amenity='charging_station', ref='A1', fixme='Verificar se ainda existe'),
            node(3, 40, -8, amenity='charging_station', name='AAA-00001', ref='AAA-00001', fixme='Verificar se ainda existe')])
        by_id = {r['id']: r for r in rows}
        self.assertIsNone(by_id['OSM-n1'].get('name'))
        self.assertEqual(by_id['OSM-n1'].get('address'), 'Rua da República, 5')
        self.assertEqual(by_id['OSM-n1'].get('codes'), ['AGD-00002'])
        self.assertEqual(by_id['OSM-n2'].get('name'), 'A1')
        self.assertEqual(by_id['OSM-n3'].get('name'), 'Rua A')
        # Planned site address flows into rows and toConfirm.
        planned_rows = self.build([site('A', 40, -8)], [node(1, 40, -8, construction__man_made='charge_point', fixme='Verificar obras')],
                                  planned=[{**self.PLANNED, 'address': 'Rua Planeada, 3'}])
        self.assertEqual(planned_rows[0].get('address'), 'Rua Planeada, 3')


class Feed(unittest.TestCase):
    def test_hints_go_with_the_data(self):
        got = tc.build({'sites': [site('A', 40, -8)]}, [])['hints']
        self.assertLessEqual({'card', 'terminal', 'qr'}, set(got))
        self.assertLessEqual(set(got), set(tc.GROUP))
        for code, h in got.items():
            self.assertEqual(sorted(k for k, v in h.items() if v), ['en', 'pt'], code)

    def test_what_olhoposto_has_no_page_for(self):
        raw = {'raw': ['x'], 'lat': 40, 'lon': -8, 'region': 'mainland'}
        rows = [{**raw, 'src': 'osm', 'id': 'OSM-n1', 'el': 'node/1', 'oop': 'A', 'tasks': ['exists']},
                {**raw, 'src': 'osm', 'id': 'OSM-n2', 'el': 'node/2', 'tasks': ['exists'], 'life': 'disused'},
                {**raw, 'src': 'umap', 'id': 'UMAP-ab', 'lead': {'place': 'Aldi'}, 'by': 'way/9'}]
        a, b = tc.to_confirm(rows)
        self.assertEqual([r['oop'] for r in rows], ['A', a['id'], b['id']])   # every row has its page
        self.assertEqual((a['id'], a['osm'], a['lifecycle'], a['region']), ('OSM-n2', {'element': 'node/2'}, 'unconfirmed', 'CONT'))
        # Photos and comments hang on this id: it must never change.
        self.assertEqual((b['id'], b['name'], b['near'], 'osm' in b), ('CNF-e7554b239a', 'Aldi', 'way/9', False))

    def test_every_row_is_a_question_on_its_stations(self):
        raw = {'raw': ['x'], 'lat': 40, 'lon': -8, 'region': 'mainland'}
        rows = [{**raw, 'src': 'umap', 'id': 'UMAP-ab', 'lead': {'found': 'empty'}},
                {**raw, 'src': 'osm', 'id': 'OSM-n1', 'oop': 'B', 'tasks': ['card'], 'raw': ['TPA?', 'y'], 'access': 'customers',
                 'sites': [{'id': 'B', 'code': 'B1'}, {'id': 'A', 'code': 'A1'}]},
                {**raw, 'src': 'osm', 'id': 'OSM-n2', 'tasks': ['exists']}]
        tc.to_confirm(rows)
        want = [{'stations': ['B', 'A'], 'text': ['TPA?', 'y'], 'tasks': ['card']},
                {'stations': [rows[0]['oop']], 'text': ['x'], 'tasks': [], 'lead': True, 'empty': True},
                {'stations': ['OSM-n2'], 'text': ['x'], 'tasks': ['exists']}]
        self.assertEqual(tc.questions(rows), want)
        self.assertEqual(tc.questions(rows[::-1]), want)   # another order is no change to publish

    def test_a_run_without_the_umap_gives_no_page_it_does_not_publish(self):
        raw = {'raw': ['x'], 'lat': 40, 'lon': -8, 'region': 'mainland', 'src': 'osm', 'tasks': ['exists']}
        rows = [{**raw, 'id': 'OSM-n1', 'el': 'node/1'}, {**raw, 'id': 'OSM-n2', 'el': 'node/2'}]
        tc.to_confirm(rows, {'OSM-n1', None})   # what the last published page had
        self.assertEqual([r.get('oop') for r in rows], ['OSM-n1', None])


class LeadIds(unittest.TestCase):
    """Photos and comments hang on a lead's page: its id must outlive umap's."""
    OLD, OTHER = 'CNF-00000000aa', 'CNF-00000000bb'

    @staticmethod
    def lead(uid, lat=40.0, lon=-8.0, **extra):
        return {'src': 'umap', 'id': f'UMAP-{uid}', 'lat': lat, 'lon': lon, **extra}

    def ids(self, leads, pages, before=()):
        return {k[5:]: v for k, v in tc.lead_ids(leads, pages, before).items()}

    def test_new_umap_ids_keep_the_pages(self):
        pages = {self.OLD: (40.0, -8.0), self.OTHER: (40.00002, -8.0), 'OSM-n1': (41.0, -8.0)}
        leads = [self.lead('x', 40.000018), self.lead('y', 40.000001), self.lead('z', 41.0)]
        # As it happened: the last run already published the new ids, which have no page.
        before = [self.lead('x', 40.000018, oop=tc.new_id(leads[0]))]
        self.assertEqual(self.ids(leads, pages, before), {'x': self.OTHER, 'y': self.OLD, 'z': tc.new_id(leads[2])})

    def test_a_lead_that_moves_keeps_its_page(self):
        moved = self.lead('x', 40.01)
        # Its umap id says it, or the last run does when that id is not the page's own.
        self.assertEqual(self.ids([moved], {tc.new_id(moved): (40.0, -8.0)}), {'x': tc.new_id(moved)})
        self.assertEqual(self.ids([moved], {self.OLD: (40.0, -8.0)}, [self.lead('x', oop=self.OLD)]), {'x': self.OLD})

    def test_one_page_is_never_two_leads(self):
        near = [self.lead('x', 40.00001), self.lead('y', 40.00002)]
        self.assertEqual(self.ids(near, {self.OLD: (40.0, -8.0)}), {'x': self.OLD, 'y': tc.new_id(near[1])})

    def test_another_place_is_a_new_page(self):
        far = self.lead('x', 40.0001)   # 11 m
        self.assertEqual(self.ids([far], {self.OLD: (40.0, -8.0)}), {'x': tc.new_id(far)})

    def test_without_olhoposto_the_last_run_says_it(self):
        before = [self.lead('old', oop=self.OLD), {'src': 'osm', 'id': 'OSM-n1', 'oop': 'OSM-n1', 'lat': 40.0, 'lon': -8.0}]
        self.assertEqual(self.ids([self.lead('old', 40.01)], None, before), {'old': self.OLD})
        self.assertEqual(self.ids([self.lead('new')], None, before), {'new': self.OLD})
        # The same for a page merged into another: it left the list, but its id still answers.
        self.assertEqual(self.ids([self.lead('new')], {'AAA-00001': (40.0, -8.0)}, before), {'new': self.OLD})

    def test_a_merged_page_is_not_swapped_for_one_beside_it(self):
        # OLD left the list (merged) and still answers; OTHER is a lead that is gone.
        before = [self.lead('x', oop=self.OLD)]
        self.assertEqual(self.ids([self.lead('x')], {self.OTHER: (40.0, -8.0)}, before), {'x': self.OLD})

    def test_a_lead_that_comes_back_does_not_share_its_old_page(self):
        x, y = self.lead('x'), self.lead('y')
        ids = self.ids([x, y], None, [self.lead('y', oop=tc.new_id(x))])
        self.assertEqual(ids['y'], tc.new_id(x))
        self.assertRegex(ids['x'], r'^CNF-[0-9a-f]{10}$')
        self.assertNotEqual(ids['x'], ids['y'])

    def test_the_newest_published_list_counts(self):
        old, new = ({'generated': f'2026-12-{d}T06:00:00+00:00', 'rows': [self.lead(d)]} for d in ('20', '21'))
        self.assertEqual(tc.newest(old, new), new['rows'])
        self.assertEqual(tc.newest(None, old), old['rows'])
        self.assertEqual(tc.newest(None, None), [])
        for bad in ({'generated': 'x', 'rows': [None]}, {'generated': 'x', 'rows': [{'id': 'UMAP-x'}]}, {'rows': []}, [], None):
            with self.assertRaises((KeyError, TypeError)):
                tc.checked(bad)

    def test_the_feed_and_the_page_get_the_same_id(self):
        row = self.lead('x', raw=['x'], region='mainland')
        [out] = tc.to_confirm([row], None, {row['id']: self.OLD})
        self.assertEqual((out['id'], row['oop']), (self.OLD, self.OLD))


class Layers(unittest.TestCase):
    def test_only_the_leads_layer_while_the_map_has_it(self):
        leads = f'datalayer_1386222_{tc.LEADS_LAYER}.json'
        def put(name, data):
            with open(os.path.join(d, name), 'w', encoding='utf-8') as fh:
                json.dump(data, fh)
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(tc.umap_features(d))
            put('map_1386222.json', {'properties': {'datalayers': [{'id': 'other'}, {'id': tc.LEADS_LAYER}]}})
            put('datalayer_1386222_other.json', {'features': [{'id': 'not ours'}]})
            self.assertIsNone(tc.umap_features(d))   # no copy of the one it has
            put(leads, {'error': 'x'})
            self.assertIsNone(tc.umap_features(d))   # not an answer, so not an empty layer
            put(leads, {'features': []})
            self.assertEqual(tc.umap_features(d), [])   # emptied by its author: no leads
            put(leads, {'features': [{'id': 'a'}]})
            self.assertEqual(tc.umap_features(d), [{'id': 'a'}])
            put('map_1386222.json', {'properties': {'datalayers': [{'id': 'other'}]}})
            self.assertEqual(tc.umap_features(d), [])   # taken out by its author


class OsmCopy(unittest.TestCase):
    def test_only_what_the_page_lists_carries_its_edit_date(self):
        tags = {'amenity': 'charging_station'}
        out = osm_pt.export_elements({'node/1': {'v': 1, 'lat': 1, 'lon': 1, 't': 'T', 'tags': tags},
                                      'node/2': {'v': 1, 'lat': 1, 'lon': 1, 't': 'T', 'tags': {**tags, 'fixme': 'x'}}})
        self.assertEqual([e.get('timestamp') for e in out], [None, 'T'])


if __name__ == '__main__':
    unittest.main()
