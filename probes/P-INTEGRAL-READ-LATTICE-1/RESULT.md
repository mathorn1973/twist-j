# RESULT P-INTEGRAL-READ-LATTICE-1

```text
probe        P-INTEGRAL-READ-LATTICE-1
claim issue  2392
pin_commit   177210f529e6f3af7ec60ddd5dc7cf607d14d905
basis        Public Canon v122
local leg    x86_64, exit 0, empty stderr, all checks PASS
GitHub leg   aarch64, VERIFY PASS, byte identical
falsifiers   none of F1 to F5 fired
verdict      the theorem holds under the declared choice
closes       nothing
```

## Conclusion

INTEGRAL-READ is an openly declared choice, not a consequence of the registered
architecture. It says that the read coin is the alternator of the ladder beat,
that one tick is one rung, and that the shift and this beat preserve one common
lattice with coefficients in `Z`.

Under this choice, the pair `{beta_1, beta_3}` reduces to `beta_1`, so `w = 1`.
The proof is in field 1 of `PREREG.md`. For `beta_3` the trace of shift times
beat contains `3/2`, so no common lattice exists. For `beta_1` the lattice
`Z[z,1/z]^2` works.

## What the choice carries

Each part matters. With coefficients in `Z[1/2]`, or with three rungs per tick,
both coins are admitted. The checkerboard lattice admits only `beta_3`, but the
shift does not preserve it. A different declared choice can therefore give a
different result.

The Dirac step at the registered electron value `m = 2` has the same coin
`beta_1`, up to gauge, a momentum shift and a phase. The choice does not use
that value.

## Limits

- The result was known before the preregistration. The run is an audit.
- The proof covers every lattice. Check B4 tests the growth of denominators
  only for `n <= 12`, although its printed label says "without bound". Check D1
  tests `m = 1..50`.
- The choice must not be defended by saying that `beta_3` cannot be read.
- One reviewer recomputed the theorem and the gauge identity and accepted both.
  Two first objections were arithmetic errors and were withdrawn after a
  calculation supplied by the author side. The alternatives were only read.
  This is not a strong independent review.

## Status

The proof is short and can be checked by hand, so the conditional theorem can
be proposed as `T`. The choice itself can be at most `D`. Both rows need a
separate reviewed Canon fold, and this probe requests none.
`MINIMAL-READ-DERIVATION [O]` stays `O` and `STOP`. `COIN-MINIMAL-READ [D]` and
`GATE-L5-L1-MINIMAL-READ` are unchanged. The layer is L1 and no lift is made.
