# A quadratic five-phase texture on the marked Hodge conic

Owner A. M. Thorn. The active Public Canon v119 is pinned at 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. The target is a finite L1 map and its exact cubic invariant. [Public reservation #2222](https://github.com/mathorn1973/twist-j/issues/2222) · [Native Hodge conic and the two linked carriers](https://github.com/mathorn1973/twist-j/blob/canon-v119/probes/P-J-C5-HODGE-CONIC-ATLAS-1/RESULT.md)

## 1. Equation and falsifier

For every symmetric quadratic form h on the public residual W₅ over F₅, let vᵢ span the conic point indexed by Sylow subgroup i. On the linked negative real Hodge carrier let Pᵢ be its positive-metric line projector. Fix a primitive complex fifth root ζ, q=ζ−ζ⁻¹, and define

    kᵢ=h(vᵢ,vᵢ),   tᵢ=ζ^(kᵢ)+ζ^(−kᵢ),   A=Σ tᵢPᵢ,   B=Σ tᵢ²Pᵢ,
    H₁=A,    H₂=B+q[A,B],    I=Tr([H₁,H₂]³).

The t values are independent of projective representatives because λ²=±1 for λ∈F₅*. We test I=−4800q³ at exactly 1200 of the 15625 forms and I=0 at the others. In the nonzero case the six axes carry exactly two of each of the three possible real phase values. Roots are marked by a choice of complex orientation; ζ↦ζ⁻¹ sends I to −I. Both matrices are Hermitian on the specified complexification.

More generally, on a three-valued field write Eₐ for the sum of projectors of one label. Put A=ΣfₐEₐ, B=ΣgₐEₐ for arbitrary independent real triples f and g. Define Δ=(f₀−f₁)(f₁−f₂)(f₂−f₀) and L=(f₁−f₀)(g₂−g₀)−(f₂−f₀)(g₁−g₀). On the free orbit the target exact polynomial is I=−(192/625)q³Δ L³. A nonzero value outside that orbit, an opposite sign or coefficient, or a mismatch in any of the stated partitions falsifies the corresponding target.

## 2. Code and acceptance

Run the self-contained standard-library verifier from the project root:

    python3 probes/P-HODGE-CONIC-QUADRATIC-CUBIC-1/verify.py

All numerical acceptance decisions are equalities or comparisons of rational numbers, exact elements of Q(√5), nonnegative integers or F₅ residues. The verifier takes no external files. Every terminal must return zero, have empty stderr and produce byte-identical complete stdout ending “native quadratic conic atlas cubic classification PASS”. Public readback of issue pin, commit and both file SHA-256 digests precedes formal execution. Two distinct clean Linux architectures are required.

## 3. Complete carriers and table

The table uses the exact six labels and lines of the pinned predecessor verifier (SHA-256 96a5b86448ed10333de9e1e126c55f5365d09e917b65367652c9baa4aecf40e3). Columns are ordered by its sorted six Sylow subgroups, with least nonidentity generator shown in image-notation on 0,1,2,3,4. Set u=(−3−√5)/2, v=(−3+√5)/2. The real metric is proportional to the positive matrix with diagonal 3 and off-diagonal 1. Each P is the metric projector x(xᵀG)/(xᵀGx). The residual Gram in its named basis has rows (2,4,0),(4,2,4),(0,4,2). All 31 finite projective points are enumerated and its isotropic locus must equal these six. [Predecessor source](https://github.com/mathorn1973/twist-j/blob/canon-v119/probes/P-J-C5-HODGE-CONIC-ATLAS-1/verify.py)

| Generator | Real line | Finite line |
| --- | --- | --- |
| 12340 | (1,u,1) | (1,3,1) |
| 12403 | (u,u,1) | (1,3,2) |
| 13042 | (v,v,1) | (1,0,2) |
| 13420 | (v,1,1) | (1,4,1) |
| 14023 | (1,v,1) | (1,0,3) |
| 14302 | (u,1,1) | (1,4,3) |

The two linked group generators have F₅ rows (0,0,1),(1,0,2),(0,1,3) and (1,4,0),(3,3,0),(4,1,1). They generate 60 matrices acting faithfully on these points. Rank-one real projectors must add to 2I and their off-diagonal trace Gram entries must equal 1/5. Every form h is encoded by six ordinary coefficients of x²,y²,z²,xy,xz,yz, so mixed coefficients are twice the corresponding symmetric Gram entries. Each of the 5⁶ coefficient tuples is sampled exactly once.

The private exploratory suite already saw the cubic coefficient in ordinary Cartesian coordinates, its independent native Hodge coefficients, orbit counts, the coarse rank table, and the 1200 forms. The present formal gate uses a separately frozen portable arithmetic implementation. New formal controls require all split quadratic factors to pass an independent geometric test in the dual finite plane, both discriminant square classes, all null-metric shifts and all nonresidue rescalings. A separate set of projective representative changes is frozen. No random fixture or post-pin adjustment is used.

## 4. Proof and systematics

**Why the other textures have zero cubic.** A rotation stabilizing the whole field commutes with H₁,H₂. Any nonidentity element of the faithful real three-dimensional rotation group has complex eigenspaces of dimension at most two. The commutator on each is traceless. In dimension one it vanishes; in dimension two Cayley–Hamilton gives zero trace of its cube. This proves zero in characteristic zero for every field with a nontrivial stabilizer, even for an arbitrary Hermitian pair commuting with that symmetry.

Any binary coloring stabilizes a subset of six points, whose orbit has at most twenty elements. A ternary coloring of sizes 4,1,1 stabilizes an ordered pair, leaving a subgroup of order two. For 3,2,1 fix the singleton; its stabilizer is D₅ and some reflection of the remaining pentagon fixes the chosen two-element subset. The other sizes are 2,2,2. An involution of A₅ fixes two axes and exchanges two pairs. Its only matching preserved block by block pairs the two fixed axes and the two transposition pairs. In Cartesian icosahedral coordinates (0,1,±φ),(1,±φ,0),(±φ,0,1), one such matching has all three coordinate half-turns in its pointwise block stabilizer. Because they are conjugate, all fifteen involutions occur in triples in these matchings. Thus five of fifteen unordered matchings have residual symmetry and ten yield 60 free labelled patterns. Direct enumeration checks the full orbit and every matching without assuming these group counts.

**Cubic formula.** With C=[A,B], D=[A,C], the traces Tr(C³), Tr(CD²) and Tr(C²[A,C]) vanish by transposition or cyclicity. Therefore I=q³Tr(D³). Since ΣE=2I, C=L[E₁,E₂]. Rotation equivariance and transitivity of the 60 free labelled patterns realize every label permutation. Consequently Tr([A,[E₁,E₂]]³) is alternating in f, homogeneous cubic and proportional to Δ. For a direct symbolic audit set r=f₁−f₀, s=f₂−f₀. Compute the four coefficients before assigning r,s by traces of the products of [E₁,[E₁,E₂]] and [E₂,[E₁,E₂]]. On each of the ten matchings they must be exactly (0,192/625,−192/625,0). On the other five they must all vanish. This supplies the general identity in characteristic zero. In the physical fifth-root readout fₐ=tₐ and gₐ=tₐ², hence L=Δ. The distinct real values are 2,φ−1,−φ, the roots of (x−2)(x²+x−1). Their squared Vandermonde is 125. This gives the signed coefficient −4800. The sign of q is tracked separately.

**Residual forms.** A nonsingular conic over F₅ with a rational point has the parametrization [s:t]↦[s²:st:t²] after projectivity. The restrictions of homogeneous quadratics are all binary quartics; the original conic spans the one-dimensional kernel. At [1:x] for x∈F₅ and [0:1], the six values satisfy a single sum-zero relation by the sums of powers through degree four. Projective lifts in the displayed original table can change single signs, immaterial to t. On any free 2+2+2 pattern, both ±1 entries must have opposite signs and both ±2 entries must have opposite signs to satisfy that relation. The only possible zero is the sum zero in both pairs, since {0,±2} intersects {0,±4} modulo five only in zero. Thus four evaluation vectors and twenty actual forms realize each free texture. There are 240 evaluations among 3125, and 1200 forms among 15625. For six unconstrained residues without the quadratic-source requirement the comparison count is 60·16=960 of 15625 independent labels.

**Independent split-form test.** A split rank-two ternary quadratic has two distinct projective linear factors. The 31 dual lines comprise 6 tangents, 15 secants and 10 external lines. Two distinct secants have at least three conic zeros. Two tangents or a tangent and secant supported on the same pair of zeros preserve a half-turn of the two axes. A tangent and external line have just one zero. The only remaining two-zero configuration is a secant and an external line. Their stabilizers have orders four and six. Each external stabilizer is the dihedral normalizer of its order-three rotation subgroup (the ten external lines are a transitive orbit, with the cyclic nonsplit projective torus of order three). A fixed secant stabilizer is a four group; each of its three nonidentity involutions belongs to exactly two external stabilizers. The intersection has order dividing two, so six of the ten external lines have a common involution with the secant, four have trivial intersection. A shared involution scales the factor product by ±1 and preserves its real texture. The 15·4·4=240 oriented scalar forms on the free secant/external pairs are the only possible split positives. The new checker independently enumerates every dual-line pair, its actual common stabilizer and all four scalings and compares that criterion to the texture classified above. It separately tests zero for all remaining singulars. This checks sufficiency as well as accounting for possible obstructions.

## 5. Frozen thresholds

Exactly 60 of 729 textures are free and form one orbit with normalized counts 2+2+2. Of 15 unoriented matchings precisely ten pass the exact nonzero symbolic identity, the others vanish. Of 15625 forms precisely 1200 pass. The singular, nonsingular-square and nonsingular-nonsquare subcounts must be 240,480,480. Replacing the tensor by itself plus the public isotropic metric or by a nonsquare scalar multiple must preserve its decision across the entire domain. The split-form criterion must hold for all 1860 nonzero scalar multiples of split rank-two forms and exhaust the 240 singular positives. No sampled negative can be discarded. Failure of an auxiliary control prevents the corresponding conclusion.

## 6. Action layer and scope

L1. The proof classifies a specified composition of two native mathematical carriers with an explicitly added quadratic tensor, Hermitian maps and a marked complex orientation. A nonzero algebraic invariant of this kind would obstruct a common antiunitary symmetry of the two Hermitian matrices in an appropriate physical implementation. No implementation as fermion masses, chiral multiplets, actual symmetry breaking, signal or measured CP violation is being derived. The use of a three-dimensional Hodge carrier already specifies the dimension of the model matrices. Occupied phase values, pairs of axes and mass eigenvectors are separate mathematical objects. The completeness and physical lift requested by GENERATIONS-L3 are unaffected. [Existing predefinition #685](https://github.com/mathorn1973/twist-j/issues/685) · [Open typed gate](https://github.com/mathorn1973/twist-j/blob/canon-v119/canon/GATES.tsv#L5) · [Original physical commutator invariant](https://doi.org/10.1103/PhysRevLett.55.1039)
