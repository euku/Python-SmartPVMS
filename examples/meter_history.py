"""Print the 5-minute meter history of one day.

    SMARTPVMS_USER=... SMARTPVMS_PASSWORD=... python examples/meter_history.py NE=12345678 2026-12-03
"""
import os
import sys
from datetime import date

from smartpvms import MeterSignal, SmartPVMS

dn, day = sys.argv[1], date.fromisoformat(sys.argv[2])
with SmartPVMS(os.environ['SMARTPVMS_USER'], os.environ['SMARTPVMS_PASSWORD'], timezone='Europe/Berlin') as api:
    data = api.devices.history(dn, day, list(MeterSignal))
    rows = zip(*(data.get(s.value, []) for s in MeterSignal))
    print('time', *(s.name.lower() for s in MeterSignal), sep='\t')
    for row in rows:
        print(row[0].time.isoformat(), *(x.value for x in row), sep='\t')
