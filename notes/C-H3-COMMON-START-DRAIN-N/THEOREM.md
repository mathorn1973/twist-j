# Conditional common-start drain and its return boundary

NON-CANONICAL incubation. NO AUTHORITY. L1. Claim #2145.

Status: conditional candidate-T for the algebraic statements proved here.
No scientific program was executed to write this proof. No statement here
asserts preservation of the original work, arrival of the drain, an actual
native trajectory, or a successful retention gate.

The frozen experiment is PREREG.md at
`220fe5d83fc75c8f1abbe1d8675a94f0d0f55884`.
The unchanged law is `reproduce/h3-referenced-record/verify.py` at public
main `6f2e112aafc4f3aca4222bb4bf3dced1d79fe2ed`, SHA256
`4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd`.
The supplied original preparation is the predecessor's model.py, SHA256
`7b2f12553efe075e97a3814e68b6402690d1f66c389e1a6c45694aeccd91365d`.
The predecessor is draft PR #2144 at
`b87bc1747f597e26a8c19767594e9b0e946df83b`,
`notes/C-H3-COMMON-START-LINK-N/`. Its model and finite conclusions are
NON-CANONICAL supplied premises. Its failures remain unchanged.

## 1. Law and explicit stock

Work in O=Z[j], with `1+j+j^2+j^3+j^4=0`, in the ordered coefficient
basis `(1,j,j^2,j^3)`. Set

```text
rho=j^2, eta=1-rho, J=1+rho, Jinv=-j-j^2.
```

An admitted C pair has `a-b` in `2O` and obeys

```text
a'=a-eta*(a-b)/2,
b'=b+eta*(a-b)/2.
```

An odd difference is refused. Admitted C preserves the sum and rotates
the half-difference by rho. B acts only when both material and radiation
differences are even. With material half-difference d, radiation
half-difference f, `h(z)=z*conjugate(z)` and `gamma=h(J)`, it takes B1 when
`d!=0` and `h(f)=gamma*h(d)`, and B2 when
`f!=0` and `h(d)=gamma*h(f)`. Their updates are respectively
`(d,f)->(J*d,Jinv*f)` and `(d,f)->(Jinv*d,J*f)`, with the two centers
retained. These are the unchanged supplied laws.

The single preparation has the following exact values, obtained by direct
multiplication and the cyclotomic relation:

| Symbol | Coefficients |
|---|---|
| fA | (3,2,1,1) |
| dstar | (1,-1,-3,-1) |
| d0=Jinv*eta | (-1,-2,-2,0) |
| ft=J*d0=eta | (1,0,-1,0) |
| w=eta^2 | (0,-1,-3,-1) |
| b=-dstar-8 | (-9,1,3,1) |
| g=b+2*w+2*ft | (-7,-1,-5,-1) |
| cplus=b+2*w+ft | (-8,-1,-4,-1) |
| Gplus=cplus+d0 | (-9,-3,-6,-1) |
| rplus=cplus-d0 | (-7,1,-2,-1) |
| D=rplus+2 | (-5,1,-2,-1) |

The predecessor's local discriminator, specialized to receiver_tag=1,
m=1,k=0, has negative input `(d0,-d0,g,b)`, which is idle, and positive
input `(d0,-d0,g,b+2*w)`, which takes B1. The positive output is

```text
(ft,-ft,Gplus,rplus).
```

For completeness, the negative half-difference is
`fminus=ft+w=eta*(2-rho)`. Direct algebra gives
`gamma^2-3*gamma+1=0`, `h(eta)=4-gamma` and
`gamma^-2=8-3*gamma`. Consequently

```text
h(fminus)=h(eta)*(9-2*gamma),
gamma*h(d0)=h(eta).
```

Negative B1 would require `9-2*gamma=1`, but their difference is
`2*(4-gamma)=2*h(eta)>0`. Negative B2 would require
`9-2*gamma=gamma^-2`, but their difference is `1+gamma>0`.
Both exclusions are exact, since nonzero Hermitian norms are positive
in either real embedding. In the positive cell f=ft=J*d0, so B1's
condition holds and the stated output follows directly.

