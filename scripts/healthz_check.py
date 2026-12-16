#!/usr/bin/env python3
"""Verificação externa dos serviços que alimentam e leem este repo.

Cada serviço tem um /healthz, mas a plataforma (Zerops) só o lê para reiniciar
o contentor: ninguém é avisado. O `healthz.yml` corre isto a cada 15 min e
abre uma issue enquanto algum falhar (fecha-a quando tudo volta a ok).

O que se verifica, e porquê assim:
  - AmpereArchive: o /healthz não é público (sem subdomínio), por isso lê-se o
    que ele publica no R2. `status.json.gz` com `publishedAt` recente = o
    coletor está a ler o NAP. `manifest.json` com a tabela `polls` de cada hora
    das últimas 24 h = as horas estão a fechar em Parquet. Uma hora que falha
    fica em `raw/`, que o R2 apaga ao fim de 7 dias, por isso uma hora em falta
    é o aviso que importa. O contador `rollOverFailures` não serviria: nunca
    volta a zero.
  - ohmigo: /healthz público; `status` é "ok" ou "degraded" e `problems` diz
    porquê (público de propósito, sem o erro em bruto).
  - CEME: /healthz é só "o processo está vivo" (não toca na BD; o /readyz de
    fora responde `db: unknown`).
  - Panoramax: /healthz (vivo) e /api/configuration, que lê o Postgres.
  - R2 proximacentauri: os ficheiros voláteis que este repo publica
    (refresh.yml e hourly.yml, jobs publish_r2) e que o site, o ohmigo e o
    olh'o'posto leem. `chargers.published.json` com `at` recente (o
    `generatedAt` do modelo fica parado quando nada muda), `changes.json` com
    `to` recente e o shard `data/sites/00.json.gz` com
    `until` recente. Pede-se gzip: o modelo tem ~17 MB em claro.
  Nunca se pede o sitemap nem a lista de fotos da API do olh'o'posto: são
  leituras da tabela inteira na D1.

Só stdlib. Imprime uma linha por serviço (sem o JSON das respostas: os logs
do repo são públicos) e escreve o mesmo em markdown com --report.

Uso:
    python3 scripts/healthz_check.py [--report FICHEIRO]
        Sai com 0 se tudo estiver ok, 2 se algum serviço falhar, 1 se o
        próprio script partir.
"""
import argparse
import datetime as dt
import http.client
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

ARCHIVE = 'https://ohm-age.ocarroeletrico.com/v1/PT'
OHMIGO = 'https://ohmigo.ocarroeletrico.com/healthz'
CEME = 'https://ceme.ocarroeletrico.com/healthz'
PANORAMAX = 'https://panoramax.ocarroeletrico.com'
PROXIMA = 'https://proximacentauri.ocarroeletrico.com'
INTERNAL_HOSTS = frozenset(urllib.parse.urlsplit(u).hostname for u in (PROXIMA, ARCHIVE))

# O coletor publica o estado a cada leitura (~1 min); o /healthz dele dá-se
# por parado aos 15 min. Aqui há folga para atrasos da cache e do runner.
STATUS_MAX_AGE = dt.timedelta(minutes=30)
# Uma hora H fecha pouco depois de H+1:00 e só então entra no manifest. Duas
# horas de folga cobrem uma conversão lenta ou um reinício a meio.
MANIFEST_LAG_HOURS = 2
MANIFEST_WINDOW_HOURS = 24
# Tem um Parquet por hora, sempre (há uma leitura por minuto, com ou sem
# mudanças); as outras tabelas têm horas vazias por natureza.
HOURLY_TABLE = 'polls'
# refresh.yml publica o modelo 4×/dia (6 h entre corridas): 18 h são três
# corridas seguidas perdidas. O hourly.yml publica de hora a hora, e o `to` e o
# `until` ficam na hora fechada: 6 h são cinco corridas perdidas.
CHARGERS_MAX_AGE = dt.timedelta(hours=18)
# O SCHEMA do ohmigo_dataset.py (não se importa: o módulo corre o pipeline).
# Entre o merge de um bump e o primeiro refresh, o R2 ainda tem o anterior.
CHARGERS_SCHEMA = 2
HOURLY_MAX_AGE = dt.timedelta(hours=6)
# Uma hora no futuro além disto é um relógio ou um ficheiro errado, não frescura.
MAX_FUTURE = dt.timedelta(minutes=10)
# Tetos de memória: uma resposta enorme ou um gzip-bomba não pode matar o
# check antes de reportar os outros serviços. O maior hoje é o chargers.json
# (~2 MB em gzip, ~17 MB em claro). O R2 recebe sempre Accept-Encoding:
# gzip e o urllib não descomprime, mas o CDN pode mandá-lo em claro: o teto
# da leitura é o mesmo do gzip.
MAX_BODY = 64 * 1024 * 1024
MAX_JSON = 64 * 1024 * 1024

