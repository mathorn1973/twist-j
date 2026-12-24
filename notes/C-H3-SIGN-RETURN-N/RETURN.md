# What the first nonzero return distinguishes

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · exploratory, with prior exposure to the numbers**

[Preparation and exact law](RECEIVER.md) · [Two coupled clocks](CLOCK.md) · [Reading a change](OBSERVER.md) · [Verifier](returns.py)

A receiving site Y starts empty. On the minimum-cost immediate-hit orbits, keep a record of **two consecutive post-B CLK words** at Y. Two pieces of information separate every such record.

1. Which relative positions of the source and receiver clocks are possible now?
2. Which signed CORR changes are possible at the first strictly later active collision at Y?

The [complete orbit formula](CLOCK.md) explains how a slower phase distinguishes two cuts that have the same untimed returns. The relative position comes from the current two CLK rails, including their common part. All five positions are needed in this comparison. A single realization of the two readings fails the same reconstruction test. The distinction between a set of possible continuations and an observed one is essential.

## 1. A phase in the actual state

Use $X,Y$ as in [the single-site experiment](RECEIVER.md), and write $x=\mathrm{CLK}_X$, $y=\mathrm{CLK}_Y$ on one post-B cut. There is a unique $\kappa$ modulo five such that
$$
x-y=\rho^\kappa(x+y),\qquad \rho=j^2,\qquad x+y\ne0 .
$$
On the whole period $\kappa_t=\lceil t/2\rceil\bmod5$, with $t=0$ at launch. The first eight cuts follow from $x=a(1+\rho^k), y=a(1-\rho^k)$ in the active table. Over the remaining cuts the verifier checks the displayed identity directly. The common factor a may change. There is no assumption that $x+y$ is constant over the orbit. It is preserved by C on this edge when matched, and it gives the reference on the particular cut being read.

Only two digits are needed. Let $\pi=1-j$, write $w=w_0+w_1\pi\bmod\pi^2$ and use the four integral coefficients $w_i^*$ of w. Then
$$
w_0=\sum_i w_i^*\bmod5,\quad w_1=-\sum_i i w_i^*\bmod5.
$$
The launch family has $y_0=0$ and $x_0\ne0$ throughout. Since $\rho^\kappa=1-2\kappa\pi\bmod\pi^2$, substitution gives
$$
\boxed{\kappa=y_1/x_0\pmod5.}
$$
Common phase and global sign cancel. This formula uses both sites at one cut. The phase is available even when B is idle. In particular $y_{11}=y_{12}$, but the same two-site clock continues through the next matched transport. Let b indicate whether the matching just used differed from the initial matching. The tick residue is $2\kappa+b-1\bmod5$. Three consecutive phases always show a step of $+1$ in the forward order, with the other step zero. Two phases can coincide. With b present the tick residue advances on every step, so two cuts now suffice to identify their order relative to the known law.

## 2. The first strictly later response

Write $w=(y_{t-1},y_t)$ and $\tau(t)=\min\{s>t: \delta_s\ne0\}$, with the trajectory continued periodically. The change $\delta_s$ is measured across B at Y alone. No test of a sum over different ticks is involved. Let
$$
P(w)=\{\kappa_t:\ w\text{ occurs at }t\},\qquad
D(w)=\{\delta_{\tau(t)}:\ w\text{ occurs at }t\}.
$$
Take the union over time, both gains and all common radiation phases. Equivalently, enumerate the twenty distinct fifty-cut radiation traces with their phase. Use sets, ignoring both multiplicity and the time to the return.

**Finite result.** $D$ takes 141 values. Within each group of records with the same D the nonempty sets P are pairwise disjoint. The following is the complete ambiguity table.

| Records with one common D | Number of such groups | Records |
|---:|---:|---:|
| 1 | 91 | 91 |
| 2 | 20 | 40 |
| 4 | 10 | 40 |
| 5 | 20 | 100 |

Thus $(P,D)$ separates all $91+40+40+100=271$ records. Even one actual current phase and the **set** D suffice. Each five-member group has the five singleton phases. Any fixed encoding of phase preserving this test must therefore keep all five. Suppressing the sign of each return separately leaves only 136 distinct $(P,D)$ values.

Here is a direct way to see a five-member group. In the normalized trace take the windows ending at 21, 23, 25, 27 and 29. Their phases are $1,2,3,4,0$. Each occurs again ten ticks later with a compensating common phase. The next nonzero change comes at the start of the next train. Its possible signed values are the same for the five windows. Equality of those sets, including the absence of additional possibilities, can be checked in the twenty traces. This is the obstruction to a four-position reading. No numerical modulus for the record alphabet enters the test.

