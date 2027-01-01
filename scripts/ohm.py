"""Expected electrical power from voltage and current (Ohm's law). Stdlib only."""
import math


def _num(val):
    try:
        v = float(val)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def expected_power(v, i, mode):
    """Expected electrical power (W): sqrt(3)*V*I for mode3AC3p, else V*I."""
    v, i = _num(v), _num(i)
    if v is None or i is None or v <= 0 or i <= 0:
        return None
    if str(mode or '').strip() == 'mode3AC3p':
        return math.sqrt(3) * v * i
    return v * i
