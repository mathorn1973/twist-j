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

The statements for all fields follow from the proofs, not from these samples.
The proofs have not yet had an independent reading, which is required before
any Canon fold. Position-dependent factors, maps between rails and other
symmetries are not classified. M is an integer account invariant and is not
identified with a physical mass. No layer gate, dictionary or open status
changes in this probe.
