"""Extrai um PMTiles leve só com `roads` (vias rodoviárias) e `water` (polígonos) no zoom 14.

O mapa detalhado das apps Android (`core/network`, `Streets.kt`) só lê o zoom 14
e só desenha:
- `water`: polígonos (tipo 3), sem etiquetas;
- `roads`: linhas (tipo 2) transitáveis de carro (`highway`, `major_road`,
  `minor_road`, e `other` com `kind_detail=living_street`), guardando apenas
  `kind`, `kind_detail` e `name` (sem as dezenas de traduções `name:*`,
  `shield_text*`, `buildings`, `pois`, `landuse`, etc.).

Reduz o arquivo de Portugal (continente, Madeira e Açores) de ~315 MiB para
~31 MiB — mantendo os polígonos do oceano e costa do Protomaps e mantendo a
mesma classificação de estradas usada pelo `Streets.kt` e pelo `CaboSolto`.

Escreve um arquivo PMTiles v3 clusterizado (compressão gzip interna e por tile,
determinístico via `mtime=0`). Só stdlib.

Uso:  python3 scripts/streets_tiles.py data/portugal-AAAAMMDD.pmtiles data/streets-AAAAMMDD.pmtiles
"""
from __future__ import annotations

import gzip
import hashlib
import json
import os
import struct
import sys
from collections import Counter

HEADER_SIZE = 127
ROOT_DIR_LIMIT = 16384 - HEADER_SIZE
LEAF_TARGET_ENTRIES = 4096
TARGET_ZOOM = 14
KEEP_ROAD_TAGS = ("kind", "kind_detail", "name")
COMP_GZIP = 2
TILE_TYPE_MVT = 1
MIN_BLOBS_DEFAULT = 1000


def read_varint(buf: bytes, i: int) -> tuple[int, int]:
    n = 0
    shift = 0
    length = len(buf)
    while True:
        if i >= length or shift >= 70:
            raise ValueError("varint truncado")
        b = buf[i]
        i += 1
        n |= (b & 0x7F) << shift
        if b < 0x80:
            return n, i
        shift += 7


def encode_varint(n: int) -> bytes:
    if n < 0:
        raise ValueError(f"varint negativo: {n}")
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def encode_ld(field_num: int, data: bytes) -> bytes:
    return encode_varint((field_num << 3) | 2) + encode_varint(len(data)) + data


def skip_field(buf: bytes, i: int, wire_type: int) -> int:
    if wire_type == 0:
        _, i = read_varint(buf, i)
        return i
    if wire_type == 1:
        return i + 8
    if wire_type == 2:
        ln, i = read_varint(buf, i)
        return i + ln
    if wire_type == 5:
        return i + 4
    raise ValueError(f"wire type desconhecido: {wire_type}")


def decode_dir(gz: bytes) -> list[tuple[int, int, int, int]]:
    """Devolve [(tile_id, run_length, length, offset), ...]."""
    b = gzip.decompress(gz)
    count, i = read_varint(b, 0)
    ids: list[int] = []
    cur = 0
    for _ in range(count):
        delta, i = read_varint(b, i)
        cur += delta
        ids.append(cur)
    runs = []
    for _ in range(count):
        r, i = read_varint(b, i)
        runs.append(r)
    lengths = []
    for _ in range(count):
        ln, i = read_varint(b, i)
        lengths.append(ln)
    offsets: list[int] = []
    for idx in range(count):
        o, i = read_varint(b, i)
        if o == 0 and idx > 0:
            offsets.append(offsets[-1] + lengths[idx - 1])
        else:
            offsets.append(o - 1)
    return list(zip(ids, runs, lengths, offsets))


