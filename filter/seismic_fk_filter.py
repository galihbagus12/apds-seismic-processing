import numpy as np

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
