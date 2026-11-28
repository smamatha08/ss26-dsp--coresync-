# SiliconSprint 2026 – DSP Challenge

**Project:** Digital Signal Processing (DSP)  
**Team:** CoreSync  
**Repository:** SiliconSprint 2026 DSP Track

## Project Overview

This repository contains our solutions for Phase 1 and Phase 2 of the SiliconSprint 2026 DSP Challenge.

The objective is to recover clean audio signals from noisy mixtures using digital signal processing techniques while preserving the original speech signal.

## Phase 1 – Noise Reduction

**Algorithm:** Spectral Subtraction

- Used STFT (Short-Time Fourier Transform) for frequency-domain processing.
- Estimated the noise profile using the provided noise reference.
- Applied spectral subtraction to reduce unwanted noise.
- Reconstructed the recovered audio using inverse STFT.

**Parameters:**
- FFT size: 512
- Hop size: 128
- Alpha: 2.0
- Beta: 0.05

**Validation Results:**
- Average SNR improvement: **+2.027 dB**
- Improved cases: **10 out of 10**

## Phase 2 – Adaptive Noise Cancellation

**Algorithm:** Normalized Least Mean Squares (NLMS)

- Used the mixture signal and reference signal as inputs.
- Applied adaptive filtering to estimate and suppress interference.
- Used the filter error signal as the recovered output.
- Evaluated performance using clean signals only for validation.

**Validation Results:**
- Average SNR improvement: **+6.415 dB**
- Improved cases: **10 out of 10**

## Technologies Used

- Python
- NumPy
- SciPy
- SoundFile
- Pandas
- Matplotlib
- Jupyter Notebook

## Repository Contents

| File | Description |
|---|---|
| `solution.py` | Phase 2 signal recovery implementation |
| `requirements.txt` | Python dependencies |
| `technical_report.pdf` | Phase 2 technical report |
| `phase2_validation_results.csv` | Phase 2 validation results |
| `phase2_development_results.csv` | Phase 2 development results |
| `validation_results.csv` | Phase 1 validation results |
| `development_results.csv` | Phase 1 development results |
| `SiliconSprint_Phase1_Submission.zip` | Phase 1 submission archive |
| `SiliconSprint_Phase2_Submission.zip` | Phase 2 submission archive |

## How to Run

1. Clone or download this repository.
2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the provided Python solution with the appropriate input audio signals.

## Evaluation

Both phases were evaluated using Signal-to-Noise Ratio (SNR) improvement.

- Phase 1 average improvement: +2.027 dB
- Phase 2 average improvement: +6.415 dB

## AI Assistance Disclosure

AI tools were used as assistance during development, debugging, documentation, and understanding of signal processing concepts. The implementations were tested against the provided datasets, and the reported results are based on validation experiments.

## Acknowledgement

Thanks to the SiliconSprint 2026 organizers for providing the DSP challenge and datasets.

**Team CoreSync – SiliconSprint 2026**
