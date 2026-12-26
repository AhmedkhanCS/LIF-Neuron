# LIF Neuron Project Brief

Build a Leaky Integrate-and-Fire neuron from scratch in Python, using NumPy and Matplotlib only.

The model equation is `tau * dV/dt = -(V - V_rest) + R*I`, simulated with Euler's method. Use these parameters: resting voltage -65 mV, threshold -50 mV, reset voltage -65 mV, resistance 10 Mohm, time constant 10 ms, time step 0.1 ms, refractory period 2 ms, and total time 200 ms.

## Plan

1. Write theory notes with the equation and three worked steps. Add `config.py`, `.gitignore`, and `requirements.txt`.
2. Simulate leak and charging at 1 nA and plot the voltage settling near -55 mV.
3. Simulate spiking, reset, and refractory behavior at 2 nA and plot the voltage.
4. Simulate inputs of 1.0, 1.4, 1.6, 2.0, and 3.0 nA. Add a step pulse and fixed-seed noisy input, and plot firing rate against current.
5. Compare measured firing rate, using the mean spike gap, with `f = 1/(t_ref + tau*ln(RI/(RI - 15 mV)))`. The error should be below 2% above 1.5 nA.
6. Clean the code and finish the plots and README.

## Progress and handoff

The initial setup, theory notes, parameter configuration, and dependency list are complete. Leak/charging simulation is next. `PROGRESS.md` is the running record.

When continuing, read `AGENTS.md` and `PROGRESS.md`, then work on only the next unfinished part. Verify the work, update the progress record, commit it, and push it to `origin main`. Do not force push. When reporting completion, say what the task was and what was done.
