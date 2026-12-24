# Result

Status: FAIL  
Scope: NON-CANONICAL, L1  
Probe: P-INTEGER-RECIPROCAL-SOURCE-ACTION-1  
Ownership: https://github.com/mathorn1973/twist-j/issues/1642  
Pin: a369fbf85feb79a2a10716b8bd7efd9ff8da5814

## Observed completed result

On its first formal execution after remote pin readback, `verify.py`
completed with exit code `0`, empty stderr, and the 35-byte, 2-line stdout
(SHA-256 `31e352459901a944bccf26ddae6b75408a9a986f2c66ce770080c823f634444a`):

    FALSIFIER=INITIAL_DATA
    RESULT=FAIL

`EXPECTED.txt` contains those exact bytes and `RUN.md` records the first
local execution custody. All six frozen files (`PREREG.md`, `PROOF.md`,
`SOURCE.md`, `verify.py`, `breaker.py`, and `FROZEN.sha256`) remain
unchanged from the pin `a369fbf85feb79a2a10716b8bd7efd9ff8da5814`.

## Cause of the fired falsifier and disposition

The falsifier `INITIAL_DATA` fired inside `audit_coupling_selection()` at
`require(parity_dipole(p1, p0) == expected_beta, "INITIAL_DATA")` on
canonical word `0100`. For word `0100` (`u0=0, u1=-1`), the canonical
initial slices are `P_0=(1,1,0,0,0)` and `P_1=(1,0,0,0,1)`, so
`Phi(P_1,P_0) = (1-0) - (1-1) = +1`, and for word `1101` (`u0=-1, u1=0`),
`P_0=(1,0,0,0,1)` and `P_1=(1,1,0,0,0)`, so `Phi(P_1,P_0) = (1-1) - (1-0) = -1`.
The literal table column `beta(w)` in `PREREG.md`, `verify.py`, and
`breaker.py` erroneously transcribed `0` instead of `+1` for `0100` and
`0` instead of `-1` for `1101`.

Per `POLICY.md` Section 3, because the formal gate completed and emitted an
exact scientific stdout (`FALSIFIER=INITIAL_DATA`, `RESULT=FAIL`), this
probe is closed by its `FAIL` result with `EXPECTED.txt` and `RUN.md`
preserved. The identifier `P-INTEGER-RECIPROCAL-SOURCE-ACTION-1` is
consumed and must not be reused, renamed, or resumed. The specification
and verifiers, with this table corrected, are retargeted under the fresh identifier
`P-INTEGER-RECIPROCAL-SOURCE-ACTION-2` on branch
`probe/P-INTEGER-RECIPROCAL-SOURCE-ACTION-2` (pull request #1644, not merged
when this record was written; this record does not rest on it).

## Conclusion

This FAIL certifies none of the claims B1-B5. The run stopped in the
coupling-selection audit, so the history, action, witness and period
audits and `breaker.py` were not run.

The frozen `PROOF.md` must not be cited as a proof of B1-B5 either. It does
not contain the wrong table, but it has these other errors:

- Section 3.2, the no-go for unattenuated feedback (B3.4), is not proved.
- Section 3.1 sums the source recursion incorrectly. The displayed chain of
  equalities does not give the source equation stated after it, although
  that equation is correct.
- Section 3.3 prints `36*sqrt(5)` in the spectrum of `L`; the correct term
  is `18*sqrt(5)`.
- Section 4.1 gives `N(D)=6`; the correct value is 4.
- Section 5.3 and `PREREG.md` B5 give the source residual the wrong sign
  away from solutions.
