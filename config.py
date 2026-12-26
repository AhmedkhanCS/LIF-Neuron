"""Default parameters for the leaky integrate-and-fire neuron.

Units are milliseconds, millivolts, nanoamps, and megaohms. With these
units, MOhm * nA is numerically equal to mV.
"""

V_REST_MV = -65.0
V_THRESHOLD_MV = -50.0
V_RESET_MV = -65.0
RESISTANCE_MOHM = 10.0
TAU_MS = 10.0
DT_MS = 0.1
REFRACTORY_MS = 2.0
TOTAL_TIME_MS = 200.0

