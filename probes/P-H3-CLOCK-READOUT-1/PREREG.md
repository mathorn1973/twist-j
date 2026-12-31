# P-H3-CLOCK-READOUT-1

[Claim #2412](https://github.com/mathorn1973/twist-j/issues/2412) · L1 · public proof audit. NON-CANONICAL. The statements, the values and
the examples below were known before this pin. See section 4.

## 1. Equation and proposed results

Use the unchanged [integer H3 law](https://github.com/mathorn1973/twist-j/blob/canon-v124/canon/CANON.md?plain=1#L18578-L18613).
Write $O=\mathbb Z[j]$, $\rho=j^2$. On the $2\times10$ torus occupy r0 in one column
only. No B is active. A state is the column $x=(x_0,\ldots,x_9)$ with the bit $p$.

**The family.** For digits $e_0\ldots e_9$ let $x_y=(-1)^y\rho^{e_y}$ at bit zero. Take

```text
0001033101   0002033202   0003032203   0004042204      sigma = +1
0010133010   0012123312   0013133313   0014133414      sigma = -1
```

and close under ticks, translations by one address with the bit flipped,
common sign and common powers of $\rho$. In a matched pair the signs are
opposite. Equal exponents advance together by one, unequal exponents are odd
against each other and are refused. Let $S$ translate contents to increasing
addresses. Following the digits, four ticks act as $S^{4\sigma}$ on each row, hence
on the family. No row is fixed by $S^8$, so $\sigma$ is well defined. The closure has
1600 states.

**The phase.** Only for observation take $j=e^{2\pi i/5}$, and let $f=-ij$, of order
20, and
$$
P_\mu(t)=\sum_{y=0}^9j^{\mu y}x_y(t),\quad \mu=\pm1,\qquad
Z=\sum_{r=0}^3f^{-r}P_\sigma(r),\qquad Z_*=(j+i)j^3(1-\rho)(1-\rho^{-1}),
$$
where $x(t)$ is the column $t$ ticks after the state.

### A. The phase turns uniformly

$Z=Z_*f^h$ with $h$ modulo 20 on the whole family, and one tick adds one to $h$.
For the eight rows $h=5,0,5,0,19,4,19,4$.

*Proof.* $P_\sigma(t+4)=j^4P_\sigma(t)$ and $f^4=j^4$. Shifting the sum gives the factor
$f$. A translation multiplies $Z$ by $j^\sigma$, and $j$, $-1$ and $\rho$ are powers of
$f$. The eight values follow by substitution. $\square$

### B. Seven cuts, or four

A *reader* on a set $E$ of times is $\sum_{t\in E}\sum_ya_{t,y}x_y(t)$ with fixed complex
weights, the same for all states of the family. Times are chosen beforehand,
with arbitrary gaps. **The least number of cuts of a reader equal to $Z$ on the
family is seven. If the direction $\sigma$ is supplied, it is four.**

*Proof.* For $\epsilon=\mu\sigma$ the sequence $P_\mu(t)$ is a combination of $\lambda_m^t$,
$\lambda_m=-ij^\epsilon i^m$, $0\le m<4$. Substituting the first four cuts of each row
shows that all four occur for $\epsilon=1$, and all but $\lambda_*=-j^{-1}$ for
$\epsilon=-1$. Symmetries and ticks multiply the four amplitudes by nonzero numbers.

*Lower bound.* The family is closed under translations. Averaging a reader
against the character $j^{\mu y}$ leaves weights $f^{-t}b_t$ on $P_\mu(t)$ alone, which
must give $Z$ for $\sigma=\mu$ and zero for $\sigma=-\mu$. The time shifts of one state
separate the frequencies present, by the Vandermonde determinant. With
$w=j^2$, $\theta=f/\lambda_*=ij^2$ and times $r+4l$, $0\le r<4$, the conditions are
$$
\sum_lb_{r+4l}=1,\qquad \sum_lw^lb_{r+4l}=\gamma\theta^r
$$
with one number $\gamma$. Every residue $r$ needs a cut. If residues $r\ne s$ had one
cut each, $\theta^{r-s}$ would be a fifth root of unity, but $\theta=ij^2$ and
$0<|r-s|<4$. So at least $1+2+2+2=7$ cuts are needed. For a supplied direction only
the first equations remain, and they need one cut in each residue.

*Attainment.* On cuts $0,\ldots,6$ take $\gamma=\theta^{-3}$, $b_3=1$,
$b_r=(\theta^{r-3}-w)/(1-w)$ and $b_{r+4}=1-b_r$ for $r<3$, for both characters. For a supplied
direction $Z$ itself has four cuts. $\square$

### C. One bit per tick

Fix the addresses 0 and 5. At a cut let $\beta=1$ if $(e_0-e_5)\bmod5\in\{2,4\}$ and
$\beta=0$ otherwise. For $j$ as above this is the sign test
$|x_0+ix_5|^2>|x_0-ix_5|^2$. **For two inputs of the family with equal sums
$\sum_yx_y$, twelve consecutive values of $\beta$ on each, from a common start, determine
$h_R-h_L$ modulo 20. Eleven do not.**

*Proof.* The sum $A=\sum_yx_y$ is invariant under ticks and translations. By
substitution $A=f^sA_c$, $A_c=3(1-\rho^{c+1})$, with unique $c\in\{0,1\}$ and even
$s$ modulo 20. Put $u=h-5(1-c)-s$. Then $\beta$ at cut $t$ is entry $u+t$ of the
cyclic row $c$ below, complemented when $p+u+[\sigma<0]$ is odd.

```text
c = 0   10000100111111111100
c = 1   10100101000000000000
```

This is a check of the eight rows on four cuts. Ticks change $u$ and $p$ by one.
Common units change neither $u$ nor $\beta$. Translation by five keeps $u$, flips $p$
and exchanges the two sites, which complements $\beta$ since $e_0\ne e_5$ throughout
and $d\mapsto-d$ exchanges $\{2,4\}$ with $\{3,1\}$. Four ticks give the
remaining translations. The 80 records of length twelve, for two $c$, twenty
$u$ and the complement, are distinct. So a record gives $u$. Equal sums give
equal $c$ and $s$, hence $h_R-h_L=u_R-u_L$.

For eleven, take `4402022202` and `0203320200` at bit zero, which have equal
sums and $h=7,8$. One tick later, with $h=8,9$, their next eleven values agree.
Paired with the first of them as the other input they give equal records and the
differences 0 and 1. $\square$

$h_R-h_L$ is a difference of phases at fixed addresses. Inputs of opposite
directions can have equal $h$ although no number of ticks turns one state
into the other.

### D. No other sensor of this kind does better

**For every pair of distinct sites and every nonconstant function
$b:\mathbb Z/5\to\{0,1\}$ of the difference of their exponents there are two states of
the family with equal bit, equal sum, different $h$ and equal values of $b$ at the
cuts $0,\ldots,10$.**

*Proof.* A translation and an exchange of the sites, which replaces $b(v)$ by
$b(-v)$, reduce to the sites $0,d$ with $1\le d\le5$. A translation adds to $h$ a
multiple of four with the sign of the direction. It keeps two values distinct
if the directions agree or if their difference is odd. Let $P$ be `0002033202`
and $M$ be `4402022202` at bit zero, with equal sums and $h=0,7$. The code $Pta$ means $t$ ticks
and then $a$ translations of $P$, and likewise for $M$. The columns give $e_0-e_d$ modulo five
at the cuts $0,\ldots,10$.

| $d$ | X, Y | $h_X,h_Y$ | X | Y |
|---:|---|---|---|---|
| 1 | P15, P17 | 1, 13 | `00001122222` | `22221100000` |
| 1 | M24, M22 | 5, 17 | `00004433333` | `33334400000` |
| 1 | P00, P15 | 0, 1 | `00001122333` | `00001122222` |
| 2 | M11, M26 | 12, 13 | `21100000112` | `21100000112` |
| 3 | P19, P24 | 5, 6 | `11221104433` | `22221104433` |
| 3 | P06, P11 | 16, 17 | `33333440112` | `22233440112` |
| 3 | M22, M37 | 17, 18 | `44334401122` | `33334401122` |
| 3 | P08, M28 | 8, 1 | `22110443333` | `44011223333` |
| 3 | M13, P13 | 0, 9 | `33440112222` | `11044332222` |
| 4 | P02, P33 | 12, 11 | `00000000011` | `00000000011` |
| 5 | P08, M20 | 8, 9 | `33333333333` | `33333333333` |

For $d=2,4,5$ the columns agree. For $d=1$ a function separating all three pairs
needs three different values $b(0),b(2),b(3)$. For $d=3$ the first three pairs
force $b(1)\ne b(2)\ne b(3)\ne b(4)$, so $b(1)=b(3)$ and $b(2)=b(4)$. The fourth pair
then agrees if $b(0)=b(1)$ and the fifth if $b(0)=b(4)$, and one of the two holds.
$\square$

## 2. Code

`verify.py` uses only the Python standard library and integers. Elements of
$O[i]$ are pairs of integer words.
Run from the root as `python3 probes/P-H3-CLOCK-READOUT-1/verify.py`.

## 3. Carrier and data

The statements concern the 1600 states of the closure. The finite checks are:

- closure, the four-tick identity and the two directions;
- $Z=Z_*f^h$ and the unit advance on all states, and the spectra of the rows;
- the seven-cut reader on all states;
- the lower bounds modulo 41, on every set of times modulo 20 with at most two
  cuts per residue modulo four, and at most one for a supplied direction. More
  cuts in one residue add nothing to their span. Independence of the
  target from the columns modulo 41 implies it over the complex numbers;
- the bit rule on all states and cuts, the 80 records and the eleven-bit case;
- the eleven pairs of part D against all 32 functions.

No external data enter.

## 4. Systematics and limits

The results were derived before the pin in private non-canonical work of the
same project. The eight rows and the phase scale of order 20 come from the
author's private study "Proměny a zachování" (Transformations and conservation,
December 2026) and are used here with the author's permission. Two readers had
read the proofs, and separately written programs had already replayed the
statements. `verify.py` was assembled from one of them and from the
short table of part D. Its assembled gates have not been executed. Only its
primitives were compared with the earlier program. This is an audit of known
results and no prediction.

B concerns fixed linear readers. A nonlinear reader or one with adaptive times
is outside the bound. C and D need the guarantee of equal sums, a common start
and fixed addresses. D fixes one pair of sites and one function for all cuts.
Nothing is claimed about other H3 states or about B collisions.

## 5. Frozen falsifiers

- A: a state of the family with $Z$ outside $Z_*f^h$, or a tick with another factor.
- B: a six-cut reader valid for both directions, a three-cut reader for a
  supplied direction, or failure of the displayed seven-cut reader.
- C: two trials with equal-sum inputs and equal twelve-bit records but different
  $h_R-h_L$, or failure of the displayed eleven-bit case.
- D: a pair of sites and a nonconstant function for which equal bit, equal sum
  and eleven equal values always force equal $h$.

Any failed assertion rejects the corresponding conclusion. A code error or
incomplete execution supplies no positive evidence. All comparisons are exact.

## 6. Action layer

L1 only, with a declared embedding for observation. Ticks count updates of the
law. No duration, apparatus, probability, decoder selection or layer lift is
inferred. Any Canon action requires a separate reviewed fold.
