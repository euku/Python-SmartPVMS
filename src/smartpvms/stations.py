"""Station (plant) endpoints."""

from __future__ import annotations

from datetime import date, datetime, time, tzinfo
from enum import IntEnum
from typing import TYPE_CHECKING, Any

from .devices import _data
from .models import Station

if TYPE_CHECKING:
    from .client import Client

STATION_LIST_PATH = '/rest/pvms/web/station/v1/station/station-list'
STATION_REAL_KPI_PATH = '/rest/pvms/web/station/v1/overview/station-real-kpi'
ENERGY_BALANCE_PATH = '/rest/pvms/web/station/v1/overview/energy-balance'


class TimeDim(IntEnum):
    """Resolution of :meth:`Stations.energy_balance`."""

    DAY = 2
    """One day in 5-minute steps."""
    MONTH = 4
    """One month in daily steps."""


class Stations:
    def __init__(self, client: Client, tz: tzinfo | None):
        self._c = client
        self._tz = tz

    def list(self, page_size: int = 100) -> list[Station]:
        """All stations the account can see."""
        stations: list[Station] = []
        page = 1
        while True:
            data = _data(self._c.post(STATION_LIST_PATH, json={
                'curPage': page, 'pageSize': page_size, 'gridConnectedTime': '', 'queryTime': _now_ms(),
                'timeZone': _offset_hours(datetime.now(self._tz).astimezone(self._tz)),
                'sortId': 'createTime', 'sortDir': 'DESC', 'supportMDevice': 1}), 'station list')
            items = (data or {}).get('list') or []
            stations += [Station.from_api(i) for i in items]
            total = (data or {}).get('total') or 0
            if not items or len(stations) >= total:
                return stations
            page += 1

    def real_kpi(self, station_dn: str) -> dict[str, Any]:
        """Current station KPIs (power, day/month/total energy, …) as returned by the server."""
        return _data(self._c.get(STATION_REAL_KPI_PATH, params={'stationDn': station_dn}), 'station real kpi')

    def energy_balance(self, station_dn: str, day: date, time_dim: TimeDim = TimeDim.DAY) -> dict[str, Any]:
        """Energy balance chart data (production, consumption, grid, battery) as returned by the server."""
        midnight = datetime.combine(day, time(0), self._tz)
        if midnight.tzinfo is None:
            midnight = midnight.astimezone()
        params = {'stationDn': station_dn, 'timeDim': int(time_dim),
                  'queryTime': int(midnight.timestamp() * 1000), 'timeZone': _offset_hours(midnight),
                  'timeZoneStr': getattr(midnight.tzinfo, 'key', None) or str(midnight.tzinfo),
                  'dateStr': day.strftime('%Y-%m-%d 00:00:00')}
        return _data(self._c.get(ENERGY_BALANCE_PATH, params=params), 'energy balance')


def _now_ms() -> int:
    return int(datetime.now().timestamp() * 1000)


def _offset_hours(dt: datetime) -> float | int:
    hours = dt.utcoffset().total_seconds() / 3600 if dt.utcoffset() is not None else 0
    return int(hours) if hours == int(hours) else hours
