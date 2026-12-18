# One seed, active meetings and a limit on reconstruction

NON-CANONICAL · L1. The proof uses the native H3 update of
[Public Canon v120](../../canon/CANON.md#1-the-whole-native-state-and-its-exact-law).
All sizes, samples and predicates were fixed in [PREREG.md](PREREG.md).
The first-meeting result uses a finite certificate. Sections 3 and 4
stand independently of any long trajectory.

## 1. First meeting

Write $O=\mathbb Z[j]$, $\rho=j^2$, $J=1+\rho$, $I=J^{-1}$,
$h(z)=z\bar z$, $T=h(J)$, $q(z)=\operatorname{Tr}(h(z))/2$ and
$K=1-\rho$. The seed occupies only the origin with $(16u,0,8v,0)$,
where $u,v$ are signed odd integers. Initially $p=0$. A meeting means
a nonidentity B. The height is the vertical size.

**Claim with finite certificate.** At every even width and every even
height at least six, a meeting occurs if and only if $|u|=|v|$.
When it occurs, the first is a single B2, at $(0,1)$ in tick 11.
Changing the initial bit reflects both coordinates. Heights two and
four admit no meeting for these seeds.

**Reduction.** Up to the first live B only $r_0$ and CLK can be nonzero.
They propagate vertically in column zero. Each C map commutes with
multiplication by a signed odd integer, because the parity guard is
unchanged and the admitted operation is linear. Therefore their values
after transport are $u a_t(y),v b_t(y)$ for two free rails started at
16 and 8. This statement holds through the C preceding a first live B.
The data after the first transport at $(0,1)$ are $8uK,4vK$.
Their squared-norm ratio $4u^2/v^2$ is rational, while $T,T^{-1}$
are irrational. The two arrivals by themselves do not activate B.

A live B requires both free words to be even and nonzero. Its guard is
equivalent to one of

$$
(v/u)^2 h(b_t(y)) = T h(a_t(y)),\qquad
(v/u)^2 h(b_t(y)) = T^{-1} h(a_t(y)).
$$

These are vector identities in $O$. Clearing the common half in both
differences has introduced no new admission.

**Finite certificate.** The functions `free` and `free_gate` of
[verify.py](verify.py) iterate each free rail up to its first complete
return, including the bit. Each eligible word contributes its h value
to a set keyed by site and post-C tick parity. The following entries
are read from [the exact transcript](EXPECTED.txt).

| Height | Period at 16 | Period at 8 | Radii | Pairs of norms | Allowed absolute ratios |
|---|---:|---:|---|---:|---|
| 6 | 426578 | 11858 | 3, 3 | 2400 | 1 only |
| 8 | 5458 | 338 | 4, 3 | 468 | 1 only |
| 16 | 5458 | 338 | 4, 3 | 468 | 1 only |

The period gcd in each row is 2. Thus two post-C samples at a common
site recur simultaneously exactly when they have the same tick parity,
by the two-congruence criterion. In each Cartesian product of such sets
both guards are checked. A single nonzero denominator coordinate fixes
the only candidate rational quotient. Check positivity and equality
in all four coordinates by cross multiplication. Its reduced numerator
and denominator must both be odd squares, checked by integer square root.
This exhausts every signed odd pair over unlimited time. The table
concerns the free evolution up to a possible first meeting. The coupled
trajectory need not have either free period.

The height-16 result transfers to every even height at least ten.
Throughout both free periods the rails lie in $[-4,4]$ and $[-3,3]$.
In particular, every C from the outer occupied interval to a vacant
site outside has zero change, since the outside endpoint remains zero.
The matching within the interval is the same at every such height.
At height ten, the two outside sites $+5,-5$ coincide. The matching
can pair that site with at most one end per tick. Its update still
has zero change. Induction at each C proves the extension, also for
free rails on the infinite line with the same matching rule. Heights
six and eight have their own certificates.

For heights two and four, `short_rings` checks a complete ten-tick
period including the bit. The normalized incident words stay in ratio
two wherever nonzero. At arbitrary signed odd scales the norm ratio is
again rational, so no first B is possible there either.

**Sufficiency, time and sign.** For the unit seed, `first_gate` checks
all sites at every tick through 11, including heights six, eight and
sixteen. No B fires through 10. Set

$$
E=1-\rho^2,\quad M=2JE,\quad R=2E,\quad
V=(2+\rho)E,\quad D=\rho E=\rho-j.
$$

At tick 11 the only active site receives $(M,0,R,0)$. Its half-differences
are $JE,E$, so B2 maps them to $E,JE$. Restoring the means gives the
following exact signed formula for $|u|=|v|$.

$$
(uM,0,vR,0)\ \longmapsto\ (uV,uD,vV,-vD).
$$

Indeed scaling matter and radiation separately by $u,v$ preserves all
C and B decisions when these odd multipliers have equal squares. This
covariance holds for the entire evolution. Reflecting both coordinates
interchanges the two matchings and reverses the order on each pair.
C commutes with pair reversal and B is sitewise, proving the bit claim.
If either input is absent one sector stays zero, precluding B.

At this first write the initially empty rails $r_2$ and CORR acquire
nonzero words of costs $5u^2$ and $5v^2$. The words are opposite for
equal inputs and identical for opposite inputs. The event is funded by
the incoming pair. For unit scale, $q(M)+q(R)=60=2q(V)+2q(D)$.

## 2. What the later finite run establishes

In any column other than zero, the first three rails remain zero for
all time. C stays in their column, and with $d=0$ the B1 guard fails
while B2 would require $0=T h(f)$ with $f\ne0$. Thus CORR is the
only possible carrier off the seed column.

For the matched unit seed, the two real images of the total Hermitian
account are both 320. The scalar cost is 640. Multiplying both inputs
by nine multiplies all words by nine and the costs by 81. In the
4 by 12 replay the cost is 51840. The entire signed support after
each C and each B through tick 3131 agrees with the scaled 12 by 12
replay. The latter is covered by the large-board argument below.
Equality of the small and large runs is asserted only to this cut.

The balance from tick 11 is already undone by B1 at tick 12. B at
$(0,-1)$ first fires at 217, and at $(0,2)$ at 290. The later fixed
pair at $(0,-1)$ in cuts 917 through 925 on the smaller board is

$$
r_2=(18,0,18,9),\qquad \mathrm{CORR}=(9,18,0,18)=-\rho r_2 .
$$

Both costs are 810. The sum here is nonzero. The two words agree with
their respective cut-917 values in nine consecutive post-tick samples,
even as other words evolve. Both vanish in cut 926. There is no claim
that the initial balance survived or that a persistent particle or
independently accessible archive was tracked.

The first live B at the origin is B1 in tick 3112. At unit scale it
creates CORR $2\rho$ there from zero. The next horizontal C sends

$$
(2\rho,0)\ \longmapsto\ (J\rho,K\rho)
$$

on the oriented edge from $(0,0)$ to $(1,0)$. Its costs change from
$(8,0)$ to $(3,5)$. This is a direct local transfer to an initially
vacant site. The first transverse occupation on the other side is in
tick 3122 at $(-1,0)$.

The three single-omission tests use a different evolution at exactly
one specified site and tick. Omitting B2 at 11 advances first transverse
occupancy to 361. Omitting B2 at 917 delays it to 3435. Omitting the
source B1 at 3112 precludes the transfer through 3113. Only this last
test has horizon 3113. The first two have horizon 3600. The comparison
shows sensitivity of timing and does not establish that either early
write is necessary for any eventual turn.

## 3. Confinement and an ambiguity in the complete record

**Ideal bound.** For any nonempty finite initial support on an even
torus, let $r$ be graph distance to that support in the supplied
nearest-neighbour graph, ignoring the time schedule. At every site
of distance $r$ all four words belong to $K^r O$ after every C and B.

Initially this holds trivially. The quotient by $K$ identifies $j=1$
and equals $\mathbb F_5$ since $\rho=j^2$ generates $O$ and
$\Phi_5(1)=5$. Also, for $\delta=1+2(j+j^{-1})$,

$$
\delta^2=5,\quad K^2=\delta(1+j^{-1}),\quad
h(1+j^{-1})T=1.
$$

Thus $1+j^{-1}$ is a unit, $(K^2)=(\delta)$ and $(K^4)=(5)$.
In particular 2 is invertible modulo $K^m$ for every $m\ge1$.
An exact half of a word in $K^m O$ remains in that ideal. At a site
of distance $r\ge1$ both inputs of an incident C belong to $K^{r-1}O$.
The change is zero or $K$ times an exact half-difference, hence is in
$K^r O$. The old word was already there. B uses only local sums,
admitted halves and multiplication by elements of $O$. This proves
the induction at both cuts. The argument applies as well to the
mathematical extension of the same rule to the square lattice with
finite initial support.

For $w=\sum_{i=0}^4 a_i j^i$, integral $a_i$, one has

$$
2q(w)=\sum_{i<k}(a_i-a_k)^2=5\sum_i a_i^2-\left(\sum_i a_i\right)^2 .
$$

For a nonconstant five-tuple at least four pairs differ, so $q(w)\ge2$
for nonzero words. For $w\in KO$ the coefficient sum vanishes modulo
five and $5\mid q(w)$. The minima are attained by $1$ and $K$,
respectively. Since $q(\delta w)=5q(w)$, the **least nonzero word cost**
in $K^rO$ is

$$
5^{\lfloor r/2\rfloor}\begin{cases}
2 & r\text{ even},\\
5 & r\text{ odd}.
\end{cases}
$$

This is an ideal minimum, with no assertion that a particular trajectory
attains it. Finite total cost confines the orbit to finitely many sites
even on the finite-support lattice extension. The four-coordinate
form bounds all coefficients there, so only finitely many complete
states can occur. The exact inverse rules preclude a transient. This
gives periodicity without a numerical first period.

**Stronger bound for the matched unit seed.** No site at distance six
can be reached. A first entry would have to be made by C from distance
five into a zero word. The sender would have to be a nonzero even
$x\in K^5O$. Since $2$ is coprime to $K$ and $(K^4)=(5)$, this gives
$x=10v$ with $v\in KO$. Let $a,b$ be the two positive real images of
$h(v)$. The two conserved images of the total Hermitian account give
$a,b\le 320/100=16/5$. But

$$
a+b=q(v)\in5\mathbb Z_{>0},\qquad
ab=N_{\mathbb Q(j)/\mathbb Q}(v)\in5\mathbb Z_{>0}.
$$

The second divisibility follows from $N(K)=5$. Thus $a+b=5$ and
$ab\le25/4$ force $ab=5$. The larger root is $(5+\sqrt5)/2>16/5$,
a contradiction. The same support bound holds at every signed matched
odd scale by the covariance of Section 1. This bound is not asserted
to be the least possible one.

**Consequence for reconstruction.** At side lengths at least twelve
the radius-five ball has the same signed coordinates, internal edges
and matching colours on every board. A nonidentity C changes both
endpoints, so each endpoint is nonzero at some cut immediately before
or after it. Both endpoints must lie in the ball. Any crossing edge
therefore acts as the identity. Inductively the interior C and B actions,
the complete nonzero words and the matching bit agree at every time.

Take the tori $12\times24$ and $16\times18$. Each has 288 sites. Identify
the common ball by its coordinates, then extend once by any bijection
between the always blank complements. This fixed relabelling matches
all four words at every cut, the bit, every nonzero C transfer including
its endpoints, and every active B including its branch. The unlabelled
nearest-neighbour graphs have different diameters, $6+12=18$ and
$8+9=17$. Even this entire record does not determine the global graph
metric. Providing the list of idle pairings, a distance oracle or the
ambient torus dimensions would change the observation.

## 4. A zero sum can lose information used at the next step

Consider the observation that retains the bit, all global accounts
and, at each site, $r_0$, CLK, $r_2+\mathrm{CORR}$ and each individual
word's $h$, $q$ and residue modulo two. For this observation to have a
deterministic next step, equal observations must have equal successors.

On a separate 2 by 2 board put

$$
A=(V,D,V,-D),\qquad A'=(V,-D,V,D)
$$

on the two opposite diagonal sites and leave the rest blank. Interchange
the two occupied sites for a second board. Both have $Q_m=Q_r=2V$,
$Q=120$. Each of the two new-rail sums is zero. Sign reversal preserves
the individual norms, costs and residues, so the observations agree.
Both $V=(4,1,3,2)$ and $D=(0,-1,1,0)$ are nonzero modulo two. Every
occupied word faces a zero and C cannot change it in either matching.
By the inverse of the write in Section 1, B1 sends $A$ to $(M,0,R,0)$.
Swapping sectors interchanges the two guards, so B2 sends $A'$ to
$(R,0,M,0)$. Since $M\ne R$ the next observations differ at the same
site. The proposed continuation fails even with those extra readings.
This is a counterexample on general H3 states. It makes no claim that
both diagonal configurations are reachable from the single seed.
