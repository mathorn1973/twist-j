# Return time of a column and an autonomous H3 contact

**L1 · candidate T · NON-CANONICAL.** [Claim #2411](https://github.com/mathorn1973/twist-j/issues/2411)
and [frozen proofs](PREREG.md). The first exact run passed. No frozen
falsifier fired. Write $D_L=(8\cdot4^L-5)/3$.

**Column.** The r0 column with $(2^Luz^i,0)$ on consecutive pairs, $u\notin2O$ and
$z=\pm\rho$, returns first at $D_L$ with reversed bit. Until then the word at
row 1 is never zero at a positive time.

**Contact.** From the displayed preparation on the 2 by 20 torus, with bit zero
and amplitude $3\cdot2^L$, CORR at $(0,1)$ first changes at tick $10D_L$. This is the
first active B of the whole field.

**Equal norms.** With both copies of the clock conjugated, every initial word
keeps its norm and every row its accounts. The first change then occurs at $11D_L$ for
even $L$ and at $19D_L$ for odd $L$. So these data do not determine its time.

The [exact output](EXPECTED.txt) covers 204 free columns with $L\le3$ and complete
fields up to the first change for $L\le2$. The output is
byte-identical on x86_64 and aarch64. See the [run record](RUN.md).

**Limits.** The statements for every $L$ rest on the proofs. The initial bit
and the factor three are needed. At $L=1$ bit one gives tick 9 and amplitude 2 gives
tick 1. The return time is a special case of
[P-H3-DYADIC-RETURN-1](https://github.com/mathorn1973/twist-j/issues/2410), part A. No
duration, apparatus, layer gate or change to an open status follows.
