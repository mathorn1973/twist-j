# Two past signs at one site of one run

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · [exact enumeration](one_run.py)**

[The two-site example](LOCAL.md) · [Earlier cost bounds](MINIMUM.md) · [Timing the returns](ORBIT41.md) · [How much arithmetic memory?](REFERENCE.md)

A single H3 run can display two different earlier balanced signs at the **same** site with the **same complete present material pair**. The least scalar account is **20**. Require that each visit also restores its own entire previous local row on the very next tick. The minimum becomes **36**. At that minimum the site has a word period of **41** and the board with its matching bit returns in 82 ticks. Neither length was an input to the search.

## 1. The two tests

Use a single occupied site X on any even torus, both axis sizes at least two. Launch at either matching, run the unmodified H3 law indefinitely and read X after each B, including inactive ticks. A local row $R_t$ has words $(r0,r2,CLK,CORR)$ and material pair $M_t=(r0,r2)$. Define $d=(r0-r2)/2$ and use its first residue modulo $\pi=1-j$ (two is invertible in that residue field). The [sign convention](LOCAL.md) is
$$
1,2,4,3\quad\leftrightarrow\quad 1,\mathrm i,-1,-\mathrm i.
$$
Write $z=q+\mathrm i r$ for this local sign. The scalar cost of a word is also written $q(w)$, with its argument shown.

* Find two visits $t,u$ with $M_t=M_u$ and real $z_t=z_u=\pm1$. Immediately before them require $z_{t-1}=-z_{u-1}=\pm\mathrm i$. Thus $S_t=r_{t-1}q_t$ and $S_u$ have opposite signs.
* For the stronger test require also $R_{t-1}=R_{t+1}$ and $R_{u-1}=R_{u+1}$. All four local words must return at each visit. We put no return condition on the surrounding board or on the transport inside the two steps.

The first condition is exactly opposite incoming active branches at a common real material pair. C preserves the residue of every rail. B1 and B2 multiply the material difference by 2 and 3 modulo five. The opposite pasts can therefore be identified without choosing the two visits in advance. A site other than X has zero first material residue forever in these launches.

## 2. An explicit nine-tick example

Set $j^5=1$ with $j\ne1$, $\rho=j^2$, $J=1+\rho$, $I=J^{-1}$ and
$$
w_k=1+\rho^k,\qquad b_k=1-\rho^k,\qquad
G_k=\begin{cases}J&k=1,4,\\ I&k=2,3.\end{cases}
$$
Then $\eta_k=w_k/G_k$ is a signed fifth root. Start from
$$
X=(1,-1,2,-2).
$$
For $k=1,2,3,4$ the two local rows at $2k-1,2k$ are
$$
(G_k,-G_k,\eta_k,-\eta_k),\qquad(1,-1,w_k,-w_k).
$$
The ninth tick restores the launch. The two radiation rails each exchange with a separate neighbour, sending out $b_k$ and $-b_k$. Before the opening B the differences are $1,w_k$. Resonance sends them to $G_k,\eta_k$. At the intervening C the outside words cannot move against blanks. Even on a length-two axis the difference $\eta_k-b_k$ is odd, since $b_k\equiv G_k\eta_k$ modulo two. B reverses the exchange. At the next contact C advances k. At $k=5$ the outside words vanish and the launch is off resonance. Either initial matching gives the same local sequence.

| Visit | Previous material sign | Present material sign | Next material sign | Previous to present S |
|---:|---|---|---|---:|
| 2 | $+\mathrm i$ | 1 | $-\mathrm i$ | +1 |
| 4 | $-\mathrm i$ | 1 | $-\mathrm i$ | −1 |
| 6 | $-\mathrm i$ | 1 | $+\mathrm i$ | −1 |
| 8 | $+\mathrm i$ | 1 | 1 | +1 |

Ticks 2 and 4 distinguish the pasts. Ticks 4 and 6 have the same two material snapshots and different next ones. The sign needed to recognize a past transition need not predict the next transition.

### A direct lower bound of 20

Let $h(x)=x\bar x$ and $T=h(J)$. At the two outputs the common d requires radiation differences f of values $h(f)=T^{\pm1}h(d)$. The cost of an active local row with centres $m,a$ is $2(q(m)+q(a)+q(d)+q(f))$. Since $T+T^{-1}=3$, the average contribution of the two differences over the two visits is $5q(d)$. Thus below 20 we need $q(d)=2$ or 3. Cost three gives a signed phase times J or I. The more expensive f then has cost seven, already requiring 20.

At cost two d is a signed phase. Each visit uses ten units for its two differences. All words away from X are multiples of $\pi$ and hence have costs divisible by five by the formula for q. Below 20 there is room for at most one such nonzero word. Its cost must be five and the parity of the total account decides whether it is present at both visits or at neither.

Without that word the two sector sums force identical centres. With it, the remaining budget puts each centre at cost at most two and the radiation centre has the same cost at both visits. So in either case the centres have identical h values across the visits. The change in the h account of the two radiation rails at X is therefore $\pm2(T-T^{-1})$. A single cost-five word can change h only by zero or $\pm(T-T^{-1})$. Indeed the cost-five shell consists of differences of two distinct fifth roots, with h values $2-(j+j^{-1})$ and $3+(j+j^{-1})$. This contradicts conservation of the total h account. The small shells can also be checked by [the bounded enumeration](cheap.py).

## 3. The least full local returns

