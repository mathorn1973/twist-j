# Phase and one-bit readings of a finite H3 clock family

**L1 · candidate T · NON-CANONICAL.** [Claim #2412](https://github.com/mathorn1973/twist-j/issues/2412)
and [frozen proofs](PREREG.md). The first exact run passed. No frozen
falsifier fired. The carrier is the closure of eight displayed columns, 1600 states with the bit.

**Phase.** $Z=Z_*f^h$ on the whole family with $f=-ij$ of order 20, and one tick
adds one to $h$.

**Linear readers.** With fixed weights and times chosen beforehand, seven cuts
are the least number that give $Z$ for both directions. If the direction is supplied, the
least number is four.

**One bit per tick.** For two inputs with equal word sums, twelve consecutive
values of the stated bit at addresses 0 and 5, from a common start, determine
$h_R-h_L$ modulo 20. Eleven do not.

**Other pairs of sites.** For every pair of distinct sites and every
nonconstant binary function of the exponent difference, some two states with
equal bit, equal sum and different $h$ agree on eleven cuts.

The [exact output](EXPECTED.txt) covers all 1600 states, 19,500 sets of times modulo 41
and the eleven pairs against all 32 functions. The output is
byte-identical on x86_64 and aarch64. See the [run record](RUN.md).

**Limits.** The statements hold for this family only. Nonlinear readers and
adaptive times are outside the seven-cut bound. $h_R-h_L$ is a
phase difference. Inputs of opposite directions can share a phase without being
related by ticks. The family and the phase scale come from the author's private
study named in the frozen text. No duration, apparatus, probability, layer gate
or change to an open status follows.
