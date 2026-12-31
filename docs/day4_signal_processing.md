# VibeGuard - Day 4: Vibration Signal Processing

## 1. Overview

Day 4 extends the VibeGuard simulation workflow by introducing synthetic vibration dataset generation, signal analysis, analogue front-end (AFE) processing, and analogue-to-digital conversion (ADC) simulation.

The purpose is to develop and test the signal-processing workflow before connecting a physical vibration sensor.

## 2. Synthetic Vibration Dataset

The dataset generator is implemented in `sim/vibration_dataset.py`.

Four operating conditions are simulated:

- Normal operation
- Imbalance
- Loose mounting
- Blocked airflow

Dataset configuration:

| Parameter | Value |
|---|---:|
| Sampling frequency | 2,000 Hz |
| Recording duration | 5 seconds |
| Samples per recording | 10,000 |
| Recordings per condition | 100 |
| Number of conditions | 4 |
| Total recordings | 400 |

Each recording uses a rotational frequency randomly selected between 28 Hz and 32 Hz. Randomized amplitudes, phases, and noise provide variation between recordings.

The generator uses a fixed random seed of 42 to support reproducibility.

The fault conditions are represented using different combinations of rotational-frequency components, harmonics, and simulated impact characteristics.

**Important:** These recordings are synthetically generated signals. Their amplitudes are arbitrary simulation units and they are not measurements collected from a physical accelerometer or motor.

## 3. Dataset Validation and Signal Analysis

The generated dataset is evaluated using `sim/dataset_validation.py`.

The validation checks include:

- Recording counts
- Root mean square (RMS)
- RMS variation
- Standard deviation
- Peak-to-peak amplitude

The analysis scripts include:

- `sim/analyze_vibration.py` - compares vibration signals in the time domain.
- `sim/fft_analysis.py` - examines frequency components using the Fast Fourier Transform (FFT).

Generated visualizations:

- `sim/vibration_comparison.png`
- `sim/fft_comparison.png`
- `sim/fft_variation.png`

The RMS and frequency characteristics provide useful ways to compare the simulated operating conditions.

## 4. Analogue Front-End Processing

The AFE processing workflow is implemented in `sim/afe_processing.py`.

The simulated filter uses:

| Component | Value |
|---|---:|
| Resistance | 21.5 kOhm |
| Capacitor C1 | 22 nF |
| Capacitor C2 | 10 nF |
| Sampling frequency | 2,000 Hz |
| Calculated natural frequency | Approximately 499.08 Hz |

The script applies the configured low-pass filtering process to one recording from each condition.

The filtered signals are saved under `sim/afe_processed/`.

Visualization:

- `sim/afe_signal_comparison.png`

The purpose is to examine how the AFE filtering stage changes the simulated vibration signals before digitization.

## 5. Analogue-to-Digital Conversion Simulation

The ADC processing workflow is implemented in `sim/adc_processing.py`.

Configuration:

| Parameter | Value |
|---|---:|
| ADC resolution | 12 bits |
| ADC reference voltage | 3.3 V |
| ADC output codes | 0 to 4095 |
| Sensor sensitivity assumption | 40 mV/g |
| Amplifier gain | 10 |
| Signal bias voltage | 1.65 V |
| Assumed acceleration scale | 0.5 g per simulation unit |

The conversion workflow is:

1. Load an AFE-filtered vibration recording.
2. Apply the assumed acceleration scale.
3. Calculate the amplified analogue voltage around the 1.65 V bias.
4. Limit the voltage to the ADC reference range.
5. Convert the voltage into a 12-bit digital code.
6. Reconstruct the voltage from the digital code for comparison.

The conversion uses:

\[
V_{out}=1.65+(a \times 0.040 \times 10)
\]

where \(a\) is the assumed acceleration in g.

The digital conversion is:

\[
ADC=\operatorname{round}\left(
\frac{V_{out}}{3.3}\times4095
\right)
\]

The digital output recordings are saved under `sim/adc_processed/`.

Visualization:

- `sim/adc_comparison.png`

The simulated ADC results remained within the configured 0–4095 code range for the tested recordings.

**Calibration limitation:** The assumed acceleration scale is used to demonstrate the conversion workflow. It is not a verified accelerometer calibration. Physical sensor sensitivity, amplifier behaviour, circuit tolerances, and ADC characteristics must be verified during hardware testing.

## 6. Simulation Results

The dataset validation produced the following average RMS values:

| Operating condition | Average RMS |
|---|---:|
| Normal | 0.1149 |
| Imbalance | 0.5001 |
| Loose mounting | 0.2262 |
| Blocked airflow | 0.1623 |

These values are expressed in arbitrary synthetic units.

The ADC simulation produced the following ranges for the tested recordings:

| Operating condition | Minimum ADC code | Maximum ADC code |
|---|---:|---:|
| Normal | 1979 | 2103 |
| Imbalance | 1898 | 2253 |
| Loose mounting | 1960 | 2143 |
| Blocked airflow | 1977 | 2129 |

The simulated imbalance recording showed the largest ADC variation among the four tested recordings.

These results demonstrate the operation of the current simulation pipeline. They do not establish real-world fault detection accuracy.

## 7. Day 4 Output Files

Main Python scripts:

- `sim/vibration_dataset.py`
- `sim/dataset_validation.py`
- `sim/analyze_vibration.py`
- `sim/fft_analysis.py`
- `sim/afe_processing.py`
- `sim/adc_processing.py`

Generated plots:

- `sim/vibration_comparison.png`
- `sim/fft_comparison.png`
- `sim/fft_variation.png`
- `sim/afe_signal_comparison.png`
- `sim/adc_comparison.png`

Generated datasets and intermediate processed recordings are excluded from Git using `.gitignore` rules.

## 8. Conclusion

Day 4 establishes a simulated vibration-processing pipeline covering dataset generation, statistical validation, frequency analysis, AFE filtering, and ADC conversion.

This provides a software foundation for later integration with physical vibration-sensing hardware and experimental validation.

