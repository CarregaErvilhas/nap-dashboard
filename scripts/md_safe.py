"""Third-party text (NAP, OSM, umap, the operator tracker) in the public
Markdown reports: escaped where it lands, so a name like `[x](https://...)`
or a stray `|` stays text and never becomes a link, markup or a new column.
network_news.py has its own copy of the same rules for the news page."""
import re

_CTRL = re.compile(r'[\x00-\x1f\x7f​-‏‪-‮⁦-⁩﻿]')
_MD = re.compile(r'([\\`*_\[\]<>#!~])')


def _line(v):
    return ' '.join(_CTRL.sub(' ', str(v if v is not None else '')).split())


def md_cell(v, empty='—', limit=None):
    """Plain text in a table cell or a sentence."""
    s = _line(v)
    if limit:
        s = s[:limit]
    return _MD.sub(r'\\\1', s).replace('|', '\\|') or empty


def md_code(v, empty='—'):
    """Text inside `backticks`: no backtick or pipe can close it early."""
    return _line(v).replace('`', '').replace('|', '/') or empty
