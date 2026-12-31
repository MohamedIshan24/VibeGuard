# INA180A2 Current-Sense Amplifier Simulation

## Objective

Simulate current measurement using the Texas Instruments INA180A2 current-sense amplifier model.

## Circuit Configuration

| Parameter | Value |
|---|---:|
| Amplifier | INA180A2 |
| Amplifier gain | 50 V/V |
| Shunt resistance | 0.1 Ω |
| Current range | 0–500 mA |
| Supply voltage | 5 V |
| Load resistance | 10 kΩ |

## Simulation Method

A DC sweep was performed by varying the input current from 0 A to 0.5 A. The amplifier output voltage was monitored.

## Expected Output

The theoretical output is:

\[
V_{OUT}=I \times R_{SHUNT}\times Gain
\]

At 500 mA:

\[
V_{OUT}=0.5\times0.1\times50=2.5V
\]

## Simulation Result

The KiCad simulation using the TI INA180A2 SPICE model produced an output of approximately 2.5 V at 500 mA, matching the theoretical result.

## Engineering Significance

The circuit demonstrates how a dedicated current-sense amplifier can convert a small shunt voltage into a measurable output voltage.

At 500 mA, the shunt voltage is 50 mV and the shunt power dissipation is 25 mW.

## Simulation Files

- `ina180a2_dc_sweep.png` — DC sweep output.
- `ina180a2_current_sense_schematic.pdf` — Circuit schematic.

## Limitations

This result is based on a manufacturer-provided SPICE model. It is a simulation result, not a physical hardware measurement.