# Which clock survives at the receiving site?

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378)**

[Minimum launches](RECEIVER.md) · [Exact field](CLOCK.md) · [Two signs](OBSERVER.md) · [Arithmetic of this clock](EVENT-CODES.md) · [Verifier](events.py)

On the Q=56 family, the two radiation words at Y support a **four-state cycle** when sampled at each active B. Require the same value to be readable through every intervening idle tick and only two states survive. Require a new autonomous step on every tick and the local snapshot supports just one state, even with both material rails. All three conclusions use the same trajectories.

In the [change question](QUESTIONS.md), the observer is allowed to choose an input bit about the change of local words. This gives a separate criterion selecting the active section.

## 1. What the label has to do

The observer gets a specified reading at a cut, with no launch or time label. An autonomous label is a function of this reading for which the next label is determined by the present label alone. No assumption is made about an arithmetic, ordering, cardinality or invertibility of the label set. We keep the **finest** such label, identifying only what every such function must identify. It may discard information about the current answer.

In comparison, to predict *all future observations*, two histories with different futures must be separated. This can require more information than the current observation supplies. Here we ask how much of the current observation can advance by itself.

For a union of finite cycles begin with one node per occurrence. Link equal observations. For every link also link the two successors, closing under equivalence. Every link is forced. When this stops the classes themselves are observable and have a unique successor, proving maximality. In [events.py](events.py) a successor pair enters the queue only when an edge joins previously distinct components. The accepted edges span each component, so their images suffice. The program checks the observation and successor conditions again on the answer. A total successor on these classes is surjective by cyclicity and hence a permutation.

On one cycle of length N the number of classes is simply
$$
\gcd\big(N,\{t-u:\text{readings at }t,u\text{ agree}\}\big).
$$
Each equality forces all its translates, and the resulting differences generate precisely the subgroup of multiples of this gcd. Multiple launches can force additional identifications between cycles.

## 2. Keep only the active contacts

Use the unmodified [fifty-tick orbits](CLOCK.md). Read $w=CLK_Y$ and $c=CORR_Y$ after B. The active section is distinguishable here by $q(w)>10$. There are eight such contacts followed by 42 idle ticks. The successor of the eighth contact is the first in the next train, **43 ticks later**. We discard the duration in this section.

Index the eight events by $n=0,\ldots,7$ for the proof. With $G=J$ or $I=J^{-1}$, $\beta=\tau j^m$, $\tau=\pm1$, set $k=1+\lfloor n/2\rfloor$, $u_k=1-\rho^k$ and $v=(w+c)/2$. The field formula gives $v=\beta u_k$ and

| n | w | c |
|---|---|---|
| even | $(1+G)v$ | $(1-G)v$ |
| odd | $2v$ | $0$ |

### Upper bound before choosing a clock

Write $\sim$ for forced equality of labels. Since $u_4=-\rho^{-1}u_1$ and $u_3=-\rho^{-2}u_2$, agreement of the first and fourth pairs, or the second and third pairs, gives for fixed G
$$
(\beta,n)\sim(-\rho\beta,n+6),\qquad
(\beta,n)\sim(-\rho^2\beta,n+2).
$$
For the first equality start at $n=0$, for the second at $n=2$. Propagating each around the cycle proves both for every n. Composing them identifies $(\beta,n)$ with $(\rho^3\beta,n)$, thereby erasing every fifth-root rotation. We are left with $(\beta,n)\sim(-\beta,n+2)\sim(\beta,n+4)$. The two gains have identical radiation on odd n, which identifies their corresponding classes throughout. At most four classes remain.

### A local reading attaining the bound

