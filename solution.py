import numpy as np

BEST_TAPS = 32
BEST_MU = 0.1

def recover_signal(mixture, reference):
    """
    Recover the desired message using NLMS adaptive noise cancellation.

    Parameters
    ----------
    mixture : array-like
        Noisy input signal.
    reference : array-like
        Corresponding interference reference signal.

    Returns
    -------
    numpy.ndarray
        Recovered one-dimensional signal.
    """
    mixture = np.asarray(mixture, dtype=np.float64).flatten()
    reference = np.asarray(reference, dtype=np.float64).flatten()

    if mixture.size != reference.size:
        raise ValueError("Mixture and reference must have the same number of samples.")
    if mixture.size == 0:
        raise ValueError("Input signals must not be empty.")
    if not np.all(np.isfinite(mixture)) or not np.all(np.isfinite(reference)):
        raise ValueError("Input signals must contain only finite values.")

    weights = np.zeros(BEST_TAPS, dtype=np.float64)
    padded_reference = np.pad(reference, (BEST_TAPS - 1, 0))
    recovered = np.zeros_like(mixture)

    for n in range(len(mixture)):
        x = padded_reference[n:n + BEST_TAPS][::-1]
        estimated_interference = np.dot(weights, x)
        error = mixture[n] - estimated_interference

        weights += (
            BEST_MU / (np.dot(x, x) + 1e-8)
        ) * error * x

        recovered[n] = error

    recovered = np.nan_to_num(
        recovered, nan=0.0, posinf=0.0, neginf=0.0
    )
    recovered = np.clip(recovered, -1.0, 1.0)

    return recovered.astype(np.float32)
