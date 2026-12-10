# Proof of closed H3 current in the anti-periodic sector

L1 exact deductions for the H3 law identified in the project
preregistration. The local trace law below applies to all of its native
binary C contacts. The complete closed-state and minimum-stock statements
use the specified anti-periodic preparation on the `4 × 2` torus.

## The native contact account and quantization

In an admitted contact with initial words `a,b`, the center
`s=(a+b)/2` and half-gap `d=(a-b)/2` belong to `O=Z[j]`. The pair
is `(s+d,s-d)` before C and `(s+rho*d,s-rho*d)` after it. The two
quadratic Hermitian terms `h(s),h(d)` are unchanged by rotation of
the gap. Put `z=s(1-conjugate(rho)) conjugate(d)`. The Hermitian head
gain and tail loss are both `z+conjugate(z)`. With
`q(w)=Tr_(Q(j)/Q) h(w)/2`, the scalar transfer is therefore

```
Delta_Q = Tr_(Q(j)/Q)(z).
```

The ring map `O -> F5` given by `j -> 1` is defined by the cyclotomic
relation. It sends `1-conjugate(rho)` to zero. Consequently, if
`z=z0+z1*j+z2*j^2+z3*j^3`, then `sum_i zi=0 mod 5`. For the nontrivial
four fifth roots, the trace of `1` is 4 and of `j^i` for `i=1,2,3` is
`-1`. Thus `Tr(z)=5z0-sum_i zi` is a multiple of 5. A refused
contact leaves the pair fixed and has zero transfer.

The difference of the head's account fixes the current on the ordered
native pair. At a site, C changes the sum over its four rails by the
sum of incoming currents minus outgoing currents. In B, the two
center norms stay fixed. On an active branch the material half-gap
and radiation half-gap have their norms exchanged, so B preserves the
sum over the site. This gives the full-tick site continuity equation.
The same calculation works in the real ring `O^+` and after trace.
Reversing the contact gives the negative of its endpoint transfer.

## Guard admission, complete period and winding

At matching bit zero, the horizontal row is `(a,b,-a,-b)` with
`a-b in 2O`. Write its first C outputs as

```
A = s+rho*d, B = s-rho*d.
```

On the next matching the ordered pairs are `(B,-A)` and `(-B,A)`.
Their differences are `a+b` and `-(a+b)`, both in `2O`.
For `(B,-A)` the center is `-rho*d` and the half-gap is `s`.
After C its words are `rho*b,-rho*a`. The other pair has the
opposite words. Hence, restoring coordinate order, the second C yields
`rho*(a,b,-a,-b)`. Multiplication by `rho` preserves parity and
both norm accounts. The argument therefore repeats every pair of ticks.
All material stays zero, so the first B condition has zero material
gap and the second cannot have a nonzero radiation gap with zero norm.
Neither branch ever fires.

The even full cuts have bit zero and the word row `rho^k*(a,b,-a,-b)`.
The odd full cuts have bit one and row `rho^k*(A,B,-A,-B)`. If the seed
is nonzero, no odd cut returns because the bit differs. At an even
return `rho^k=1` since `O` has no zero divisors and the initial row has
a nonzero entry. Since `rho` has exact order five, the least complete
period is ten.

The even matching carries `h(B)-h(b)` on each of its two positive
row-zero bonds. The odd matching carries `h(a)-h(A)` on its two
bonds. Pair conservation makes these values equal, and the common
phase multiplications in the next pairs leave the values unchanged.
They therefore give one identical Hermitian transfer and one identical
scalar transfer on each row-zero bond in every two ticks. All other
rails and row-one bonds contribute zero. A ten-tick cycle carries
five times these per-contact values across every vertical cut, including
the specified seam. Both signs of nonzero winding are sustained by
exact recurrence under the unchanged autonomous law.

## Minimum stock and all integer multiples

For the anti-periodic row the complete stock is

```
Q = 2(q(a)+q(b)) = 4(q(s)+q(d)).
```

The native positive trace form on an integer coefficient vector `v`
is `2q(v)=5 sum vi^2-(sum vi)^2`. For nonzero `v`, `q(v)` is a
positive integer. The value 1 would give `(sum vi)^2=3 mod 5`, which
is impossible. Thus `q(v)>=2` for nonzero `v`. A nonzero scalar
transfer requires both `s` and `d` nonzero, since either zero makes
the trace product zero. Hence `Q>=16` for nonzero scalar winding
in this family. This reasoning does not classify state stocks in
other H3 sectors.

Take `s=1,d=n` for arbitrary integer `n`. Then `a=1+n,b=1-n` have
equal parity and are not both zero. Since `rho+conjugate(rho)=-phi`,
the Hermitian transfer is `n(2+phi)` and the scalar transfer is
`5n`. The stock is `8(n^2+1)` and the winding is `25n`. In particular
`n=1` and `n=-1` attain the same anti-periodic minimum 16 with opposite
nonzero scalar winding. Arbitrary integer `n` realizes every scalar
contact value in `5 Z` by the applicable preparation. Large `n` uses
the stated larger stock.

## Fixed controls and reading limits

The first C pairs and their initial scalar densities suffice to evaluate
and audit the fixed predictions:

| Seed | `(A,B)` | Initial `(q(a),q(b))` | Post-C `(q(A),q(B))` |
|---|---|---|---|
| FWD | `(J,D)` | `(8,0)` | `(3,5)` |
| REV | `(D,J)` | `(0,8)` | `(5,3)` |
| ZERO | `(1+rho^3,1-rho^3)` | `(3,5)` | `(3,5)` |
| DENSITY_ALIAS | `(2rho,0)` | `(3,5)` | `(8,0)` |
| TRACE_BLIND | `(1+rho^2,1-rho^2)` | `(3,5)` | `(3,5)` |

Here `h(1-rho)=2+phi` and `h(1-rho^2)=3-phi`, since
`rho^2+rho^-2=phi-1`. Therefore TRACE_BLIND carries the nonzero
Hermitian transfer `1-2phi` in one place and `2phi-1` in the other.
Its scalar trace is zero. In ZERO the first C conjugates both input
words and keeps both individual Hermitian norms equal. FWD has
positive Hermitian current in each real place, since the current
values are `2+phi` and `3-phi`, both positive. REV and DENSITY_ALIAS
have the negatives of those currents.

At even full cuts every seed repeats its scalar railwise density
through the common phase factor. ZERO and DENSITY_ALIAS therefore
have the same entire even-cut scalar observation, matching bit and
complete conserved accounts, yet scalar windings differ. In the
ZERO and TRACE_BLIND comparison the entire scalar observations of
both stages, and the scalar currents, agree, with different Hermitian
windings. The field words and their phase are not determined by these
scalar observations. These are mathematical observations of a given
state history. An active reader would require its own dynamics,
resources and preservation conditions.

The current is local to the stated H3 stage and arithmetic account
on the supplied torus. No constitutive tensor, electromagnetic
polarization, SI energy, independently derived space selection or
native preparation is introduced.
