"""Testes do staging do artifact `network` (scripts/stage_network.py): só os
dados do site saem para o deploy; o modelo e o resto do zip ficam de fora.
"""
import contextlib
import io
import os
import sys
import tempfile
import unittest
import zipfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import stage_network  # noqa: E402


class Stage(unittest.TestCase):
    def stage(self, names):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        zpath, site = os.path.join(tmp.name, 'a.zip'), os.path.join(tmp.name, 'site')
        with zipfile.ZipFile(zpath, 'w') as z:
            for n in names:
                z.writestr(n, '{}')
        with contextlib.redirect_stdout(io.StringIO()):
            stage_network.main(zpath, site)
        return tmp.name

    def test_only_site_data_is_written(self):
        data = [f'data/{n}.json' for n in stage_network.DATA]
        root = self.stage(data + ['ohmigo/chargers.json', 'photos/0123456789abcdef.jpg'])
        found = sorted(os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
                       for d, _, files in os.walk(root) for f in files)
        self.assertEqual(found, ['a.zip'] + sorted('site/' + n for n in data))

    def test_optional_data_is_staged_when_present(self):
        data = [f'data/{n}.json' for n in stage_network.DATA + stage_network.OPTIONAL_DATA]
        root = self.stage(data + ['ohmigo/chargers.json'])
        found = sorted(os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
                       for d, _, files in os.walk(root) for f in files)
        self.assertEqual(found, ['a.zip'] + sorted('site/' + n for n in data))

    def test_missing_data_file_fails(self):
        with self.assertRaises(SystemExit):
            self.stage(['data/stats.json'])


if __name__ == '__main__':
    unittest.main()
