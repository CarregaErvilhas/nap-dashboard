"""Testes das paragens de autoestrada (scripts/motorway_stops.py).

Uma autoestrada sintética em linha reta para leste, a A99, com uma área de
serviço de cada lado, uma saída e um ramal de volta. Corre com
`venv/bin/python -m unittest discover -s tests`.
"""
import gzip
import json
import os
import sys
import tempfile
import time
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import motorway_stops as ms  # noqa: E402


def site(sid, lat, lon, ccs=((50, 1),), shared=None, area=None, model=None, down=1.0, access=None, **more):
    """`ccs` = [(kW, quantas tomadas no mesmo carregador)]."""
    pts = [{'id': f'{sid}-{u}-{i}', 'dc': True, 'connector': 'CCS', 'kw': kw, 'unit': u, **({'model': 0} if model else {})}
           for u, (kw, n) in enumerate(ccs) for i in range(n)]
    s = {'id': sid, 'lat': lat, 'lon': lon, 'region': 'CONT', 'city': f'Vila {sid}', 'points': pts,
         'history': {'down': down}, 'osm': {}, **more}
    if shared:
        s['osm']['sharedKw'] = shared
    if access:
        s['osm']['access'] = access
    if model:
        s['models'] = [{'variants': [{'cars': model}]}]
    if area:
        s['places'] = [{'type': 'services', 'osm': area, 'name': 'Área de Serviço do Alto', 'm': 0}]
    return s


class Rule(unittest.TestCase):
    def test_one_shared_charger_is_slow(self):
        r = ms.rate([site('A', 41, -8, ccs=((60, 2),), shared=60)])
        self.assertEqual((r['tier'], r['how'], r['fullKw'], r['second']), ('slow', 'share', 30, 86))

    def test_single_ccs_means_waiting(self):
        r = ms.rate([site('A', 41, -8)])
        self.assertEqual((r['tier'], r['how'], r['alone'], r['second']), ('slow', 'wait', 54, 109))
        self.assertNotIn('sharedKw', r)

    def test_single_ccs_that_also_feeds_the_chademo(self):
        # Alvão S/N: uma só CCS, mas o CHAdeMO tira dos mesmos 60 kW.
        s = site('A', 41, -8, ccs=((60, 1),), shared=60)
        s['points'].append({'id': 'x', 'dc': True, 'connector': 'CHADEMO', 'kw': 50})
        other = site('B', 41, -8, ccs=(), shared=90)
        r = ms.rate([other, s])
        self.assertEqual((r['sharedKw'], r['sharing']), (60, {'site': 'A'}))
        del s['osm']['sharedKw']
        self.assertNotIn('sharedKw', ms.rate([other, s]))

    def test_model_sharing_is_scoped_to_the_best_unit(self):
        s = site('A', 41, -8, ccs=((20, 1), (60, 2)), model=[[1, 60], [2, 30]])
        self.assertEqual(ms.rate([s])['sharing'], {'site': 'A', 'unit': 1})

    def test_second_charger_or_enough_power_is_not_slow(self):
        self.assertEqual(ms.rate([site('A', 41, -8, ccs=((60, 1), (60, 1)))])['tier'], 'tight')
        self.assertEqual(ms.rate([site('A', 41, -8, ccs=((300, 2),), shared=300)])['tier'], 'good')

    def test_two_car_figure_not_the_full_house(self):
        # Quatro CCS num armário de 240 kW: com um carro à frente são 120, não 60.
        r = ms.rate([site('A', 41, -8, ccs=((240, 4),), model=[[1, 240], [2, 120], [4, 60]])])
        self.assertEqual((r['tier'], r['second']), ('good', 27))
        self.assertEqual(ms.rate([site('A', 41, -8, ccs=((240, 4),), shared=240)])['second'], 27)

    def test_shared_total_without_units(self):
        # Quatro CCS sem poste no OSM, mas com um total de 120 kW: dois carros ficam com 60.
        s = site('A', 41, -8, ccs=((120, 4),), shared=120)
        for p in s['points']:
            del p['unit']
        r = ms.rate([s])
        self.assertEqual((r['tier'], r['fullKw'], r['ccs']), ('tight', 60, 4))
        self.assertEqual(ms.strong([s]), [])

    def test_the_plug_left_when_the_best_is_taken(self):
        s = site('A', 41, -8, ccs=((80, 2),))
        self.assertEqual(ms.rate([s])['tier'], 'good')
        s['points'][1]['kw'] = 40
        r = ms.rate([s])
        self.assertEqual((r['tier'], r['second'], r['fullKw']), ('slow', 68, 38))
        s['osm']['sharedKw'] = 78  # 39 kW divided, but the weaker socket can only give 38 kW.
        self.assertEqual(ms.rate([s])['fullKw'], 38)
        # Dois carregadores, um de 50 e outro de 22.
        self.assertEqual(ms.rate([site('A', 41, -8, ccs=((50, 1), (22, 1)))])['nextKw'], 22)

    def test_no_ccs_is_slow(self):
        s = site('A', 41, -8, ccs=())
        s['points'] = [{'id': '1', 'dc': False, 'connector': 'T2', 'kw': 22}]
        r = ms.rate([s])
        self.assertEqual((r['tier'], r['how'], r['kw']), ('slow', 'ac', 22))
        s['points'].append({'id': '2', 'dc': True, 'connector': 'CHADEMO', 'kw': 50})
        self.assertEqual(ms.rate([s])['how'], 'noccs')

    def test_names(self):
        for osm, want in (('Área de Serviço de Mangualde (Sul)', 'Mangualde'), ('Área de Serviço A25 Viseu Sul', 'Viseu'),
                          ('Área de Serviço do Alvão', 'Alvão'), ('Estação de Serviço CREL', 'CREL'),
                          ('Área de Serviço de Antuã Sul-Norte', 'Antuã'),
                          ('Área de Serviço de Montemor-o-Novo', 'Montemor-o-Novo'), (None, '')):
            self.assertEqual(ms.stop_name(osm), want)


