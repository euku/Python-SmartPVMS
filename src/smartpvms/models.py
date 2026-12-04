"""Typed results. Every object keeps the server's raw dict in ``raw``."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any

_INVALID = {None, '', '-', '--', 'N/A', 'null', 'None'}


def to_float(value: Any) -> float | None:
    """Convert a server value to float. Placeholders and overflow markers become ``None``."""
    if value in _INVALID:
        return None
    try:
        f = float(value)
    except (TypeError, ValueError):
        return None
    # Huawei marks missing values with Double.MAX_VALUE (1.7976931348623157E308)
    if f != f or abs(f) > 1e300:
        return None
    return f


@dataclass(frozen=True)
class Sample:
    """One value of a time series.

    ``time`` is the start of the period, timezone-aware. Its offset is the one
    the server reports for that sample (``timeZoneOffset`` + ``dstOffset``),
    so it is the local time of the plant.
    """

    time: datetime
    value: float | None
    period: int | None = None
    """Length of the period in seconds (300 for 5-minute data)."""
    raw: dict[str, Any] = field(default_factory=dict, repr=False, compare=False)

    @classmethod
    def from_history(cls, item: dict[str, Any]) -> Sample:
        start = item['startTime']
        # startTime is in seconds; guard against milliseconds anyway
        ts = start / 1000 if start > 10**11 else start
        tz_min = item.get('timeZoneOffset')
        dst_min = item.get('dstOffset') or 0
        if tz_min is not None:
            tz = timezone(timedelta(minutes=int(float(tz_min)) + int(float(dst_min))))
        else:
            tz = timezone.utc
        period = item.get('period')
        return cls(time=datetime.fromtimestamp(ts, tz), value=to_float(item.get('counterValue')),
                   period=int(period) if period not in _INVALID else None, raw=item)


@dataclass(frozen=True)
class SignalValue:
    """A real-time value of one signal."""

    id: str
    name: str | None
    value: Any
    unit: str | None
    raw: dict[str, Any] = field(default_factory=dict, repr=False, compare=False)

    @property
    def float_value(self) -> float | None:
        return to_float(self.value)

    @classmethod
    def from_real_kpi(cls, signal_id: str, item: dict[str, Any]) -> SignalValue:
        return cls(id=str(item.get('id', signal_id)), name=item.get('name'),
                   value=item.get('realValue', item.get('value')), unit=item.get('unit'), raw=item)


@dataclass(frozen=True)
class Station:
    dn: str
    name: str | None
    raw: dict[str, Any] = field(default_factory=dict, repr=False, compare=False)

    @classmethod
    def from_api(cls, item: dict[str, Any]) -> Station:
        return cls(dn=item['dn'], name=item.get('name') or item.get('stationName'), raw=item)


@dataclass(frozen=True)
class Device:
    dn: str
    name: str | None
    type_id: int | None
    """``mocId`` of the device type."""
    type_name: str | None = None
    """e.g. ``Dongle``, ``Inverter``, ``Meter``, ``Battery``."""
    status: str | None = None
    has_children: bool = False
    raw: dict[str, Any] = field(default_factory=dict, repr=False, compare=False)

    @classmethod
    def from_api(cls, item: dict[str, Any]) -> Device:
        type_id = item.get('mocId', item.get('typeId'))
        return cls(dn=item['dn'], name=item.get('name'),
                   type_id=int(type_id) if type_id not in _INVALID else None,
                   type_name=item.get('mocTypeName'), status=item.get('deviceStatus') or item.get('status'),
                   has_children=bool(item.get('isExpandable') or item.get('hasChild')), raw=item)
