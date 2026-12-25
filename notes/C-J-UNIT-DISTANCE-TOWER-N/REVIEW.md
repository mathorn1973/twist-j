# Same-session adversarial review

Status: NON-CANONICAL. This is an exposed-proof review by a helper of the
same session. It is not independent-agent confirmation and not a formal
verifier run.

The referee read PROOF.md, PREREG.md, the extracted text of [R] and the
colour note before PROOF.md was revised. It reported no mathematical
error in A1, A2, B1, B2 or C1. It reported gaps, imprecisions and one
status problem. Each disposition below names the change made in
PROOF.md.

## Findings and dispositions

* Why the tower points are not in K was asserted, not argued, and named
  the wrong claim. Fixed in 5.3: inside K their common denominator would
  divide 101^(2k), and B1 with A2 would give a linear bound. B2 never
  applied to them because they are not disc windows.
* The elementary abelian quotient was stated for the group with the
  splitting condition before the splitting was known. Fixed in 5.1: it is
  stated for G_T, and d(G)=d(G_T) follows from the Euler criteria. These
  passed in F5.
* The proof spoke of audits that did not yet exist. Fixed: the text now
  refers to F5 and F6 of PREREG.md and to RESULT.md.
* The conclusion was misstated as n^(1+E), and (2.2) displays 1+E, not
  E. Fixed: 2 nu(X) >= |X|^(1+E), with 1+E the right side of [R, (2.2)].
* Injectivity of the coordinate projection and the degree condition
  [K_i:Q]>=4 for the class-number bound were not stated. Both are added.
* "A1 applies verbatim" relied on an abelian Galois group that K_i need
  not have. Replaced by the standard CM property conj(tau(x)) =
  tau(c(x)) for every embedding tau.
* The pairing of primes above 101 used a triviality of decomposition
  groups that needs a Galois field. Replaced by splitting in K_i/L_i,
  with one prime chosen from each pair, so P_l != c(P_m) for all l and m.
* The change of P was stated only for beta_p. A table now gives both
  beta_p and gamma_p. The referee checked it exactly at p=211, outside
  the frozen domain.
* The cut-and-project and Penrose remark was loose. It now speaks of a
  finite patch of a disc-window model set, says that Penrose windows are
  pentagonal and residue-indexed, and adds the direct consequence of B1:
  Penrose vertex patches in O have at most 5n unit distances.
* "Such windows" could be read as all pentagonal windows. Now restricted
  to disc windows with integer R>=4.
* Sawin's remark in [R, section 7] is a heuristic about lower-bound
  constructions. The text now says that B2 is an upper bound consistent
  with it.
* "Exactly what a fixed field cannot provide" overstated the point. It
  now reads: a fixed field cannot provide many pairs with a fixed
  denominator.
* The monotonicity in R needed B+t>0 and the identification of A>B with
  u>36v/pi. Both are added.
* The note's own Lemmas 2.1 and 2.2 clashed with [R]'s numbering. They
  are renamed N1 and N2. Point sets in PROOF.md are written X.
* The registry row that proves class number one is
  CYCLOTOMIC-CLASS-NUMBER-ONE. It is now cited.
* Halving the constant is not specific to j. A sentence now says so.

## Steps the referee checked

By reasoning: A1; Lemma N1 with its decomposition-group cases; Lemma N2;
existence, uniqueness, the denominator condition and the count in
Theorem 2.3; Example 2.4 by hand; B1; B2 with the divisor bound; and
5.1 to 5.3 and section 6, subject to the external theorems.

By running exact code, outside the frozen domains: the trace identity
5x_m = Tr(x j^(-m)) - Tr(x j) on random rational vectors; N(a+j) =
Phi_5(-a) for a in -20..20; and at p=211, the generator, the norm-one
property, the replacement table and the effect of a unit change.

Not checked: the external theorems, the classical facts listed in
PROOF.md section 0, and the exact theorem number in Hardy and Wright.

## Computation independence

verify.py uses coefficient vectors over Z in the basis 1, j, j^2, j^3. It
enumerates through coefficient boxes pruned by the trace form, computes
pi by Machin's formula and computes logarithms by atanh after a power of
two is split off.

break.py uses the tower Q(phi)(j). It enumerates U_D through the norm
equation a^2+b^2+(phi-1)ab=D^2 over Z[phi] with an exact square-root test
in Z[phi]. It computes pi by the BBP series and logarithms from atanh(1/7),
atanh(1/17), atanh(1/161) and atanh(1/201).

Both scripts were frozen in one public commit before execution and agreed
byte for byte. They were written by different helpers of the same session
from the same preregistration, so this is a representation cross-check,
not blind confirmation. An independent proof review remains a separate
requirement for any promotion.
