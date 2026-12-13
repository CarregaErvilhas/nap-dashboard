"""Testes do OSM de Portugal (scripts/osm_pt.py).

Cobrem o filtro de área, o parsing do state.txt da replicação, o apply de um
osmChange (create/modify/delete, versões, ways e nós de geometria) e o export
no formato da Overpass que o osm_umap.py lê. Corre com
`venv/bin/python -m unittest discover -s tests`.
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from osm_pt import (IncompleteWay, Outline, apply_change, diff_url, export_elements,  # noqa: E402
                    is_charger, parse_state_txt, prune, state_url)
import osm_pt  # noqa: E402

# Quadrado que cobre o continente (lon -10..-8, lat 37..40); tudo o resto fora.
SQUARE = {'ring': [[-10, 37], [-8, 37], [-8, 40], [-10, 40], [-10, 37]]}


def outline():
    fd, path = tempfile.mkstemp(suffix='.json')
    with os.fdopen(fd, 'w') as fh:
        json.dump(SQUARE, fh)
    try:
        return Outline(path)
    finally:
        os.unlink(path)


def change(create='', modify='', delete=''):
    return (f'<osmChange version="0.6"><create>{create}</create>'
            f'<modify>{modify}</modify><delete>{delete}</delete></osmChange>').encode()


def node(nid, lat, lon, version=1, tags=''):
    return f'<node id="{nid}" version="{version}" lat="{lat}" lon="{lon}">{tags}</node>'


def way(wid, refs, version=1, tags='<tag k="amenity" v="charging_station"/>'):
    nds = ''.join(f'<nd ref="{r}"/>' for r in refs)
    return f'<way id="{wid}" version="{version}">{nds}{tags}</way>'


CHARGER = '<tag k="amenity" v="charging_station"/>'


class OutlineTest(unittest.TestCase):
    def test_inside_and_outside(self):
        o = outline()
        self.assertTrue(o.contains(-9.1, 38.7))   # Lisboa
        self.assertFalse(o.contains(-3.7, 40.4))  # Madrid
        self.assertFalse(o.contains(-9.1, 41.2))  # Porto fica fora do quadrado de teste
        self.assertFalse(o.contains(-20.0, 38.0))

    def test_real_area_asset(self):
        # o polígono do Geofabrik: cobre a costa e os pontões, não apanha Espanha
        o = Outline()
        self.assertTrue(o.contains(-9.14, 38.72))    # Lisboa
        self.assertTrue(o.contains(-8.61, 41.15))    # Porto
        self.assertTrue(o.contains(-8.743, 41.368))  # pontão de Matosinhos
        self.assertTrue(o.contains(-25.47, 37.715))  # Açores
        self.assertTrue(o.contains(-16.825, 32.646))  # Madeira
        self.assertFalse(o.contains(-8.72, 42.24))   # Vigo
        self.assertFalse(o.contains(-6.97, 38.88))   # Badajoz
        self.assertFalse(o.contains(-6.95, 37.26))   # Huelva


class TagsTest(unittest.TestCase):
    def test_charger_tags(self):
        self.assertTrue(is_charger({'amenity': 'charging_station'}))
        self.assertTrue(is_charger({'man_made': 'charge_point'}))
        self.assertTrue(is_charger({'construction:amenity': 'charging_station'}))
        self.assertFalse(is_charger({'amenity': 'fuel'}))
        self.assertFalse(is_charger({}))


class StateTxt(unittest.TestCase):
    def test_parses_and_unescapes(self):
        text = ('#Fri Dec 11 19:15:05 UTC 2026\n'
                'sequenceNumber=7410928\n'
                'timestamp=2026-12-11T19\\:14\\:40Z\n')
        self.assertEqual(parse_state_txt(text), (7410928, '2026-12-11T19:14:40Z'))

    def test_diff_url_is_padded_in_groups_of_three(self):
        self.assertEqual(diff_url('https://example/minute', 7410928),
                         'https://example/minute/007/410/928.osc.gz')
        self.assertEqual(diff_url('https://example/minute', 42),
                         'https://example/minute/000/000/042.osc.gz')

    def test_state_url_uses_the_same_layout(self):
        self.assertEqual(state_url('https://example/minute', 7410928),
                         'https://example/minute/007/410/928.state.txt')


class Apply(unittest.TestCase):
    def setUp(self):
        self.o = outline()
        self.els = {}

    def test_new_charger_node_inside_is_kept(self):
        stats = apply_change(self.els, change(create=node(1, 38.7, -9.1, tags=CHARGER)), self.o)
        self.assertEqual(stats['kept'], 1)
        self.assertEqual(self.els['node/1']['tags'], {'amenity': 'charging_station'})

    def test_node_outside_is_dropped(self):
        stats = apply_change(self.els, change(create=node(1, 40.4, -3.7, tags=CHARGER)), self.o)
        self.assertEqual(stats['outside'], 1)
        self.assertNotIn('node/1', self.els)

    def test_charged_node_that_loses_its_tag_is_dropped(self):
        apply_change(self.els, change(create=node(1, 38.7, -9.1, tags=CHARGER)), self.o)
        apply_change(self.els, change(modify=node(1, 38.7, -9.1, version=2)), self.o)
        self.assertNotIn('node/1', self.els)

    def test_old_version_is_ignored(self):
        apply_change(self.els, change(create=node(1, 38.7, -9.1, version=5, tags=CHARGER)), self.o)
        stats = apply_change(self.els, change(modify=node(1, 38.8, -9.2, version=5,
                                                        tags='<tag k="amenity" v="fuel"/>')), self.o)
        self.assertEqual(stats['stale'], 1)
        self.assertEqual(self.els['node/1']['lat'], 38.7)

    def test_delete_is_matched_by_id_without_tags(self):
        apply_change(self.els, change(create=node(1, 38.7, -9.1, tags=CHARGER)), self.o)
        stats = apply_change(self.els, change(delete=node(1, 0, 0, version=2)), self.o)
        self.assertEqual(stats['deleted'], 1)
        self.assertNotIn('node/1', self.els)

    def test_delete_of_unknown_element_is_harmless(self):
        # o spike viu 1M deletes por dia no planeta, todos sem tags
        stats = apply_change(self.els, change(delete=node(999, 0, 0)), self.o)
        self.assertEqual(stats['deleted_unseen'], 1)
        self.assertEqual(self.els, {})

    def test_way_inside_keeps_its_nodes(self):
        xml = change(create=node(1, 38.7, -9.1) + node(2, 38.8, -9.2) + way(10, [1, 2]))
        stats = apply_change(self.els, xml, self.o)
        self.assertEqual(stats['kept'], 1)
        self.assertEqual(self.els['way/10']['nodes'], [1, 2])
        self.assertIn('node/1', self.els)
        self.assertNotIn('tags', self.els['node/1'])

    def test_way_outside_is_dropped(self):
        xml = change(create=node(1, 40.4, -3.7) + node(2, 40.5, -3.6) + way(10, [1, 2]))
        apply_change(self.els, xml, self.o,
                     node_fetch=lambda ids: {1: (-3.7, 40.4), 2: (-3.6, 40.5)})
        self.assertNotIn('way/10', self.els)

    def test_way_with_one_known_node_inside_is_kept_even_if_incomplete(self):
        # chega um nó dentro: a way é de PT, mesmo sem o resto da geometria
        xml = change(create=node(1, 38.7, -9.1) + way(10, [1, 99]))
        stats = apply_change(self.els, xml, self.o, node_fetch=lambda ids: None)
        self.assertEqual(stats['kept'], 1)
        self.assertIn('way/10', self.els)
        self.assertNotIn('node/99', self.els)

    def test_undecidable_way_fails_instead_of_being_lost(self):
        # sem geometria e sem API: o update tem de repetir o diff, não o saltar
        with self.assertRaises(IncompleteWay):
            apply_change(self.els, change(create=way(10, [7, 8])), self.o,
                         node_fetch=lambda ids: None)

    def test_partially_known_way_with_failed_fetch_also_retries(self):
        # um nó conhecido (fora) e outro por resolver: sem a API não se classifica
        self.els['node/1'] = {'v': 1, 'lat': 40.4, 'lon': -3.7}
        with self.assertRaises(IncompleteWay):
            apply_change(self.els, change(create=way(10, [1, 99])), self.o,
                         node_fetch=lambda ids: None)

    def test_retained_way_is_rechecked_when_its_nodes_move_out(self):
        apply_change(self.els, change(create=node(1, 38.7, -9.1) + node(2, 38.8, -9.2)
                                      + way(10, [1, 2])), self.o)
        # mover os dois nós para fora não edita a way, mas ela deixa de ser de PT
        apply_change(self.els, change(modify=node(1, 40.4, -3.7, version=2)
                                      + node(2, 40.5, -3.6, version=2)), self.o)
        self.assertTrue(self.els['way/10'].get('inactive'))
        self.assertNotIn(10, [e['id'] for e in export_elements(self.els) if e['type'] == 'way'])
        # um nó volta a entrar: a way volta sozinha (com as tags que já tinha)
        apply_change(self.els, change(modify=node(1, 38.7, -9.1, version=3)), self.o)
        self.assertNotIn('inactive', self.els['way/10'])
        self.assertIn(10, [e['id'] for e in export_elements(self.els) if e['type'] == 'way'])

    def test_every_action_block_is_processed(self):
        raw = ('<osmChange version="0.6">'
               f'<create>{node(1, 38.7, -9.1, tags=CHARGER)}</create>'
               f'<modify>{node(1, 38.8, -9.2, version=2, tags=CHARGER)}</modify>'
               f'<create>{node(3, 38.9, -9.3, tags=CHARGER)}</create>'
               '</osmChange>').encode()
        apply_change(self.els, raw, self.o)
        self.assertEqual(self.els['node/1']['v'], 2)  # o modify aplicou-se
        self.assertIn('node/3', self.els)              # o segundo <create> não se perde

    def test_charger_node_leaving_pt_keeps_geometry_of_a_kept_way(self):
        apply_change(self.els, change(create=node(1, 38.7, -9.1) + node(2, 38.8, -9.2)
                                      + way(10, [1, 2])), self.o)
        # o nó 2 sai de PT: a way continua de PT (nó 1 dentro) e guarda a geometria
        apply_change(self.els, change(modify=node(2, 40.4, -3.7, version=2)), self.o)
        self.assertIn('way/10', self.els)
        self.assertIn('node/2', self.els)
        self.assertNotIn('tags', self.els['node/2'])
        self.assertEqual((self.els['node/2']['lat'], self.els['node/2']['lon']), (40.4, -3.7))

    def test_way_without_geometry_waits_instead_of_guessing(self):
        # nenhum nó conhecido: não dá para decidir a área
        stats = apply_change(self.els, change(create=way(10, [7, 8])), self.o,
                             node_fetch=lambda ids: {})
        self.assertEqual(stats['incomplete'], 1)
        self.assertNotIn('way/10', self.els)

    def test_missing_nodes_are_fetched(self):
        xml = change(create=way(10, [7, 8]))
        stats = apply_change(self.els, xml, self.o,
                             node_fetch=lambda ids: {7: (-9.0, 38.0), 8: (-9.1, 38.1)})
        self.assertEqual(stats['kept'], 1)
        self.assertEqual(self.els['node/7']['lon'], -9.0)

    def test_untagged_node_updates_geometry_of_a_kept_way(self):
        apply_change(self.els, change(create=node(1, 38.7, -9.1) + way(10, [1])), self.o)
        apply_change(self.els, change(modify=node(1, 38.9, -9.3, version=2)), self.o)
        self.assertEqual(self.els['node/1']['lat'], 38.9)

    def test_prune_drops_unreferenced_geometry_nodes(self):
        apply_change(self.els, change(create=node(1, 38.7, -9.1) + way(10, [1])), self.o)
        apply_change(self.els, change(delete=way(10, [], version=2)), self.o)
        self.assertNotIn('node/1', self.els)

    def test_reapplying_a_diff_changes_nothing(self):
        xml = change(create=node(1, 38.7, -9.1, tags=CHARGER) +
                     node(2, 38.8, -9.2) + way(10, [1, 2]))
        apply_change(self.els, xml, self.o)
        before = json.dumps(self.els, sort_keys=True)
        stats = apply_change(self.els, xml, self.o)
        self.assertEqual(stats['stale'], 3)
        self.assertEqual(json.dumps(self.els, sort_keys=True), before)

    def test_gzipped_change(self):
        import gzip
        raw = gzip.compress(change(create=node(1, 38.7, -9.1, tags=CHARGER)))
        apply_change(self.els, raw, self.o)
        self.assertIn('node/1', self.els)

    def test_relation_is_ignored(self):
        rel = '<relation id="5" version="1"><tag k="amenity" v="charging_station"/></relation>'
        stats = apply_change(self.els, change(create=rel), self.o)
        self.assertEqual(stats['relations_ignored'], 1)


class FetchNodes(unittest.TestCase):
    def test_deleted_node_is_skipped(self):
        # o multi fetch devolve os apagados com visible="false" e sem coordenadas
        xml = (b'<osm version="0.6">'
               b'<node id="1" version="2" lat="38.7" lon="-9.1"/>'
               b'<node id="2" version="3" visible="false"/>'
               b'</osm>')
        orig = osm_pt.fetch
        osm_pt.fetch = lambda url, **kw: xml
        try:
            self.assertEqual(osm_pt.fetch_nodes([1, 2]), {1: (-9.1, 38.7)})
        finally:
            osm_pt.fetch = orig


class Export(unittest.TestCase):
    def test_overpass_shape(self):
        elements = {
            'way/10': {'v': 2, 'nodes': [1, 2], 'tags': {'amenity': 'charging_station'}},
            'node/2': {'v': 0, 'lat': 38.0, 'lon': -9.0},
            'node/1': {'v': 3, 'lat': 38.1, 'lon': -9.1, 'tags': {'amenity': 'charging_station'}},
        }
        out = export_elements(elements)
        self.assertEqual([(e['type'], e['id']) for e in out],
                         [('node', 1), ('node', 2), ('way', 10)])
        self.assertEqual(out[0]['tags'], {'amenity': 'charging_station'})
        self.assertNotIn('tags', out[1])       # nó de geometria
        self.assertEqual(out[2]['nodes'], [1, 2])
        self.assertEqual(out[1]['lat'], 38.0)


if __name__ == '__main__':
    unittest.main()
