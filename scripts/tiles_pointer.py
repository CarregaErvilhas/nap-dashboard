"""Muda uma chave do current.json do mapa detalhado sem perder as outras.

O current.json do R2 `basemap` (https://maptiles.ocarroeletrico.com/current.json,
nunca guardado em cache) diz aos clientes que ficheiros ler: `pmtiles` (o mapa
base), `power` (a camada «Rede elétrica») e `streets` (ruas e água z14 leves,
com `streetsBytes` e `streetsSha256` para download offline nas apps Android).
Os jobs do basemap-tiles.yml escrevem-no um a seguir ao outro; cada um lê o que
está no bucket, muda só as suas chaves e volta a escrevê-lo. Sem isto, o mapa
base de um mês apagava o ponteiro da rede elétrica ou das ruas (ou ao contrário).

Recusa um ponteiro sem `pmtiles` válido: sem ele o mapa detalhado não abre.

Com --repair (só o job do mapa base), um current.json ilegível ou que não é
um objeto passa a {}: o mapa base escreve um ponteiro novo e o `power`
volta no próximo job da rede elétrica. Sem --repair, um ponteiro ilegível
continua a parar o job.

Uso:  python scripts/tiles_pointer.py [--repair] data/current.json chave=valor [chave=valor …]
"""
import json
import re
import sys

PATTERNS = {
    'pmtiles': re.compile(r'^portugal-\d{8}\.pmtiles$'),
    'build': re.compile(r'^\d{8}\.pmtiles$'),
    'power': re.compile(r'^power-\d{8}(-\d+-\d+)?\.pmtiles$'),
    'streets': re.compile(r'^streets-\d{8}(-\d+-\d+)?\.pmtiles$'),
    'streetsBytes': re.compile(r'^[1-9]\d*$'),
    'streetsSha256': re.compile(r'^[0-9a-f]{64}$'),
}
INT_KEYS = {'streetsBytes'}


def merge(current, pairs):
    out = dict(current)
    for pair in pairs:
        key, sep, value = pair.partition('=')
        if not sep or key not in PATTERNS:
            raise ValueError('chave desconhecida: %r' % pair)
        if not PATTERNS[key].match(value):
            raise ValueError('valor inesperado para %s: %r' % (key, value))
        out[key] = int(value) if key in INT_KEYS else value
    if not PATTERNS['pmtiles'].match(out.get('pmtiles', '')):
        raise ValueError('current.json sem pmtiles válido: o mapa detalhado não abriria')
    return out


def read(path, repair=False):
    try:
        with open(path, encoding='utf-8') as fh:
            current = json.load(fh)
    except ValueError:
        if not repair:
            sys.exit('current.json ilegível')
        current = None
    if isinstance(current, dict):
        return current
    if not repair:
        sys.exit('current.json não é um objeto')
    print('::warning::current.json ilegível ou não é um objeto: ponteiro novo', file=sys.stderr)
    return {}


def main(path, pairs, repair=False):
    current = read(path, repair)
    try:
        out = merge(current, pairs)
    except ValueError as e:
        sys.exit('tiles_pointer: %s' % e)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, separators=(',', ':'))
        fh.write('\n')
    print(json.dumps(out))


if __name__ == '__main__':
    args = sys.argv[1:]
    repair = args[:1] == ['--repair']
    if repair:
        args = args[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    main(args[0], args[1:], repair)