USER_AGENT = 'nap-dashboard-healthz (+https://github.com/CarregaErvilhas/nap-dashboard)'
# Pior caso por pedido: 3 × 15 s + 2 × 10 s = 65 s; dez pedidos, ~11 min,
# dentro dos 15 min do job, com tempo para a issue.
TIMEOUT = 15
ATTEMPTS = 3
RETRY_WAIT = 10
# O texto de `problems` do ohmigo vai para os logs e para a issue: limitado.
MAX_PROBLEMS = 5
MAX_PROBLEM_LEN = 120


class Fetched:
    def __init__(self, status, body):
        self.status, self.body = status, body


def internal_headers(url, secret=None):
    """Cabeçalho interno X-OCE-Internal apenas para hosts internos em HTTPS."""
    value = os.environ.get('OCE_INTERNAL_SECRET', '') if secret is None else secret
    value = value.strip()
    if not value:
        return {}
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme == 'https' and parsed.hostname in INTERNAL_HOSTS:
        return {'X-OCE-Internal': value}
    return {}


def fetch(url, attempts=ATTEMPTS, wait=RETRY_WAIT):
    """GET com novas tentativas em erro de rede ou 5xx (um reinício na Zerops
    ou um soluço da rede não deve abrir uma issue). Devolve o último Fetched,
    ou None se nunca houve resposta."""
    last = None
    for i in range(attempts):
        if i:
            time.sleep(wait)
        headers = {'User-Agent': USER_AGENT}
        if url.startswith(PROXIMA + '/'):
            # O R2 guarda os JSON em gzip; sem isto o CDN manda-os em claro.
            headers['Accept-Encoding'] = 'gzip'
        req = urllib.request.Request(url, headers=headers)
        for k, v in internal_headers(url).items():
            req.add_unredirected_header(k, v)
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                # Acima do teto fica cortado e não passa como JSON.
                body = r.read(MAX_BODY + 1)
                # Ao contrário do read(), um read(n) cortado antes do
                # Content-Length devolve o que chegou sem IncompleteRead.
                if len(body) <= MAX_BODY and getattr(r, 'length', None):
                    raise http.client.IncompleteRead(body, r.length)
                return Fetched(r.status, body)
        except urllib.error.HTTPError as e:
            # O corpo de um erro não interessa; lê-lo pode falhar ou encravar.
            e.close()
            last = Fetched(e.code, b'')
            if e.code < 500:
                return last
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError):
            # HTTPException apanha um IncompleteRead (resposta cortada a meio).
            last = None
    return last


def parse_time(value):
    if not isinstance(value, str):
        return None
    try:
        t = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        return None
    return t if t.tzinfo else None


def gunzip(body):
    """gzip.decompress com teto (MAX_JSON no total): vários membros, zeros de
    enchimento no fim; lixo no fim é zlib.error, cortado ou acima do teto é
    ValueError."""
    out, data = bytearray(), body
    while True:
        d = zlib.decompressobj(16 + zlib.MAX_WBITS)
        out += d.decompress(data, MAX_JSON + 1 - len(out))
        if len(out) > MAX_JSON:
            raise ValueError('gzip over the cap')
        if not d.eof:
            raise ValueError('gzip cut')
        data = d.unused_data
        if not data.strip(b'\0'):
            return bytes(out)


