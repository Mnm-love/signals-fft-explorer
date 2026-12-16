# signals-fft-explorer

![FFT Lab CI](https://github.com/Mnm-love/signals-fft-explorer/actions/workflows/ci.yml/badge.svg)

A Python signal processing and Fast Fourier Transform (FFT) lab that synthesizes multi-tone waveforms (`5 Hz`, `20 Hz`, and `50 Hz`), computes single-sided amplitude spectra with NumPy, and includes a live interactive **369 Hz Audio & FFT Web Simulator** (`index.html`).

## Features
- **Multi-Tone FFT Analyzer (`signals_lab.py`):** Generates a composite `5 Hz + 20 Hz + 50 Hz` waveform, computes the single-sided FFT spectrum, and verifies peak detection.
- **Interactive 369 Hz Audio & FFT Simulator (`index.html`):** Real-time Web Audio synthesizer with oscilloscope and live FFT spectrum for **369 Hz Pure**, the **3-6-9 Harmonic Chord (`369 + 639 + 963 Hz`)**, and custom frequencies.
- **Automated CI (`.github/workflows/ci.yml`):** Runs `python signals_lab.py` on every push to `main`.

## Run Locally
```bash
pip install numpy
python signals_lab.py
```
