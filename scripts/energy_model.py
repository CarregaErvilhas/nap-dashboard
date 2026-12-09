"""Energia vendida em cada posto: uma estimativa, não uma medição.

O NAP diz quando cada tomada está a carregar, nunca quantos kWh passaram. A
estimativa trata cada intervalo `charging` de uma tomada (os `spans` de
`archive_stats.py`, sem as lacunas de recolha) como uma sessão e dá-lhe

    kWh = min(duração × potência média, teto por sessão)

com a potência da tomada do modelo da rede (`ohmigo_dataset.py`). Três
variantes de carro médio (VARIANTS) dão o valor central e o intervalo que o
site mostra. O teto por sessão é o que segura as tomadas que o operador deixa
em `charging` dias seguidos: valem uma sessão, não dias de energia.

Duas fases, porque o modelo da rede só existe depois do arquivo:
- `write_sessions` (archive_history.py): as sessões da janela, para Parquet.
- `estimate` + `summarize` (build_dashboard.py): juntam a potência, o regime,
  o operador e o nome de cada posto e fazem os totais da Rede > Energia e o
  campo `en` de cada posto em sites.json.

Uma versão anterior do mesmo modelo (as mesmas sessões e tetos, levados a
outros meses por taxas de kWh por hora a carregar) ficou, na rede MOBI.E,
entre -7 % e +12 % dos totais mensais que a MOBI.E publica, em quatro meses de
2026. Esta dá cerca de 5 % mais do que essa nas mesmas duas semanas: divide
pelos dias com leituras e tira as lacunas de recolha. Fora da MOBI.E (Tesla,
Continente...) não há total publicado para comparar. Dados NAP: uso não
comercial.
"""

# Variantes do carro médio. AC: potência média = min(kW da tomada, ac_kw).
# DC: min(dc_frac × kW da tomada, dc_kw). Teto por sessão em kWh: ac_cap, dc_cap.
VARIANTS = {
    'lo': {'ac_kw': 7.4, 'dc_frac': 0.7, 'dc_kw': 50.0, 'ac_cap': 25.0, 'dc_cap': 30.0},
    'c': {'ac_kw': 7.4, 'dc_frac': 0.8, 'dc_kw': 70.0, 'ac_cap': 30.0, 'dc_cap': 40.0},
    'hi': {'ac_kw': 11.0, 'dc_frac': 0.8, 'dc_kw': 90.0, 'ac_cap': 40.0, 'dc_cap': 50.0},
}
# Classes de potência, pela ordem em que o site as mostra.
CLASSES = ('ac7', 'ac', 'dc', 'dc100')
TOP = 15          # postos na tabela da Rede
TOP_OPS = 8       # operadores nas barras "quem vende"
CONC_STEP = 5     # a curva de concentração, de 5 em 5 % dos postos
TZ = 'Europe/Lisbon'
MIN_DAYS = 7      # menos dias observados e a média seria o retrato de uma semana má


def energy_class(kw, dc):
    """ac7: AC até 7,4 kW; ac: AC acima disso; dc: DC abaixo de 100 kW (também
    os DC pequenos: a energia deles segue a regra DC); dc100."""
    if kw is None or kw != kw or kw <= 0:
        return None
    if not dc:
        return 'ac7' if kw <= 7.4 else 'ac'
    return 'dc' if kw < 100 else 'dc100'


def session_kwh(hours, kw, dc, v):
    """Uma sessão de `hours` horas numa tomada de `kw` kW, na variante `v`."""
    p = min(kw * v['dc_frac'], v['dc_kw']) if dc else min(kw, v['ac_kw'])
    return min(hours * p, v['dc_cap'] if dc else v['ac_cap'])


# ------------------------------------------------------------ fase 1: o arquivo

