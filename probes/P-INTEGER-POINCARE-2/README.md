# Integer Poincare geometry and closed electromagnetic transport

**NON-CANONICAL.** Exact research audit P-INTEGER-POINCARE-2, owned by
A. M. Thorn / Astra-Poincare-20261210, issue [#2345](https://github.com/mathorn1973/twist-j/issues/2345).
Candidate-C denotes finite computations; candidate-T denotes the scoped
written deductions. Neither label grants public Canon authority.

## Finding

The registered integral binary-icosahedral representation constructs the
regular 600-cell boundary and its Poincare quotient exactly. The topology
is established by a free universal covering, separately from homology.
The construction still chooses the full group as its identification rule.
Its selection by native TWIST-J evolution has not been established.

The preregistered unit-mass midpoint Maxwell model on this quotient is
reversible and conserves positive energy, but has no nonzero periodic
complete field. The desired periodic integer electromagnetic state
therefore fails in that exact model. This does not exclude other declared
constitutive laws, time updates, or current readings.

On the native side there are precise obstructions. The fixed affine
generator alphabet is solvable with prime divisors only 2 and 5. The
fixed branch-linear H3 alphabet has the same restriction on every finite
congruence image and every finite invariant state action. These classes
cannot supply a faithful binary-icosahedral action. The full guarded
nonlinear dynamics is a distinct, unresolved class.

## Authority, custody and reading guide

The public basis was checked at main
`aec3b579fe6ec3c77d44a555bc2f773017ded43f`: Public Canon v119 is ACTIVE,
with content `d54944337246a2360d710a6fb238ef98bc3e89c5` and
`canon-v119` at `25a055708bdc3342d6ccd387dbb29b7a02bdfdea`.
The declared normative hashes and the prescribed post-activation check at
the tagged commit passed. The live public authority, rather than uploaded
higher-numbered snapshots, determined this basis. A branch and issue search
preceded the scoped reservation. Related open work
[#2342](https://github.com/mathorn1973/twist-j/pull/2342) was read at
revision-six head `4c0b82698451277dca1e091732e1673434d5fb14` and remains
unmerged input rather than authority. No competing branch was edited.

The accepted source pin is
`b6e03b3a66ab60e57a75f9f80794f87d30a89e26`.
Its `PREREG.md` SHA-256 is
`9048e7bdc5d6cc8bd9669f8c91e53d936367923a60246e8d8380d3bda040fd70`.
Its `verify.py` SHA-256 is
`d97f956079cfb47bfa787457a975e1bb90b864eafc573694c843a24efc13af0e`.
The verifier checks all 19 frozen companion-file hashes before importing
the mathematical modules. This report, `PROOF-D.md` and the run/result
records were written after the accepted execution; they are not described
as pre-execution documents. The D proof was already stated prospectively
in the frozen `PREREG-D.md`.

| Topic | Frozen specification and implementation | Written reasoning / countercheck |
|---|---|---|
| Geometry | [PREREG-A.md](PREREG-A.md), [geometry.py](geometry.py) | [PROOF-A.md](PROOF-A.md), [break_geometry.py](break_geometry.py) |
| Maxwell | [PREREG-B.md](PREREG-B.md), [maxwell.py](maxwell.py) | [PROOF-B.md](PROOF-B.md), [break_maxwell.py](break_maxwell.py) |
| Phase and controls | [PREREG-C.md](PREREG-C.md), [phase.py](phase.py) | [PROOF-C.md](PROOF-C.md) |
| Native bridge | [PREREG-D.md](PREREG-D.md), [native.py](native.py) | [PROOF-D.md](PROOF-D.md), [break_native.py](break_native.py) |
| Source paper | [SOURCE-AUDIT.md](SOURCE-AUDIT.md) | Direct smooth-field derivation and interpretation limits |
| Complete evidence | [verify.py](verify.py), [EXPECTED.txt](EXPECTED.txt) | [RUN.md](RUN.md), [RESULT.md](RESULT.md) |

## A. Exact geometry [candidate-C and conditional candidate-T]

Start with `O=Z[j]`, `j^4+j^3+j^2+j+1=0`, and the literal registered
matrices

```
S = ((0,-1),(1,0)),      T = ((j,1),(0,j^-1)).
```

Their closure contains exactly 120 matrices and reduces bijectively to
`SL2(F5)`. The real trace form

```
2 <x,y> = tr(x^-1 y)
```

is evaluated with integer pairs in `Z[phi]`, where `phi^2=phi+1` in the
principal real embedding. It equals the Euclidean inner product of quaternions
after a single invariant Hermitian unitarization. That existence argument
does not use a numerical fit. The verifier supplies all 120 matrices,
their exact four algebraic coordinates, and their doubled frame Gram
matrix in `EXPECTED.txt`.

Edges have doubled inner product `phi`. The triangle and tetrahedron
cliques give the exact supporting facets. Strict support inequalities,
two tetrahedra on every triangle, antipodal closure, a nonsingular frame
and facet connectivity prove that no convex-hull facets were omitted.
The 14,400 maximal flags form one symmetry orbit. Thus this is the regular
600-cell, not merely a graph with the desired counts.

| Dimension | Cover cells | Full left-group quotient cells |
|---|---:|---:|
| 0 | 120 | 1 |
| 1 | 720 | 6 |
| 2 | 1200 | 10 |
| 3 | 600 | 5 |

Every cell orbit has 120 elements. A nontrivial left multiplier cannot fix
a point of the quaternion sphere; a setwise cell stabilizer would fix its
barycenter. The explicit stabilizer checks agree with this argument.
The quotient is a cellular decomposition with simplex face identifications.
All six edges have both endpoints at its one vertex. It is not an abstract
simplicial complex with five tetrahedra and distinct vertices.

### Oriented boundaries

In the primary lexicographic orbit bases, `D1=(0,0,0,0,0,0)`, and

```
D2 =
 1  1  1  1  1  0  0  0  0  0
 0  0  1  0  1  1  1  1  0  0
-1 -1  0  0  0  0  1  1  1  0
 0 -1  0  0 -1 -1  0  0  1  1
 1  0  0  1  0 -1  0 -1  0  1
 0  0  1  1  0  0  1  0  1  1

D3 =
-1 -1  0  0  0
 0  0 -1 -1  0
 1  0  1  0  0
 0  0  0  1 -1
 0  1  0  0  1
-1  0  0  1  0
 0 -1  0 -1  0
 0  0 -1  0 -1
-1  0  0  0  1
 0  1 -1  0  0.
```

The stored attaching signs give `D1 D2=0`, `D2 D3=0`. Their ranks are
`0,6,4`, and every nonzero Smith factor is one. Hence

```
H0 = Z,       H1 = 0,       H2 = 0,       H3 = Z.
```

The primitive top cycle in this orientation is `(1,-1,-1,1,1)`, up to
overall sign. The independent golden-quaternion construction gives a
different signed cell basis, the same Smith factors and the same spectrum
of `D2 D2^T`. Its matrices are also included in the exact transcript.

### Fundamental group and identity

The origin is interior to the convex hull. Radial projection gives an
equivariant homeomorphism of its boundary to `S^3`. The free left action
therefore gives a 120-sheet cover with simply connected total space.
It is the universal cover, with deck group `2I=SL2(F5)`. Consequently

```
pi1(2I\S^3) = 2I.
```

The quaternion representation identifies the standard binary icosahedral
action, so this is the Poincare sphere up to homeomorphism without a fixed
external orientation convention. Its homology alone would not have
established that identity. Selecting the full group as deck group is still
an input: the trivial subgroup gives `S^3`, and the central subgroup gives
`RP^3`, using the very same geometric cover.

## B. A fixed Maxwell model and a negative result [candidate-C]

The public Maxwell chain identities transfer at their algebraic scope:
the two boundary composites vanish. Their transfer does not choose a
metric, a Hodge operator, a time step or a spatial energy current. The
source `MAXWELL-CLOSED [D]` does not supply these missing data on this new
complex.

Before seeing any boundary matrix or spectrum, the following control was
fixed on edge and face cochains:

```
e in Q^6,  b in Q^10,
D1 e=0,    D3^T b=0,
M1=I6,     M2=I10,
A = ((0,D2),(-D2^T,0)),
x' = (2I-A)^-1(2I+A)x,
energy = (e^T e+b^T b)/2.
```

These are declared unit cochain mass forms. They identify each cochain
space with its own dual, so the adjoint of the coboundary is a transpose.
They are not asserted to be the metric Hodge star induced by the regular
tetrahedra. In particular, face and edge spaces have ranks ten and six:
an unspecified identification between them cannot be a square curl.
A geometric discrete Hodge star would have to specify primal and dual
complexes and their weights. Here the two rectangular maps form one
skew-adjoint block operator, whose square is exactly testable.

Skew-adjointness proves positive energy conservation and reversal by
`A -> -A`. The Gauss constraints are invariant. These properties hold
exactly, without floating point or sources. However, the time map is
rational and not generally an integer-lattice map; its `(0,0)` entry is
`11/61` in the displayed basis. Its denominator matrix remains invertible
modulo five, which is an arithmetic control rather than an integer-energy
interpretation of an F5 orbit.

The electric and magnetic stationary dimensions are both zero. The
dynamic carrier has dimension twelve. Its squared frequencies satisfy

```
det(xI-D2 D2^T)
 = x^6-30x^5+315x^4-1300x^3+1575x^2-750x+125
 = (x^2-10x+5)^3.
```

Thus the squared frequencies are `5+2 sqrt(5)` and `5-2 sqrt(5)`, each
with multiplicity three in `D2 D2^T`, or three rotation planes per
frequency. In `-A^2` on the full constrained carrier each occurs six times.
These exact algebraic numbers are spectral
readings of integer matrices. They are not an identification with the
smooth `curl X=-2 X/R` law: no radius or native unit conversion has been
derived here.

For a tick eigenvalue `z`, substituting
`x=-4(z-1)^2/(z+1)^2` gives

```
P(z)=(61z^4-44z^3+46z^2-44z+61)^3.
```

The pinned two implementations agree on every expanded coefficient.
They test all possible cyclotomic divisors: degree at most twelve gives
`phi(m)<=12`, hence `m<=288`; there are 25 relevant orders above one.
None divides `P`. The eigenvalue one is absent on the constrained carrier.
Therefore there is no nonzero exactly periodic complete field, over
`R`, `Q`, or `Z`.

An additional algebraic explanation of the same frozen output is visible
without choosing any new operator. Set `t=z+z^-1`. The quartic becomes
`61t^2-44t-76=0`, so `t=(22 +/- 32 sqrt(5))/61`. Its degree-two trace is
`44/61`, which is not an integer. It is not an algebraic integer, whereas
`z+z^-1` would be one for a root of unity. This explains the period
obstruction also at the polynomial level.

Energy bounds every all-tick integer orbit to finitely many integer states.
Reversibility would turn repetition into a period. Hence zero is the only
constrained initial state whose entire orbit remains integral. On the
unconstrained 16-dimensional carrier there is a four-dimensional static
magnetic kernel; those vectors violate the magnetic Gauss constraint.
Omitting that constraint would give a false unrestricted no-state claim.

There is an exact local incidence balance. With midpoint variables,

```
I_ij = D2[i,j] e_mid[i] b_mid[j],
Delta(e_i^2/2) = sum_j I_ij,
Delta(b_j^2/2) = -sum_i I_ij.
```

This is energy exchange on the edge-face incidence graph. A spatial
Poynting current on the quotient needs an additional defined reading.
The no-period result concerns the complete field, and does not by itself
exclude a constant or periodic current reading of an aperiodic field.

## C. Phase, returns and control spaces [candidate-C / candidate-T]

In the principal embedding, `J=j/phi`: multiplication by `j` preserves
norm and has order five; multiplication by `J` scales the squared norm
by `phi^-2`. Iterating J cannot conserve a fixed positive norm of a
nonzero isolated carrier. For the registered pair `diag(J,phi)`, the
alternating form is multiplied by `J phi=j` at each step and returns
after five steps. This is not per-step conservation of that form or
automatic conservation of positive energy. A funded combined update
must provide its own total energy law.

The marked matrix T is conjugate to `diag(j,j^-1)` and has order five.
The scalar `j I2` has determinant `j^2` and is a different operation.
Conjugation by `diag(exp(i theta),exp(-i theta))` rotates spatial vectors
through `2 theta` in the adjoint representation. That rotation acts on
a full SO(3) frame by left multiplication. Therefore T projects to
directed rotation `4pi/5`,
while `-T^3` projects to `2pi/5`, has order ten, and squares to T.

| Coherent positive frame step | Off-axis point / full SO(3) frame return | Nonzero linear spinor return |
|---|---:|---:|
| `2pi/2` | 2 | 4 |
| `2pi/3` | 3 | 6 |
| `2pi/5` | 5 | 10 |

Fixed-axis points and projective eigenrays have separate equalities and
can already be fixed. The central `-I` is invisible to the spatial
adjoint frame, changes the sign of a linear spinor, and is a deck
identification on the left spherical quotient. An electromagnetic field
return must be determined using its tensor carrier and pullback law;
spinor sign alone is not an electromagnetic sign rule.

Left deck transformations act as the identity on the quotient. Right
circle multiplication descends because it commutes with them. Its generic
return angle is `pi`, and its exceptional return angles are `pi/2`,
`pi/3`, `pi/5`. This is the geometric source of the relative returns
`T_flow/2,T_flow/3,T_flow/5` once the common speed and clock have been
supplied; `T_flow` denotes a time, distinct from the marked matrix T. At the
base quotient point the discrete right step T is already fixed; generic
quotient points have period five under that step. The single quotient
vertex therefore does not move through five distinct vertices.
Only the ten torus elements in the finite centralizer preserve the
600-cell vertex set. The continuous circle is not a continuous family
of cellular automorphisms of this finite decomposition.

There is a precise phase match in the smooth control below. In its fixed
descended left-invariant frame, set `F=E+i cB`. Then

```
F(t,x) = A exp(i tau)(X1-iX2),       tau=2ct/R,
s = T_flow/5 = pi R/(5c),
F(t+s,x) = j F(t,x).
```

On an exceptional order-five energy path, its endpoint after s is the
same quotient point x. The complex field has undergone an electric-magnetic
duality phase rotation and is not equal to its initial nonzero value;
its complete return takes five such intervals. This comparison uses the
same fixed frame, not pullback by the derivative of the return map or a
transported frame. It is an exact smooth-control identity derived from
the displayed field, not a discrete native tick or a deck-group character.

Perfectness gives `Hom(2I,C5)=0` and `Hom(2I,U(1))=0`. The eigenline phase
on a selected cyclic subgroup is valid locally. It cannot extend as a
global character, even to its order-twenty normalizer: conjugation there
inverts the fifth-order generator. This statement concerns flat group
characters; it does not eliminate nonflat local connection holonomy or
the separate right circle action.

The group generated by the public Weyl pair on the five-state carrier
has order 125, with center and derived group of order five. Direct group
homomorphisms cannot carry its nontrivial central
commutator to or from 2I. There is, however, an exact faithful action
of `SL2(F5)` on the centered Weyl labels **by automorphisms**:

```
(v,r) -> (Av,r),       A in SL2(F5).
```

It preserves the alternating product and fixes the central phase.
The finite verifier checks this covariance. Thus there is a useful exact
algebraic relation, without a new global abelian charge or a native
identification of the two carriers.

### Why a closed smooth flow does not select 2I

For the left quotient by any tested subgroup, the universal cover gives
`pi1=Gamma` and `H1=Gamma_ab`:

| Group | Order | Integral H1 of the quotient |
|---|---:|---|
| Identity | 1 | 0 |
| `C_n`, `n=2,3,4,5,6,10` | n | `C_n` |
| `Q8` | 8 | `C2 x C2` |
| `2T` | 24 | `C3` |
| `2I` | 120 | 0 |

This is the specified finite control list, not a new classification of
all finite SU(2) subgroups. The Poincare sphere is distinguished from
these nontrivial tested alternatives by perfect fundamental group and
vanishing integral H1, but S3 also has vanishing H1. Native selection of
the nontrivial perfect deck group has not been supplied.

On a round sphere of radius R, the left-invariant unit fields satisfy
`curl X_a=-2 X_a/R`. They descend under every finite left subgroup.
For `tau=2ct/R`, the smooth source-free field

```
E  = A(cos(tau) X1 + sin(tau) X2),
cB = A(sin(tau) X1 - cos(tau) X2)
```

has constant positive energy density `u=epsilon0 A^2` and nonzero
Poynting vector `S=-cu X3` for `A!=0`. Parametrizing energy paths by
`S/u=-cX3`, their spatial streamlines close already on S3 and on every
control quotient. On S3 their return time is `2pi R/c`; when the subgroup
contains `-I`, the generic return is `pi R/c`. The full field at a fixed
spatial point has time period `pi R/c` on all these controls, a different
equality from the return of a moving energy path. The exceptional shorter
path returns in the 2I case are geometric
stabilizers, not a derivation of the amplitude, R or an integer tick.
This proof is reproduced in `SOURCE-AUDIT.md`; it does not assume the
paper's physical interpretation. In particular, amplitude quantization
is not derived by this Maxwell solution.

Vanishing H1 and H2 do not forbid closed circulation: closed loops can
be null-homologous and dynamic coexact fields need not be harmonic zero
modes. The static Hodge theorem cannot be used to dismiss the smooth
construction, nor to select its topology.

## D. Native bridge and remaining gates

The native obstruction proofs and the 240-slot conserving supplied
representation are in `PROOF-D.md`. Their practical consequences are:

| Question | Outcome and boundary |
|---|---|
| Fixed recurrent native words | Order 100, no element of order three; nontrivial commutators are q/r translations |
| All five fixed affine generators | Solvable 2,5 enclosure; every homomorphism from perfect 2I is trivial |
| Fixed H3 branch-linear words | Solvable finite congruence images and finite invariant actions; no faithful 2I action in this class |
| Full guarded native H3 or selected U | Not decided by the fixed-word arguments |
| Permutations on 240 encoded slots | Exact conserving group action exists with supplied preparation/labels/permutations |
| Literal spin T on two native slots | Standard account changes from 2 to 4; direct identification fails |
| Full native U in a finite fixed-Q closed H3 host | All-time fixed finite reading impossible by periodicity versus the Thue-Morse checkpoint trace |
| Periodic partial electromagnetic reading | Remains possible in principle; no realization supplied |
| Emergent ratios 2:3:5 | Not derived; fixed-word classes have no order-three group element |

The mathematical comparison is NOT_APPLICABLE to physical layers until a
reading is specified. The native obstructions concern L1. The source
COLOR-CORE-2I, COLOR-INTEGRAL-LIFT and FORCE-WEYL-HOLONOMY claims have their
own NOT_APPLICABLE scope; they are not silently reassigned to L4.

`PREREG.md` names six prospective research gates: native action (L1 to
L1), space reading (L1 to L2), boundary (L2 to L3), field support (L3 to
L4), transport (L4 to L5), and physical measure (L5 to L6). They are
contracts for possible future work, not registered or passed public gates.
Each needs its own fixed domain, equality, data, resource accounts and
falsifier. The native-action gate must explicitly declare whether guards,
SWAP operations, extra clocks or infinite hosts are admitted.

This probe does not close COLOR-MEASURE-SELECTION, PHOTON-MASSLESS-PHASE,
QUANT-SUBSTRATE, TRACEKERNEL-CURVATURE-FORCING or the related apparatus
obligations. It provides exact geometry and scoped exclusions that a
proposed closing construction must respect.

## Verification and follow-on contributions

The team comprised the coordinating Astra on D, a second Astra on A, and
two Sol agents on B and C. Before output comparison, the countercheck
authors used frozen specifications and different arithmetic mechanisms:
golden quaternions versus integral matrices; determinant interpolation
versus Faddeev-LeVerrier coefficients; affine-basis images versus homogeneous
matrix closure. Their custody statements are in the three BREAK files.
After the run, the same agents challenged the topology, period exclusion,
phase equality and native scope proofs. These are same-session checks,
not external independent scientific acceptance.

The exact local run completed with exit zero and empty stderr on Linux
x86_64 / CPython 3.12.16. The repository's unchanged required workflow
must establish the x86_64/aarch64 pair at one PR head with identical stdout.
`RUN.md` records only the observed local leg; the pull request check records
are the evidence for the public architecture pair.

P-INTEGER-POINCARE-1 failed before a completed scientific transcript because
the wrapper compared a tuple to a list. Its separate ABANDONED disposition
is [PR #2344](https://github.com/mathorn1973/twist-j/pull/2344). The consumed
identifier was not resumed. The new source pin changes the comparison to
lists on both sides, with the same mathematical modules, metric, step and
falsifiers. Its exposure and lineage are stated before the successor run.

The four topic packages above can be reviewed separately while retaining
one shared probe identity and exact transcript. Useful next PR scopes are:

1. A native guarded-action experiment with a fixed funded carrier and total
   reader, testing whether it escapes the proved fixed-word obstructions.
2. A constitutive-law and time-update derivation from that native carrier,
   preregistered before its spectrum, including a spatial energy-current
   reading and full period equality.
3. A target-independent topology-selection comparison over all admitted
   native alternatives, with the perfect-group or another arithmetic
   discriminator derived rather than imposed.

These follow-on scopes are proposals, not claims that the missing bridges
have been built. The main question remains open for the full native
system. It is settled negatively for the declared fixed-word and frozen
Maxwell routes, with the separate boundaries stated above.
