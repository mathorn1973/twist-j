# When the resultant J is insufficient in H3

NON-CANONICAL. No authority. L1. [Notes claim #2339](https://github.com/mathorn1973/twist-j/issues/2339).

## Equal resultants and one local collision [candidate-C]

Let $j^5=1$, $\rho=j^2$, $J=1+\rho$, and $V=\sum_{t=0}^4j^t=0$ in $\mathbb Z[j]$. The two signal inventories $1+\rho+sV$, for $s=\pm1$, each contain seven unit words. They have resultant $J$ and unsigned axis counts $(2,1,2,1,1)$. The sign difference occupies five distinct sites. Equality of the resultants therefore leaves the ordered spatial input undetermined.

The checked one-tick example uses the unchanged [H3 kernel](https://github.com/mathorn1973/twist-j/blob/d54944337246a2360d710a6fb238ef98bc3e89c5/reproduce/h3-referenced-record/verify.py) on a periodic $8\times4$ field with initial matching bit zero. Set unspecified rails to zero.

| Rail | Sites | Initial words |
| --- | --- | --- |
| $r_0$ | $(0,0),(2,0)$ | $1,\rho$ |
| $r_0$ | $(0,1)$ | $s$ |
| $r_0$ | $(2+t,0)$ for $1\le t\le4$ | $sj^t$ |
| $r_2$ | $(0,0)$ | $-1$ |
| $\mathrm{CORR}$ | $(0,0),(1,0)$ | $-2J$ at each site |

The two complete preparations agree in their initial pointwise Hermitian norms, sector sums and quadratic accounts. Both have total scalar account $Q=40$. At the origin, the post-C rails $(r_0,r_2,\mathrm{CLK},\mathrm{CORR})$ are $(1,-1,0,-2J)$ and $(\rho,-1,0,-2J)$. The first has material and radiation half-differences $1$ and $J$, so B1 writes $-\rho$ to CLK. The second fails the material parity check and CLK stays zero. The full-field inverse recovers each input. A reduced H3 state that identifies these two complete preparations cannot predict the receiver's first-tick collision tag.

## The reported $8\times6$ variant [candidate-D, O]

For B1, write $f=(\mathrm{CLK}-\mathrm{CORR})/2$ just after C. The outgoing CORR equals $\mathrm{CORR}+(1-J^{-1})f$. The reported transition $-J\to-1$ therefore requires $f=J$ and post-C $\mathrm{CLK}=J$. Under that condition the receiver tuples $(1,-1,J,-J)$ and $(\rho,-1,J,-J)$ give B1 and passage without collision, respectively. Replacing the receiver's post-C $r_2=-1$ with zero makes the material difference odd in both tuples. The complete $8\times6$ initial fields, the propagation into these post-C tuples and the full-field inverse remain to be checked.

## Four-tick read without an auxiliary reference [candidate-C]

On the $8\times4$ torus with matching bit zero, put the seven independently signed words with phases $(1,\rho,1,j,j^2,j^3,j^4)$ at $\mathrm{CORR}(x,0)$ for $x=0,\ldots,6$, with common gain $16$. Set all other rails to zero. At tick four the initially blank $\mathrm{CORR}(7,0)$ has 128 distinct words across the 128 sign assignments. Its first three ticks omit at least one source from their backward causal support. B remains inactive throughout this read.

With the first two signs positive and the five pentad signs all positive or all negative, the global radiation sum is $16J$ and $Q=3584$ in both cases. In the basis $(1,j,j^2,j^3)$, the two port values are $(8,-4,-7,-7)$ and $(4,-12,17,1)$. For the 32 assignments with the first two signs fixed, the scalar account $q(w)=\operatorname{Tr}(w\bar w)/2$ has 30 values. At $q=685$, the square of the sum of the seven signs takes both $1$ and $25$. At $q=935$ it takes both $1$ and $9$. The raw word retains the signs for this fixed layout. A scalar norm reading loses some of that information.

The $8\times4$ statements summarize the result-exposed exact replay at offline commit 97a648a01db01849eb6fd14345f5a75c3ae5377e on one architecture. The fixed-layout read uses transport alone. An address-independent native read of the fifth harmonic remains open.

## Autonomous scattering [O]

The registered [H3-DOUBLE-RENEWED-TRANSFER-N](../../probes/P-H3-DOUBLE-RENEWED-TRANSFER-1/RESULT.md) [C] gives two incident words emitted by the same unaltered H3 trajectory. With matched pre-C receiver rails and matched post-C radiation, they cause B1 and B2. The remaining test here is whether the unaltered evolution can supply an equal-resultant pair with matching unsigned axis counts and a common receiver context, with B1 in one case and passage without collision in the other, without a separately prepared reference.
