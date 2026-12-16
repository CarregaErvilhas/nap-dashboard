"""Testes do healthz_check.py, sem rede (o fetch é substituído).

Corre com `python3 -m unittest discover -s tests` (só stdlib).
"""
import datetime as dt
import gzip
import io
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import healthz_check as hc  # noqa: E402

NOW = dt.datetime(2026, 12, 1, 19, 40, tzinfo=dt.timezone.utc)


def polls_keys(first, last):
    """Chaves de manifest da tabela polls para cada hora de `first` a `last`."""
    keys, h = [], first
    while h <= last:
        keys.append(f"v1/country=PT/table=polls/date={h:%Y-%m-%d}/part-{h:%H}.parquet")
        h += dt.timedelta(hours=1)
    return keys


FULL = polls_keys(dt.datetime(2026, 11, 29, 0, tzinfo=dt.timezone.utc),
                  dt.datetime(2026, 12, 1, 18, tzinfo=dt.timezone.utc))


def fake_get(overrides=None):
    status = {'country': 'PT', 'publishedAt': '2026-12-01T19:38:00.000Z', 'points': {}}
    responses = {
        f'{hc.ARCHIVE}/status.json.gz': hc.Fetched(200, gzip.compress(json.dumps(status).encode())),
        f'{hc.ARCHIVE}/manifest.json': hc.Fetched(200, json.dumps({'files': FULL}).encode()),
        hc.OHMIGO: hc.Fetched(200, b'{"ok":true,"status":"ok","problems":[]}'),
        hc.CEME: hc.Fetched(200, b'{"ok":true}'),
        f'{hc.PANORAMAX}/healthz': hc.Fetched(200, b'ok\n'),
        f'{hc.PANORAMAX}/api/configuration': hc.Fetched(200, b'{}'),
        # Como o R2 os serve: os JSON em gzip (Accept-Encoding), o shard sempre.
        f'{hc.PROXIMA}/chargers.json': hc.Fetched(200, gzip.compress(json.dumps(
            {'schema': 2, 'generatedAt': '2026-12-01T14:55:00+00:00', 'sites': []}).encode())),
        f'{hc.PROXIMA}/chargers.published.json': hc.Fetched(200, json.dumps(
            {'at': '2026-12-01T19:35:00Z', 'hash': 'sha256:x'}).encode()),
        f'{hc.PROXIMA}/changes.json': hc.Fetched(200, gzip.compress(json.dumps(
            {'schema': 1, 'from': '2026-11-30T19:00:00Z', 'to': '2026-12-01T19:00:00Z'}).encode())),
        f'{hc.PROXIMA}/data/sites/00.json.gz': hc.Fetched(200, gzip.compress(json.dumps(
            {'v': 1, 'until': '2026-12-01T19:00:00Z', 'sites': {}}).encode())),
    }
    responses.update(overrides or {})
    return lambda url: responses[url]


def failing(results):
    return {name: problems for name, problems in results if problems}


class ArchiveStatus(unittest.TestCase):
    def test_fresh(self):
        self.assertEqual(hc.check_archive_status({'publishedAt': '2026-12-01T19:20:00Z'}, NOW), [])

    def test_stale(self):
        (p,) = hc.check_archive_status({'publishedAt': '2026-12-01T19:00:00Z'}, NOW)
        self.assertIn('40 min ago', p)

    def test_missing_or_naive_time(self):
        self.assertTrue(hc.check_archive_status({'publishedAt': None}, NOW))
        self.assertTrue(hc.check_archive_status({'publishedAt': '2026-12-01T19:30:00'}, NOW))
        self.assertTrue(hc.check_archive_status(None, NOW))


