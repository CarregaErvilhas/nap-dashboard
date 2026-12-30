"""Novidades semanais da rede (diff determinístico entre snapshots).

Compara os CSVs atuais (`data/nap_static_sites.csv`, `data/nap_static_points.csv`,
`data/nap_dynamic_status.csv`) com o censo da semana anterior
(`network-census.json` no `HEAD` do git; em falta = baseline silenciosa) e
escreve:

- `novidades.md` — manchetes da semana (estreias, saídas, movimentos de OPCs,
  recordes de potência, curiosidades), uma bala por categoria;
- `network-census.json` — estado atual (por local, por OPC, recordes), que o
  próximo run usa como "semana anterior".

O `scripts/build_dashboard.py` embute as balas no painel "Novidades da
semana" (acima da Visão geral). Só stdlib.

Uso (da raiz do repo, depois do ETL): python3 scripts/network_news.py
Opção `--prev <path>`: censo anterior alternativo (para testes).
"""
import csv
import datetime
import html as html_esc
import json
import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_operator  # noqa: E402

SITES = 'data/nap_static_sites.csv'
POINTS = 'data/nap_static_points.csv'
STATUS = 'data/nap_dynamic_status.csv'
PRIVATE = 'data/private_sites.json'
CENSUS = 'network-census.json'
NEWS = 'novidades.md'

OPERATIONAL = {'available', 'charging'}
# Mesmos limiares da secção de rotatividade do agente (/target de ruído).
OPC_MIN_PTS = 20
OPC_MIN_FRAC = 0.20
EXAMPLES = 10


def num(s):
    try:
        v = float(s)
    except (TypeError, ValueError):
        return None
    return v if v == v else None


def pt_int(n):
    return f'{int(n):,}'.replace(',', '.')


def _pl(n, sg, pl):
    return sg if n == 1 else pl


def pt_pct(a, b):
    return f'{(100 * a / b):.1f}'.replace('.', ',') if b else '—'


def pt_kw(w):
    kw = w / 1000
    return f'{int(kw)}' if abs(kw - round(kw)) < 0.0005 else f'{kw:.1f}'.replace('.', ',')


def load_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def site_status(statuses):
    if not statuses:
        return 'unknown'
    return Counter(statuses).most_common(1)[0][0]


_MD_SPECIAL = r'\\`*_\[\]<>|'
_MD_RE = re.compile(rf'([{_MD_SPECIAL}])')
_MD_UNESC_RE = re.compile(rf'\\([{_MD_SPECIAL}])')
_MD_INLINE_RE = re.compile(rf'\\([{_MD_SPECIAL}])|`([^`]+)`|\*\*((?:\\.|(?!\*\*).)+?)\*\*')


def _clean_line(s):
    return ' '.join(re.sub(r'[\x00-\x1f\x7f]', ' ', str(s or '')).split())


def _md_esc(s):
    return _MD_RE.sub(r'\\\1', _clean_line(s))


def _code_esc(s):
    return _clean_line(s).replace('`', '')


def md_inline(s):
    """Render simple inline Markdown (**bold**, `code`, backslash escapes) to safe HTML."""
    text = str(s or '')
    out = []
    pos = 0
    for m in _MD_INLINE_RE.finditer(text):
        out.append(html_esc.escape(text[pos:m.start()]))
        if m.group(1) is not None:
            out.append(html_esc.escape(m.group(1)))
        elif m.group(2) is not None:
            out.append(f'<code>{html_esc.escape(m.group(2))}</code>')
        else:
            inner = html_esc.escape(_MD_UNESC_RE.sub(r'\1', m.group(3)))
            out.append(f'<b>{inner}</b>')
        pos = m.end()
    out.append(html_esc.escape(text[pos:]))
    return ''.join(out)


def _write_atomic(path, text):
    tmp = f'{path}.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(text)
    os.replace(tmp, path)


def private_codes(path=PRIVATE):
    if not os.path.exists(path):
        return set()
    with open(path, encoding='utf-8') as f:
        return {s['code'] for s in json.load(f)['sites']}


