# LIF Neuron Project Instructions

## Project

Build a Leaky Integrate-and-Fire neuron from scratch using Python, NumPy, and Matplotlib only.

Equation: `tau * dV/dt = -(V - V_rest) + R*I`, simulated with Euler's method.

Parameters: `V_rest = -65 mV`, `V_th = -50 mV`, `V_reset = -65 mV`, `R = 10 Mohm`, `tau = 10 ms`, `dt = 0.1 ms`, refractory period `= 2 ms`, total time `= 200 ms`.

## Six-day plan

1. Day 1: `notes.md` (theory, equation, three worked steps), `config.py`, `.gitignore`, `requirements.txt`.
2. Day 2: simulate leak and charging at 1 nA; plot voltage leveling near -55 mV.
3. Day 3: simulate spiking, reset, and refractory period at 2 nA; plot.
4. Day 4: simulate 1.0, 1.4, 1.6, 2.0, and 3.0 nA; add step pulse and fixed-seed noisy input; plot firing rate versus current.
5. Day 5: compare with `f = 1/(t_ref + tau*ln(RI/(RI - 15 mV)))` using mean spike gap; error under 2% above 1.5 nA.
6. Day 6: clean code, final plots, and `README.md`.

## Workflow

- When the user says "next step", read this file and `PROGRESS.md`, then do only the next day.
- Run and verify the work before committing; fix failures first.
- Update `PROGRESS.md`, commit as `Day N: short description`, and push to `origin main` without asking. Never force push.
- Reply in five lines or fewer with what was done, the test result, and the commit hash.
