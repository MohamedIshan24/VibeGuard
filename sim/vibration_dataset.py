
import numpy as np
from pathlib import Path

SAMPLE_RATE = 2000
DURATION = 5
NUM_SAMPLES = SAMPLE_RATE * DURATION
NUM_RECORDINGS = 100

OUTPUT_DIR = Path(__file__).parent / "datasets"

rng = np.random.default_rng(42)


def sine_wave(t, frequency, amplitude, phase):
    return amplitude * np.sin(2 * np.pi * frequency * t + phase)


def add_noise(signal):
    noise_level = rng.uniform(0.015, 0.04)
    noise = rng.normal(0, noise_level, len(signal))
    return signal + noise


def generate_normal(t, rotation_frequency):
    amplitude = rng.uniform(0.12, 0.18)

    signal = sine_wave(
        t, rotation_frequency, amplitude, rng.uniform(0, 2 * np.pi)
    )

    signal += sine_wave(
        t, 2 * rotation_frequency,
        rng.uniform(0.02, 0.04), rng.uniform(0, 2 * np.pi)
    )

    return add_noise(signal)


def generate_imbalance(t, rotation_frequency):
    severity = rng.uniform(0.55, 0.85)

    signal = sine_wave(
        t, rotation_frequency, severity, rng.uniform(0, 2 * np.pi)
    )

    signal += sine_wave(
        t, 2 * rotation_frequency,
        rng.uniform(0.05, 0.12), rng.uniform(0, 2 * np.pi)
    )

    return add_noise(signal)


def generate_loose_mounting(t, rotation_frequency):
    severity = rng.uniform(0.6, 1.0)

    signal = sine_wave(
        t, rotation_frequency,
        rng.uniform(0.18, 0.30), rng.uniform(0, 2 * np.pi)
    )

    signal += sine_wave(
        t, 2 * rotation_frequency,
        0.20 * severity, rng.uniform(0, 2 * np.pi)
    )

    signal += sine_wave(
        t, 3 * rotation_frequency,
        0.12 * severity, rng.uniform(0, 2 * np.pi)
    )

    impacts = np.zeros_like(t)

    impact_interval = 4 / rotation_frequency
    impact_times = np.arange(
        rng.uniform(0, impact_interval),
        DURATION,
        impact_interval
    )

    impact_width = rng.uniform(0.006, 0.012)

    for impact_time in impact_times:
        impacts += (
            0.25 * severity
            * np.exp(-((t - impact_time) / impact_width) ** 2)
        )

    return add_noise(signal + impacts)


def generate_blocked_airflow(t, rotation_frequency):
    severity = rng.uniform(0.6, 1.0)

    signal = sine_wave(
        t, rotation_frequency,
        rng.uniform(0.10, 0.18), rng.uniform(0, 2 * np.pi)
    )

    signal += sine_wave(
        t, 4 * rotation_frequency,
        0.20 * severity, rng.uniform(0, 2 * np.pi)
    )

    signal += sine_wave(
        t, 8 * rotation_frequency,
        0.10 * severity, rng.uniform(0, 2 * np.pi)
    )

    return add_noise(signal)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    t = np.arange(NUM_SAMPLES) / SAMPLE_RATE

    conditions = {
        "normal": generate_normal,
        "imbalance": generate_imbalance,
        "loose_mounting": generate_loose_mounting,
        "blocked_airflow": generate_blocked_airflow,
    }

    for condition, generator in conditions.items():
        folder = OUTPUT_DIR / condition
        folder.mkdir(parents=True, exist_ok=True)

        for sample in range(NUM_RECORDINGS):
            rotation_frequency = rng.uniform(28, 32)

            vibration = generator(t, rotation_frequency)

            np.save(
                folder / f"sample_{sample + 1:03d}.npy",
                vibration
            )

        print(f"Generated {NUM_RECORDINGS} varied samples: {condition}")

    print("\nDataset generation completed.")
    print(f"Total samples: {NUM_RECORDINGS * len(conditions)}")
    print(f"Sampling rate: {SAMPLE_RATE} Hz")
    print(f"Duration: {DURATION} seconds")


if __name__ == "__main__":
    main()
