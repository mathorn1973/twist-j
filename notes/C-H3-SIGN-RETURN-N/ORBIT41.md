# What can keep time when the site itself returns?

**NON-CANONICAL · L1 · calibration explored after observing 41 and 271 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · [verifier](orbit41.py)**

[The one-run minima](ONE-RUN.md) · [The four event phases](EVENTS.md) · [Codes on the two radiation words](EVENT-CODES.md) · [The sign comparison](REFERENCE.md)

We knew the factorization used below when we considered this calibration. The calibration is an extra condition on codes. Its consequences do not establish which observable an H3 site selects.

The least-cost example with two opposite pasts and both exact local returns takes 41 ticks to repeat the local word sequence. Its present row cannot keep even a two-state autonomous clock that advances on each tick. Nine rows recover the entire phase. Ten tell whether an ordered record is being played forward or backward. The material sign alone can recover the phase after twenty forward samples, but even its whole cycle can be read backward.

## 1. A bit used during a return

Fix the one-site launch $(1,-1,4,0)$ with the CLK axis of length at least four. Adopt the notation of [the full return calculation](ONE-RUN.md). There are nine different local rows. Four alternating blocks
$$
(A_1B_1)^5(A_2B_2)^5(A_3B_3)^5(A_4B_4)^5
$$
are followed by one occurrence of the launch row. Each $B_k$ has material words $(1,-1)$. From the radiation half-difference $w_k=1+\rho^k$ we recover the previous material sign. For example the [third-digit formula](DEPTH.md) gives $V(w_k)=k^2$ in $\mathbb F_5$. It reads $+1,-1,-1,+1$ for the four blocks. At every interior $B_k$ the next active B restores the whole previous $A_k$.

For the first four copies of $B_k$ this happens without an intervening transport at X. At the fifth copy the outside word has completed its own circuit and the next exchange can change the outcome. An observer who knows both previous and present local rows still cannot count the repetitions from those rows alone. If every word on the board had returned together with X after two ticks, the matching would also have returned. The two-cycle could then never admit a different past at this same material pair. Some state outside X must carry a difference through the local return.

## 2. Knowing the phase and reading a direction

Fix the preparation and hide the starting phase. A forward window specifies the phase if no two positions in the cycle yield that window. A direction test asks whether the sets of windows and of their reversals are disjoint. The latter test assumes the forward rule is known. Brackets in the table give the number of different single observations.

| Input at X | First length deciding phase on all forward starts | First length deciding direction on all starts |
|---|---:|---:|
| Four local words (9) | 9 | 10 |
| Material pair or material sign (3) | 20 | none |
| Relative harmony of that sign (2) | 40 | none |

The complete local row identifies k and the position within an alternating pair. The longest repeated word is eight rows long inside a single block. A nine-row palindrome is available inside that block. Across a block boundary, the ordered pair of different blocks has no reverse occurrence, including the boundaries of the singleton. A full ten-row alternating block starts with A and ends with B. This proves the first row.

The material signs alone form
$$
(\mathrm i,1)^5(-\mathrm i,1)^{10}(\mathrm i,1)^5,1
$$
cyclically. They agree with their reversal up to translation. Harmony identifies the two imaginary signs, leaving forty alternating positions and one extra real position. The verifier compares all cyclic factors, including those crossing the singleton.

**Why there is no smaller autonomous clock on these windows.** A function of the current window that advances by a fixed deterministic rule must be periodic with period dividing 41. Every equality of two different positions persists under all simultaneous shifts. Since 41 is prime, a single such equality collapses the entire cycle. The stated phase thresholds are therefore also the first lengths permitting any nonconstant autonomous phase on this orbit. Reading only on selected events is a different task.

**When both signed launch phases are hidden.** Replace the launch by $(\alpha,-\alpha,4\beta,0)$ with independent signed fifth roots. Keep the rail choice fixed. Time direction from the local row still first becomes certain at length ten. Time position and both launch phases require eleven. The first block at $\beta$ can coincide throughout with the fourth at $\rho\beta$, since $w_4=\rho^{-1}w_1$ and $G_4=G_1$. Propagating that identification five times shifts the position by 150 modulo 41, so no ten-row label can advance nontrivially on an individual cycle across this family. Eleven rows give 4,100 distinct records. Window comparison also checks the direction claim across launches. Thus the order in which these capabilities appear depends even on which reference is already known.

## 3. A present reading of the entire 41-cycle

Return to the fixed launch. Call the sum of the CLK words at vertical distance one from X on its line Y and the corresponding sum at distance two Z. Count each site once. These sums avoid choosing the occupied side using an external timestamp. Write
$$
D=(Y-Z)/2,\qquad d=(r0_X-r2_X)/2,\qquad
\boxed{(w,c)=\big((1+d)D,(1-d)D\big).}
$$
This is a constructed reading. It is the pair with centre D and half-difference $dD$. Nothing has been added to the H3 rule. In the $i$-th position of block k, $1\le i\le10$, the field calculation gives
$$
D=\rho^{\lfloor i/2\rfloor}(1-\rho^k),\qquad
d=\begin{cases}G_k&i\text{ odd},\\1&i\text{ even}.\end{cases}
$$
At the singleton $D=0$.

Within each parity of a fixed block, D runs over five rotations. Opposite blocks $k,5-k$ have the same gain and supply the opposite signed orbits since $1-\rho^{-k}=-\rho^{-k}(1-\rho^k)$. Thus there are forty different nonzero pairs, plus zero. **All forty are actual pairs in the larger, sixty-pair alphabet of the [Q=56 receiver](EVENTS.md)**. On the opening halves this reading uses only one gain per unsigned centre orbit. At the receiver both gains are possible. This embedding does not assert that the two configurations coincide or follow the same rule on these pairs.

