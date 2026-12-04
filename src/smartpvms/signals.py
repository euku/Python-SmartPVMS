"""Known signal ids.

There are two sets of ids:

- **history ids** (``3xxxx``) for :meth:`Devices.history`. The ids a device
  supports are listed by ``device-statistics-signal`` (see
  :meth:`Devices.statistics_signals`); more ids may answer as well.
- **real-time ids** (``1xxxx``) for :meth:`Devices.real_kpi`. :meth:`Devices.signals`
  lists them with names and units.

Ids depend on the device type. The ids below were verified with a SUN2000-xKTL-M1
inverter, a LUNA2000 battery and a DTSU666-H meter. Any other id can be passed
as a plain string.
"""

from __future__ import annotations

from enum import Enum


class MeterSignal(str, Enum):
    """Power meter, history ids."""

    ACTIVE_POWER = '30003'
    """Active power in W. Negative: import from the grid."""
    ACCUMULATED_EXPORT = '30007'
    """Positive active energy in kWh (fed into the grid)."""
    ACCUMULATED_IMPORT = '30008'
    """Reverse active energy in kWh (taken from the grid)."""


class InverterSignal(str, Enum):
    """Residential inverter, history ids."""

    ACTIVE_POWER = '30014'
    """AC output power in kW."""
    DAILY_ENERGY = '30016'
    """AC energy of the day so far in kWh."""
    INPUT_POWER = '30017'
    """DC input power in kW."""
    TOTAL_YIELD = '30018'
    """Accumulated AC energy in kWh."""
    TOTAL_DC_ENERGY = '30026'
    """Accumulated DC energy in kWh (gaps at night; MPPT_1 + MPPT_2 has none)."""
    MPPT_1_DC_ENERGY = '32001'
    """Accumulated DC energy of MPPT 1 in kWh."""
    MPPT_2_DC_ENERGY = '32002'
    """Accumulated DC energy of MPPT 2 in kWh."""


class BatterySignal(str, Enum):
    """Battery, history ids."""

    DAILY_CHARGE = '30001'
    """Energy charged today in kWh."""
    DAILY_DISCHARGE = '30002'
    """Energy discharged today in kWh."""
    CHARGE_DISCHARGE_POWER = '30005'
    """Power in kW. Positive: charging, negative: discharging."""
    VOLTAGE = '30006'
    """Battery voltage in V."""
    STATE_OF_CHARGE = '30007'
    """State of charge in %."""
