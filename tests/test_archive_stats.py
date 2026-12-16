"""Testes das stats do AmpereArchive sobre um arquivo sintético.

Corre com `venv/bin/python -m unittest discover -s tests` (precisa de duckdb;
sem ele os testes que o usam saltam, por isso o pr-checks stdlib não parte).

Cenário (UTC, terça 2026-11-10; Lisboa = UTC, Açores = UTC-1 em novembro):
- retrato estático às 00:00:30: S1 (Lisboa, OpA) com P1 DC 50 kW e P2 AC 22 kW;
  S2 (Açores, OpA) com P1 AC 11 kW. Mais tarde: S1/P3 (150 kW) adicionada às
  05:00:30 e S1/P2 removida às 06:00:30.
- leituras de estado a cada minuto até 00:10 de quarta, sem nenhuma entre
  03:59 e 05:00 (lacuna de 61 min).
- snapshot (ancorado às 00:00:50): S1/P1 outOfOrder, S1/P2 e S2/P1 available.
  O snapshot de quarta confirma o estado reconstruído (não pode criar transições).
"""
import datetime as dt
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

# Sem `pytz`, como no CI: o DuckDB precisa dele para entregar um TIMESTAMPTZ ao
# Python, e o refresh partia com ele em falta. Bloqueá-lo aqui faz o teste falhar
# mesmo numa máquina que o tenha instalado.
sys.modules['pytz'] = None

try:
    import duckdb  # noqa: F401
    HAVE_DUCKDB = True
except ImportError:
    HAVE_DUCKDB = False

import archive_history  # noqa: E402

UTC = dt.timezone.utc
D0 = dt.datetime(2026, 11, 10, tzinfo=UTC)


def T(h, m=0, s=0, day=0):
    return D0 + dt.timedelta(days=day, hours=h, minutes=m, seconds=s)


def site(name, lat, lon, op='OpA'):
    return ('{"name":"%s","operatorName":"%s","operatorId":"OPA","lat":"%s","lon":"%s"}'
            % (name, op, lat, lon))


def point(mode, w):
    return '{"connectors":[{"type":"x","mode":"%s","powerW":"%s"}]}' % (mode, w)


def scenario():
    sv = [  # valid_from, kind, key, op, attrs
        (T(0, 0, 30), 'site', 'S1', 'added', site('Lisboa', 38.7, -9.1)),
        (T(0, 0, 30), 'site', 'S2', 'added', site('Ponta Delgada', 37.74, -25.67)),
        (T(0, 0, 30), 'point', 'S1/P1', 'added', point('mode4DC', '50000.0')),
        (T(0, 0, 30), 'point', 'S1/P2', 'added', point('mode3AC3p', '22000.0')),
        (T(0, 0, 30), 'point', 'S2/P1', 'added', point('mode2AC1p', '11000.0')),
        (T(5, 0, 30), 'point', 'S1/P3', 'added', point('mode4DC', '150000.0')),
        (T(6, 0, 30), 'point', 'S1/P2', 'removed', None),
    ]
    polls = []
    t = T(0, 1)
    while t <= T(0, 10, day=1):
        if not (T(4) <= t < T(5)) and t != T(3, 59, day=0) + dt.timedelta(seconds=30):
            if not (T(3, 59) < t < T(5)):
                polls.append((t, 'status', 200, t - dt.timedelta(seconds=10), None))
        t += dt.timedelta(minutes=1)
    snaps = [(D0.date(), 'S1', 'P1', 'outOfOrder'), (D0.date(), 'S1', 'P2', 'available'),
             (D0.date(), 'S2', 'P1', 'available')]
    ev = [  # ts, site, point, status, prev
        (T(1), 'S1', 'P1', 'available', 'outOfOrder'),     # fecha um episódio censurado
        (T(2), 'S1', 'P1', 'outOfOrder', 'available'),
        (T(2, 30), 'S1', 'P1', 'inoperative', 'outOfOrder'),  # mesmo episódio
        (T(3), 'S1', 'P1', 'available', 'inoperative'),       # fechado: 60 min
        (T(7), 'S1', 'P1', 'outOfOrder', 'available'),        # aberto no fim
        (T(1), 'S1', 'P2', 'charging', 'available'),
        (T(2), 'S1', 'P2', 'available', 'charging'),
        (T(3, 30), 'S1', 'P2', 'outOfOrder', 'available'),
        (T(3, 45), 'S1', 'P2', 'unknown', 'outOfOrder'),      # sai para unknown: não é reparação
        (T(1), 'S2', 'P1', 'charging', 'available'),
        (T(3), 'S2', 'P1', 'available', 'charging'),
    ]
    prev = 'available'
    for i, m in enumerate((0, 10, 20, 30, 40, 50)):  # 6 oscilações com unknown
        st = 'unknown' if i % 2 == 0 else 'available'
        ev.append((T(6, m), 'S2', 'P1', st, prev))
        prev = st
    # Snapshot de quarta = estado reconstruído às 00:00:50.
    d1 = (D0 + dt.timedelta(days=1)).date()
    snaps += [(d1, 'S1', 'P1', 'outOfOrder'), (d1, 'S1', 'P2', 'unknown'), (d1, 'S2', 'P1', 'available')]
    return sv, polls, snaps, ev


