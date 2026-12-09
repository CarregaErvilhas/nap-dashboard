import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import site_operator  # noqa: E402


def site(op, op_id, *evses):
    return {'operator': op, 'operatorId': op_id, 'points': [{'evse': e} for e in evses]}


class FillMissing(unittest.TestCase):
    def test_party(self):
        self.assertEqual(site_operator.evse_party('PT*CNT*E0001PL0002*1'), 'CNT')
        self.assertEqual(site_operator.evse_party('pt*edp*e*lsb*90050*01'), 'EDP')
        self.assertIsNone(site_operator.evse_party('19'))
        self.assertIsNone(site_operator.evse_party(None))

    def test_inherits_the_one_operator_of_its_evse_code(self):
        sites = [site('Modelo Continente', 'CONT', 'PT*CNT*E1*1'), site('Modelo Continente', 'CONT', 'PT*CNT*E2*1'),
                 site(None, None, 'PT*CNT*E3*1', 'PT*CNT*E3*2')]
        self.assertEqual(site_operator.fill_missing(sites), 1)
        self.assertEqual((sites[2]['operator'], sites[2]['operatorId'], sites[2]['operatorSrc']),
                         ('Modelo Continente', 'CONT', 'evse'))
        self.assertNotIn('operatorSrc', sites[0])

    def test_two_operators_on_one_code_is_left_alone(self):
        sites = [site('A', 'AAA', 'PT*XYZ*E1*1'), site('B', 'BBB', 'PT*XYZ*E2*1'), site(None, None, 'PT*XYZ*E3*1')]
        self.assertEqual(site_operator.fill_missing(sites), 0)
        self.assertIsNone(sites[2]['operator'])

    def test_an_unnamed_site_with_another_id_makes_the_code_ambiguous(self):
        sites = [site('A', 'AAA', 'PT*XYZ*E1*1'), site(None, 'BBB', 'PT*XYZ*E2*1'), site(None, None, 'PT*XYZ*E3*1')]
        self.assertEqual(site_operator.fill_missing(sites), 0)
        self.assertIsNone(sites[2]['operator'])

    def test_a_mixed_code_site_counts_for_each_code(self):
        sites = [site('A', 'AAA', 'PT*XYZ*E1*1'), site('B', 'BBB', 'PT*XYZ*E2*1', 'PT*ABC*E2*2'),
                 site(None, None, 'PT*XYZ*E3*1')]
        self.assertEqual(site_operator.fill_missing(sites), 0)

    def test_mixed_codes_on_the_site_is_left_alone(self):
        sites = [site('A', 'AAA', 'PT*AAA*E1*1'), site(None, None, 'PT*AAA*E3*1', 'PT*BBB*E3*2')]
        self.assertEqual(site_operator.fill_missing(sites), 0)


if __name__ == '__main__':
    unittest.main()
