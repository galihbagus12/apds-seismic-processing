from scipy import signal
import numpy as np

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
