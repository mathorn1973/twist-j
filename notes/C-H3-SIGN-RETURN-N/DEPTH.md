# How many local digits recover the sign of an active B?

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · [verifier](depth.py)**

[Two material signs](LOCAL.md) · [Ordered products in one B](SIGNS.md) · [Minimum active rows](MINIMUM.md)

Given that the site has just undergone an active B, its two post-collision half-differences determine the branch from exactly **three relative digits** in $\pi=1-j$. Two can fail even at minimum scalar cost. The resulting reading is an all-pairs sum. It also follows from a separate question about which distinctions a single word must retain in order to distinguish the two gains. That derivation assumes no polynomial form and no probability rule.

## 1. Three digits of a unit

Use $O=\mathbb Z[j]$, $j$ a primitive fifth root, $J=1+j^2$, $I=J^{-1}$ and $T=J\bar J$. The factors $1-j^r$ for $r=1,2,3,4$ are all associates of $\pi$ and their product is 5. In particular $(5)=(\pi^4)$. Through depth four the residues have expansions with coefficients in $\mathbb F_5$. Indeed mapping the formal variable to $\pi$ is onto since $j=1-\pi$, and there are exactly $5^n$ residues at depth $n\le4$ by the determinant of multiplication by $\pi$.

For a word $w=\sum_{k=0}^4 w_k j^k$ define
$$
A=\sum w_k,\qquad M=\sum k w_k,\qquad N=\sum k^2w_k
\quad\text{in }\mathbb F_5 .
$$
Adding the same coefficient to all five slots leaves all three quantities unchanged. For a unit at $\pi$ we have $A\ne0$. Put
$$
m=M/A,\qquad V=N/A-m^2 .
$$
These are functions of the three digits and conversely, since
$$
w=A-M\pi+\tfrac12(N-M)\pi^2\bmod\pi^3 .
$$
Cyclic convolution adds m and adds V under multiplication of units. In detail, the first normalized moment on a product is $m(x)+m(y)$ and the second is $N(x)/A(x)+2m(x)m(y)+N(y)/A(y)$. The mixed term cancels. This works modulo five even across wraparound. In particular

| Word | A | m | V |
|---|---:|---:|---:|
| $j$ | 1 | 1 | 0 |
| $J$ | 2 | 1 | 1 |
| $I$ | 3 | −1 | −1 |
| $-1$ | −1 | 0 | 0 |

Conjugation negates m and fixes V. Equivalently, expanding $\bar\pi=-\pi-\pi^2\bmod\pi^3$ gives
$$
h(w)=w\bar w=A^2(1+V(w)\pi^2)\bmod\pi^3 .
$$
An expansion of the same expression gives the symmetric formula
$$
\boxed{V(w)=\frac{\sum_{r<s}(r-s)^2w_rw_s}{(\sum_r w_r)^2}\quad\text{in }\mathbb F_5 .}
$$
The numerator is $AN-M^2$. Each unordered pair appears once. Equivalently sum over ordered pairs and divide by two. The diagonal terms vanish. Signed coefficients and modular division are essential here. This is not a nonnegative weight.

## 2. Why this partition is forced at the first sufficient precision

First ignore B. On the units modulo $\pi^n$ identify common sign and multiplication by j. Require a label whose next value under J depends only on its present value, and require the two possible successors under J and I to be distinguishable at every input. We minimize the number of labels. The inverse action is automatic on the finite image. No addition, multiplication or ordering on the labels is specified.

At depths one and two the two gains are indistinguishable after identifying signed phases. In fact $J^2=j^2T$ and $T=-1\bmod\pi^2$, so $J\equiv-j^2I$ there.

At depth three the 100 units occur exactly once as
$$
j^k J^b,\qquad k\bmod5,\quad b\bmod20.
$$
Their coordinates are $A=2^b$, $m=k+b$, $V=b$ with the last two taken modulo five. The first and third recover b modulo four and five, then the second fixes k. This proves the decomposition without fitting a cycle length. In particular $J^{10}=-1\bmod\pi^3$. Erasing signed phases leaves exactly one ten-cycle under J.

Every deterministic coarsening of a single ten-cycle has period dividing ten. Each equality propagates to all translates. The two neighbours coincide in periods one and two. The minimum remaining period is five and the only corresponding partition is b modulo five. **This is exactly V, up to relabeling.** Thus the displayed all-pairs expression represents a forced partition in this problem. No claim about a unique algorithm for evaluating it follows.

### What depends on the precision assumption?