### What a single run tells us

An actual $(\kappa_t,\delta_{\tau(t)})$ has 130 possibilities. **Eighty** admit different current answers. The profile theorem does not equip Y with a list of counterfactuals. If the unordered record is supplied, one actual first response suffices to order it. Indeed, D is disjoint across every nontrivial reversal pair. It also does not require a hidden fifth input register. The phase uses the two existing CLK words.

There is a simultaneous observation determining w itself. Use $(y,x,\eta,b)$, where $\eta$ is the material bit of [the local decoder](OBSERVER.md) and b specifies the matching just used relative to the original edge. On this family there are 410 such inputs and every one fixes w. Removing respectively $y,x,\eta,b$ leaves 140, 81, 40, 80 ambiguous inputs. This is irredundancy for these four fields, with no assertion of global minimality. An inverse observation of the required record need not be a native operation that stores or transmits it.

## 3. Losing the order and recovering it

Of the 271 windows, 41 are diagonal, 170 have no possible reverse, and the remaining 60 form 30 reversal pairs. The explicit active identity is
$$
A=(1+J)u_1=(1+I)u_2,\quad B=2u_1.
$$
The J window ending at 2 is $(A,B)$ and the I window ending at 3 is $(B,A)$. Both have tag 1 and change $A-B$. The J window can also occur at 8 after a common phase change. The other two orbits of reversals, with ten pairs each, come from entering and leaving the idle blocks through zero. Consequently forgetting order gives
$$
41+170+30=241
$$
unordered records and preserves the signed current answer.

For a window w, let $R(w)$ contain the CLK words that actually follow it in at least one run. The following one-bit question restores all the order that was lost.
$$
\boxed{0\in R(w)\ ?}
$$
Exactly one orientation of each of the 30 pairs admits zero. For the active example it can follow the J occurrence at 8. It never follows the I occurrence at 3. For an idle reversal the exit to zero can be followed by another zero. The entry into a nonzero block cannot. Among 91 candidate words, zero is the **unique** single next-word test that separates all 30 pairs. Forty other tests each separate one pair, fifty separate none. Admissibility refers to a continuation somewhere in the family. The next actual word need not be zero.

There is a second, simultaneous solution. For each w the square $\sigma=\kappa^2\bmod5$ has a single value even when P has two members. A bit indicating $\sigma=1$ suffices together with the unordered record. With only the sum $y_{t-1}+y_t$ the three values $0,1,4$ are all needed for a fixed encoding of $\sigma$.

| Possible $\sigma$ for a given sum | Number of sums |
|---|---:|
| $\{0\},\{1\},\{4\}$ | 1, 80, 90 |
| $\{0,1\},\{1,4\},\{0,4\}$ | 20, 20, 10 |

All 221 sums together with their attained square values give 271 distinct records. Each two-valued row forces a different separation. This is one instance where the lost sign of a square root can safely be forgotten for a specified question. Elsewhere in this same experiment, the first-change profile needs the full phase.

### Exactly which thirty records restore order?

There is a bijection with the entire [alphabet of nonzero signed changes](SIGNS.md). For each nontrivial reversal pair choose its unique orientation $(a,b)$ admitting a zero successor. Map it to the actual CLK loss $a-b$. The three rows follow from the [trace table](RECEIVER.md).

| Selected orientation, up to a common signed phase | Loss orbit | Where the CLK loss goes |
|---|---|---|
| J train, $(A,B)$ as above | $\mu_{10}K$ | CORR at Y through B1 |
| Exit from a J-type idle block, $(J u_4,0)$ | $\mu_{10}JK$ | CLK at X through C |
| Exit from an I-type idle block, $(I u_4,0)$ | $\mu_{10}IK$ | CLK at X through C |

In the first row $A-B=(J-1)K=\rho K$. In the other two $u_4=-\rho^{-1}K$. All three orbits have size ten and distinct Hermitian values. In the idle rows the local B increment at Y is zero. The outgoing transport equals a change attainable on an active B elsewhere in the family. This is equality of signed words, not identification of the events.

Retain the sole order where there is just one, and the order without a zero successor for each doubleton. Those representatives account for the 241 unordered records. The remaining 30 now carry exactly the 30 distinct losses in the table. The decomposition is equivariant under common signed phase. It supplies a reason for the difference of the counts within this experiment, with no arithmetic identification of the underlying sets.

### Why 241 does not force a field operation

The unordered pair is also equivalent on this domain to its sum together with the flag that at least one word is zero. The verifier counts 241 such combinations. The 240 nonzero unordered pairs form 24 free orbits under the signed phases. A labelling equivariant for any fixed embedding of these phases into $\mathbb F_{241}^\times$ is therefore possible in $24!\,10^{24}$ ways. This is substantial freedom.

