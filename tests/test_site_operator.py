"""site_operator.py: o operador de um local sem <operator>, a mesma regra em
todas as fontes (CSVs do NAP, AmpereArchive)."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import site_operator  # noqa: E402

try:
    import duckdb
except ImportError:  # pragma: no cover
    duckdb = None


def site(key, op_id, op, *evses):
    return (key, op_id, op, list(evses))


class Infer(unittest.TestCase):
    def test_party(self):
        self.assertEqual(site_operator.evse_party('PT*CNT*E0001PL0002*1'), 'CNT')
        self.assertEqual(site_operator.evse_party('pt*edp*e*lsb*90050*01'), 'EDP')
        self.assertIsNone(site_operator.evse_party('19'))
        self.assertIsNone(site_operator.evse_party('CNT-00007'))     # Cantanhede, não Continente
        self.assertIsNone(site_operator.evse_party(None))

    def test_inherits_the_one_operator_of_its_evse_code(self):
        got = site_operator.infer([
            site('a', 'CONT', 'Modelo Continente', 'PT*CNT*E1*1'),
            site('b', 'CONT', 'Modelo Continente', 'PT*CNT*E2*1'),
            site('c', 'CONT', 'Continente', 'PT*CNT*E4*1'),
            site('d', None, None, 'PT*CNT*E3*1', 'PT*CNT*E3*2')])
        self.assertEqual(got, {'d': ('CONT', 'Modelo Continente')})      # o nome mais comum

    def test_the_name_is_the_operators_most_common_across_all_its_codes(self):
        got = site_operator.infer([
            site('a', 'AAA', 'New', 'PT*ABC*E1*1'), site('b', 'AAA', 'New', 'PT*ABC*E2*1'),
            site('c', 'AAA', 'Old', 'PT*XYZ*E1*1'),
            site('d', None, None, 'PT*XYZ*E2*1'), site('e', None, None, 'PT*ABC*E3*1')])
        self.assertEqual(got, {'d': ('AAA', 'New'), 'e': ('AAA', 'New')})

    def test_two_operators_on_one_code_is_left_alone(self):
        self.assertEqual(site_operator.infer([
            site('a', 'AAA', 'A', 'PT*XYZ*E1*1'), site('b', 'BBB', 'B', 'PT*XYZ*E2*1'),
            site('c', None, None, 'PT*XYZ*E3*1')]), {})

    def test_an_unnamed_site_with_another_id_makes_the_code_ambiguous(self):
        self.assertEqual(site_operator.infer([
            site('a', 'AAA', 'A', 'PT*XYZ*E1*1'), site('b', 'BBB', None, 'PT*XYZ*E2*1'),
            site('c', None, None, 'PT*XYZ*E3*1')]), {})

    def test_a_named_site_without_id_makes_the_code_ambiguous(self):
        self.assertEqual(site_operator.infer([
            site('a', 'AAA', 'A', 'PT*XYZ*E1*1'), site('b', None, 'B', 'PT*XYZ*E2*1'),
            site('c', None, None, 'PT*XYZ*E3*1')]), {})

    def test_a_mixed_code_site_counts_for_each_code(self):
        self.assertEqual(site_operator.infer([
            site('a', 'AAA', 'A', 'PT*XYZ*E1*1'), site('b', 'BBB', 'B', 'PT*XYZ*E2*1', 'PT*ABC*E2*2'),
            site('c', None, None, 'PT*XYZ*E3*1')]), {})

    def test_mixed_codes_or_no_sockets_on_the_site_is_left_alone(self):
        self.assertEqual(site_operator.infer([
            site('a', 'AAA', 'A', 'PT*AAA*E1*1'), site('b', None, None, 'PT*AAA*E3*1', 'PT*BBB*E3*2'),
            site('c', None, None)]), {})


class FillCsv(unittest.TestCase):
    # As colunas de nap_static_sites.csv / nap_static_points.csv (nap_etl.py).
    @staticmethod
    def srow(sid, op_id=None, name=None, web=None, phone=None):
        r = [None] * 24
        r[0], r[13], r[14], r[15], r[16] = sid, op_id, name, web, phone
        return tuple(r)

    @staticmethod
    def prow(pid, evse, sid, op_id=None):
        return (pid, evse, sid, 'x', 'st', op_id) + (None,) * 10

    def test_fills_site_and_points_and_marks_the_source(self):
        sites = [self.srow('CNT-1', 'CONT', 'Modelo Continente', 'https://c.pt', '218'),
                 self.srow('CNT-2'), self.srow('LSB-1')]
        points = [self.prow('1', 'PT*CNT*E1*1', 'CNT-1', 'CONT'), self.prow('2', 'PT*CNT*E2*1', 'CNT-2'),
                  self.prow('3', 'PT*CNT*E2*2', 'CNT-2'), self.prow('4', 'LSB-1-1', 'LSB-1')]
        sites, points, n = site_operator.fill_csv(sites, points)
        self.assertEqual(n, 1)
        self.assertEqual([len(s) for s in sites], [25] * 3)              # operator_src no fim
        self.assertEqual(sites[1][13:17] + sites[1][24:], ('CONT', 'Modelo Continente', 'https://c.pt', '218', 'evse'))
        self.assertEqual(sites[0][24], 'nap')
        self.assertIsNone(sites[2][24])
        self.assertEqual([p[5] for p in points], ['CONT', 'CONT', 'CONT', None])
        self.assertEqual([len(p) for p in points], [16] * 4)


@unittest.skipIf(duckdb is None, 'precisa de duckdb')
class FromArchive(unittest.TestCase):
    def test_fill_operators_reads_the_last_version_of_each_site_and_point(self):
        import archive_stats
        con = duckdb.connect()
        con.execute("CREATE TABLE sv0 (valid_from TIMESTAMPTZ, kind VARCHAR, key VARCHAR, attrs VARCHAR)")
        site = lambda op: json.dumps({'operatorId': 'CONT', 'operatorName': op} if op else {'name': 'x'})  # noqa: E731
        ev = lambda e: json.dumps({'externalId': e})  # noqa: E731
        con.executemany('INSERT INTO sv0 VALUES (?, ?, ?, ?)', [
            ('2026-10-07 08:00+00', 'site', 'CNT-1', site('Modelo Continente')),
            ('2026-10-07 08:00+00', 'point', 'CNT-1/1.01', ev('PT*CNT*E1*1')),
            ('2026-10-07 08:00+00', 'site', 'CNT-2', site(None)),
            ('2026-10-07 08:00+00', 'point', 'CNT-2/2.01', ev('PT*CNT*E2*1')),
            ('2026-10-07 08:00+00', 'point', 'CNT-2/2.02', ev('PT*CNT*E2*2')),
            # Um local que deixou de ter operador numa versão nova: conta a última.
            ('2026-10-07 08:00+00', 'site', 'CNT-3', site('Modelo Continente')),
            ('2026-11-01 08:00+00', 'site', 'CNT-3', site(None)),
            ('2026-10-07 08:00+00', 'point', 'CNT-3/3.01', ev('PT*CNT*E3*1')),
            # Código MOBI.E de Cantanhede, outro operador no EVSE: fica de fora.
            ('2026-10-07 08:00+00', 'site', 'EDP-CNT-00007', site(None)),
            ('2026-10-07 08:00+00', 'point', 'EDP-CNT-00007/1', ev('PT*EDP*ECNT*00007*1')),
            # Uma tomada de outro código que saiu não conta para um local que continua...
            ('2026-10-07 08:00+00', 'site', 'CNT-4', site(None)),
            ('2026-10-07 08:00+00', 'point', 'CNT-4/4.01', ev('PT*CNT*E4*1')),
            ('2026-10-07 08:00+00', 'point', 'CNT-4/4.02', ev('PT*XYZ*E4*2')),
            ('2026-11-01 08:00+00', 'point', 'CNT-4/4.02', None),
            # ... e um local que saiu conta com as tomadas que tinha.
            ('2026-10-07 08:00+00', 'site', 'CNT-5', site(None)),
            ('2026-10-07 08:00+00', 'point', 'CNT-5/5.01', ev('PT*CNT*E5*1')),
            ('2026-11-01 08:00+00', 'site', 'CNT-5', None),
            ('2026-11-01 08:00+00', 'point', 'CNT-5/5.01', None),
        ])
        # O arquivo marca a saída com op 'removed' e sem atributos.
        con.execute("""CREATE VIEW static_versions AS
          SELECT *, CASE WHEN attrs IS NULL THEN 'removed' ELSE 'added' END AS op FROM sv0""")
        self.assertEqual(archive_stats.fill_operators(con), 4)
        self.assertEqual(sorted(con.execute('SELECT * FROM site_op_evse').fetchall()),
                         [('CNT-2', 'Modelo Continente'), ('CNT-3', 'Modelo Continente'),
                          ('CNT-4', 'Modelo Continente'), ('CNT-5', 'Modelo Continente')])


class CarryInferred(unittest.TestCase):
    """site_operator.carry_inferred: o censo anterior com os locais deduzidos no seu operador."""

    def test_moves_prior_unowned_sites_to_their_inferred_operator(self):
        opcs = {'': {'name': '', 'sites': 2, 'points': 5}, 'CONT': {'name': 'Cont', 'sites': 10, 'points': 40}}
        sites = {'A': {'op': '', 'npts': 3}, 'B': {'op': '', 'npts': 2}, 'C': {'op': 'CONT', 'npts': 4}}
        out = site_operator.carry_inferred(opcs, sites, {'A': ('CONT', 'Cont'), 'C': ('CONT', 'Cont'),
                                                         'NEW': ('CONT', 'Cont')})
        self.assertEqual(out['CONT'], {'name': 'Cont', 'sites': 11, 'points': 43})
        self.assertEqual(out[''], {'name': '', 'sites': 1, 'points': 2})
        self.assertEqual(opcs['CONT']['sites'], 10)   # não mexe no original

    def test_drops_the_empty_bucket_unless_kept(self):
        opcs = {'': {'name': '', 'sites': 1, 'points': 3}}
        sites = {'A': {'op': '', 'npts': 3}}
        self.assertNotIn('', site_operator.carry_inferred(opcs, sites, {'A': ('CONT', 'Cont')}))
        self.assertIn('', site_operator.carry_inferred(opcs, sites, {'A': ('CONT', 'Cont')}, keep_empty=True))


if __name__ == '__main__':
    unittest.main()
