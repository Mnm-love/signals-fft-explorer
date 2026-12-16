import numpy as np


def generate_multitone_signal(fs: float, duration: float, tones: list[tuple[float, float]]) -> tuple[np.ndarray, np.ndarray]:
    t = np.arange(0, duration, 1.0 / fs)
    signal = np.zeros_like(t)
    for freq, amp in tones:
        signal += amp * np.sin(2.0 * np.pi * freq * t)
    return t, signal


def compute_fft_spectrum(signal: np.ndarray, fs: float) -> tuple[np.ndarray, np.ndarray]:
    n = len(signal)
    freqs = np.fft.rfftfreq(n, d=1.0 / fs)
    magnitudes = (2.0 / n) * np.abs(np.fft.rfft(signal))
    return freqs, magnitudes


def detect_peaks(freqs: np.ndarray, magnitudes: np.ndarray, threshold: float = 0.25) -> list[tuple[float, float]]:
    peaks = []
    for idx in range(1, len(magnitudes) - 1):
        if magnitudes[idx] >= threshold and magnitudes[idx] >= magnitudes[idx - 1] and magnitudes[idx] >= magnitudes[idx + 1]:
            peaks.append((float(freqs[idx]), float(magnitudes[idx])))
    return peaks


def main() -> None:
    fs = 1000.0
    duration = 1.0
    # Three-tone composite signal: 5 Hz, 20 Hz (third tone), and 50 Hz
    tones = [
        (5.0, 1.0),
        (20.0, 0.75),
        (50.0, 0.5),
    ]

    _, signal = generate_multitone_signal(fs, duration, tones)
    freqs, magnitudes = compute_fft_spectrum(signal, fs)
    peaks = detect_peaks(freqs, magnitudes, threshold=0.25)

    print("Detected FFT Frequency Peaks:")
    for f, m in peaks:
        print(f"  {f:6.1f} Hz -> amplitude {m:.3f}")

    detected_freqs = [round(f, 1) for f, _ in peaks]
    expected_freqs = [5.0, 20.0, 50.0]
    assert detected_freqs == expected_freqs, f"Expected {expected_freqs}, got {detected_freqs}"
    print("FFT verification passed for all 3 tones (5 Hz, 20 Hz, 50 Hz)!")


if __name__ == "__main__":
    main()
