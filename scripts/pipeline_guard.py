#!/usr/bin/env python3
"""Pipeline guard: trava o commit semanal se os dados deixarem de ser plausíveis.

Corre no refresh.yml depois do build, antes do commit (e antes do deploy). Se um
upstream (NAP, MOBI.E, DGEG) mudar o formato e o pipeline não rebentar mas
produzir dados absurdos (ex. join a 0%, DGEG vazio), o guard falha o job → nada
é commitado nem publicado e o site online fica no último bom até o upstream
ser corrigido. Só lê os CSVs de data/ (nunca o site gerado).

Limiares são folgados face aos valores saudáveis atuais (sites ~8.4k, join 90%,
DGEG OPC 154/CEME 46, match registo 97%) — pegam quedas do tipo "formato mudou",
não flutuações legítimas.

Com o painel Histórico (data/archive_stats.json, opcional), também exige
`coverage.anchor_mismatch == 0` (docs/archive.md): um snapshot diário que não
bate com o primeiro evento a seguir quer dizer que o instante do snapshot foi
mal deduzido e as contas do painel saem erradas.

Uso (da raiz):  python3 scripts/pipeline_guard.py
--skip=join,dgeg_opc,anchor  (ou env GUARD_SKIP) ignora checks pontuais numa
corrida manual de recuperação. Só stdlib + pandas.
"""
import json
import os
import sys

import pandas as pd

# (nome, limiar, unidade) — limites MÍNIMOS aceitáveis
FLOORS = {
    'sites': 6500,
    'points': 15000,
    'status_rows': 12000,
    'join_rate': 0.70,
    'dgeg_opc': 60,
    'dgeg_ceme': 25,
    'registry_matched': 0.60,  # fração dos combos código/operador com DGEG
}


def skips():
    raw = ','.join(filter(None, (
        os.environ.get('GUARD_SKIP', ''),
        next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--skip=')), ''),
    )))
    return {s.strip() for s in raw.split(',') if s.strip()}


def main():
    skip = skips()
    ok = True

    def check(name, value, fmt):
        nonlocal ok
        if name in skip:
            print(f'SKIP  {name}')
            return
        floor = FLOORS[name]
        passed = value >= floor
        ok = ok and passed
        print(f'{"PASS" if passed else "FAIL"}  {name:15s} = {fmt(value)} (mín {floor})')

    # --- fontes obrigatórias ---
    try:
        S = pd.read_csv('data/nap_static_sites.csv', dtype=str)
        P = pd.read_csv('data/nap_static_points.csv', dtype=str)
    except FileNotFoundError as e:
        print(f'FAIL  {e.filename} em falta — pipeline incompleto', file=sys.stderr)
        return 1

    check('sites', len(S), lambda v: f'{v}')
    n_points = len(P.drop_duplicates(['site_id', 'point_id'])) if len(P) else 0
    check('points', n_points, lambda v: f'{v}')

    try:
        ST = pd.read_csv('data/nap_dynamic_status.csv', dtype=str)
        check('status_rows', len(ST), lambda v: f'{v}')
    except FileNotFoundError:
        print('FAIL  data/nap_dynamic_status.csv em falta', file=sys.stderr)
        ok = False

    # --- join NAP↔MOBI.E: um formato novo no tarifário → 0% é sinal de alerta ---
    try:
        OPC = pd.read_csv('data/nap_opc_points.csv', dtype=str)
        # opc_match: o join do modelo da rede (opc_tariffs.py), UID curtos incluídos.
        rate = (OPC.opc_match == '1').mean() if len(OPC) else 0
        check('join_rate', rate, lambda v: f'{100 * v:.1f}%')
    except FileNotFoundError:
        print('FAIL  data/nap_opc_points.csv em falta', file=sys.stderr)
        ok = False

    # --- DGEG: layout da página mudou → lista vazia/curta ---
    for name, path in (('dgeg_opc', 'data/dgeg_opc.csv'), ('dgeg_ceme', 'data/dgeg_ceme.csv')):
        try:
            d = pd.read_csv(path, dtype=str)
            check(name, len(d), lambda v: f'{v}')
        except FileNotFoundError:
            print(f'FAIL  {path} em falta', file=sys.stderr)
            ok = False

    # --- registo OPC⇄DGEG: fuzzy match a desligar → fração a cair ---
    try:
        REG = pd.read_csv('data/nap_opc_registry.csv', dtype=str)
        frac = REG.dgeg_entidade.notna().mean() if len(REG) else 0
        check('registry_matched', frac, lambda v: f'{100 * v:.1f}%')
    except FileNotFoundError:
        print('FAIL  data/nap_opc_registry.csv em falta', file=sys.stderr)
        ok = False

    # --- AmpereArchive: o snapshot diário bate com o 1.º evento a seguir. Sem
    # o ficheiro (arquivo em baixo ou sem AMPERE_ARCHIVE_URL) o painel sai
    # escondido e não há nada a verificar. ---
    if 'anchor' in skip:
        print('SKIP  anchor')
    else:
        try:
            with open('data/archive_stats.json', encoding='utf-8') as f:
                cov = json.load(f).get('coverage') or {}
            bad = cov.get('anchor_mismatch')
            passed = isinstance(bad, int) and not isinstance(bad, bool) and bad == 0
            ok = ok and passed
            print(f'{"PASS" if passed else "FAIL"}  {"anchor":15s} = {bad}/{cov.get("anchor_checked")} (máx 0)')
        except FileNotFoundError:
            print('SKIP  anchor (sem data/archive_stats.json)')
        except (ValueError, AttributeError) as e:
            print(f'FAIL  data/archive_stats.json ilegível ({e})', file=sys.stderr)
            ok = False

    # --- hubs com o mesmo nome a menos de 1 km (hubs.py): só avisa, nunca
    # falha. Resolve-se no OSM ou no assets/hubs_manual.json. As duas faixas
    # de uma autoestrada com o mesmo nome são o caso normal. ---
    try:
        with open('data/hubs_warnings.txt', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    print(f'WARN  {line.strip()}')
    except FileNotFoundError:
        pass

    print()
    if ok:
        print('GUARD OK — dados plausíveis, pode commitar/deployar')
        return 0
    print('GUARD FAIL — um upstream mudou o formato; nada é commitado. '
          'Correr --skip=... apenas para diagnóstico.', file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
