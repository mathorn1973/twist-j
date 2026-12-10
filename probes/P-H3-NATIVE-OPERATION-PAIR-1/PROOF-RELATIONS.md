# Native history equivalence and operation-state relations

NON-CANONICAL analytical proof at L1. The input is the complete native
carrier and the exact complementary-block periods in PREREG.md.
The two-cell complexes are mathematical presentations on operation
states. The analysis below uses no spatial face rule.

## Ready charts and completion

Write (m,n)=(9,5) for both nine/five preparations and (7,6) for the
seven/six preparation. Under F^2 the two projected even-time phase
indices advance separately by one, of respective least periods m,n.
Because m and n are coprime, every ordered pair of indices occurs
exactly once in the even cuts of the first 2mn ticks. The shared bit
excludes an odd full return. Any even return is divisible by 2m and
2n, hence the whole least period is P=2mn. These claims are about
literal marked words, including the fixed white matter and the
additional fixed CLK word in the c=1 case.

The first Y-plus-bit return is A=F^(2n), and the first X-plus-bit
return is Bop=F^(2m), at every seam. For (9,5), let the projected
indices be (i,k)=(5a,-b) modulo (9,5). A adds five to i and Bop adds
nine to k, so they increment only a and only b, respectively.
These increments are taken after 10 and 18 physical ticks.
For (7,6), take (i,k)=(-a,b) modulo (7,6). A adds six to i and Bop
adds seven to k, with the same unit changes of a or b, after 12 and
14 ticks. Thus both maps close on all complete ready states. The
endpoint inverse maps have positive realizations A^(m-1) and
Bop^(n-1). They implement inverse changes of state at the seam.
A macro followed by its positive inverse executes the full positive
round, retaining its native events.

A signed operation word acts on endpoints by its exponent sums
modulo (m,n). In particular all these endpoint maps commute, and
the endpoint group is C_m times C_n. Coprimality makes that group
cyclic of order mn. This statement concerns the actual fixed-duration
powers, even when their effects at seams act on distinct factors.

For a positive word w, write alpha(w), beta(w) for the counts of A,
Bop. Its complete fine native trace from s is the prefix of length

    T(w) = 2n alpha(w) + 2m beta(w)

of the unique native trace from s, including full cuts, local events,
and elapsed time. The apparent choices of cut locations within this
prefix are external markings. Two such traces at the same s are
literally equal iff T agrees. In ABop versus BopA the first macro cuts
are F^(2n)(s) and F^(2m)(s), and differ in both comparisons because
the chart identifies different unit increments. After removing the
externally marked cuts there is one and the same full trace. A^m and
Bop^n both refine to P ticks, whereas the empty history has length zero.

The commuting relation sorts all positive words by generator.
Equal duration gives n times the difference of the A counts plus m
times the difference of the Bop counts equal to zero. Since gcd(m,n)=1,
the difference is (mr,-nr) for an integer r. If r is nonnegative,
the first sorted word has at least mr A occurrences and they can
be exchanged for nr Bop occurrences by A^m=Bop^n. If r is negative,
perform the exchanges in the other word. All words used are positive
with nonnegative counts, and every exchange preserves elapsed time.
Consequently these two relations generate the complete forward trace
equivalence.

## Finite complexes and integral invariants

The operation graph consists of vertices (a,b), the positive A edge
from (a,b) to (a+1,b), and the positive Bop edge from (a,b) to
(a,b+1), with the stipulated modular indices. There are V=mn vertices
and E=2mn edges. The movements generate a connected graph.
Choose a tree of V-1 edges, for instance the A strand at b=0 up to
a=m-1 together with the Bop strands from b=0 to b=n-1 at every a.
Each chord defines a cycle by traversing the oriented chord once
and returning on the unique tree path. Any integral cycle minus
the sum of these fundamental cycles weighted by its chord
coefficients is supported on the tree. Peeling leaves then gives
zero, proving that the chord coefficients are integral coordinates
on the cycle group. The boundaries of tree paths from a base
vertex to all other vertices give the basis e_v-e_base of the
integral zero-sum sublattice of vertex chains. Thus D1 has V-1
nonzero Smith factors, all one. In the graph alone, H1 has rank
E-V+1=mn+1. Contracting the spanning tree is a homotopy equivalence
to a bouquet of that many circles, so the fundamental group is free
of rank mn+1.

