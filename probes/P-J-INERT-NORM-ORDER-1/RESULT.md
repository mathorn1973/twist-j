# P-J-INERT-NORM-ORDER-1 result

Status: candidate-T, L1, proof and exact finite audit. Proposed identifier:
`J-INERT-NORM-ORDER`. The written proof establishes clauses A-E on
every rational prime $p\equiv2,3\bmod5$. The existing
J-BINARY-NORM-ORDER-CENSUS [C] retains its own finite scope.

## Classification

Write $H_p=\ker N_{\mathbb F_{p^4}/\mathbb F_p}$ on multiplicative groups
and let $\pi(p)$ be the Pisano period. In this domain
$\operatorname{ord}_p(J)=5\pi(p)$. For odd $p$ the index has two integer
factors:
$$
[H_p:\langle J\rangle]=\frac{p^2+1}{10}\,\frac{2(p+1)}{\pi(p)}.
$$
The second factor is odd and coprime to five. At two, $J$ has order 15
in a group of size 15. At three its order and the group size are both 40.
For every larger inert prime the first factor already exceeds one.
This proves full generation exactly at two and three. The proof of the
universal assertion, including minimality at the endpoints, is in
[the frozen preregistration](PREREG.md#1-equation-and-universal-proof).

## Numerical audit and opposition

The first formal run covered all 4814 inert primes below 100000. For the
89 inert primes below 1000 it also compared direct first returns and all
four conjugate orders. All nine gates passed. No exact falsifier fired.
The ordered table of triples $(p,\pi(p),\operatorname{ord}_p(J))$ gives

```text
sum_pi = 384651543
sum_k = 1923257715
table_sha256 = 45243c5e3a09a7f539c49d83bd01f2ffcab7c75f5bc0bd0c9f8023c4a500d9c6
```

Both sums and the digest match the independently implemented quadratic-tower
opposition program's previously reported table. Its supplied transcript
reported 13/13. The comparison is result-exposed. The tower program used
a different arithmetic representation and was frozen against the earlier
draft. The formal run used the accepted public pin. Exact output and
execution details are in [EXPECTED.txt](EXPECTED.txt) and [RUN.md](RUN.md).

## Algebraic consequences

The following deductions use the theorem and existing facts about the ring.
They are outside the nine finite gates.

1. **Image of the global units.** J-HARMONIC-SEAM [T] gives
   $O^\times=\mu_{10}\times\langle\varphi\rangle$ with
   $\mu_{10}=\langle-1,j\rangle$. Since $-1=\varphi^{p+1}$ in the
   residue field and the orders of $j$ and $\varphi$ are coprime,
   $\operatorname{red}_p(O^\times)=\langle j,\varphi\rangle
   =\langle j\varphi^{-1}\rangle=\langle J\rangle$. This includes $p=2$.
2. **Quotient for odd inert primes.** Put $A=2(p+1)$ and
   $B=(p^2+1)/2$. The integer $B$ is odd and
   $B=((p-1)/2)(p+1)+1$, so $\gcd(A,B)=1$. The cyclic group $H_p$
   of order $AB$ splits into its unique subgroups of orders $A$ and
   $B$. The first contains $\varphi$ of order $\pi(p)$ and the second
   contains $j$ of order five. Both elements are in $\langle J\rangle$
   by the preceding argument. Consequently the quotient is
   $C_{2(p+1)/\pi(p)}\times C_{(p^2+1)/10}$, where $C_n$ denotes a
   cyclic group of order $n$. At two the quotient is trivial by the
   binary calculation.
3. **Ring generation.** $(J-1)^3=j^6=j$ gives $\mathbb Z[J]=\mathbb Z[j]$.
   Reduction gives $\mathbb F_p[J]=\mathbb F_{p^4}$ at every inert
   prime. Addition and multiplication by residue-field scalars enter
   this ring-generation statement.

These statements concern the absolute field norm and multiplication in
the specified ring. They supply no transition rule for H3 or any dynamics
preserving a Hermitian form.