class ArchiveManifest(unittest.TestCase):
    def test_all_hours_present(self):
        self.assertEqual(hc.check_archive_manifest({'files': FULL}, NOW), [])

    def test_last_two_hours_not_required(self):
        # Às 19:40 a hora mais recente exigida é 19:00 - 2 h = 17:00; a das
        # 18:00 ainda pode estar a fechar.
        files = [k for k in FULL if 'date=2026-12-01/part-18' not in k]
        self.assertEqual(hc.check_archive_manifest({'files': files}, NOW), [])
        files = [k for k in files if 'date=2026-12-01/part-17' not in k]
        self.assertEqual(hc.missing_hours(files, NOW), ['2026-12-01T17'])

    def test_one_stuck_hour_while_later_ones_close(self):
        files = [k for k in FULL if 'date=2026-12-01/part-03' not in k]
        (p,) = hc.check_archive_manifest({'files': files}, NOW)
        self.assertIn('1 hour(s)', p)
        self.assertIn('2026-12-01T03:00Z', p)

    def test_hour_across_midnight(self):
        files = [k for k in FULL if 'date=2026-11-30/part-23' not in k]
        self.assertEqual(hc.missing_hours(files, NOW), ['2026-11-30T23'])

    def test_other_tables_do_not_count(self):
        other = [k.replace('table=polls', 'table=status_events') for k in FULL]
        self.assertEqual(len(hc.missing_hours(other, NOW)), hc.MANIFEST_WINDOW_HOURS)

    def test_bad_document(self):
        self.assertTrue(hc.check_archive_manifest({'country': 'PT'}, NOW))


class Ohmigo(unittest.TestCase):
    def test_degraded_lists_problems(self):
        res = hc.Fetched(200, b'{"ok":true,"status":"degraded","problems":["live: last refresh failed"]}')
        self.assertEqual(hc.check_ohmigo(res), ["status 'degraded': live: last refresh failed"])

    def test_problems_are_bounded(self):
        doc = {'status': 'degraded', 'problems': ['x' * 500] * 9}
        (p,) = hc.check_ohmigo(hc.Fetched(200, json.dumps(doc).encode()))
        self.assertEqual(p.count('; '), hc.MAX_PROBLEMS - 1)
        self.assertLess(len(p), hc.MAX_PROBLEMS * (hc.MAX_PROBLEM_LEN + 2) + 20)

    def test_http_error_and_silence(self):
        self.assertEqual(hc.check_ohmigo(hc.Fetched(503, b'')), ['/healthz: HTTP 503'])
        self.assertEqual(hc.check_ohmigo(None), ['/healthz: no answer'])
        self.assertEqual(hc.check_ohmigo(hc.Fetched(200, b'<html>')), ['/healthz: not valid JSON'])


class Run(unittest.TestCase):
    def test_all_ok(self):
        results = hc.run(NOW, fake_get())
        self.assertEqual([n for n, _ in results], ['AmpereArchive', 'ohmigo', 'CEME', 'Panoramax', 'R2 proximacentauri'])
        self.assertEqual(failing(results), {})

    def test_failures_are_per_service(self):
        results = hc.run(NOW, fake_get({
            f'{hc.PANORAMAX}/api/configuration': hc.Fetched(502, b''),
            hc.CEME: None,
        }))
        self.assertEqual(failing(results), {
            'CEME': ['/healthz: no answer'],
            'Panoramax': ['/api/configuration: HTTP 502'],
        })

    def test_archive_not_gzip(self):
        results = hc.run(NOW, fake_get({f'{hc.ARCHIVE}/status.json.gz': hc.Fetched(200, b'{}')}))
        self.assertEqual(failing(results), {'AmpereArchive': ['status.json.gz: not valid JSON']})

    def test_archive_truncated_gzip(self):
        cut = gzip.compress(b'{"publishedAt": "2026-12-01T19:38:00Z"}')[:-6]
        results = hc.run(NOW, fake_get({f'{hc.ARCHIVE}/status.json.gz': hc.Fetched(200, cut)}))
        self.assertEqual(failing(results), {'AmpereArchive': ['status.json.gz: not valid JSON']})

    def test_report_markdown(self):
        text = hc.report([('CEME', []), ('ohmigo', ['/healthz: HTTP 503'])])
        self.assertEqual(text, '- **CEME**: ok\n- **ohmigo**: FAIL: /healthz: HTTP 503\n')