This is a local law calculation with a supplied input, not a claim that
the entire new preparation delivers it. The predecessor's THEOREM.md
also proves its broader nominal local classification. The new frozen
programs audit these two concrete cells only after their joint execution
release.

The exact nine-slot incoming stock, in raw index order, is

| Raw index | Slot | Incoming value |
|---:|---|---|
| 15 | CORR(0,3) | D |
| 87 | CORR(3,3) | -fA |
| 110 | CLK(4,3) | fA |
| 111 | CORR(4,3) | -fA |
| 114 | CLK(4,4) | fA |
| 135 | CORR(5,3) | b |
| 158 | CLK(6,3) | g |
| 159 | CORR(6,3) | b |
| 183 | CORR(7,3) | D |

There is no material replacement. The stock's exact complete account is

```text
Sm=0,
Sr=2*b+g+2*D=(-35,3,-3,-1),
H=4*h(fA)+2*h(b)+h(g)+2*h(D),
Q=4*q(fA)+2*q(b)+q(g)+2*q(D)=694.
```

Here `q(z)=(5*sum(z_i^2)-(sum z_i)^2)/2`. Direct substitution gives
`q(fA)=13`, `q(b)=222`, `q(g)=92`, and `q(D)=53`.
These are stock identities, not evolved-field accounts. Every outgoing
radiation value is retained in the same ordered position of an inert
reserve. The preparation is therefore a reversible whole-slot exchange,
not deletion, free radiation, or a native preparation mechanism. The six
original incoming source material values and both diagnostic bank donors
remain additional paid resources under PREREG.md.

## 2. Initial parity isolation is only a C-only fact

The unchanged original odd-row CORR value is

```text
E0=2*eta*J*(2-rho)=(8,6,2,4).
```

At original full0 the row3 CORR sequence, in column order, is

```text
(D,E0,E0,-fA,-fA,b,b,D).
```

Its four relevant parities are distinct:

```text
E0 = (0,0,0,0) mod2,
-fA = (1,0,1,1) mod2,
b = (1,1,1,1) mod2,
D = (1,1,0,1) mod2.
```

For bit0, every paired edge of this row has different endpoint parities
and refuses. For bit1, every paired edge has equal endpoint values.
Thus C alone fixes this initial radiation row under either matching.
In particular the equal D values at columns7 and0 have a purpose under
the wraparound matching; a single unguarded D slot would be a different
preparation.

This fact does not prove that D survives to relative110. B acts on
complete cells, can change radiation and its parity, and can therefore
alter subsequent C behavior. Original material work, all source slots,
bank and archive comparisons, all25 actual inputs and all50 donor
controls remain explicit finite obligations. Neither their success nor
their failure is inferred from initial parity isolation.

## 3. Conditional drain at relative111

Relative111 is absolute225. Its matching bit is zero, so the horizontal
receiver CORR contact is `(6,7)` at row3. Simultaneously, the receiver's
material rails and CLK have the vertical contact between rows2 and3
in column6. These are different native contacts with separate hypotheses.

Assume the native-write contract has supplied the stated full110
receiver cell, and `CORR(7,3)=D` at that same cut.

### Positive branch

For a=1 the horizontal input pair is `(rplus,D)`. Its difference is
exactly -2. Therefore C admits it and gives

```text
CORR(6,3)'=rplus+eta=(-6,1,-3,-1),
CORR(7,3)'=D-eta=(-6,1,-1,-1).
```

If the vertical CLK contact leaves the receiver CLK equal to Gplus,
the post-C radiation difference is

```text
Gplus-(rplus+eta)=2*d0-eta=(-3,-4,-3,0).
```

It is odd in the fixed integral basis. Thus the receiver B at111 is
idle, independently of its norm conditions. To conclude literal material
retention, one must additionally establish that the vertical material C
contact has left the receiver pair equal to `(ft,-ft)`. The horizontal
drain formula does not prove this separate condition.

