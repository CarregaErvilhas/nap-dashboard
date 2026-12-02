import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xml_safe import safe_parse_xml  # noqa: E402

xs = 'http://www.w3.org/2001/XMLSchema'

def extract(path, names):
    tree = safe_parse_xml(path)
    out = {}
    for el in tree.iter('{%s}simpleType' % xs):
        name = el.get('name')
        if name in names:
            vals = []
            for e in el.iter('{%s}enumeration' % xs):
                vals.append(e.get('value'))
            out[name] = vals
    return out

wanted = {
    'energyInfrastructure': [
        'AuthenticationAndIdentificationEnum',
        'ChargingModeEnum',
        'ChargingPointUsageTypeEnum',
        'ConnectorFormatTypeEnum',
        'ConnectorTypeEnum',
        'PricingPolicyEnum',
        'RefillPointStatusEnum',
        'ElectricEnergySourceTypeEnum',
    ],
    'facilities': [
        'MeansOfPaymentEnum',
    ],
}

for f, names in wanted.items():
    res = extract(f'assets/schemas/{f}.xsd', names)
    for n, v in res.items():
        print(f'== {f}.{n} ==')
        print(', '.join(v))
        print()