class Proxima(unittest.TestCase):
    def test_fresh_files_pass(self):
        self.assertEqual(failing(hc.run(NOW, fake_get())), {})

    def test_plain_json_also_reads(self):
        plain = hc.Fetched(200, json.dumps({'schema': 1, 'to': '2026-12-01T19:00:00Z'}).encode())
        results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/changes.json': plain}))
        self.assertEqual(failing(results), {})

    def test_stale_model_pointer(self):
        # O generatedAt pode ser velho; o que conta é a última publicação.
        old = hc.Fetched(200, json.dumps({'at': '2026-11-30T21:00:00Z', 'hash': 'x'}).encode())
        results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/chargers.published.json': old}))
        self.assertEqual(failing(results), {'R2 proximacentauri': ['chargers.published.json: at 22 h old']})

    def test_future_model_time_still_fails_without_max_age(self):
        # com ponteiro presente a idade do generatedAt não conta, mas o futuro sim
        res = hc.Fetched(200, json.dumps({'schema': 2, 'generatedAt': '2026-12-01T22:00:00Z'}).encode())
        (p,) = hc.check_fresh(res, 'chargers.json', 'schema', 2, 'generatedAt', None, NOW)
        self.assertIn('in the future', p)

    def test_stale_model_without_a_pointer(self):
        old = hc.Fetched(200, gzip.compress(json.dumps(
            {'schema': 2, 'generatedAt': '2026-11-30T20:49:00Z'}).encode()))
        results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/chargers.json': old,
                                       f'{hc.PROXIMA}/chargers.published.json': hc.Fetched(404, b'')}))
        self.assertEqual(failing(results), {'R2 proximacentauri': ['chargers.json: generatedAt 22 h old']})

    def test_pointer_error_is_reported_not_masked(self):
        results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/chargers.published.json': hc.Fetched(503, b'')}))
        self.assertEqual(failing(results), {'R2 proximacentauri': ['chargers.published.json: HTTP 503']})
        results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/chargers.published.json': None}))
        self.assertEqual(failing(results), {'R2 proximacentauri': ['chargers.published.json: no answer']})

    def test_stale_shard_and_missing_list(self):
        old = hc.Fetched(200, gzip.compress(json.dumps(
            {'v': 1, 'until': '2026-12-01T12:00:00Z', 'sites': {}}).encode()))
        results = hc.run(NOW, fake_get({
            f'{hc.PROXIMA}/data/sites/00.json.gz': old,
            f'{hc.PROXIMA}/changes.json': hc.Fetched(404, b''),
        }))
        self.assertEqual(failing(results), {'R2 proximacentauri': [
            'changes.json: HTTP 404', 'data/sites/00.json.gz: until 7 h old']})

    def test_wrong_schema_and_bad_body(self):
        results = hc.run(NOW, fake_get({
            f'{hc.PROXIMA}/chargers.json': hc.Fetched(200, b'{"schema": 1}'),
            f'{hc.PROXIMA}/changes.json': hc.Fetched(200, b'\x1f\x8bnot gzip'),
            f'{hc.PROXIMA}/data/sites/00.json.gz': None,
        }))
        self.assertEqual(failing(results), {'R2 proximacentauri': [
            'chargers.json: schema is not 2', 'changes.json: not valid JSON',
            'data/sites/00.json.gz: no answer']})

    def test_boolean_schema_is_not_1(self):
        doc = hc.Fetched(200, json.dumps({'schema': True, 'to': '2026-12-01T19:00:00Z'}).encode())
        results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/changes.json': doc}))
        self.assertEqual(failing(results), {'R2 proximacentauri': ['changes.json: schema is not 1']})

    def test_time_in_the_future(self):
        def changes(to):
            return {f'{hc.PROXIMA}/changes.json': hc.Fetched(200, json.dumps({'schema': 1, 'to': to}).encode())}
        # 5 min à frente (relógios ligeiramente desacertados) passa; 2 h não.
        self.assertEqual(failing(hc.run(NOW, fake_get(changes('2026-12-01T19:45:00Z')))), {})
        results = hc.run(NOW, fake_get(changes('2026-12-01T21:40:00Z')))
        self.assertEqual(failing(results), {'R2 proximacentauri': ['changes.json: to 120 min in the future']})

    def test_oversize_bodies_are_not_read_as_json(self):
        big = json.dumps({'schema': 1, 'to': '2026-12-01T19:00:00Z', 'pad': 'x' * hc.MAX_BODY}).encode()
        bomb = gzip.compress(b'{"pad": "' + b' ' * (hc.MAX_JSON + 1) + b'"}')
        self.assertLess(len(bomb), hc.MAX_BODY)
        results = hc.run(NOW, fake_get({
            f'{hc.PROXIMA}/changes.json': hc.Fetched(200, big),
            f'{hc.PROXIMA}/chargers.json': hc.Fetched(200, bomb),
        }))
        self.assertEqual(failing(results), {'R2 proximacentauri': [
            'chargers.json: not valid JSON', 'changes.json: not valid JSON']})

    def test_gzip_members_padding_and_junk(self):
        two = gzip.compress(b'{"schema": 1, ') + gzip.compress(b'"to": "2026-12-01T19:00:00Z"}')
        whole = gzip.compress(b'{"schema": 1, "to": "2026-12-01T19:00:00Z"}')
        for body, ok in ((two, True), (whole + b'\0' * 8, True), (whole + b'junk', False), (whole[:-4], False)):
            results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/changes.json': hc.Fetched(200, body)}))
            self.assertEqual(failing(results), {} if ok else {
                'R2 proximacentauri': ['changes.json: not valid JSON']}, body[-8:])

    def test_deeply_nested_json_is_not_valid(self):
        deep = hc.Fetched(200, b'[' * 200000 + b']' * 200000)
        results = hc.run(NOW, fake_get({f'{hc.PROXIMA}/changes.json': deep}))
        self.assertEqual(failing(results), {'R2 proximacentauri': ['changes.json: not valid JSON']})

    def test_only_r2_asks_for_gzip(self):
        seen = {}

        class Ok:
            status = 200

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def read(self, n=-1):
                return b'{}'

        def fake(req, timeout):
            seen[req.full_url] = req.get_header('Accept-encoding')
            return Ok()

        real = hc.urllib.request.urlopen
        hc.urllib.request.urlopen = fake
        self.addCleanup(setattr, hc.urllib.request, 'urlopen', real)
        hc.fetch(f'{hc.PROXIMA}/chargers.json', attempts=1, wait=0)
        hc.fetch(hc.OHMIGO, attempts=1, wait=0)
        self.assertEqual(seen, {f'{hc.PROXIMA}/chargers.json': 'gzip', hc.OHMIGO: None})

    def test_internal_header_scoped_to_internal_https_hosts(self):
        seen = {}
        unredirected = {}

        class Ok:
            status = 200

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def read(self, n=-1):
                return b'{}'

        def fake(req, timeout):
            seen[req.full_url] = req.get_header('X-oce-internal')
            unredirected[req.full_url] = req.unredirected_hdrs.get('X-oce-internal')
            return Ok()

        real = hc.urllib.request.urlopen
        hc.urllib.request.urlopen = fake
        self.addCleanup(setattr, hc.urllib.request, 'urlopen', real)

        prev = os.environ.get('OCE_INTERNAL_SECRET')
        def restore_env():
            if prev is None:
                os.environ.pop('OCE_INTERNAL_SECRET', None)
            else:
                os.environ['OCE_INTERNAL_SECRET'] = prev
        self.addCleanup(restore_env)

        # Sem env var (ou só espaços): nunca envia o cabeçalho.
        os.environ.pop('OCE_INTERNAL_SECRET', None)
        hc.fetch(f'{hc.PROXIMA}/chargers.json', attempts=1, wait=0)
        self.assertIsNone(seen[f'{hc.PROXIMA}/chargers.json'])

        os.environ['OCE_INTERNAL_SECRET'] = '   '
        hc.fetch(f'{hc.ARCHIVE}/status.json.gz', attempts=1, wait=0)
        self.assertIsNone(seen[f'{hc.ARCHIVE}/status.json.gz'])

        # Com env var: só PROXIMA e ARCHIVE em HTTPS, e nunca em redirects.
        seen.clear()
        unredirected.clear()
        os.environ['OCE_INTERNAL_SECRET'] = 'top-secret-token'
        allowed = [
            f'{hc.PROXIMA}/chargers.json',
            f'{hc.ARCHIVE}/status.json.gz',
            'https://PROXIMACENTAURI.ocarroeletrico.com/changes.json',
        ]
        disallowed = [
            hc.OHMIGO,
            hc.CEME,
            f'{hc.PANORAMAX}/healthz',
            'http://proximacentauri.ocarroeletrico.com/chargers.json',
            'https://proximacentauri.ocarroeletrico.com.evil.example/chargers.json',
            'https://example.invalid/data.json',
        ]
        for url in allowed + disallowed:
            hc.fetch(url, attempts=1, wait=0)
        for url in allowed:
            self.assertEqual(seen[url], 'top-secret-token', url)
            self.assertEqual(unredirected[url], 'top-secret-token', url)
        for url in disallowed:
            self.assertIsNone(seen[url], url)
            self.assertIsNone(unredirected[url], url)


