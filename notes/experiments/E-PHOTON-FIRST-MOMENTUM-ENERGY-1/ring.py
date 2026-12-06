"""Finite L x 1 x 1 magnetic channel at its first momentum; requires NumPy."""
import argparse
import itertools
import math
import os
import resource
import signal
import sys

for variable in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS",
                 "OMP_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"
import numpy as np


LENGTHS = tuple(range(3, 11))


def rss_guard(*_):
    units = 1 if sys.platform == "darwin" else 1024
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * units > 1_500_000_000:
        os._exit(137)


def orbit_basis(states, index, mode, parity):
    """One vector per compatible orbit of translations and charge conjugation.

    On R^t C^b rep its coefficient is exp(i k t) parity^b/sqrt(orbit size).
    """
    length = len(states[0])
    step = np.exp(2j * np.pi * mode / length)
    owner = np.full(len(states), -1, dtype=int)
    coef = np.zeros(len(states), dtype=complex)
    seen = set()
    reps = []
    for r, rep in enumerate(states):
        if r in seen:
            continue
        coeffs = {}
        compatible = True
        for sign in (1, -1):
            e = tuple(sign * x for x in rep)
            for t in range(length):
                i = index[e]
                value = step**t * (1 if sign == 1 else parity)
                if i in coeffs and abs(coeffs[i] - value) > 1e-10:
                    compatible = False
                coeffs[i] = value
                e = e[-1:] + e[:-1]
        seen.update(coeffs)
        if compatible:
            for i, z in coeffs.items():
                owner[i] = len(reps)
                coef[i] = z / math.sqrt(len(coeffs))
            reps.append(r)
    assert len(seen) == len(states)
    return np.asarray(reps), owner, coef


def primary_bonds(length):
    """Relative spins u_0,...,u_{L-2}, with u_{L-1}=0 after global translation."""
    n = length - 1
    coords = []
    for x in range(n):
        shape = [1] * n
        shape[x] = 5
        coords.append(np.arange(5, dtype=np.int8).reshape(shape))
    coords.append(0)
    return [coords[(x + 1) % length] - coords[x] for x in range(length)]


def sum_by_column(values, owner, size):
    return (np.bincount(owner, weights=values.real, minlength=size)
            + 1j * np.bincount(owner, weights=values.imag, minlength=size))


def spectrum(basis, e, modes, w_transform, dw):
    """Every eigenvalue of D What D on the indicated symmetry block."""
    reps, owner, coef = basis
    eligible = owner >= 0
    pos = owner[eligible]
    momenta = e[eligible, :-1]
    factors = dw[eligible] * coef[eligible]
    size = len(reps)
    h = np.empty((size, size), dtype=complex)
    for j, r in enumerate(reps):
        indices = ((e[r, :-1] - momenta) % 5) @ modes
        weights = (dw[r] / coef[r]) * w_transform[indices] * factors
        h[j] = sum_by_column(weights, pos, size)
    asym = float(np.max(np.abs(h - h.conj().T)))
    assert asym < 1e-10
    h = (h + h.conj().T) * 0.5
    vals, vec = np.linalg.eigh(h)
    assert vals[0] > 0
    residual = np.linalg.norm(h @ vec[:, -1] - vals[-1] * vec[:, -1]) / vals[-1]
    assert residual < 1e-10
    return vals, vec, float(residual)


def calculate(length):
    rss_guard()
    states = [e for e in itertools.product((-1, 0, 1), repeat=length) if sum(e) % 5 == 0]
    index = {e: i for i, e in enumerate(states)}
    e = np.asarray(states, dtype=np.int8)
    dw = 2.0 ** (-0.5 * np.count_nonzero(e, axis=1))
    shape = (5,) * (length - 1)
    size = math.prod(shape)
    modes = np.array([5**j for j in reversed(range(length - 1))], dtype=np.int64)
    flat = (e[:, :-1] % 5) @ modes
    bonds = primary_bonds(length)
    angles = 2 * np.pi * np.arange(5) / 5
    w = np.ones(shape)
    for bond in bonds:
        w *= (1 + np.cos(angles))[bond % 5]
    wf = np.fft.fftn(w) / size
    assert np.max(np.abs(wf.imag)) < 1e-10
    wh = np.ascontiguousarray(wf.real.ravel())
    del wf
    zero = orbit_basis(states, index, 0, 1)
    odd = orbit_basis(states, index, 1, -1)
    av, avec, ares = spectrum(zero, e, modes, wh, dw)
    bv, bvec, bres = spectrum(odd, e, modes, wh, dw)
    del wh
    alpha = av[-1]
    beta = bv[-1]
    # The positive-entry primary transfer has one simple translation-even vacuum.
    assert av.size == 1 or (alpha - av[-2]) / alpha > 1e-9
    top = (beta - bv) / alpha < 1e-10
    separation = (beta - bv[~top][-1]) / alpha if (~top).any() else float("inf")
    assert separation > 1e-8
    _, owner, coef = zero
    mask = owner >= 0
    spectrum_vector = np.zeros(size, dtype=complex)
    spectrum_vector[flat[mask]] = dw[mask] * coef[mask] * avec[owner[mask], -1]
    wave = np.fft.ifftn(spectrum_vector.reshape(shape)) * np.sqrt(size / alpha)
    del spectrum_vector
    np.sqrt(w, out=w)
    wave *= w
    assert abs(np.vdot(wave, wave).real - 1) < 1e-10
    detector = np.zeros(shape, dtype=complex)
    sine = np.sin(angles)
    for j, bond in enumerate(bonds):
        detector += (np.exp(2j * np.pi * j / length) / np.sqrt(length)) * sine[bond % 5]
    wave *= detector
    del detector
    norm = np.vdot(wave, wave).real
    wave *= w
    del w
    fourier = np.fft.fftn(wave).ravel()[flat] / np.sqrt(size)
    del wave
    source = dw * fourier
    _, owner, coef = odd
    mask = owner >= 0
    sub = sum_by_column(source[mask] * coef[mask].conj(), owner[mask], len(bv))
    # All propagated strength must lie in this momentum and charge block.
    assert abs(np.vdot(source, source).real - np.vdot(sub, sub).real) < 1e-10 * alpha * norm
    weights = np.abs(bvec.conj().T @ sub)**2 / bv
    z = weights[top].sum()
    contact = 1.0 - weights.sum() / norm
    assert -1e-10 < contact < 1.0 and -1e-10 < z / norm < 1 + 1e-10
    direct_one = np.vdot(source, source).real / (alpha * norm)
    assert abs(np.dot(weights, bv) / (alpha * norm) - direct_one) < 1e-10
    ratio = beta / alpha
    if length == 4:
        # Independent exact rational interval calculation in draft #2231.
        assert abs(ratio - 0.2619043686385) < 1e-12
        assert abs(z / norm - 0.96919945855) < 1e-10
        assert abs(contact - 0.01731241185) < 1e-10
    rss_guard()
    return (length, len(states), len(av), len(bv), int(sum(top)), ratio, -np.log(ratio),
            z, norm, z / norm, contact, separation, max(ares, bres))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, choices=LENGTHS, action="append")
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, rss_guard)
    signal.setitimer(signal.ITIMER_REAL, 0.3, 0.3)
    print("L neutral even_q0 odd_q1 top_mult ratio E Z C0 Z_over_C0 contact_frac next_sep rel_res")
    for length in (args.length or LENGTHS):
        row = calculate(length)
        print(" ".join(str(x) if isinstance(x, int) else f"{x:.12g}" for x in row), flush=True)
    signal.setitimer(signal.ITIMER_REAL, 0)


if __name__ == "__main__":
    main()
