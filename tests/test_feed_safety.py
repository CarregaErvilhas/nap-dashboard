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
from feed_safe import TooBig, clip_text, fit_text, gunzip_capped, load_json  # noqa: E402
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


class HttpCappedSafety(unittest.TestCase):
    class _FakeResp:
        def __init__(self, data, length=None):
            self._data = data
            self.length = length

        def read(self, n=-1):
            return self._data if n < 0 else self._data[:n]

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    def test_read_http_capped_accepts_complete_and_rejects_truncated_or_oversized(self):
        import http.client
        from unittest.mock import MagicMock
        from feed_safe import read_http_capped

        self.assertEqual(read_http_capped(self._FakeResp(b'abcd', length=0), 'https://x', 4), b'abcd')
        self.assertEqual(read_http_capped(self._FakeResp(b'abcd', length=None), 'https://x', 4), b'abcd')
        self.assertEqual(read_http_capped(self._FakeResp(b'abcd', length=True), 'https://x', 4), b'abcd')

        mock_resp = MagicMock()
        mock_resp.read.return_value = b'abcd'
        self.assertEqual(read_http_capped(mock_resp, 'https://x', 4), b'abcd')

        with self.assertRaises(http.client.IncompleteRead) as cm:
            read_http_capped(self._FakeResp(b'ab', length=2), 'https://x', 10)
        self.assertEqual(cm.exception.partial, b'ab')
        self.assertEqual(cm.exception.expected, 2)

        # Oversized fails with TooBig/ValueError even when unread bytes remain.
        with self.assertRaises(TooBig):
            read_http_capped(self._FakeResp(b'abcde', length=5), 'https://x', 4)

    def test_archive_history_get_retries_incomplete_then_succeeds_or_fails_without_caching(self):
        import datetime as dt
        import http.client
        from unittest.mock import patch
        import archive_history

        responses = [self._FakeResp(b'PAR', length=1), self._FakeResp(b'PAR1', length=0)]
        with patch.object(archive_history.urllib.request, 'urlopen', side_effect=responses) as mock_open, \
                patch.object(archive_history.time, 'sleep') as mock_sleep:
            self.assertEqual(archive_history._get('https://x/f.parquet', retries=3, max_bytes=10), b'PAR1')
            self.assertEqual(mock_open.call_count, 2)
            mock_sleep.assert_called_once()

        always_short = [self._FakeResp(b'PAR', length=5) for _ in range(3)]
        with patch.object(archive_history.urllib.request, 'urlopen', side_effect=always_short) as mock_open, \
                patch.object(archive_history.time, 'sleep'):
            with self.assertRaises(http.client.IncompleteRead):
                archive_history._get('https://x/f.parquet', retries=3, max_bytes=10)
            self.assertEqual(mock_open.call_count, 3)

        # Oversized fails immediately without retrying.
        with patch.object(archive_history.urllib.request, 'urlopen',
                          return_value=self._FakeResp(b'x' * 11, length=10)) as mock_open, \
                patch.object(archive_history.time, 'sleep') as mock_sleep:
            with self.assertRaises(ValueError):
                archive_history._get('https://x/big.parquet', retries=3, max_bytes=10)
            self.assertEqual(mock_open.call_count, 1)
            mock_sleep.assert_not_called()

        # sync() must not write the truncated file to cache when _get fails with IncompleteRead.
        path = 'v1/country=PT/table=polls/date=2026-11-10/part-00.parquet'
        manifest = json.dumps({'files': [path]}).encode()
        now = dt.datetime(2026, 11, 10, 2, 0, tzinfo=dt.timezone.utc)
        with tempfile.TemporaryDirectory() as cache, \
                patch.object(archive_history.urllib.request, 'urlopen',
                             side_effect=[self._FakeResp(manifest, length=0),
                                          self._FakeResp(b'PAR', length=4),
                                          self._FakeResp(b'PAR', length=4)]), \
                patch.object(archive_history.time, 'sleep'):
            with self.assertRaises(RuntimeError):
                archive_history.sync('https://x', 'PT', cache, dt.date(2026, 11, 10),
                                     now=now, get=lambda u: archive_history._get(u, retries=2))
            self.assertFalse(os.path.exists(os.path.join(cache, path)))
            self.assertFalse(os.path.exists(os.path.join(cache, path + '.part')))

    def test_make_pt_basemap_fetch_rejects_incomplete_and_oversized_without_caching(self):
        import http.client
        from unittest.mock import patch
        import make_pt_basemap

        with tempfile.TemporaryDirectory() as cache, \
                patch.object(make_pt_basemap, 'CACHE', cache), \
                patch.object(make_pt_basemap.time, 'sleep') as mock_sleep:
            target = os.path.join(cache, 'basemap_places.json')
            with patch.object(make_pt_basemap.urllib.request, 'urlopen',
                              side_effect=[self._FakeResp(b'{"el', length=8),
                                           self._FakeResp(b'{"el', length=8)]):
                with self.assertRaises(http.client.IncompleteRead):
                    make_pt_basemap.fetch('places', 'q', retries=2, max_bytes=20)
            self.assertFalse(os.path.exists(target))

            with patch.object(make_pt_basemap.urllib.request, 'urlopen',
                              return_value=self._FakeResp(b'{' + b' ' * 30, length=5)) as mock_open:
                with self.assertRaises(ValueError):
                    make_pt_basemap.fetch('places', 'q', retries=3, max_bytes=10)
                self.assertEqual(mock_open.call_count, 1)
            self.assertFalse(os.path.exists(target))
            # Only the retryable IncompleteRead slept once.
            self.assertEqual(mock_sleep.call_count, 1)

    def test_osm_umap_fetch_rejects_incomplete_and_oversized_without_caching(self):
        import http.client
        from unittest.mock import patch
        try:
            import osm_umap
        except ImportError:
            self.skipTest('needs numpy/pandas')

        with tempfile.TemporaryDirectory() as cache, \
                patch.object(osm_umap, 'CACHE', cache), \
                patch.object(osm_umap.time, 'sleep') as mock_sleep:
            target = os.path.join(cache, 'map.json')
            with patch.object(osm_umap.urllib.request, 'urlopen',
                              side_effect=[self._FakeResp(b'{"el', length=8),
                                           self._FakeResp(b'{"el', length=8)]):
                with self.assertRaises(http.client.IncompleteRead):
                    osm_umap.fetch('https://x/map.json', 'map.json', retries=2, max_bytes=20)
            self.assertFalse(os.path.exists(target))

            # stale_ok falls back on IncompleteRead when a cached file already exists.
            with open(target, 'w', encoding='utf-8') as fh:
                fh.write('{"cached": true}')
            with patch.object(osm_umap.urllib.request, 'urlopen',
                              side_effect=[self._FakeResp(b'{"el', length=8),
                                           self._FakeResp(b'{"el', length=8)]):
                self.assertEqual(
                    osm_umap.fetch('https://x/map.json', 'map.json', stale_ok=True, retries=2, max_bytes=20),
                    {'cached': True},
                )

            with patch.object(osm_umap.urllib.request, 'urlopen',
                              return_value=self._FakeResp(b'{' + b' ' * 30, length=5)) as mock_open:
                with self.assertRaises(ValueError):
                    osm_umap.fetch('https://x/big.json', 'big.json', retries=3, max_bytes=10)
                self.assertEqual(mock_open.call_count, 1)
            self.assertFalse(os.path.exists(os.path.join(cache, 'big.json')))
            self.assertEqual(mock_sleep.call_count, 2)

    def test_osm_umap_rejects_path_traversal_and_skips_bad_datalayer_id(self):
        import contextlib
        import io
        from unittest.mock import patch
        try:
            import osm_umap
        except ImportError:
            self.skipTest('needs numpy/pandas')

        with tempfile.TemporaryDirectory() as root:
            cache = os.path.join(root, 'umap_cache')
            os.makedirs(cache)
            todos = os.path.join(cache, 'todos.json')
            with open(todos, 'w', encoding='utf-8') as fh:
                fh.write('{"privateDropped": true, "elements": []}')
            escape_target = os.path.join(root, 'outside.json')
            symlink = os.path.join(cache, 'link.json')
            os.symlink(escape_target, symlink)

            with patch.object(osm_umap, 'CACHE', cache):
                # Direct fetch rejects traversal, separators, NUL and symlinks leaving CACHE.
                for bad_name in ('../outside.json', '../../todos.json', 'sub/file.json',
                                 'sub\\file.json', '..', '.', '', 'a\x00b.json', 'link.json'):
                    with self.assertRaises(ValueError, msg=bad_name):
                        osm_umap.fetch('https://x/bad.json', bad_name, stale_ok=True)

                # Direct map_settings / datalayer reject non-int/non-UUID ids before any HTTP call.
                with patch.object(osm_umap.urllib.request, 'urlopen') as mock_open:
                    for bad_pk in ('../../todos', '../../../../deep', '123/456', '..\\todos',
                                   '', None, True, ['1'], 'not-a-uuid'):
                        with self.assertRaises(ValueError, msg=repr(bad_pk)):
                            osm_umap.datalayer(osm_umap.CACA_MAP, bad_pk)
                    for bad_mid in ('../1', 'abc', True, None):
                        with self.assertRaises(ValueError, msg=repr(bad_mid)):
                            osm_umap.map_settings(bad_mid)
                    mock_open.assert_not_called()

                # _caca_features skips malicious datalayer ids without overwriting todos.json
                # and still loads valid UUID and integer layers into CACHE.
                valid_uuid = 'ddeacf80-cc0c-4d1a-8739-79e8a28b89fc'
                settings_body = json.dumps({
                    'type': 'FeatureCollection',
                    'properties': {'datalayers': [
                        {'id': '../../todos'},
                        {'id': '../../../../outside'},
                        {'id': valid_uuid},
                        {'id': 42},
                    ]},
                    'features': [],
                }).encode()
                layer_uuid = json.dumps({
                    'type': 'FeatureCollection',
                    'features': [{'id': 'p1', 'geometry': {'type': 'Point', 'coordinates': [-9.1, 38.7]},
                                  'properties': {'name': 'Nada no local'}}],
                }).encode()
                layer_int = json.dumps({
                    'type': 'FeatureCollection',
                    'features': [{'id': 'p2', 'geometry': {'type': 'Point', 'coordinates': [-8.6, 41.1]},
                                  'properties': {'name': 'Obra'}}],
                }).encode()

                urls = []
                def fake_open(req, timeout=120):
                    urls.append(req.full_url)
                    if '/map/' in req.full_url:
                        return self._FakeResp(settings_body, length=0)
                    if valid_uuid in req.full_url:
                        return self._FakeResp(layer_uuid, length=0)
                    if '/42/' in req.full_url:
                        return self._FakeResp(layer_int, length=0)
                    raise AssertionError(f'unexpected URL: {req.full_url}')

                stderr = io.StringIO()
                with patch.object(osm_umap.urllib.request, 'urlopen', side_effect=fake_open), \
                        contextlib.redirect_stderr(stderr):
                    pts = osm_umap._caca_features()

                self.assertEqual([p['id'] for p in pts], ['p1', 'p2'])
                self.assertEqual(len(urls), 3)
                self.assertFalse(os.path.exists(escape_target))
                with open(todos, encoding='utf-8') as fh:
                    self.assertEqual(json.load(fh), {'privateDropped': True, 'elements': []})
                self.assertTrue(os.path.exists(os.path.join(cache, f'datalayer_{osm_umap.CACA_MAP}_{valid_uuid}.json')))
                self.assertTrue(os.path.exists(os.path.join(cache, f'datalayer_{osm_umap.CACA_MAP}_42.json')))
                self.assertIn('camada umap ignorada', stderr.getvalue())


