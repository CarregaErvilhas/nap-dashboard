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

    def test_station_main_photo_is_linked_not_copied(self):
        index = self.run_with(feed())
        self.assertEqual(list(index), ['olhaoposto:EZC-AMD-00051'])
        e = index['olhaoposto:EZC-AMD-00051']
        # The static link on R2, with ?v= from the photo (here the Panoramax id).
        self.assertEqual(e['src'], PIC + 'EZC-AMD-00051.thumb.jpg?v=abc-1')
        self.assertEqual(e['credit'], 'Ana')
        self.assertEqual(e['license'], 'CC BY-SA 4.0')
        self.assertEqual(e['map'], 'https://panoramax.ocarroeletrico.com/viewer?focus=map&pic=abc-1')
        # Nothing downloaded, nothing in the folder.
        self.assertEqual(self.calls, [cp.OLHAOPOSTO_API, cp.OLHAOPOSTO_ALL])
        self.assertEqual(os.listdir(cp.DIR), [])

    def test_photo_id_makes_the_version_and_changes_with_the_photo(self):
        p = feed()['photos'][0]
        index = self.run_with({'license': 'CC-BY-SA-4.0', 'photos': [{**p, 'photoId': 'eddfb41c-d7b2-421d'}]})
        self.assertEqual(index['olhaoposto:EZC-AMD-00051']['src'], PIC + 'EZC-AMD-00051.thumb.jpg?v=eddfb41c')
        index = self.run_with({'license': 'CC-BY-SA-4.0', 'photos': [{**p, 'photoId': '0b1c2d3e-0000'}]})
        self.assertEqual(index['olhaoposto:EZC-AMD-00051']['src'], PIC + 'EZC-AMD-00051.thumb.jpg?v=0b1c2d3e')

    def test_olhaoposto_down_keeps_the_photos_it_had(self):
        self.run_with(feed())
        index = self.run_with(OSError('down'))
        self.assertEqual(index['olhaoposto:EZC-AMD-00051']['src'], PIC + 'EZC-AMD-00051.thumb.jpg?v=abc-1')

    def test_a_photo_no_longer_listed_leaves_the_site(self):
        self.run_with(feed())
        index = self.run_with({'license': 'CC-BY-SA-4.0', 'photos': []})
        self.assertEqual(index, {})

    def test_old_copies_of_our_photos_leave_the_folder(self):
        # An index from before: the station's main photo copied to photos/.
        os.makedirs(cp.DIR, exist_ok=True)
        with open(os.path.join(cp.DIR, 'aaaaaaaaaaaaaaaa.jpg'), 'wb') as f:
            f.write(JPEG)
        with open(cp.INDEX, 'w') as f:
            json.dump({'olhaoposto:EZC-AMD-00051': {'src': 'photos/aaaaaaaaaaaaaaaa.jpg', 'published': '2000-01-02T00:00:00Z'}}, f)
        index = self.run_with(feed())
        self.assertTrue(index['olhaoposto:EZC-AMD-00051']['src'].startswith(PIC))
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

    def test_the_other_olhaoposto_photos_are_linked_with_their_site(self):
        index = self.run_with(feed(), self.all_feed())
        self.assertEqual(sorted(index), ['olhaoposto-photo:o2', 'olhaoposto-photo:s1', 'olhaoposto:EZC-AMD-00051'])
        e = index['olhaoposto-photo:o2']
        self.assertEqual(e['site'], 'EZC-AMD-00051')
        self.assertEqual((e['credit'], e['license'], e['taken']), ('Rui', 'CC BY-SA 4.0', '2026-07-05'))
        self.assertEqual(e['page'], 'https://olhaoposto.ocarroeletrico.com/p/o2')
        self.assertEqual(e['map'], cp.PANORAMAX_OOP + '/viewer?focus=map&pic=u2')
        # The Panoramax thumbnail as it is; a socket's main, its static link with ?v=.
        self.assertEqual(e['src'], cp.PANORAMAX_OOP + '/api/pictures/u2/thumb.jpg')
        self.assertEqual(index['olhaoposto-photo:s1']['src'], PIC + 'PTEZCEAMD000511.thumb.jpg?v=s1')
        self.assertEqual(self.calls, [cp.OLHAOPOSTO_API, cp.OLHAOPOSTO_ALL])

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
        self.assertEqual(m['src'], PIC + 'EST-w9.thumb.jpg?v=lm')
        self.assertEqual(o['location'], 'EST-w9')
        self.assertNotIn('main', o)


