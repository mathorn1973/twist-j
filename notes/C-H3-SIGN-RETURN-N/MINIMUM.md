# The minimum cost of a stored sign and a directed record

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378)**

[The residue pair inside H3](LOCAL.md) · [Exact checks](cheap.py) · [Separate test at an empty receiver](RECEIVER.md)

Use the unmodified H3 map on an even torus of both sizes at least two. Count Q on the entire field. Require an active B somewhere in the orbit. A direction test compares the specified forward records with the same records presented in reverse order. No external timestamp, matching bit, intervention or second execution is given to this test.

| Requirement | Least Q | A witness |
|---|---:|---|
| An active B, with a bit of earlier orientation available to a later B | 10 | One occupied site, exact two-cycle |
| An active B and a full-state period greater than two | 12 | A second occupied site with a single word |
| Same, launched from one occupied site | 14 | A nonzero centre in one pair |

Both moving minima admit an actual direction test from **one site**. Three successive readings of the local digit below suffice for every starting cut. The two signs of the same local pair, even if observed for a whole period, can repeat in reverse order. The lower bounds concern active orbits. A transport without B can move at lower cost.

The stronger requirement of opposite pasts at the same material pair within **one orbit** leads to [the separate minima 20 and 36](ONE-RUN.md).

## 1. The gap above ten

At any active B the two centres $m,a$ and half-differences $d,f$ are integral. The local contribution is
$$
2(q(m)+q(a)+q(d)+q(f)).
$$
Both differences are nonzero. At cost up through 14 it suffices to list words of cost at most seven. In the integral basis the inequality $\sum x_i^2\le 2q(x)$ bounds each coefficient by three. The respective counts at $q=0,2,3,5,7$ are $1,10,20,20,60$ with no other shell in range. Among pairs with $q(d)+q(f)\le7$ the active ones are exactly
$$
(G\alpha,\beta),\qquad(\alpha,G\beta),\qquad
G\in\{J,I\},\quad \alpha,\beta\in\mu_{10}.
$$
This follows by the two Hermitian tests on the listed shells. All have $q(d)+q(f)=5$. At zero centres this gives 400 rows. Their four entries are odd. In isolation every C is blocked against zero, and B interchanges the displayed forms with G and both phases unchanged. The entire period is two. Invertibility excludes a different transient leading to this orbit.

At the cut where the first form has become the second the material words are $(\alpha,-\alpha)$ for either gain. Write $\alpha=\tau j^m$. The [material residue label](LOCAL.md) previously had $r=\tau$ for J and $-\tau$ for I. It now has $q=\tau$. Thus $S=rq$ takes opposite values and is determined by the single distinction $h(G\beta)=h(J)$ or $h(I)$. An observer given only the present material pair needs this extra bit over the two possibilities. The next B uses the distinction. When $\alpha=\beta$ it is the earlier material pair itself that is present on the other rails. For independent phases only the stated recovery is asserted.

Any additional nonzero word costs at least two. A nonzero centre costs at least four because of the factor two in the local sum. Consequently no active orbit of cost below 12 has period greater than two.

## 2. Two moving families

Choose any one of the four rails as the moving rail. Write X in the order (moving rail, its mate, remaining pair in its usual order). Use $\gamma,\eta\in\mu_{10}$ and $G=J$ or I. Throughout the table set $b=0$ for Q=12, $b=\gamma$ for Q=14. Y is the partner of the moving rail at the transport immediately **after** the ready cut. Only this rail is ever occupied at Y. Let all other sites be blank.

| Cut | X | Moving entry at Y |
|---|---|---|
| A, stored | $(b+G\gamma,b-G\gamma,\eta,-\eta)$ | $b-\gamma$ |
| D, ready | $(b+\gamma,b-\gamma,G\eta,-G\eta)$ | $b-\gamma$ |
| In transit, $k=1,2,3,4$ | $(b+\rho^k\gamma,b-\gamma,G\eta,-G\eta)$ | $b-\rho^k\gamma$ |

The ready state at cost 12 has opposite moving entries $\gamma,-\gamma$. At 14 it has $2\gamma,0$. These two inputs have the **same half-difference**. Their moving centres are zero and $\gamma$. The other pair at X keeps the same orientation in both experiments.

At A, transport does nothing and B produces D. The first matched transport from D advances $k=0$ to 1. The next encounters of the moving pair advance k by one until it returns to zero. In the four intermediate positions the moving endpoints are odd against blank neighbours. The moving pair at X has odd difference $(1+\rho^k)\gamma$ against its mate. B at X cannot fire, and Y lacks the other pair. At $k=5$ the pre-B row at X is D. B restores A, and the next B restores D. In these checks the four possible moving rails include the horizontal CORR and the vertical CLK. When a mate is on the other axis it is zero or remains blocked. On an axis of size two the same endpoints meet every tick. Otherwise a blocked matching lies between successive advances.

| Axis size of the moving rail | k seen at X, beginning at A | Full period |
|---|---|---:|
| 2 | $0,0,1,2,3,4$ | 6 |
| at least 4 | $0,0,1,1,2,2,3,3,4,4$ | 10 |

Only A has the listed stored row in one circuit. Both periods are even, so the matching bit also returns.

### Exhaustion at the two minima

At cost 12 an active row must be one of the 400 zero-centre rows, with one cost-two word at another site. Until a transport changes anything, the row just alternates. Against the additional signed phase a cost-three entry is blocked modulo 2, while an admitted cost-two entry must have the same phase up to sign. Equal signs do nothing. Opposite signs give D as above. The extra site must actually be its matched neighbour on such a cut. There are 800 choices of row, rail and moving opposite word on an aligned contact. Misaligned placements need not ever move.

