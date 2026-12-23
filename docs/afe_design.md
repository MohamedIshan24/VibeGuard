\# VibeGuard — Analog Front-End Design



\## 1. Purpose



The Analog Front-End (AFE) prepares vibration and current signals for digital processing.



The simulated signal chain includes:

\- Sensor signal model

\- Amplification

\- Anti-aliasing low-pass filter

\- Analog-to-Digital Converter (ADC) model



\## 2. Vibration Sensor Model



Assumed sensor parameters:



| Parameter | Value |

|---|---:|

| Sensitivity | 40 mV/g |

| Bias voltage | 1.65 V |

| Acceleration range | ±2 g |

| Output variation | ±80 mV |



Calculation:



Sensor output variation:



40 mV/g × 2 g = 80 mV



Therefore:



Minimum voltage = 1.65 − 0.08 = 1.57 V



Maximum voltage = 1.65 + 0.08 = 1.73 V



\## 3. Amplifier Design



Selected amplifier gain:



G = 10



Amplified signal variation:



80 mV × 10 = 800 mV = 0.8 V



The amplified output is:



1.65 V ± 0.8 V



Therefore:



Minimum output = 0.85 V



Maximum output = 2.45 V



\## 4. ADC Model



| Parameter | Value |

|---|---:|

| Resolution | 12 bits |

| Input range | 0–3.3 V |

| Number of levels | 4096 |



ADC resolution:



LSB = 3.3 / 4096



LSB ≈ 0.806 mV



Equivalent acceleration resolution at the sensor input:



0.806 mV / (10 × 40 mV/g)



≈ 0.0020 g



≈ 2.0 mg



\## 5. Anti-Aliasing Filter



A second-order Sallen-Key low-pass filter is selected.



| Component | Value |

|---|---:|

| R1 | 21.5 kΩ |

| R2 | 21.5 kΩ |

| C1 | 22 nF |

| C2 | 10 nF |



Calculated natural frequency:



f0 = 1 / (2πR√(C1 × C2))



f0 ≈ 499 Hz



Quality factor:



Q = 0.5√(C1/C2)



Q ≈ 0.742



Expected -3 dB frequency ≈ 522 Hz.



This value will be checked through simulation.



\## 6. Current Sensing



| Parameter | Value |

|---|---:|

| Shunt resistance | 0.1 Ω |

| Amplifier gain | 50 |

| Maximum simulated current | 0.5 A |



At 0.5 A:



Shunt voltage = 0.5 × 0.1 = 0.05 V



Amplifier output = 0.05 × 50 = 2.5 V



Shunt power loss:



P = I²R = 0.025 W = 25 mW



\## 7. Simulation Status



All values in this document are design calculations based on assumed component values. They will be checked using Python and circuit simulation.



No physical measurements are claimed.



\## Aliasing Rejection



The sampling frequency is 4096 Hz.



The signal band of interest extends up to approximately 500 Hz.



The Nyquist frequency is:



4096 / 2 = 2048 Hz



The filter attenuates unwanted high-frequency signals before sampling.



At 3596 Hz (4096 - 500 Hz), the simulated filter attenuation is approximately -34 dB.



This is a moderate level of rejection. A higher-order filter or oversampling would improve alias protection.



\## Noise Budget



The thermal noise of a 21.5 kΩ resistor at room temperature is approximately:



18.9 nV/√Hz



For an approximate 500 Hz bandwidth:



Noise = 18.9 × √500 = 423 nV RMS



The 12-bit ADC has an LSB size of approximately 0.806 mV.



Its quantization noise is:



0.806 / √12 = 0.233 mV RMS



Therefore, ADC quantization noise is much larger than the estimated thermal noise of a single resistor.



This is a simplified estimate. Actual circuit noise also depends on the sensor, amplifier, and other resistors.



All values are theoretical design estimates, not physical measurements.

