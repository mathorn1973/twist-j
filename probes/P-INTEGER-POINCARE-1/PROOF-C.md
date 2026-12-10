# C-2I-PHASE-ACTIONS-1 proof companion

NON-CANONICAL. Candidate arguments under the frozen carriers and equations in `PREREG.md`. Public source status applies only to the cited source claims.

## The marked phase factor

The cyclotomic relation reduces `Jφ` to `−(1+j²+j³+j⁴)=j` and `φ²` to `φ+1`. In the principal embedding, `φ=−2 cos(4π/5)>0`, so `φ=(1+√5)/2`. Conjugation preserves this value. The other conjugate pair has `φ=(1−√5)/2`, since the distinct values of `φ` have sum one. For each embedding the real sign of `φ_a` gives

| Embedding `a` | Unit factor of `J_a` | Order | Marked representative on the `j` eigenline |
|---|---|---:|---|
| `1` | `j` | 5 | `T` |
| `2` | `−j²` | 10 | `−T²` |
| `3` | `−j³` | 10 | `−T³` |
| `4` | `j⁴` | 5 | `T⁴` |

For `δ=j−j⁻¹`, the columns of `P=((δ,−1),(0,δ))` satisfy `TP=P diag(j,j⁻¹)`, and `det(P)=δ²≠0`. The first line reads the phase, and the second reads its inverse. The common scalar `jI₂` has determinant `j²`, so it belongs to `U(2)` and lies outside `SU(2)`. The paired matrix `diag(j,j⁻¹)` belongs to `SU(2)`.

In each embedding, `φ_a` is real and different from `±1`. For any Hermitian norm and nonzero `v`, `||J_a v||²=|J_a|²||v||²`, and `|J_a|=|φ_a|⁻¹≠1`. The same failure for any fixed positive definite real norm arising from an inner product follows from the complexified eigenvalue modulus of a real isometry. The reciprocal map `diag(J,φ)` has eigenvalues of unequal reciprocal moduli, an alternating form multiplier `Jφ=j`, and fifth multiplier one. The alternating identity is the stated `RAMIFIED-AREA-WEYL-COVARIANCE [T]` input. A funded state law has to specify its own complete conserved quantity and update.

## Cyclic controls and global characters

Reduction of the marked group is bijective by `COLOR-INTEGRAL-LIFT [T]`. Write `t=((1,1),(0,1))` in `F5`. An elementary multiplication equation gives

```text
C_G(t) = {((a,b),(0,a)) : a = ±1, b ∈ F5} = <t,−I>.
```

The group `<t>` has a unique common fixed line in `F5²`. Its normalizer preserves that line, so its matrices are upper triangular with diagonal `(a,a⁻¹)`. Every such matrix conjugates `t` to `t^(a²)`. The normalizer has order 20. The matrix `w=diag(2,3)` acts by inversion, gives `w²=−I`, and together with `<t,−I>` generates the normalizer. Taking `u=−t` gives `u^10=1`, `u^5=w²`, and `wuw⁻¹=u⁻¹`, the dicyclic presentation. Modulo `±I` the same relation yields `D5` of order ten. The group has one involution. Indeed, any determinant-one `g` with `g²=I` has eigenvalues in `{1,−1}` and is diagonalizable in characteristic five, so it equals `I` or `−I`. This gives the obstruction to embedding `D5`.

For an elementary upper unipotent `U(b)`, its commutator with `w` is `U(3b)`. Such commutators give every upper unipotent, and conjugation by `S` yields every lower unipotent `L(b)`. These generate `SL₂(F5)` by row elimination. The diagonal elimination case follows from

```text
diag(a,a⁻¹) = U(a)L(−a⁻¹)U(a) U(−1)L(1)U(−1).
```

Thus `G` is perfect, in agreement with `COLOR-CORE-2I [T]`. Every homomorphism to an abelian group is trivial. On `<t>` one may send `t` to any fifth root, including the selected `j`. If a character extends to the normalizer, conjugation by `w` forces its value on `t` to equal its inverse. Its fifth power and its square are now both one, so the value equals one. This obstruction also applies to the eigenline character with an inversion-compatible requirement. It concerns a single global group character and gives no decision for phase assignments involving a separate state or connection.

