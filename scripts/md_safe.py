"""Third-party text (NAP, OSM, umap, the operator tracker) in the public
Markdown reports: escaped where it lands, so a name like `[x](https://...)`
or a stray `|` stays text and never becomes a link, markup or a new column.
network_news.py has its own copy of the same rules for the news page."""
import html
import re

_CTRL = re.compile(r'[\x00-\x1f\x7f​-‏‪-‮⁦-⁩﻿]')
_MD = re.compile(r'([\\`*_\[\]<>#!~])')
# GFM also turns bare https://... and www.... into links. An escaped `:` or
# `.` shows the same but is no longer a link. (A bare a@b.pt still becomes a
# mailto: link, whatever is escaped: it opens a mail client, not a site.)
_AUTOLINK = re.compile(r'(?i)(?<=[a-z0-9])(:)(?=//)|(?<=\bwww)(\.)')


def _line(v):
    return ' '.join(_CTRL.sub(' ', str(v if v is not None else '')).split())


def md_cell(v, empty='—', limit=None):
    """Plain text in a table cell or a sentence."""
    s = _line(v)
    if limit:
        s = s[:limit]
    s = _MD.sub(r'\\\1', s).replace('|', '\\|')
    return _AUTOLINK.sub(lambda m: '\\' + m.group(0), s) or empty


def md_code(v, empty='—'):
    """Text inside `backticks`: no backtick or pipe can close it early."""
    return _line(v).replace('`', '').replace('|', '/') or empty


# HTML's and Markdown's special characters, and the `:`/`.` GFM needs to link a
# bare URL.
_MD_IN_HTML = re.compile(r'[&<>"\'\\`*_\[\]#!~|]|(?i:(?<=[a-z0-9]):(?=//))|(?i:(?<=\bwww)\.)')


def html_md(v, empty='?'):
    """Text for HTML that is also published as Markdown (FACTS_HTML, on the
    site and in facts.md): the Markdown characters go as numeric entities,
    which both show as the character and neither reads as markup."""
    def entity(m):
        c = m.group(0)
        e = html.escape(c)
        return e if e != c else f'&#{ord(c)};'
    return _MD_IN_HTML.sub(entity, _line(v)) or empty


def facts_md(facts_html):
    """FACTS_HTML as the text of facts.md: no tags, and `<` stays `&lt;`, so
    text that was escaped can't become a tag again."""
    return re.sub(r'<[^>]+>', '', facts_html).replace('&gt;', '>')
