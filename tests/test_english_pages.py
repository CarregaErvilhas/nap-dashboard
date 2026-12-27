"""The English files build_site.py writes next to each page, for the search engines."""
import json
import os
import re
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import build_site  # noqa: E402


def read(*path):
    with open(os.path.join(ROOT, *path), encoding='utf-8') as fh:
        return fh.read()


def head(text):
    langs = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', text))
    return (re.search(r'<html lang="([^"]+)">', text).group(1), re.search(r'<title>([^<]*)</title>', text).group(1),
            re.findall(r'<link rel="canonical" href="([^"]+)">', text), langs)


class EnglishPages(unittest.TestCase):
    def test_every_page_but_the_redirect_has_one(self):
        self.assertEqual(set(build_site.PAGES) - set(build_site.PAGE_EN), {'volta.html'})

    def test_both_versions_point_at_each_other(self):
        for pt, (en, title, _) in build_site.PAGE_EN.items():
            with self.subTest(page=pt):
                lang_pt, title_pt, canon_pt, links_pt = head(read('site', pt))
                lang_en, title_en, canon_en, links_en = head(read('site', en))
                self.assertEqual((lang_pt, lang_en), ('pt-PT', 'en'))
                self.assertNotEqual(title_pt, title_en)
                self.assertEqual(title_en, title)
                self.assertEqual(canon_pt, [build_site.page_url(pt)])
                self.assertEqual(canon_en, [build_site.page_url(en)])
                self.assertEqual(links_pt, links_en)
                self.assertEqual(links_pt, {'pt-PT': canon_pt[0], 'en': canon_en[0], 'x-default': canon_pt[0]})

    def test_english_pages_link_to_english_pages(self):
        for en in build_site.PAGES_EN:
            left = set(re.findall(r'href="(\w+\.html)', read('site', en))) & set(build_site.PAGE_EN)
            self.assertEqual(left, set(), en)

    @unittest.skipUnless(shutil.which('node'), 'node not installed')
    def test_links_follow_the_language(self):
        """Those in the HTML too, and those built once: the address says the language."""
        js = read('assets', 'site', 'common.js')
        code = js[js.index('  var PAGE_EN = '):js.index('  var headPt = null;')] + js[js.index('  function syncPageLinks()'):js.index('  function syncLangLinks()')]
        run = """
          var now, lang = function () { return now; };
          var links = %s.map(function (h) { return { h: h, getAttribute: function () { return this.h; }, setAttribute: function (_, v) { this.h = v; } }; });
          var document = { querySelectorAll: function () { return links; } };
          %s
          var out = ['en', 'pt'].map(function (l) { now = l; syncPageLinks(); return links.map(function (a) { return a.h; }); });
          console.log(JSON.stringify(out));
        """
        same = ['https://ocarroeletrico.com/index.html', 'data/latest.json', '#hubs', 'volta.html']
        pt = ['index.html?q=Lisboa', 'rede.html#energia', 'estados.html', 'condicoes.html#dados', *same]
        en = ['en.html?q=Lisboa', 'network.html#energia', 'statuses.html', 'condicoes.html?lang=en#dados', *same]
        start = [*pt[:2], 'estados.html?lang=en', *pt[3:]]
        done = subprocess.run(['node', '-e', run % (json.dumps(start), code)], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(done.stdout), [en, pt])

    def test_the_sitemap_lists_them(self):
        """pages.yml writes the sitemap by hand; a redirect does not belong there."""
        lists = ' '.join(re.findall(r'for u in ((?:.|\\\n)*?); do', read('.github', 'workflows', 'pages.yml')))
        names = {'index.html' if p == '/' else p[1:] for p in re.findall(r'/\S*', lists)}
        self.assertEqual(names, {*build_site.PAGES, *build_site.PAGES_EN, 'privacidade.html', 'condicoes.html'} - {'volta.html'})


if __name__ == '__main__':
    unittest.main()
