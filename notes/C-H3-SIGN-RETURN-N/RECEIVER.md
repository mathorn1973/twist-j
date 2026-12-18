# Two consecutive words at the first receiving site

**NON-CANONICAL · L1 · exploratory follow-up to [the sign comparison](README.md) · [#2378](https://github.com/mathorn1973/twist-j/issues/2378)**

What can the incoming radiation rail at an initially blank receiver tell us about the receiver's *own* signed collision? For the least-cost one-site launches giving an immediate hit there are **91** possible current CLK words. Thirty have conflicting answers. With the preceding CLK word included there are **271** different records and no conflicting answers. This is the shortest sufficient consecutive window for the specified question.

Two extensions address [what a local memory needs](OBSERVER.md) and [which records can be distinguished by their returns](RETURN.md). A bit from the current material state suffices alongside CLK. A different test, preserving the signed change and the possibility of each next two-word observation, requires all 271 classes.

The modulus of a reusable arithmetic reading is a separate issue. The [quotient test](QUOTIENTS.md) finds sharp minima 341 and 451 for two different continuation requirements. No modulus is used to generate the histories.

The first-activation question, the chosen rail, the observation cut and the comparison of both launch branches matter. The experiment is retrospective. A single-site example and a target number were known before the broader family was examined. This note makes no prospective significance claim.

## 1. Carrier and question

Use the [unchanged integer H3 law](https://github.com/mathorn1973/twist-j/blob/fa807cea2a5ebf4053099dbc54c0878595465a00/canon/CANON.md#L18578-L18613) and the notation of [the sign experiment](README.md). The dimensions are even, width at least two, height at least four. Thus the first vertical neighbor is distinct from the one on the other side. Start at one occupied site X. Call the vertical partner in the first matching Y. The bit is initially 0 or 1. There is no external update, intervention or readout-dependent control.

Require an active B at Y on the first tick. Retain **every** minimum-Q launch. At a cut just after B read $w_t=\mathrm{CLK}_Y$. This is the only radiation rail on which X can directly supply Y on the first transport. The answer is the branch at Y (0,1,2) and the actual signed change $\delta_t$ of its CORR word across that same B. The entire ordered sample $(w_{t-1},w_t)$ is available, with no branch, time, launch label, phase label, bit or other rail as input. Use all ticks of the closed runs, including the boundary from the initial cut to the first tick. The observation does not modify the state.

## 2. Minimum and all minimizers

Write the initial four words as $(a,b,c,e)$. Put $a_*=a$ for $a\in2O$ and 0 otherwise, and likewise for b. At Y the first two half-differences at B must be
$$
d=K(a_*-b_*)/4,\qquad f=Kc/4.
$$
An odd c would send nothing and cannot activate B. CORR reaches a different neighbor. Since $K\equiv J\bmod 2O$ and J is a unit, K is invertible modulo 4 as well. Both
$$
u=(a_*-b_*)/4,\qquad v=c/4
$$
are nonzero integral words. The two branches require $h(u)=T h(v)$ or $h(v)=T h(u)$. The parallelogram identity gives
$$
Q\ \ge\ 8q(u)+16q(v).
$$
Equality requires $a=2u$, $b=-2u$ and $e=0$. The least positive word cost is 2. Cost 2 occurs precisely on $\mu_{10}=\{\pm j^m\}$, as follows by counting unequal pairs in the five integer slots of a representative. Both u and v cannot have cost 2 since $T\ne1$. If $q(v)\ge3$, the bound is at least 64. At $q(v)=2$ the least possible bound is 56, with $q(u)=3$. On this shell the two permitted Hermitian values select respectively $J\mu_{10}$ and $I\mu_{10}$. This last small enumeration uses $2q(u)\ge\sum a_i^2$ and tests the four coordinates in $[-2,2]$.

Thus the complete set of minimizing four-word seeds is
$$
(2G\alpha,-2G\alpha,4\beta,0),
\qquad G\in\{J,I\},\quad \alpha,\beta\in\mu_{10}.
$$
There are 200 seeds at a fixed site and bit. The sign of the first branch is not selected by price. Multiplying all material words by $\alpha$ and all radiation words by $\beta$ commutes with the entire law, including parity and both norm tests. Material phase therefore drops out of the radiation histories. Radiation phase acts on the two samples *together*.

## 3. How the traces are produced

Normalize both phases to 1. Put $u_k=1-\rho^k$, $v_k=1+\rho^k$ and $c_G=1+G$. The first eight post-B cuts at Y are as follows.

| Tick | r0 | r2 | CLK | CORR | B for $G=J$ | B for $G=I$ |
|---|---|---|---|---|---:|---:|
| $2k-1$ | $u_k$ | $-u_k$ | $c_Gu_k$ | $(1-G)u_k$ | 2 | 1 |
| $2k$ | $Gu_k$ | $-Gu_k$ | $2u_k$ | 0 | 1 | 2 |

Here $1\le k\le4$. X has the same form with $v_k$ in place of $u_k$. Begin at the even row with $k=0$. In the next transport the vertical half-differences rotate by $\rho$, giving the next k. The active B exchanges the norm contributions and yields the odd row. On the intervening matching the occupied vertical words meet blank sites and cannot move because they are nonzero modulo two. In particular $G,1-G,1+G$ are units modulo two and $1\pm\rho^k\ne0$ there for these k. The horizontal CORR comparison is likewise blocked whenever the word is nonzero here. B reverses, giving the even row. At tick 9 the receiver clears. At tick 3 its material word was already $1-\rho^2=JK$, with no supplied second seed.

The [full-field induction](CLOCK.md) derives the remaining cuts and the two coupled return phases. The remaining CLK trace in either mode, from ticks 9 through 50 inclusive, is
$$
0,\ 0,\ W(J),\ W(-j^3 I),\ W(-j^4 I),\ W(j^3 J),
$$
where $W(a)$ lists $a u_1,a u_1,a u_2,a u_2,\ldots,a u_5,a u_5$ with $u_5=0$. There are no further active B at Y in this period. These tail identities and the first complete return at 50 are finite substitution results in [seed.py](seed.py). The bit and every blank site are included. After both C and B on the six-by-six check the support stays in $(0,0),(0,1),(0,-1),(-1,0)$ for starting bit 0, reflected for bit 1. All other partners are blank. This transfers each step to every even width and height at least four. In size four the identification of offsets 2 and −2 cannot change a partner in a disjoint matching. Width two is checked separately with the same argument on the vertical axis.

## 4. Why two samples, and why this many?

The current word alone suffices for activity. In this family the eight active outputs have $q(w)>10$ and the others have $q(w)\le10$. It fails for the signed question. For example, tick 1 in the J run and tick 3 in the I run have exactly the same output CLK:
$$
(1+J)u_1=(1+I)u_2.
$$
Their branch tags differ and their CORR changes are nonzero opposites. This alias already occurs at $\alpha=\beta=1$.

For the pair count multiply both entries by the **same** element of $\mu_{10}$. Each nonzero pair has ten distinct images, since O has no zero divisors. The zero pair has one. The following table counts orbits, not individual ticks.

| Part of the trace | Nonzero orbits |
|---|---:|
| First eight ticks, J | 6 |
| First eight ticks, I | 6 |
| Tick 9, common to both | 1 |
| Tail blocks in $J\mu_{10}$ | 7 |
| Tail blocks in $I\mu_{10}$ | 7 |

For one launch mode, tick 1 gives one class, even ticks give two under $k\leftrightarrow5-k$, and the remaining three odd ticks give three. In each block type the entry from zero and exit to zero give two, repeated nonzero words give two, and transitions between successive distinct nonzero words give three. The distinctness of the listed orbit representatives and consistency of their answers can be checked by multiplying each pair and its change by all ten phases, retaining the branch unchanged. The verifier groups the actual records this way and tests for *all* conflicting labels.

The common part therefore has $1+10(1+7+7)=151$ pairs. Each family has 211. Their union has
$$
211+211-151=1+10(6+6+1+7+7)=271.
$$

| Consecutive post-B words | Distinct windows | Windows giving different answers |
|---:|---:|---:|
| 1 | 91 | 30 |
| 2 | 271 | 0 |
| 3 | 390 | 0 |

It follows that 271 counts the actual ordered records at the **shortest sufficient length**. The instantaneous answer set has 61 values, or 31 if only the signed change is requested. To predict the complete future answer stream instead, the 20 distinct launch histories each have 50 distinct shifts and the sets of shifts are disjoint. This gives 1,000 states under equality of all future answers, checked over one common period.

## 5. Controls and limits

* Taking both samples **before** B also gives 271 pairs, but ten pairs are ambiguous. Cardinality alone does not certify the reading.
* On height two the same launch family has first complete return 34 and 270 post-B pairs with 30 ambiguous pairs. The same partner is met again immediately.
* Choosing one of the two gain branches removes 60 ordered records. Removing the common phase freedom changes the problem too.
* A pair compatible with one current response need not determine its next pair. The two words are an observation window. No new register holding both samples or executing the decoder is assumed.
* Identifying the alphabet with a field by counting misses the operation. See [the explicit obstruction and larger working quotients](QUOTIENTS.md).

## Replay

From this directory run `python3 -B seed.py`. For a direct comparison of every minimizing preparation and both bits against the public pair and B implementations, run from the repository root

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/seed.py --all --canon reproduce/h3-referenced-record/verify.py
~~~

The replay makes no use of a modulus to decide a native collision or the window length. All results here are at the integer-law level, with no change to the Canon.