def write_archive(root):
    import duckdb
    con = duckdb.connect()
    con.execute("SET TimeZone='UTC'")
    sv, polls, snaps, ev = scenario()
    con.execute("CREATE TABLE static_versions (country VARCHAR, valid_from TIMESTAMPTZ, kind VARCHAR, "
                "key VARCHAR, op VARCHAR, hash VARCHAR, attrs VARCHAR)")
    con.executemany("INSERT INTO static_versions VALUES ('PT', ?, ?, ?, ?, NULL, ?)", sv)
    con.execute("CREATE TABLE polls (country VARCHAR, ts TIMESTAMPTZ, feed VARCHAR, http INTEGER, etag VARCHAR, "
                "publication_time TIMESTAMPTZ, bytes BIGINT, ms INTEGER, points INTEGER, note VARCHAR)")
    con.executemany("INSERT INTO polls VALUES ('PT', ?, ?, ?, NULL, ?, NULL, NULL, NULL, ?)", polls)
    con.execute("CREATE TABLE snapshots (country VARCHAR, date DATE, site_id VARCHAR, point_id VARCHAR, "
                "status VARCHAR, fees VARCHAR)")
    con.executemany("INSERT INTO snapshots VALUES ('PT', ?, ?, ?, ?, '[]')", snaps)
    con.execute("CREATE TABLE status_events (country VARCHAR, ts TIMESTAMPTZ, observed_at TIMESTAMPTZ, "
                "site_id VARCHAR, point_id VARCHAR, status VARCHAR, prev_status VARCHAR)")
    con.executemany("INSERT INTO status_events VALUES ('PT', ?, ?, ?, ?, ?, ?)",
                    [(ts, ts, s, p, st, pv) for ts, s, p, st, pv in ev])
    for t, col in (('static_versions', 'valid_from'), ('polls', 'ts'), ('status_events', 'ts')):
        for (d, h) in con.execute(f"SELECT DISTINCT CAST({col} AS DATE), hour({col}) FROM {t}").fetchall():
            path = os.path.join(root, archive_history.rel_path('PT', t, d, h))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            con.execute(f"COPY (SELECT * FROM {t} WHERE CAST({col} AS DATE) = ? AND hour({col}) = ?) "
                        f"TO '{path}' (FORMAT parquet)", [d, h])
    for (d,) in con.execute("SELECT DISTINCT date FROM snapshots").fetchall():
        path = os.path.join(root, archive_history.rel_path('PT', 'snapshots', d, 0))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        con.execute(f"COPY (SELECT * FROM snapshots WHERE date = ?) TO '{path}' (FORMAT parquet)", [d])


