\# VibeGuard — Technical Specification



\## 1. Project Overview



VibeGuard is a simulation-based intelligent vibration monitoring and fault detection system.



The system is designed to monitor rotating equipment using vibration and electrical current signals. It processes these signals and uses a lightweight TinyML model to identify abnormal operating conditions.



This edition will be developed and evaluated without physical hardware.



\## 2. Main Objectives



\- Design an analog front-end for vibration signal conditioning.

\- Generate and process vibration and current signals.

\- Extract meaningful signal features.

\- Develop a lightweight autoencoder for anomaly detection.

\- Simulate embedded firmware using an ESP32-S3 environment.

\- Transmit monitoring information using MQTT over TLS.

\- Store and visualize monitoring data.



\## 3. System Requirements



\### Signal Processing



\- Sampling frequency: 4096 Hz.

\- Window size: 4096 samples.

\- Hop size: 2048 samples.

\- ADC resolution: 12 bits.

\- ADC input range: 0–3.3 V.

\- Signal bandwidth target: approximately 500 Hz.



\### Machine Learning



\- Model: Autoencoder.

\- Input features: 16.

\- Architecture: 16–12–6–12–16.

\- Quantization target: INT8.

\- Purpose: Identify abnormal operating conditions using reconstruction error.



\### Communication and Visualization



\- Protocol: MQTT over TLS.

\- Data storage: InfluxDB.

\- Dashboard: Grafana.

\- Embedded platform: ESP32-S3 simulation.



\## 4. Fault Conditions



The simulation will investigate the following conditions:



1\. Normal operating condition.

2\. Imbalance.

3\. Loose mounting.

4\. Blocked airflow.

5\. External tapping disturbance.



\## 5. System Workflow



1\. Generate vibration and current signals.

2\. Simulate analog signal conditioning.

3\. Process the signals.

4\. Extract 16 signal features.

5\. Run the TinyML anomaly detection model.

6\. Generate anomaly scores.

7\. Transmit results through MQTT over TLS.

8\. Store and visualize the results.



\## 6. Development Tools



\- Python 3.11

\- C / C++

\- VS Code

\- Git and GitHub

\- KiCad

\- Wokwi

\- TensorFlow

\- MQTT

\- InfluxDB

\- Grafana

\- Docker Desktop



\## 7. Testing and Evaluation



The system will be evaluated using simulated signals and datasets.



Evaluation will include:



\- Signal processing correctness.

\- Feature extraction performance.

\- Anomaly detection performance.

\- Model size and computational requirements.

\- Communication reliability.

\- Dashboard functionality.



\## 8. Project Limitations



This edition does not include physical sensor measurements or physical PCB testing.



All generated results must be identified as simulated or dataset-derived.



Actual hardware performance and real-world fault detection accuracy will require future physical validation.



\## 9. Expected Outcome



A complete simulation-based embedded monitoring system demonstrating analog front-end design, signal processing, TinyML anomaly detection, embedded firmware simulation, secure communication and dashboard visualization.