For $a=\sum a_i j^i$ use $\ell(a)=-\sum i a_i\bmod5$, the coefficient of $\pi=1-j$ modulo $\pi^2$ on words divisible by $\pi$. This is independent of the five-slot representative. Here $\ell(v)=2k\tau\bmod5$. Let $\chi(v)=1$ when this digit is 1 or 2, and $-1$ when it is 3 or 4. Then
$$
\boxed{Z(w,c)=\chi(v)\,\mathrm i^{[c=0]}=\tau\,\mathrm i^n,\qquad Z_{\rm next}=\mathrm i Z.}
$$
The complex notation names the four classes. The formula on the left uses no n, G, launch sign or external tick. Indeed the signs of the four centres for $\tau=1$ are $+,-,+,-$. The zero test on c can equally use $\ell(c)=0$ on active rows. Two event advances act on this **label** exactly like negating both radiation words. The words themselves need not be negated. Four event advances restore the label.

Put $x=\operatorname{Re}Z+\operatorname{Im}Z$, $y=\operatorname{Re}Z-\operatorname{Im}Z$. Both are signs. Their actual next values satisfy
$$
(x',y')=(y,-x),\qquad S=\operatorname{Im}(Z'Z)=xy,\qquad
\Omega=\operatorname{Im}(Z'\overline Z)=1 .
$$
These are the [two-role readings](OBSERVER.md) applied to derived local data. Exactly one sign changes at each event, alternating between the two roles. The state already determines the preceding state of the label. Choosing the conjugate convention reverses the sign of $\Omega$. This is a reversible rotation with no distinguished first turn. No new rail, participant or intervention has been assumed.

## 3. Which missing information matters?

Each entry below is **different observations → finest autonomous labels**. An n-event history ends at the current event and may cross the silent gap.

| Observation per event | One | Two | Three |
|---|---:|---:|---:|
| CLK alone | 50 → 2 | 120 → 8 | 160 → 160 |
| $(w,c)$ | 60 → 4 | 120 → 8 | 160 → 160 |
| $(w,c)$ up to a common sign independently at each event | 30 → 2 | 60 → 4 | 80 → 80 |
| Centre v | 20 → 1 | 60 → 4 | 80 → 80 |
| Signed increment $\delta$ | 30 → 1 | 110 → 4 | 160 → 160 |
| Branch and $\delta$ | 60 → 2 | 120 → 8 | 160 → 160 |

These are exact finite checks over the twenty cyclic histories. Several entries admit short proofs.

* For CLK the first J event equals the third I event at the same $\beta$. This identifies opposite Z values. Divisibility of w by 2 still alternates. Erasing the sign of the pair also identifies opposite Z values. The centre alone repeats on consecutive events, linking adjacent phases. All G and $\beta$ have already been connected by the upper-bound argument.
* Two successive radiation pairs reveal G at their unique nonzero c, since $w-c=2Gv$ there. The upper-bound equalities in section 2 still hold within each gain by comparing two-event records ending at $n=1,7$ and $n=3,5$. Thus $(G,Z)$ is exact. With the sign forgotten the eight labels reduce to $(G,n\bmod2)$.
* Three successive events contain two distinct consecutive centres. In order of occurrence their difference $v_{\rm new}-\rho v_{\rm old}$ is $\beta K$ for $k<4$ and $2\beta K$ at the wrap from 4 to 1. These disjoint possibilities recover $\beta$, then k, the position within the pair and G. All twenty cycles and every one of their eight positions are recovered from the two-rail history. The table checks that CLK by itself also suffices at length three.
* Supplying the branch with w gives 80 current observations and eight labels $(G,Z)$. The same holds for $h(r0_Y)$ with $(w,c)$. On the first event in each pair the radiation determines G. On the second $h(r0_Y)=h(G)h(v)$ determines it. With **all four local words** there are 800 observations and 80 labels $(G,\alpha/\beta,Z)$. Recover the ratio from $r0_Y/v$ at the first event and $r0_Y/(Gv)$ at the second. The upper bound applies at fixed ratio by rephasing $\alpha,\beta$ together.

### If the answer is the observation

The [increment orbits](SIGNS.md) give the unique expression $\delta=\tau' j^b J^e K$ with $e=-1,0,1$, $\tau'=\pm1$ and b modulo five. Use $\chi(\delta)=(-1)^e\tau'$, agreeing with the earlier digit rule on the centre orbits $e=0,1$. Define $U=\chi(\delta)\mathrm i^{[\mathrm{branch}=2]}$. The table in section 2 gives
$$
U=-\mathrm i Z\quad(G=J),\qquad U=-\overline Z\quad(G=I).
$$
The two advances are now $+\mathrm i$ and $-\mathrm i$. For each fixed G, four states suffice and the upper bound follows from the same two identifications. The 20 shared answers with $\delta\in\mu_{10}K$ identify matching U across the two gains, covering all four values. With G unavailable the two successors of each such value must agree as labels. Opposite U therefore merge, leaving the branch bit. Dropping the branch also identifies its two values, since each increment occurs with both branches.

## 4. What changes if silence counts?

**Hold between collisions.** Require the event label to be readable from $(w,c)$ at *every* cut, unchanged at idle steps. The first blank after event eight has to carry the same label for every launch. This identifies both signs of the last phase, leaving at most two labels. The single bit $[c\ne0]$ works throughout. It toggles at each active B and stays fixed at all other steps. The active-only four-state label cannot be held as a function of the current local words through silence.

**Advance every tick.** Two successive blanks force one fixed point shared by every launch. Every local snapshot label therefore collapses, including a label using all four words. A history restores information.

Here is the full result for ordered consecutive post-B CLK observations. Time t is the final cut of the record. Use $\beta=\tau j^m$ as above.

| Length | Raw records at first length | Finest label | Classes |
|---|---:|---|---:|
| 1 | 91 | constant | 1 |
| 2 | 271 | $t\bmod2$ | 2 |
| 3–12 | 390 | $(\tau,t+10m\bmod50)$ | 100 |
| 13–43 | 690 | $(\beta,t\bmod50)$ | 500 |
| 44 or more | 1,000 | $(G,\beta,t\bmod50)$ | 1,000 |

For a pair $(x,y)$ the last tick is odd exactly when either $q(y)>10$ and $y\notin2O$, or $q(y)\le10$ and $x\ne y$. This follows from the active table and the repeated words in the idle blocks. Equal zero pairs at multiples of ten force a common label across all launches there and identify a shift of ten. The first and fourth active pairs with adjusted phase also identify a shift of six. Their gcd is two.

For lengths 3 through 12 compare cuts 9–20 at $\beta$ with 39–50 at $\rho\beta$. The histories agree even across gains. This joins a shift of 30 to a rotation of two fifth-root steps, generating all identifications in the 100-class row. For lengths through 43, cuts 8–50 are identical in both gains. The converse checks at lengths 3, 13 and 44 are finite. Group all 1,000 endings by their word sequence. Each group gives exactly one displayed label, and these labels advance by adding one to the time coordinate. Longer windows retain each shorter suffix. The program independently computes the forced partitions for every length through 44 and compares them in both directions.

**Order and the current answer.** The 241 unordered pairs still recover the [full signed answer](OBSERVER.md), but have only a constant autonomous label. Of the 30 reversal pairs, 20 idle pairs keep tick parity and ten B1 pairs exchange it. One identification between the two parity classes already collapses the clock. Restoring just parity to the unordered record gives 251 values. Restoring it to the answer gives 82. Neither operation restores the full ordered record. [Testing a possible continuation](RETURN.md) has a different effect.

The four-cycle here is on the active section. A period-four clock cannot advance at every ordinary tick on a fifty-cycle. Even a long record cannot evade this divisibility condition. These results separate the observation, the choice of when to advance and the arithmetic permitted on a label.

## Replay

Run `python3 -B events.py` here for the twenty radiation histories. The following command at the repository root includes all material phases, both matchings and a cross-check against the public v121 implementation.

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/events.py --all --canon reproduce/h3-referenced-record/verify.py
~~~

[What if the clock must be recoverable from an arithmetic code?](EVENT-CODES.md)