The projective order census gives rotations of orders 2, 3 and 5. The corresponding central extensions have orders 4, 6 and 10. For odd quotient order there are lifts of both the original and the doubled order. Both lifts of an order-two rotation have order four. A subgroup of order five does not depend on which primitive generator is chosen. Its orientations and eigenline characters do depend on a choice.

## Action and return periods

Let `H=Σ_g g†g` in the principal embedding. This form is positive definite because the summands are positive and include the identity. Its invariance follows by permuting the index `g` by right multiplication. An `H`-orthonormal eigenbasis puts the marked group in `SU(2)` and `T` in the form `D(2π/5)`, where `D(θ)=diag(e^(iθ),e^(−iθ))`. On the off-diagonal coordinate of the traceless skew-Hermitian matrices, conjugation by `D(θ)` multiplies by `e^(2iθ)`. Its fixed diagonal axis and the oriented off-diagonal plane give the directed rotation through `2θ`.

For the positive rotation through `2π/n`, this fixes the coherent lift `D(π/n)`. A point of the sphere off the axis and an oriented frame acted on by left multiplication in `SO(3)` each have period `n`. A point on the axis is fixed. Each nonzero spinor has period `2n`, since both eigenvalues are primitive `2n`-th roots, and at iteration `n` every spinor changes sign. In projective equality an eigenray is fixed and any ray with both eigencoordinates nonzero has period `n`. In the pentagonal case `D(π/5)=−T³` and its square is `T`. The marked `T` therefore has spinor period five and projects to a directed `4π/5` rotation. The period ten refers to the coherent lift of the `2π/5` step.

| Rotation sector | Off-axis point or oriented frame | Spinor with coherent lift |
|---|---:|---:|
| Order-two rotation | 2 | 4 |
| Order-three rotation | 3 | 6 |
| Order-five rotation | 5 | 10 |

For `v=(z₁,z₂)`, put

```text
g(v) = ((z₁,−conj(z₂)),(z₂,conj(z₁))).
```

Left multiplication by `q∈SU(2)` sends the first column to `qv`. Right multiplication by `D(θ)` sends the same column to `e^(iθ)v`. Both left and right multiplication by `−I` act antipodally. The left deck action of `G` is free on `SU(2)` and gives the identity on the left coset space `G\SU(2)`. Right multiplication commutes with every deck transformation and hence acts on that quotient. The stabilizer of `Gx` in the right torus consists of `h` with `xhx⁻¹∈G`. At `x=I` it is exactly `<T,−I>`, since the torus is the full `SU(2)` centralizer of the marked noncentral `T` and the finite group calculation gives the intersection.

The stabilizer always contains `±I`. For each remaining `g∈G`, equality `xhx⁻¹=g` permits at most two diagonal `h` in the torus by equality of trace. For each permitted `h` the set of solutions `x` is a translate of its one-dimensional torus centralizer. The exceptional set is a finite union of circles in `SU(2)`. Its complement is open and dense, and there the stabilizer is `±I`. This also computes the kernel of the quotient torus action. The right-action return angles for `G` and a generic `Gx` are therefore `π/5` and `π`, respectively. For the discrete right step `D(2π/5)`, the base point is fixed and generic cosets have period five.

The standard 600-cell in this model has vertex orbit `G`. Right multiplication by a unit quaternion preserves Euclidean products, so preserving the vertex set preserves every face of its convex hull. Preservation of the vertex set under `R_h` gives `h=R_h(1)∈G`. Conversely, `h∈G` permutes the vertex set. In the torus this gives exactly `<T,−I>`. The quotient has a single vertex orbit `G`. Its right stabilizer is the same finite subgroup, so the full torus action on the quotient cannot preserve that vertex set. The finite cellular steps and the continuous right action use the same torus and have different preservation conditions.

## Weyl center and ramified covariance

