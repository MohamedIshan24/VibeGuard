# AFE Component Tolerance Analysis

## Simulation settings

- Nominal resistors: 21.5 kΩ
- Nominal capacitors: C1 = 22 nF, C2 = 10 nF
- Resistor tolerance: ±1%
- Capacitor tolerance: ±5%
- Nominal cutoff frequency: 522 Hz

## Results

| Test case | R1/R2 | C1 | C2 | Cutoff frequency |
|---|---:|---:|---:|---:|
| Nominal | 21.5 kΩ | 22 nF | 10 nF | 522 Hz |
| All minimum | 21.285 kΩ | 20.9 nF | 9.5 nF | 554 Hz |
| All maximum | 21.715 kΩ | 23.1 nF | 10.5 nF | 492 Hz |
| Mixed 1 | 21.285 kΩ | 23.1 nF | 10.5 nF | 502 Hz |
| Mixed 2 | 21.715 kΩ | 20.9 nF | 9.5 nF | Approximately 543.5 Hz |

## Observations

The simulated cutoff frequency changes with resistor and capacitor tolerances.

- Highest measured cutoff frequency: 554 Hz.
- Lowest measured cutoff frequency: 492 Hz.
- Total measured variation: 62 Hz.

The results demonstrate the effect of component tolerances on the simulated AFE low-pass filter response.

## Simulation limitations

These results are from circuit simulation and are not physical hardware measurements.