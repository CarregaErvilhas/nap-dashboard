"""scripts/network_news.py: escape Markdown e escrita atómica."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import network_news as nn  # noqa: E402


class NetworkNewsSafety(unittest.TestCase):
    def test_md_and_code_escape(self):
        self.assertEqual(nn._md_esc('Lisboa\n[evil](https://x)'), 'Lisboa \\[evil\\](https://x)')
        self.assertEqual(nn._md_esc('a*b_c`d<e>|f'), 'a\\*b\\_c\\`d\\<e\\>\\|f')
        self.assertEqual(nn._code_esc('S1`\r\n`x'), 'S1 x')

    def test_md_inline_roundtrip(self):
        line = f'- **OPCs:** {nn._md_esc("Iberdrola | bp pulse")} (`{nn._code_esc("IBD`1")}`)'
        rendered = nn.md_inline(line[2:])
        self.assertEqual(rendered, '<b>OPCs:</b> Iberdrola | bp pulse (<code>IBD1</code>)')
        self.assertEqual(
            nn.md_inline(nn._md_esc('**<img src=x>**')),
            '**&lt;img src=x&gt;**',
        )
        self.assertEqual(
            nn.md_inline('**<img src=x>** & `a<b`'),
            '<b>&lt;img src=x&gt;</b> &amp; <code>a&lt;b</code>',
        )

    def test_write_atomic(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'out.txt')
            nn._write_atomic(p, 'ok\n')
            with open(p, encoding='utf-8') as f:
                self.assertEqual(f.read(), 'ok\n')
            self.assertFalse(os.path.exists(p + '.tmp'))


if __name__ == '__main__':
    unittest.main()