def write_sessions(con, path):
    """As sessões da janela de `archive_stats.build`, para `path` (Parquet): uma
    linha por troço observado de cada sessão (a sessão menos as lacunas de
    recolha), com a tomada, o início da sessão `t0` (cortado ao início da
    janela; é a chave da sessão na tomada), o troço [a, b[ e se a sessão começou
    dentro da janela (as que vinham de antes contam energia, não sessões).
    A soma dos troços de uma sessão são os segundos de `spans_obs`.
    Devolve o número de sessões."""
    q = "'" + path.replace("'", "''") + "'"
    # Os troços: começam em c0 (se não cair numa lacuna) e no fim de cada
    # lacuna lá dentro; acabam no início de cada lacuna e em c1 (idem). As
    # lacunas não se sobrepõem, por isso o n-ésimo início casa com o n-ésimo fim.
    con.execute(f"""COPY (
      WITH c AS (
        SELECT sp.id, sp.site_id, sp.point_id, greatest(sp.t0, w.s) AS c0, least(sp.t1, w.e) AS c1,
               sp.t0 >= w.s AS new
        FROM spans sp, win w WHERE sp.status = 'charging' AND least(sp.t1, w.e) > greatest(sp.t0, w.s)
      ), st AS (
        SELECT id, c0 AS x FROM c WHERE NOT EXISTS (SELECT 1 FROM gaps g WHERE g.g0 <= c.c0 AND c.c0 < g.g1)
        UNION ALL SELECT c.id, g.g1 FROM c JOIN gaps g ON g.g1 > c.c0 AND g.g1 < c.c1
      ), en AS (
        SELECT id, c1 AS x FROM c WHERE NOT EXISTS (SELECT 1 FROM gaps g WHERE g.g0 < c.c1 AND c.c1 <= g.g1)
        UNION ALL SELECT c.id, g.g0 FROM c JOIN gaps g ON g.g0 > c.c0 AND g.g0 < c.c1
      ), s2 AS (SELECT id, x, row_number() OVER (PARTITION BY id ORDER BY x) AS k FROM st),
      e2 AS (SELECT id, x, row_number() OVER (PARTITION BY id ORDER BY x) AS k FROM en)
      SELECT c.site_id, c.point_id, c.c0 AS t0, s2.x AS a, e2.x AS b, c.new
      FROM c JOIN s2 USING (id) JOIN e2 USING (id, k)
      WHERE e2.x > s2.x
      ORDER BY c.site_id, c.point_id, c.c0, s2.x
    ) TO {q} (FORMAT parquet, COMPRESSION zstd)""")
    return con.execute(f'SELECT count(*) FROM (SELECT DISTINCT site_id, point_id, t0 FROM read_parquet({q}))').fetchone()[0]


# ------------------------------------------------------------ fase 2: o modelo

def estimate(con, sessions_path, points):
    """`points`: [(site_id, point_id, kw, dc)] do modelo da rede. Devolve
    (por local: {site_id: [kWh lo, c, hi, sessões novas, kWh c em DC, todas as sessões]},
     por hora local: {'ac': [24 kWh], 'dc': [24 kWh]} na variante central,
     por classe: {classe: [kWh c, sessões]}), tudo somado na janela."""
    con.execute('CREATE OR REPLACE TEMP TABLE en_pts (site_id VARCHAR, point_id VARCHAR, kw DOUBLE, dc BOOLEAN, cls VARCHAR)')
    con.executemany('INSERT INTO en_pts VALUES (?, ?, ?, ?, ?)',
                    [(s, p, kw, bool(dc), energy_class(kw, dc)) for s, p, kw, dc in points if energy_class(kw, dc)])
    q = "'" + sessions_path.replace("'", "''") + "'"
    kwh = {}
    for name, v in VARIANTS.items():
        p = f"CASE WHEN p.dc THEN least(p.kw * {v['dc_frac']}, {v['dc_kw']}) ELSE least(p.kw, {v['ac_kw']}) END"
        cap = f"CASE WHEN p.dc THEN {v['dc_cap']} ELSE {v['ac_cap']} END"
        kwh[name] = f'least(x.secs / 3600.0 * {p}, {cap})'
    con.execute(f"""CREATE OR REPLACE TEMP TABLE en_sess AS
      SELECT x.site_id, x.point_id, x.t0, x.secs, x.new, p.dc, p.cls,
             {kwh['lo']} AS lo, {kwh['c']} AS c, {kwh['hi']} AS hi,
             CASE WHEN p.dc THEN least(p.kw * {VARIANTS['c']['dc_frac']}, {VARIANTS['c']['dc_kw']})
                  ELSE least(p.kw, {VARIANTS['c']['ac_kw']}) END AS pkw
      FROM (SELECT site_id, point_id, t0, sum(epoch(b - a)) AS secs, bool_or(new) AS new
            FROM read_parquet({q}) WHERE b > a GROUP BY ALL) x
      JOIN en_pts p USING (site_id, point_id)""")
    # As sessões novas contam por dia; a energia conta também as que vinham de
    # antes da janela, por isso o kWh por sessão divide por todas.
    sites = {r[0]: [r[1], r[2], r[3], int(r[4]), r[5], int(r[6])] for r in con.execute("""
      SELECT site_id, sum(lo), sum(c), sum(hi), count(*) FILTER (WHERE new), coalesce(sum(c) FILTER (WHERE dc), 0), count(*)
      FROM en_sess GROUP BY 1""").fetchall()}
    # A energia de cada sessão espalhada pelas horas em que carrega à potência
    # média: c / pkw segundos (nunca mais do que a sessão), a encher os troços
    # observados por ordem, a partir do primeiro. Uma lacuna de recolha a meio
    # fica sem energia: as horas dos troços são as que se viram.
    hours = {'ac': [0.0] * 24, 'dc': [0.0] * 24}
    for dc, hr, e in con.execute(f"""
      WITH pc AS (
        SELECT e.dc, e.pkw, x.a, x.b, least(e.c / e.pkw * 3600, e.secs) AS dur,
               coalesce(sum(epoch(x.b - x.a)) OVER (PARTITION BY x.site_id, x.point_id, x.t0 ORDER BY x.a
                        ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING), 0) AS before
        FROM read_parquet({q}) x JOIN en_sess e USING (site_id, point_id, t0)
        WHERE e.pkw > 0 AND e.c > 0 AND x.b > x.a),
      d AS (
        SELECT dc, pkw, a, a + to_microseconds(CAST(least(dur - before, epoch(b - a)) * 1e6 AS BIGINT)) AS b
        FROM pc WHERE dur > before),
      h AS (
        SELECT d.*, unnest(generate_series(date_trunc('hour', a), date_trunc('hour', b), INTERVAL 1 HOUR)) AS hs FROM d)
      SELECT dc, hour(timezone('{TZ}', hs)) AS hr,
             sum(pkw * epoch(least(b, hs + INTERVAL 1 HOUR) - greatest(a, hs)) / 3600.0)
      FROM h WHERE least(b, hs + INTERVAL 1 HOUR) > greatest(a, hs) GROUP BY ALL""").fetchall():
        hours['dc' if dc else 'ac'][hr] += e
    classes = {r[0]: [r[1], int(r[2])] for r in con.execute(
        'SELECT cls, sum(c), count(*) FILTER (WHERE new) FROM en_sess GROUP BY 1').fetchall()}
    return sites, hours, classes


