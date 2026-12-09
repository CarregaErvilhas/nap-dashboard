"""O operador de um local que o NAP publica sem `<operator>`.

Há operadores que publicam parte dos seus locais sem o elemento `<operator>`:
a Continente tem locais `CNT-` com operador (operatorId CONT, "Modelo
Continente Hipermercados, S.A.") e outros, publicados mais tarde, sem nenhum.
O id EVSE de cada tomada traz o código do operador (PT*CNT*E0001PL0002*1): um
local sem operador herda o dos outros locais com o mesmo código no EVSE, mas
só quando todos esses têm o mesmo operatorId e todas as tomadas do local têm
esse código. O local fica com `operatorSrc: 'evse'`, para se saber que foi
deduzido e não publicado.
"""


def evse_party(evse):
    """O código do operador num id EVSE (PT*CNT*E0001PL0002*1 -> CNT), ou None."""
    parts = str(evse or '').upper().replace(' ', '').split('*')
    if len(parts) < 3 or parts[0] != 'PT' or not parts[1].isalnum():
        return None
    return parts[1]


def site_party(site):
    """O código comum a todas as tomadas do local, ou None."""
    got = {evse_party(p.get('evse')) for p in site.get('points') or []}
    return got.pop() if len(got) == 1 and None not in got else None


def fill_missing(sites):
    """Preenche `operator`/`operatorId` dos locais sem operador, no sítio.
    `sites`: os dicts do modelo da rede (com `points`). Devolve quantos."""
    # Every operatorId seen with each code, named or not: one unnamed site with
    # another id is enough to make the code ambiguous.
    # A site with points of several codes counts for each of them.
    seen = {}
    for s in sites:
        if not s.get('operatorId'):
            continue
        for party in {evse_party(p.get('evse')) for p in s.get('points') or []} - {None}:
            names = seen.setdefault(party, {}).setdefault(s['operatorId'], {})
            if s.get('operator'):
                names[s['operator']] = names.get(s['operator'], 0) + 1
    n = 0
    for s in sites:
        if s.get('operator') or s.get('operatorId'):
            continue
        ids = seen.get(site_party(s)) or {}
        if len(ids) != 1:
            continue
        (op_id, names), = ids.items()
        if not names:
            continue
        s['operatorId'] = op_id
        s['operator'] = max(names.items(), key=lambda kv: (kv[1], kv[0]))[0]
        s['operatorSrc'] = 'evse'
        n += 1
    return n
