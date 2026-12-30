# Current-Sensing Circuit Simulation

## Objective

To simulate a current-sensing circuit using a shunt resistor and an ideal voltage-controlled voltage source.

## Circuit Parameters

| Parameter | Value |
|---|---:|
| Shunt resistance | 0.1 Ω |
| Amplifier gain | 50 |
| Input current range | 0–0.5 A |
| Maximum output voltage | 2.5 V |

## Working Principle

The shunt resistor converts the input current into a small voltage.

\[
V_{shunt}=I\times R_{shunt}
\]

The amplifier multiplies this voltage by a gain of 50.

\[
V_{out}=I\times0.1\times50
\]

Therefore:

\[
V_{out}=5I
\]

## Simulation Results

At an input current of 0.5 A:

\[
V_{shunt}=0.5\times0.1=0.05V
\]

\[
V_{out}=0.05\times50=2.5V
\]

The DC sweep produced an increasing straight-line output response over the 0–0.5 A input-current range.

## Conclusion

The simulation demonstrated the expected linear relationship between input current and output voltage. The output reached approximately 2.5 V at 0.5 A, matching the theoretical calculation.

**Note:** These are simulation results, not physical hardware measurements.
