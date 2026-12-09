"""energy_model.py: as sessões do arquivo, o kWh de cada uma e os totais.

Corre com `venv/bin/python -m unittest discover -s tests` (precisa de duckdb)."""
import datetime as dt
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
sys.path.insert(0, os.path.dirname(__file__))
import energy_model  # noqa: E402
from test_archive_stats import HAVE_DUCKDB, T, write_archive  # noqa: E402

UTC = dt.timezone.utc


class Rules(unittest.TestCase):
    def test_classes(self):
        self.assertEqual(energy_model.energy_class(7.4, False), 'ac7')
        self.assertEqual(energy_model.energy_class(22, False), 'ac')
        self.assertEqual(energy_model.energy_class(50, True), 'dc')
        self.assertEqual(energy_model.energy_class(150, True), 'dc100')
        self.assertIsNone(energy_model.energy_class(None, True))
        self.assertIsNone(energy_model.energy_class(float('nan'), False))

    def test_session_cap(self):
        c = energy_model.VARIANTS['c']
        self.assertAlmostEqual(energy_model.session_kwh(0.5, 150, True, c), 35.0)   # 0,8 × 150 = 120 -> 70 kW
        self.assertEqual(energy_model.session_kwh(100, 150, True, c), 40.0)         # parada em "charging": o teto
        self.assertAlmostEqual(energy_model.session_kwh(2, 22, False, c), 14.8)     # AC a 7,4 kW
        self.assertEqual(energy_model.session_kwh(12, 22, False, c), 30.0)


@unittest.skipUnless(HAVE_DUCKDB, 'precisa de duckdb')
class FromArchive(unittest.TestCase):
    def test_sessions_and_kwh(self):
        import archive_stats
        with tempfile.TemporaryDirectory() as root:
            write_archive(root)
            con = archive_stats.connect()
            archive_stats.load_views(con, root, 'PT')
            archive_stats.build(con)
            path = os.path.join(root, 'sess.parquet')
            # S1/P2 carrega das 1 h às 2 h, S2/P1 das 1 h às 3 h.
            self.assertEqual(energy_model.write_sessions(con, path), 2)
            sites, hours, classes = energy_model.estimate(
                con, path, [('S1', 'P2', 22.0, False), ('S2', 'P1', 11.0, False), ('S1', 'P1', 50.0, True)])
        self.assertAlmostEqual(sites['S1'][1], 7.4, places=3)
        self.assertAlmostEqual(sites['S2'][1], 14.8, places=3)
        self.assertEqual(sites['S1'][3], 1)
        self.assertEqual(sites['S1'][4], 0)          # nada em DC
        self.assertEqual(sites['S1'][5], 1)
        self.assertAlmostEqual(sum(hours['ac']), 22.2, places=3)
        self.assertEqual(sum(hours['dc']), 0)
        self.assertEqual(classes['ac'][1], 2)

    def test_a_socket_stuck_in_charging_gets_one_capped_session(self):
        import duckdb
        con = duckdb.connect()
        con.execute("SET TimeZone='UTC'")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 's.parquet')
            con.execute(f"""COPY (SELECT * FROM (VALUES
                ('A', '1', TIMESTAMPTZ '2026-11-10 08:00:00+00', 360000.0, true),
                ('A', '2', TIMESTAMPTZ '2026-11-10 08:00:00+00', 1800.0, true))
                t(site_id, point_id, t0, secs, new)) TO '{path}' (FORMAT parquet)""")
            sites, _h, _c = energy_model.estimate(con, path, [('A', '1', 150.0, True), ('A', '2', 150.0, True)])
        self.assertAlmostEqual(sites['A'][0], 30 + 25)      # baixa: 0,7 × 150 -> 50 kW, teto 30
        self.assertAlmostEqual(sites['A'][1], 40 + 35)      # central: teto 40 + meia hora a 70 kW
        self.assertAlmostEqual(sites['A'][2], 50 + 45)      # alta: teto 50 + meia hora a 90 kW


