"""Unofficial Python client for the SmartPVMS API used by the FusionSolar app.

Not affiliated with or endorsed by Huawei.
"""

from __future__ import annotations

from datetime import tzinfo
from zoneinfo import ZoneInfo

import requests

from .client import DEFAULT_HOST, Client
from .devices import Devices
from .exceptions import ApiError, LoginError, SessionExpired, SmartPVMSError, VerificationRequired
from .models import Device, Sample, SignalValue, Station
from .signals import BatterySignal, InverterSignal, MeterSignal
from .stations import Stations, TimeDim

__version__ = '0.1.0'

__all__ = [
    'SmartPVMS', 'Client', 'Devices', 'Stations', 'TimeDim',
    'Sample', 'SignalValue', 'Station', 'Device',
    'MeterSignal', 'InverterSignal', 'BatterySignal',
    'SmartPVMSError', 'LoginError', 'VerificationRequired', 'SessionExpired', 'ApiError',
]


class SmartPVMS(Client):
    """Client with grouped endpoints.

    :param timezone: time zone of the plant (IANA name or tzinfo). Used to turn
        a day into the timestamps the server expects. Defaults to the system's
        local time zone.

    Example::

        from datetime import date
        from smartpvms import SmartPVMS, MeterSignal

        with SmartPVMS(user, password, timezone='Europe/Berlin') as api:
            series = api.devices.history('NE=12345678', date(2026, 12, 3),
                                         [MeterSignal.ACCUMULATED_IMPORT])
    """

    def __init__(self, username: str, password: str, *, timezone: str | tzinfo | None = None,
                 host: str = DEFAULT_HOST, client_id: str | None = None, timeout: float = 30.0,
                 session: requests.Session | None = None):
        super().__init__(username, password, host=host, client_id=client_id, timeout=timeout, session=session)
        self.timezone = ZoneInfo(timezone) if isinstance(timezone, str) else timezone
        self.devices = Devices(self, self.timezone)
        self.stations = Stations(self, self.timezone)
