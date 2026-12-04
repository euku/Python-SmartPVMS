"""Known signal ids for ``device-history-data`` and ``device-real-kpi``.

Signal ids depend on the device type. Only ids that have been verified against
real devices are listed here. Any other id can be passed as a plain string.
"""

from __future__ import annotations

from enum import Enum


class MeterSignal(str, Enum):
    """Power meter (e.g. DTSU666-H)."""

    ACTIVE_POWER = '30003'
    """Active power in W. Negative values: import from the grid."""
    ACCUMULATED_EXPORT = '30007'
    """Positive active energy in kWh (fed into the grid)."""
    ACCUMULATED_IMPORT = '30008'
    """Reverse active energy in kWh (taken from the grid)."""


class InverterSignal(str, Enum):
    """Residential inverter (e.g. SUN2000-xKTL-M1)."""

    ACTIVE_POWER = '30014'
    """AC output power in kW."""
    INPUT_POWER = '30017'
    """DC input power in kW."""


class BatterySignal(str, Enum):
    """Battery (e.g. LUNA2000)."""

    ACCUMULATED_CHARGE = '30001'
    ACCUMULATED_DISCHARGE = '30002'
    CHARGE_DISCHARGE_POWER = '30005'
    STATE_OF_CHARGE = '30007'