@unittest.skipUnless(HAVE_DUCKDB, 'precisa de duckdb')
class ArchiveStatsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import archive_stats
        cls.st = archive_stats
        cls.tmp = tempfile.TemporaryDirectory()
        write_archive(cls.tmp.name)
        cls.con = archive_stats.connect()
        archive_stats.load_views(cls.con, cls.tmp.name, 'PT')
        cls.cov = archive_stats.build(cls.con)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_window_and_anchor(self):
        c = self.cov
        self.assertEqual(c['start'], '2026-11-10T00:00:50+00:00')   # publication_time da 1.ª leitura
        self.assertEqual(c['end'], '2026-11-11T00:10:00+00:00')     # última leitura boa
        self.assertEqual(c['gaps'], 1)
        self.assertAlmostEqual(c['gap_hours'], 61 / 60, places=2)
        self.assertEqual(c['anchor_mismatch'], 0)
        self.assertEqual(c['regions'], {'mainland': 2, 'azores': 1})

    def test_snapshot_confirming_state_adds_no_transition(self):
        n = self.con.execute("SELECT count(*) FROM spans WHERE site_id = 'S2'").fetchone()[0]
        # baseline + 2 (charging, available) + 6 oscilações; o snapshot de quarta não conta
        self.assertEqual(n, 9)

    def test_reliability_discounts_gap(self):
        r = self.st.reliability(self.con, min_points=1)
        self.assertEqual(len(r), 1)
        s, e, gap = T(0, 0, 50), T(0, 10, day=1), 61 * 60
        total = 3 * ((e - s).total_seconds() - gap)
        down = ((T(1) - s) + (T(3) - T(2)) + (e - T(7)) + (T(3, 45) - T(3, 30))).total_seconds()
        # S1/P2 está unknown durante a lacuna e S1/P1 available: a lacuna só sai do denominador.
        self.assertAlmostEqual(r[0]['pct_down'], round(100 * down / total, 2), places=2)
        self.assertEqual(r[0]['points'], 3)

    def test_gap_inside_down_span_is_not_down_time(self):
        # S1/P2 fica unknown desde 03:45 até ao fim: a lacuna (61 min) sai-lhe do tempo.
        secs = self.con.execute("""SELECT o.secs FROM spans s JOIN spans_obs o USING (id)
                                   WHERE site_id = 'S1' AND point_id = 'P2' AND status = 'unknown'""").fetchone()[0]
        self.assertAlmostEqual(secs, (T(0, 10, day=1) - T(3, 45)).total_seconds() - 61 * 60, places=0)

    def test_repair_episodes(self):
        r = self.st.repair_time(self.con, min_closed=1)
        self.assertEqual(len(r), 1)
        r = r[0]
        self.assertEqual((r['closed'], r['to_charging'], r['to_other'], r['open'], r['censored']),
                         (1, 0, 1, 1, 1))
        self.assertEqual(r['median_min'], 60.0)   # outOfOrder → inoperative → available = um episódio
        self.assertEqual(r['sockets'], 2)

    def test_repair_hides_median_below_minimum(self):
        self.assertIsNone(self.st.repair_time(self.con, min_closed=5)[0]['median_min'])

    def test_occupancy_local_time_and_current(self):
        occ = self.st.occupancy_heatmap(self.con)
        self.assertEqual(set(occ), {'AC', 'DC'})
        ac = occ['AC']
        # Segunda 23:xx só existe para os Açores (UTC 00:00:50–01:00 de terça): S2/P1 disponível.
        self.assertEqual(ac['occ'][0][23], 0.0)
        # Terça 00h local: S2/P1 (Açores, UTC 01–02) a carregar; S1/P2 (Lisboa, UTC 00:00:50–01) livre.
        self.assertAlmostEqual(ac['occ'][1][0], round(100 * 3600 / (3600 + 3550), 1), places=1)
        # Horas UTC 03 e 04 tocam na lacuna: fora, nos dois fusos.
        self.assertIsNone(ac['occ'][1][3])
        self.assertEqual(ac['days'][1][0], 1)

    def test_suspicious(self):
        s = self.st.suspicious(self.con, stale_days=7, flips_per_day=4, min_points=1)
        self.assertFalse(s['stale_ready'])
        op = s['operators'][0]
        self.assertIsNone(op['stale'])
        self.assertEqual(op['unknown_flappers'], 1)
        self.assertEqual(op['frozen_window'], 0)
        # S2/P1: 6 oscilações; S1/P2: a entrada em unknown às 03:45
        self.assertEqual(op['unknown_flips'], 7)

    def test_growth(self):
        g = self.st.growth(self.con)
        self.assertEqual(g['baseline'], '2026-11-10T00:00:30+00:00')
        self.assertEqual(len(g['weeks']), 1)
        w = g['weeks'][0]
        self.assertEqual(w['week'], '2026-11-09')
        self.assertTrue(w['partial'])
        self.assertEqual((w['sites_added'], w['points_added'], w['points_removed']), (0, 1, 1))
        self.assertEqual((w['kw_added'], w['kw_removed']), (150.0, 22.0))   # removida: kW da versão anterior

    def test_compute_flags_not_ready(self):
        import archive_stats
        con = archive_stats.connect()
        archive_stats.load_views(con, self.tmp.name, 'PT')
        res = archive_stats.compute(con)
        self.assertFalse(any(res['ready'].values()))
        self.assertIn('AC', res['occupancy'])