Even local insensitivity at one input rules out a smaller finite clock. On the full set of words prime to $\pi$, assume the same signed-phase invariance, deterministic J advance and separation of J from I. Suppose at one input x the label is constant throughout some congruence neighbourhood $x+\pi^n O$, $n\ge1$. Then
$$
J^{2\cdot5^r}=(-j^2)^{5^r}(-T)^{5^r},\qquad
v_\pi((-T)^{5^r}-1)=2+4r .
$$
The initial valuation follows from $T=-(1+\pi^2)\bmod\pi^3$. For $v_\pi(y)\ge2$ the leading term of $(1+y)^5-1$ is $5y$ in the valuation sense, since $v_\pi(5)=4$. This proves the formula by induction. Hence the label at x has a period dividing $2\cdot5^r$ for large r. No period one or two separates the neighbours. At least five labels are required.

With **no** congruence condition at all, choose an origin on every J orbit modulo signed phases and count powers modulo three. The action is free there because $T^k\ne1$ for nonzero k. This three-state reading separates the neighbours. A two-state permutation cannot. These chosen orbit origins need not be locally detectable.

The **unique five-state partition** above uses the first sufficient depth. At depth four there is another five-state reading even with conjugation invariance. Put
$$
M_3(w)=\sum_k w_k(k-m)^3/A,\qquad V_*(w)=V(w)+M_3(w)^2 .
$$
The third centered moment is well defined modulo five since the four moment sums of a constant five-slot vector vanish through order three. It depends only on the first four digits by the binomial expansion. It adds on products, by expansion and vanishing first centered moments. It vanishes at J and changes sign under conjugation. Thus $V_*$ still advances by one under J. The words $2+j$ and $J^3$ have V equal to 3, but third moments 1 and 0. They separate under $V_*$. The extra assumption of least depth matters.

## 3. Reading a single active H3 collision

Let d and f now be the **output** material and radiation half-differences of an active B. They are nonzero. From [the exact branch law](SIGNS.md),
$$
h(d)/h(f)=T \text{ for B1},\qquad h(d)/h(f)=T^{-1}\text{ for B2}.
$$
Both have the same order $s=v_\pi(d)=v_\pi(f)$, since conjugation preserves the valuation and T is a unit. Divide both differences by $\pi^s$ to obtain units $u,v$. Their Hermitian ratio is unchanged. As $T\equiv-1-\pi^2$ and $T^{-1}\equiv-1+\pi^2$ modulo $\pi^3$, comparison of coefficients yields
$$
\boxed{V(u)-V(v)=
\begin{cases} +1&\mathrm{B1},\\-1&\mathrm{B2}.\end{cases}}
$$

Thus the first three digits **starting at the common first nonzero layer** suffice. If $s=0$ this is precisely $\Omega$ of the [material sign reading](LOCAL.md) over the whole tick. With $s>0$ the corresponding comparison is across B itself. The preceding C need not preserve the normalized first digit. A calibrated V is a reading of the two simultaneous words, not a counter accumulating B steps independently of transport.

### Two digits cannot suffice

At minimum cost consider the two transitions
$$
(J,-J,1,-1)\to(1,-1,J,-J),\qquad
(I,-I,-\rho,\rho)\to(1,-1,-\rho I,\rho I)
$$
with $\rho=j^2$. They are B2 and B1 respectively. As in the [two-site example](LOCAL.md) they can occur simultaneously on one board. Both material outputs are exactly the same. All individual output costs agree. Since $J+\rho I=2+j+2j^2$ has valuation two, **all four output words agree through two digits** and the third separates them. The two prior material residues are 2 and 3. Under $2\mapsto\mathrm i$ they are opposite balanced orientations. With final material reading 1, the missing sign S is exactly V of the current radiation half-difference in these examples.

Multiplying every word by $\pi^s$ preserves the same tests because $\pi$ is invertible modulo two and all Hermitian comparisons scale together. This proves sharpness at every relative depth. There is no fixed absolute precision for unbounded s.

### Knowing that the collision was active is necessary

No fixed number of digits can in general certify activity, even at s equal to zero. The row with half-differences $(1,J)$ is active. Replacing J by $(1+5^n)J$ preserves any prescribed finite prefix for sufficiently large n. With zero centres both guards still pass. The Hermitian ratio changes by a nonunit integer square and neither resonance holds. The new row is idle. This obstruction also applies on the output side by involutivity.

## Replay

Run `python3 -B depth.py` here, or at the repository root use

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/depth.py --canon reproduce/h3-referenced-record/verify.py
~~~

The verifier enumerates the 100 unit residues through depth three, 500 through depth four, all pairwise products at depth three, and 8,000 lifted active transitions in both branches including common powers of $\pi$. It checks the minimum-cost ambiguity and the inactive controls. The proofs of the valuation and arbitrary-depth statements are algebraic.
