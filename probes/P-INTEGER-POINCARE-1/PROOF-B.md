# C-MAXWELL-2I-MIDPOINT-1 derivations

NON-CANONICAL. Candidate-T conditional algebra for the supplied finite
cochain model. Action layer `NOT_APPLICABLE`. Numerical classification
awaits the exact quotient fixture.

## Midpoint and energy

Let `D1 D2=0` and `D2 D3=0`. With unit mass forms the two adjoints are
ordinary transposes. Set `A=[[0,D2],[-D2^T,0]]`. Then `A^T=-A`, and `2I-A`
is invertible. If `(2I-A)x=0`, multiply by `x^T` over the reals to get
`2||x||^2=0`. Its integer determinant is nonzero and the inverse is rational.
The same argument applies to `2I+A`. The Cayley map
`T=(2I-A)^(-1)(2I+A)` has inverse obtained by reversing the sign of `A`.
The midpoint equation is

```
e'-e = D2 (b'+b)/2
b'-b = -D2^T (e'+e)/2.
```

The energy change is the inner product of `(x'+x)/2` with `x'-x`, hence
zero by skew symmetry. The two constraints are separately invariant,
by applying `D1` to the first equation and `D3^T` to the second. The
same proof gives orthogonal energy conservation on the whole coordinate
space. The real energy is strictly positive on every nonzero state.

## Harmonic sector versus the dynamic sector

The Cayley map has `Tx=x` exactly when `Ax=0`. On the constraint carrier,
the electric part of that kernel is `ker D1 ∩ ker D2^T`. Because `im D2`
is a subspace of `ker D1`, the electric harmonic dimension is
`f1-rank D1-rank D2`. On the magnetic side, `im D2^T` is a subspace of
`ker D3^T`, so the magnetic harmonic dimension is
`f2-rank D2-rank D3`. Orthogonal projections in these rational spaces are
rational. Vanishing harmonic dimensions therefore settle the static part
over both `Q` and `R`.

Set `S=D2 D2^T`. For any eigenpair `S v=lambda v` with `lambda>0`, put
`w=D2^T v/sqrt(lambda)`. Then `D2 w=sqrt(lambda) v` and the span of
`(v,0)` and `(0,w)` is a rotation plane for `A`, with eigenvalues
`+i sqrt(lambda)` and `-i sqrt(lambda)`. Both basis vectors satisfy the
constraints. These planes account for the full range of `A`, since
`rank S=rank D2`. Thus the characteristic polynomial of `S`, after
removing the origin factors, gives the entire dynamic spectrum.

For `mu=±i sqrt(lambda)`, the tick eigenvalue satisfies
`z=(2+mu)/(2-mu)`. It cannot equal `-1`, and
`lambda=-4(z-1)^2/(z+1)^2`. Let `q` be the reduced characteristic
polynomial of `S`, of degree `r`. The polynomial

```
P(z)=(z+1)^(2r) q(-4(z-1)^2/(z+1)^2)
```

has exactly the tick eigenvalues of the dynamic sector as its roots,
with multiplicity. There is no root at `-1`, since the highest power in
`q` is monic and `P(-1)=(-16)^r`. Also `P(1)=4^r q(0)` is nonzero.

## Exhaustion of periods

If an eigenvalue is a primitive root of order `m`, its rational minimal
polynomial is `Phi_m` and has degree `phi(m)`. Therefore `Phi_m` divides
`P`, and `phi(m)<=2r`. For `m=product p^a`,

```
phi(m)^2/m = product p^(a-2)(p-1)^2 >= 1/2.
```

Each odd-prime factor is at least one, and the factor for `p=2` is at
least one half. Consequently `m<=2(2r)^2`. The finitely specified
cyclotomic test is complete. Restricting to rational input still gives
a nonzero periodic state for any survivor: `Phi_m(T)` has a rational
kernel because its rational matrix is singular over `C`, and for `m>=2`
that kernel lies in the dynamic sector. Clearing the denominators jointly
across the finite trajectory produces a periodic integer orbit.

In the other direction, a bounded sequence of integer tuples has finitely
many values. Every all-tick integral orbit is bounded by the preserved
positive energy, so it repeats. Invertibility makes its initial state
periodic. The same argument applies to any fixed discrete lattice in the
finite-dimensional real carrier. The resulting integer obstruction is an
implication of the selected energy and time map, independent of the
denominator of any particular matrix entry.

## Local exchange

Write `e_bar=(e'+e)/2` and `b_bar=(b'+b)/2`. The midpoint equations and
`(a'^2-a^2)/2=(a'-a)(a'+a)/2` imply the local balances

```
Delta (e_i^2/2) =  sum_j D2[i,j] e_bar_i b_bar_j
Delta (b_j^2/2) = -sum_i D2[i,j] e_bar_i b_bar_j.
```

Each paired term is invariant under reorientation of either cochain cell,
because the incidence coefficient and its associated cochain coordinate
both change sign. The balance uses the incidence graph and the declared
unit masses. A periodic orbit gives a divergence-free sum of paired
currents over its period by telescoping the node balances. A physical
flow on the quotient needs a spatial definition of current and a proved
relation to the cell cochains.