class TextFieldBounds(unittest.TestCase):
    def test_clip_text_keeps_normal_text_and_caps_oversized(self):
        self.assertEqual(clip_text('Posto Central', 200), 'Posto Central')
        self.assertEqual(clip_text('a' * 200, 200), 'a' * 200)
        self.assertEqual(clip_text('a' * 250, 200), 'a' * 200)
        self.assertEqual(clip_text('abc   ' + ' ' * 50, 5), 'abc')
        self.assertIsNone(clip_text(' ' * 50, 10))
        self.assertEqual(clip_text('a\x00b', 10), 'ab')
        self.assertIsNone(clip_text('\x00\x00', 10))
        self.assertIsNone(clip_text('', 10))
        self.assertIsNone(clip_text(None, 10))
        self.assertIsNone(clip_text(float('nan'), 10))

        self.assertEqual(fit_text('Mo-Fr 08:00-20:00', 400), 'Mo-Fr 08:00-20:00')
        self.assertIsNone(fit_text('Mo-Fr 08:00-20:00', 10))
        self.assertEqual(fit_text('a\x00b', 10), 'ab')
        self.assertIsNone(fit_text('', 10))
        self.assertIsNone(fit_text(None, 10))

    def test_nap_etl_bounds_oversized_free_text_and_omits_oversized_schedule(self):
        import contextlib
        import io
        import nap_etl

        big_name = 'N' * 5000
        big_city = 'C' * 5000
        big_addr = 'A' * 5000
        big_desc = 'D' * 5000
        big_op = 'O' * 5000
        big_web = 'https://example.invalid/' + 'w' * 5000
        big_phone = '+351' + '9' * 500
        # Valid 7-day schedule with 5 distinct time ranges per day (~450 chars > 400).
        days = ('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')
        periods = []
        for idx, day in enumerate(days):
            slots = []
            for slot in range(5):
                h0 = 8 + slot * 2
                m0 = idx * 5
                slots.append(
                    f'<com:recurringTimePeriodOfDay>'
                    f'<com:startTimeOfPeriod>{h0:02d}:{m0:02d}:00.000</com:startTimeOfPeriod>'
                    f'<com:endTimeOfPeriod>{h0 + 1:02d}:{m0 + 5:02d}:00.000</com:endTimeOfPeriod>'
                    f'</com:recurringTimePeriodOfDay>'
                )
            periods.append(
                f'<com:validPeriod>{"".join(slots)}'
                f'<com:applicableDay>{day}</com:applicableDay></com:validPeriod>'
            )
        xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<d2:payload xmlns:d2="http://datex2.eu/schema/3/d2Payload"
            xmlns:ei="http://datex2.eu/schema/3/energyInfrastructure"
            xmlns:fac="http://datex2.eu/schema/3/facilities"
            xmlns:loc="http://datex2.eu/schema/3/locationReferencing"
            xmlns:locx="http://datex2.eu/schema/3/locationExtension"
            xmlns:com="http://datex2.eu/schema/3/common">
  <ei:energyInfrastructureTable>
    <ei:energyInfrastructureSite id="S1">
      <fac:externalIdentifier>LSB-00001</fac:externalIdentifier>
      <fac:name><com:values><com:value lang="pt">{big_name}</com:value></com:values></fac:name>
      <fac:locationReference>
        <loc:pointCoordinates><loc:latitude>38.7</loc:latitude><loc:longitude>-9.1</loc:longitude></loc:pointCoordinates>
        <loc:facilityLocation>
          <locx:address>
            <locx:city><com:values><com:value lang="pt">{big_city}</com:value></com:values></locx:city>
            <locx:addressLine>
              <locx:type>street</locx:type>
              <com:values><com:value lang="pt">{big_addr}</com:value></com:values>
            </locx:addressLine>
          </locx:address>
        </loc:facilityLocation>
        <loc:locationDescription><com:values><com:value lang="pt">{big_desc}</com:value></com:values></loc:locationDescription>
      </fac:locationReference>
      <fac:operator>
        <fac:nationalOrganisationNumber>EDPC</fac:nationalOrganisationNumber>
        <fac:name><com:values><com:value lang="pt">{big_op}</com:value></com:values></fac:name>
        <fac:linkToGeneralInformation>{big_web}</fac:linkToGeneralInformation>
        <fac:telephoneNumber>{big_phone}</fac:telephoneNumber>
      </fac:operator>
      <fac:operatingHours>{''.join(periods)}</fac:operatingHours>
    </ei:energyInfrastructureSite>
  </ei:energyInfrastructureTable>
