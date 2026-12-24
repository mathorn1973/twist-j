# A local sign and a five-state return in H3

**NON-CANONICAL · L1 · exploration with prior result exposure · [#2378](https://github.com/mathorn1973/twist-j/issues/2378)**

**Scope.** These notes cover the local sign, the 41-cycle and conditional comparisons on specified records. We knew the target 271 when we chose the arithmetic comparisons. Some of them use the observed 41-cycle as a calibration. Each minimum refers to its stated preparation, observation point and allowed operations. The tests leave open which comparison, if any, an H3 evolution would choose. Under the [reading-family policy](../../POLICY.md), they do not select a physical reading.

Start with [two local rows](LOCAL.md). A single bit of an earlier balanced orientation survives in a pair of radiation words after both material outputs have become identical. The least active scalar account is 10 per site. The complete two-cycle has no detectable time direction. [Minimum moving records](MINIMUM.md) give sharp costs 12 with a second occupied site and 14 from one occupied site. At the latter cost the first change of a local sum recovers a missing phase reference.

To see both earlier signs [on one site of a single run](ONE-RUN.md), the sharp one-site launch cost is 20. Requiring both visits to restore their own complete preceding local row on the very next tick raises it to 36. The latter orbit has [41 local phases](ORBIT41.md). A single local row can use the earlier sign, but nine rows are needed to locate the phase on the fixed forward orbit. Ten distinguish the forward and reversed records.

[Direction and unequal adjacent sums](ARROWS.md) shows why knowing the direction after ten snapshots leaves the centre calibration open. A separate minimum over repeatable agreements recovers the full hold against one input, up to reversal. [Unknown scale](CENTRES.md) gives the exact two-centre comparison and a rescaled launch that erases every calibrated centre.

[The first launch decision](LAUNCH.md) tests a single site from the first active B to the first change of centre. A fixed-price activation bit and an equal-sum split anywhere in this record select lengths 10 and 1 at minimum size 271. Requiring the initial transport decision too gives lengths 2 and 9 at size 1111. The sums themselves have different parity and cannot replace one another as unrestricted H3 inputs.

The [clock selection test](SELECTION.md) enumerates nonempty subsets defined by equality of successive local rows. At the first sufficient length of three snapshots, one counts all ten positions and the other counts the eight local returns. This selects a common order of three and quotient sizes 271 and 31 under an explicit accumulated-centre comparison and a restriction on further forgetting. The failure controls show which choices matter.

The [minimum reference codes](REFERENCE.md) compare two signs on the same sixty reached radiation pairs. Under a common-centre calibration from the 41-cycle, the identity of the changed position and the change in relative harmony each cost 41 arithmetic labels. Keeping both answers in one code costs 271, as does the ordered turn alone. The five joint answers force every minimum code to preserve the full sixty inputs. Removing the calibration gives 16 for the first question and 41 for the ordered turn. Restricting the reference to an initial balance removes the difference between the questions. The calibration and the arithmetic operations are explicit assumptions.

The [third relative digit](DEPTH.md) recovers the branch sign from a known active output. At that first sufficient precision, forgetting signed phases while keeping the two gains distinguishable selects a unique minimum partition of the word units. Its five values have an explicit all-pairs formula. The extra-digit and inactive controls give separate limitations.

An input sign change and the same change one tick later generally give different answers. On the unchanged integer H3 law their discrepancy has order **one or five**, on every even torus. A two-site preparation makes the five possible phases readable at successive admitted contacts. There the effect of comparing the two sign operations also occurs after two actual returns, up to a specified projection.

At a single active collision, the [two signs of a change](SIGNS.md) can be solved for exactly. The square of the signed CORR change admits four ordered radiation transitions, two orientations in each of two branches. A product with one conjugation separates the branches. The 30 nonzero signed increments also label, one for one, the 30 records lost on forgetting time order in the receiver experiment.

The [change question](QUESTIONS.md) allows every yes/no question about which local words changed. Exactly one, up to reversal of the answers, supports a nonconstant local label updated from just that answer across all minimum launches. It asks whether CORR changed.

The [event clock](EVENTS.md) gives four phases directly from the two radiation words at active B. Requiring the label to remain readable through silence leaves two. Advancing it on every tick from the current site alone leaves one. Two ordered CLK samples recover parity. Forgetting their order preserves the signed answer and loses even that clock.

The [arithmetic test](EVENT-CODES.md) gives the three smallest full-domain codes of the four phases. A single unrotated difference on an immediate forward return selects one and fixes the exponent of the difference. The resulting discrepancy has index 41 and occurs also as a factor of the unique lossless time code of index 451. At tick 8 the simultaneous pair coincides with the next tick's two-time record, although only the former is active.

A separate two-tick experiment singles out one of ten signed phases. Its least account is **29**, or **30** with vanishing total pair sums, in the interface below. At cost 30, changing a reference phase switches the word period between 9 and 17. The difference matters for any attempt to forget the input sign.

A related [single-site experiment](RECEIVER.md) starts with an empty receiver. Across all minimum-cost launches its shortest sufficient CLK window has 271 values. The [continuation check](QUOTIENTS.md) shows why this empirical alphabet cannot simply be a size-271 arithmetic memory. Both questions use the same unmodified transport and both active branches.

The [receiver readout](OBSERVER.md) separates a change of a named role from a choice of time direction. Forgetting the order of the two samples leaves 241 records, all with definite signed answers. A [single continuation question](RETURN.md) restores all 271. The same records are distinguished by the position of the two current clocks and the set of possible first nonzero responses. A single realized response is weaker.

The [complete field formula](CLOCK.md) gives two coupled return phases. A receiver restricted to the two original radiation sums can acquire the initial reference from the first change in their joint sum. Eleven consecutive cuts always suffice. Ten can coincide at different times.

[Cost proof and complete preparations](COST.md) · [Exact checks](check.py) · [Public Canon v121, H3](https://github.com/mathorn1973/twist-j/blob/fa807cea2a5ebf4053099dbc54c0878595465a00/canon/CANON.md#L18578-L18613)

## 1. Two orders of a sign change

Work over $O=\mathbb Z[j]$, $\Phi_5(j)=0$. Write $\rho=j^2$, $J=1+\rho$, $I=J^{-1}$, $K=1-\rho$, $L=JK=1-\rho^2$. Here $K$ denotes a ring element. Let $h(a)=a\bar a$, $T=h(J)$ and let $q(a)$ be the scalar account of one word. Use $F$ for a complete tick with the matching bit. On a matched edge, $C$ fixes the center $s=(a+b)/2$ and sends the half-difference $d=(a-b)/2$ to $\rho d$ if $a-b\in 2O$. Otherwise it acts identically. The subsequent site map $B$ uses both pair differences, their zero tests, parity and Hermitian norms.

At a fixed set of sites let $S$ negate **both** material words and leave everything else untouched. Define
$$
A=F^{-1}SF,\qquad B_* = S,\qquad R=B_*A.
$$
The two involutions align the two possible times of the sign change at the same input cut. The inverse is used for this comparison. No sign instruction or reverse tick is being added to the forward law.

**Order theorem.** $R^5=1$ on the whole state space. On a given state the least return under $R$ is five exactly when there is at least one admitted nonzero material pair with precisely one endpoint in the selected set. Here nonzero means that at least one word is nonzero, even if the difference vanishes.

**Proof.** The sign commutes with the site map, including all guards. It commutes with toggling the bit. Thus on the recovered original matching
$$
R=S C^{-1} S C.
$$
Edges with zero or two selected ends cancel. On a single-ended edge the sign preserves the admission test since $a+b\equiv a-b\bmod 2O$. Rejected edges cancel too. On admitted edges negating the second endpoint interchanges $s,d$ and negating the first interchanges them with both signs reversed. Either way
$$
R(s,d)=(\rho^{-1}s,\rho d).
$$
Admission persists. Each nonzero component has order five under the indicated rotation because $O$ is a domain. All edges use the same exponent. This proves the criterion. The same proof applies to simultaneous negation of both radiation words at selected sites, using their respective matchings.

In particular the mixed quantity $d\bar s$ advances by $\rho^2$. Subtracting its new value from its old value gives $L d\bar s$. This is an increment under the comparison. The increment need not be the next state of a forward register.

## 2. A preparation that distinguishes all the signs needed for one test

Use a $2\times2$ torus. Let $X=(0,0)$ and $Y=(0,1)$, leaving the other column empty. At the cut just **after the first transport**, before the first site map, write the four words in rail order as
$$
X=(x,-x,J,-J),\qquad Y=(K,-K,j^kK,-j^kK),\qquad x\in\{\pm j^m:0\le m<5\}.
$$
Invert the first transport once to specify the starting field. For $k=1$ the displayed field itself is the starting field. We count the starting field at time 0 and each post-tick field at time $t$. Both initial bits work. There is no intervention during evolution. For every input the accounts are the same, with $Q_m=Q_r=0$ and $Q=30$.

At the first site map only $X$ is active, by branch 1. The material half-differences become $Jx,K$. In the second transport the two material rails are admitted precisely when $x=\pm1$, since $J\equiv K\bmod 2O$ is a unit and the five phases are distinct modulo 2. In the admitted case the new material half-difference at $Y$ is
$$
d_Y=\frac{KJx+JK}{2}=\frac{L(x+1)}2 .
$$
For the other eight inputs it remains $K$. The two radiation half-differences just after the first site map are $1,j^kK$. The vertical CLK comparison is blocked since $j^kK$ is a sum of two distinct phases modulo 2 and cannot be 1 there. Horizontal CORR meets zero and remains in place. At the second site map $Y$ therefore has
$$
\begin{array}{c|c|c|c}
x & d_Y & f_Y & \text{branch at }Y\\ \hline
1 & L & j^kK & 2\\
-1 & 0 & j^kK & 0\\
\pm j^m,\ m=1,2,3,4 & K & j^kK & 0 .
\end{array}
$$
The selected branch transfers the gain into the radiation words. Its CLK output is $j^kL$, while its material half-difference returns to $K$. The other nine inputs leave CLK at $j^kK$. This is a one-versus-nine test. It does not decode all ten inputs separately. The two initial signs have identical individual Hermitian word norms. The change in the branch decision is made by H3 itself.

The appearance of $L$ can also be derived without proposing that number. Require exact cancellation for the negative input, a nonzero hit for the positive input, and minimize the scalar account in the specified two-contact geometry. The [cost proof](COST.md) forces the material signal $L$ up to a signed phase. A different control preparation attains 29 with nonzero total radiation sum.

## 3. An actual forward return

Consider first $k=1$ and $x=1$. At each integer cut ask whether the *next* vertical transport of the material pair is admitted. Both material rails agree on this test. Number the cuts from 0. The complete field except for the bit returns after nine ticks. The bit requires eighteen. The admitted cuts in one word period are
$$
1,\ 3,\ 5,\ 7,\ 8 .
$$
At those five cuts the material words on rail zero at $X,Y$ are
$$
(1+\rho^i,1-\rho^i),\qquad i=1,2,3,4,0,
$$
respectively. Rail two is their negative. The radiation half-differences are always $1,jK$ there and both radiation centers vanish. Every word on the other column is zero. These assertions follow by the finite substitution in [check.py](check.py). The script retains the matching bit and checks both inverse and full return.

Write $P$ for the next visit to this section. The phase on it is the ratio $d/s=\rho^i$. The waiting times are $2,2,2,1,2$ ticks, including wraparound. The ordinary forward law gives $P:i\mapsto i+1$. Independently, the sign comparison from section 1 gives
$$
B_*:i\mapsto-i,\qquad A:i\mapsto-i-2,\qquad R:i\mapsto i+2 .
$$
Indeed $S$ interchanges center and difference and $C^{-1}SC$ sends $(s,d)$ to $(\rho d,\rho^{-1}s)$. Thus **$P^2$ and $R$ agree on the phase**. They also agree on the fields upon dropping the bit and identifying common signed fifth-root rotations of the entire material sector. These identifications commute with the dynamics on this torus. The bit reverses the order of a two-site pair without changing either addressed output. The full fields including the bit are not identified in the return checks.

With $m=i+3\bmod 5$ the involutions become $m\mapsto-m-1$ and $m\mapsto-m+1$. Starting at $m=0$, the empty word, the two single operations and the two opposite orders give five different states. An observer demanding those five distinctions needs at least five states. The forward return implements the product on this projection. It does not supply either involution separately on command.

## 4. Which clock can forget the input sign?

For the same setup compare the two starts $x=1,-1$. Identify only a common signed fifth-root phase of both material rails everywhere and omit the bit as above. Each row below is checked for both bits and both signs of the **radiation reference** $j^kK$. In a row $n$ is the word period and also the number of different projected cuts. At time $a$ the negative run is the positive start multiplied in the material sector by $-\rho$. Equivariance propagates that alignment to all later cuts.

| $k$ | $n$ | full period | $a$ | admitted cuts in positive run | $\gcd(n,a)$ |
|---:|---:|---:|---:|:---|---:|
| 0 | 17 | 34 | 7 | 1,3,5,11,12 | 1 |
| 1 | 9 | 18 | 3 | 1,3,5,7,8 | 3 |
| 2 | 17 | 34 | 3 | 1,7,13,15,16 | 1 |
| 3 | 9 | 18 | 3 | 1,3,5,7,8 | 3 |
| 4 | 9 | 18 | 3 | 1,3,5,7,8 | 3 |

The five admitted phases and their order in section 3 hold in every row. The time gaps can change. The second transport still selects exactly the same positive phase in every row.

Suppose that a new label advances deterministically once per ordinary tick and the two prepared signs must give it the same starting value. On the projected cycle it must identify indices separated by $a$, hence all translates of this pair. The finest possible such label is time modulo $\gcd(n,a)$. The converse is given by the cyclic label itself. Thus the three-state factor in the middle of this calculation follows from a **specified identification of the two starts**. It does not require a general demand for compression.

Forgetting the relative sign at *every* cut is a stronger request. For $k=1$ the sign at cut 3 also maps to cut 5 up to the common phase. This imposes a difference of two on a nine-cycle and collapses every time label. Keeping all future hit decisions would instead separate the two starts at tick 2. The three-state label cannot do that job.

## 5. A conditional arithmetic test and an obstruction

Use the nine-cycle case. On an additive quotient of $O$, impose the extra rule that one step of the three-state clock acts on a mark starting at 1 by multiplication by the gain $L$. This requires and suffices for $L^3=1$. Multiplication by $L^3-1$ in the integral basis has absolute determinant 271. The index is prime, so the unique nonzero unital quotient with this relation is $\mathbb F_{271}$. Evaluation gives $j=10$, $J=101$, $K=172$, $L=28$ with orders $270,270,3$. Reversing the subtraction changes the index to 31. The script derives the indices, then finds the root and orders.

There is an immediate obstruction to interpreting this as a same-state update. Let $M$ take values in any additive group on the projected nine-cycle and obey the initial-sign identification and deterministic time descent above. Write its three possible values $m_0,m_1,m_2$ by time modulo three. Try the literal rule
$$
M(Fx)=M(x)-M(Rx)
$$
even just on the five admitted cuts. On these cuts $R$ sends $7\to1$, $1\to5$, $3\to7$. The equations give $m_2=m_1-m_1=0$, then $m_2=m_1-m_2$ and $m_1=m_0-m_1$. Hence all values vanish. The native gain, the three-state projection and the five-state forward return coexist. Identifying their operations requires more than this coincidence.

## 6. Reproduction and scope

Run `python3 -B check.py` here. To compare every evaluated pair and collision against the public v121 implementation, use this command at the repository root.

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/check.py --canon reproduce/h3-referenced-record/verify.py
~~~

Only Python 3.10+ and the standard library are required. The two evaluations share the same H3 law. Agreement is a cross-check, not a blind review. The examples were found before writing this note. No formal probe, physical dictionary, autonomous numerical counter, selection of a universal modulus or change to the ledger is claimed.