The monomial labels act as `j^c X^b Z^a e_k=j^(c+ak)e_(k+b)`. Equality of all five images forces equality of `b`, then of `c` using `k=0`, then of `a` using `k=1`. Composition gives the declared group law. Its commutator is central with exponent `ab'−a'b`. This ranges over all of `F5`, so the commutator subgroup equals the center `C5`. Quotient by the center is additive `F5²`. The registered `Z,X` order gives exponent `1`. Literal Weyl holonomy has period five, while its projective action has period one. `FORCE-AS-CURVATURE [D]` supplies the existing physical reading. `FORCE-WEYL-HOLONOMY [T]` is the finite algebra identity.

If the Weyl group receives a homomorphism from perfect `G`, its image is perfect and has central derived group, forcing the image to be trivial. If it maps to `G`, the image order divides both 125 and 120, so the image is abelian and the Weyl commutator is killed. At the level of selected cyclic subgroups a generator-preserving isomorphism exists. At the level of the automorphism group of the Weyl labels there is a separate exact action. With `r=c−ab/2`, composition adds the central term `(ab'−a'b)/2`. Since that alternating product is preserved by `A∈SL₂(F5)`, `(v,r)↦(Av,r)` is an automorphism and fixes the Weyl center pointwise. It is faithful because the induced maps on the additive quotient distinguish all matrices `A`.

The selected reduction of `diag(J,φ)` is `w=diag(2,3)`. Its covariance on the Weyl carrier is implemented by `D e_k=e_(3k)` as in `RAMIFIED-AREA-WEYL-COVARIANCE [T]`. The computation `w t w⁻¹=t⁻¹` places this very matrix in the pentagonal normalizer of the marked finite `2I` carrier. Its inversion of the marked pentagonal generator and its fixed action on the Weyl center are simultaneous exact relations on the respective labeled objects. Matching their two order-five cyclic groups by their generators supplies no global charge and gives no native identification of the two carriers.

## Quotient topology and smooth field controls

For every subgroup `Γ` of the marked `G` in `SU(2)`, quaternion cancellation makes left multiplication free, and finiteness makes the action properly discontinuous. The simply connected `S³` is the universal cover of `Γ\S³` with deck group `Γ`, so the fundamental group is `Γ` and the integral first homology is its abelianization. In the control list, the cyclic subgroups give `C_n`, the quaternion group gives `C₂×C₂`, the binary tetrahedral group gives `C₃`, and the perfect binary icosahedral group gives the trivial group. The trivial subgroup also gives trivial first homology. These cover and first-homology identifications are mathematical assertions on the displayed quotient family.

For the smooth field comparison, choose the standard left-invariant unit coframe on the round unit quaternion sphere, oriented so `dω₁=−2ω₂∧ω₃` and cyclic variants. Every coframe entry descends because left multiplication by each `Γ` element preserves it. With four-volume `dt∧ω₁∧ω₂∧ω₃` and signature `−+++`, the Hodge star sends `dt∧ω₁` to `−ω₂∧ω₃` and `ω₂∧ω₃` to `dt∧ω₁`. Write `a(t)=cos(2t)`. Then

```text
F  = d(aω₁) = a' dt∧ω₁ − 2a ω₂∧ω₃,
*F = −a' ω₂∧ω₃ − 2a dt∧ω₁,
d*F = −(a''+4a) dt∧ω₂∧ω₃ = 0.
```

Here `d(ω₂∧ω₃)=0` follows from the cyclic structure equations, and `dF=0` follows by `d²=0`. At `t=0`, `F=−2ω₂∧ω₃` is nonzero. The same field construction on every specified control demonstrates that existence of a smooth source-free Maxwell field on this fixed round Lorentz product leaves the tested topologies undecided. The computation requires no normalizable zero mode, electromagnetic topology rule, or stream or measure lift.

## Evidence boundary

Public sources read include `STATUS.md`, `POLICY.md`, `AGENTS.md`, `canon/CORE.md`, the relevant `canon/FRONTIER.md` rows, the registry, evidence and dependency tables, the exact `CANON.md` statements for the color and force claims, and the color-ladder and force/Born witness material. `SPIN-LIFT-FORCED [F]` has four inequivalent admitted marked lifts under its own criterion and is a separate public uniqueness result. `COLOR-MEASURE-SELECTION [O]` remains open. Any geometric point or frame period, boundary support, stream, or measure promoted to a physical TWIST-J reading requires its own frozen carrier and applicable layer decision.
