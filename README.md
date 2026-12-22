VibeGuard



Simulation-Based Intelligent Vibration Monitoring and Fault Detection System



Project Overview



VibeGuard is an embedded systems and TinyML project designed to monitor vibration signals and detect abnormal operating conditions in rotating equipment.



The project uses a simulation-based approach to develop and test the complete system without requiring physical hardware.



Project Objectives



\- Design and simulate an analog front-end for vibration signal conditioning.

\- Process vibration and current datasets.

\- Extract useful signal features.

\- Develop a lightweight autoencoder for anomaly detection.

\- Simulate an ESP32-S3-based embedded monitoring system.

\- Transmit monitoring data using MQTT over TLS.

\- Visualize system information using Grafana.



System Architecture



The system follows this general workflow:



1\. Vibration and current signal generation.

2\. Analog front-end simulation.

3\. Signal processing and feature extraction.

4\. TinyML-based anomaly detection.

5\. Simulated embedded firmware.

6\. Secure MQTT communication.

7\. Data storage and dashboard visualization.



Project Status



Current stage: Initial project setup.



All results will be clearly identified as simulated or dataset-derived. No physical hardware measurements will be claimed.



Technologies



\- Python

\- C / C++

\- ESP32-S3 simulation

\- KiCad

\- Wokwi

\- TensorFlow

\- MQTT

\- InfluxDB

\- Grafana

\- Git and GitHub



Project Structure



VibeGuard/

├── docs/

├── sim/

├── data/

├── ml/

├── firmware/

├── dashboard/

├── hardware/

├── README.md

└── .gitignore



Limitations



This edition is developed without physical hardware. Actual sensor performance, PCB operation, and real-world fault detection must be validated separately using physical equipment.



Development Plan



The project will be developed through a structured 10-day simulation-focused plan.





This is the readme is it ok

