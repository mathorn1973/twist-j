# Sector multipliers and least invariant stock of H3

**L1 · candidate T · NON-CANONICAL.** [Claim #2407](https://github.com/mathorn1973/twist-j/issues/2407)
and [frozen proofs](PREREG.md). The first exact run passed. No frozen
falsifier fired.

**Multipliers.** Multiplying all matter words by $c$ and all radiation words by
$c'$, not both zero, commutes with the complete tick on every field exactly
when both lie outside $2O$ and $h(c)=h(c')$. Units leave
$M=Q^2-5D^2$ unchanged and move no active B in place, time or branch.

**Least stock.** On every finite even torus and for either matching bit, the
least M is 64 for a nonzero scalar C head gain, 80 for an active B and 176 for
both on one orbit at arbitrary times. The three displayed fields attain it.

**Exchange of embeddings.** Replacing $j$ by its square in the prepared words
does not preserve the occurrence of a scalar current, nor that of an active B,
on a complete orbit. In the current example the field and its image share
$(Q,D)=(16,0)$ and zero linear sums, yet only the image ever has a gain.

The [exact output](EXPECTED.txt) covers 96 histories with 3,049 active B, eight
excluded multiplier pairs, 35,866 reduced accounts, 24 attaining cases and four
complete orbits. The output is byte-identical on x86_64 and aarch64. See the
[run record](RUN.md).

**Convention.** An ordered matched pair runs from its tail, at a coordinate of
the parity of the matching bit, to its head, one step further. In the field
with M = 176 the tail carries $1-\bar\rho$ and the head carries
$1+\bar\rho$ together with CLK $=J$ and CORR $=-J$. With the two radiation
words at the tail instead, B is not active in the first tick.

The all-field statements follow from the proofs. Position-dependent factors,
maps between rails and other symmetries remain outside the classification.
M is an integer account invariant. No physical mass, layer gate, dictionary
or change to an open status follows.

## Proof review

A reviewer who wrote neither the frozen text nor the earlier argument
for 176 read parts A to C against the
[public H3 law](https://github.com/mathorn1973/twist-j/blob/canon-v123/canon/CANON.md?plain=1#L18574-L18612).
The review found no counterexample or missing case at the stated scope.

**A.** An isolated word tests each nonzero even multiplier independently.
At the single resonant site a zero multiplier removes both possible
collisions. With two odd multipliers of unequal norm, neither refusal
nor B2 can produce the required B1 matter gap. The excluded pair of two
zeros commutes trivially. An admitted multiplier need not be a unit.

**B.** The step from [the scalar bound](https://github.com/mathorn1973/twist-j/blob/canon-v123/canon/CANON.md?plain=1#L19155-L19204)
to 176 uses the individual word bound in both time directions. Below
fourteen, an active B limits each word to cost three. An admitted pair then
costs at most six, too little for both centre and half-gap to be nonzero.
Multiplying by a unit preserves which of these two quantities vanish.
A scalar gain can nevertheless change. For example, $(1+j,1-j)$ gives zero gain,
but scaling both words by $\varphi$ gives $+5$. Reduction preserves M.
At reduced $Q=14$ the bound $5|D|\le Q$ gives $|D|\le2$. At larger
integer $Q$ the inequality $M\ge4Q^2/5$ gives at least 180.

**C.** Changing the preparation keeps the law fixed. In the first example
both linear sums vanish and the entire quadratic account agrees.
In the collision example only $Q$ and $M$ among $Q,D,M$ agree. The sign
of $D$ reverses. This pair does not show that the full account fails
to determine collision occurrence.

**Recalculation.** The reviewer ran the pinned verifier and matched all
642 output bytes with empty stderr. A separately written calculation with
five cyclic coefficients modulo a constant checked the three witnesses
on all 16 tori with sides in $\{2,4,6,8\}$ and both bits. It reproduced
the four first returns of field and bit. The two ten-tick orbits have
zero and twenty nonzero head gains. The two sixteen-tick orbits have
no active B and a B2 followed by B1 at $(0,1)$, respectively. These
additional finite checks do not establish the universal bounds. The
preregistration, verifier and expected output are unchanged.
