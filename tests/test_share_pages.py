"""Testes das páginas de partilha /posto-<id>.html (scripts/share_pages.py).

Cada página só tem as etiquetas de pré-visualização do posto e o posto.js, que
leva para /?posto=<id>. Nomes, operadores e créditos vêm de terceiros: têm de
sair escapados, e cada página tem de passar as regras do validate_site.
Corre com `venv/bin/python -m unittest discover -s tests`.
"""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import share_pages  # noqa: E402

PHOTO = 'photos/0123456789abcdef.jpg'


def site(**kw):
    s = {'ext': 'AMD-00051', 'oop': 'EZC-AMD-00051', 'name': 'Alfragide', 'city': 'Amadora',
         'op': 'EZC', 'npts': 2, 'kw': 50.0,
         'ph': [{'src': PHOTO, 'credit': 'Ana', 'license': 'CC-BY-SA-4.0'}]}
    s.update(kw)
    return s


class SharePages(unittest.TestCase):
    def setUp(self):
        cwd = os.getcwd()
        os.chdir(ROOT)  # build_site.OG_IMAGE is relative to the repo root
        self.addCleanup(os.chdir, cwd)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.public = tmp.name
        os.makedirs(os.path.join(self.public, 'photos'))
        with open(os.path.join(self.public, PHOTO), 'wb') as fh:
            fh.write(b'\xff\xd8jpeg')

    def test_photo_with_credit_and_hash(self):
        page = share_pages.render(site(), self.public)
        self.assertIn('<meta property="og:image" content="https://postos.ocarroeletrico.com/' + PHOTO + '?v=', page)
        self.assertIn('content="Foto do posto AMD-00051 · © Ana, CC BY-SA 4.0"', page)
        self.assertIn('<meta property="og:url" content="https://postos.ocarroeletrico.com/posto-EZC-AMD-00051.html">', page)
        self.assertIn('<meta name="description" content="EZC · Amadora · 2 tomadas · até 50 kW">', page)
        self.assertIn('<title>Alfragide (AMD-00051) · Postos PT</title>', page)
        self.assertIn('<a href="/?posto=EZC-AMD-00051">', page)
        self.assertEqual(share_pages.check('p', page), [])

    def test_no_photo_file_falls_back_to_og_png(self):
        for s in (site(ph=[]), site(ph=[{'src': 'photos/ffffffffffffffff.jpg'}]),
                  site(ph=[{'src': '../etc/passwd'}])):
            page = share_pages.render(s, self.public)
            self.assertIn('content="https://postos.ocarroeletrico.com/og.png?v=', page)
            self.assertIn('content="image/png"', page)

    def test_third_party_text_is_escaped(self):
        evil = '"><script>alert(1)</script>'
        page = share_pages.render(site(name=evil, op=evil, city=evil,
                                       ph=[{'src': PHOTO, 'credit': evil}]), self.public)
        self.assertNotIn('<script>alert', page)
        self.assertEqual(share_pages.check('p', page), [])

    def test_only_safe_unique_ids(self):
        made = share_pages.pages([site(), site(), site(oop='../x'), site(oop='a/b'), site(oop=None),
                                  site(oop='OSM-w123')], self.public)
        self.assertEqual(sorted(made), ['EZC-AMD-00051', 'OSM-w123'])

    def test_check_rejects_inline_script(self):
        page = share_pages.render(site(), self.public).replace(
            '<script src="/posto.js"></script>', '<script>alert(1)</script>')
        self.assertTrue(share_pages.check('p', page))

    def test_write(self):
        sdir = os.path.join(self.public, 'site')
        os.makedirs(os.path.join(sdir, 'data'))
        with open(os.path.join(sdir, 'data', 'sites.json'), 'w') as fh:
            json.dump({'sites': [site()]}, fh)
        with self.assertRaises(SystemExit):  # posto.js not staged yet
            share_pages.write(sdir, self.public)
        open(os.path.join(self.public, 'posto.js'), 'w').close()
        open(os.path.join(self.public, 'local.js'), 'w').close()
        open(os.path.join(self.public, 'posto-OLD-1.html'), 'w').close()  # a site that left
        open(os.path.join(self.public, 'local-HUB-old.html'), 'w').close()
        share_pages.write(sdir, self.public)
        self.assertEqual(sorted(f for f in os.listdir(self.public) if f.startswith('posto')),
                         ['posto-EZC-AMD-00051.html', 'posto.js'])
        self.assertEqual([f for f in os.listdir(self.public) if f.startswith('local-')], [])  # no locs

    def test_location_pages(self):
        locs = {'HUB-r1': {'n': 'Colombo', 'c': 'Lisboa'}, 'EST-w2': {'a': 'Rua A', 'c': 'Porto'},
                'EST-w3': {'n': 'Só um'}, '../x': {'n': 'mau'}}
        sites = [site(ext='A-1', hub='HUB-r1', sa='EST-w9', op='Galp', npts=4, kw=150.0, ph=[]),
                 site(ext='A-2', hub='HUB-r1', op='EDP', npts=2, kw=22.0),
                 site(ext='B-1', sa='EST-w2', ph=[]), site(ext='B-2', sa='EST-w2', ph=[]),
                 site(ext='C-1', sa='EST-w3'), site(ext='D-1', sa='../x'), site(ext='D-2', sa='../x'),
                 site(ext='E-1', sa='EST-nope'), site(ext='E-2', sa='EST-nope')]
        made = share_pages.loc_pages(sites, locs, self.public)
        self.assertEqual(sorted(made), ['EST-w2', 'HUB-r1'])
        page = made['HUB-r1']
        self.assertIn('<title>Colombo · Postos PT</title>', page)
        self.assertIn('content="Lisboa · 2 postos · 6 tomadas · até 150 kW · EDP, Galp"', page)
        self.assertIn('<a href="/?local=HUB-r1">', page)
        self.assertIn('<script src="/local.js"></script>', page)
        self.assertIn('content="Colombo: Foto do posto A-2 · © Ana, CC BY-SA 4.0"', page)
        self.assertEqual(share_pages.check('l', page, share_pages.LOC_SCRIPT), [])
        self.assertTrue(share_pages.check('l', page))  # not posto.js
        self.assertIn('<title>Rua A, Porto · Postos PT</title>', made['EST-w2'])
        self.assertIn('content="image/png"', made['EST-w2'])

    def test_location_page_prefers_its_own_photo(self):
        locs = {'EST-w2': {'n': 'Fórum', 'ph': [{'src': PHOTO, 'credit': 'Rui', 'license': 'CC-BY-SA-4.0'}]}}
        made = share_pages.loc_pages([site(ext='B-1', sa='EST-w2'), site(ext='B-2', sa='EST-w2')], locs, self.public)
        self.assertIn('content="Foto do local Fórum · © Rui, CC BY-SA 4.0"', made['EST-w2'])

    def test_olhaoposto_photos_are_linked_at_1024_px(self):
        main = 'https://pictures.ocarroeletrico.com/EST-w2.thumb.jpg?v=eddfb41c'
        locs = {'EST-w2': {'n': 'Fórum', 'ph': [{'src': main, 'credit': 'Rui', 'license': 'CC BY-SA 4.0'}]}}
        made = share_pages.loc_pages([site(ext='B-1', sa='EST-w2'), site(ext='B-2', sa='EST-w2')], locs, self.public)
        self.assertIn('<meta property="og:image" content="https://pictures.ocarroeletrico.com/EST-w2.jpg?v=eddfb41c">',
                      made['EST-w2'])
        self.assertIn('content="image/jpeg"', made['EST-w2'])
        self.assertEqual(share_pages.check('l', made['EST-w2'], share_pages.LOC_SCRIPT), [])
        # Another photo of ours: the Panoramax thumbnail as it is.
        pano = 'https://panoramax.ocarroeletrico.com/api/pictures/3d725423-0960-44ad-96a9-93547c059a87/thumb.jpg'
        self.assertIn(f'content="{pano}"', share_pages.render(site(ph=[{'src': pano, 'credit': 'Ana'}]), self.public))
        # Any other host is not ours: the default image.
        other = share_pages.render(site(ph=[{'src': 'https://evil.example/x.thumb.jpg'}]), self.public)
        self.assertIn('content="https://postos.ocarroeletrico.com/og.png?v=', other)

    def test_location_text_is_escaped(self):
        evil = '"><script>alert(1)</script>'
        made = share_pages.loc_pages([site(ext='A', sa='EST-1', op=evil), site(ext='B', sa='EST-1')],
                                     {'EST-1': {'n': evil, 'c': evil}}, self.public)
        self.assertNotIn('<script>alert', made['EST-1'])
        self.assertEqual(share_pages.check('l', made['EST-1'], share_pages.LOC_SCRIPT), [])


if __name__ == '__main__':
    unittest.main()
