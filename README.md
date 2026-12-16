# signals-fft-explorer

![FFT Lab CI](https://github.com/Mnm-love/signals-fft-explorer/actions/workflows/ci.yml/badge.svg)

A Python signal processing and Fast Fourier Transform (FFT) lab that synthesizes multi-tone waveforms (`5 Hz`, `20 Hz`, and `50 Hz`), computes single-sided amplitude spectra with NumPy, and includes a live interactive **369 Hz Audio & FFT Web Simulator** (`index.html`).

**Try the simulator online:** [Signals & 369 Hz FFT Explorer](https://mnm-love.github.io/signals-fft-explorer/)

## Features
- **Multi-Tone FFT Analyzer (`signals_lab.py`):** Generates a composite `5 Hz + 20 Hz + 50 Hz` waveform, computes the single-sided FFT spectrum, and verifies peak detection.
- **Interactive 369 Hz Audio & FFT Simulator (`index.html`):** Real-time Web Audio synthesizer with oscilloscope and live FFT spectrum for **369 Hz Pure**, the **3-6-9 Harmonic Chord (`369 + 639 + 963 Hz`)**, and custom frequencies.
- **Automated CI (`.github/workflows/ci.yml`):** Runs `python signals_lab.py` on every push to `main`.
- **GitHub Pages deployment (`.github/workflows/pages.yml`):** Publishes the simulator from `index.html` when changes are pushed to `main`.

## Run Locally

Run the Python FFT analyzer:

```bash
python -m pip install -r requirements.txt
python signals_lab.py
```

To try the browser simulator locally, serve the repository directory with a static web server and open its URL (for example, `python -m http.server 8000`, then visit `http://localhost:8000`). Click **Play Sound** to start audio and the live displays; browsers require this user interaction before audio can play.