LAT = 41.0
KM = 1 / 84.0          # graus de longitude por km, a esta latitude


def at(x, y):
    """A posição de (km, lado): a faixa para leste é y=0, a de oeste y=1."""
    return round(LAT + y * 0.001, 5), round(-8 + x * KM, 5)


class Map:
    def __init__(self):
        self.ids, self.nodes, self.edges, self.labels = {}, [], [], ['']

    def node(self, p):
        if p not in self.ids:
            self.ids[p] = len(self.nodes)
            self.nodes.append(list(at(*p)))
        return self.ids[p]

    def road(self, cls, *pts, label='', kmh=None, both=False):
        if label not in self.labels:
            self.labels.append(label)
        for a, b in zip(pts, pts[1:]):
            i, j = self.node(a), self.node(b)
            m = ms._metres(self.nodes[i], self.nodes[j])
            e = [m / (kmh or ms.SPEED[cls]) * 3.6, m, cls, self.labels.index(label)]
            self.edges.append([i, j, *e])
            if both:
                self.edges.append([j, i, *e])

    def data(self):
        return {'v': ms.VERSION, 'fetchedAt': time.time(), 'labels': self.labels, 'nodes': self.nodes, 'edges': self.edges}


def motorway():
    m = Map()
    m.road(0, *[(x, 0) for x in range(0, 121, 2)], label='A99')
    m.road(0, *[(x, 1) for x in range(120, -1, -2)], label='A99')
    # Áreas de serviço aos 20 km, uma de cada lado.
    m.road(1, (20, 0), (21, -1), (22, 0))
    m.road(13, (21, -1), (21, -2), both=True)
    m.road(1, (22, 1), (21, 2), (20, 1))
    m.road(13, (21, 2), (21, 3), both=True)
    # Saída 5 aos 30 km, com regresso às duas faixas, e uma rua até à vila.
    m.road(1, (30, 0), (31, -1), label='5|Vila Boa;Outra;Mais uma|EN 1')
    m.road(1, (32, 1), (31, -1), label='5|Vila Boa|EN 1')
    m.road(1, (31, -1), (32, 0))
    m.road(1, (31, -1), (30, 1))
    m.road(8, (31, -1), (31, -10), both=True)
    m.road(11, (31, -10), (31, -11), both=True)
    return m


