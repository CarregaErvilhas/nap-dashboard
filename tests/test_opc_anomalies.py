"""Unit tests for scripts/opc_anomalies.py."""
import csv
import datetime as dt
import json
import math
import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import opc_anomalies  # noqa: E402


def _write_csv(path, cols, rows):
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, '') for c in cols})


SITES_COLS = [
    'site_id', 'external_id', 'name', 'last_updated', 'latitude', 'longitude',
    'postcode', 'city', 'country', 'address_line', 'nuts1', 'nuts2', 'nuts3',
    'operator_id', 'operator_name', 'operator_website', 'operator_phone',
    'auth_methods', 'applicable_vehicles', 'n_points', 'station_ids',
    'operating_hours', 'location_description', 'accessibility',
]
POINTS_COLS = [
    'point_id', 'point_external_id', 'site_id', 'site_external_id', 'station_id',
    'operator_id', 'usage_type', 'is_green_energy', 'available_charging_power',
    'brands_accepted', 'connector_type', 'charging_mode', 'connector_format',
    'max_power_w', 'voltage', 'max_current',
]


class OpcAnomaliesTest(unittest.TestCase):
    def test_expected_power(self):
        self.assertAlmostEqual(opc_anomalies.expected_power(230, 10, 'mode2AC1p'), 2300.0)
        self.assertAlmostEqual(opc_anomalies.expected_power(230, 32, 'mode3AC3p'), math.sqrt(3) * 230 * 32)
        self.assertIsNone(opc_anomalies.expected_power(0, 10, 'mode2AC1p'))
        self.assertIsNone(opc_anomalies.expected_power('bad', 10, 'mode2AC1p'))

    def test_missing_required_points_csv_raises(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        sites_csv = os.path.join(tmp.name, 'sites.csv')
        _write_csv(sites_csv, SITES_COLS, [])
        with self.assertRaises(FileNotFoundError):
            opc_anomalies.analyze(sites_csv=sites_csv, points_csv=os.path.join(tmp.name, 'missing.csv'))

    def test_rules_unpadded_samples_and_optional_sources(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        d = tmp.name

        sites_csv = os.path.join(d, 'sites.csv')
        points_csv = os.path.join(d, 'points.csv')
        hw_csv = os.path.join(d, 'hw.csv')
        caop_csv = os.path.join(d, 'caop.csv')
        dyn_csv = os.path.join(d, 'dyn.csv')
        hist_json = os.path.join(d, 'hist.json')
        model_json = os.path.join(d, 'model.json')

        _write_csv(sites_csv, SITES_COLS, [
            {'site_id': 'S1', 'external_id': 'CSC-00001', 'name': 'Cascais 1',
             'last_updated': '2026-12-01T10:00:00Z', 'latitude': '38.7', 'longitude': '-9.4',
             'postcode': '2750-001', 'city': 'Cascais', 'country': 'PT', 'nuts1': 'PT1',
             'operator_id': 'ATLA', 'operator_name': 'Atlante', 'auth_methods': 'app', 'n_points': '2'},
            {'site_id': 'S2', 'external_id': 'LSB-00002', 'name': 'Lisboa 2',
             'last_updated': '2026-12-01T10:00:00Z', 'latitude': '10.0', 'longitude': '10.0',
             'postcode': 'BAD', 'city': '', 'country': 'PT', 'nuts1': 'PT1',
             'operator_id': 'ATLA', 'operator_name': 'Atlante PT', 'auth_methods': '', 'n_points': '1'},
            {'site_id': 'S3', 'external_id': '0001PL0001', 'name': 'Sem OP',
             'last_updated': '2026-12-01T10:00:00Z', 'latitude': '38.7', 'longitude': '-9.1',
             'postcode': '1000-001', 'city': 'Lisboa', 'country': 'PT', 'nuts1': 'PT1',
             'operator_id': '', 'operator_name': '', 'auth_methods': 'app', 'n_points': '1'},
        ])

        _write_csv(points_csv, POINTS_COLS, [
            # ohm_over (230*10=2300 vs 7400)
            {'point_id': 'CSC-00001-01', 'point_external_id': 'PT*ATL*E*CSC*00001*01',
             'site_id': 'S1', 'site_external_id': 'CSC-00001', 'operator_id': 'ATLA',
             'usage_type': 'public', 'connector_type': 'iec62196T2', 'charging_mode': 'mode2AC1p',
             'connector_format': 'cableMode3', 'max_power_w': '7400', 'voltage': '230', 'max_current': '10'},
            # dup_connector + mode_connector (chademo in mode3AC3p) + dc_placeholder_v (750V)
            {'point_id': 'CSC-00001-02', 'point_external_id': 'PT*ATL*E*CSC*00001*02',
             'site_id': 'S1', 'site_external_id': 'CSC-00001', 'operator_id': 'ATLA',
             'usage_type': 'public', 'connector_type': 'chademo', 'charging_mode': 'mode3AC3p',
             'connector_format': 'cableMode3', 'max_power_w': '50000', 'voltage': '750', 'max_current': '125'},
            {'point_id': 'CSC-00001-02', 'point_external_id': 'PT*ATL*E*CSC*00001*02',
             'site_id': 'S1', 'site_external_id': 'CSC-00001', 'operator_id': 'ATLA',
             'usage_type': 'public', 'connector_type': 'chademo', 'charging_mode': 'mode3AC3p',
             'connector_format': 'cableMode3', 'max_power_w': '50000', 'voltage': '750', 'max_current': '125'},
            # Combo DC 150kW in mode4DC: must NOT trigger mode_connector or plug_cap_ac!
            {'point_id': 'LSB-00002-01', 'point_external_id': 'PT*ATL*E*LSB*00002*99',
             'site_id': 'S2', 'site_external_id': 'LSB-00002', 'operator_id': 'ATLA',
             'usage_type': '', 'connector_type': 'iec62196T2COMBO', 'charging_mode': 'mode4DC',
             'connector_format': 'cableMode3', 'max_power_w': '150000', 'voltage': '400', 'max_current': '375'},
            {'point_id': '0001PL0001-01', 'point_external_id': 'PT*CNT*0001PL0001*01',
             'site_id': 'S3', 'site_external_id': '0001PL0001', 'operator_id': '',
             'usage_type': 'public', 'connector_type': 'iec62196T2', 'charging_mode': 'mode3AC3p',
             'connector_format': 'socket', 'max_power_w': '22000', 'voltage': '230', 'max_current': '32'},
        ])

        # hardware_checks.py writes internal site_id ('S2') in `site`
        _write_csv(hw_csv, ['check', 'severity', 'site', 'point', 'operator', 'connector',
                            'nap_v', 'osm_v', 'model_v', 'hardware', 'evidence'], [
            {'check': 'classe_errada', 'site': 'S2', 'point': 'LSB-00002-01',
             'nap_v': '400', 'osm_v': '1000', 'evidence': 'NAP 400 V vs OSM 1000 V'},
        ])
        _write_csv(caop_csv, ['site_id', 'mcode', 'conc_real', 'dist_real',
                              'longitude', 'latitude', 'conc_code', 'dist_code', 'km'], [
            {'site_id': 'S1', 'conc_real': 'Oeiras', 'dist_real': 'Lisboa',
             'conc_code': 'Cascais', 'dist_code': 'Lisboa', 'km': '8'},
        ])
        _write_csv(dyn_csv, ['point_id', 'site_id', 'status', 'snapshot_time'], [
            {'point_id': 'LSB-00002-01', 'site_id': 'S2', 'status': 'removed'},
        ])
        # Nested site_history.json shape as produced by archive_history.py
        with open(hist_json, 'w', encoding='utf-8') as fh:
            json.dump({'coverage': {'start': '2026-11-08', 'end': '2026-12-06', 'days': 28},
                       'sites': {'S1': {'down': 85.5, 'days': 28}}}, fh)
        with open(model_json, 'w', encoding='utf-8') as fh:
            json.dump({'sites': [{'code': 'CSC-00001', 'id': 'ATL-CSC-00001'}]}, fh)

        report, ev_rows = opc_anomalies.analyze(
            sites_csv=sites_csv, points_csv=points_csv,
            xsd_path=os.path.join(ROOT, 'assets/schemas/energyInfrastructure.xsd'),
            hardware_csv=hw_csv, concelho_csv=caop_csv, dynamic_csv=dyn_csv,
            history_json=hist_json, model_json=model_json,
            now_utc=dt.datetime(2026, 12, 6, 12, 0, tzinfo=dt.timezone.utc),
        )

        self.assertEqual(report['schema'], 2)
        self.assertEqual(set(report['sources']), {'nap', 'hardware', 'caop', 'dynamic', 'archive'})
        by_opc = {o['id']: o for o in report['opcs']}
        atla = by_opc['ATLA']
        by_code = {f['code']: f for f in atla['findings']}

        self.assertIn('ohm_over', by_code)
        self.assertEqual(by_code['ohm_over']['n'], 1)
        self.assertEqual(len(by_code['ohm_over']['samples']), 1)
        self.assertEqual(by_code['ohm_over']['samples'][0]['oop'], 'ATL-CSC-00001')

        # Combo DC 150kW must NOT trigger plug_cap_ac
        self.assertNotIn('plug_cap_ac', by_code)
        # mode_connector only for the 2 chademo rows, not combo
        self.assertEqual(by_code['mode_connector']['n'], 2)
        # 1 ohm_over + 2 dup chademo rows (shared across dup_connector & mode_connector) = 3 imp, not 4
        self.assertEqual(atla['imp'], 3)

        self.assertIn('dup_connector', by_code)
        self.assertIn('dc_placeholder_v', by_code)
        self.assertIn('dc_800v_class', by_code)
        self.assertEqual(by_code['dc_800v_class']['samples'][0]['site'], 'LSB-00002')
        self.assertIn('outside_pt', by_code)
        self.assertIn('caop_concelho', by_code)
        self.assertIn('removed_in_static', by_code)
        self.assertIn('prolonged_outage', by_code)
        self.assertIn('emi3_suffix', by_code)
        self.assertIn('name_fragmentation', by_code)
        self.assertIn('postcode_format', by_code)
        self.assertIn('metadata_missing', by_code)
        self.assertIn('usage_missing', by_code)

        self.assertIn('missing_operator', {f['code'] for f in by_opc['SEM_OPC']['findings']})
        self.assertGreater(len(ev_rows), 10)

        report_min, _ = opc_anomalies.analyze(
            sites_csv=sites_csv, points_csv=points_csv,
            xsd_path=os.path.join(ROOT, 'assets/schemas/energyInfrastructure.xsd'),
            hardware_csv=os.path.join(d, 'missing1.csv'),
            concelho_csv=os.path.join(d, 'missing2.csv'),
            dynamic_csv=os.path.join(d, 'missing3.csv'),
            history_json=os.path.join(d, 'missing4.json'),
            model_json=os.path.join(d, 'missing5.json'),
        )
        self.assertEqual(report_min['sources'], ['nap'])

    def test_dup_connector_does_not_inflate_imp_total(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        sites_csv = os.path.join(tmp.name, 'sites.csv')
        points_csv = os.path.join(tmp.name, 'points.csv')
        _write_csv(sites_csv, SITES_COLS, [
            {'site_id': 'S1', 'external_id': 'CSC-00001', 'last_updated': '2026-12-01T10:00:00Z',
             'latitude': '38.7', 'longitude': '-9.4', 'postcode': '2750-001', 'city': 'Cascais',
             'country': 'PT', 'nuts1': 'PT1', 'operator_id': 'ATLA', 'operator_name': 'Atlante',
             'auth_methods': 'app', 'n_points': '1'},
        ])
        _write_csv(points_csv, POINTS_COLS, [
            {'point_id': 'CSC-00001-01', 'point_external_id': 'PT*ATL*E*CSC*00001*01',
             'site_id': 'S1', 'site_external_id': 'CSC-00001', 'operator_id': 'ATLA',
             'usage_type': 'public', 'connector_type': 'iec62196T2', 'charging_mode': 'mode2AC1p',
             'connector_format': 'socket', 'max_power_w': '7400', 'voltage': '230', 'max_current': '10'},
            {'point_id': 'CSC-00001-01', 'point_external_id': 'PT*ATL*E*CSC*00001*01',
             'site_id': 'S1', 'site_external_id': 'CSC-00001', 'operator_id': 'ATLA',
             'usage_type': 'public', 'connector_type': 'iec62196T2', 'charging_mode': 'mode2AC1p',
             'connector_format': 'socket', 'max_power_w': '7400', 'voltage': '230', 'max_current': '10'},
        ])
        report, _ = opc_anomalies.analyze(
            sites_csv=sites_csv, points_csv=points_csv,
            xsd_path=os.path.join(ROOT, 'assets/schemas/energyInfrastructure.xsd'),
            hardware_csv=os.path.join(tmp.name, 'm1.csv'),
            concelho_csv=os.path.join(tmp.name, 'm2.csv'),
            dynamic_csv=os.path.join(tmp.name, 'm3.csv'),
            history_json=os.path.join(tmp.name, 'm4.json'),
            model_json=os.path.join(tmp.name, 'm5.json'),
        )
        self.assertEqual(report['opcs'][0]['imp'], 2)

    def test_compute_churn(self):
        prev = {
            'snapshot_date': '2026-11-30',
            'opcs': {
                '': {'name': 'Empty key', 'sites': 5, 'points': 5},
                'OLD1': {'name': 'Old Name Lda', 'sites': 5, 'points': 10},
                'GONE': {'name': 'Departed Co', 'sites': 3, 'points': 6},
                'GROW': {'name': 'Growing OPC', 'sites': 10, 'points': 50},
                'TINY': {'name': 'Tiny OPC', 'sites': 1, 'points': 2},
            },
        }
        cur = {
            'NEW2': {'name': 'Old Name, Lda.', 'sites': 5, 'points': 10},
            'JOIN': {'name': 'Brand New OPC', 'sites': 4, 'points': 8},
            'GROW': {'name': 'Growing OPC', 'sites': 15, 'points': 80},
            'TINY': {'name': 'Tiny OPC', 'sites': 2, 'points': 4},
        }
        ch = opc_anomalies.compute_churn(cur, prev)
        self.assertEqual(ch['since'], '2026-11-30')
        states = {i['id']: i['state'] for i in ch['items']}
        self.assertEqual(states, {'NEW2': 'rename', 'JOIN': 'new', 'GONE': 'left', 'GROW': 'growth'})

    def test_previous_dates_legacy_migration(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = os.path.join(tmp.name, 'ev.csv')
        with open(p, 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=['operator_id', 'site_external_id', 'point_id', 'categoria', 'detetado_em'])
            w.writeheader()
            w.writerow({'operator_id': 'ATLA', 'site_external_id': 'CSC-1', 'point_id': 'CSC-1-01',
                        'categoria': 'sobre-declaração', 'detetado_em': '2026-10-01'})
        prev = opc_anomalies._previous_dates(p)
        self.assertEqual(prev[('ATLA', 'CSC-1', 'CSC-1-01', 'ohm_over')], ['2026-10-01'])


class OpcReviewFixesTest(unittest.TestCase):
    XSD = os.path.join(ROOT, 'assets/schemas/energyInfrastructure.xsd')
    NOW = dt.datetime(2026, 12, 6, 12, 0, tzinfo=dt.timezone.utc)

    def _site(self, sid, ext, op):
        return {'site_id': sid, 'external_id': ext, 'last_updated': '2026-12-01T10:00:00Z',
                'latitude': '38.7', 'longitude': '-9.4', 'postcode': '2750-001', 'city': 'Cascais',
                'country': 'PT', 'nuts1': 'PT1', 'operator_id': op, 'operator_name': op,
                'auth_methods': 'app', 'n_points': '1'}

    def _pt(self, sid, ext, op, pid='P-01', ct='iec62196T2', **kw):
        r = {'point_id': pid, 'point_external_id': f'PT*{op}*E*{pid}', 'site_id': sid,
             'site_external_id': ext, 'operator_id': op, 'usage_type': 'public',
             'connector_type': ct, 'charging_mode': 'mode3AC3p', 'connector_format': 'socket',
             'max_power_w': '22000', 'voltage': '230', 'max_current': '32'}
        r.update(kw)
        return r

    def _run(self, sites, points, hw_rows=None, hist=None, hw_header=True):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        d = tmp.name
        sc, pc, hw, hj = (os.path.join(d, n) for n in ('s.csv', 'p.csv', 'hw.csv', 'h.json'))
        _write_csv(sc, SITES_COLS, sites)
        _write_csv(pc, POINTS_COLS, points)
        if hw_header:
            _write_csv(hw, ['check', 'severity', 'site', 'point', 'operator', 'connector',
                            'nap_v', 'osm_v', 'model_v', 'hardware', 'evidence'], hw_rows or [])
        if hist is not None:
            with open(hj, 'w', encoding='utf-8') as fh:
                json.dump(hist, fh)
        return opc_anomalies.analyze(
            sites_csv=sc, points_csv=pc, xsd_path=self.XSD, hardware_csv=hw,
            concelho_csv=os.path.join(d, 'no1.csv'), dynamic_csv=os.path.join(d, 'no2.csv'),
            history_json=hj, model_json=os.path.join(d, 'no3.json'), now_utc=self.NOW)

    def _codes(self, rep):
        return {f['code'] for o in rep['opcs'] for f in o['findings']}

    def test_empty_static_inputs_rejected(self):
        with self.assertRaises(ValueError):
            self._run([], [])

    def test_clean_hardware_scan_stays_a_source(self):
        sites, pts = [self._site('S1', 'A-1', 'ATLA')], [self._pt('S1', 'A-1', 'ATLA')]
        rep, _ = self._run(sites, pts, hw_rows=[])
        self.assertIn('hardware', rep['sources'])
        rep, _ = self._run(sites, pts, hw_header=False)
        self.assertNotIn('hardware', rep['sources'])

    def test_hardware_finding_keyed_like_nap_finding_for_same_point(self):
        sites = [self._site('S1', 'A-1', 'ATLA')]
        pts = [self._pt('S1', 'A-1', 'ATLA', pid='P-01', point_external_id='PT*ATLA*E*P*05')]
        hw = [{'check': 'classe_errada', 'site': 'A-1', 'point': 'P-01', 'nap_v': '400', 'osm_v': '1000'}]
        rep, _ = self._run(sites, pts, hw_rows=hw)
        self.assertTrue({'dc_800v_class', 'emi3_suffix'} <= self._codes(rep))
        atla = {o['id']: o for o in rep['opcs']}['ATLA']
        # one suspect point (hardware + emi3 share it) plus one suspect connector (enum_invalid)
        self.assertEqual(atla['sus'], 2)

    def test_stale_archive_history_is_not_current(self):
        sites, pts = [self._site('S1', 'A-1', 'ATLA')], [self._pt('S1', 'A-1', 'ATLA')]
        stale = {'coverage': {'start': '2026-10-01', 'end': '2026-11-01', 'days': 28},
                 'sites': {'S1': {'down': 95, 'days': 28}}}
        rep, _ = self._run(sites, pts, hist=stale)
        self.assertNotIn('archive', rep['sources'])
        self.assertNotIn('prolonged_outage', self._codes(rep))
        fresh = dict(stale, coverage={'start': '2026-11-08', 'end': '2026-12-05', 'days': 28})
        rep, _ = self._run(sites, pts, hist=fresh)
        self.assertIn('archive', rep['sources'])
        self.assertIn('prolonged_outage', self._codes(rep))

    def test_duplicate_rows_credit_their_own_opc(self):
        sites = [self._site('S1', 'A-1', 'ATLA'), self._site('S2', 'B-1', 'GLPP')]
        pts = [self._pt('S1', 'A-1', 'ATLA'), self._pt('S1', 'A-1', 'GLPP')]
        rep, _ = self._run(sites, pts)
        by = {o['id']: o for o in rep['opcs']}
        for oid in ('ATLA', 'GLPP'):
            self.assertIn('dup_connector', {f['code'] for f in by[oid]['findings']}, oid)
            self.assertEqual(by[oid]['imp'], 1, oid)


class EvidenceBudgetTest(unittest.TestCase):
    def test_csv_truncated_under_budget_with_header_intact(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = os.path.join(tmp.name, 'ev.csv')
        rows = [{c: 'x' * 40 for c in opc_anomalies.EVIDENCE_COLS} for _ in range(200)]
        kept = opc_anomalies._write_evidence_csv(path, rows, max_bytes=5000)
        self.assertTrue(0 < kept < 200)
        self.assertLessEqual(os.path.getsize(path), 5000)
        with open(path, encoding='utf-8', newline='') as fh:
            self.assertEqual(len(list(csv.DictReader(fh))), kept)
        self.assertEqual(opc_anomalies._write_evidence_csv(path, rows[:2], max_bytes=5000), 2)

    def test_csv_budget_counts_quoting_of_quote_heavy_rows(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = os.path.join(tmp.name, 'ev.csv')
        row = {c: '"' * 40 for c in opc_anomalies.EVIDENCE_COLS}
        opc_anomalies._write_evidence_csv(path, [row] * 200, max_bytes=5000)
        self.assertLessEqual(os.path.getsize(path), 5000)

    def test_truncation_is_stated_in_results_markdown(self):
        rep = {'date': 'd', 'snapshot': 's', 'sources': ['nap'], 'opcs': [], 'churn': {},
               'totals': {'sites': 0, 'points': 0, 'conns': 0, 'opcs': 0, 'imp': 0, 'sus': 0},
               'evidence_truncated': {'kept': 5, 'total': 9}}
        md = opc_anomalies._render_results_md(rep)
        self.assertIn('o CSV tem 5 de 9', md)
        # The details file has its own cap: the CSV's count must not be claimed for it.
        self.assertIn('O detalhe tem o seu próprio limite e diz no fim se foi cortado.', md)
        self.assertNotRegex(md, r'(?i)o detalhe t[eê]m? \d+ de \d+')

    def test_text_cap_cuts_at_line_boundary(self):
        text = '\n'.join(f'line {i} ' + 'y' * 50 for i in range(500))
        out = opc_anomalies._cap_text(text, 4000, 'details')
        self.assertLessEqual(len(out.encode('utf-8')), 4000)
        self.assertIn('Truncado', out)
        self.assertEqual(opc_anomalies._cap_text('curto', 4000, 'details'), 'curto')


if __name__ == '__main__':
    unittest.main()