@unittest.skipUnless(HAVE_DUCKDB, 'precisa de duckdb')
class EmptyTableTest(unittest.TestCase):
    def test_missing_table_is_empty_view(self):
        import archive_stats
        with tempfile.TemporaryDirectory() as tmp:
            con = archive_stats.connect()
            archive_stats.load_views(con, tmp, 'PT')
            self.assertIsNone(archive_stats.compute(con))


class SyncTest(unittest.TestCase):
    def test_tolerates_404_and_remembers_closed_hours(self):
        now = dt.datetime(2026, 11, 8, 3, 5, tzinfo=UTC)
        have = {archive_history.rel_path('PT', 'polls', dt.date(2026, 11, 8), 0)}
        asked = []

        def get(url):
            asked.append(url)
            return b'PAR1' if any(url.endswith(p) for p in have) else None

        with tempfile.TemporaryDirectory() as cache:
            new, known, absent = archive_history.sync('https://x', 'PT', cache, dt.date(2026, 11, 8),
                                                      now=now, get=get)
            self.assertEqual((new, known, absent), (1, 0, 11))   # 4 tabelas × 3 horas fechadas
            self.assertTrue(os.path.exists(os.path.join(cache, next(iter(have)))))
            with open(os.path.join(cache, '.missing')) as fh:
                missing = fh.read().split()
            # A hora 02 fechou há 5 min: um 404 ainda pode ser "não publicado ainda".
            self.assertEqual(len(missing), 7)
            self.assertFalse(any('part-02' in m for m in missing))
            asked.clear()
            new, known, absent = archive_history.sync('https://x', 'PT', cache, dt.date(2026, 11, 8),
                                                      now=now, get=get)
            # só as horas 02, que não ficaram como ausentes (mais o pedido do manifest, 404)
            self.assertEqual(len([u for u in asked if u.endswith('.parquet')]), 4)
            self.assertEqual((new, known, absent), (0, 8, 4))

    def test_prunes_days_outside_window_but_keeps_static(self):
        now = dt.datetime(2026, 11, 20, 0, 30, tzinfo=UTC)
        old_poll = archive_history.rel_path('PT', 'polls', dt.date(2026, 11, 8), 0)
        old_static = archive_history.rel_path('PT', 'static_versions', dt.date(2026, 11, 8), 21)
        with tempfile.TemporaryDirectory() as cache:
            for p in (old_poll, old_static):
                os.makedirs(os.path.dirname(os.path.join(cache, p)), exist_ok=True)
                open(os.path.join(cache, p), 'wb').close()
            archive_history.sync('https://x', 'PT', cache, dt.date(2026, 11, 19), now=now,
                                 get=lambda url: None)
            self.assertFalse(os.path.exists(os.path.join(cache, old_poll)))
            self.assertTrue(os.path.exists(os.path.join(cache, old_static)))

    def test_403_is_an_error_not_a_missing_file(self):
        import urllib.error
        now = dt.datetime(2026, 11, 8, 3, 5, tzinfo=UTC)

        def get(url):
            raise urllib.error.HTTPError(url, 403, 'Forbidden', None, None)

        with tempfile.TemporaryDirectory() as cache:
            with self.assertRaises(RuntimeError):
                archive_history.sync('https://x', 'PT', cache, dt.date(2026, 11, 8), now=now, get=get)
            with open(os.path.join(cache, '.missing')) as fh:
                self.assertEqual(fh.read().split(), [])

    def test_manifest_paths_are_extracted_from_any_json(self):
        p = archive_history.rel_path('PT', 'polls', dt.date(2026, 11, 8), 5)
        self.assertEqual(archive_history.PATH_RE.findall('{"x": ["%s"]}' % p)[0][1], 'polls')

    def test_get_sends_internal_header_only_to_internal_https_hosts(self):
        seen = {}
        unredirected = {}

        class Ok:
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def read(self):
                return b'ok'

        def fake(req, timeout):
            seen[req.full_url] = req.get_header('X-oce-internal')
            unredirected[req.full_url] = req.unredirected_hdrs.get('X-oce-internal')
            return Ok()

        real = archive_history.urllib.request.urlopen
        archive_history.urllib.request.urlopen = fake
        self.addCleanup(setattr, archive_history.urllib.request, 'urlopen', real)

        prev = os.environ.get('OCE_INTERNAL_SECRET')
        def restore():
            if prev is None:
                os.environ.pop('OCE_INTERNAL_SECRET', None)
            else:
                os.environ['OCE_INTERNAL_SECRET'] = prev
        self.addCleanup(restore)

        os.environ.pop('OCE_INTERNAL_SECRET', None)
        archive_history._get('https://ohm-age.ocarroeletrico.com/v1/PT/manifest.json')
        self.assertIsNone(seen['https://ohm-age.ocarroeletrico.com/v1/PT/manifest.json'])

        seen.clear()
        unredirected.clear()
        os.environ['OCE_INTERNAL_SECRET'] = 'archive-secret'
        archive_history._get('https://ohm-age.ocarroeletrico.com/v1/PT/manifest.json')
        archive_history._get('https://proximacentauri.ocarroeletrico.com/chargers.json')
        archive_history._get('http://ohm-age.ocarroeletrico.com/v1/PT/manifest.json')
        archive_history._get('https://example.invalid/v1/PT/manifest.json')
        self.assertEqual(seen['https://ohm-age.ocarroeletrico.com/v1/PT/manifest.json'], 'archive-secret')
        self.assertEqual(unredirected['https://ohm-age.ocarroeletrico.com/v1/PT/manifest.json'], 'archive-secret')
        self.assertEqual(seen['https://proximacentauri.ocarroeletrico.com/chargers.json'], 'archive-secret')
        self.assertIsNone(seen['http://ohm-age.ocarroeletrico.com/v1/PT/manifest.json'])
        self.assertIsNone(seen['https://example.invalid/v1/PT/manifest.json'])

    def test_manifest_drives_the_download_backfill_included(self):
        now = dt.datetime(2026, 11, 20, 0, 30, tzinfo=UTC)
        base = 'v1/country=PT/table={}/date={}/part-{}.parquet'
        files = [
            base.format('status_events', '2026-11-01', 'backfill'),   # antes do ARCHIVE_EPOCH
            base.format('snapshots', '2026-11-02', 'ocpi'),
            base.format('polls', '2026-11-10', '07'),
            base.format('status_events', '2026-10-01', 'backfill'),   # fora da janela
            base.format('static_versions', '2026-10-01', 'backfill'), # static_versions: desde o início
            base.format('fee_events', '2026-11-10', '07'),            # tabela que não se usa
            base.format('polls', '2026-11-10', '08'),                 # listado mas 404
            'v1/country=ES/table=polls/date=2026-11-10/part-07.parquet',
        ]
        asked = []

        def get(url):
            asked.append(url)
            if url.endswith('/v1/PT/manifest.json'):
                return json.dumps({'country': 'PT', 'files': files}).encode()
            return None if url.endswith('part-08.parquet') else b'PAR1'

        with tempfile.TemporaryDirectory() as cache:
            new, known, absent = archive_history.sync('https://x', 'PT', cache, dt.date(2026, 10, 25),
                                                      now=now, get=get)
            got = sorted(u[len('https://x/'):] for u in asked if u.endswith('.parquet'))
            self.assertEqual(got, sorted(files[:3] + [files[4], files[6]]))
            self.assertEqual((new, known, absent), (4, 0, 1))
            with open(os.path.join(cache, '.missing')) as fh:
                self.assertEqual(fh.read().split(), [])   # publicado: volta a ser pedido
            asked.clear()
            self.assertEqual(archive_history.sync('https://x', 'PT', cache, dt.date(2026, 10, 25),
                                                  now=now, get=get), (0, 4, 1))
            self.assertEqual([u for u in asked if u.endswith('.parquet')], ['https://x/' + files[6]])

    def test_unreachable_manifest_falls_back_to_guessing(self):
        import urllib.error
        now = dt.datetime(2026, 11, 8, 3, 5, tzinfo=UTC)

        def get(url):
            if url.endswith('manifest.json'):
                raise urllib.error.URLError('down')
            return None

        with tempfile.TemporaryDirectory() as cache:
            self.assertEqual(archive_history.sync('https://x', 'PT', cache, dt.date(2026, 11, 8),
                                                  now=now, get=get), (0, 0, 12))