Now impose one initially occupied site. If every nonzero word is odd, transport is initially blocked. A first active B below 14 can only be the isolated zero-centre row. If some nonzero word is even it costs at least eight, so below 14 at most three rails are populated. Absent rails stay absent under C up to the first active B. An active row in this range requires four populated rails. This proves the lower bound.

At 14 the active one-site rows have one centre of cost two and the same differences as before. If both B partners have no nonzero even entry this is another stationary two-cycle. An even entry requires the nonzero centre and an adjacent difference to agree modulo two. The signed phases are distinct there up to sign. Neither G times a signed phase can be a signed phase modulo two, because G has order 15 while the phases have order dividing five. Thus the centre equals the difference up to sign at one end of the B pair. This gives exactly A and D in the table.

For completeness consider a one-site launch at 14 whose first transport already moves. At most one entry can be nonzero even. Until the first active B, any other nonzero entries are odd against zero and stay at X. If a rail was missing initially, the active row must have a nonzero centre, using the full 14 at that site. All the conserved rail sums up to that first B therefore reproduce the initial row, a D row. With four entries the only possibility is $2\gamma$ up to sign and three cost-two words. A moved $2\gamma$ has endpoints $(1\pm\rho^k)\gamma$, returning after five contacts. Away from a return, the remote word costs five and leaves less than ten at X. At return the original row has one even entry against an odd mate and cannot fire. This exhausts the cases. Of the 8,000 active one-site rows at cost 14, exactly 1,600 are moving launches.

## 3. A local direction without a start label

At X let $D_X$ be the difference of the moving rail and its mate. At A it is $2G\gamma$. At every other cut it is $(1+\rho^k)\gamma$, including $2\gamma$ at D. Use the first residue $D_X/2\bmod(1-j)$ to decide whether the [two signs](LOCAL.md) are opposite. They are opposite exactly at A. In that case use the difference after applying the local B formula once to the observed row. Otherwise keep the observed difference. This is a readout on the same cut, with no action on the trajectory.

The resulting word W is $(1+\rho^k)\gamma$ in both experiments. For $\gamma=\tau j^m$, define
$$
\boxed{\psi=-\ell(W)/[W]=m+k\bmod5,\qquad
\ell(W)=-\sum i W_i\bmod5,\quad [W]=\sum W_i\bmod5.}
$$
The denominator is $2\tau\ne0$. Swapping the two rails negates W and preserves the result. Changing the common signed phase only shifts the origin of the digit. For Q=14 alone the same W is simply the sum of the two observed words at X.

Every forward step of $\psi$ is zero or $+1$ modulo five. Two consecutive steps cannot both be zero. Every three-sample window therefore contains a strict advance, whereas its reverse contains a decrease. Two equal samples occur at A and D, so the digit alone has sharp separating length three. This determines the order against the specified forward family. Conjugating the whole law, including the marked $\rho$, would reverse the convention.

By contrast the two signs from the uncorrected residue of $D_X/2$ have one imaginary value at A and a single real value at every other cut of that orbit. Reversing the whole cyclic record preserves it up to a shift. This difference between the two readouts persists even when their complete pasts are available.

## 4. When is X's own past sufficient for its future?

Fix the moving rail and axis size. Supply neither the initial matching nor the starting cut, G or either signed phase. Ask for the entire future sequence of **the four words at X**, given consecutive observations of just these words. The A and D cuts each suffice alone. A is the only cut with opposite signs in the moving pair's residue reading. D has difference $2\gamma$. In transit the difference is odd. The two rows recover G and both phases from the nonzero centre or half-difference and the two distinct values $h(J),h(I)$.

At Q=12 the unchanged mate $-\gamma$ in transit is an explicit reference. The other pair determines G and $\eta$, so even one observation fixes k. On an axis of size two that is enough. On a longer axis a single in-transit observation cannot distinguish the first from the second copy. The next observation settles that question.

At Q=14 the mate is zero. While W stays fixed and k is nonzero there is an alternative
$$
(\gamma,k)\longleftrightarrow(\rho^k\gamma,5-k)
$$
with exactly the same four local words. These two possibilities predict different results at the first advance. On that cut the new sum satisfies
$$
W'-\rho W=(1-\rho)\gamma .
$$
Thus **the first change of the local sum is both necessary and sufficient** from any in-transit start in this family. It determines $\gamma$, then k. The observed change fixes the position within a repeated pair as well. This is the one-site counterpart of [the two-site reference test](CLOCK.md). No stored copy of the launch sum has been supplied.

The counts below use all 200 choices of $(G,\gamma,\eta)$ and all cyclic starting positions, for one specified moving rail. Matching choices giving identical local histories are counted once.

| Q | Axis | One cut | Two cuts | Three cuts |
|---:|---|---:|---:|---:|
| 12 | 2 | 1,200 | 0 | 0 |
| 12 | at least 4 | 400 | 1,600 | 0 |
| 14 | 2 | 400 | 800 | 0 |
| 14 | at least 4 | 400 | 800 | 800 |

This prediction uses all four local words. The direction test in section 3 used just one digit. The two observation problems have different thresholds.

## Replay

Run `python3 -B cheap.py` here. The larger check at the root uses all 100 pairs of signed phases, both gains, all four rail choices, both costs, both axis sizes and both initial matching bits. It tests 6,400 cycles including the inverse operations and full accounts. Identical arguments to the pure local rules reuse their checked results.

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/cheap.py --all --canon reproduce/h3-referenced-record/verify.py
~~~

The shell enumeration and trajectories are finite checks. The argument for all larger even tori uses the isolated edge and blocked intermediate matching. This calculation concerns minimum scalar account Q. It makes no claim of a physical energy unit, an observer ontology or a universal arrow.
