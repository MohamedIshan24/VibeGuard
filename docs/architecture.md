\# VibeGuard — System Architecture



\## 1. Architecture Diagram



```mermaid

flowchart TD

&#x20;   A\["Synthetic / Public Vibration and Current Dataset"]

&#x20;   B\["Analog Front-End (AFE) Simulation"]

&#x20;   C\["Signal Conditioning"]

&#x20;   D\["12-bit ADC Model"]

&#x20;   E\["Signal Processing"]

&#x20;   F\["Feature Extraction (16 Features)"]

&#x20;   G\["INT8 Autoencoder"]

&#x20;   H\["Anomaly Score"]

&#x20;   I\["ESP32-S3 Firmware Simulation"]

&#x20;   J\["MQTT over TLS"]

&#x20;   K\["InfluxDB"]

&#x20;   L\["Grafana Dashboard"]



&#x20;   A --> B

&#x20;   B --> C

&#x20;   C --> D

&#x20;   D --> E

&#x20;   E --> F

&#x20;   F --> G

&#x20;   G --> H

&#x20;   H --> I

&#x20;   I --> J

&#x20;   J --> K

&#x20;   K --> L

```



\## 2. Architecture Explanation



\### Signal Generation

Synthetic or public vibration and current datasets provide the input signals.



\### Analog Front-End

The analog front-end (AFE) simulation models the signal conditioning stage before analog-to-digital conversion.



\### Signal Processing

The signals are processed using a 4096-sample window and a 2048-sample hop.



\### Feature Extraction

Sixteen signal features are extracted for the machine learning model.



\### TinyML Model

An INT8 autoencoder analyses the extracted features and produces an anomaly score using reconstruction error.



\### Embedded Firmware

The ESP32-S3 firmware is simulated to represent embedded monitoring operations.



\### Communication

MQTT over TLS is used to represent secure communication between the embedded system and the data platform.



\### Data Storage and Visualization

InfluxDB stores monitoring information, while Grafana displays the results.



\## 3. Important Implementation Note



This is the planned logical architecture. During development, the interfaces between the Python simulation, machine learning model and ESP32-S3 firmware simulation will be implemented and tested.



No physical hardware measurements are included in this edition.

