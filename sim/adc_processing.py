
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

SAMPLE_RATE = 2000
ADC_BITS = 12
ADC_REFERENCE = 3.3
ADC_LEVELS = 2 ** ADC_BITS

SENSOR_SENSITIVITY = 0.040
AMPLIFIER_GAIN = 10
BIAS_VOLTAGE = 1.65

G_PER_UNIT = 0.5

INPUT_DIR = Path(__file__).parent / "afe_processed"
OUTPUT_DIR = Path(__file__).parent / "adc_processed"

conditions = [
    "normal",
    "imbalance",
    "loose_mounting",
    "blocked_airflow"
]

fig, axes = plt.subplots(4, 1, figsize=(12, 10))

for ax, condition in zip(axes, conditions):
    file_path = INPUT_DIR / condition / "sample_001.npy"
    vibration = np.load(file_path)

    acceleration_g = vibration * G_PER_UNIT

    analog_voltage = (
        BIAS_VOLTAGE
        + acceleration_g * SENSOR_SENSITIVITY * AMPLIFIER_GAIN
    )

    analog_voltage = np.clip(analog_voltage, 0, ADC_REFERENCE)

    digital_code = np.round(
        analog_voltage / ADC_REFERENCE * (ADC_LEVELS - 1)
    ).astype(np.uint16)

    reconstructed_voltage = (
        digital_code / (ADC_LEVELS - 1) * ADC_REFERENCE
    )

    output_folder = OUTPUT_DIR / condition
    output_folder.mkdir(parents=True, exist_ok=True)

    np.save(output_folder / "sample_001_adc.npy", digital_code)

    time = np.arange(len(vibration)) / SAMPLE_RATE

    ax.plot(time, analog_voltage, label="Analogue voltage")
    ax.plot(time, reconstructed_voltage, label="ADC output", alpha=0.7)
    ax.set_title(condition.replace("_", " ").title())
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Voltage (V)")
    ax.legend()
    ax.grid(True)

    print(f"{condition}:")
    print(f"  Minimum ADC code: {digital_code.min()}")
    print(f"  Maximum ADC code: {digital_code.max()}")
    print(f"  Minimum voltage: {analog_voltage.min():.3f} V")
    print(f"  Maximum voltage: {analog_voltage.max():.3f} V")

plt.tight_layout()
plt.savefig("sim/adc_comparison.png", dpi=300)
plt.show()

print("\nADC simulation completed.")
