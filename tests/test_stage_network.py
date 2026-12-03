"""Testes do staging do artifact `network` (scripts/stage_network.py): a cópia
transitória das miniaturas de um artifact antigo. Sai com ela na fase 3.
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
import zipfile
from unittest import mock

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import stage_network  # noqa: E402

JPEG = b'\xff\xd8\xff\xe0' + b'x' * 20
NAME = 'photos/0123456789abcdef.jpg'


class Photos(unittest.TestCase):
    def stage(self, extra):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        zpath, out = os.path.join(tmp.name, 'a.zip'), os.path.join(tmp.name, 'public')
        with zipfile.ZipFile(zpath, 'w') as z:
            for n in stage_network.DATA:
                z.writestr(f'data/{n}.json', '{}')
            z.writestr('ohmigo/chargers.json', json.dumps({'schema': 1, 'sites': [{}]}))
            for name, body in extra.items():
                z.writestr(name, body)
        with mock.patch.object(stage_network, 'MIN_SITES', 1), contextlib.redirect_stdout(io.StringIO()):
            stage_network.main(zpath, os.path.join(tmp.name, 'site'), out)
        return out

    def test_old_artifact_keeps_its_thumbnails(self):
        out = self.stage({NAME: JPEG, 'photos/fedcba9876543210.jpg': b'<html>', 'photos/../x.jpg': JPEG})
        self.assertEqual(os.listdir(os.path.join(out, 'photos')), ['0123456789abcdef.jpg'])
        with open(os.path.join(out, NAME), 'rb') as fh:
            self.assertEqual(fh.read(), JPEG)

    def test_new_artifact_makes_no_photos_dir(self):
        out = self.stage({})
        self.assertTrue(os.path.isfile(os.path.join(out, 'ohmigo', 'chargers.json')))
        self.assertFalse(os.path.exists(os.path.join(out, 'photos')))


if __name__ == '__main__':
    unittest.main()
