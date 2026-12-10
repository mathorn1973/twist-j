# Independent pre-execution assessment of the two-axis H3 specification

NON-CANONICAL. Read the prospective two-axis preregistration and proof
before any new primary implementation or output. The checks below are
written deductions. No scientific program or trajectory was executed.

## Native roster

On an oriented four-site loop, the mixed unshifted profile at the first
C cut of `(2r,0,-2r,0)` is `(Jr,Dr,-Jr,-Dr)` when the initial bit is
zero and `(Jr,-Dr,-Jr,Dr)` when it is one, with `D=1-rho`. The second
C rotates the original profile by `rho` in both cases. Adding a
constant background preserves both guards and the two-step rotation
of the deviation. The orthogonal offsets are such constants on each
individual radiation loop. At the first cut the two radiation words
reduce to `rho r J` and `r J` modulo 2. They differ because `rho` has
order five modulo 2 and `J,r` are units. That independently excludes
all first-stage B tags.

At the second cut the radiation half-gap is
`(t_y rho - s_x)(1+rho^e)`. The black sites have exactly one of
`s_x,t_y` nonzero, so the first factor has norm one. The white
odd-odd sites have zero gap. The white even-even sites have first
factor norm `Theta` or `2+phi`. For e nonzero the second factor has
norm `Theta` or its inverse: in the first case this gives an even
power of `Theta`, and in the second gives quadratic norm five.
The requested B norms are odd powers of the unit `Theta`. At e zero,
the factor 4 gives quadratic norm 16 or 80 on white sites, and 16
on black sites, excluding those resonances too. Thus the active phase
sets and branch signs in the specification hold. At an active e each
black f is nonzero modulo 2. Since `J-1=rho` and `I-1=-I rho` are
units, the four word changes at each black site are nonzero modulo 2.
Every next edge crosses black to white and its prior words had equal
parity. All 32 contacts refuse. Reciprocal B restores the same
second post-C ready field, with the extra bit flip.

First C leaves the ready set by parity. Active B also leaves it by
changed material words. The five ready phases are distinct, and the
waits have even total, proving the predicted least periods for all
phases and bits. Every period has ten live C cuts, 32 admissions and
16 word-changing pairs per live cut. The remaining cut contacts refuse.
The counts of B1/B2 are both 8 times the active phase count. There are
160 B0 site events for any one of the prepared complete orbits.

For a complete period, B's local linear word exchanges cancel before
the next live transport. Sitewise rail continuity therefore makes the
integrated linear transfer constant along each row or column. Shift
by two places along the same loop negates the travelling word and
preserves its background, so the integrated linear transfer is also
its own negative. It vanishes. The background's contribution to the
quadratic transfer is linear in that word transfer and cancels. The
remaining per-bond current is the signed sum of unshifted blocks.
Using the initial bit zero gives the independent table in k order:

| d | Period | Scalar winding at k=0,1,2,3,4 |
|---|---:|---|
| 1 | 14 | `5,-5,5,-5,5` |
| J² | 12 | `-5,5,5,5,-5` |
| I² | 12 | `15,15,-15,15,15` |

The p=1 row negates each value. The Hermitian counterpart per edge is
`(W/5)(2+phi)` and a full parallel cut sums exactly four such edges.

## Three-tick controls and local order

In H the changed CORR row has zero background and its half-gap at
`(0,1)` after the second C is `-(1+rho^3)`, with norm
`Theta^-1`. Base has `-(1+rho)`, with norm `Theta`. The selected site
therefore goes from B2 in base to B0 in H, with the same vertical
words before B. At phase one, the positive vertical CLK pair has
inputs `(-2+2rho^2,-2)`. H's admitted transport increases the target
by `delta=rho^2-rho^3`. This is purely anti-Hermitian under conjugation,
so the constant real target background contributes no cross term and
the gain is `h(delta)=2+phi`, scalar +5. Base refuses that pair.

In V, the changed CLK column has zero background and the black target
`(1,0)` has gap `rho(1+rho^3)` in place of `rho(1+rho)`. Thus it also
changes from B2 to B0. The horizontal pair at tick three is `(0,-2rho)`
in V, giving target `-rho J` and transfer `Theta-4=-(2+phi)`, scalar
-5. Base refuses. At tick one the named preparation change gives a
nontrivial fifth-root relative modifier, so every first B still
refuses on parity in both controls. Under NO_B transport remains
separate by rail, leaving the compared axis identical at each cut.
The controls have the same supplied accounts and slotwise norms,
parities and lambda residues. Three ticks give no full-period result.

For the oriented local vertical CLK gate V at the reached base second
post-C field S, the same delta is nonzero modulo 2, since it is
`rho^2(1-rho)`. Besides shifting the source by `-delta`, V first
changes the target CLK parity, so the subsequent local collision L
refuses. Conversely L first is B2, changes the target's CLK parity,
and the subsequent V refuses. Hence `L(V(S))=V(S)` and
`V(L(S))=L(S)`, distinct already at the source. If
`Y=L(V(S))`, the literal four-factor evaluation
`V L V^-1 L^-1(Y)` equals `V(L(S))`, using the actual inverse pair
rotation and B's involution. This is a local gate group witness.
The autonomous run performs one of the orders at the named seam.

## Site merge and port support

Before adding local connectors the separate radiation-port graph is
the disjoint union of four CLK column cycles and four CORR row cycles.
An observed B connector at black parity links a column x and row y
exactly when `x+y` is odd. Actual B changes both radiation words at
each such site during the complete period, so all eight connectors
are present. The component incidence graph on the eight rail cycles
is two disjoint copies of `K_(2,2)`: even-x CLK columns with odd-y
CORR rows, and odd-x CLK columns with even-y CORR rows. Each component
contains 16 port vertices, 16 transport edges and four local links,
hence has first Betti number five. Overall there are 32 port vertices,
40 edges including 32 transport edges, two components and first Betti
number ten. The two ports at the white site `(0,0)` lie in different
components. Collapsing ports sitewise adds identifications beyond
observed B transfers and gives the connected 16-site, 32-edge graph
of first Betti number 17. The possible concatenations of paths in
either static graph do not assert chronological eligibility of a native
field, a new operation at a white site or a physical spatial topology.

## Independent engine boundary

The prior five-coefficient ring engine represents coefficients of
`1,j,j^2,j^3,j^4` and reduces by subtracting the fifth coefficient.
Multiplication by j is cyclic rotation of that list. Its autocorrelation
is the Hermitian norm, and its half-sum of squared coefficient
differences equals the registered scalar account. Contact rotation is
computed as a change of half-gap from the old words; collision guards
compare `norm(J*d)` or `norm(J*f)` directly. These equations agree
with the prospective definitions. This is reusable arithmetic and
transport from the previously frozen blind engine. The new
preparations, trajectory checks, graph recovery and matched controls
are written separately from the fresh primary implementation.
