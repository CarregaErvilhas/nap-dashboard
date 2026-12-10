"""O operador de um local que o NAP publica sem `<operator>`: uma regra só.

Há operadores que publicam parte dos seus locais sem o elemento `<operator>`:
a Continente tem locais com operador (operatorId CONT, "Modelo Continente
Hipermercados, S.A.") e outros sem nenhum, com o resto do XML igual. O id EVSE
de cada tomada traz o código do operador (PT*CNT*E0001PL0002*1): um local sem
operador herda o dos outros locais com o mesmo código no EVSE, mas só quando
todos esses têm o mesmo operatorId e todas as tomadas do local têm esse código.
Nunca pelo código do local: `CNT-000xx` também é o código MOBI.E de Cantanhede.

A regra (`infer`) corre à entrada de cada fonte, para todos os serviços verem o
mesmo operador:
- `fill_csv`: o NAP, em nap_etl.py. Os CSVs (e daí o modelo da rede, o site, o
  R2, o ohmigo e o olh'o'posto) já levam o operador deduzido, com
  `operator_src` = 'evse' (o publicado é 'nap').
- `fill_archive`: o AmpereArchive (archive_stats.py, explore_years.py), que
  guarda o NAP tal como veio.
- `infer` direto: network_24h.py.
Quem verifica a qualidade do NAP (opc_anomalies.py, o item 4b do errors.md)
olha para `operator_src`: a falha continua a ser do NAP.
"""


def evse_party(evse):
    """O código do operador num id EVSE (PT*CNT*E0001PL0002*1 -> CNT), ou None."""
    parts = str(evse or '').upper().replace(' ', '').split('*')
    if len(parts) < 3 or parts[0] != 'PT' or not parts[1].isalnum():
        return None
    return parts[1]


def infer(sites):
    """`sites`: [(chave, operatorId, nome do operador, [ids EVSE])]. Devolve
    {chave: (operatorId, nome)} para os locais sem operador que a regra resolve;
    o nome é o mais comum entre os locais publicados com esse operatorId."""
    sites = [(k, (oid or '').strip() or None, (name or '').strip() or None, list(evses or []))
             for k, oid, name, evses in sites]
    # Todos os operatorId vistos com cada código, com nome ou sem: um local sem
    # nome com outro id chega para o código ficar ambíguo, e um com nome mas
    # sem id também (fica como None). Um local com tomadas de vários códigos
    # conta para cada um deles.
    seen = {}
    # O nome de cada operatorId conta em todos os seus locais, de qualquer
    # código, para o mesmo operador ter sempre o mesmo nome.
    names = {}
    for _k, oid, name, evses in sites:
        if not oid and not name:
            continue
        for party in {evse_party(e) for e in evses} - {None}:
            seen.setdefault(party, set()).add(oid)
        if oid and name:
            names.setdefault(oid, {})[name] = names.get(oid, {}).get(name, 0) + 1
    out = {}
    for k, oid, name, evses in sites:
        if oid or name:
            continue
        parties = {evse_party(e) for e in evses}
        if len(parties) != 1 or None in parties:
            continue
        ids = seen.get(parties.pop()) or set()
        if len(ids) != 1 or None in ids:
            continue
        op_id = next(iter(ids))
        if names.get(op_id):
            out[k] = (op_id, _top(names[op_id]))
    return out


def _top(counts):
    return max(counts.items(), key=lambda kv: (kv[1], kv[0]))[0]


def canonical_names(sites):
    """{operatorId: nome}: o nome que `infer` dá a cada operatorId (o mais
    comum nos locais publicados com ele), para quem precisa do mesmo nome."""
    names = {}
    for _k, oid, name, _evses in sites:
        oid, name = (oid or '').strip(), (name or '').strip()
        if oid and name:
            names.setdefault(oid, {})[name] = names.get(oid, {}).get(name, 0) + 1
    return {oid: _top(c) for oid, c in names.items()}


