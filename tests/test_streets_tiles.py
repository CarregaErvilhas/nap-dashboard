"""Testes do gerador de PMTiles leve de ruas e água (z14) e do ponteiro current.json.

Corre com `python3 -m unittest tests/test_streets_tiles.py`.
"""
import gzip
import hashlib
import json
import os
import struct
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

import streets_tiles as st  # noqa: E402
from tiles_pointer import merge  # noqa: E402


def _mvt_value(text):
    b = text.encode('utf-8')
    return st.encode_ld(1, b)


def _mvt_feature(gtype, tags, geom=b'\x09\x00\x00\x1a\x02\x02'):
    fb = bytearray()
    if tags:
        fb += st.encode_ld(2, b''.join(st.encode_varint(t) for t in tags))
    fb += st.encode_varint((3 << 3) | 0) + st.encode_varint(gtype)
    fb += st.encode_ld(4, geom)
    return bytes(fb)


def _mvt_layer(name, features, keys=(), values=(), extent=4096):
    lb = bytearray(b'\x78\x02')
    lb += st.encode_ld(1, name.encode('utf-8'))
    for f in features:
        lb += st.encode_ld(2, f)
    for k in keys:
        lb += st.encode_ld(3, k.encode('utf-8'))
    for v in values:
        lb += st.encode_ld(4, _mvt_value(v))
    lb += st.encode_varint((5 << 3) | 0) + st.encode_varint(extent)
    return st.encode_ld(3, bytes(lb))


def _write_synthetic_pmtiles(path, tiles):
    """Escreve um PMTiles v3 mínimo com [(tile_id, raw_mvt_bytes), ...]."""
    unique = {}
    data_parts = []
    pos = 0
    entries = []
    for tid, raw in sorted(tiles):
        h = hashlib.sha256(raw).hexdigest()
        if h not in unique:
            gz = gzip.compress(raw, compresslevel=9, mtime=0)
            unique[h] = (pos, len(gz))
            data_parts.append(gz)
            pos += len(gz)
        off, ln = unique[h]
        entries.append((tid, 1, ln, off))
    root_gz, leaf_gz = st.build_directories(entries)
    meta_gz = gzip.compress(json.dumps({'version': '4.0.0'}).encode('utf-8'), compresslevel=9, mtime=0)
    hdr = bytearray(st.HEADER_SIZE)
    hdr[0:7] = b'PMTiles'
    hdr[7] = 3
    root_off = st.HEADER_SIZE
    meta_off = root_off + len(root_gz)
    leaf_off = meta_off + len(meta_gz)
    data_off = leaf_off + len(leaf_gz)
    struct.pack_into(
        '<11Q', hdr, 8,
        root_off, len(root_gz), meta_off, len(meta_gz), leaf_off, len(leaf_gz),
        data_off, pos, len(entries), len(entries), len(unique),
    )
    hdr[96] = 1
    hdr[97] = 2
    hdr[98] = 2
    hdr[99] = 1
    hdr[100] = 12
    hdr[101] = 14
    struct.pack_into('<4iB2i', hdr, 102, -313000000, 300000000, -61000000, 422000000, 14, -91000000, 387000000)
    with open(path, 'wb') as out:
        for chunk in (bytes(hdr), root_gz, meta_gz, leaf_gz, *data_parts):
            out.write(chunk)


def _z14_id(offset):
    # First tile ID at zoom 14 is sum_{z=0..13} 4^z = (4^14 - 1) // 3 = 89_478_485.
    return ((1 << 28) - 1) // 3 + offset


class StripMvtTests(unittest.TestCase):
    def test_keeps_only_drivable_roads_and_water_polygons(self):
        keys = ['kind', 'kind_detail', 'name', 'name:ar', 'shield_text']
        vals = [
            'highway', 'motorway', 'A1', 'أ1', 'A1',
            'major_road', 'primary', 'EN1',
            'minor_road', 'residential', 'Rua A',
            'other', 'living_street', 'Rua B',
            'path', 'footway', 'Trilho',
            'rail', 'rail', 'Linha Norte',
            'river', 'water',
        ]
        vi = {v: idx for idx, v in enumerate(vals)}
        roads = _mvt_layer(
            'roads',
            [
                _mvt_feature(2, [0, vi['highway'], 1, vi['motorway'], 2, vi['A1'], 3, vi['أ1'], 4, vi['A1']]),
                _mvt_feature(2, [0, vi['major_road'], 1, vi['primary'], 2, vi['EN1']]),
                _mvt_feature(2, [0, vi['minor_road'], 1, vi['residential'], 2, vi['Rua A']]),
                _mvt_feature(2, [0, vi['other'], 1, vi['living_street'], 2, vi['Rua B']]),
                _mvt_feature(2, [0, vi['path'], 1, vi['footway'], 2, vi['Trilho']]),
                _mvt_feature(2, [0, vi['rail'], 1, vi['rail'], 2, vi['Linha Norte']]),
            ],
            keys=keys,
            values=vals,
        )
        water = _mvt_layer(
            'water',
            [
                _mvt_feature(3, [0, vi['water']]),  # polygon -> keep without tags
                _mvt_feature(2, [0, vi['river']]),  # line -> drop
            ],
            keys=['kind'],
            values=vals,
        )
        buildings = _mvt_layer('buildings', [_mvt_feature(3, [])])
        raw = roads + water + buildings

        stripped = st.strip_mvt(raw, keep_name=True)
        layers = {}
        i = 0
        while i < len(stripped):
            tag, i = st.read_varint(stripped, i)
            ln, i = st.read_varint(stripped, i)
            name, extent, lk, lv, feats = st.parse_layer(stripped[i : i + ln])
            i += ln
            layers[name] = (extent, lk, lv, feats)

        self.assertEqual(set(layers.keys()), {'roads', 'water'})
        _, rkeys, rvals, rfeats = layers['roads']
        self.assertEqual(rkeys, ['kind', 'kind_detail', 'name'])
        self.assertEqual(len(rfeats), 4)
        self.assertNotIn('name:ar', rkeys)
        self.assertNotIn('shield_text', rkeys)

        _, wkeys, wvals, wfeats = layers['water']
        self.assertEqual(wkeys, [])
        self.assertEqual(wvals, [])
        self.assertEqual(len(wfeats), 1)