def json_of(body, gz=False):
    if len(body) > MAX_BODY:
        return None
    try:
        return json.loads(gunzip(body) if gz else body)
    # RecursionError: um JSON muito aninhado não pode matar o check todo.
    except (ValueError, OSError, EOFError, zlib.error, RecursionError):
        return None


def json_sniff(body):
    """JSON em claro ou em gzip (pelos dois bytes mágicos): o CDN pode mandar
    os JSON do R2 de uma forma ou da outra."""
    return json_of(body, gz=body[:2] == b'\x1f\x8b')


def check_fresh(res, what, schema_key, schema, time_key, max_age, now):
    """Problemas de um ficheiro do R2 proximacentauri ([] = ok).

    max_age None só valida o documento e o time_key (a frescura é medida noutro
    sítio, ver check_published)."""
    if res is None:
        return [f'{what}: no answer']
    if res.status != 200:
        return [f'{what}: HTTP {res.status}']
    doc = json_sniff(res.body)
    if not isinstance(doc, dict):
        return [f'{what}: not valid JSON']
    version = doc.get(schema_key)
    # bool é subclasse de int: True == 1 passaria.
    if type(version) is not int or version != schema:
        return [f'{what}: {schema_key} is not {schema}']
    t = parse_time(doc.get(time_key))
    if t is None:
        return [f'{what}: no {time_key}']
    age = now - t
    if age < -MAX_FUTURE:
        return [f'{what}: {time_key} {int(-age.total_seconds() // 60)} min in the future']
    if max_age is not None and age > max_age:
        return [f'{what}: {time_key} {int(age.total_seconds() // 3600)} h old']
    return []


def check_published(res, what, max_age, now):
    """Frescura do ponteiro da última publicação do modelo (chargers.published.json).

    O generatedAt do chargers.json fica parado de propósito quando o conteúdo
    não muda (senão o olh'o'posto importava na mesma); o `at` do ponteiro é
    escrito em cada corrida do publish_r2 e é o que diz se o pipeline está vivo."""
    if res is None:
        return [f'{what}: no answer']
    if res.status != 200:
        return [f'{what}: HTTP {res.status}']
    doc = json_sniff(res.body)
    if not isinstance(doc, dict):
        return [f'{what}: not valid JSON']
    t = parse_time(doc.get('at'))
    if t is None:
        return [f'{what}: no at']
    age = now - t
    if age < -MAX_FUTURE:
        return [f'{what}: at {int(-age.total_seconds() // 60)} min in the future']
    if age > max_age:
        return [f'{what}: at {int(age.total_seconds() // 3600)} h old']
    return []


def check_archive_status(doc, now):
    """Problemas do status.json.gz do AmpereArchive ([] = ok)."""
    if not isinstance(doc, dict):
        return ['status.json.gz: not valid JSON']
    published = parse_time(doc.get('publishedAt'))
    if published is None:
        return ['status.json.gz: no publishedAt']
    age = now - published
    if age > STATUS_MAX_AGE:
        return [f'status.json.gz: last published {int(age.total_seconds() // 60)} min ago']
    return []


def missing_hours(files, now, table=HOURLY_TABLE):
    """Horas (UTC) sem Parquet da `table` entre há MANIFEST_LAG_HOURS e
    MANIFEST_WINDOW_HOURS antes disso."""
    pat = re.compile(rf'table={re.escape(table)}/date=(\d{{4}}-\d{{2}}-\d{{2}})/part-(\d{{2}})\.parquet$')
    have = set()
    for key in files:
        m = pat.search(key) if isinstance(key, str) else None
        if m:
            have.add(f'{m[1]}T{m[2]}')
    top = now.replace(minute=0, second=0, microsecond=0) - dt.timedelta(hours=MANIFEST_LAG_HOURS)
    hours = (top - dt.timedelta(hours=h) for h in range(MANIFEST_WINDOW_HOURS))
    return sorted(h.strftime('%Y-%m-%dT%H') for h in hours if h.strftime('%Y-%m-%dT%H') not in have)


def check_archive_manifest(doc, now):
    if not isinstance(doc, dict) or not isinstance(doc.get('files'), list):
        return ['manifest.json: not valid JSON or no files list']
    gone = missing_hours(doc['files'], now)
    if not gone:
        return []
    shown = ', '.join(f'{h}:00Z' for h in gone[:6]) + (' …' if len(gone) > 6 else '')
    return [f'manifest.json: {len(gone)} hour(s) without a {HOURLY_TABLE} Parquet: {shown}']


