"""Device endpoints."""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date, datetime, time, tzinfo
from typing import TYPE_CHECKING, Any

from .exceptions import ApiError
from .models import Device, Sample, SignalValue

if TYPE_CHECKING:
    from .client import Client

HISTORY_PATH = '/rest/pvms/web/device/v1/device-history-data'
REAL_KPI_PATH = '/rest/pvms/web/device/v1/device-real-kpi'
SIGNALS_PATH = '/rest/pvms/web/device/v1/device-signals'
STATISTICS_SIGNALS_PATH = '/rest/pvms/web/device/v1/device-statistics-signal'
DEVICE_LIST_PATH ='/rest/neteco/web/config/device/v1/device-list'


def _signal_ids(signals: Iterable[str]) -> list[str]:
    ids = [str(getattr(s, 'value', s)) for s in signals]
    if not ids:
        raise ValueError('at least one signal id is required')
    return ids


def _data(payload: Any, what: str) -> Any:
    if not isinstance(payload, dict) or payload.get('success') is False or 'data' not in payload:
        raise ApiError(f'{what}: unexpected answer', payload=payload,
                       exception_id=payload.get('exceptionId') if isinstance(payload, dict) else None)
    return payload['data']


class Devices:
    def __init__(self, client: Client, tz: tzinfo | None):
        self._c = client
        self._tz = tz

    def history(self, device_dn: str, day: date, signals: Iterable[str]) -> dict[str, list[Sample]]:
        """5-minute history of one device for one day.

        :param device_dn: device id as ``NE=…``
        :param day: the day; the plant's day is meant, any time of it selects the whole day
        :param signals: signal ids, see :mod:`smartpvms.signals`
        :return: samples per signal id, oldest first
        """
        noon = datetime.combine(day, time(12), self._tz)
        if noon.tzinfo is None:
            noon = noon.astimezone()
        params = [('signalIds', s) for s in _signal_ids(signals)]
        params += [('deviceDn', device_dn), ('date', int(noon.timestamp() * 1000)), ('showDst', 'true')]
        data = _data(self._c.get(HISTORY_PATH, params=params), 'device history')
        result: dict[str, list[Sample]] = {}
        for signal_id, series in (data or {}).items():
            items = (series or {}).get('pmDataList') or []
            result[str(signal_id)] = sorted((Sample.from_history(i) for i in items), key=lambda s: s.time)
        return result

    def real_kpi(self, device_dn: str, signals: Iterable[str]) -> dict[str, SignalValue]:
        """Current values of the given signals.

        Takes real-time ids (``1xxxx``, see :meth:`signals`), not history ids.
        """
        params = [('signalIds', s) for s in _signal_ids(signals)] + [('deviceDn', device_dn)]
        data = _data(self._c.get(REAL_KPI_PATH, params=params), 'device real kpi')
        signals_ = (data or {}).get('signals') or {}
        return {str(k): SignalValue.from_real_kpi(str(k), v or {}) for k, v in signals_.items()}

    def statistics_signals(self, device_dn: str) -> list[dict[str, Any]]:
        """History signals the device offers (``id``, ``name``, ``unit``, ``period``, …) as returned by the server."""
        data = _data(self._c.get(STATISTICS_SIGNALS_PATH, params={'deviceDn': device_dn}), 'statistics signals')
        return list((data or {}).get('signalList') or [])

    def signals(self, device_dn: str) -> list[SignalValue]:
        """All real-time signals of a device with id, name, unit and current value.

        Useful to discover the signal ids of a device type.
        """
        data = _data(self._c.get(SIGNALS_PATH, params={'deviceDn': device_dn, 'displayAccessModel': 'true'}),
                     'device signals')
        return [SignalValue.from_real_kpi(str(i.get('id')), i) for i in (data or []) if isinstance(i, dict)]

    def list(self, parent_dn: str, page_size: int = 100) -> list[Device]:
        """Direct children of a station or device (all pages).

        With a station dn this returns the top-level devices (e.g. the dongle);
        pass a device dn to get the devices connected to it.
        """
        devices: list[Device] = []
        page = 1
        while True:
            payload = self._c.get(DEVICE_LIST_PATH, params={
                'conditionParams.parentDn': parent_dn, 'conditionParams.curPage': page,
                'conditionParams.recordperpage': page_size})
            items = _data(payload, 'device list') or []
            devices += [Device.from_api(i) for i in items]
            total = payload.get('total') or 0
            if not items or len(devices) >= total:
                return devices
            page += 1
