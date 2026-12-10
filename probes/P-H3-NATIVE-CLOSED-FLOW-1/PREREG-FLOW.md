# Native H3 closed flow and trace-current quantization

Prospective L1 module for `P-H3-NATIVE-CLOSED-FLOW-1`, reservation #2347.
All field and account assertions use the unchanged H3 equations in the
public basis declared by the root preregistration. The earlier prospective
lane furnished a direct derivation of the three base seeds and two reading
controls. The present finite replay is fixed before scientific execution.

## Carrier and current equality

Use the complete `4 × 2` torus with all four `O=Z[j]` rails in the order
`(r0,r2,CLK,CORR)` and matching bit `p`. Sites are ordered by `x*ny+y`.
At preparation, `p=0`, only row-zero `CORR` is nonzero and its four ordered
words are `(a,b,-a,-b)`. At every tick apply the literal H3 `C`, `B` and
matching-bit flip. Edges are oriented in the positive native axis
direction, including wrap bonds. The four complete accounts retain
all four rails, including all zero coordinates.

Write `h(w)=w conjugate(w)` and `q(w)=Tr_(Q(j)/Q) h(w)/2`. On each
actual pair `(u,v)->(u',v')`, directed from `u` to `v`, define

```
Delta_h = h(v')-h(v) = h(u)-h(u')
Delta_Q = q(v')-q(v) = q(u)-q(u').
```

Unused bonds and refusals contribute zero. B preserves the sum at each
site and contributes zero among spatial sites. On the fixed zero-matter
sector B is inactive, including its radiation-rail changes. A complete
period means exact equality of every ring word and the matching bit, with
no earlier positive return. Scalar and Hermitian windings mean their
integrated currents across the seam `(3,y)->(0,y)` over that complete
least period. The current is a transfer of the native arithmetic account.

## Frozen five-case equal-stock roster

Set `rho=j^2`, `J=1+rho`, `D=1-rho`, and use the principal embedding
`phi=(1+sqrt(5))/2` for the ordering of the first real place. Each seed
has complete account `(Qm,Qr,Qh,Q)=(0,0,8,16)` and least complete period
ten. In the table, every active row-zero bond has the specified current.
All other actual contacts have both currents zero. Each row-zero bond
occurs five times in the period, so the two windings are five times their
respective current columns. The embedding signs use the principal place
first and its other real conjugate second.

| Seed | `a` | `b` | `Delta_h` | `Delta_Q` | Embedding signs of `Delta_h` |
|---|---|---|---|---:|---|
| FWD | `2` | `0` | `2+phi` | `5` | `+,+` |
| REV | `0` | `2` | `-(2+phi)` | `-5` | `-,-` |
| ZERO | `1+rho^2` | `1-rho^2` | `0` | `0` | `0,0` |
| DENSITY_ALIAS | `J` | `-D` | `-(2+phi)` | `-5` | `-,-` |
| TRACE_BLIND | `J` | `D` | `1-2phi` | `0` | `-,+` |

The ordered railwise scalar density of ZERO and DENSITY_ALIAS agrees at
every even full cut, retaining the matching bit and complete conserved
accounts. At odd cuts it differs. ZERO and TRACE_BLIND have equal
railwise scalar density at every full and post-C cut and equal
zero scalar currents. Their Hermitian seam currents differ.

## Frozen family and proof contracts

For `n=-3,-2,-1,0,1,2,3`, set center `s=1`, half-gap `d=n`, hence
`a=1+n`, `b=1-n`. Predict the same least period ten, both ring sums zero,
Hermitian stock `4(n^2+1)`, scalar stock `8(n^2+1)`, all row-zero contact
currents `Delta_h=n(2+phi)` and `Delta_Q=5n`, and scalar seam winding
`25n`. The exact formulas in `PROOF-FLOW.md` cover all integer `n`.

For any admitted H3 contact, the scalar transfer obeys

```
Delta_Q = Tr_(Q(j)/Q)(s (1-conjugate(rho)) conjugate(d)) in 5 Z,
```

where `s,d` are the integral center and half-gap. Refused contacts have
zero current. In the parity-admitted anti-periodic family, any nonzero
scalar transfer requires `Q>=16`, attained by `n=1` and `n=-1`.
This minimum concerns that explicitly supplied family and arithmetic
account. The theorem and the universal divisibility claim use the
written proof, with finite cases serving as an audit.

## Exact run and falsifiers

For each fixed seed and each of the seven family inputs, run ten ticks
with the common exact H3 core. Check all 32 integral rail words, C and B
cuts, accounts on both stages, old and new bits, B tags, C admissions,
every edge endpoint transfer, signed site continuity and exact inverse.
Check the explicit word at every cut, no earlier complete return and
exact return at tick ten. Reverse the complete period. Sum each separate
row-zero bond and check seam and all cross-sections. Reproduce complete
trajectories for the five fixed inputs. Report each of the seven family
cases by its stock, exact period, signed transfers and windings.

A mathematical counterexample to the table, matching derivation,
embedding signs, continuity, reading equalities, trace divisibility or
anti-periodic minimum rejects that named assertion. A failure of code or
source custody is handled as such. The setup, signs, horizons, comparison
data and expected values stay fixed through the formal execution.

An electromagnetic field, calibrated energy, independently derived
preparation, different topology, active readout, longer memory or a
physical reading are separate claims. Equality of scalar profiles here
concerns these fixed preparations and the specified sampling, and gives
no broader statement about all possible local readers.
