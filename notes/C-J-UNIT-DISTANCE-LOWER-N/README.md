# C-J-UNIT-DISTANCE-LOWER-N

NON-CANONICAL · candidate-T / candidate-C · L1 scalar arithmetic.
Owner: A. M. Thorn / Codex UNIT-DISTANCE-LOWER-20261226.

This follow-up to [#2405](https://github.com/mathorn1973/twist-j/pull/2405)
proves the lower bound for full rational disc windows in Q(zeta_5), and
matches their upper bound at the leading logarithmic constant (log 3)/2.
The pinned predecessor is 6805cfdbf9d0698b32e3b290b0b0e0baaa1559a9.
This package is based separately on public main
545f01dee570ff2747713859353031a0b5f6ddc7 (Public Canon v123).
It neither imports nor changes the predecessor's files or commits.

The review also corrects the comparison with Erdos: the smaller constant is
specific to the full rational windows, not to fixing the field. An algebraic
denominator eta with eta*conj(eta)=D gives a different family in the SAME field
with leading constant log 2. See PROOF.md section 7.2.

- [PROOF.md](PROOF.md): Czech proof, scope and source links.
- [REVIEW.md](REVIEW.md): findings and their disposition; separate-agent
  mathematical checks in one session, not external independent review.
- [RUN.md](RUN.md): exact finite verification and reproducible commands.
- `verify.py`, `EXPECTED.json`: structural construction and finite windows.
- `review_verify.py`, `REVIEW-EXPECTED.json`: separately written complete
  norm-equation enumeration, including all 810 directions for D=341.
- `DIRECTIONS341.csv`: small exact set fixture for comparing all directions.
- `SHA256SUMS`: hashes of the package files.

No formal public probe, public preregistration, scientific promotion, Canon
change, physical metric, native dynamics or claim of novelty is supplied.
The finite checks were performed after the mathematical conclusions were
known. Asymptotics use a written proof, not extrapolation from finite runs.

From the repository root, without Python's `-O` option:

```sh
python3 notes/C-J-UNIT-DISTANCE-LOWER-N/verify.py
python3 notes/C-J-UNIT-DISTANCE-LOWER-N/review_verify.py
```

Their different JSON certificates have different schemas; compare each output
with its OWN committed expected file. Ordinary notes-only repository checks
do not run these scripts automatically. No workflow changes are proposed.