class ArchiveBuildTests(unittest.TestCase):
    def test_filters_to_z14_deduplicates_and_is_deterministic(self):
        road_tile = _mvt_layer(
            'roads',
            [_mvt_feature(2, [0, 0, 1, 1])],
            keys=['kind', 'kind_detail'],
            values=['highway', 'motorway'],
        )
        water_tile = _mvt_layer('water', [_mvt_feature(3, [])])
        only_buildings = _mvt_layer('buildings', [_mvt_feature(3, [])])
        z13_id = ((1 << 26) - 1) // 3 + 5
        tiles = [
            (z13_id, road_tile),
            (_z14_id(0), road_tile),
            (_z14_id(1), water_tile),
            (_z14_id(2), water_tile),
            (_z14_id(3), only_buildings),
        ]
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, 'src.pmtiles')
            dst1 = os.path.join(d, 'out1.pmtiles')
            dst2 = os.path.join(d, 'out2.pmtiles')
            _write_synthetic_pmtiles(src, tiles)
            info1 = st.build_streets_archive(src, dst1, min_blobs=1)
            info2 = st.build_streets_archive(src, dst2, min_blobs=1)

            self.assertEqual(info1['sha256'], info2['sha256'])
            self.assertEqual(info1['bytes'], info2['bytes'])
            self.assertEqual(info1['addressed'], 3)
            self.assertEqual(info1['entries'], 2)  # water_tile x2 coalesced into 1 run
            self.assertEqual(info1['contents'], 2)
            self.assertEqual(info1['empty_src_blobs'], 1)

            with open(dst1, 'rb') as fh:
                hdr = fh.read(st.HEADER_SIZE)
                self.assertEqual(hdr[100], 14)
                self.assertEqual(hdr[101], 14)
                parsed = st.parse_header(hdr)
                fh.seek(parsed['root_off'])
                entries = st.decode_dir(fh.read(parsed['root_len']))
                self.assertEqual(entries[0][:2], (_z14_id(0), 1))
                self.assertEqual(entries[1][:2], (_z14_id(1), 2))


    def test_clips_runs_crossing_zoom_boundary(self):
        z14_start, z14_end = st.zoom_range(14)
        entries = [
            (z14_start - 1, 2, 100, 0),   # crosses z13 -> z14: keep only z14_start (len 1)
            (z14_end - 2, 4, 200, 100),   # crosses z14 -> z15: keep only z14_end - 2 (len 2)
            (z14_start - 5, 3, 50, 300),  # strictly z13: dropped
        ]
        self.assertEqual(
            st.clip_runs_to_zoom(entries, 14),
            [(z14_start, 1, 100, 0), (z14_end - 2, 2, 200, 100)],
        )


class StreetsPointerTests(unittest.TestCase):
    CUR = {'pmtiles': 'portugal-20261209.pmtiles', 'build': '20261209.pmtiles', 'power': 'power-20261208.pmtiles'}

    def test_streets_preserves_pmtiles_and_power(self):
        sha = 'a' * 64
        out = merge(self.CUR, ['streets=streets-20261209.pmtiles', 'streetsBytes=32900123', f'streetsSha256={sha}'])
        self.assertEqual(out['pmtiles'], 'portugal-20261209.pmtiles')
        self.assertEqual(out['power'], 'power-20261208.pmtiles')
        self.assertEqual(out['streets'], 'streets-20261209.pmtiles')
        self.assertEqual(out['streetsBytes'], 32900123)
        self.assertIsInstance(out['streetsBytes'], int)
        self.assertEqual(out['streetsSha256'], sha)

    def test_rejects_bad_streets_fields(self):
        for bad in ('streets=../x.pmtiles', 'streetsBytes=0', 'streetsBytes=abc', 'streetsSha256=deadbeef'):
            with self.assertRaises(ValueError, msg=bad):
                merge(self.CUR, [bad])


if __name__ == '__main__':
    unittest.main()
