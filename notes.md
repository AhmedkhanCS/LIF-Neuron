# Leaky Integrate-and-Fire Neuron: Day 1 Notes

## Theory

A leaky integrate-and-fire (LIF) neuron models its membrane voltage as a
capacitor that loses charge through a leak and gains charge from input
current. The leak pulls the voltage toward the resting potential. When the
voltage reaches threshold, the model records a spike and resets the voltage.
During the refractory period after a spike, the neuron is held at reset and
cannot fire again.

## Equation and units

The membrane equation is

```text
tau * dV/dt = -(V - V_rest) + R*I
```

Solving for the derivative gives

```text
dV/dt = (-(V - V_rest) + R*I) / tau
```

Forward Euler advances voltage by one time step using the slope at the start
of that step:

```text
V_next = V + dt * (-(V - V_rest) + R*I) / tau
```

Use milliseconds for time, millivolts for voltage, nanoamps for current, and
megaohms for resistance. In these units, `Mohm * nA` is numerically `mV`.
The defaults are `V_rest = -65 mV`, `V_th = -50 mV`, `V_reset = -65 mV`,
`R = 10 Mohm`, `tau = 10 ms`, `dt = 0.1 ms`, `t_ref = 2 ms`, and total time
`200 ms`.

## Three worked Euler steps

For a constant input of `1 nA`, the equilibrium voltage is
`V_rest + R*I = -65 + 10*1 = -55 mV`. Begin at `V = -65 mV` and use
`dt = 0.1 ms`, `tau = 10 ms`.

1. At `t = 0 ms`, the slope is
   `(-(−65 − (−65)) + 10*1) / 10 = 1 mV/ms`.
   Therefore `V(0.1 ms) = -65 + 0.1*1 = -64.9 mV`.
2. At `t = 0.1 ms`, the slope is
   `(-(−64.9 − (−65)) + 10) / 10 = 0.99 mV/ms`.
   Therefore `V(0.2 ms) = -64.9 + 0.1*0.99 = -64.801 mV`.
3. At `t = 0.2 ms`, the slope is
   `(-(−64.801 − (−65)) + 10) / 10 = 0.9801 mV/ms`.
   Therefore `V(0.3 ms) = -64.801 + 0.1*0.9801 = -64.70299 mV`.

Each step moves toward `-55 mV`; the leak reduces the slope as the voltage
approaches that equilibrium.