class Fetch(unittest.TestCase):
    def patched(self, fake):
        real = hc.urllib.request.urlopen
        hc.urllib.request.urlopen = fake
        self.addCleanup(setattr, hc.urllib.request, 'urlopen', real)

    def test_cut_response_is_retried(self):
        # Um HTTPResponse a sério: o corpo para antes do Content-Length.
        calls = []

        class Sock:
            def __init__(self, raw):
                self.raw = raw

            def makefile(self, mode):
                return io.BytesIO(self.raw)

        def fake(req, timeout):
            calls.append(1)
            body = b'{"ok": 1}' if len(calls) > 1 else b'{"par'
            r = hc.http.client.HTTPResponse(Sock(b'HTTP/1.1 200 OK\r\nContent-Length: 9\r\n\r\n' + body))
            r.begin()
            return r

        self.patched(fake)
        res = hc.fetch('https://example.invalid/', attempts=3, wait=0)
        self.assertEqual((res.status, res.body, len(calls)), (200, b'{"ok": 1}', 2))

    def test_4xx_is_not_retried(self):
        calls = []

        def fake(req, timeout):
            calls.append(1)
            raise hc.urllib.error.HTTPError(req.full_url, 404, 'Not Found', {}, None)

        self.patched(fake)
        self.assertEqual(hc.fetch('https://example.invalid/', attempts=3, wait=0).status, 404)
        self.assertEqual(len(calls), 1)

    def test_retries_then_gives_up(self):
        calls = []

        def boom(req, timeout):
            calls.append(req.full_url)
            raise hc.urllib.error.URLError('down')

        real = hc.urllib.request.urlopen
        hc.urllib.request.urlopen = boom
        try:
            self.assertIsNone(hc.fetch('https://example.invalid/', attempts=3, wait=0))
        finally:
            hc.urllib.request.urlopen = real
        self.assertEqual(len(calls), 3)


class SchemaInStep(unittest.TestCase):
    def test_healthz_expects_the_model_schema(self):
        # healthz_check can't import ohmigo_dataset (it runs the pipeline): read its constant.
        import re
        src = open(os.path.join(os.path.dirname(__file__), '..', 'scripts', 'ohmigo_dataset.py'), encoding='utf-8').read()
        self.assertEqual(int(re.search(r'^SCHEMA = (\d+)', src, re.M).group(1)), hc.CHARGERS_SCHEMA)
        # And refresh.yml's publish_r2 refuses any other schema before the upload.
        wf = open(os.path.join(os.path.dirname(__file__), '..', '.github', 'workflows', 'refresh.yml'), encoding='utf-8').read()
        self.assertEqual(re.findall(r"d\.get\('schema'\) == (\d+)", wf), [str(hc.CHARGERS_SCHEMA)])

if __name__ == '__main__':
    unittest.main()
