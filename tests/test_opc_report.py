"""Tests for build_site.write_opc_json (deterministic report + weekly insights)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import build_site  # noqa: E402


class OpcReportTest(unittest.TestCase):
    def test_merges_deterministic_report_and_insights(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        outdir = os.path.join(tmp.name, 'site')
        rep_path = os.path.join(tmp.name, 'opc_report.json')
        ins_path = os.path.join(tmp.name, 'insights.json')

        with open(rep_path, 'w', encoding='utf-8') as fh:
            json.dump({
                'schema': 2, 'date': '2026-12-06', 'snapshot': '2026-12-06T03:00:00Z',
                'sources': ['nap', 'hardware'], 'churn': {'since': None, 'items': []},
                'opcs': [{'id': 'ATLA', 'name': 'Atlante', 'sites': 10, 'points': 20,
                          'imp': 1, 'sus': 0, 'anchor': 'opc-ATLA', 'findings': []}],
            }, fh)
        with open(ins_path, 'w', encoding='utf-8') as fh:
            json.dump({
                'schema': 1, 'date': '2026-12-06', 'snapshot': '2026-12-06T03:00:00Z',
                'model': 'opencode/deepseek-test',
                'summary_pt': 'Resumo', 'summary_en': 'Summary',
                'insights': [{'id': 'a', 'kind': 'pattern', 'impact': 'high',
                              'opcs': ['ATLA'], 'sites': [],
                              'title_pt': 'T', 'title_en': 'T',
                              'body_pt': 'B', 'body_en': 'B', 'evidence': 'E'}],
            }, fh)

        out = build_site.write_opc_json(outdir, report_path=rep_path, insights_path=ins_path)
        self.assertEqual(out['schema'], 2)
        self.assertEqual(out['opcs'][0]['id'], 'ATLA')
        self.assertEqual(out['insights']['model'], 'opencode/deepseek-test')
        written = json.load(open(os.path.join(outdir, 'data', 'opc.json'), encoding='utf-8'))
        self.assertEqual(written['insights']['summary_pt'], 'Resumo')

    def test_preserves_existing_opc_json_when_report_absent(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        outdir = os.path.join(tmp.name, 'site')
        os.makedirs(os.path.join(outdir, 'data'), exist_ok=True)
        with open(os.path.join(outdir, 'data', 'opc.json'), 'w', encoding='utf-8') as fh:
            json.dump({'schema': 2, 'date': '2026-12-01', 'opcs': [{'id': 'GLPP'}],
                       'insights': {'summary_pt': 'Velho'}}, fh)

        out = build_site.write_opc_json(
            outdir,
            report_path=os.path.join(tmp.name, 'missing_rep.json'),
            insights_path=os.path.join(tmp.name, 'missing_ins.json'),
        )
        self.assertEqual(out['date'], '2026-12-01')
        self.assertEqual(out['opcs'][0]['id'], 'GLPP')
        # A data-free rebuild keeps the published weekly insights.
        self.assertEqual(out['insights']['summary_pt'], 'Velho')

    def test_unreadable_insights_file_keeps_staged_block(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        outdir = os.path.join(tmp.name, 'site')
        os.makedirs(os.path.join(outdir, 'data'), exist_ok=True)
        with open(os.path.join(outdir, 'data', 'opc.json'), 'w', encoding='utf-8') as fh:
            json.dump({'schema': 2, 'opcs': [], 'insights': {'summary_pt': 'Velho'}}, fh)
        bad = os.path.join(tmp.name, 'ins.json')
        with open(bad, 'w', encoding='utf-8') as fh:
            fh.write('{not json')
        out = build_site.write_opc_json(
            outdir, report_path=os.path.join(tmp.name, 'missing_rep.json'), insights_path=bad)
        self.assertEqual(out['insights']['summary_pt'], 'Velho')


    def test_new_report_without_insights_keeps_published_block(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        outdir = os.path.join(tmp.name, 'site')
        os.makedirs(os.path.join(outdir, 'data'), exist_ok=True)
        with open(os.path.join(outdir, 'data', 'opc.json'), 'w', encoding='utf-8') as fh:
            json.dump({'schema': 2, 'opcs': [], 'insights': {'summary_pt': 'Velho'}}, fh)
        rep = os.path.join(tmp.name, 'rep.json')
        with open(rep, 'w', encoding='utf-8') as fh:
            json.dump({'schema': 2, 'date': '2026-12-06', 'opcs': [{'id': 'ATLA'}]}, fh)
        out = build_site.write_opc_json(
            outdir, report_path=rep, insights_path=os.path.join(tmp.name, 'missing.json'))
        self.assertEqual(out['opcs'][0]['id'], 'ATLA')
        self.assertEqual(out['insights']['summary_pt'], 'Velho')

    def test_oversized_opc_json_degrades_samples_instead_of_failing(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        dst = os.path.join(tmp.name, 'opc.json')
        samples = [{'site': f'S{i}', 'evse': 'e', 'oop': None, 'detail': 'd' * 100} for i in range(8)]
        doc = {'schema': 2, 'opcs': [{'id': 'A', 'findings': [{'code': 'ohm_over', 'samples': samples}]}]}
        build_site._dump_capped(doc, dst, max_bytes=900)
        out = json.load(open(dst, encoding='utf-8'))
        self.assertLessEqual(os.path.getsize(dst), 900)
        self.assertEqual(len(out['opcs'][0]['findings'][0]['samples']), 3)
        build_site._dump_capped(doc, dst, max_bytes=300)
        out = json.load(open(dst, encoding='utf-8'))
        self.assertEqual(out['opcs'][0]['findings'][0]['samples'], [])

    def test_opc_json_fits_even_when_samples_are_not_the_bulk(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        dst = os.path.join(tmp.name, 'opc.json')
        opcs = [{'id': f'O{i}', 'name': 'n' * 50, 'findings': [{'code': 'x', 'samples': []}] * 5} for i in range(40)]
        # Fits once the findings go: every operator stays, marked as findings omitted.
        build_site._dump_capped({'schema': 2, 'opcs': opcs}, dst, max_bytes=4000)
        out = json.load(open(dst, encoding='utf-8'))
        self.assertLessEqual(os.path.getsize(dst), 4000)
        self.assertTrue(out['truncated'])
        self.assertEqual(len(out['opcs']), 40)
        self.assertTrue(all(o['findings'] == [] for o in out['opcs']))
        self.assertTrue(out['findings_omitted'])
        build_site._dump_capped({'schema': 2, 'opcs': opcs}, dst, max_bytes=200)
        out = json.load(open(dst, encoding='utf-8'))
        self.assertEqual(out['opcs'], [])
        self.assertLessEqual(os.path.getsize(dst), 200)


if __name__ == '__main__':
    unittest.main()