def encode_dir(entries: list[tuple[int, int, int, int]]) -> bytes:
    """Codifica [(tile_id, run_length, length, offset), ...] em gzip determinístico."""
    out = bytearray()
    out += encode_varint(len(entries))
    last_id = 0
    for tid, _, _, _ in entries:
        out += encode_varint(tid - last_id)
        last_id = tid
    for _, run, _, _ in entries:
        out += encode_varint(run)
    for _, _, length, _ in entries:
        out += encode_varint(length)
    for idx, (_, _, length, offset) in enumerate(entries):
        if idx > 0 and offset == entries[idx - 1][3] + entries[idx - 1][2]:
            out += encode_varint(0)
        else:
            out += encode_varint(offset + 1)
    return gzip.compress(bytes(out), compresslevel=9, mtime=0)


def zoom_range(zoom: int) -> tuple[int, int]:
    """Intervalo semi-aberto [start, end) dos TileIDs Hilbert de `zoom`."""
    start = ((1 << (2 * zoom)) - 1) // 3
    end = start + (1 << (2 * zoom))
    return start, end


def clip_runs_to_zoom(
    entries: list[tuple[int, int, int, int]], zoom: int
) -> list[tuple[int, int, int, int]]:
    """Interseta cada run [tid, tid + run) com o intervalo de `zoom`."""
    z_start, z_end = zoom_range(zoom)
    clipped: list[tuple[int, int, int, int]] = []
    for tid, run, length, off in entries:
        lo = max(tid, z_start)
        hi = min(tid + run, z_end)
        if lo < hi:
            clipped.append((lo, hi - lo, length, off))
    return clipped


def parse_mvt_value_string(val_bytes: bytes) -> str | None:
    i = 0
    n = len(val_bytes)
    while i < n:
        tag, i = read_varint(val_bytes, i)
        wt = tag & 7
        fn = tag >> 3
        if wt == 2:
            ln, i = read_varint(val_bytes, i)
            if fn == 1:
                return val_bytes[i : i + ln].decode("utf-8", "replace")
            i += ln
        else:
            i = skip_field(val_bytes, i, wt)
    return None


def parse_layer(val: bytes) -> tuple[str, int, list[str], list[tuple[bytes, str | None]], list[bytes]]:
    i = 0
    n = len(val)
    name = ""
    extent = 4096
    keys: list[str] = []
    vals: list[tuple[bytes, str | None]] = []
    feats: list[bytes] = []
    while i < n:
        tag, i = read_varint(val, i)
        wt = tag & 7
        fn = tag >> 3
        if wt == 2:
            ln, i = read_varint(val, i)
            chunk = val[i : i + ln]
            i += ln
            if fn == 1:
                name = chunk.decode("utf-8", "replace")
            elif fn == 2:
                feats.append(chunk)
            elif fn == 3:
                keys.append(chunk.decode("utf-8", "replace"))
            elif fn == 4:
                vals.append((chunk, parse_mvt_value_string(chunk)))
        elif wt == 0:
            v, i = read_varint(val, i)
            if fn == 5:
                extent = v
        else:
            i = skip_field(val, i, wt)
    return name, extent, keys, vals, feats


def parse_feature(fb: bytes) -> tuple[list[int], int, bytes]:
    i = 0
    n = len(fb)
    tags: list[int] = []
    gtype = 0
    geom = b""
    while i < n:
        tag, i = read_varint(fb, i)
        wt = tag & 7
        fn = tag >> 3
        if wt == 2:
            ln, i = read_varint(fb, i)
            chunk = fb[i : i + ln]
            i += ln
            if fn == 2:
                k = 0
                while k < len(chunk):
                    x, k = read_varint(chunk, k)
                    tags.append(x)
            elif fn == 4:
                geom = chunk
        elif wt == 0:
            v, i = read_varint(fb, i)
            if fn == 3:
                gtype = v
        else:
            i = skip_field(fb, i, wt)
    return tags, gtype, geom


def keep_car_road(kind: str | None, detail: str | None) -> bool:
    """Mesma regra de `Streets.rank` (core/network) e `site/streets.js`."""
    return (kind in ("highway", "major_road", "minor_road")) or (kind == "other" and detail == "living_street")