@unittest.skipUnless(HAVE_DUCKDB, 'precisa de duckdb')
class ForSite(unittest.TestCase):
    """O que o build_dashboard.py chama: modelo da rede + sessões -> stats e sites.json."""

    def test_end_to_end(self):
        import duckdb
        con = duckdb.connect()
        con.execute("SET TimeZone='UTC'")
        model = [
            {'id': 'IOY-LRA-1', 'code': 'LRA-1', 'operator': 'IONITY', 'city': 'Leiria',
             'points': [{'id': 'a', 'kw': 350.0, 'dc': True, 'regime': 'mobie'},
                        {'id': 'b', 'kw': 350.0, 'dc': True, 'regime': 'mobie'}]},
            {'id': 'TES-1', 'code': 'uuid-1', 'operator': 'Tesla', 'city': 'Mealhada',
             'points': [{'id': 'x', 'kw': 250.0, 'dc': True, 'regime': 'sem_ceme'}]},
            {'id': 'NOKW', 'code': 'NOKW', 'operator': 'Z', 'points': [{'id': 'z', 'kw': None, 'dc': False}]},
        ]
        recs = [{'ext': 'LRA-1', 'name': 'IONITY Leiria', 'op': 'IONITY GmbH', 'city': 'Leiria'},
                {'ext': 'uuid-1', 'name': 'Mealhada', 'op': 'Tesla', 'city': 'Mealhada'},
                {'ext': 'OSM-n1', 'name': 'Em obra', 'lc': 'construction'}]
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 's.parquet')
            con.execute(f"""COPY (SELECT * FROM (VALUES
                ('IOY-LRA-1', 'a', TIMESTAMPTZ '2026-11-10 08:00:00+00', 1800.0, true),
                ('IOY-LRA-1', 'b', TIMESTAMPTZ '2026-11-10 09:00:00+00', 1800.0, true),
                ('TES-1', 'x', TIMESTAMPTZ '2026-11-10 10:00:00+00', 3600.0, true))
                t(site_id, point_id, t0, secs, new)) TO '{path}' (FORMAT parquet)""")
            energy, meta = energy_model.for_site(model, recs, path, {'days': 10.0, 'start': 's', 'end': 'e'}, con)
            self.assertEqual(energy_model.for_site(model, recs, path, {'days': 3}, con), (None, None))
        self.assertEqual((energy['start'], energy['end'], energy['days']), ('s', 'e', 10.0))
        self.assertEqual(set(energy['scopes']), {'all', 'mobie', 'fora'})
        # Leiria: 2 × meia hora a 70 kW = 70 kWh; Tesla: 1 h a 70 kW, teto 40 kWh.
        self.assertEqual(recs[0]['en'][:3], [7, 5, 9])
        self.assertEqual(recs[0]['en'][4:6], [1, 1])
        self.assertEqual(recs[0]['en'][7], 'dc100')
        self.assertEqual(recs[1]['en'][4:6], [2, 1])
        self.assertNotIn('en', recs[2])
        self.assertEqual(meta['n'], {'all': 2, 'mobie': 1, 'fora': 1})
        self.assertEqual(energy['scopes']['all']['top'][0][1], 'IONITY Leiria')
        self.assertEqual(energy['scopes']['all']['top'][0][2], 'IONITY GmbH')


class Summary(unittest.TestCase):
    def info(self):
        return {
            'M1': {'ext': 'M-1', 'name': 'Um', 'op': 'Op A', 'city': 'X', 'scope': 'mobie', 'n': 2, 'cls': 'dc100'},
            'M2': {'ext': 'M-2', 'name': 'Dois', 'op': 'Op B', 'city': 'Y', 'scope': 'mobie', 'n': 1, 'cls': 'ac'},
            'F1': {'ext': 'F-1', 'name': 'Três', 'op': 'Tesla', 'city': 'Z', 'scope': 'fora', 'n': 4, 'cls': 'dc100'},
            'Z0': {'ext': 'Z-0', 'name': 'Zero', 'op': 'Op A', 'city': 'X', 'scope': 'mobie', 'n': 1, 'cls': None},
        }

    def test_ranks_scopes_and_idle(self):
        site_e = {'M1': [700, 1000, 1300, 40, 1000], 'M2': [80, 100, 120, 10, 0], 'F1': [1500, 2000, 2500, 60, 2000]}
        stats, per = energy_model.summarize(site_e, self.info(), 10.0)
        self.assertEqual(per['F1'][4:6], [1, 1])
        self.assertEqual(per['M1'][4:6], [2, 1])
        self.assertEqual(per['M2'][4:6], [3, 2])
        self.assertNotIn('Z0', per)
        self.assertEqual(per['M1'][:4], [100, 70, 130, 40])        # kWh/dia e sessões/dia × 10
        self.assertEqual(per['M1'][6:], [50, 'dc100'])             # 100 kWh/dia em 2 tomadas
        a = stats['scopes']['all']
        self.assertEqual(a['mwh'], [0.2, 0.3, 0.4])
        self.assertEqual((a['sites'], a['idle'], a['sess']), (4, 1, 11))
        self.assertEqual(a['dc'], 97)
        self.assertEqual(a['kwh_sess'], 28.2)                      # 3100 kWh / 110 sessões
        self.assertEqual([r[0] for r in a['top']], ['F-1', 'M-1', 'M-2'])
        self.assertEqual(a['top'][0][4], 6.0)                      # MWh em 30 dias
        self.assertEqual(a['ops'][0][:2], ['Tesla', 6])
        self.assertEqual(stats['scopes']['mobie']['sites'], 3)
        self.assertEqual(stats['scopes']['fora']['top'][0][0], 'F-1')
        # 4 postos: os 25 % de cima (1 posto) levam 2000 de 3100.
        self.assertEqual(a['conc'][4], 64.5)
        self.assertEqual(a['conc'][-1], 100.0)

    def test_carried_in_sessions_count_for_kwh_per_session(self):
        # Uma sessão nova e uma que vinha de antes da janela, 40 kWh cada.
        stats, per = energy_model.summarize({'M1': [60, 80, 100, 1, 80, 2]}, self.info(), 10.0)
        self.assertEqual(stats['scopes']['all']['kwh_sess'], 40.0)
        self.assertEqual(stats['scopes']['all']['sess'], 0)       # 0,1 por dia
        self.assertEqual(per['M1'][3], 1)

    def test_a_barely_used_site_keeps_a_decimal(self):
        _stats, per = energy_model.summarize({'M2': [5, 7.4, 11, 1, 0, 1]}, self.info(), 28.0)
        self.assertEqual(per['M2'][0], 0.3)

    def test_no_days_no_estimate(self):
        self.assertEqual(energy_model.summarize({}, self.info(), 0), (None, {}))


if __name__ == '__main__':
    unittest.main()
