
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

DATASET_DIR = Path(__file__).parent / "datasets"

conditions = [
    "normal",
    "imbalance",
    "loose_mounting",
    "blocked_airflow"
]

sample_rate = 2000

fig, axes = plt.subplots(4, 1, figsize=(12, 10))

for ax, condition in zip(axes, conditions):
    file_path = DATASET_DIR / condition / "sample_001.npy"

    signal = np.load(file_path)

    time = np.arange(len(signal)) / sample_rate

    ax.plot(time, signal)
    ax.set_title(condition.replace("_", " ").title())
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Amplitude")
    ax.grid(True)

plt.tight_layout()
plt.savefig("sim/vibration_comparison.png", dpi=300)
plt.show()
