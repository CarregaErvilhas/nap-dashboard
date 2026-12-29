"""Shared text normalization helpers (stdlib-only)."""
import re
import unicodedata

_NON_ALNUM = re.compile(r'[^a-z0-9]')
_NON_ALNUM_RUN = re.compile(r'[^a-z0-9]+')
_COMBINING = re.compile(r'[\u0300-\u036f]')
_LEGAL_SUFFIXES = re.compile(r'\b(lda|s a|sa|ltd|unipessoal|sociedade)\b')


def norm_key(s):
    """Lowercase ASCII alphanumeric key: "Alpitronic HYC_300" -> "alpitronichyc300"."""
    return _NON_ALNUM.sub('', ('' if s is None else str(s)).lower())


def norm_ascii(s):
    """Strip whitespace and accents, then keep lowercase ASCII alphanumerics."""
    text = str(s or '').lower().strip()
    text = unicodedata.normalize('NFD', text)
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return _NON_ALNUM_RUN.sub('', text)


def norm_legal_name(name):
    """Match assets/site/operators.js norm(): fold accents and drop legal suffixes."""
    text = unicodedata.normalize('NFD', str(name or ''))
    text = _COMBINING.sub('', text).lower()
    text = _NON_ALNUM_RUN.sub(' ', text)
    return _LEGAL_SUFFIXES.sub(' ', text).replace(' ', '')
