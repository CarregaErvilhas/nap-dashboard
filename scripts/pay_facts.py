"""How you pay at a charger, as three facts that are never merged:

  tpa  a bank card terminal at the charger   'yes' | 'no' | 'ask'
  qr   a QR code to start and pay            'yes' | 'no' | 'ask'
  nc   you can pay without a contract        True

The NAP cannot tell the first two apart: operators use `creditCard`, `debitCard`, `nfc`
and `pinpad` for a card typed on a web page too. OpenStreetMap can (`payment:cards` =
terminal, `payment:qr_code` = QR code), and its mappers write `payment:cards` like this:

  yes             seen there, or the NAP lists cards and the operator is a reliable one
  no              the default: no terminal is known, not "someone looked and found none"
  no + `fixme`    the NAP lists cards, but that needs checking on site

So 'no' reads "none known", and it is 'ask' instead when there is an open question (the
"Por confirmar" page) or the NAP lists a card: the rule above, for the sites that have
no fixme yet. Except at a site for customers only (`access=customers`): dozens of slow
sockets at hotels are declared with `creditCard`, wrongly, and nobody is to be sent to
look, so there the NAP's card says nothing. Only the fixmes are questions of that page and of the trip game: nothing
here adds one. When someone answers, the tag is fixed and the fixme goes, and the fact
changes here by itself.
"""
from to_confirm import tasks_of

ASKS = ('card', 'terminal', 'qr')   # the codes of to_confirm.TASKS about these facts
NAP_CARD = {'creditCard', 'debitCard', 'nfc', 'pinpad'}


def pay_asks(fixmes):
    """Which of ASKS the fixmes of a site ask, in that order."""
    known = {t for f in fixmes or () for t in tasks_of(f)}
    return [c for c in ASKS if c in known]


def _fact(value, asked):
    return 'yes' if value is True else 'ask' if asked else 'no' if value is False else None


def facts(site):
    """{tpa, qr, nc} of a site of the network model; what nobody knows is left out."""
    site = site or {}
    osm, nap = site.get('osm') or {}, set(site.get('payment') or ())
    asks = set(osm.get('payAsks') or ())
    nap_card = bool(NAP_CARD & nap) and osm.get('access') != 'customers'
    no_contract = nap_card or 'website' in nap or any(
        (p.get('opc') or {}).get('AD_HOC_PAYMENT') for p in site.get('points') or ())
    out = {'tpa': _fact(osm.get('cards'), nap_card or asks & {'card', 'terminal'}),
           'qr': _fact(osm.get('qr'), 'qr' in asks), 'nc': no_contract}
    return {k: v for k, v in out.items() if v}