def strip_mvt(raw_mvt: bytes, keep_name: bool = True) -> bytes:
    """Devolve um MVT com apenas `roads` (transitáveis) e `water` (polígonos)."""
    want_keys = KEEP_ROAD_TAGS if keep_name else ("kind", "kind_detail")
    want_set = set(want_keys)
    i = 0
    n = len(raw_mvt)
    out = bytearray()
    while i < n:
        tag, i = read_varint(raw_mvt, i)
        wt = tag & 7
        fn = tag >> 3
        if wt == 2:
            ln, i = read_varint(raw_mvt, i)
            chunk = raw_mvt[i : i + ln]
            i += ln
            if fn != 3:
                continue
            name, extent, keys, vals, feats = parse_layer(chunk)
            if name not in ("roads", "water") or extent <= 0:
                continue
            new_keys: list[str] = []
            key_idx: dict[str, int] = {}
            new_vals: list[bytes] = []
            val_idx: dict[bytes, int] = {}
            new_feats: list[bytes] = []
            for fb in feats:
                tags, gtype, geom = parse_feature(fb)
                if not geom:
                    continue
                if name == "water":
                    if gtype != 3:
                        continue
                    new_feats.append(b"\x18\x03" + encode_ld(4, geom))
                else:
                    if gtype != 2:
                        continue
                    props: dict[str, tuple[bytes, str | None]] = {}
                    for p in range(0, len(tags) - 1, 2):
                        ki = tags[p]
                        vi = tags[p + 1]
                        if ki >= len(keys) or vi >= len(vals):
                            continue
                        k = keys[ki]
                        if k in want_set:
                            props[k] = vals[vi]
                    kind = props.get("kind", (b"", None))[1]
                    detail = props.get("kind_detail", (b"", None))[1]
                    if not keep_car_road(kind, detail):
                        continue
                    kept: list[int] = []
                    for k in want_keys:
                        if k in props:
                            ki = key_idx.get(k)
                            if ki is None:
                                ki = len(new_keys)
                                key_idx[k] = ki
                                new_keys.append(k)
                            raw_v = props[k][0]
                            vi = val_idx.get(raw_v)
                            if vi is None:
                                vi = len(new_vals)
                                val_idx[raw_v] = vi
                                new_vals.append(raw_v)
                            kept.append(ki)
                            kept.append(vi)
                    nf = bytearray()
                    if kept:
                        nf += encode_ld(2, b"".join(encode_varint(x) for x in kept))
                    nf += b"\x18\x02" + encode_ld(4, geom)
                    new_feats.append(bytes(nf))
            if not new_feats:
                continue
            lb = bytearray(b"\x78\x02")  # version = 2 (field 15, varint)
            lb += encode_ld(1, name.encode("utf-8"))
            for nf in new_feats:
                lb += encode_ld(2, nf)
            for k in new_keys:
                lb += encode_ld(3, k.encode("utf-8"))
            for rv in new_vals:
                lb += encode_ld(4, rv)
            lb += encode_varint((5 << 3) | 0) + encode_varint(extent)
            out += encode_ld(3, bytes(lb))
        else:
            i = skip_field(raw_mvt, i, wt)
    return bytes(out)


def parse_header(hdr: bytes) -> dict:
    if len(hdr) < HEADER_SIZE or hdr[:7] != b"PMTiles" or hdr[7] != 3:
        raise ValueError("ficheiro de entrada não é PMTiles v3")
    if hdr[97] != COMP_GZIP or hdr[98] != COMP_GZIP:
        raise ValueError("esperada compressão gzip interna e por tile")
    if hdr[99] != TILE_TYPE_MVT:
        raise ValueError("esperados tiles MVT")
    offsets = struct.unpack("<11Q", hdr[8:96])
    bounds = struct.unpack("<4iB2i", hdr[102:127])
    return {
        "root_off": offsets[0],
        "root_len": offsets[1],
        "meta_off": offsets[2],
        "meta_len": offsets[3],
        "leaf_off": offsets[4],
        "leaf_len": offsets[5],
        "data_off": offsets[6],
        "data_len": offsets[7],
        "min_lon_e7": bounds[0],
        "min_lat_e7": bounds[1],
        "max_lon_e7": bounds[2],
        "max_lat_e7": bounds[3],
        "center_lon_e7": bounds[5],
        "center_lat_e7": bounds[6],
    }


