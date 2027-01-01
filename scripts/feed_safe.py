"""Third-party JSON files (OSM dumps, umap, MOBI.E, the AmpereArchive status)
read with a size limit: a file far bigger than any real one is refused with
a clear error instead of filling the runner's memory. The limits are loose on
purpose, several times the real sizes."""
import http.client
import json
import os
import zlib

MB = 1024 * 1024
MAX_GZIP_MEMBERS = 64


class TooBig(ValueError):
    pass


def read_capped(path, max_bytes):
    """The file's bytes; TooBig past `max_bytes`."""
    size = os.path.getsize(path)
    if size > max_bytes:
        raise TooBig(f'{path}: {size} bytes, more than {max_bytes}')
    with open(path, 'rb') as fh:
        return fh.read(max_bytes + 1)


def read_http_capped(resp, url, max_bytes):
    """Read up to `max_bytes` from an HTTP response; TooBig past the limit,
    http.client.IncompleteRead if unread declared Content-Length bytes remain."""
    body = resp.read(max_bytes + 1)
    if len(body) > max_bytes:
        raise TooBig(f'{url}: response exceeds {max_bytes} bytes')
    remaining = getattr(resp, 'length', None)
    if isinstance(remaining, int) and not isinstance(remaining, bool) and remaining > 0:
        raise http.client.IncompleteRead(body, remaining)
    return body


def gunzip_capped(raw, max_bytes):
    """Gzip bytes decompressed up to `max_bytes` in all, every member of the
    file (gzip allows several back to back); TooBig past it, ValueError for a
    file cut short."""
    out = bytearray()
    for _ in range(MAX_GZIP_MEMBERS):
        d = zlib.decompressobj(16 + zlib.MAX_WBITS)
        out += d.decompress(raw, max_bytes + 1 - len(out))
        if len(out) > max_bytes or d.unconsumed_tail:
            raise TooBig(f'gzip expands past {max_bytes} bytes')
        if not d.eof:
            raise ValueError('gzip file is truncated')
        # gzip -c, tar and some servers pad the end with zero bytes.
        raw = d.unused_data.lstrip(b'\0')
        if not raw:
            return bytes(out)
    # Each member copies the rest of the input: thousands of tiny members
    # would cost time in proportion to their square. Real files have one.
    raise ValueError(f'gzip file has more than {MAX_GZIP_MEMBERS} members')


def load_json(path, max_bytes=256 * MB):
    """json.load with a size limit (ValueError, like a bad file, past it)."""
    return json.loads(read_capped(path, max_bytes))


def clip_text(value, max_len):
    """Cap a third-party free-text string at `max_len` characters.

    Normal strings within the limit pass through unchanged so real data does
    not churn; non-strings, empty strings and NUL-only values return None."""
    if not isinstance(value, str) or not value:
        return None
    if '\x00' in value:
        value = value.replace('\x00', '')
        if not value:
            return None
    if len(value) <= max_len:
        return value
    return value[:max_len].rstrip() or None


def fit_text(value, max_len):
    """Keep a structured third-party string only when it fits within `max_len`.

    Used for encoded schedules, URLs, phones and token lists where truncating
    mid-value would corrupt syntax or meaning."""
    if not isinstance(value, str) or not value:
        return None
    if '\x00' in value:
        value = value.replace('\x00', '')
        if not value:
            return None
    return value if len(value) <= max_len else None