### Negative branch

For a=0 the receiver CORR is b, and

```text
D-b=2*w+ft-d0+2=(4,0,-5,-2).
```

It is odd, with parity `ft-d0=j^2 mod2`. Hence C refuses the pair
`(b,D)`, leaving both entries unchanged. If the vertical material and
CLK contacts also leave `(d0,-d0,g)` unchanged, the receiver still has
the same negative-idle cell as the local discriminator and B remains
idle. There is no norm shortcut that dispenses with those actual
vertical prerequisites.

### Exact scope

Together these implications prove the proposed DRAIN111 mechanism under
the explicit full110 input and vertical-contact hypotheses. They do not
establish those hypotheses for any actual or crossed trajectory.
Stationarity of CORR(0,3) throughout the prefix is not required by this
local implication. Its first motion and that of CORR(7,3) remain useful
diagnostics, while the DRAIN111 gate requires the exact column7 value
at full110. The negative branch does not itself prove a clean S6 class
or preservation of the old archive.

## 4. An isolated drain pair returns after five contacts

There is a second conditional boundary. It prevents interpreting this
two-slot construction as a permanent sink merely because111 refuses B.

Start with the positive full110 receiver radiation `(Gplus,rplus)` and
the neighboring CORR value D. Suppose, through post-C119:

1. the receiver CLK remains Gplus;
2. the intervening even-relative-tick C contacts `(5,6)` and `(7,0)`
   leave the two drain CORR entries unchanged; and
3. B at the neighboring archive cell does not change its CORR value.

The pair's center is `rplus+1` and its initial half-difference is -1.
After k successive `(6,7)` contacts it is therefore exactly

```text
(rplus+1-rho^k, rplus+1+rho^k).
```

Every such C is admitted since its input difference is an even multiple
of a power of rho. The contacts occur at relative111,113,115,117,119.
For k=1,2,3,4 the receiver radiation difference is

```text
2*d0-1+rho^k.
```

It is odd. Indeed the nontrivial powers of rho are respectively
`j^2,j^4,j,j^3`; none is1 modulo2 in the fixed basis. Receiver B is
therefore idle at these cuts, and at the intervening cuts if the stated
isolation conditions hold. This inactivity is a consequence, not an
extra assumed material law.

At k=5, `rho^5=1`, so the CORR pair returns exactly to `(rplus,D)`.
The receiver radiation half-difference is again d0. If its material
has remained `(ft,-ft)` as literal LOCAL32 holding would require,
then `ft=J*d0` and the receiver takes the inverse B2. It returns to
`(d0,-d0)` at full119. The two material values differ. Consequently,
under this radiation-isolation contract, LOCAL32 must fail either
earlier by material motion or at full119 by that inverse contact.

This is not a prediction of an actual B119 in the new experiment.
In the complete field, buffer CORR(5,3) can change through its later
contacts with the bank, and the archive and vertical CLK contacts can
also destroy the assumed isolation. Their actual values must be
computed under the frozen protocol. Such an escape would be a further
native process, not a contradiction of the conditional return formula.
The statement does not alone exclude SUM32, since that is a different
feature with different possible compensations and class conditions.

## 5. What remains for the finite experiment

The local proof isolates one sufficient mechanism for suppressing the
inverse contact at111, and one exact return boundary if the resulting
pair stays isolated. The actual experiment decides all missing
full-field prerequisites and retains the complete32-tick test regardless
of DRAIN111's outcome after the native-write gates pass.

No fired predecessor falsifier is reopened. No success here changes
the native law, source exchange, input family, archive equality,
retention thresholds or paid resources. An actual one-tick drain would
remain distinct from literal32-tick holding, a native summing reader,
arbitrary reuse, unlimited history, physical occurrence or the declared
autonomous native-U carrier. No Canon promotion or layer lift follows.
