# File: filter.py

import numpy as np
from scipy import signal

# =======================
# 1. BANDPASS FILTER
# =======================
def band_pass_filter(data, lowcut=None, highcut=None, fs=1, order=5):
    """
    Apply a band pass filter to seismic traces.

    Parameters
    ----------
    data : ndarray
        Input seismic data (2D array, traces x samples).
    lowcut : float, optional
        Low cutoff frequency (Hz).
    highcut : float, optional
        High cutoff frequency (Hz).
    fs : float, default 1
        Sampling frequency (Hz).
    order : int, default 5
        Filter order.

    Returns
    -------
    filtered_data : ndarray
        Filtered seismic data.
    """
    nyq = 0.5 * fs

    if lowcut is None and highcut is None:
        raise ValueError("At least lowcut or highcut must be specified.")

    if lowcut is None:
        b, a = signal.butter(order, highcut / nyq, btype='low')
    elif highcut is None:
        b, a = signal.butter(order, lowcut / nyq, btype='high')
    else:
        b, a = signal.butter(order, [lowcut / nyq, highcut / nyq], btype='band')

    filtered_data = signal.lfilter(b, a, data, axis=-1)
    return filtered_data

# =======================
# 2. F-K FILTER
# =======================
def fk_filter(data, k_low, k_high):
    """
    Apply F-K (Frequency-Wavenumber) domain filtering to seismic data.

    Parameters
    ----------
    data : ndarray
        Input seismic data as 2D array (traces x samples).
    k_low : float
        Low wavenumber cutoff (normalized).
    k_high : float
        High wavenumber cutoff (normalized).

    Returns
    -------
    filtered_data : ndarray
        Filtered seismic data.
    """
    fk_spectrum = np.fft.fft2(data)
    fk_spectrum = np.fft.fftshift(fk_spectrum)

    n_traces, n_samples = data.shape
    kx = np.fft.fftshift(np.fft.fftfreq(n_traces))
    ky = np.fft.fftshift(np.fft.fftfreq(n_samples))

    kx_grid, ky_grid = np.meshgrid(ky, kx)

    mask = (np.sqrt(kx_grid**2 + ky_grid**2) >= k_low) & \
           (np.sqrt(kx_grid**2 + ky_grid**2) <= k_high)

    fk_spectrum_filtered = fk_spectrum * mask

    fk_spectrum_filtered = np.fft.ifftshift(fk_spectrum_filtered)
    filtered_data = np.fft.ifft2(fk_spectrum_filtered).real

    return filtered_data

# =======================
# 3. AUTOMATIC GAIN CONTROL (AGC)
# =======================
def automatic_gain_control(trace, window_length=50):
    """
    Apply Automatic Gain Control (AGC) to a seismic trace.

    Parameters
    ----------
    trace : ndarray
        Input seismic trace (1D array) or seismic data (2D array).
    window_length : int, default 50
        Window length for calculating RMS amplitude.

    Returns
    -------
    agc_trace : ndarray
        Trace with applied AGC.
    """
    if trace.ndim == 1:
        trace = trace.reshape(1, -1)

    agc_trace = np.zeros_like(trace)

    for i in range(trace.shape[0]):
        squared = trace[i] ** 2
        # Gunakan np.convolve untuk menghitung moving average dari kuadrat sinyal
        window = np.ones(window_length) / window_length
        mean_square = np.convolve(squared, window, mode='same')
        
        # Hindari pembagian dengan nol atau nilai yang sangat kecil
        rms = np.sqrt(mean_square)
        rms[rms < 1e-10] = 1e-10
        
        agc_trace[i] = trace[i] / rms

    if agc_trace.shape[0] == 1:
        return agc_trace.flatten()
    return agc_trace