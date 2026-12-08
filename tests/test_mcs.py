"""MCS (Megawatt Charging System): como o pipeline reconhece a ficha.

O DATEX II 3.3 não tem valor para MCS, por isso o NAP há de publicá-la como
connectorType=other + otherConnector. No OSM é socket:mcs. Não há ainda
nenhuma no NAP: estes casos são sintéticos.
Corre com `venv/bin/python -m unittest discover -s tests`.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from lxml import etree  # noqa: E402

import nap_etl  # noqa: E402
import osm_planned  # noqa: E402
from osm_tags import osm_num, osm_sockets, shared_kw, takes_turns  # noqa: E402

EI = nap_etl.EI


def connector(ctype, other=None):
    cn = etree.Element(f'{{{EI}}}connector')
    etree.SubElement(cn, f'{{{EI}}}connectorType').text = ctype
    if other is not None:
        etree.SubElement(cn, f'{{{EI}}}otherConnector').text = other
    return cn


class NapConnector(unittest.TestCase):
    def test_other_mcs_is_mcs(self):
        for txt in ('MCS', 'mcs', 'Megawatt Charging System', 'SAE J3271 / MCS'):
            self.assertEqual(nap_etl.connector_type(connector('other', txt)), 'mcs', txt)

    def test_other_without_mcs_stays_other(self):
        self.assertEqual(nap_etl.connector_type(connector('other', 'GB/T')), 'other')
        self.assertEqual(nap_etl.connector_type(connector('other')), 'other')

    def test_known_types_untouched(self):
        self.assertEqual(nap_etl.connector_type(connector('iec62196T2COMBO')), 'iec62196T2COMBO')


class OsmSockets(unittest.TestCase):
    # VFX-00152 no OSM (Charging Together, Vila Franca): 1 MCS de 1 MW + CCS de 600 kW.
    TAGS = {'socket:mcs': '1', 'socket:mcs:output': '1000 kW', 'socket:mcs:voltage': '1000',
            'socket:mcs:current': '1500', 'socket:type2_combo': '1',
            'socket:type2_combo:output': '600 kW', 'socket:type2_combo:voltage': '1000'}

    def test_mcs_socket_kept_with_its_power(self):
        by = {x['type']: x for x in osm_sockets(self.TAGS)}
        self.assertEqual(by['MCS']['kw'], 1000)
        self.assertEqual(by['CCS']['kw'], 600)

    def test_osm_num_megawatt_units(self):
        # '1000 kW' era lido como 1000 W = 1 kW.
        self.assertEqual(osm_num('1000 kW', 'kw'), 1000)
        self.assertEqual(osm_num('1 MW', 'kw'), 1000)
        self.assertEqual(osm_num('150000', 'kw'), 150)

    def test_planned_site_lists_mcs(self):
        # Nos nomes do modelo da rede (o `planned` do ohmigo_dataset.py).
        self.assertEqual(osm_planned.conns_of(self.TAGS), {'MCS', 'CCS'})

    def test_mcs_is_dc_for_shared_kw(self):
        # Um armário de 1 MW com MCS (1 MW) + CCS (600 kW): sem `capacity` não se
        # sabe se carregam juntos, por isso não é "partilhado". Com o MCS como AC seria.
        tags = dict(self.TAGS, **{'charging_station:output': '1000 kW'})
        self.assertIsNone(shared_kw(tags))
        self.assertEqual(shared_kw(dict(tags, capacity='2')), 1000)


class SharedKw(unittest.TestCase):
    @staticmethod
    def tags(total, capacity=None, key='charging_station:output', **sockets):
        t = {key: f'{total} kW'}
        if capacity:
            t['capacity'] = str(capacity)
        for k, (n, kw) in sockets.items():
            t[f'socket:{k}'], t[f'socket:{k}:output'] = str(n), f'{kw} kW'
        return t

    def test_total_is_split_between_ccs_and_chademo(self):
        # Alvão S/N (VPA-00007): dois carros ao mesmo tempo, 60 kW para os dois.
        t = self.tags(60, 2, type2_combo=(1, 60), chademo=(1, 50))
        self.assertEqual(shared_kw(t), 60)
        t = self.tags(60, 2, 'charge_point:output', type2_combo=(1, 60), chademo=(1, 50))
        self.assertEqual(shared_kw(t), 60)

    def test_total_is_split_between_dc_and_type2(self):
        self.assertEqual(shared_kw(self.tags(60, 2, type2_combo=(1, 60), type2=(1, 22))), 60)

    def test_triple_charger_with_room_for_one_dc_is_not_shared(self):
        # 93 = 50 (uma DC) + 43 (AC): ninguém recebe menos por causa do outro.
        t = self.tags(93, 2, type2_combo=(1, 50), chademo=(1, 50), type2_cable=(1, 43))
        self.assertIsNone(shared_kw(t))
        # Com lugar para três, as duas DC carregam juntas.
        self.assertEqual(shared_kw(dict(t, capacity='3')), 93)

    def test_two_ccs_share_whatever_the_capacity(self):
        for cap in (None, 1, 2):
            self.assertEqual(shared_kw(self.tags(300, cap, type2_combo=(2, 300))), 300)

    def test_one_car_at_a_time_is_not_shared(self):
        self.assertIsNone(shared_kw(self.tags(50, 1, type2_combo=(1, 50), chademo=(1, 50))))

    def test_ac_socket_without_power_takes_a_slot(self):
        t = self.tags(60, 2, type2_combo=(1, 60), chademo=(1, 50))
        self.assertEqual(shared_kw(t), 60)
        self.assertIsNone(shared_kw({**t, 'socket:type2': '1'}))

    def test_absurd_socket_count_costs_nothing(self):
        # Um número por tomada enchia a memória do refresh.
        self.assertEqual(shared_kw(self.tags(300, 2, type2_combo=(10**12, 300), type2=(10**12, 22))), 300)

    def test_warns_when_osm_shares_but_the_sockets_take_turns(self):
        def site(total, pair, b='CHADEMO', ac=()):
            pts = [{'id': '1', 'dc': True, 'connector': 'CCS', 'kw': 60},
                   {'id': '2', 'dc': True, 'connector': b, 'kw': 50, **({'pair': ['1']} if pair else {})}]
            return {'osm': {'sharedKw': total}, 'points': pts + [{'id': f'a{k}', 'dc': False, 'connector': 'T2', 'kw': k} for k in ac]}
        self.assertTrue(takes_turns(site(60, True)))
        self.assertFalse(takes_turns(site(60, False)))          # Alvão S/N: nada diz que carregam à vez
        self.assertFalse(takes_turns(site(60, True, b='CCS')))  # dois CCS: sem aviso
        self.assertFalse(takes_turns(site(60, True, ac=(22,))))  # o AC ainda tira potência ao DC
        self.assertFalse(takes_turns({'points': []}))


if __name__ == '__main__':
    unittest.main()
