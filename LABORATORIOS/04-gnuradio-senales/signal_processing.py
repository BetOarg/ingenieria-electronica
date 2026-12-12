"""Generate and low-pass filter a synthetic two-tone signal."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt


SAMPLE_RATE = 48_000
DURATION_SECONDS = 0.1
PASS_FREQUENCY = 1_000
STOP_FREQUENCY = 8_000
CUTOFF_FREQUENCY = 3_000
AMPLITUDE = 0.5


def amplitude_at(signal: np.ndarray, time: np.ndarray, frequency: float) -> float:
    """Estimate a sinusoidal amplitude by least-squares projection."""
    mask = time >= 0.02  # discard filter startup transient
    selected_time = time[mask]
    selected_signal = signal[mask]
    basis = np.column_stack(
        (
            np.sin(2 * np.pi * frequency * selected_time),
            np.cos(2 * np.pi * frequency * selected_time),
        )
    )
    coefficients, *_ = np.linalg.lstsq(basis, selected_signal, rcond=None)
    return float(np.hypot(coefficients[0], coefficients[1]))


def process_signal() -> tuple[np.ndarray, np.ndarray, np.ndarray, float, float]:
    sample_count = int(SAMPLE_RATE * DURATION_SECONDS)
    time = np.arange(sample_count) / SAMPLE_RATE
    source = (
        AMPLITUDE * np.sin(2 * np.pi * PASS_FREQUENCY * time)
        + AMPLITUDE * np.sin(2 * np.pi * STOP_FREQUENCY * time)
    )

    second_order_sections = butter(
        6,
        CUTOFF_FREQUENCY,
        btype="lowpass",
        fs=SAMPLE_RATE,
        output="sos",
    )
    filtered = sosfilt(second_order_sections, source)

    pass_amplitude = amplitude_at(filtered, time, PASS_FREQUENCY)
    stop_amplitude = amplitude_at(filtered, time, STOP_FREQUENCY)
    return time, source, filtered, pass_amplitude, stop_amplitude


def main() -> None:
    time, source, filtered, pass_amplitude, stop_amplitude = process_signal()
    output_path = Path(__file__).resolve().parent / "signal-results.csv"

    with output_path.open("w", newline="", encoding="utf-8") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(("time_seconds", "input", "filtered_output"))
        writer.writerows(zip(time, source, filtered))

    print(f"Sample rate: {SAMPLE_RATE} Hz")
    print(f"Input components: {PASS_FREQUENCY} Hz and {STOP_FREQUENCY} Hz")
    print(f"Passband amplitude at {PASS_FREQUENCY} Hz: {pass_amplitude:.6f}")
    print(f"Stopband amplitude at {STOP_FREQUENCY} Hz: {stop_amplitude:.6f}")
    print(f"CSV output: {output_path.name}")

    if not 0.48 <= pass_amplitude <= 0.52:
        raise SystemExit("FAIL: passband component was not preserved.")
    if not stop_amplitude <= 0.01:
        raise SystemExit("FAIL: stopband component was not sufficiently attenuated.")

    print("PASS: synthetic signal filtering checks passed.")


if __name__ == "__main__":
    main()