class PanoramaxFallbackTest(unittest.TestCase):
    """Fotos `panoramax=` do OSM: pesquisa federada (que já inclui o nosso
    Panoramax) e recurso ao servidor do olh'o'posto se ainda não foi recolhida
    ou se a federação falhar."""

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

    def test_ours_returned_by_federation_uses_our_viewer_and_skips_fallback(self):
        fed = self.feature('fed-1', 'https://other.example')
        fed['providers'] = [{'name': 'mapcomplete', 'roles': ['producer']}, {'name': 'Rui', 'roles': ['producer']}]
        ours = self.feature('oop-1', cp.PANORAMAX_OOP, [{'key': 'OlhaOPosto|author', 'value': 'Ana'}])
        out, calls = self.run_with([fed, ours], [])
        self.assertEqual(out['fed-1']['page'], 'https://api.panoramax.xyz/#focus=pic&pic=fed-1')
        self.assertEqual(out['oop-1']['page'], f'{cp.PANORAMAX_OOP}/viewer?focus=map&pic=oop-1')
        self.assertEqual(out['oop-1']['credit'], 'Ana')
        # A federação já devolveu as duas: não chama o nosso servidor.
        self.assertEqual(len(calls), 1)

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

    def test_ours_found_through_osm_is_linked_not_copied(self):
        ours = self.feature('oop-1', cp.PANORAMAX_OOP)
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.multiple(cp, DUMP=os.path.join(d, 'none.json'), MODEL_PHOTOS=os.path.join(d, 'none.json'),
                                    DIR=os.path.join(d, 'photos'), INDEX=os.path.join(d, 'photos.json')), \
                mock.patch.object(cp, 'refs_in_dump', lambda _: ['panoramax:oop-1']), \
                mock.patch.object(cp, 'olhaoposto', lambda: {}), mock.patch.object(cp, 'olhaoposto_others', lambda: {}), \
                mock.patch.object(cp, 'panoramax', lambda ids: {'oop-1': cp.picture(ours, cp.oop_viewer('oop-1'))}), \
                mock.patch.object(cp, 'get', lambda *a, **k: (_ for _ in ()).throw(AssertionError(a))), \
                mock.patch('builtins.print'):
            cp.main()
            with open(cp.INDEX) as f:
                e = json.load(f)['panoramax:oop-1']
            self.assertEqual(e['src'], f'{cp.PANORAMAX_OOP}/api/pictures/oop-1/thumb.jpg')
            self.assertEqual(e['page'], f'{cp.PANORAMAX_OOP}/viewer?focus=map&pic=oop-1')
            self.assertEqual(os.listdir(cp.DIR), [])

    def test_cached_federated_page_for_our_photo_is_migrated_locally(self):
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.multiple(cp, DUMP=os.path.join(d, 'none.json'), MODEL_PHOTOS=os.path.join(d, 'none.json'),
                                    DIR=os.path.join(d, 'photos'), INDEX=os.path.join(d, 'photos.json')), \
                mock.patch.object(cp, 'refs_in_dump', lambda _: ['panoramax:oop-1']), \
                mock.patch.object(cp, 'olhaoposto', lambda: {}), mock.patch.object(cp, 'olhaoposto_others', lambda: {}), \
                mock.patch.object(cp, 'panoramax', lambda *a, **k: (_ for _ in ()).throw(AssertionError(a))), \
                mock.patch('builtins.print'):
            with open(cp.INDEX, 'w') as f:
                json.dump({'panoramax:oop-1': {
                    'src': f'{cp.PANORAMAX_OOP}/api/pictures/oop-1/thumb.jpg',
                    'page': 'https://api.panoramax.xyz/#focus=pic&pic=oop-1',
                    'credit': 'Ana',
                }}, f)
            cp.main()
            with open(cp.INDEX) as f:
                e = json.load(f)['panoramax:oop-1']
            self.assertEqual(e['page'], f'{cp.PANORAMAX_OOP}/viewer?focus=map&pic=oop-1')
            self.assertEqual(e['credit'], 'Ana')

    def test_a_thumb_off_our_server_is_ignored(self):
        out, _ = self.run_with([], [self.feature('oop-1', 'https://elsewhere.example')])
        self.assertEqual(out, {})

    def test_dedupe_matches_both_our_viewer_and_federated_url(self):
        oop = [{'map': f'{cp.PANORAMAX_OOP}/viewer?focus=map&pic=abc-1'}]
        loc = {f'{cp.PANORAMAX_OOP}/viewer?focus=map&pic=loc-2'}
        osm = [
            {'page': f'{cp.PANORAMAX_OOP}/viewer?focus=map&pic=abc-1'},
            {'page': 'https://api.panoramax.xyz/#focus=pic&pic=ABC-1'},
            {'page': 'https://api.panoramax.xyz/#focus=pic&pic=loc-2'},
            {'page': 'https://api.panoramax.xyz/#focus=pic&pic=other-3'},
            {'page': 'https://commons.wikimedia.org/wiki/File:Charger.jpg'},
        ]
        got = cp.dedupe_osm_photos(oop, osm, loc)
        self.assertEqual([e['page'] for e in got], [
            'https://api.panoramax.xyz/#focus=pic&pic=other-3',
            'https://commons.wikimedia.org/wiki/File:Charger.jpg',
        ])


