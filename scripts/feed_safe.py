"""Third-party JSON files (OSM dumps, umap, MOBI.E, the AmpereArchive status)
read with a size limit: a file far bigger than any real one is refused with
a clear error instead of filling the runner's memory. The limits are loose on
purpose, several times the real sizes."""
import json
import os
import zlib

MB = 1024 * 1024


class TooBig(ValueError):
    pass


def read_capped(path, max_bytes):
    """The file's bytes; TooBig past `max_bytes`."""
    size = os.path.getsize(path)
    if size > max_bytes:
        raise TooBig(f'{path}: {size} bytes, more than {max_bytes}')
    with open(path, 'rb') as fh:
        return fh.read(max_bytes + 1)


def gunzip_capped(raw, max_bytes):
    """Gzip bytes decompressed up to `max_bytes`; TooBig past it."""
    d = zlib.decompressobj(16 + zlib.MAX_WBITS)
    out = d.decompress(raw, max_bytes + 1)
    if len(out) > max_bytes or d.unconsumed_tail:
        raise TooBig(f'gzip expands past {max_bytes} bytes')
    return out


def load_json(path, max_bytes=256 * MB):
    """json.load with a size limit (ValueError, like a bad file, past it)."""
    return json.loads(read_capped(path, max_bytes))