def _r(x, nd=1):
    return round(x, nd) if nd else int(round(x))


def summarize(site_e, info, days, hours=None, classes=None, sockets=None):
    """Os totais da Rede > Energia e o campo `en` de cada posto.

    site_e: {site_id: [kWh lo, c, hi, sessões novas, kWh c em DC, todas as sessões]}
            na janela (estimate); sem o 6.º valor, todas = as novas.
    info: {site_id: {'ext', 'name', 'op', 'city', 'scope' ('mobie'|'fora'), 'n' tomadas,
          'cls' (a classe, quando todas as tomadas são da mesma; senão None)}}
          para todos os postos do modelo com potência, com ou sem sessões.
    days: dias observados da janela (coverage.days do arquivo).
    sockets: {classe: tomadas} para a média por tomada de cada classe.
    Devolve (stats, per_site) com per_site[site_id] = [kWh/dia c, lo, hi,
    sessões/dia × 10, lugar no país, lugar no seu âmbito, kWh/tomada/dia, classe]."""
    if not days or days <= 0:
        return None, {}
    per_day = lambda x: x / days  # noqa: E731
    rows = []
    for sid, m in info.items():
        e = list(site_e.get(sid) or [0.0, 0.0, 0.0, 0, 0.0])
        if len(e) < 6:
            e.append(e[3])
        rows.append((sid, m, e))
    # Ordem: energia central, depois o id (estável entre corridas).
    rows.sort(key=lambda r: (-r[2][1], r[0]))
    per_site, rank_scope = {}, {}
    rank = 0
    for sid, m, e in rows:
        if e[1] <= 0:
            continue
        rank += 1
        rank_scope[m['scope']] = rank_scope.get(m['scope'], 0) + 1
        # kWh/dia com uma casa: um posto quase parado não pode arredondar para 0.
        per_site[sid] = [_r(per_day(e[1])), _r(per_day(e[0])), _r(per_day(e[2])),
                         _r(per_day(e[3]) * 10, 0), rank, rank_scope[m['scope']],
                         _r(per_day(e[1]) / m['n'], 0) if m.get('n') else None, m.get('cls')]
    scopes = {}
    for scope in ('all', 'mobie', 'fora'):
        sel = [r for r in rows if scope == 'all' or r[1]['scope'] == scope]
        if not sel:
            continue
        tot = [sum(r[2][i] for r in sel) for i in range(6)]
        top = [[m['ext'], m['name'], m['op'], m['city'], _r(per_day(e[1]) * 30 / 1000), _r(per_day(e[0]) * 30 / 1000),
                _r(per_day(e[2]) * 30 / 1000), _r(per_day(e[3]), 0), m['scope']]
               for sid, m, e in sel[:TOP] if e[1] > 0]
        ops = {}
        for sid, m, e in sel:
            ops[m['op']] = ops.get(m['op'], 0.0) + e[1]
        op_rows = sorted(ops.items(), key=lambda kv: (-kv[1], kv[0] or ''))
        # Concentração: % da energia nos x % de postos que mais vendem, com os
        # postos sem sessões incluídos (contam para o número de postos).
        n, cum, curve, acc, k = len(sel), [], [], 0.0, 0
        for r in sel:
            acc += r[2][1]
            cum.append(acc)
        for pct in range(CONC_STEP, 101, CONC_STEP):
            k = max(1, -(-n * pct // 100))
            curve.append(_r(100 * cum[k - 1] / tot[1]) if tot[1] else 0)
        scopes[scope] = {
            'mwh': [_r(per_day(tot[0]) / 1000), _r(per_day(tot[1]) / 1000), _r(per_day(tot[2]) / 1000)],
            'sess': _r(per_day(tot[3]), 0),
            'kwh_sess': _r(tot[1] / tot[5]) if tot[5] else None,
            'dc': _r(100 * tot[4] / tot[1], 0) if tot[1] else None,
            'sites': n,
            'idle': sum(1 for r in sel if r[2][1] <= 0),
            'top': top,
            'ops': [[op, _r(per_day(v) * 30 / 1000, 0), _r(100 * v / tot[1])] for op, v in op_rows[:TOP_OPS]] if tot[1] else [],
            'n_ops': len(ops),
            'conc': curve,
        }
    stats = {'days': _r(days), 'scopes': scopes}
    if hours:
        stats['hours'] = {k: [_r(per_day(x) / 1000, 2) for x in v] for k, v in hours.items()}
    if classes and sockets:
        stats['classes'] = [[c, sockets.get(c, 0), _r(per_day(classes[c][0]) / sockets[c]) if sockets.get(c) else None,
                             _r(per_day(classes[c][1]) / sockets[c], 2) if sockets.get(c) else None]
                            for c in CLASSES if c in classes]
    return stats, per_site


def for_site(model_sites, recs, sessions_path, coverage, con=None):
    """Tudo o que o build_dashboard.py precisa, de uma vez: estima com o modelo
    da rede (`model_sites`, os `sites` de data/ohmigo_chargers.json) e as sessões
    da janela, põe o `en` de cada posto nos `recs` de sites.json (pelo código
    MOBI.E, `ext`) e devolve (stats.json `energy`, sites.json `energy_site`),
    ou (None, None) sem dias suficientes."""
    days = (coverage or {}).get('days') or 0
    if days < MIN_DAYS:
        return None, None
    if con is None:
        import duckdb
        con = duckdb.connect()
    rec_by_ext = {r['ext']: r for r in recs if not r.get('lc')}
    pts, info, sockets = [], {}, {}
    for s in model_sites:
        cls = [(p, energy_class(p.get('kw'), p.get('dc'))) for p in s.get('points') or []]
        cls = [(p, c) for p, c in cls if c]
        if not cls:
            continue
        for p, c in cls:
            pts.append((s['id'], p['id'], p['kw'], bool(p.get('dc'))))
            sockets[c] = sockets.get(c, 0) + 1
        r = rec_by_ext.get(s['code']) or {}
        info[s['id']] = {
            'ext': s['code'], 'name': r.get('name') or s['code'], 'op': r.get('op') or s.get('operator') or '',
            'city': r.get('city') or s.get('city') or '', 'n': len(cls),
            # Âmbito por todas as tomadas, também as sem potência: é o que a ficha
            # do posto (energia.js) usa para dizer de que ranking é o lugar.
            'scope': 'mobie' if any(str(p.get('regime') or '').startswith('mobie') for p in s.get('points') or []) else 'fora',
            'cls': cls[0][1] if len({c for _p, c in cls}) == 1 else None}
    site_e, hours, classes = estimate(con, sessions_path, pts)
    energy, per_site = summarize(site_e, info, days, hours, classes, sockets)
    if not energy:
        return None, None
    energy['start'], energy['end'] = coverage.get('start'), coverage.get('end')
    for sid, v in per_site.items():
        r = rec_by_ext.get(info[sid]['ext'])
        if r is not None:
            r['en'] = v
    # Para o Procurar, ao lado do `en` de cada posto: quantos postos há no
    # ranking de cada âmbito e a média nacional por tomada de cada classe.
    energy_site = {'days': energy['days'],
                   'n': {k: v['sites'] - v['idle'] for k, v in energy['scopes'].items()},
                   'cls': {c[0]: c[2] for c in energy.get('classes', [])}}
    return energy, energy_site