def build_metadata(src_meta: dict, keep_name: bool) -> bytes:
    road_fields = {"kind": "String", "kind_detail": "String"}
    if keep_name:
        road_fields["name"] = "String"
    meta = {
        "name": "O Carro Elétrico Streets",
        "description": "Drivable roads and water polygons (z14) derived from Protomaps / OpenStreetMap",
        "type": "baselayer",
        "attribution": src_meta.get(
            "attribution",
            '<a href="https://www.openstreetmap.org/copyright" target="_blank">&copy; OpenStreetMap</a>',
        ),
        "vector_layers": [
            {"id": "roads", "fields": road_fields, "minzoom": TARGET_ZOOM, "maxzoom": TARGET_ZOOM},
            {"id": "water", "fields": {}, "minzoom": TARGET_ZOOM, "maxzoom": TARGET_ZOOM},
        ],
    }
    for key in ("version", "planetiler:osm:osmosisreplicationtime", "planetiler:osm:osmosisreplicationseq"):
        if key in src_meta:
            meta[key] = src_meta[key]
    return json.dumps(meta, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def build_directories(entries: list[tuple[int, int, int, int]]) -> tuple[bytes, bytes]:
    """Devolve (root_dir_gz, leaf_dirs_gz)."""
    root_try = encode_dir(entries)
    if len(root_try) <= ROOT_DIR_LIMIT:
        return root_try, b""
    leaf_size = LEAF_TARGET_ENTRIES
    while True:
        root_entries: list[tuple[int, int, int, int]] = []
        leaf_buf = bytearray()
        for start in range(0, len(entries), leaf_size):
            chunk = entries[start : start + leaf_size]
            gz = encode_dir(chunk)
            root_entries.append((chunk[0][0], 0, len(gz), len(leaf_buf)))
            leaf_buf += gz
        root_gz = encode_dir(root_entries)
        if len(root_gz) <= ROOT_DIR_LIMIT:
            return root_gz, bytes(leaf_buf)
        if leaf_size >= len(entries):
            raise ValueError("diretório raiz PMTiles excede o limite de 16 KiB")
        leaf_size = min(len(entries), leaf_size * 2)


def build_streets_archive(
    src_path: str,
    dst_path: str,
    keep_name: bool = True,
    zoom: int = TARGET_ZOOM,
    min_blobs: int = MIN_BLOBS_DEFAULT,
) -> dict:
    stats = Counter()
    with open(src_path, "rb") as fh:
        hdr = parse_header(fh.read(HEADER_SIZE))
        fh.seek(hdr["meta_off"])
        try:
            src_meta = json.loads(gzip.decompress(fh.read(hdr["meta_len"])).decode("utf-8"))
        except (ValueError, OSError):
            src_meta = {}

        fh.seek(hdr["root_off"])
        root_entries = decode_dir(fh.read(hdr["root_len"]))
        raw_entries: list[tuple[int, int, int, int]] = []
        for tid, run, length, off in root_entries:
            if run == 0:
                fh.seek(hdr["leaf_off"] + off)
                raw_entries.extend(decode_dir(fh.read(length)))
            else:
                raw_entries.append((tid, run, length, off))

        target_entries = clip_runs_to_zoom(raw_entries, zoom)
        if not target_entries:
            raise ValueError(f"nenhum tile no zoom {zoom}")

        # Process each unique source blob once.
        src_blob_map: dict[tuple[int, int], tuple[str, bytes] | None] = {}
        unique_out: dict[str, tuple[int, int]] = {}  # sha256 -> (offset, length)
        data_parts: list[bytes] = []
        data_pos = 0

        coalesced: list[tuple[int, int, int, int]] = []
        addressed = 0
        for tid, run, length, off in target_entries:
            src_key = (off, length)
            if src_key not in src_blob_map:
                fh.seek(hdr["data_off"] + off)
                dec = gzip.decompress(fh.read(length))
                stripped = strip_mvt(dec, keep_name=keep_name)
                if not stripped:
                    src_blob_map[src_key] = None
                    stats["empty_src_blobs"] += 1
                else:
                    digest = hashlib.sha256(stripped).hexdigest()
                    if digest not in unique_out:
                        gz = gzip.compress(stripped, compresslevel=9, mtime=0)
                        unique_out[digest] = (data_pos, len(gz))
                        data_parts.append(gz)
                        data_pos += len(gz)
                    src_blob_map[src_key] = (digest, b"")
            res = src_blob_map[src_key]
            if res is None:
                continue
            digest = res[0]
            out_off, out_len = unique_out[digest]
            addressed += run
            if (
                coalesced
                and coalesced[-1][0] + coalesced[-1][1] == tid
                and coalesced[-1][2] == out_len
                and coalesced[-1][3] == out_off
            ):
                prev_tid, prev_run, prev_len, prev_off = coalesced[-1]
                coalesced[-1] = (prev_tid, prev_run + run, prev_len, prev_off)
            else:
                coalesced.append((tid, run, out_len, out_off))

    if len(unique_out) < min_blobs:
        raise ValueError(f"poucos tiles únicos ({len(unique_out)} < {min_blobs}): extrato incompleto?")

    meta_gz = gzip.compress(build_metadata(src_meta, keep_name), compresslevel=9, mtime=0)
    root_gz, leaf_gz = build_directories(coalesced)
    root_off = HEADER_SIZE
    meta_off = root_off + len(root_gz)
    leaf_off = meta_off + len(meta_gz)
    data_off = leaf_off + len(leaf_gz)

    out_hdr = bytearray(HEADER_SIZE)
    out_hdr[0:7] = b"PMTiles"
    out_hdr[7] = 3
    struct.pack_into(
        "<11Q",
        out_hdr,
        8,
        root_off,
        len(root_gz),
        meta_off,
        len(meta_gz),
        leaf_off,
        len(leaf_gz),
        data_off,
        data_pos,
        addressed,
        len(coalesced),
        len(unique_out),
    )
    out_hdr[96] = 1  # clustered
    out_hdr[97] = COMP_GZIP
    out_hdr[98] = COMP_GZIP
    out_hdr[99] = TILE_TYPE_MVT
    out_hdr[100] = zoom
    out_hdr[101] = zoom
    struct.pack_into(
        "<4iB2i",
        out_hdr,
        102,
        hdr["min_lon_e7"],
        hdr["min_lat_e7"],
        hdr["max_lon_e7"],
        hdr["max_lat_e7"],
        zoom,
        hdr["center_lon_e7"],
        hdr["center_lat_e7"],
    )

    tmp_path = dst_path + ".tmp"
    hasher = hashlib.sha256()
    total = 0
    with open(tmp_path, "wb") as out:
        for chunk in (bytes(out_hdr), root_gz, meta_gz, leaf_gz, *data_parts):
            out.write(chunk)
            hasher.update(chunk)
            total += len(chunk)
    os.replace(tmp_path, dst_path)
    return {
        "bytes": total,
        "sha256": hasher.hexdigest(),
        "addressed": addressed,
        "entries": len(coalesced),
        "contents": len(unique_out),
        "empty_src_blobs": stats["empty_src_blobs"],
    }


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        sys.exit(__doc__)
    info = build_streets_archive(argv[1], argv[2])
    print(
        f"streets_tiles: {info['bytes']} bytes, sha256={info['sha256']}, "
        f"{info['addressed']} tiles ({info['entries']} entries, {info['contents']} unique, "
        f"{info['empty_src_blobs']} empty skipped)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
