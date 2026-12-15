#!/usr/bin/env python3
"""Stage the `network` artifact of refresh.yml for the Pages deploy (pages.yml).

    python3 scripts/stage_network.py <artifact.zip> <site dir>

The artifact is what one refresh run built and checked (pipeline_guard,
model_parity, validate_site): the site's data and the network model. Pages gets
only the former:

  data/<name>.json -> <site dir>/data/<name>.json  (then build_site.py
                      re-renders the pages from them, with main's assets)

The model goes to R2 from refresh.yml, not to Pages. Only the names below are
read from the zip; nothing else in it is ever written. Exits non-zero, writing
nothing, when a data file is missing or not what it should be, so the deploy
fails and the last good site stays online. Stdlib only.
"""
import json
import os
import sys
import zipfile

DATA = ('stats', 'panels', 'sites', 'points', 'outline', 'history', 'years')
OPTIONAL_DATA = ('opc', 'confirmar')
MAX_DATA = 20_000_000


def no_nan(c):
    raise ValueError(f'constante {c} no JSON')


def read(z, name, limit):
    try:
        info = z.getinfo(name)
    except KeyError:
        sys.exit(f'FAIL: {name} em falta no artifact')
    if info.is_dir() or info.file_size > limit:
        sys.exit(f'FAIL: {name}: não é um ficheiro ou passa de {limit} bytes')
    return z.read(info)


def main(zpath, site):
    with zipfile.ZipFile(zpath) as z:
        data = {}
        for n in DATA:
            raw = read(z, f'data/{n}.json', MAX_DATA)
            try:
                json.loads(raw, parse_constant=no_nan)
            except ValueError as e:
                sys.exit(f'FAIL: data/{n}.json: {e}')
            data[n] = raw
        for n in OPTIONAL_DATA:
            name = f'data/{n}.json'
            try:
                info = z.getinfo(name)
            except KeyError:
                continue
            if info.is_dir() or info.file_size > MAX_DATA:
                sys.exit(f'FAIL: {name}: não é um ficheiro ou passa de {MAX_DATA} bytes')
            raw = z.read(info)
            try:
                json.loads(raw, parse_constant=no_nan)
            except ValueError as e:
                sys.exit(f'FAIL: {name}: {e}')
            data[n] = raw

    # Everything checked: only now write.
    os.makedirs(os.path.join(site, 'data'), exist_ok=True)
    for n, raw in data.items():
        dst = os.path.join(site, 'data', f'{n}.json')
        if os.path.islink(dst):
            os.remove(dst)
        with open(dst, 'wb') as fh:
            fh.write(raw)
    snap = json.loads(data['stats']).get('snapshot')
    print(f'network: dados de {snap}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
