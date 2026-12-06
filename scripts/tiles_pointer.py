"""Muda uma chave do current.json do mapa detalhado sem perder as outras.

O current.json do R2 `basemap` (https://maptiles.ocarroeletrico.com/current.json,
nunca guardado em cache) diz ao mapa.mjs que ficheiros ler: `pmtiles` (o mapa
base) e `power` (a camada «Rede elétrica»). Os dois jobs do basemap-tiles.yml
escrevem-no um a seguir ao outro; cada um lê o que está no bucket, muda só as
suas chaves e volta a escrevê-lo. Sem isto, o mapa base de um mês apagava o
ponteiro da rede elétrica (ou ao contrário).

Recusa um ponteiro sem `pmtiles` válido: sem ele o mapa detalhado não abre.

Uso:  python scripts/tiles_pointer.py data/current.json chave=valor [chave=valor …]
"""
import json
import re
import sys

PATTERNS = {
    'pmtiles': re.compile(r'^portugal-\d{8}\.pmtiles$'),
    'build': re.compile(r'^\d{8}\.pmtiles$'),
    'power': re.compile(r'^power-\d{8}\.pmtiles$'),
}


def merge(current, pairs):
    out = dict(current)
    for pair in pairs:
        key, sep, value = pair.partition('=')
        if not sep or key not in PATTERNS:
            raise ValueError('chave desconhecida: %r' % pair)
        if not PATTERNS[key].match(value):
            raise ValueError('valor inesperado para %s: %r' % (key, value))
        out[key] = value
    if not PATTERNS['pmtiles'].match(out.get('pmtiles', '')):
        raise ValueError('current.json sem pmtiles válido: o mapa detalhado não abriria')
    return out


def main(path, pairs):
    with open(path, encoding='utf-8') as fh:
        current = json.load(fh)
    if not isinstance(current, dict):
        sys.exit('current.json não é um objeto')
    try:
        out = merge(current, pairs)
    except ValueError as e:
        sys.exit('tiles_pointer: %s' % e)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, separators=(',', ':'))
        fh.write('\n')
    print(json.dumps(out))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