Now fill the mn ordered squares. The lift with integer coordinates
(a,b) has exactly the unit squares of the plane. Quotient by the
translations (m,0) and (0,n) yields precisely the given complex.
The plane is simply connected and the translations act freely and
properly discontinuously, so the fundamental group is Z^2. The two
positive axial round loops give its ordered generators u,v. The
complex is a torus, with H0 and H2 both Z. Its H1 is Z^2 by
abelianization of the separately proved fundamental group. In
particular, the image of the square boundaries in the integral
cycle group is saturated, of rank mn-1. Thus the square D2 has
only unit nonzero Smith factors.

Attach exactly one more disk along the based positive A round
followed by the reverse of the positive Bop round. Its attaching
map represents uv^-1. Van Kampen imposes exactly the normal closure
of uv^-1 on the square torus fundamental group, producing Z.
No translated extra disk is needed for this calculation. Its
integral H1 is Z. This identifies the axial generators while
leaving the common round as a generator. The disk increases the
rank of the integral boundary image to mn, which is still
saturated, so D2 has mn unit factors. Its kernel has rank
(mn+1)-mn=1. There are no 3-cells, hence H2 is Z. The old oriented
sum of all squares remains a nonzero cycle, and is retained as a
generator. All three complexes share H0=Z.

Both chain programs are to form D1 from the literal source and
target indices and D2 from the corresponding signed attaching
paths. The independent chain checker recovers integral chord
coordinates and verifies by reconstruction that every attaching
chain lies in the cycle lattice. It computes Smith factors in that
lattice by elementary integer operations. Swaps, sign changes and
adding integer multiples of another row or column are unimodular.
The Euclidean reduction clears a pivot column and row. If the
pivot fails to divide a remaining entry, adding that entry's row to
the pivot row brings a nondivisible entry into the reduction and a
strictly smaller nonzero remainder becomes the next pivot. Once a
pivot divides the remaining block, operations within that block
preserve divisibility. This yields the actual Smith factors and
retains information about torsion that rational ranks would omit.

## Chronological refinement and limitations

Refine each positive A or Bop graph edge by its 2n or 2m consecutive
edges in the actual directed native chronology. There are P full
chronology states before the first literal return. Ignoring
orientation only to discuss the ordinary path group, that cycle
graph has H1=Z and H2=0. Each positive axial round maps to its
positive unit loop. Each displayed square or round-comparison
boundary maps to an identical fine path followed by its
mathematical reversal, hence is null by path reduction in the
cycle graph. The refinement extends over all stipulated disks.
On the square torus it sends (u,v) to (1,1) on winding generators
and kills precisely the round difference. On the final complex it
induces an isomorphism of fundamental groups. These assertions
derive the attaching relations and survival of the common round
by the given fine-history comparison. They assign no disk to the
nonzero round itself. The P-vertex chronology graph and the
operation complexes have different chains and different H2.
A topological reversal used to read a boundary is not a backward
native command.

Every complete state of autonomous deterministic H3 has one future
fine trajectory. All positive executions from a given complete
state are prefix-comparable. Equal elapsed time forces literal
equality of the whole complete trace. A mutable program or opcode
supplied as part of the complete initial state can differ between
runs, but that changes the initial state. Since H3 is reversible,
different complete initial states cannot merge to one complete
state in the same number of ticks. Fixed-duration powers on a
single orbit are cyclic, and the commuting endpoint maps here
cannot yield a nontrivial operator commutator or a nonabelian
binary icosahedral action. These restrictions do not give a
classification of externally controlled or differently prepared
architectures, or of state-dependent stopping policies.

All native slots and the bit are included at each comparison seam.
The full trace is a mathematical record of those ticks and events.
An installed recorder of invocation boundaries would distinguish the
two segmentations in ABop and BopA. If an added accumulator stored
the exact integrated current A_t on a designated cut with nonzero
period current W, after r complete periods it would have
A_(rP)=A_0+rW. Therefore the added complete state would not return
after P, and a bounded-state record cannot encode those exact
unbounded accumulated values. An externally specified residue
recorder modulo M with update by the current returns to its
initial residue after M/gcd(M,W) periods, so the augmented full
period would be P M/gcd(M,W), provided the register has no feedback
on the native dynamics. Such a register would need its own
realization and resource account. State closure here concerns
only the supplied full native H3 apparatus with its own matching
bit, and equality of elapsed histories separately retains duration.