def drop_codes(sites, opcs, totals, codes):
    """Takes the private sites (drop_private.py) out of last week's census too: they
    did not leave the network, so they are no news."""
    for code in codes & set(sites):
        d = sites.pop(code)
        n = d.get('npts') or 0
        for box, k in ((totals, 'sites'), (opcs.get(d.get('op')), 'sites')):
            if box and box.get(k):
                box[k] -= 1
        for box in (totals, opcs.get(d.get('op'))):
            if box and box.get('points'):
                box['points'] -= n
        if (opcs.get(d.get('op')) or {}).get('sites') == 0:
            del opcs[d['op']]


def main():
    prev_path = None
    if '--prev' in sys.argv:
        prev_path = sys.argv[sys.argv.index('--prev') + 1]
    try:
        sites = load_csv(SITES)
        points = load_csv(POINTS)
    except FileNotFoundError as e:
        print(f'MISSING INPUT: {e}\nRun fetch_data.sh + nap_etl.py first.',
              file=sys.stderr)
        return 2
    if not sites or not points:
        print('MISSING INPUT: CSVs vazios; correr o ETL primeiro.',
              file=sys.stderr)
        return 2
    st_rows = load_csv(STATUS)
    # point ids are only unique within a site: key by (site_id, point_id)
    st_map = {}
    for r in st_rows:
        k = ((r.get('site_id') or '').strip(), (r.get('point_id') or '').strip())
        if k[1] and k not in st_map:
            st_map[k] = (r.get('status') or '').strip() or 'unknown'

    # ---- estado atual ----
    per_point_max = {}
    for p in points:
        pid = (p.get('point_id') or '').strip()
        w = num(p.get('max_power_w'))
        if not pid or w is None:
            continue
        k = ((p.get('site_id') or '').strip(), pid)
        if k not in per_point_max:
            per_point_max[k] = {'w': w, 'site': (p.get('site_external_id') or '').strip()}
        else:
            per_point_max[k]['w'] = max(per_point_max[k]['w'], w)

    cur_sites = {}
    for s in sites:
        ext = (s.get('external_id') or '').strip()
        if not ext or ext in cur_sites:
            continue
        cur_sites[ext] = {
            'op': (s.get('operator_id') or '').strip(),
            'opname': (s.get('operator_name') or '').strip(),
            'city': (s.get('city') or '').strip(),
        }
        if (s.get('operator_src') or '').strip() == 'evse':
            cur_sites[ext]['src'] = 'evse'   # operador deduzido pelo EVSE (site_operator.py)
    site_pts = {}
    for k, d in per_point_max.items():
        site_pts.setdefault(d['site'], []).append(k)
    for ext, d in cur_sites.items():
        pids = site_pts.get(ext, [])
        d['npts'] = len(pids)
        d['kw'] = round(max((per_point_max[p]['w'] for p in pids), default=0) / 1000, 3)
        d['hub_kw'] = round(sum(per_point_max[p]['w'] for p in pids) / 1000, 3)
        d['status'] = site_status([st_map.get(p, 'unknown') for p in pids])

    cur_opcs = {}
    for ext, d in cur_sites.items():
        o = cur_opcs.setdefault(d['op'], {'name': d['opname'], 'sites': 0, 'points': 0})
        o['sites'] += 1
        o['points'] += d['npts']
        if not o['name'] and d['opname']:
            o['name'] = d['opname']

    max_conn = max(per_point_max.items(), key=lambda kv: kv[1]['w'])
    hub_top = max(cur_sites.items(), key=lambda kv: kv[1]['hub_kw'])
    npts_top = max(cur_sites.items(), key=lambda kv: kv[1]['npts'])
    cur_records = {
        'max_connector_kw': {'kw': round(max_conn[1]['w'] / 1000, 3),
                             'point_id': max_conn[0][1], 'site': max_conn[1]['site']},
        'max_hub_kw': {'kw': hub_top[1]['hub_kw'], 'site': hub_top[0]},
        'max_site_points': {'n': npts_top[1]['npts'], 'site': npts_top[0]},
    }

    # ---- semana anterior ----
    prev = None
    if prev_path and os.path.exists(prev_path):
        with open(prev_path, encoding='utf-8') as f:
            prev = json.load(f)
    else:
        try:
            raw = subprocess.run(['git', 'show', f'HEAD:{CENSUS}'],
                                 capture_output=True, text=True, check=True).stdout
            prev = json.loads(raw)
        except (subprocess.CalledProcessError, FileNotFoundError, ValueError):
            prev = None

    day = datetime.datetime.now(datetime.timezone.utc).strftime('%F')
    now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    census = {
        'snapshot_date': day,
        'generated_utc': now_utc,
        'totals': {'sites': len(cur_sites),
                   'points': len(per_point_max),
                   'connector_rows': len(points)},
        'opcs': cur_opcs,
        'records': cur_records,
        'sites': cur_sites,
    }
    if prev is None:
        for k in census['records']:
            census['records'][k]['since'] = day
        _write_atomic(CENSUS, json.dumps(census, ensure_ascii=False, indent=1))
        _write_atomic(
            NEWS,
            f'# Novidades da rede ({day})\n\n'
            f'- **Baseline:** primeiro censo da rede '
            f'({pt_int(len(cur_sites))} {_pl(len(cur_sites), "local", "locais")}, '
            f'{pt_int(len(per_point_max))} {_pl(len(per_point_max), "ponto", "pontos")}). '
            f'A partir da próxima semana há diffs.\n')
        print(f'baseline escrita: {CENSUS} ({len(cur_sites)} locais)')
        return 0
    # Um recorde de um posto privado passa a ser o de agora, sem ser notícia.
    private = private_codes()
    for k, old in (prev.get('records') or {}).items():
        if old.get('site') in private and k in census['records']:
            prev['records'][k] = {**census['records'][k], 'since': day}
    # Preserva a data de cada recorde; só atualiza o que for batido.
    for k, v in census['records'].items():
        old = (prev.get('records') or {}).get(k, {})
        v['since'] = old.get('since', day)

    p_sites = prev.get('sites', {})
    p_opcs = prev.get('opcs', {})
    p_tot = prev.get('totals', {})
    drop_codes(p_sites, p_opcs, p_tot, private)
    prev_day = prev.get('snapshot_date', '?')

    entered = sorted(e for e, d in cur_sites.items()
                     if d['status'] in OPERATIONAL
                     and (e not in p_sites or p_sites[e].get('status') not in OPERATIONAL))
    exited = sorted(e for e, d in p_sites.items()
                    if e not in cur_sites or cur_sites[e]['status'] == 'removed')
    # Reativados: subconjunto das estreias que já existiam.
    reactivated = sorted(e for e in entered if e in p_sites)
    fresh = sorted(e for e in entered if e not in p_sites)

    # Locais que a semana passada não tinham operador e agora o têm deduzido
    # pelo EVSE (site_operator.py) não mudaram de rede: contam no operador
    # também na semana anterior, para não parecer que ele cresceu.
    p_opcs = site_operator.carry_inferred(
        p_opcs, p_sites, {e: (d['op'], d['opname']) for e, d in cur_sites.items() if d.get('src') == 'evse'},
        keep_empty='' in cur_opcs)

    opc_events = []
    for oid in sorted(set(cur_opcs) | set(p_opcs)):
        now, old = cur_opcs.get(oid), p_opcs.get(oid)
        nm = _md_esc((now or old).get('name') or oid)
        oid_c = _code_esc(oid)
        if old is None:
            opc_events.append(f'{nm} (`{oid_c}`) entrou na rede '
                          f'({pt_int(now["sites"])} {_pl(now["sites"], "local", "locais")})')
        elif now is None:
            opc_events.append(f'{nm} (`{oid_c}`) saiu da rede')
        else:
            dpts = now['points'] - old['points']
            base = old['points']
            if abs(dpts) >= OPC_MIN_PTS and base and abs(dpts) / base >= OPC_MIN_FRAC:
                sign = '+' if dpts > 0 else ''
                opc_events.append(f'{nm} (`{oid_c}`): {pt_int(old["points"])}→{pt_int(now["points"])} pontos ({sign}{dpts})')

    rec_news = []
    for k, v in census['records'].items():
        old = (prev.get('records') or {}).get(k, {})
        if k == 'max_site_points':
            if v['n'] > (old.get('n') or 0):
                rec_news.append((k, v, old))
        elif v['kw'] > (old.get('kw') or 0):
            rec_news.append((k, v, old))
    for k, v, old in rec_news:
        v['since'] = day

    def ex(exts):
        bits = []
        for e in exts[:EXAMPLES]:
            d = cur_sites.get(e, p_sites.get(e, {}))
            bits.append(
                f"`{_code_esc(e)}` · {_md_esc(d.get('city') or '?')} · "
                f"{_md_esc(d.get('op') or '?')} · {pt_kw(d.get('kw', 0) * 1000)} kW"
            )
        s = '; '.join(bits)
        if len(exts) > EXAMPLES:
            s += f' (+{len(exts) - EXAMPLES} restantes)'
        return s

    bullets = []
    if fresh:
        b = (f'- **Estreias:** {pt_int(len(fresh))} {_pl(len(fresh), "novo local", "novos locais")} em funcionamento ({ex(fresh)}).')
        if reactivated:
            b += f' {pt_int(len(reactivated))} {_pl(len(reactivated), "reativado", "reativados")} ({ex(reactivated)}).'
        bullets.append(b)
    elif reactivated:
        bullets.append(f'- **Estreias:** {pt_int(len(reactivated))} {_pl(len(reactivated), "local reativado", "locais reativados")} ({ex(reactivated)}).')
    if exited:
        bullets.append(f'- **Saídas:** {pt_int(len(exited))} {_pl(len(exited), "local saiu", "locais saíram")} da rede ou {_pl(len(exited), "foi desligado", "foram desligados")} ({ex(exited)}).')
    if opc_events:
        bullets.append('- **OPCs:** ' + '; '.join(opc_events) + '.')
    for k, v, old in rec_news:
        if k == 'max_connector_kw':
            bullets.append(f'- **Recorde:** nova tomada mais potente: `{_code_esc(v["point_id"])}` (`{_code_esc(v["site"])}`) com {pt_kw(v["kw"] * 1000)} kW (antes {pt_kw(old.get("kw", 0) * 1000)} kW).')
        elif k == 'max_hub_kw':
            bullets.append(f'- **Recorde:** novo posto mais potente: `{_code_esc(v["site"])}` com {pt_kw(v["kw"] * 1000)} kW no total (antes {pt_kw(old.get("kw", 0) * 1000)} kW).')
        else:
            bullets.append(f'- **Recorde:** novo máximo de tomadas por local: `{_code_esc(v["site"])}` com {v["n"]} {_pl(v["n"], "ponto", "pontos")} (antes {old.get("n", 0)}).')
    if fresh:
        big = max(fresh, key=lambda e: cur_sites[e]['hub_kw'])
        d = cur_sites[big]
        bullets.append(f'- **Maior estreia:** `{_code_esc(big)}` ({_md_esc(d["city"] or "?")}, {_md_esc(d["op"] or "?")}) com {d["npts"]} {_pl(d["npts"], "ponto", "pontos")} e {pt_kw(d["hub_kw"] * 1000)} kW no total.')
        cities = Counter(cur_sites[e]['city'] or '?' for e in fresh).most_common(1)[0]
        bullets.append(f'- **Cidade em alta:** {_md_esc(cities[0])} com {pt_int(cities[1])} {_pl(cities[1], "estreia", "estreias")}.')
    ds, dp = len(cur_sites) - p_tot.get('sites', 0), len(per_point_max) - p_tot.get('points', 0)
    if ds or dp:
        bullets.append(f'- **Balanço:** {"+" if ds >= 0 else ""}{pt_int(ds)} {_pl(abs(ds), "local", "locais")} ({pt_pct(ds, p_tot.get("sites", 0))}%), '
                       f'{"+" if dp >= 0 else ""}{pt_int(dp)} {_pl(abs(dp), "ponto", "pontos")} face à semana anterior.')
    if not bullets:
        bullets.append('- **Semana calma:** sem estreias, saídas, movimentos de OPCs ou recordes.')

    _write_atomic(NEWS, f'# Novidades da rede ({prev_day} → {day})\n\n' + '\n'.join(bullets) + '\n')
    _write_atomic(CENSUS, json.dumps(census, ensure_ascii=False, indent=1))
    print(f'wrote {NEWS}: {len(bullets)} pontos '
          f'({len(entered)} estreias, {len(exited)} saídas, {len(rec_news)} recordes)')
    print(f'wrote {CENSUS}: {len(cur_sites)} locais, {len(cur_opcs)} OPCs')
    return 0


if __name__ == '__main__':
    sys.exit(main())
