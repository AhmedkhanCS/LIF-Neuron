# Project Guide

Build a Leaky Integrate-and-Fire neuron simulation in Python with NumPy and Matplotlib.

## Model

Use the membrane equation

```text
tau * dV/dt = -(V - V_rest) + R*I
```

Advance it with the forward Euler method. Use these defaults:

- Resting voltage: -65 mV
- Spike threshold: -50 mV
- Reset voltage: -65 mV
- Resistance: 10 Mohm
- Membrane time constant: 10 ms
- Time step: 0.1 ms
- Refractory period: 2 ms
- Simulation duration: 200 ms

## Project milestones

1. Record the theory, equation, and three worked Euler steps. Set up the parameters, ignored files, and dependencies.
2. Simulate leak and charging with 1 nA and plot the voltage approaching -55 mV.
3. Simulate spikes, reset, and the refractory period with 2 nA; make a plot.
4. Simulate 1.0, 1.4, 1.6, 2.0, and 3.0 nA. Add a step pulse and fixed-seed noisy input, then plot firing rate against current.
5. Compare measured firing rate, using the mean spike interval, with `f = 1/(t_ref + tau*ln(RI/(RI - 15 mV)))`. Keep the error below 2% for currents above 1.5 nA.
6. Clean up the code and produce final plots and a README.

## Working notes

- Check this file and `PROGRESS.md` when asked to continue. Complete only the next unfinished milestone.
- Run and verify each milestone before recording it as complete.
- Update `PROGRESS.md`, commit the finished work, and push to `origin main` without asking. Never force push.
- Keep project files and progress notes plain and focused on the work.
- When reporting a completed task, state what the current task was and what was done.
