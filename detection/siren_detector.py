import numpy as np
from scipy.fft import fft
from config import *

def detect_siren(audio, sample_rate):

    if len(audio) == 0:
        return False

    # Apply Hanning window (reduces noise)
    window = np.hanning(len(audio))
    audio = audio * window

    spectrum = np.abs(fft(audio))
    freqs = np.fft.fftfreq(len(spectrum), 1/sample_rate)

    half = len(freqs) // 2
    pos_freq = freqs[:half]
    pos_spec = spectrum[:half]

    # Wider frequency band
    mask = (pos_freq >= 600) & (pos_freq <= 1800)

    siren_energy = np.sum(pos_spec[mask])
    total_energy = np.sum(pos_spec)

    if total_energy < 1e-6:
        return False

    ratio = siren_energy / total_energy

    print("Siren Ratio:", ratio)

    return ratio > 0.05