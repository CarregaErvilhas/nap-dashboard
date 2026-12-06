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
    def test_wow_deltas_and_brief(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        d = tmp.name

        rep_path = os.path.join(d, 'opc_report.json')
        prev_path = os.path.join(d, 'prev_snap.json')
        news_path = os.path.join(d, 'novidades.md')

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
                ],
            }, fh)

        with open(prev_path, 'w', encoding='utf-8') as fh:
            json.dump({
                'date': '2026-11-30',
                'snapshot': '2026-11-30T03:00:00Z',
                'opcs': {
                    'ATLA': {'imp': 1, 'sus': 2, 'by_rule': {'ohm_over': 1}},
                    'GLPP': {'imp': 4, 'sus': 8, 'by_rule': {'ohm_over': 4, 'ohm_under': 8}},
                },
            }, fh)

        with open(news_path, 'w', encoding='utf-8') as fh:
            fh.write('# Novidades\n- **Estreias:** 2 novos locais.\n')

        brief = insights_brief.build_brief(
            report_json=rep_path,
            prev_snapshot_path=prev_path,
            novidades_md=news_path,
            archive_json=os.path.join(d, 'missing.json'),
            hardware_csv=os.path.join(d, 'missing_hw.csv'),
            osm_op_csv=os.path.join(d, 'missing_osm.csv'),
            sites_csv=os.path.join(d, 'missing_s.csv'),
            points_csv=os.path.join(d, 'missing_p.csv'),
        )
        self.assertEqual(brief['wow']['biggest_fixes'][0]['id'], 'GLPP')
        self.assertEqual(brief['wow']['biggest_fixes'][0]['delta_imp'], -4)
        self.assertEqual(brief['wow']['biggest_regressions'][0]['id'], 'ATLA')
        self.assertEqual(brief['wow']['biggest_regressions'][0]['delta_imp'], 4)
        self.assertEqual(brief['known_opcs'], ['ATLA', 'GLPP'])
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

    def test_validate_insights_grounding_and_rules(self):
        opcs = {'ATLA', 'GLPP'}
        sites = {'CSC-00001', 'LSB-00002'}
        all_ids = opcs | sites

        doc = self._valid_doc()
        self.assertEqual(validate_insights.validate_doc(doc, opcs, sites, all_ids), [])

        # Reject unknown OPC
        bad_opc = self._valid_doc()
        bad_opc['insights'][0]['opcs'] = ['FAKE']
        errs = validate_insights.validate_doc(bad_opc, opcs, sites, all_ids)
        self.assertTrue(any('unknown opcs' in e for e in errs))

        # Reject unknown site
        bad_site = self._valid_doc()
        bad_site['insights'][0]['sites'] = ['FAKE-99999']
        errs = validate_insights.validate_doc(bad_site, opcs, sites, all_ids)
        self.assertTrue(any('unknown sites' in e for e in errs))

        # Reject hallucinated backtick ID in prose
        bad_bt = self._valid_doc()
        bad_bt['insights'][0]['body_pt'] += ' Ver também `FAKE-12345`.'
        errs = validate_insights.validate_doc(bad_bt, opcs, sites, all_ids)
        self.assertTrue(any('ungrounded backtick IDs' in e for e in errs))

        # Reject "voltagem"
        bad_pt = self._valid_doc()
        bad_pt['insights'][0]['body_pt'] = bad_pt['insights'][0]['body_pt'].replace('tensão', 'voltagem')
        errs = validate_insights.validate_doc(bad_pt, opcs, sites, all_ids)
        self.assertTrue(any('voltagem' in e for e in errs))

        # Reject < 3 insights
        short_doc = self._valid_doc()
        short_doc['insights'] = short_doc['insights'][:2]
        errs = validate_insights.validate_doc(short_doc, opcs, sites, all_ids)
        self.assertTrue(any('3 to 6 items' in e for e in errs))


if __name__ == '__main__':
    unittest.main()
