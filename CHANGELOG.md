# Changelog

## 0.2.0 – 2026-12-05

- `api.endpoints`: generated methods for all 756 endpoint definitions of the
  FusionSolar app (669 distinct), with the catalog `tools/endpoints.json` and the
  tools to regenerate it.
- `Client.request()`: form data, multipart, extra headers, raw responses,
  absolute URLs.

## 0.1.0 – 2026-12-05

- `devices.signals()`, `devices.statistics_signals()`; verified history ids of
  inverter and battery.
- First version: login with refresh and logout, device history, device list,
  station list, station real-time KPIs, energy balance, generic `get`/`post`.
