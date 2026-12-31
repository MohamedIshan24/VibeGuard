
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from pathlib import Path

SAMPLE_RATE = 2000

R = 21.5e3
C1 = 22e-9
C2 = 10e-9

DATASET_DIR = Path(__file__).parent / "datasets"
OUTPUT_DIR = Path(__file__).parent / "afe_processed"

conditions = [
    "normal",
    "imbalance",
    "loose_mounting",
    "blocked_airflow"
]

numerator = [1]

denominator = [
    R**2 * C1 * C2,
    2 * R * C2,
    1
]

b, a = signal.bilinear(
    numerator,
    denominator,
    fs=SAMPLE_RATE
)

f0 = 1 / (2 * np.pi * R * np.sqrt(C1 * C2))

print(f"AFE natural frequency: {f0:.2f} Hz")

fig, axes = plt.subplots(4, 1, figsize=(12, 10))

for ax, condition in zip(axes, conditions):

    input_folder = DATASET_DIR / condition
    output_folder = OUTPUT_DIR / condition

    output_folder.mkdir(parents=True, exist_ok=True)

    file_path = input_folder / "sample_001.npy"

    vibration = np.load(file_path)

    filtered = signal.lfilter(b, a, vibration)

    np.save(
        output_folder / "sample_001.npy",
        filtered
    )

    time = np.arange(len(vibration)) / SAMPLE_RATE

    ax.plot(time, vibration, alpha=0.5, label="Original")
    ax.plot(time, filtered, label="AFE output")

    ax.set_title(condition.replace("_", " ").title())
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Amplitude")
    ax.legend()
    ax.grid(True)

plt.tight_layout()
plt.savefig("sim/afe_signal_comparison.png", dpi=300)
plt.show()

print("\nAFE signal processing completed.")