def carry_inferred(prev_opcs, prev_sites, inferred, keep_empty=False):
    """O censo anterior (network-census.json: `opcs` {id: {name, sites, points}},
    `sites` {ext: {op, npts}}) com os locais que lá estavam sem operador e agora
    o têm deduzido (`inferred` {ext: (operatorId, nome)}) contados nesse operador.
    Não mudaram de rede: sem isto o operador parece crescer e o "sem operador"
    encolher. A entrada '' sai quando fica vazia, salvo `keep_empty`."""
    out = {k: dict(v) for k, v in (prev_opcs or {}).items()}
    for ext, (oid, name) in inferred.items():
        old = (prev_sites or {}).get(ext)
        if not oid or not old or old.get('op') or '' not in out:
            continue
        n = int(old.get('npts') or 0)
        out[''] = dict(out[''], sites=int(out[''].get('sites') or 0) - 1,
                       points=int(out[''].get('points') or 0) - n)
        o = out.setdefault(oid, {'name': name, 'sites': 0, 'points': 0})
        o['sites'] = int(o.get('sites') or 0) + 1
        o['points'] = int(o.get('points') or 0) + n
    if '' in out and out['']['sites'] <= 0 and not keep_empty:
        del out['']
    return out


def fill_csv(sites, points):
    """As linhas de nap_etl.parse_static (tuplos, pela ordem das colunas dos
    CSVs). Devolve (sites, points, n): cada local ganha `operator_src` no fim
    ('nap', 'evse' ou None) e os deduzidos ficam com o operatorId, o nome, o
    site e o telefone do operador (os mais comuns entre os publicados); as
    tomadas desses locais ficam com o operatorId."""
    SID, OID, NAME, WEB, PHONE = 0, 13, 14, 15, 16
    P_EXT, P_SID, P_OID = 1, 2, 5
    evses = {}
    for p in points:
        evses.setdefault(p[P_SID], []).append(p[P_EXT])
    got = infer((s[SID], s[OID], s[NAME], evses.get(s[SID])) for s in sites)
    # O site e o telefone de cada operatorId, dos locais que o publicam.
    contact = {}
    for s in sites:
        if s[OID]:
            c = contact.setdefault(s[OID], ({}, {}))
            for i, d in ((WEB, c[0]), (PHONE, c[1])):
                if s[i]:
                    d[s[i]] = d.get(s[i], 0) + 1
    top = lambda d: max(d.items(), key=lambda kv: (kv[1], kv[0]))[0] if d else None  # noqa: E731
    out = []
    for s in sites:
        s = list(s)
        if s[SID] in got:
            oid, name = got[s[SID]]
            web, phone = contact.get(oid, ({}, {}))
            s[OID], s[NAME], s[WEB], s[PHONE] = oid, name, top(web), top(phone)
            s.append('evse')
        else:
            s.append('nap' if s[OID] or s[NAME] else None)
        out.append(tuple(s))
    pts = [tuple(p[:P_OID]) + (got[p[P_SID]][0],) + tuple(p[P_OID + 1:]) if p[P_SID] in got and not p[P_OID] else p
           for p in points]
    return out, pts, len(got)


def fill_archive(con, sites_sql, points_sql, table='site_op_evse'):
    """O mesmo para o AmpereArchive: `sites_sql` dá (site_id, a) e `points_sql`
    (site_id, a), com `a` os atributos JSON da última versão. Cria a tabela
    temporária `table` (site_id, operator), com o nome do operador como o
    arquivo o usa (operatorName, senão o operatorId), e `<table>_names`
    (operator_id, operator) com o nome de cada operatorId (canonical_names).
    Devolve quantos."""
    sites = con.execute(f"""
      SELECT site_id, json_extract_string(a, '$.operatorId'), json_extract_string(a, '$.operatorName')
      FROM ({sites_sql})""").fetchall()
    ev = dict(con.execute(f"""
      SELECT site_id, list(json_extract_string(a, '$.externalId')) FROM ({points_sql}) GROUP BY 1""").fetchall())
    rows = [(sid, oid, name, ev.get(sid)) for sid, oid, name in sites]
    got = infer(rows)
    con.execute(f'CREATE OR REPLACE TEMP TABLE {table}_names (operator_id VARCHAR, operator VARCHAR)')
    canon = canonical_names(rows)
    if canon:
        con.executemany(f'INSERT INTO {table}_names VALUES (?, ?)', list(canon.items()))
    con.execute(f'CREATE OR REPLACE TEMP TABLE {table} (site_id VARCHAR, operator VARCHAR)')
    if got:
        con.executemany(f'INSERT INTO {table} VALUES (?, ?)', [(k, name or oid) for k, (oid, name) in got.items()])
    return len(got)