if __name__ == '__main__':
    unittest.main()


class PanelTest(unittest.TestCase):
    """O painel vai para innerHTML: nomes de operador do feed têm de sair escapados."""

    def stats(self, op):
        row = {'operator': op, 'points': 30}
        return {
            'coverage': {'start': '2026-11-08T21:05:04+00:00', 'end': '2026-11-09T08:59:29+00:00',
                         'observed_hours': 11.9, 'days': 0.5, 'gaps': 0, 'gap_hours': 0.0},
            'needs_days': {'reliability': 7, 'repair': 14, 'occupancy': 14, 'suspicious': 7, 'growth': 28},
            'ready': {'reliability': False, 'repair': False, 'occupancy': False, 'suspicious': False, 'growth': False},
            'reliability': [dict(row, socket_hours=300, pct_down=12.5, pct_unknown=1.0)],
            'repair': [dict(row, sockets=3, closed=6, to_charging=0, to_other=0, open=1, censored=0,
                            median_min=20.0, p75_min=40.0, pct_short=33.3)],
            'occupancy': {},
            'suspicious': {'stale_days': 7, 'stale_ready': False, 'flips_per_day': 4, 'window_days': 0.5,
                           'flips_ready': False,
                           'operators': [dict(row, frozen_window=1, frozen_window_available=0, stale=None,
                                              pct_stale=None, pct_frozen_window=3.3, unknown_flappers=0,
                                              pct_unknown_flappers=0.0, unknown_flips=0)]},
            'growth': {'baseline': '2026-11-08T21:03:44+00:00', 'weeks': []},
        }

    def test_escapes_operator_and_marks_preliminary(self):
        import archive_panel
        for lang in ('pt', 'en'):
            out = archive_panel.render(self.stats('<script>x</script>'), lang)
            self.assertNotIn('<script', out)
            self.assertIn('&lt;script&gt;', out)
            self.assertIn('preliminar' if lang == 'pt' else 'preliminary', out)
            self.assertIn('NAP', out)
        self.assertIn('12,5', archive_panel.render(self.stats('A'), 'pt'))

    def test_empty(self):
        import archive_panel
        self.assertEqual(archive_panel.render(None), '')