An additive origin rule gives an obstruction even without assuming linearity in the two words. Let F be symmetric and odd under common sign reversal, with values in an abelian group in which doubling is injective. Suppose a common shift by c changes F by $L(c)$ independent of the starting pair whenever both endpoints occur as unordered pairs. Shifting by $-(a+b)$ gives $(-b,-a)$, an available pair, hence
$$
2F(a,b)=-L(-a-b).
$$
Then the sum alone determines F. Ten sums carry different answers. For instance $(1,-2,-2,-2)$ is the sum at the idle window ending at tick 23 in the normalized J run and at the active window ending at tick 1 in the I run with $\beta=-j^3$. No such odd symmetric code over the field can even read the current branch. The argument leaves the nonlinear sum-and-flag construction intact.

Another tempting equality fails a direct check. In the [linear search at index 271](QUOTIENTS.md) exactly one direction reaches 241 occupied codes. It is $5a(187)+b(187)\bmod271$, up to a nonzero scalar. Ten of its codes mix different answers. The true 241 unordered records have no such conflict.

## 4. A minimum using only the allowed continuations and the current change

For a record let $R_n$ be the set of length-n words that can immediately follow it **in one and the same orbit segment**. If the code must answer every membership question for $R_n$, any different sets require different codewords. Keeping the set itself attains this bound. The same argument applies to a set together with a prescribed output.

| Required from the record | Minimum labels |
|---|---:|
| Signed current change alone | 31 |
| Current branch and change | 61 |
| $R_1$ | 142 |
| $R_1$ and current branch and change | 162 |
| $R_2$ | 261 |
| $R_2$ and current signed change alone | **271** |

Thus a natural additional requirement suffices to make the full size necessary. Preserve the current signed change and allow the very same length of CLK observation again, immediately after this one. The specification does not request a copy of the original pair. There is also a test using only continuations. One preceding and one following word, as separate possibility sets, give 261 classes. One preceding and two following give 271.

The two-step qualification matters. There are 420 actual four-word windows. Splicing locally compatible three-word windows gives 1,720, with excess continuations for 190 starting records. Deterministic continuation of the full state and a test on a projected history are different operations.

For future CLK alone the first fully separating horizon is 44. For future signed changes alone, including zero at each idle tick, it is 42. In the first test the two modes at tick 7 have the same next 43 CLK words. In the second, the ten oriented exits at tick 9 are followed by 41 zeros. The verifier checks sufficiency at the next length in each case. Shorter horizons are projections.

## 5. Counting the wait instead of reading the current phase

Use only the delay $d=\tau(t)-t$ and the first two strictly later nonzero changes $u,v$. For each record keep the set of possibilities. With d and u alone there are 221 different sets, even with exact d. For $(d\bmod m,u,v)$ the counts at $m=1,2,3,4,5$ are $191,191,231,211,271$.

Five states are necessary even among deterministic counters initialized identically at the query and advanced by one fixed map on each tick. The five records from Section 2 have the same possible $(u,v)$ with delay lists
$$
(20,30),\ (18,28),\ (16,26),\ (14,24),\ (12,22).
$$
At each translation the entire labelled set shifts by two. A counter with at most five states has reached its periodic part before delay 12. If the period is at most four, two of these translations have identical counter readings at both delays. Thus every five-state solution in this class has to use a five-cycle. There is no restriction here on the decoding table.

For **one realized run** even the exact delay and the next two signed changes leave 30 ambiguous values among 950. Adding the third signed change gives 1,000 distinct values, one for each radiation history and cyclic position. Exact d ranges from 1 to 43. The long idle interval explains the sharp lower bound of 43 delay states for that last task with a unary counter. For any one history, cuts 8 through 50 have identical subsequent untimed pulse streams. Delay 43 at cut 8 has an active current answer, while delays 1 through 42 have idle current answers. A counter with fewer than 43 states would repeat the state of delay 43 earlier. This bound assumes that only the delay to the first response is timed.

## Scope and replay

Run `python3 -B returns.py` here. [observer.py](observer.py) checks both gain traces in all radiation orientations and provides the actual relative phases. [returns.py](returns.py) builds sets from the cyclic histories. Each group in the tests is defined by equality of integer tuples, with no field evaluations or statistical weights.

The results concern the chosen receiver question, launch family and observation cut. No claim is made that H3 selects this family by itself, that an observer implements set-valued comparisons in one history, or that 241 and 271 here carry a particular field structure. The [arithmetic obstruction](QUOTIENTS.md) applies when translations and J must act on the code.
