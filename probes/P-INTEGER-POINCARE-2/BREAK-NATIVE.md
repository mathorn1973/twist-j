# Blind fixed-word countercheck for Lane D

NON-CANONICAL. The basis is Lane D's preregistration and the literal Canon
generator formulas. The primary Lane D implementation was not consulted.
Freeze this source before execution. The check is a same-session blind
implementation, with separate computational logic and known target counts.

## D1 exact method and independent algebra

Represent each affine action by the seven images of the origin and the
six unit points. Two affine actions agree if and only if these images
agree. Repeated application of a literal generator to these seven points
explores the generated group's entire action, since every generator
squares to the identity. The closure has a cap at the first 101st
distinct frame. Orders use affine interpolation of the seven images to
apply each found action repeatedly. Enclosure membership uses the six
linear image differences from the origin. No homogeneous 7 by 7 matrices
or composition of their entries enter the breaker.

**[Candidate-T direct derivation]** The coordinate translations on `(q,r)`
are normal in the recurrent group, because all three letters act on
`(q,r)` with linear part `-I`, and their piston maps have zero dependence
on `(q,r)`. The three ordered commutators, read from right to left, translate
the fiber by `(3,0),(3,3),(1,3)` respectively. The first two generate all
25 fiber translations, so these translations are a subgroup of the
recurrent group. Modulo them `d=e`, and `b,d` commute and square to one.
Their four distinct linear parts give four quotient elements. Hence the
group has order 100 and its derived subgroup is precisely the 25 fiber
translations. Lagrange's theorem excludes order three. The two cosets
with fiber linear part `-I` consist of involutions. The fourth coset has
fiber linear part `I`, and exactly one of its 25 members has zero fiber
translation. Its piston linear part has order two and squares to the
identity on the piston from the quotient relations. The resulting order
histogram is `{1:1,2:51,5:24,10:24}`.

**[Candidate-T enclosure]** Write `L=epsilon P` and let the parameters of
two actions have subscripts 1 and 2, with action 2 applied first. The
composite has

```
L = L1 L2, delta = delta1 delta2
alpha = L1 alpha2 + alpha1 delta2
t = L1 t2 + alpha1 v2 + t1
u = delta1 u2 + u1, v = delta1 v2 + v1
```

The diagonal data constitute an abelian group of order 16 in the complete
enclosure, and the 10 independent `F5` entries of its kernel give order
`5^10`. Composition is closed. Every action is invertible by its diagonal
blocks, and a finite closed subset containing the identity and consisting
of invertible maps is a group. Its kernel is a finite 5-group, so the
extension is solvable and has only prime factors 2 and 5. All five literal
generators obey `epsilon=delta`. The generated diagonal image has order
8 because `d` supplies the common sign, `a` the first Klein permutation
and `db` the second. The weaker order-16 enclosure already proves the
absence of a nontrivial perfect `2I` image in this fixed-word class.

## D2 all-depth proof challenge

**[Candidate-T conditional proof assessment]** The claim requires one
common per-site basis, not a basis adapted separately to each generator.
The basis requirement holds. Each `C` pair map is the identity modulo
`lambda` in raw coordinates, since `rho=1` there and `2` is invertible.
It therefore stays the identity in the common per-site basis. A `B`
branch is diagonal there, since it fixes the centers and multiplies the
differences by `J,I`, which reduce to `2,3`. Admitted linear formulas are
invertible because `rho,J,I` are units and the center change of basis is
invertible over `O[1/2]`. Mixing pairs across distinct sites causes no
problem for the common-basis reduction of `C`.

Every quotient `O[1/2]/lambda^m` is the same finite ring as
`O/lambda^m` because 2 has a nonzero residue and is a unit at each depth.
On the reduction kernel, the groups `I+lambda^k M_d` have successive
quotients inside additive `M_d(F5)`: for `k>=1` the cross term in a
product is in `lambda^(k+1)`. Nilpotence of `lambda` makes every such
element invertible in this finite ring. Thus the reduction kernel is a
5-group, even at depths where the ring has characteristic above 5. The
reduction image lies inside the abelian `(C4)^N`. Every congruence image
is solvable and has only the prime factors 2 and 5.

A nonzero element of `O[1/2]` has finite `lambda` valuation, since powers
of 2 are `lambda` units and a nonzero numerator in `O` cannot be divisible
by arbitrarily high powers of the nonunit prime `lambda`. The latter also
follows from its nonzero integral norm, with `N(lambda)=5`. The matrix
group is separated by the combined reductions. Every image of perfect
`2I` in each solvable congruence image is trivial, hence its image in the
matrix group is trivial. The same separation excludes a nonidentity
element of order three. This argument leaves arbitrary abstract quotients
of the infinite matrix group undecided.

For a finite exact invariant set, choose one depth greater than the finite
maximum of one nonzero coordinate-difference valuation per distinct pair.
Reduction is injective on the set. Two matrices with equal reductions
then have equal action on all its points. The resulting permutation group
is a quotient of a subgroup of a solvable finite image. For two phase
sheets, retain the sheet labels in this reduction. The sheet-independent
flip permits a semidirect product with the two factors exchanged. A flip
chosen according to the evolving state would require a new action class.

## Left/right phase check

**[Candidate-T conditional derivation]** For a quotient by left
multiplication of `Gamma` on unit quaternions, the right action by
`h(s)=exp(s u)` descends for any fixed unit imaginary `u`. A return of
`[q]` occurs exactly when `h(s)` is in `q^-1 Gamma q`. Hence a central
parameter value `h(s)=-1` returns every point when `-1` is in `Gamma`.
A shorter point return requires additional stabilizer elements; its
period can depend on the chosen orbit. For an angle normalized as the
adjoint rotation of the perpendicular frame, the rotation is by `2s`,
so the central return is a full frame rotation. A right action and a
left action must not be interchanged in this argument.