@unittest.skipUnless(HAVE_DUCKDB, 'precisa de duckdb')
class SitesAtTest(unittest.TestCase):
    """archive_stats.sites_at: locais vivos há um ano e agora, com as entradas em bloco à parte."""

    def run_sites_at(self, rows, points=(), **kw):
        import archive_stats
        con = archive_stats.connect()
        con.execute("CREATE TABLE static_versions (country VARCHAR, valid_from TIMESTAMPTZ, kind VARCHAR, "
                    "key VARCHAR, op VARCHAR, hash VARCHAR, attrs VARCHAR)")
        con.executemany("INSERT INTO static_versions VALUES ('PT', ?, 'site', ?, ?, NULL, ?)", rows)
        if points:
            con.executemany("INSERT INTO static_versions VALUES ('PT', ?, 'point', ?, ?, NULL, ?)",
                            [(t, k, op, json.dumps({'externalId': e}) if e else None) for t, k, op, e in points])
        return archive_stats.sites_at(con, **kw)

    def test_rekeys_snapshots_and_bulk_entries(self):
        a = lambda op, lat=38.7: json.dumps({'lat': str(lat), 'lon': '-9.1', 'operatorName': op})
        T = lambda d: dt.datetime(2025, 1, 1, tzinfo=dt.timezone.utc) + dt.timedelta(days=d)
        rows = [(T(0), 'A', 'added', a('X')), (T(0), 'B', 'added', a('X')),          # retrato inicial
                (T(200), 'A', 'removed', None), (T(200), 'X-A', 'added', a('X')),    # troca de código
                (T(250), 'X-A', 'added', a('X')), (T(250), 'B', 'added', a('X')),    # re-retrato: não é entrada
                (T(300), 'N', 'added', a('X', 39.0))]                                # posto novo
        rows += [(T(310), 'C%d' % i, 'added', a('Cont')) for i in range(3)]          # operador chega ao NAP
        rows += [(T(100), 'R%d' % i, 'added', a('Y')) for i in range(3)]             # falha do feed:
        rows += [(T(170), 'R%d' % i, 'removed', None) for i in range(3)]             # saem já depois de t0...
        rows += [(T(305), 'R%d' % i, 'added', a('Y')) for i in range(3)]             # ...e voltam: não é bloco
        points = [(T(0), 'A/1', 'added', 'PT*X*E*A*01'), (T(0), 'A/2', 'added', 'PT*X*E*A*02'),
                  (T(0), 'A/dup', 'added', 'PT*X*EA*1'),                                # a A/1 outra vez
                  (T(200), 'X-A/1', 'added', None), (T(200), 'X-A/2', 'added', None), (T(200), 'X-A/3', 'added', None),
                  (T(280), 'X-A/3', 'removed', None)]                                 # X-A: 3, depois 2
        r = self.run_sites_at(rows, points, days=150, bulk_min=3)   # t0 = dia 160
        self.assertEqual(r['bulk'], [{'day': '2025-11-07', 'op': 'Cont', 'n': 3}])
        got = {k: (a0, a1, b) for k, _lat, _lon, a0, a1, b, _p0, _p1 in r['sites']}
        pts = {k: (p0, p1) for k, *_x, p0, p1 in r['sites']}
        self.assertEqual(pts['A'], (2, 0))     # vivo só há um ano
        self.assertEqual(pts['X-A'], (0, 2))   # vivo só agora, com a tomada removida já fora
        self.assertEqual(pts['N'], (0, 0))     # local sem tomadas no arquivo
        self.assertEqual(got['A'], (True, False, False))
        self.assertEqual(got['X-A'], (False, True, False))   # o mesmo posto: um sai, o outro entra
        self.assertEqual(got['B'], (True, True, False))
        self.assertEqual(got['N'], (False, True, False))
        self.assertEqual(got['C0'], (False, True, True))
        self.assertEqual(got['R0'], (True, True, False))
        lat = {k: la for k, la, *_ in r['sites']}
        self.assertEqual(lat['N'], 39.0)

    def test_bulk_arrival_without_operator_stays_one_block(self):
        # Três locais chegam sem operador; o NAP publica-o depois num deles.
        # O que o publicou e os deduzidos pelo EVSE contam no mesmo bloco.
        T = lambda d: dt.datetime(2025, 1, 1, tzinfo=dt.timezone.utc) + dt.timedelta(days=d)
        loc = {'lat': '38.7', 'lon': '-9.1'}
        cont = json.dumps(dict(loc, operatorId='CONT', operatorName='Cont'))
        rows = [(T(0), 'D', 'added', cont), (T(0), 'D2', 'added', cont)]             # dadores
        rows += [(T(310), 'C%d' % i, 'added', json.dumps(loc)) for i in range(3)]
        # publica-o com outro nome: conta no nome do operatorId, como os deduzidos
        rows += [(T(320), 'C0', 'added', json.dumps(dict(loc, operatorId='CONT', operatorName='Cont SA')))]
        points = [(T(0), 'D/1', 'added', 'PT*CNT*E0*1'), (T(0), 'D2/1', 'added', 'PT*CNT*E9*1')]
        points += [(T(310), 'C%d/1' % i, 'added', 'PT*CNT*E%d*1' % (i + 1)) for i in range(3)]
        r = self.run_sites_at(rows, points, days=150, bulk_min=3)
        self.assertEqual(r['bulk'], [{'day': '2025-11-07', 'op': 'Cont', 'n': 3}])

    def test_empty_table(self):
        import archive_stats
        con = archive_stats.connect()
        con.execute("CREATE TABLE static_versions (country VARCHAR, valid_from TIMESTAMPTZ, kind VARCHAR, "
                    "key VARCHAR, op VARCHAR, hash VARCHAR, attrs VARCHAR)")
        self.assertIsNone(archive_stats.sites_at(con))