For the three minimum full-domain codes that recover the receiver's four event phases, write
$$
P(w,c)=w(r)+b\,c(r)\pmod{41}
$$
with evaluation at $j=r$. [The separate enumeration](EVENT-CODES.md) gives
$$
(r,b)=(10,2),\ (16,18),\ (37,21).
$$
On the forty nonzero pairs above **each of these codes is a bijection onto all nonzero residues**. Zero supplies the singleton. One can check this directly by the formulas for d and D, or by the verifier. The one-step update on the resulting labels is a 41-cycle. Its numerical differences vary. A relabeling by elapsed time is required to obtain ordinary addition of one.

### How much of the motion agrees?

Let $\ell$ read the coefficient of $1-j$ modulo $(1-j)^2$ and set $\chi(D)=+1$ for $\ell(D)=1,2$, $-1$ for $3,4$. On the forty pairs the event phase is $\mathcal Z=\chi(D)\mathrm i^{[c=0]}$. Its signs across the four blocks are $+,-,+,-$ because $\ell(D)=2k$. While the receiver always advances by a positive quarter-turn on its active section, this forty-step section has 24 positive and 16 negative quarter-turns, including the wrap past zero. Within each block there are five forward steps and four reverse steps. Each transition between blocks is positive. Cancel the adjacent inverse steps in each block, or keep only its first and last phase. The eight remaining phases agree exactly with the eight receiver phases for positive launch sign. **No single receiver launch supplies all eight raw pairs**, because its gain is fixed across the train.

The block endpoints also restore D itself. Hence their code ratio is $2/(1+G_k+b(1-G_k))$. Search the three codes for a forward ratio $1-j^a$, $1\le a\le4$. Only $r=10$, $b=2$, $G_k=J$, $a=4$ works, in blocks 1 and 4. This is the same test as on the [immediate receiver return](EVENT-CODES.md). At the first two adjacent ticks of each long block D has already rotated by $\rho$ and **none** of the three codes meets that ratio test.

## 4. A different calibration supplied by the block length

The radiation centre at X is constant inside each block. Its five successive distinct values are $1+\rho^k$ for $k=1,\ldots,5$. Subtract their mean, one. The contrasts $u_k=\rho^k$ on the four active blocks are units, and $u_{k+1}=\rho u_k$. Let m be the measured length of a full block.

One can ask for a reading in which the accumulated contrast from a full block can replace the first contrast of its successor, even after further arithmetic. The discrepancy is
$$
\sum_{\text{block }k}u_k-u_{k+1}=(m-\rho)u_k .
$$
The four $u_k$ form an integral basis of $O=\mathbb Z[j]$. Thus the abelian group generated by the discrepancies is exactly $(m-\rho)O$. This equality is a proposed calibration of accumulated and single readings. The raw contrasts in H3 remain distinct.

Because $\rho$ is a primitive fifth root and $j=\rho^3$,
$$
O/(m-\rho)\ \cong\ \mathbb Z/\Phi_5(m),\qquad
\Phi_5(m)=1+m+m^2+m^3+m^4 .
$$
Here $m=10$, the period is $4m+1=41$ and the quotient has $11\,111=41\cdot271$ elements. The root is $j=10^3$, giving 16 modulo 41 and 187 modulo 271. This selects the **second** of the three minimum event codes when one also asks for that code to factor through the calibration. For example the single form $w+\rho^2c$ reduces there to $w(16)+18c(16)$. It assigns distinct residues modulo 41 to the full 41-cycle. The projection of the entire arithmetic quotient onto these residues has a kernel of size 271. Only one input of the cycle is observed per projected label.

This comparison has an exact relation to the earlier two cubic discrepancies. Put $J'=1+\rho^2$ and $L'=1-\rho^4$. Direct reduction gives
$$
\big(L'(3-J')-2\big)\big(1-(L')^3\big)=J'(10-\rho).
$$
The factors have norms 41 and 271 respectively. The cube of $L'$ is 2 in the first and 1 in the second. This is the substitution $j\mapsto j^2$ in the earlier arithmetic identity. It leaves the H3 dynamics as given. The endpoint difference test and the accumulated-centre test mark **different** roots modulo 41.

### Two controls

* Imposing the same accumulated-to-next relation on the singleton would also kill $1-\rho$. Its norm is five, coprime to $11\,111$. The contrast quotient would be trivial.
* Counting one contribution per two-tick return gives $\Phi_5(5)=781$, coprime to 41. Counting every tick is a substantive choice.

[The minimum sign memories](REFERENCE.md) derive 271 in a second sense. With the stated calibration on the centre alone, it is the least number of arithmetic labels deciding one specified three-valued sign over the receiver family. Neither this question nor the calibration is forced by an unobserved run.

The [two-clock test](SELECTION.md) removes the preset count. With a common return order and the finest quotients it selects one clock counting every tick and one counting equality with the row two ticks earlier. Both use this orbit. The calibration itself remains a stated condition.

## Replay

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/orbit41.py --canon reproduce/h3-referenced-record/verify.py
~~~

The verifier checks both matchings, lengths four, six and eight of the long axis, all 100 launch phases for the window test, both receiver gains and the shared arithmetic. The proof of the form of the orbit for arbitrary larger axes is in [the one-run argument](ONE-RUN.md).
