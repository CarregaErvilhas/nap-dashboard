"""Third-party text in the public reports stays text (md_safe), and
third-party files have a size limit (feed_safe)."""
import gzip
import html
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import archive_status  # noqa: E402
from feed_safe import TooBig, gunzip_capped, load_json  # noqa: E402
from md_safe import facts_md, html_md, md_cell, md_code  # noqa: E402


class MdSafe(unittest.TestCase):
    def test_cell_keeps_links_and_columns_as_text(self):
        s = md_cell('[x](https://example.invalid) | <b>*y*</b>\n# z')
        self.assertNotIn('](', s.replace('\\]', ''))
        self.assertNotIn(' | ', s.replace('\\|', ''))
        self.assertNotIn('\n', s)
        self.assertEqual(md_cell(None), '—')
        self.assertEqual(md_cell('abcdef', limit=3), 'abc')

    def test_cell_keeps_bare_urls_as_text(self):
        # GFM links a bare https://... or www....; escaped, it shows the same.
        self.assertEqual(md_cell('ver https://x.invalid e www.x.invalid'),
                         'ver https\\://x.invalid e www\\.x.invalid')
        self.assertEqual(md_cell('das 10:30, 3.5 kW'), 'das 10:30, 3.5 kW')

    def test_code_cannot_close_its_backticks(self):
        self.assertEqual(md_code('PT`EVO|1‮'), 'PTEVO/1')
        self.assertEqual(md_code(''), '—')

    def test_a_name_in_the_facts_is_text_on_the_site_and_in_facts_md(self):
        name = '[x](https://example.invalid) <b>*y*</b> & "z" www.x.invalid'
        shown = html_md(name)
        self.assertEqual(html.unescape(shown), name)
        self.assertEqual(html_md("Galp's, Lda"), 'Galp&#x27;s, Lda')
        self.assertEqual(html_md(''), '?')
        md = facts_md(f'<ul>\n<li><b>Escala:</b> {shown} &gt;30%</li>\n</ul>')
        self.assertIn('Escala: ', md)
        self.assertIn(' >30%', md)
        for bad in ('<', '[', ']', '*', '://', 'www.'):
            self.assertNotIn(bad, md)


class FeedSafe(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def write(self, name, data):
        path = os.path.join(self.dir, name)
        with open(path, 'wb') as fh:
            fh.write(data)
        return path

    def test_load_json_refuses_a_file_past_the_limit(self):
        path = self.write('big.json', json.dumps({'x': 'y' * 1000}).encode())
        self.assertEqual(load_json(path)['x'], 'y' * 1000)
        with self.assertRaises(ValueError):
            load_json(path, max_bytes=100)

    def test_gunzip_stops_at_the_limit(self):
        bomb = gzip.compress(b'0' * (10 * 1024 * 1024))
        with self.assertRaises(TooBig):
            gunzip_capped(bomb, 1024 * 1024)
        self.assertEqual(gunzip_capped(gzip.compress(b'abc'), 10), b'abc')

    def test_gunzip_reads_every_member_and_refuses_a_cut_file(self):
        two = gzip.compress(b'{"points":') + gzip.compress(b'{}}')
        self.assertEqual(gunzip_capped(two, 100), b'{"points":{}}')
        with self.assertRaises(TooBig):
            gunzip_capped(two, 12)
        with self.assertRaises(ValueError):
            gunzip_capped(gzip.compress(b'{"a": 1}')[:-8], 100)
        with self.assertRaises(ValueError):
            gunzip_capped(gzip.compress(b'') * 65, 100)
        self.assertEqual(gunzip_capped(gzip.compress(b'{}') + b'\0' * 8, 100), b'{}')

    def test_archive_status_load_uses_the_limits(self):
        path = self.write('status.json.gz', gzip.compress(json.dumps({'points': {}}).encode()))
        self.assertEqual(archive_status.load(path), {'points': {}})
        old = archive_status.MAX_JSON
        archive_status.MAX_JSON = 4
        try:
            with self.assertRaises(ValueError):
                archive_status.load(path)
        finally:
            archive_status.MAX_JSON = old



class MobieNumbers(unittest.TestCase):
    def test_number_refuses_what_float_cannot_hold(self):
        import mobie_tariffs as mt
        self.assertTrue(mt._number('0.25'))
        self.assertTrue(mt._number(10 ** 300))
        self.assertFalse(mt._number(10 ** 400))
        self.assertFalse(mt._number('nan'))
        self.assertFalse(mt._number(True))


if __name__ == '__main__':
    unittest.main()
