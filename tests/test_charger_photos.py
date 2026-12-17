"""As fotos do olh'o'posto em scripts/charger_photos.py."""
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
        # Miniatura fora do pictures.*: fica de fora.
        {'target': 'X-1', 'station': {'id': 'X-1'}, 'thumb': 'https://example.org/x.jpg', 'publishedAt': published},
        *extra]}


class OlhaOPostoPhotosTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.tmp.name
        self.patches = [mock.patch.object(cp, 'INDEX', os.path.join(d, 'photos.json')),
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
            raise AssertionError(url)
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
        # Only the two olh'o'posto requests: nothing downloaded, nothing else written.
        self.assertEqual(self.calls, [cp.OLHAOPOSTO_API, cp.OLHAOPOSTO_ALL])
        self.assertEqual(os.listdir(self.tmp.name), ['photos.json'])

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

    def test_old_third_party_entries_never_survive_an_outage(self):
        kept = {'src': PIC + 'EZC-AMD-00051.thumb.jpg?v=abc-1', 'credit': 'Ana'}
        with open(cp.INDEX, 'w') as f:
            json.dump({'olhaoposto:EZC-AMD-00051': kept,
                       'olhaoposto:EZC-AMD-00052': {'src': 'photos/aaaaaaaaaaaaaaaa.jpg'},
                       'panoramax:u1': {'src': cp.PANORAMAX_OOP + '/api/pictures/u1/thumb.jpg'},
                       'commons:File:A.jpg': {'src': 'photos/bbbbbbbbbbbbbbbb.jpg'},
                       'mapillary:123456': {'page': 'https://www.mapillary.com/app/?pKey=123456'}}, f)
        index = self.run_with(OSError('down'), OSError('down'))
        self.assertEqual(index, {'olhaoposto:EZC-AMD-00051': kept})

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
            # Externas e miniaturas de outro sítio ficam de fora.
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
        self.assertEqual(cp.kept({**m, 'src': 'https://x/t.jpg'}), {'src': 'https://x/t.jpg', 'credit': 'Ana'})
        m['page'] = 'https://example.org/a\nb'
        self.assertNotIn('page', cp.kept(m))
        m['page'] = 'https://commons.wikimedia.org/wiki/File:A.jpg'
        self.assertEqual(cp.kept(m)['page'], m['page'])


class KeptOop(unittest.TestCase):
    def test_page_and_map_stay_on_the_olhaoposto_hosts(self):
        m = {'src': cp.OOP_THUMBS[0] + 'X.jpg', 'page': 'https://evil.example/x', 'map': 'https://evil.example/m', 'credit': 'Ana'}
        k = cp.kept_oop(m)
        self.assertNotIn('page', k)
        self.assertNotIn('map', k)
        m.update(page=cp.OOP_SITE + 'p/1', map=cp.PANORAMAX_OOP + '/viewer?pic=1')
        self.assertEqual(cp.kept_oop(m)['page'], cp.OOP_SITE + 'p/1')
        self.assertEqual(cp.kept_oop(m)['map'], cp.PANORAMAX_OOP + '/viewer?pic=1')
        self.assertIsNone(cp.kept_oop({'src': 'https://evil.example/t.jpg'}))


class UsableIndex(unittest.TestCase):
    def test_one_bad_entry_is_left_out_alone(self):
        good = {'olhaoposto:A': {'src': PIC + 'A.jpg', 'taken': None},
                'olhaoposto-photo:1': {'site': 'A', 'location': 'EST-1', 'published': '2000-01-02', 'main': True}}
        bad = {'a': None, 'b': ['x'], 'c': {'site': ['A']}, 'd': {'site': 'A', 'location': {'id': 1}},
               'e': {'site': 'A', 'published': 20000102}}
        self.assertEqual(cp.usable_index({**good, **bad}), (good, 5))
        self.assertEqual(cp.usable_index(['x']), ({}, 1))


if __name__ == '__main__':
    unittest.main()