def check_ohmigo(res):
    if res is None:
        return ['/healthz: no answer']
    if res.status != 200:
        return [f'/healthz: HTTP {res.status}']
    doc = json_of(res.body)
    if not isinstance(doc, dict):
        return ['/healthz: not valid JSON']
    if doc.get('status') == 'ok':
        return []
    problems = [p[:MAX_PROBLEM_LEN] for p in doc.get('problems') or [] if isinstance(p, str)][:MAX_PROBLEMS]
    return [f"status {doc.get('status')!r}: " + ('; '.join(problems) or 'no problems listed')]


def check_alive(res, what):
    if res is None:
        return [f'{what}: no answer']
    if res.status != 200:
        return [f'{what}: HTTP {res.status}']
    return []


def run(now=None, get=fetch):
    """[(serviço, [problemas])] para os cinco serviços."""
    now = now or dt.datetime.now(dt.timezone.utc)
    out = []

    problems = []
    res = get(f'{ARCHIVE}/status.json.gz')
    if res is None or res.status != 200:
        problems.append('status.json.gz: ' + ('no answer' if res is None else f'HTTP {res.status}'))
    else:
        problems += check_archive_status(json_of(res.body, gz=True), now)
    res = get(f'{ARCHIVE}/manifest.json')
    if res is None or res.status != 200:
        problems.append('manifest.json: ' + ('no answer' if res is None else f'HTTP {res.status}'))
    else:
        problems += check_archive_manifest(json_of(res.body), now)
    out.append(('AmpereArchive', problems))

    out.append(('ohmigo', check_ohmigo(get(OHMIGO))))
    out.append(('CEME', check_alive(get(CEME), '/healthz')))
    out.append(('Panoramax', check_alive(get(f'{PANORAMAX}/healthz'), '/healthz')
                + check_alive(get(f'{PANORAMAX}/api/configuration'), '/api/configuration')))
    # O chargers.json pode ficar dias sem mudar (só se publica quando o
    # conteúdo muda), por isso a frescura lê-se do ponteiro; só um 404 (antes
    # do primeiro publish_r2 com este código) cai para o generatedAt. Um 5xx ou
    # timeout no ponteiro reporta-se no próprio ponteiro.
    chargers = get(f'{PROXIMA}/chargers.json')
    pointer = get(f'{PROXIMA}/chargers.published.json')
    if pointer is not None and pointer.status == 404:
        r2 = check_fresh(chargers, 'chargers.json', 'schema', CHARGERS_SCHEMA,
                         'generatedAt', CHARGERS_MAX_AGE, now)
    else:
        r2 = (check_fresh(chargers, 'chargers.json', 'schema', CHARGERS_SCHEMA,
                          'generatedAt', None, now)
              + check_published(pointer, 'chargers.published.json', CHARGERS_MAX_AGE, now))
    out.append(('R2 proximacentauri',
                r2
                + check_fresh(get(f'{PROXIMA}/changes.json'), 'changes.json',
                              'schema', 1, 'to', HOURLY_MAX_AGE, now)
                + check_fresh(get(f'{PROXIMA}/data/sites/00.json.gz'), 'data/sites/00.json.gz',
                              'v', 1, 'until', HOURLY_MAX_AGE, now)))
    return out


def report(results):
    lines = []
    for name, problems in results:
        lines.append(f'- **{name}**: ' + ('ok' if not problems else 'FAIL: ' + '; '.join(problems)))
    return '\n'.join(lines) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--report', help='escreve o resultado em markdown neste ficheiro')
    args = ap.parse_args(argv)
    results = run()
    for name, problems in results:
        print(f'{name}: ' + ('ok' if not problems else 'FAIL: ' + '; '.join(problems)))
    if args.report:
        with open(args.report, 'w', encoding='utf-8') as f:
            f.write(report(results))
    return 2 if any(p for _, p in results) else 0


if __name__ == '__main__':
    sys.exit(main())
