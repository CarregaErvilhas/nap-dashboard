"""Which site ids are private: the result of drop_private.py, for the steps that
read the archive (it has every site the NAP ever published). Stdlib only.

Usage: python scripts/private_sites.py data/archive_stats.json
Succeeds when those statistics were made without the sites that are private now
(refresh.yml deletes them otherwise, before it computes new ones).
"""
import hashlib
import json
import sys

PRIVATE = 'data/private_sites.json'


class Private:
    """`sid in private`, for a site id of the NAP or of the archive.

    `ids`: the NAP ids that are private now. `codes`: their codes, and the ones OSM
    has on private chargers the NAP dropped. By code it still finds a site that left
    the NAP, and its id from before the operator prefix (GDM-00060, now
    GLP-GDM-00060). MOBI- is part of the code: MOBI-FIG-00002 is not FIG-00002."""

    def __init__(self, ids=(), codes=()):
        self.ids, self.codes = frozenset(ids), frozenset(codes)

    def __contains__(self, sid):
        sid = str(sid)
        return (sid in self.ids or sid in self.codes
                or (not sid.startswith('MOBI-') and sid.partition('-')[2] in self.codes))

    def key(self):
        """Changes when the set does. Without the OSM ids: the archive has none."""
        names = sorted(i for i in self.ids if not i.startswith('OSM-')) + ['|'] + sorted(self.codes)
        return hashlib.sha256('\n'.join(names).encode()).hexdigest()[:16]


def load(path=PRIVATE):
    """Raises without the file: a step after drop_private.py must not run alone."""
    with open(path, encoding='utf-8') as fh:
        d = json.load(fh)
    return Private(d['ids'], d['codes'])


def of_model(model):
    """From the network model; one from before these keys has none."""
    return Private(model.get('private') or (), model.get('privateCodes') or ())


def main(path):
    try:
        with open(path, encoding='utf-8') as fh:
            return 0 if json.load(fh).get('private') == load().key() else 1
    except (OSError, ValueError, KeyError):
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
