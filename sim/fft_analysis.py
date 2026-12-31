
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

DATASET_DIR = Path(__file__).parent / "datasets"

SAMPLE_RATE = 2000

conditions = [
    "normal",
    "imbalance",
    "loose_mounting",
    "blocked_airflow"
]

fig, axes = plt.subplots(4, 1, figsize=(12, 10))

for ax, condition in zip(axes, conditions):

    folder = DATASET_DIR / condition

    for sample_number in [1, 25, 50, 75, 100]:

        file_path = folder / f"sample_{sample_number:03d}.npy"

        signal = np.load(file_path)

        window = np.hanning(len(signal))

        fft_values = np.fft.rfft(signal * window)

        frequencies = np.fft.rfftfreq(
            len(signal),
            d=1 / SAMPLE_RATE
        )

        amplitude = 2 * np.abs(fft_values) / np.sum(window)

        ax.plot(
            frequencies,
            amplitude,
            alpha=0.7,
            label=f"Sample {sample_number}"
        )

    ax.set_title(condition.replace("_", " ").title())
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Amplitude")
    ax.set_xlim(0, 300)
    ax.grid(True)

axes[0].legend(fontsize=8)

plt.tight_layout()
plt.savefig("sim/fft_variation.png", dpi=300)
plt.show()