class SafeFetchTest(unittest.TestCase):
    """Só https público, nos pedidos e nos links que vão para o site."""

    def _dns(self, ip):
        return lambda host, port, **kw: [(cp.socket.AF_INET, cp.socket.SOCK_STREAM, 6, '', (ip, port))]

    def test_get_refuses_non_https_and_private_targets(self):
        bad = (
            'file:///etc/passwd', 'http://169.254.169.254/', 'ftp://x/y.jpg', 'javascript:alert(1)',
            'https://127.0.0.1/a.jpg', 'https://169.254.169.254/latest', 'https://[::1]/a.jpg',
            'https://localhost/a.jpg', 'https://u:p@example.org/a.jpg', 'https://example.org:8443/a.jpg',
            'https://example.org/a.jpg\r\nX-Test: 1', 'https://[fe80::1%25eth0]/a.jpg',
        )
        for url in bad:
            with self.subTest(url=url), self.assertRaises(ValueError):
                cp.get(url)
        with mock.patch.object(cp.socket, 'getaddrinfo', self._dns('10.0.0.1')):
            with self.assertRaises(ValueError):
                cp.get('https://internal.example.org/a.jpg')

    def test_connects_to_pinned_ip_without_second_dns_and_keeps_sni(self):
        sock = mock.MagicMock()
        ctx = mock.MagicMock()
        ctx.wrap_socket.return_value = mock.MagicMock()
        dns_calls = []

        def dns(host, port, **kw):
            dns_calls.append(host)
            return [(cp.socket.AF_INET, cp.socket.SOCK_STREAM, 6, '', ('93.184.216.34', port))]

        with mock.patch.object(cp.socket, 'getaddrinfo', dns), \
                mock.patch.object(cp.socket, 'socket', return_value=sock), \
                mock.patch.object(cp.ssl, 'create_default_context', return_value=ctx):
            _, host, addrs = cp.safe_url('https://example.org/a.jpg')
            conn = cp._PinnedHTTPS(host, addrs, timeout=15)
            conn.connect()
        self.assertEqual(dns_calls, ['example.org'])
        sock.connect.assert_called_once_with(('93.184.216.34', 443))
        ctx.wrap_socket.assert_called_once_with(sock, server_hostname='example.org')

    def test_redirects_validate_each_hop_without_draining_body(self):
        seen = []

        def make_conn(host, addrs, timeout=60):
            conn = mock.MagicMock()

            def request(method, target, headers=None):
                seen.append((host, addrs, target))

            def getresponse():
                r = mock.MagicMock()
                if host == 'example.org':
                    r.status, r.reason, r.headers = 302, 'Found', {'Location': 'https://cdn.example.org/b.jpg'}
                    r.getheader.side_effect = lambda k, d=None: r.headers.get(k, d)
                    r.read.side_effect = AssertionError('redirect body must not be read')
                else:
                    r.status, r.reason, r.headers, r.chunked = 200, 'OK', {}, False
                    r.getheader.side_effect = lambda k, d=None: r.headers.get(k, d)
                    r.read.return_value = JPEG
                return r

            conn.request.side_effect = request
            conn.getresponse.side_effect = getresponse
            return conn

        with mock.patch.object(cp.socket, 'getaddrinfo', self._dns('93.184.216.34')), \
                mock.patch.object(cp, '_PinnedHTTPS', side_effect=make_conn):
            out = cp.get('https://example.org/a.jpg?x=1')
        self.assertEqual(out, JPEG)
        self.assertEqual(seen, [
            ('example.org', [(cp.socket.AF_INET, '93.184.216.34')], '/a.jpg?x=1'),
            ('cdn.example.org', [(cp.socket.AF_INET, '93.184.216.34')], '/b.jpg'),
        ])

    def test_redirects_refuse_unsafe_targets_and_loops(self):
        def redirect_to(loc):
            def make_conn(host, addrs, timeout=60):
                conn = mock.MagicMock()
                r = mock.MagicMock(status=302, reason='Found', headers={'Location': loc})
                r.getheader.side_effect = lambda k, d=None: r.headers.get(k, d)
                conn.getresponse.return_value = r
                return conn
            return make_conn

        with mock.patch.object(cp.socket, 'getaddrinfo', self._dns('93.184.216.34')):
            for bad in ('http://example.org/b.jpg', 'https://10.0.0.1/b.jpg'):
                with self.subTest(bad=bad), mock.patch.object(cp, '_PinnedHTTPS', side_effect=redirect_to(bad)):
                    with self.assertRaises(ValueError):
                        cp.get('https://example.org/a.jpg')
            with mock.patch.object(cp, '_PinnedHTTPS', side_effect=redirect_to('/loop')):
                with self.assertRaises(cp.urllib.error.HTTPError) as ctx:
                    cp.get('https://example.org/a.jpg', tries=1)
                self.assertEqual(ctx.exception.code, 310)

    def test_response_over_limit_raises(self):
        def make_conn(host, addrs, timeout=60):
            conn = mock.MagicMock()
            r = mock.MagicMock(status=200, reason='OK', headers={}, chunked=False)
            r.getheader.side_effect = lambda k, d=None: r.headers.get(k, d)
            r.read.return_value = b'a' * (cp.MAX_RESPONSE + 1)
            conn.getresponse.return_value = r
            return conn

        with mock.patch.object(cp.socket, 'getaddrinfo', self._dns('93.184.216.34')), \
                mock.patch.object(cp, '_PinnedHTTPS', side_effect=make_conn):
            with self.assertRaises(ValueError):
                cp.get('https://example.org/big.jpg')

    def test_url_preserves_semicolon_params(self):
        seen = []

        def make_conn(host, addrs, timeout=60):
            conn = mock.MagicMock()
            conn.request.side_effect = lambda m, target, headers=None: seen.append(target)
            r = mock.MagicMock(status=200, reason='OK', headers={}, chunked=False)
            r.getheader.side_effect = lambda k, d=None: r.headers.get(k, d)
            r.read.return_value = JPEG
            conn.getresponse.return_value = r
            return conn

        with mock.patch.object(cp.socket, 'getaddrinfo', self._dns('93.184.216.34')), \
                mock.patch.object(cp, '_PinnedHTTPS', side_effect=make_conn):
            self.assertEqual(cp.get('https://example.org/a;b=1/photo.jpg?v=1'), JPEG)
        self.assertEqual(seen, ['/a;b=1/photo.jpg?v=1'])

    def test_truncated_fixed_length_response_raises(self):
        def make_conn(host, addrs, timeout=60):
            conn = mock.MagicMock()
            r = mock.MagicMock(status=200, reason='OK', headers={'Content-Length': '1000'}, chunked=False)
            r.getheader.side_effect = lambda k, d=None: r.headers.get(k, d)
            r.read.return_value = JPEG
            conn.getresponse.return_value = r
            return conn

        with mock.patch.object(cp.socket, 'getaddrinfo', self._dns('93.184.216.34')), \
                mock.patch.object(cp, '_PinnedHTTPS', side_effect=make_conn):
            with self.assertRaises(cp.http.client.IncompleteRead):
                cp.get('https://example.org/partial.jpg')

    def test_complete_fixed_length_and_chunked_responses_succeed(self):
        def make_resp(headers, chunked, body=JPEG, forbid_read=False):
            def make_conn(host, addrs, timeout=60):
                conn = mock.MagicMock()
                r = mock.MagicMock(status=200, reason='OK', headers=headers, chunked=chunked)
                r.getheader.side_effect = lambda k, d=None: r.headers.get(k, d)
                if forbid_read:
                    r.read.side_effect = AssertionError('read must not be called')
                else:
                    r.read.return_value = body
                conn.getresponse.return_value = r
                return conn
            return make_conn

        with mock.patch.object(cp.socket, 'getaddrinfo', self._dns('93.184.216.34')):
            with mock.patch.object(cp, '_PinnedHTTPS', side_effect=make_resp({'Content-Length': str(len(JPEG))}, False)):
                self.assertEqual(cp.get('https://example.org/ok.jpg'), JPEG)
            with mock.patch.object(cp, '_PinnedHTTPS', side_effect=make_resp({}, True)):
                self.assertEqual(cp.get('https://example.org/chunked.jpg'), JPEG)
            with mock.patch.object(cp, '_PinnedHTTPS', side_effect=make_resp({'Content-Length': str(cp.MAX_RESPONSE + 1)}, False, forbid_read=True)):
                with self.assertRaises(ValueError):
                    cp.get('https://example.org/toobig.jpg')

    def test_kept_drops_unsafe_links(self):
        m = {'thumb': 'https://x/t.jpg', 'credit': 'Ana', 'page': 'javascript:alert(1)', 'map': 'http://x/m', 'license': None}
        self.assertEqual(cp.kept(m, 'photos/a.jpg'), {'src': 'photos/a.jpg', 'credit': 'Ana', 'thumb': 'https://x/t.jpg'})
        m['page'] = 'https://example.org/a\nb'
        self.assertNotIn('page', cp.kept(m))
        m['page'] = 'https://commons.wikimedia.org/wiki/File:A.jpg'
        self.assertEqual(cp.kept(m)['page'], m['page'])


if __name__ == '__main__':
    unittest.main()
