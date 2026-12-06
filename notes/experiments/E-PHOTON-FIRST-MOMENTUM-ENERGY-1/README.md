# First spatial momentum in the native Born measure

NON-CANONICAL finite-volume experiment, reserved in [issue 2332](https://github.com/mathorn1973/twist-j/issues/2332). The public base is Canon v119, commit 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. The target is the transverse spatial plaquette sine at the first positive momentum of a periodic spatial cube. The open registry row is PHOTON-MASSLESS-PHASE. It requires a complete theorem bridge and thermodynamic-limit control.

[Flux mixing, energy and detector response on the eight-cube](eight/RESULT.md) · [Results and limits of the growing-volume comparison](RESULT.md) · [Cubic vacuum energy and detector-strength proof](multiplicity/PROOF.md) · [First cubic measurement protocol](CUBES.md)

Replay the six-cube vacuum energy and individual-line bounds from these checked-in inputs with Python 3:

```sh
python3 multiplicity/verify.py | diff - multiplicity/EXPECTED.txt
python3 multiplicity/dark_example.py | diff - multiplicity/DARK_EXPECTED.txt
```

For the cross-volume half-weight energy, run `python3 median/vacuum_quantile.py .` in the experiment directory. The [vacuum comparison](median/README.md) specifies the normalization including contact.

## Prospective thin-geometry control

Independently of the cube experiment, use spatial L × 1 × 1 and infinite Euclidean time. At every integer L from 3 to 10, resolve the complete active odd, neutral momentum block and measure the original sine's absolute residue and fraction of total vacuum response at its lowest energy. The two short directions stay fixed. A prior exact four-site result is the calibration at L=4. The two scripts and the settings here are frozen before the first run on the stated lengths. Check residuals, leading separation, charge and momentum projection, the equal-time weight including null transfer, and independent primary-coordinate diagonalization at L=3,4,5. Retain failures. Use one BLAS thread and the stated bounded memory guard.

Run with Python 3 and NumPy from this directory:

```sh
python3 ring.py > thin-spectrum.txt
python3 ring_check.py thin-spectrum.txt
```

The independent cubic experiment and its analysis have a separate prospective settings and source commit before new samples. The earlier cubic datasets, including their original failure records, are retrospective controls.
