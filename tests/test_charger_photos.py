"""As fotos principais do olh'o'posto em scripts/charger_photos.py."""
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import charger_photos as cp  # noqa: E402

JPEG = b'\xff\xd8\xff\xe0' + b'0' * 100
PIC = 'https://pictures.ocarroeletrico.com/'


def feed(published='2000-01-02T00:00:00Z', extra=()):
    return {'license': 'CC-BY-SA-4.0', 'photos': [
        {'target': 'EZC-AMD-00051', 'station': {'id': 'EZC-AMD-00051', 'code': 'AMD-00051'}, 'credit': 'Ana',
         'thumb': PIC + 'EZC-AMD-00051.thumb.jpg', 'page': 'https://olhaoposto.ocarroeletrico.com/postos/EZC-AMD-00051',
         'panoramax': 'abc-1', 'publishedAt': published},
        # Foto de uma tomada: fica no olh'o'posto.
        {'target': 'PTEZCEAMD000511', 'station': {'id': 'EZC-AMD-00051', 'code': 'AMD-00051'},
         'thumb': PIC + 'PTEZCEAMD000511.thumb.jpg', 'publishedAt': published},
        # Miniatura fora do pictures.*: não se descarrega.
        {'target': 'X-1', 'station': {'id': 'X-1'}, 'thumb': 'https://example.org/x.jpg', 'publishedAt': published},
        *extra]}


class OlhaOPostoPhotosTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.tmp.name
        self.patches = [mock.patch.multiple(cp, DUMP=os.path.join(d, 'none.json'), MODEL_PHOTOS=os.path.join(d, 'none.json'),
                                            DIR=os.path.join(d, 'photos'), INDEX=os.path.join(d, 'photos.json')),
                        mock.patch.object(cp.time, 'sleep')]
        for p in self.patches:
            p.start()
        self.calls = []

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def run_with(self, api, all_photos=None):
        def get(url, tries=3):
            self.calls.append(url)
            if url == cp.OLHAOPOSTO_API:
                if isinstance(api, Exception):
                    raise api
                return json.dumps(api).encode()
            if url == cp.OLHAOPOSTO_ALL:
                if all_photos is None or isinstance(all_photos, Exception):
                    raise all_photos or OSError('no photos.json in this test')
                return json.dumps(all_photos).encode()
            return JPEG
        with mock.patch.object(cp, 'get', get), mock.patch('builtins.print'):
            cp.main()
        with open(cp.INDEX) as f:
            return json.load(f)

    def test_station_main_photo_is_copied_with_credit_licence_and_map(self):
        index = self.run_with(feed())
        self.assertEqual(list(index), ['olhaoposto:EZC-AMD-00051'])
        e = index['olhaoposto:EZC-AMD-00051']
        self.assertTrue(os.path.exists(os.path.join(cp.DIR, os.path.basename(e['src']))))
        self.assertEqual(e['credit'], 'Ana')
        self.assertEqual(e['license'], 'CC BY-SA 4.0')
        self.assertEqual(e['map'], 'https://panoramax.ocarroeletrico.com/viewer?focus=map&pic=abc-1')
        self.assertEqual(self.calls, [cp.OLHAOPOSTO_API, cp.OLHAOPOSTO_ALL, PIC + 'EZC-AMD-00051.thumb.jpg'])

    def test_same_photo_is_not_downloaded_again_but_a_new_one_is(self):
        self.run_with(feed())
        self.calls.clear()
        self.run_with(feed())
        self.assertEqual(self.calls, [cp.OLHAOPOSTO_API, cp.OLHAOPOSTO_ALL])
        self.calls.clear()
        index = self.run_with(feed(published='2000-02-01T00:00:00Z'))
        self.assertEqual(self.calls, [cp.OLHAOPOSTO_API, cp.OLHAOPOSTO_ALL, PIC + 'EZC-AMD-00051.thumb.jpg'])
        self.assertEqual(index['olhaoposto:EZC-AMD-00051']['published'], '2000-02-01T00:00:00Z')

    def test_olhaoposto_down_keeps_the_photos_it_had(self):
        self.run_with(feed())
        index = self.run_with(OSError('down'))
        self.assertIn('olhaoposto:EZC-AMD-00051', index)
        self.assertTrue(os.listdir(cp.DIR))

    def test_a_photo_no_longer_listed_leaves_the_site(self):
        self.run_with(feed())
        index = self.run_with({'license': 'CC-BY-SA-4.0', 'photos': []})
        self.assertEqual(index, {})
        self.assertEqual(os.listdir(cp.DIR), [])

    def all_feed(self):
        st = {'id': 'EZC-AMD-00051', 'code': 'AMD-00051'}
        pano = cp.PANORAMAX_OOP + '/api/pictures/'
        return {'license': 'CC-BY-SA-4.0', 'photos': [
            # A principal do posto: já vem do main-photos.
            {'id': 'm', 'origin': 'olhaoposto', 'target': st['id'], 'station': st, 'isMain': True,
             'sizes': {'thumb': {'url': PIC + 'EZC-AMD-00051.thumb.jpg'}}, 'publishedAt': '2000-01-02T00:00:00Z'},
            {'id': 'o2', 'origin': 'olhaoposto', 'target': st['id'], 'station': st, 'isMain': False, 'credit': 'Rui',
             'license': 'CC-BY-SA-4.0', 'sizes': {'thumb': {'url': pano + 'u2/thumb.jpg'}}, 'panoramaxId': 'u2',
             'creditPage': 'https://olhaoposto.ocarroeletrico.com/p/o2', 'takenAt': '2026-07-05T09:28:26',
             'publishedAt': '2000-01-03T00:00:00Z'},
            # A principal de uma tomada também entra.
            {'id': 's1', 'origin': 'olhaoposto', 'target': 'PTEZCEAMD000511', 'station': st, 'isMain': True,
             'sizes': {'thumb': {'url': PIC + 'PTEZCEAMD000511.thumb.jpg'}}, 'publishedAt': '2000-01-04T00:00:00Z'},
            # Uma chapa não é foto do local.
            {'id': 'pl', 'origin': 'olhaoposto', 'kind': 'plate', 'target': st['id'], 'station': st, 'isMain': False,
             'sizes': {'thumb': {'url': pano + 'up/thumb.jpg'}}, 'publishedAt': '2000-01-05T00:00:00Z'},
            # Externas (vêm pelo OSM) e miniaturas de outro sítio ficam de fora.
            {'id': 'x', 'origin': 'commons', 'target': st['id'], 'station': st,
             'sizes': {'thumb': {'url': 'https://upload.wikimedia.org/x.jpg'}}},
            {'id': 'y', 'origin': 'olhaoposto', 'target': st['id'], 'station': st,
             'sizes': {'thumb': {'url': 'https://example.org/y.jpg'}}},
        ]}

    def test_the_other_olhaoposto_photos_are_copied_with_their_site(self):
        index = self.run_with(feed(), self.all_feed())
        self.assertEqual(sorted(index), ['olhaoposto-photo:o2', 'olhaoposto-photo:s1', 'olhaoposto:EZC-AMD-00051'])
        e = index['olhaoposto-photo:o2']
        self.assertEqual(e['site'], 'EZC-AMD-00051')
        self.assertEqual((e['credit'], e['license'], e['taken']), ('Rui', 'CC BY-SA 4.0', '2026-07-05'))
        self.assertEqual(e['page'], 'https://olhaoposto.ocarroeletrico.com/p/o2')
        self.assertEqual(e['map'], cp.PANORAMAX_OOP + '/viewer?focus=map&pic=u2')
        self.assertTrue(os.path.exists(os.path.join(cp.DIR, os.path.basename(e['src']))))

    def test_photos_json_down_keeps_the_others_it_had(self):
        self.run_with(feed(), self.all_feed())
        index = self.run_with(feed(), OSError('down'))
        self.assertIn('olhaoposto-photo:o2', index)
        self.assertIn('olhaoposto:EZC-AMD-00051', index)


    def loc_feed(self, main_thumb):
        st = {'id': 'EZC-AMD-00051', 'code': 'AMD-00051'}
        pano = cp.PANORAMAX_OOP + '/api/pictures/'
        return {'license': 'CC-BY-SA-4.0', 'photos': [
            {'id': 'lm', 'origin': 'olhaoposto', 'target': 'EST-w9', 'location': 'EST-w9', 'station': st, 'isMain': True,
             'sizes': {'thumb': {'url': main_thumb}}, 'publishedAt': '2000-01-06T00:00:00Z'},
            {'id': 'lo', 'origin': 'olhaoposto', 'target': 'EST-w9', 'location': 'EST-w9', 'station': st, 'isMain': False,
             'sizes': {'thumb': {'url': pano + 'u9/thumb.jpg'}}, 'publishedAt': '2000-01-07T00:00:00Z'}]}

    def test_location_photos_carry_the_location_and_the_main_uses_its_link(self):
        # O photos.json chegou a dar à principal do local o link do posto.
        index = self.run_with(feed(), self.loc_feed(PIC + 'EZC-AMD-00051.thumb.jpg'))
        m, o = index['olhaoposto-photo:lm'], index['olhaoposto-photo:lo']
        self.assertEqual((m['location'], m['main'], m['site']), ('EST-w9', True, 'EZC-AMD-00051'))
        self.assertEqual(m['thumb'], PIC + 'EST-w9.thumb.jpg')
        self.assertEqual(o['location'], 'EST-w9')
        self.assertNotIn('main', o)
        self.assertIn(PIC + 'EST-w9.thumb.jpg', self.calls)

    def test_an_old_entry_from_another_link_is_downloaded_again(self):
        self.run_with(feed(), self.all_feed())
        with open(cp.INDEX) as f:
            index = json.load(f)
        # Uma entrada de antes desta versão: sem `location` nem `thumb`.
        index['olhaoposto-photo:lm'] = {'src': index['olhaoposto-photo:o2']['src'], 'site': 'EZC-AMD-00051',
                                        'published': '2000-01-06T00:00:00Z'}
        with open(cp.INDEX, 'w') as f:
            json.dump(index, f)
        self.calls.clear()
        self.run_with(feed(), self.loc_feed(PIC + 'EST-w9.thumb.jpg'))
        self.assertIn(PIC + 'EST-w9.thumb.jpg', self.calls)
        self.calls.clear()
        self.run_with(feed(), self.loc_feed(PIC + 'EST-w9.thumb.jpg'))
        self.assertEqual(self.calls, [cp.OLHAOPOSTO_API, cp.OLHAOPOSTO_ALL])

