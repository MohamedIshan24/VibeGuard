
import numpy as np
from pathlib import Path

DATASET_DIR = Path(__file__).parent / "datasets"

conditions = [
    "normal",
    "imbalance",
    "loose_mounting",
    "blocked_airflow"
]

expected_samples = 100
expected_length = 10000

for condition in conditions:

    folder = DATASET_DIR / condition
    files = sorted(folder.glob("*.npy"))

    rms_values = []
    std_values = []
    peak_values = []

    print(f"\n{condition.upper()}")
    print("-" * 40)

    assert len(files) == expected_samples, (
        f"Incorrect sample count in {condition}"
    )

    for file in files:
        signal = np.load(file)

        assert len(signal) == expected_length
        assert np.all(np.isfinite(signal))

        rms = np.sqrt(np.mean(signal ** 2))
        std = np.std(signal)
        peak = np.max(signal) - np.min(signal)

        rms_values.append(rms)
        std_values.append(std)
        peak_values.append(peak)

    print("Samples:", len(files))
    print(f"Average RMS: {np.mean(rms_values):.4f}")
    print(f"RMS variation: {np.std(rms_values):.4f}")
    print(f"Average STD: {np.mean(std_values):.4f}")
    print(f"Average Peak-to-Peak: {np.mean(peak_values):.4f}")

print("\nAll dataset validation checks passed.")
