"""Every site/data file the front end loads, or refresh.yml stages, exists."""
import glob
import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
REMOTE = {'changes'}  # read from R2, not from site/data


def read(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as fh:
        return fh.read()


class SiteDataRefsTest(unittest.TestCase):
    def check(self, names):
        self.assertTrue(names)
        missing = [n for n in sorted(names) if not os.path.exists(os.path.join(ROOT, 'site/data', f'{n}.json'))]
        self.assertEqual(missing, [])

    def test_pages_load_files_that_exist(self):
        names = set()
        for p in glob.glob(os.path.join(ROOT, 'assets/site/*.js')):
            names |= set(re.findall(r"N\.load\('(\w+)'\)", read(os.path.relpath(p, ROOT))))
        self.check(names - REMOTE)

    def test_the_network_artifact_stages_files_that_exist(self):
        loop = re.search(r'for n in ([\w ]+); do\n\s*cp -- "site/data/\$n\.json"', read('.github/workflows/refresh.yml'))
        self.check(set(loop.group(1).split()))


if __name__ == '__main__':
    unittest.main()