</d2:payload>"""
        with tempfile.NamedTemporaryFile('w', suffix='.xml', encoding='utf-8', delete=False) as fh:
            fh.write(xml)
            path = fh.name
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                sites, _ = nap_etl.parse_static(path)
        finally:
            os.unlink(path)
        self.assertEqual(len(sites), 1)
        row = sites[0]
        self.assertEqual(len(row[2]), 200)   # name
        self.assertEqual(len(row[7]), 200)   # city
        self.assertEqual(len(row[9]), 300)   # addr_line
        self.assertEqual(len(row[14]), 200)  # op_name
        self.assertIsNone(row[15])           # op_web omitted rather than broken
        self.assertIsNone(row[16])           # op_phone omitted rather than broken
        self.assertIsNone(row[21])           # hours omitted rather than truncated mid-rule
        self.assertEqual(len(row[22]), 300)  # loc_desc

    def test_osm_tags_bounds_oversized_text_and_omits_oversized_opening_hours(self):
        from osm_tags import osm_by_code

        dump = {'elements': [{
            'type': 'node', 'id': 1, 'lat': 38.7, 'lon': -9.1,
            'tags': {
                'amenity': 'charging_station',
                'ref': 'LSB-00001',
                'name': 'X' * 5000,
                'operator': 'Y' * 5000,
                'opening_hours': 'Mo-Fr 08:00-20:00; ' * 30,
            },
        }]}
        with tempfile.NamedTemporaryFile('w', suffix='.json', encoding='utf-8', delete=False) as fh:
            json.dump(dump, fh)
            path = fh.name
        try:
            got = osm_by_code({'LSB-00001': {'lat': 38.7, 'lon': -9.1}}, path)
        finally:
            os.unlink(path)
        self.assertEqual(len(got['LSB-00001']['name']), 200)
        self.assertEqual(len(got['LSB-00001']['operator']), 200)
        self.assertNotIn('openingHours', got['LSB-00001'])


if __name__ == '__main__':
    unittest.main()
