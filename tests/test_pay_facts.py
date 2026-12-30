"""Como se paga num posto (scripts/pay_facts.py): terminal, QR code e sem contrato
são três factos, e uma pergunta em aberto nunca passa por um "não".
Corre com `venv/bin/python -m unittest discover -s tests`.
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import osm_tags  # noqa: E402
import to_confirm  # noqa: E402
from pay_facts import ASKS, facts, pay_asks  # noqa: E402

ASK_CARD = 'Verificar se aceita pagamento com cartão bancário'


class Asks(unittest.TestCase):
    def test_real_notes(self):
        self.assertEqual(pay_asks([ASK_CARD]), ['card'])
        self.assertEqual(pay_asks(['Verificar se o TPA funciona']), ['terminal'])
        self.assertEqual(pay_asks(['Verificar se aceita activação do posto por QR Code', ASK_CARD]), ['card', 'qr'])

    def test_other_doubts_are_not_about_paying(self):
        for notes in (None, [], ['Verificar se ainda existe'], ['Confirmar se o estacionamento é pago']):
            self.assertEqual(pay_asks(notes), [], notes)

    def test_the_codes_are_the_pages(self):
        self.assertLessEqual(set(ASKS), set(to_confirm.GROUP))


class Facts(unittest.TestCase):
    def test_the_nap_never_makes_a_terminal(self):
        for m in ('creditCard', 'debitCard', 'nfc', 'pinpad'):
            for osm in ({}, {'cards': False}):
                self.assertEqual(facts({'payment': ['apps', m], 'osm': osm}), {'tpa': 'ask', 'nc': True}, (m, osm))
        self.assertEqual(facts({'payment': ['apps', 'website'], 'osm': {'cards': False}}), {'tpa': 'no', 'nc': True})

    def test_a_card_declared_at_a_hotel_says_nothing(self):
        hotel = {'payment': ['apps', 'creditCard', 'rfid'], 'osm': {'cards': False, 'access': 'customers'}}
        self.assertEqual(facts(hotel), {'tpa': 'no'})
        hotel['osm']['payAsks'] = ['card']   # but a question someone wrote is one
        self.assertEqual(facts(hotel), {'tpa': 'ask'})

    def test_osm_does(self):
        self.assertEqual(facts({'payment': ['apps'], 'osm': {'cards': True, 'qr': False}}), {'tpa': 'yes', 'qr': 'no'})

    def test_an_open_question_wins_over_the_default_no(self):
        self.assertEqual(facts({'osm': {'cards': False, 'payAsks': ['card']}}), {'tpa': 'ask'})
        self.assertEqual(facts({'osm': {'cards': False, 'qr': False, 'payAsks': ['qr']}}), {'tpa': 'no', 'qr': 'ask'})

    def test_the_answer_closes_it(self):
        self.assertEqual(facts({'payment': ['creditCard'], 'osm': {'cards': True}})['tpa'], 'yes')
        # "Verificar se o TPA funciona": there is one.
        self.assertEqual(facts({'osm': {'cards': True, 'payAsks': ['terminal']}}), {'tpa': 'yes'})

    def test_paying_without_a_contract(self):
        self.assertEqual(facts({'points': [{'opc': {'AD_HOC_PAYMENT': {'energy': [0.5]}}}]}), {'nc': True})
        self.assertEqual(facts({'payment': ['apps', 'rfid'], 'points': [{'opc': None}]}), {})
        self.assertEqual(facts(None), {})


class Tags(unittest.TestCase):
    def tags(self, *els):
        els = [{'type': 'node', 'id': i, 'lat': 38.7, 'lon': -9.1, 'tags': {'man_made': 'charge_point', 'ref': 'A', **t}}
               for i, t in enumerate(els, 1)]
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as fh:
            json.dump({'elements': els}, fh)
        try:
            return osm_tags.osm_by_code({'A': {'lat': 38.7, 'lon': -9.1}}, fh.name)['A']
        finally:
            os.unlink(fh.name)

    def test_the_qr_code_keeps_its_no(self):
        got = self.tags({'payment:cards': 'no', 'payment:qr_code': 'yes'})
        self.assertEqual((got['cards'], got['qr'], got['payment']), (False, True, ['qr_code']))
        self.assertIs(self.tags({'payment:qr_code': 'no'})['qr'], False)
        self.assertNotIn('qr', self.tags({'payment:cards': 'yes'}))

    def test_a_question_past_what_is_shown_still_counts(self):
        long = 'Verificar o acesso ao parque. ' * 7 + 'Verificar se aceita activação do posto por QR Code'
        got = self.tags({'payment:qr_code': 'no', 'fixme': long}, *({'fixme': f'A{i} verificar potência'} for i in range(6)))
        self.assertEqual((len(got['fixme']), max(map(len, got['fixme']))), (5, 21))
        self.assertEqual(pay_asks(got['fixmeFull']), ['qr'])

    def test_one_charger_with_a_terminal_is_enough(self):
        got = self.tags({'payment:cards': 'no'}, {'payment:cards': 'no'}, {'payment:cards': 'yes'})
        self.assertIs(got['cards'], True)


if __name__ == '__main__':
    unittest.main()
