"""Independent link-spin kernel and eigenprojectors on the first three thin rings."""
import os
for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
from itertools import product
from pathlib import Path
import sys
import numpy as np


def measure(length):
    sites = list(product(range(5), repeat=length - 1))
    spins = np.asarray([x + (0,) for x in sites], dtype=np.int8)
    n = len(spins)
    weight = 1 + np.cos(2 * np.pi * np.arange(5) / 5)
    diffs = (np.roll(spins, -1, axis=1) - spins) % 5
    spatial = np.sqrt(np.prod(weight[diffs], axis=1))
    kernel = np.empty((n, n))
    for i, spin in enumerate(spins):
        # Haar sum over the common spin translation lost on taking relative spins.
        d = spin - spins
        kernel[i] = spatial[i] * spatial * sum(
            np.prod(weight[(d + a) % 5], axis=1) for a in range(5)
        ) / (5 * n)
    assert np.max(np.abs(kernel - kernel.T)) < 1e-11
    lambdas, v = np.linalg.eigh(kernel)
    source = v[:, -1] * (np.sin(2 * np.pi * diffs / 5)
                         @ np.exp(2j * np.pi * np.arange(length) / length)) / np.sqrt(length)
    full = np.vdot(source, source).real
    weights = np.abs(v.T @ source)**2
    ratios = lambdas / lambdas[-1]
    visible = weights > 1e-10 * full
    r = max(ratios[visible])
    w = weights[np.abs(ratios - r) < 1e-10].sum()
    contact = weights[np.abs(ratios) < 1e-10].sum() / full
    return np.asarray([r, w, full, w / full, contact])


if __name__ == "__main__":
    expected = np.loadtxt(Path(sys.argv[1]), skiprows=1)
    for size in (3, 4, 5):
        reference = expected[expected[:, 0] == size][0, [5, 7, 8, 9, 10]]
        actual = measure(size)
        delta = max(abs(reference - actual))
        assert delta < 1e-10, (size, delta)
        print(f"L={size} independent primary spectrum and full contact agree to {delta:.3g}")
