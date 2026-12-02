"""O check `anchor` de scripts/pipeline_guard.py (coverage.anchor_mismatch == 0)."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import pipeline_guard  # noqa: E402


class AnchorCheckTest(unittest.TestCase):
    def run_guard(self, coverage=None, argv=()):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'data'))
            # Só o mínimo para o guard não parar antes do fim: os outros checks
            # falham (CSVs vazios ou em falta), aqui só interessa a linha anchor.
            for name, cols in (('nap_static_sites', 'site_id'), ('nap_static_points', 'site_id,point_id')):
                with open(os.path.join(d, 'data', f'{name}.csv'), 'w') as f:
                    f.write(cols + '\n')
            if coverage is not None:
                with open(os.path.join(d, 'data', 'archive_stats.json'), 'w') as f:
                    json.dump({'coverage': coverage}, f)
            out, cwd, old_argv = io.StringIO(), os.getcwd(), sys.argv
            try:
                os.chdir(d)
                sys.argv = ['pipeline_guard.py', *argv]
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                    pipeline_guard.main()
            finally:
                os.chdir(cwd)
                sys.argv = old_argv
        return [line for line in out.getvalue().splitlines() if 'anchor' in line]

    def test_zero_mismatches_pass(self):
        self.assertTrue(self.run_guard({'anchor_mismatch': 0, 'anchor_checked': 10})[0].startswith('PASS'))

    def test_any_mismatch_fails(self):
        self.assertTrue(self.run_guard({'anchor_mismatch': 3, 'anchor_checked': 10})[0].startswith('FAIL'))

    def test_missing_counter_fails(self):
        self.assertTrue(self.run_guard({'anchor_checked': 10})[0].startswith('FAIL'))

    def test_bool_false_fails(self):
        self.assertTrue(self.run_guard({'anchor_mismatch': False, 'anchor_checked': 10})[0].startswith('FAIL'))

    def test_no_archive_file_skips(self):
        self.assertTrue(self.run_guard()[0].startswith('SKIP'))

    def test_skip_flag(self):
        self.assertEqual(self.run_guard({'anchor_mismatch': 3}, ['--skip=anchor']), ['SKIP  anchor'])


if __name__ == '__main__':
    unittest.main()