On a vertical axis of length at least four take
$$
\boxed{X=(1,-1,4,0).}
$$
The other axis may have length two. For each $k=1,\ldots,4$ there are now five consecutive repetitions of
$$
A_k=(G_k,-G_k,w_k+\eta_k,w_k-\eta_k),\qquad
B_k=(1,-1,2w_k,0).
$$
Here $A_k,B_k$ denote rows, not collision tags. At ticks 2 and 12 we see $B_1,B_2$. The respective flanks are $A_1,A_1$ and $A_2,A_2$. Both flanks of each visit agree in every word. The stored bit is operational. The next local collision uses the radiation difference present at the middle row and restores the corresponding material pair. C leaves X alone in both steps of each of these triples.

**Where do five repetitions come from?** Let Y be the CLK neighbour on the side of the first matching. Let Z be the next site beyond Y. When X and Y exchange, the CLK inputs for a new block become $2w_k$ at X and $2b_k$ at Y. After the first local B the four words at X are odd, so they are blocked against blanks. The next matching couples Y and Z. After l of their own contacts their CLK values are
$$
Y=b_k(1+\rho^l),\qquad Z=b_k(1-\rho^l).
$$
For $1\le l\le4$ both are odd. Each intervening X to Y contact therefore finds an even CLK at X and an odd one at Y. All other transports involving these words are blocked. At length four Z also stays blocked against the opposite blank. Neither Y nor Z has material for an active B. At the fifth contact Y is back at $2b_k$, Z at zero. The next X to Y exchange advances k. After the fourth block it yields $4,0$ and there is no active B at X. Thus the complete local sequence is
$$
(A_1 B_1)^5(A_2 B_2)^5(A_3 B_3)^5(A_4 B_4)^5 R_0 .
$$
The launch row occurs only once per word period. The matching flips at each tick, so the entire marked board first returns after 82. The local order can be read [without access to the matching](ORBIT41.md).

If the four-unit input is on CORR instead, exchange the radiation rails and their axes of transport. Multiplying the material pair and the radiation pair by independent signed phases preserves every test. **These are all minimizing launches** for the stronger condition, subject to the long axis requirement. In particular one of them works on a $2\times4$ board.

## 4. Finite lower bound and exhaustion of the equality cases

The following reduction leaves only finite integer checks. No cap on observation time is used as evidence of failure. Each retained orbit closes exactly.

1. Each sector needs at least four units. A cheaper sector is empty or has one odd nonzero word against zeros. It cannot move or pass its own difference guard, so B cannot start anywhere. Up to total cost 36 every single word therefore costs at most 32.
2. A nonzero multiple of four costs at least 32. At equality the other sector contains two signed phases. Until the first B they cannot move, so the phases must agree modulo two. Equal phases have zero difference. Only opposite phases remain. If the multiple of four is on a length-two axis the intervening odd row blocks the even outside word for one tick, then the original pair meets immediately. There is one copy of each $A_k B_k$ and no full return of the required kind. With the large word in the material sector, the material centre $w_k$ up to a fixed phase distinguishes the four blocks, so identical real material pairs do not have opposite incoming branches. The verifier tests all four placements and both matchings.
3. For the remaining launches each nonzero even word has form $2u$ with u odd. Before any active B the word at X is $w_k u$ and the outside word is $b_k u$. The latter is odd whenever nonzero since $1-\rho^k$ is invertible modulo two for $1\le k\le4$. It stays at a nearest neighbour. On a length-two axis the indices at X are $1,2,3,4,0$ cyclically. On a longer axis they are $1,1,2,2,3,3,4,4,0$ cyclically. The next block may start in the other direction. An initially odd word stays at X. A noncentral site can receive only one radiation rail and that rail is odd whenever nonzero. Consequently the first active B can only be at X. Its input is among at most 45 joint indices.
4. List words by $\sum_{i=0}^3 x_i^2\le 2q(x)$ in the integral basis. Divide out independent signed phases of the two sectors using the first nonzero word in each. Omit pairs with equal first residues, which can never have a relevant active B at X, and two odd words with distinct residues modulo two, which cannot move or pass their guard before a first B. For each joint index join the surviving sector pairs using the two exact resonance tests. Take the union of these starts. Reflection of both axes handles the other matching since C is symmetric under interchange of the partners.
5. Follow the actual steps, now including B. As long as every occupied exterior word is odd, the only transports to consider are the contacts at X. The other matching finds a blank on the far side of each occupied arm. Only the corresponding single radiation rail can be present there, so exterior B is idle. Two slots per rail suffice to track both possible neighbours, or one slot on a length-two axis. The verifier checks this condition on **every output** of a contact. It includes triples crossing the period boundary in both tests.

| Horizontal, vertical sizes | Distinct starts after filtering | Steps in the nearest-neighbour check | Maximum completed period there | Cases requiring a wider board |
|---|---:|---:|---:|---:|
| 2, 2 | 170,290 | 846,820 | 34 | 0 |
| 2, at least 4 | 184,087 | 2,888,360 | 562 | 1 |
| at least 4, 2 | 184,087 | 2,097,024 | 210 | 1 |
| both at least 4 | 170,290 | 2,192,164 | 210 | 0 |

Only two cases escape the nearest-neighbour check. Both cost 36. In each, full replay at lengths four and six closes at 242 and fails the stronger test. At length six no site at distance three is ever occupied. A zero row after B was also zero before B by involutivity. Extending through the blank boundary therefore gives exactly the same calculation for all greater even lengths. The counts exclude the separately solved four-divisible launches in step 2. Exactly one representative in each row of the table meets the weaker test at cost at most 20. It is the launch of section 2 up to the two signed phases. None in this table meets the stronger test.

## Replay

Use Python 3.10 or later. From the repository root run

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/one_run.py --all --canon reproduce/h3-referenced-record/verify.py
~~~

The default shorter run covers the two families and the search through 20. The full check uses 8,312 possible sector pairs before the resonance join. Failure to close before a guard limit raises an error. The branch and transport operations are checked against the cited implementation on every distinct input used by the script. These are computer-assisted bounds within the stated preparation class.
