"""Synthetic fixed-width decoding check, not a real-data validation."""
from decimal import Decimal
import json
from pathlib import Path
layout=json.loads(Path(__file__).with_name('sigma-fields.json').read_text())
def exact_factor(record):
    if len(record)!=247:raise ValueError('Expected public-use 247-byte record')
    field=record[94:99]
    if not field.isdigit():raise ValueError('Invalid field29')
    return Decimal(field)/100
record=' '*94+'01250'+' '*(247-99)
assert exact_factor(record)==Decimal('12.50')
assert Decimal(record[94:99])/exact_factor(record)==100
print('Synthetic decoding passed; real rows remain untested')