class PanoramaxFallbackTest(unittest.TestCase):
    """Um `panoramax=` que a pesquisa federada não conhece procura-se no
    Panoramax do olh'o'posto (fora da federação)."""

    def feature(self, uid, host, semantics=()):
        return {'id': uid, 'assets': {'thumb': {'href': f'{host}/api/pictures/{uid}/thumb.jpg'}},
                'providers': [{'name': 'OlhaOPosto', 'roles': ['producer']}],
                'properties': {'license': 'CC-BY-SA-4.0', 'datetime': '2026-11-20T10:00:00Z',
                               'semantics': list(semantics)}}

    def run_with(self, federated, ours):
        calls = []

        def get(url, tries=3):
            calls.append(url)
            if url.startswith(cp.PANORAMAX_API):
                if isinstance(federated, Exception):
                    raise federated
                return json.dumps({'features': federated}).encode()
            if url.startswith(cp.PANORAMAX_OOP + '/api/search?'):
                return json.dumps({'features': ours}).encode()
            raise AssertionError(url)
        with mock.patch.object(cp, 'get', get), mock.patch('builtins.print'):
            return cp.panoramax(['fed-1', 'oop-1']), calls

    def test_missing_from_the_federation_is_asked_to_our_server(self):
        fed = self.feature('fed-1', 'https://other.example')
        fed['providers'] = [{'name': 'mapcomplete', 'roles': ['producer']}, {'name': 'Rui', 'roles': ['producer']}]
        ours = self.feature('oop-1', cp.PANORAMAX_OOP, [{'key': 'OlhaOPosto|author', 'value': 'Ana'}])
        out, calls = self.run_with([fed], [ours])
        self.assertEqual(out['fed-1']['credit'], 'Rui')
        self.assertEqual(out['oop-1']['credit'], 'Ana')
        self.assertEqual(out['oop-1']['page'], f'{cp.PANORAMAX_OOP}/viewer?focus=map&pic=oop-1')
        self.assertEqual(out['oop-1']['taken'], '2026-11-20')
        # Só o que faltou vai ao nosso servidor.
        self.assertIn('ids=oop-1&', calls[1])
        self.assertEqual(len(calls), 2)

    def test_federation_down_still_asks_our_server(self):
        out, _ = self.run_with(OSError('down'), [self.feature('oop-1', cp.PANORAMAX_OOP)])
        self.assertEqual(list(out), ['oop-1'])
        self.assertEqual(out['oop-1']['credit'], 'OlhaOPosto')

    def test_a_thumb_off_our_server_is_ignored(self):
        out, _ = self.run_with([], [self.feature('oop-1', 'https://elsewhere.example')])
        self.assertEqual(out, {})


if __name__ == '__main__':
    unittest.main()
