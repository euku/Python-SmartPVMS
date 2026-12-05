# Python-SmartPVMS

Unofficial Python client for the **SmartPVMS** API, the backend that the
FusionSolar mobile app and web portal talk to.

> **Disclaimer:** This project is not affiliated with, endorsed by or
> connected to Huawei. "Huawei" and "FusionSolar" are trademarks of their
> respective owners. The API is undocumented and may change at any time.
> Use it only with your own account and plants.

## Why

The official *Northbound* API offers only a small, rate-limited subset of the
data, and it has gaps: since December 2026, for example, its 5-minute history
of the power meter no longer contains the imported energy
(`reverse_active_cap`). The app and the web portal still show these values.
This library uses the same API as the app, so it returns the same data.

## Install

```sh
pip install git+https://github.com/euku/Python-SmartPVMS
```

Or add it as a git submodule and put `src/` on the Python path.

## Usage

```python
from datetime import date
from smartpvms import SmartPVMS, MeterSignal

with SmartPVMS('user', 'password', timezone='Europe/Berlin') as api:
    station = api.stations.list()[0]
    for dev in api.devices.list(station.dn):
        print(dev.type_name, dev.dn, dev.status)

    series = api.devices.history('NE=12345678', date(2026, 12, 3),
                                 [MeterSignal.ACCUMULATED_IMPORT, MeterSignal.ACTIVE_POWER])
    for sample in series[MeterSignal.ACCUMULATED_IMPORT]:
        print(sample.time, sample.value)   # 2026-12-03 00:00:00+01:00 1234.56
```

Use the credentials of your normal FusionSolar account (the one you log in
with in the app). Northbound API accounts are rejected.

Station and device ids (`NE=…`) differ from the ids of the Northbound API.
Get them from `stations.list()` and `devices.list()`.

## What is covered

| Method | Endpoint | Status |
|---|---|---|
| `login()`, `refresh()`, `logout()` | `/rest/neteco/appauthen/v1/smapp/app/token` | tested |
| `devices.history(dn, day, signals)` | `/rest/pvms/web/device/v1/device-history-data` | tested |
| `devices.list(parent_dn)` | `/rest/neteco/web/config/device/v1/device-list` | tested |
| `devices.statistics_signals(dn)` | `/rest/pvms/web/device/v1/device-statistics-signal` | tested |
| `devices.signals(dn)` | `/rest/pvms/web/device/v1/device-signals` | tested |
| `devices.real_kpi(dn, signals)` | `/rest/pvms/web/device/v1/device-real-kpi` | experimental |
| `stations.list()` | `/rest/pvms/web/station/v1/station/station-list` | tested |
| `stations.real_kpi(dn)` | `/rest/pvms/web/station/v1/overview/station-real-kpi` | tested |
| `stations.energy_balance(dn, day, time_dim)` | `/rest/pvms/web/station/v1/overview/energy-balance` | tested |

### All endpoints of the app

`api.endpoints` has one method per HTTP endpoint of the FusionSolar app (756
methods, 669 distinct endpoints in 20 groups, generated from the app). Names
are the app's method names in snake_case; obfuscated names are replaced by the
last path segments. Each docstring shows the HTTP method, path, the app's
return type and, where known, the fields of the request body. The methods return
the decoded JSON (downloads: the raw `requests.Response`).

```python
api.endpoints.app.query_one_station_real_kpi(params={'stationDn': station.dn})
api.endpoints.app.query_station_energy_flow(params={'stationDn': station.dn})
api.endpoints.app.query_station_kpi_data(station_dn=station.dn)

from smartpvms import ENDPOINTS          # (group, method, http method, path)
[e for e in ENDPOINTS if 'alarm' in (e[3] or '')]
```

Most of these endpoints are **untested**, and some of them **change settings
of your plant or account** (`set-signal`, `delete`, `PUT`, …). Read the path
before calling a method you do not know.

The layer is generated with `tools/extract_endpoints.py` (from the JADX output
of the app) and `tools/generate_endpoints.py`; the catalog is
`tools/endpoints.json`. See the docstring of `tools/extract_endpoints.py` to
regenerate it for a new app version.

### Any URL

Any other path can be called with the logged-in session:

```python
api.get('/rest/pvms/web/station/v1/overview/energy-flow', params={'stationDn': station.dn})
api.post('/rest/…', json={...})
```

### Signal ids

There are two sets of ids:

- **History ids** (`3xxxx`) for `devices.history()`. `devices.statistics_signals(dn)`
  lists the ones a device offers.
- **Real-time ids** (`1xxxx`) for `devices.real_kpi()`. `devices.signals(dn)` lists
  them with names, units and current values.

`smartpvms.signals` has the verified history ids of meter, inverter and battery
(`MeterSignal`, `InverterSignal`, `BatterySignal`). Other ids work too; pass
them as strings.

## Session handling

- Logs in on first use and switches to the region server the login names.
- On an expired session it renews once with the refresh token, then with the
  password.
- A rejected password login is **never retried**: repeated failures can lead
  to a captcha (`VerificationRequired`) or a locked account.
- The server limits the number of sessions per account. Reuse one client and
  call `logout()` (or use `with`) when done.

## Errors

`LoginError` (with `exception_id` from the server), `VerificationRequired`,
`SessionExpired`, `ApiError` (with `status_code`, `exception_id`, `payload`). All
derive from `SmartPVMSError`. Tokens are removed from exception payloads.

## Development

```sh
PYTHONPATH=src:tests python -m unittest discover -s tests
```

The tests run offline against a fake HTTP session.

## License

MIT
