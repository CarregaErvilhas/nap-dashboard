"""Unit tests for scripts/insights_brief.py and scripts/validate_insights.py."""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import insights_brief  # noqa: E402
import validate_insights  # noqa: E402


class InsightsTest(unittest.TestCase):
    def test_wow_deltas_source_gating_and_archive_repair(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        d = tmp.name

        rep_path = os.path.join(d, 'opc_report.json')
        prev_path = os.path.join(d, 'prev_snap.json')
        news_path = os.path.join(d, 'novidades.md')
        arch_path = os.path.join(d, 'archive.json')
        model_path = os.path.join(d, 'model.json')

        with open(rep_path, 'w', encoding='utf-8') as fh:
            json.dump({
                'date': '2026-12-06',
                'snapshot': '2026-12-06T03:00:00Z',
                'sources': ['nap'],
                'totals': {'sites': 10, 'points': 20, 'conns': 20, 'opcs': 2, 'imp': 5, 'sus': 10},
                'churn': {'since': '2026-11-30', 'items': []},
                'opcs': [
                    {'id': 'ATLA', 'name': 'Atlante', 'sites': 5, 'points': 10, 'imp': 5, 'sus': 2,
                     'findings': [{'code': 'ohm_over', 'sev': 'CRÍTICO', 'n': 5, 'tot': 10,
                                   'samples': [{'site': 'CSC-00001'}]}]},
                    {'id': 'GLPP', 'name': 'Galp', 'sites': 5, 'points': 10, 'imp': 0, 'sus': 8,
                     'findings': [{'code': 'ohm_under', 'sev': 'MÉDIO', 'n': 8, 'tot': 10,
                                   'samples': [{'site': 'LSB-00002'}]}]},
                    {'id': 'EDPC', 'name': 'EDP', 'sites': 5, 'points': 10, 'imp': 0, 'sus': 0,
                     'findings': []},
                ],
            }, fh)

        # EDPC had 6 prolonged_outage (archive) last week, and archive is absent this week:
        # source gating must NOT report EDPC as a weekly fix!
        with open(prev_path, 'w', encoding='utf-8') as fh:
            json.dump({
                'date': '2026-11-30',
                'snapshot': '2026-11-30T03:00:00Z',
                'sources': ['nap', 'archive'],
                'opcs': {
                    'ATLA': {'imp': 1, 'sus': 2, 'by_rule': {'ohm_over': 1}},
                    'GLPP': {'imp': 4, 'sus': 8, 'by_rule': {'ohm_over': 4, 'ohm_under': 8}},
                    'EDPC': {'imp': 0, 'sus': 6, 'by_rule': {'prolonged_outage': 6}},
                },
            }, fh)

        with open(news_path, 'w', encoding='utf-8') as fh:
            fh.write('# Novidades\n- **Estreias:** 2 novos locais.\n')

        with open(arch_path, 'w', encoding='utf-8') as fh:
            json.dump({
                'coverage': {'days': 28},
                'reliability': [],
                'suspicious': {'operators': []},
                'repair': [
                    {'operator': 'ATLA', 'sockets': 100, 'closed': 20, 'median_min': 142.5, 'p75_min': 300.0},
                    {'operator': 'GLPP', 'sockets': 200, 'closed': 2, 'median_min': None, 'p75_min': None},
                ],
            }, fh)

        with open(model_path, 'w', encoding='utf-8') as fh:
            json.dump({
                'sites': [],
                'operating': [
                    {'operator': 'Ionity', 'codes': ['CBR-00001']},
                    {'operator': 'Tesla', 'codes': []},
                ],
            }, fh)

        brief = insights_brief.build_brief(
            report_json=rep_path,
            prev_snapshot_path=prev_path,
            novidades_md=news_path,
            archive_json=arch_path,
            hardware_csv=os.path.join(d, 'missing_hw.csv'),
            model_json=model_path,
            osm_op_csv=os.path.join(d, 'missing_osm.csv'),
            sites_csv=os.path.join(d, 'missing_s.csv'),
            points_csv=os.path.join(d, 'missing_p.csv'),
        )
        self.assertEqual(brief['wow']['comparable_sources'], ['nap'])
        self.assertEqual(brief['wow']['unavailable_sources'], ['archive'])
        self.assertEqual([x['id'] for x in brief['wow']['biggest_fixes']], ['GLPP'])
        self.assertEqual(brief['wow']['biggest_regressions'][0]['id'], 'ATLA')
        self.assertEqual(brief['archive']['slowest_repair_min'][0]['median_min'], 142.5)
        self.assertEqual(brief['osm_operating_missing']['total_missing_from_nap'], 2)
        self.assertEqual(brief['osm_operating_missing']['with_mobie_ref'], 1)
        self.assertEqual(brief['known_opcs'], ['ATLA', 'EDPC', 'GLPP'])
        self.assertEqual(brief['known_sites'], ['CSC-00001', 'LSB-00002'])

    def _valid_doc(self):
        def item(idx, kind):
            return {
                'id': f'ins-{idx}',
                'kind': kind,
                'impact': 'high',
                'opcs': ['ATLA'],
                'sites': ['CSC-00001'],
                'title_pt': f'Título de teste {idx} com extensão suficiente',
                'title_en': f'Test title {idx} with enough length',
                'body_pt': 'Este parágrafo em português técnico verifica a tensão e potência declaradas em CSC-00001 sem erros.',
                'body_en': 'This paragraph in English verifies the declared voltage and power at CSC-00001 without errors.',
                'evidence': '5/10 tomadas em CSC-00001',
            }
        return {
            'schema': 1,
            'date': '2026-12-06',
            'snapshot': '2026-12-06T03:00:00Z',
            'prev_snapshot': '2026-11-30T03:00:00Z',
            'summary_pt': 'Resumo semanal em português técnico sobre tensão e potência.',
            'summary_en': 'Weekly summary in English about voltage and power anomalies.',
            'insights': [item(1, 'pattern'), item(2, 'delta'), item(3, 'driver_impact')],
        }

    def test_validate_insights_grounding_types_dates_and_summaries(self):
        opcs = {'ATLA', 'GLPP'}
        sites = {'CSC-00001', 'LSB-00002'}
        all_ids = opcs | sites | {'PT*ATL*E*CSC*00001*01', '0001PL0002.01'}
        brief = {'snapshot': '2026-12-06T03:00:00Z', 'wow': {'prev_snapshot': '2026-11-30T03:00:00Z'}}

        doc = self._valid_doc()
        self.assertEqual(validate_insights.validate_doc(doc, opcs, sites, all_ids, brief=brief), [])

        # Valid eMI3 + dot-suffixed IDs in backticks + decimal 3.22 ignored
        good_ids = self._valid_doc()
        good_ids['insights'][0]['body_pt'] += ' Ver `PT*ATL*E*CSC*00001*01`, `0001PL0002.01` e ratio `3.22`.'
        self.assertEqual(validate_insights.validate_doc(good_ids, opcs, sites, all_ids, brief=brief), [])

        # Reject fabricated eMI3 & dot-suffixed IDs
        for fake_tok in ('PT*FAKE*E*CSC*00001*01', 'CSC-00001.99'):
            bad = self._valid_doc()
            bad['insights'][0]['body_pt'] += f' Ver `{fake_tok}`.'
            errs = validate_insights.validate_doc(bad, opcs, sites, all_ids, brief=brief)
            self.assertTrue(any('ungrounded backtick IDs' in e for e in errs), fake_tok)

        # Reject invalid calendar date
        bad_date = self._valid_doc()
        bad_date['date'] = '2026-02-31'
        errs = validate_insights.validate_doc(bad_date, opcs, sites, all_ids, brief=brief)
        self.assertTrue(any('calendar date' in e for e in errs))

        # Reject snapshot mismatch against brief
        bad_snap = self._valid_doc()
        bad_snap['snapshot'] = '2026-11-01T00:00:00Z'
        errs = validate_insights.validate_doc(bad_snap, opcs, sites, all_ids, brief=brief)
        self.assertTrue(any('briefing snapshot' in e for e in errs))

        # Reject non-string types cleanly without raising
        bad_types = self._valid_doc()
        bad_types['summary_pt'] = ['uma lista comprida em vez de string']
        bad_types['insights'][0]['kind'] = ['pattern']
        bad_types['insights'][0]['opcs'] = [{'id': 'ATLA'}]
        errs = validate_insights.validate_doc(bad_types, opcs, sites, all_ids, brief=brief)
        self.assertGreaterEqual(len(errs), 3)

        # Reject ungrounded ID & placeholder in summaries
        bad_sum = self._valid_doc()
        bad_sum['summary_en'] += ' See `FAKE-99999` TODO.'
        errs = validate_insights.validate_doc(bad_sum, opcs, sites, all_ids, brief=brief)
        self.assertTrue(any('summary_en' in e and 'placeholder' in e for e in errs))
        self.assertTrue(any('summary_en' in e and 'ungrounded' in e for e in errs))

        # Reject non-empty opcs/sites when grounding pool is empty
        errs = validate_insights.validate_doc(self._valid_doc(), set(), set(), set())
        self.assertTrue(any('cannot verify opcs' in e for e in errs))
        self.assertTrue(any('cannot verify sites' in e for e in errs))


if __name__ == '__main__':
    unittest.main()