class Alternatives(unittest.TestCase):
    EAST, WEST = 'way/1', 'way/2'
    FAST = ((300, 2), (300, 2))

    def build(self, sites, m=None):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'roads.json.gz')
            with gzip.open(path, 'wt') as f:
                json.dump((m or motorway()).data(), f)
            return {s['id']: s for s in ms.build(sites, path=path)}

    def slow(self, sid='SLOW', side=EAST):
        return site(sid, *at(21, -2 if side == self.EAST else 3), area=side)

    def good(self, sid='GOOD', **kw):
        return site(sid, *at(31, -11), **{'ccs': self.FAST, **kw})

    def test_side_road_heading_and_exit(self):
        st = self.build([self.slow(), self.good()])['MWS-w1']
        self.assertEqual((st['road'], st['heading'], st['name'], st['tier'], st['sites']),
                         ('A99', 'E', 'Alto', 'slow', ['SLOW']))
        a, = st['alternatives']
        self.assertEqual((a['at'], a['name'], a['ccs'], a['kw']), ('GOOD', 'Vila GOOD', 4, 300))
        self.assertEqual(a['exit'], {'ref': '5', 'to': ['Vila Boa', 'Outra']})
        self.assertAlmostEqual(a['km'], 11.5, delta=1)
        self.assertNotIn('before', a)
        self.assertNotIn('_node', st)

    def test_already_passed_is_a_stop_before(self):
        # Para oeste a saída 5 fica antes da área: serve a quem ainda lá não chegou.
        st = self.build([self.slow('W', self.WEST), self.good()])['MWS-w2']
        self.assertEqual(st['heading'], 'W')
        self.assertEqual([(a['at'], a['before']) for a in st['alternatives']], [('GOOD', True)])

    def test_passing_the_door_again_is_turning_back(self):
        # Do lado oeste, com um nó aos 10 km, vai-se à saída 5 pela outra faixa.
        m = motorway()
        m.road(1, (10, 1), (11, 2), (10, 0))
        r = ms.Roads(m.data())
        west, east, exit5 = r.snap(*at(21, 3)), r.snap(*at(21, -2)), r.snap(*at(31, -11))
        self.assertTrue(r.turns_back(r.times(west, 5400), exit5))
        self.assertFalse(r.turns_back(r.times(east, 5400), exit5))

    def test_both_sides_in_one_polygon_are_split(self):
        west = {**self.slow('W', self.WEST), 'places': self.slow()['places']}
        got = self.build([self.slow('E'), west])
        self.assertEqual({k: v['sites'] for k, v in got.items()}, {'MWS-w1-E': ['E'], 'MWS-w1-W': ['W']})

    def test_service_area_on_an_ordinary_road_is_out(self):
        m = motorway()
        m.road(4, (60, 20), (65, 20), (70, 20), both=True)
        m.road(13, (65, 20), (65, 21), both=True)
        self.assertEqual(self.build([site('N16', *at(65, 21), area='way/9')], m), {})

    def test_bad_alternatives_are_left_out(self):
        bad = [self.good('BROKEN', down=60.0), self.good('CLIENTS', access='customers'), self.good('CLOSED', access='no'),
               self.good('SMALL', ccs=((300, 2),)), self.good('WEAK', ccs=((60, 2), (60, 2)))]
        self.assertNotIn('alternatives', self.build([self.slow(), *bad])['MWS-w1'])

    def test_ac_neighbours_do_not_vouch_for_the_ccs(self):
        # Um AC público ou sem avarias, na mesma estação, não abre nem arranja o CCS.
        ac = [self.good(f'AC{i}', ccs=(), down=0.0, stationArea='EST-w1') for i in range(3)]
        for bad in (self.good('PRIVATE', access='private', stationArea='EST-w1'), self.good('BROKEN', down=60.0, stationArea='EST-w1')):
            self.assertNotIn('alternatives', self.build([self.slow(), bad, *ac])['MWS-w1'])

    def test_zero_detour_is_kept(self):
        # A área seguinte, sem sair da via.
        m = motorway()
        m.road(0, (40, 0), (41, 0), (42, 0), label='A99')
        st = self.build([self.slow(), site('NEXT', *at(41, 0), ccs=self.FAST)], m)['MWS-w1']
        self.assertEqual(st['alternatives'][0]['detour'], 0)

    def test_good_stop_has_no_alternatives(self):
        st = self.build([site('OK', *at(21, -2), ccs=self.FAST, area=self.EAST), self.good()])['MWS-w1']
        self.assertEqual(st['tier'], 'good')
        self.assertNotIn('alternatives', st)

    def test_graph_is_rebuilt_for_a_new_extract_or_version(self):
        with tempfile.TemporaryDirectory() as d:
            pbf, path = os.path.join(d, 'x.pbf'), os.path.join(d, 'roads.json.gz')
            open(pbf, 'w').close()
            self.assertFalse(ms.current(pbf, path))
            for v, age, want in ((ms.VERSION, 60, True), (ms.VERSION, -60, False), (0, 60, False)):
                with gzip.open(path, 'wt') as f:
                    json.dump({'v': v, 'fetchedAt': os.path.getmtime(pbf) + age}, f)
                self.assertEqual(ms.current(pbf, path), want)

    def test_without_the_graph(self):
        self.assertIsNone(ms.build([self.slow()], path='/nonexistent.json.gz'))
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'roads.json.gz')
            with open(path, 'wb') as f:
                f.write(gzip.compress(b'{"nodes": []}' * 50)[:-12])     # descarga cortada a meio
            self.assertIsNone(ms.build([self.slow()], path=path))


if __name__ == '__main__':
    unittest.main()
