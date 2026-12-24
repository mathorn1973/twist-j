# P-J-INERT-NORM-ORDER-1 preregistration

Status: PREREGISTERED / RESULT-EXPOSED / PROOF-FIRST. Proposed claim
`J-INERT-NORM-ORDER`, L1. The public reservation is [issue #2147](https://github.com/mathorn1973/twist-j/issues/2147).

Public basis: Canon v117, main and peeled tag `6f2e112aafc4f3aca4222bb4bf3dced1d79fe2ed`,
content `d65e32c4b8e9a14496d3b7aba46fc384f51f81dc`.
Owner: A. M. Thorn. Dependencies: J-UNIT, J-RESIDUE-PERIOD and
J-BINARY-NORM-INDEX [T]. J-BINARY-NORM-ORDER-CENSUS [C] records a separate
finite computation below 2000. This probe asks for an all-prime result.

## 1. Equation and universal proof

Let $j=\zeta_5$, $O=\mathbb Z[j]$, $J=1+j^2$ and $\varphi=-j^2-j^3$.
Take a rational prime $p\equiv2,3\pmod5$. Its order modulo five is four,
so the Frobenius orbit of a primitive fifth root has length four.
Consequently $O/(p)=\mathbb F_{p^4}$. Write $H_p$ for the kernel of the
absolute field norm to $\mathbb F_p^\times$. This kernel has order
$M=(p+1)(p^2+1)$ since the multiplicative group is cyclic and the norm is
the $M$-th power. Put $\pi=\operatorname{ord}(\varphi)$,
$k=\operatorname{ord}(J)$ and $i=2(p+1)/\pi$.

| Clause | Statement |
| --- | --- |
| A | $\varphi^p=1-\varphi$, $\varphi^{p+1}=-1$, and the Pisano period $\pi$ divides $2(p+1)$. |
| B | $\gcd(5,\pi)=1$ and $k=5\pi$. |
| C | For odd $p$, $i$ is a positive odd integer coprime to five and $[H_p:\langle J\rangle]=((p^2+1)/10)i$. Both factors are integers. |
| D | At $p=2$ the tuple $(\pi,i,k,[H_p:\langle J\rangle])$ is $(3,2,15,1)$. At $p=3$ it is $(8,1,40,1)$. |
| E | $\langle J\rangle=H_p$ exactly for $p=2,3$. |

**Frobenius and the period.** The two residues $2p,3p$ modulo five are
$1,4$ in some order. Thus $\varphi^p=-(j+j^4)=1-\varphi$. Expanding the
definitions gives $\varphi^2=\varphi+1$, hence
$\varphi(1-\varphi)=-1$, also in characteristic two. Squaring the signed
return gives A. The quartic basis shows that $-j^2-j^3$ is nonscalar in
every characteristic. Its quadratic relation therefore gives the subfield
$\mathbb F_{p^2}$. Multiplication by $\varphi$ in its basis $(1,\varphi)$
has columns $(0,1)$ and $(1,1)$. Iteration on $(0,1)$ gives consecutive
Fibonacci residues starting at $(0,1)$. This vector and its first iterate
form a basis, so its first return is exactly the matrix order and hence
the order of $\varphi$.

**Order and absolute norm.** Multiplying gives $J\varphi=j$. Also
$5\nmid 2(p+1)$ in the declared prime classes, and $j$ has order five.
In an abelian group two cyclic subgroups of coprime orders intersect
trivially. Thus the order of $j\varphi^{-1}$ is $5\pi$, proving B.
This also specializes J-RESIDUE-PERIOD. The four conjugates of $J$ have
product $\prod_{a=1}^4(1+j^a)=\Phi_5(-1)=1$. Therefore $J\in H_p$.

**Index and endpoints.** For odd $p$, an even $i$ would imply
$\pi\mid p+1$, contrary to the signed return. Since $i\mid2(p+1)$,
also $5\nmid i$. The odd inert classes give $10\mid p^2+1$.
Now divide $M$ by $5\pi$ to obtain C. At two the golden relation gives
$\varphi^3=1$ with $\varphi\ne1$. At three, $\varphi^4=-1\ne1$, and
every proper divisor of eight divides four. These give the two exact
orders in D. For odd inert $p>3$ the first factor in C exceeds one,
proving E. At two that factor alone is $1/2$, and C is stated only
for odd $p$.

## 2. Code

The accepted file is `verify.py`. It uses integer modular quartic
arithmetic in the basis $(1,j,j^2,j^3)$ and a second implementation of
the Fibonacci return using a two-dimensional matrix. Each order search
first verifies its multiple, removes prime factors by exact powering,
and tests minimality. The search for $k$ starts from $M$ independently
of the value of $\pi$. Norm membership is checked by multiplying four
Frobenius conjugates and by powering. The code uses the Python standard
library with no network, external files, floating point or randomness.

## 3. Carrier and output commitment

Audit every rational prime $p<100000$ with $p\bmod5$ in $\{2,3\}$ in
ascending order. For every such $p<1000$, also traverse the first return
of $J$, $\varphi$ and its matrix and check the orders of all four conjugates
$1+j^a$. Check the entire prime sieve below 1000 by trial primality.
Factors used by the order algorithm come from integer trial division.

Hash the concatenation of the computed ASCII lines `p pi k\n`.
Use base-ten numerals, one space between fields, no header and a final LF
after every row. Before its final gate line the verifier prints
`DATA sum_pi=<decimal> sum_k=<decimal> table_sha256=<lowercase hex>`.
Every value on that line is computed from the actual loop. Successful
stdout also includes the two coverage counts and the nine gate labels.
The formal expected file will be the first pinned run's actual stdout.

## 4. Systematics and exposure

The theorem, the proposed code and the target data were exposed during
development. A separately written, previously frozen opposition program
used a quadratic tower, direct Fibonacci returns and an order search from
ambient field-group multiples. Its reported finite results are historical
comparison data. It reviewed the earlier proposal. This accepted revision
adds a computed table digest and sums, makes the norm and subfield steps
explicit, and clarifies the split-prime control. The opposition did not
review the bytes of this final pin. This is a result-exposed audit.

At $p=11$, in the entire rational quotient, $\pi=k=10$. This rejects
extending B indiscriminately. In the general rational-modulus formula
$k=\operatorname{lcm}(5,\pi)$, equality with $5\pi$ holds whenever
$5\nmid\pi$. Other controls reject odd $i$ at two, a positive signed
return at three, and the implication from norm one alone to generation
($j$ has order five at three). Comparing all four conjugate orders below
1000 tests for accidental dependence on an exponent choice.

## 5. Failure threshold and disposition

Require zero exact mismatches. An inert prime contradicting any of A-E
falsifies the corresponding universal clause, at any size. Each split
and boundary control has to give its declared outcome. The universal
conclusion rests on the written proof. The computed range audits it.

An incorrect pin, missing case, timeout, nonzero exit, unexpected stderr
or cross-architecture byte disagreement requires an integrity investigation.
Record an exact mathematical counterexample as such. Apply the repository
disposition for an uncompleted gate. The frozen verifier and thresholds are
immutable. Use the repository's standard 600-second probe bound.

## 6. Action layer

L1 exact rational residue arithmetic. The norm is the absolute finite-field
norm. The scope covers A-E only. A future Canon fold may consider the new
theorem against its proof and audited evidence. Density, physical
interpretation, Hermitian norm dynamics and the ramified prime five lie
outside the claim.
