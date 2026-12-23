# C-MAXWELL-2I-MIDPOINT-1

NON-CANONICAL prospective preregistration. No authority. Action layer
`NOT_APPLICABLE` for this mathematical cochain calculation on a supplied
cellular input. Native state identification and cross-layer lifts require
separate gates.
No fixture matrices, spectra or trial trajectories have been inspected.

Public mathematical context from `MAXWELL-BIANCHI`, `MAXWELL-GAUSS-CHAIN`,
`MAXWELL-AMPERE-CHAIN`, `MAXWELL-OBSTRUCTION-P`, and `MAXWELL-CLOSED` keeps
the registered `NOT_APPLICABLE` action layer. The inherited evidence is
`reproduce/maxwell` on its own cubical carriers.

## Carrier and hypotheses

Input is the oriented integer chain complex of the quotient of the 600-cell
boundary by the separately specified left action of the binary icosahedral
group. Write the boundary matrices as `D1`, `D2`, `D3` in increasing degree,
with rows indexing the target and columns the source. The predicted cell
counts are `(1,6,10,5)`. The parent pin freezes the geometry algorithm, its
source and conventions before computing the fixture. The exact generated
fixture and its digest are recorded after execution. If its carrier or chain
types disagree, report the mismatch and stop the topology-specific test.

Use the ordered rational cochain pair `(e,b)` in `Q^f1 ⊕ Q^f2`, subject to
`D1 e=0` and `D3^T b=0`. Orientations and ordering are covariant under
signed coordinate permutations. The mass forms `M1=I` and `M2=I` put one
unit of squared norm on every oriented quotient cell. They are declared
combinatorial weights. No geometric or constitutive Hodge star is assumed.
Define the spatial operator, time step and energy by

```
A(e,b) = (D2 b, -D2^T e)
h = 1
T = (I-A/2)^(-1)(I+A/2)
H(e,b) = (e^T e + b^T b)/2
```

One tick is the displayed Cayley map. The tests do not search other weights,
ticks, integrators, perturbations or fitted normalizations. State equality
is exact coordinate equality. A periodic state has `T^N x=x` for some
integer `N>=1`. A dynamical periodic state also satisfies `Tx!=x`.
An integer orbit has every edge and face coordinate integral at every tick.

Predictions for the supplied case are `D1 D2=0`, `D2 D3=0`, no harmonic
sector inside the two constraints, and no dynamical periodic sector of
the declared unit-step operator. The positive target is any dynamical
periodic rational state in the constraints, which can be scaled by the
common denominator of its finite orbit to give one integral periodic
state. The zero state is excluded from all positive targets. Any nonzero
harmonic state or nontrivial exact root of unity reverses the corresponding
prediction. These predictions are independent of whether the pair-energy
current is nonzero.

## Exact decision

1. Check types, cell counts and both square-zero products. Compute `r1`,
   `r2`, `r3` over `Q` and record the harmonic dimensions
   `f1-r1-r2` and `f2-r2-r3`. Check the optional `F_5` ranks and whether
   the midpoint denominator `2I-A` is invertible there. No real ordered
   energy statement is attached to a finite-field control.
2. Verify `T^T T=I`, `(2I-A)T=2I+A`, and that the constraint rows applied
   to `T` are unchanged. Report the first fractional matrix entry, if any,
   as a whole-coordinate-lattice witness. These identities also admit the
   fixture-independent proof from `A^T=-A` and square-zero.
3. Let `S=D2 D2^T`. Compute its exact monic characteristic polynomial and
   divide out the factor `x^(f1-r2)` to obtain `q(x)` of degree `r2`.
   Construct the integer polynomial
   `P(z)=(z+1)^(2 r2) q(-4(z-1)^2/(z+1)^2)` with exact polynomial arithmetic.
   The nonzero oscillatory sector of `A` has eigenvalues `±i sqrt(lambda)`
   for the nonzero eigenvalues `lambda` of `S`. Its tick eigenvalues satisfy
   `4(z-1)^2+lambda (z+1)^2=0`. Test `P` for divisibility by each
   cyclotomic polynomial `Phi_m` with `2<=m<=2(2r2)^2` and
   `phi(m)<=2r2`. There is no order remainder beyond this bound, since
   `phi(m)^2/m>=1/2` by the prime factor product. For `r2=0` the test is
   empty. The oscillatory sector is automatically in the constraint
   carrier by square-zero. `z=1` is decided by the two harmonic ranks.
4. Report every surviving order, including multiplicity if requested.
   A surviving `Phi_m` gives a nonzero rational kernel of `Phi_m(T)`, so
   its vectors are periodic and clearing finitely many denominators gives
   an all-tick integral orbit. If the harmonic and dynamical sectors have
   no periodic states, every all-tick integral state is zero: positive
   preserved energy bounds the integer tuples in each orbit, and an
   exact inverse turns any repetition into a period at the start.

## Pair energy balance

For `e_bar=(e'+e)/2`, `b_bar=(b'+b)/2`, declare the energy current on an
oriented incidence from face `j` to edge `i` as
`I(i,j)=D2[i,j] e_bar[i] b_bar[j]`. With the two local accounts `e[i]^2/2`
and `b[j]^2/2`, their changes are respectively `sum_j I(i,j)` and
`-sum_i I(i,j)`. This is a local exchange on the edge-face incidence
graph. Reversing the direction of exchange changes its sign. A nonzero
time-integrated current for any periodic orbit would be a divergence-free
cycle current on that graph. A claim of a physical Poynting flow would
require a separately fixed spatial local product, constitutive law and
identification of current and carrier. A current on this incidence graph
supplies no such identification.

## Failure and scope

A type or provenance discrepancy means the frozen topology hypothesis
cannot be tested. Exact failure of a conservation, reversal or constraint
identity falsifies the specified algebraic update or identifies verifier
error. A nonzero harmonic rank or cyclotomic divisor falsifies the
corresponding absence prediction. Report negative and positive results
without changing the time tick, metric or operator. Accepted
single-architecture calculations remain candidate-C in this incubation.
Exact fixture-independent identities may be stated as candidate-T.
