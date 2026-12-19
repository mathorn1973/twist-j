# Does the direction test select the accumulated centre?

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · [exact check](arrows.py) · prior exposure to the target**

[The orbit](ORBIT41.md) · [The receiver](REFERENCE.md) · [The earlier two-clock protocol](SELECTION.md) · [Changing the scale](CENTRES.md)

**No.** The two ends of a ten-row record already decide its direction. No sum is required. A minimum joint code for the two receiver signs even supports this test with unknown initial signed phases while making **nine** copies of the contrast equivalent to its successor.

The following conditional minimum gives the ten-count comparison up to reversal. We chose the additional requirements with the target in view. They supply no independent physical selection rule. Look for the first agreement of two adjacent sums of unequal duration. Require a consistent order of the lengths, a second pair of endpoint values witnessing it, and the ability to read direction from the endpoints at that lag wherever sampling starts. Minimizing the size of the arithmetic image gives the split and the count. These criteria were explored with the earlier numbers known. This is a conditional result, without a claim that the update law chooses those criteria.

## 1. Two readings of a single history

Use the [minimum full local return](ONE-RUN.md) with launch $(1,-1,4,0)$ at X. Its row sequence is

$$
(A_1B_1)^5(A_2B_2)^5(A_3B_3)^5(A_4B_4)^5T
$$

with nine distinct rows. Let $O=\mathbb Z[j]$, $\rho=j^2$, $J=1+\rho$. The radiation centre $(w+c)/2$ of $w=\mathrm{CLK}$ and $c=\mathrm{CORR}$ takes five different values with unweighted mean one. Subtract one to obtain the contrast $u_t$. Its values are $\rho,\rho^2,\rho^3,\rho^4,1$, held for $10,10,10,10,1$ samples respectively. The orbit calculation gives the hold from five exterior rotations and the local alternating pair. The singleton T stays in every test.

The launch is fixed and the initial position hidden. Direction asks whether a record is forward or reversed according to the given law. A record of length $L$ has lag $L-1$ between its endpoints. For just two observations at lag $d$, write $W_d$ for the set of ordered endpoint pairs over all starts. They decide direction exactly when $W_d$ is disjoint from its transpose.

| Observation | First length locating a forward record | First length deciding direction | All successful endpoint lags modulo 41 |
|---|---:|---:|---|
| Local row | 9 | 10 | 9 through 32 |
| Centre alone | 10 | 11 | 10, 11, 30, 31 |

For the first row, nine alternating observations can form a palindrome. At lag nine the endpoints cross zero, one or two changes of centre at 4, 29 and 8 starts respectively. If the centre changes, the ratio of final to initial contrast is $\rho$ or $\rho^2$ forward, $\rho^4$ or $\rho^3$ backward. If it stays the same the interval is exactly one block. The ordered pair is $(A_k,B_k)$ forward and $(B_k,A_k)$ backward. The eight interior rows may be discarded for this question.

For the centre alone the aligned record of length ten is constant. At lag ten there are 32 starts crossing one change and nine crossing two. This proves both sharp direction thresholds. Comparing the 41 possible cyclic positions gives the listed lag sets and the position thresholds. The longest repeated records have lengths eight and nine respectively.

## 2. Decoding a sum and identifying it with the next input

Keep the [arithmetic continuations](REFERENCE.md). A total code admits translations by arbitrary words and common multiplication by $J$. After naming the zero label, equality of labels is equality modulo an additive subgroup. Stability under $J$ implies stability under $j=(J-1)^3$. On the common input $(x,x)$ denote the label by $C(x)$ and the finite image by $M=C(O)$. Equivalently one can require translations and the actual rotation $\rho$ on all words, since $j=\rho^3$.

Suppose we want to recover $C(\rho x)$ from $C(mx)$ for every $x\in O$. Equal inputs must give equal outputs. Since $\rho$ acts invertibly, this is equivalent to injectivity of multiplication by $m$ on $M$, or $\gcd(m,|M|)=1$. The unique conversion is $D=\rho m^{-1}$ on $M$. The [block comparison](ORBIT41.md) asks in addition for $D$ to be the identity. Arithmetic continuations here do not assert that every H3 update descends to one label.

### A single rail

Evaluate just CLK at $j=9$ modulo 11. The four ordered label pairs are $(6,10),(3,1),(5,9),(7,8)$ and the singleton has label 4. This renames the entire row sequence injectively. Every observation based on temporal order and equality is preserved. On common inputs $\rho=4$ whereas $m=10$.

### A minimum code on the larger family as well

Take
$$
 P(w,c)=2w(-3)+c(-3)\pmod{61}.
$$

Here $\Phi_5(-3)=61$, $\rho=9$, $J=10$, $I=J^{-1}=-6$. The four ordered pairs at X are $(31,40),(29,23),(35,53),(17,18)$ and the singleton gives 8. Even an unknown common signed fifth root multiplying the radiation launch leaves the two-end direction test possible. For the lag-nine labels $x,y$ use this table.

| $x^{10}$ | Allowed forward $y/x$ modulo 61 |
|---:|---|
| 14 | 4, 5, 9, 19, 46 |
| 48 | 9, 14, 48 |
| 60 | 36, 42 |

All possible phase factors lie in the group of order ten. The table follows by shifting the displayed row sequence by nine. It accepts every forward pair and no reversed pair, even when the two histories have independent hidden phases. The material phase is unused.

On the [sixty reached receiver inputs](REFERENCE.md), $P=(3+g)v$ with $g=1,J,I$ and $v$ a signed fifth root times $K$ or $KJ$, where $K=1-\rho$. The six multipliers $K(3+g)\{1,J\}$ have tenth powers $14,13,48,1,60,47$ in that order. Their six cosets cover all sixty nonzero values. This recovers both signs. The receiver lower bound of 61 is therefore still attained when the code must also read direction from the two ends in the smaller experiment. The decoder knows which experiment it is reading. Among all fourteen lossless receiver directions at this index, exactly two pass this hidden-phase endpoint test. In normalized form $w(r)+b c(r)$ they have $(r,b)=(20,27),(58,31)$.

For common inputs $C(x)=3x(-3)$, hence on every block

$$
 C(u')=C(9u)\ne C(10u),\qquad C(10u)=C(u)+C(u').
$$

Indeed $D(z)=7z$ converts the sum to the successor since $7\cdot10=9\bmod61$. This is a counterexample even with continued access to the arithmetic.

## 3. Let the first agreement set the lag

Use the cyclic contrast record above. Over all starts $t$ and all positive unequal $a,b$ ask when

$$
 C\left(\sum_{i=0}^{a-1}u_{t+i}\right)
 =
 C\left(\sum_{i=a}^{a+b-1}u_{t+i}\right).
$$

Each observation contributes once. Compare adjacent segments, with neither side required to be a single input. The first agreement minimizes $L=a+b$ across the entire orbit. It need not be the first event after a device is switched on. A minimum exists in every finite image. Some positive multiple of the full cycle has zero sum and can be compared to twice that many cycles.

Test the following three conditions on this first length.

1. **Order.** All shortest agreements have their longer part on the same side. Either side is allowed.
2. **Repetition.** At least two different ordered pairs of endpoint labels witness a shortest agreement. Seeing the same pair on the next lap is insufficient.
3. **Direction after discarding the interior.** At the resulting lag $d=L-1$ the two endpoint labels alone decide playback direction for **every** start, including starts with no agreement.

Minimize $|C(O)|$. This counts arithmetic labels, excluding working space for the search. We do not specify a lag, a split, an origin, a block boundary, a finite field, an order of return, or a target size. Summing each occurrence, choosing the first unequal agreement and requiring the three conditions are additional modelling choices.

### Result

The minimum is **271**, with two kernels. Positions are one-based from the first $A_1$.

| $j$ | $\rho$ | First lag | Split | All first starts |
|---:|---:|---:|---:|---|
| 187 | 10 | 10 | 10 then 1 | 1, 11, 21, 31 |
| 100 | 244 | 10 | 1 then 10 | 10, 20, 30, 41 |

Thus the first choice gives exactly $C(10u_k)=C(u_{k+1})$ at the four active blocks. The second has $\rho=10^{-1}$ and reads one input against the entire following block. It includes the singleton as the earlier input at position 41. The two roots are inverses. Choosing the longer segment to be earlier selects the first convention. The direction of time is not assigned by an unmarked equality.

The first kernel also admits the common code $w(187)+100c(187)$ of [the receiver calculation](REFERENCE.md). It multiplies the common input by 101, preserving every agreement. It recovers all sixty inputs and passes the hidden-phase endpoint test at lag nine. No receiver signs were used in searching the centre kernels.

### Why the enumeration closes

Every permitted kernel on O is an ideal, and every finite-index ideal implements such a code. In the basis $1,j,j^2,j^3$, multiplication by $j$ sends $(a,b,c,d)$ to $(-d,a-d,b-d,c-d)$. Enumerate the full-rank subgroups in triangular Hermite form. Row $v_i$ has last nonzero entry $d_i>0$ in column $i$. Its earlier entries are reduced into $[0,d_k)$ in each column $k<i$. The index is $\prod_i d_i$. This representation follows by taking the smallest positive final coordinate in each successive coordinate subspace, then reducing by the earlier rows.

To extend a prefix by row $i>0$, the last coefficient of $jv_{i-1}$ forces $d_i\mid d_{i-1}$. Write $q=d_{i-1}/d_i$. The lower coordinates $x$ of the new row must solve

$$
 qx\equiv (jv_{i-1})_{<i}\pmod{\langle v_0,\ldots,v_{i-1}\rangle}.
$$

The verifier solves every such congruence from the last coordinate down, trying all $\gcd(q,d_k)$ residues when solvable and subtracting the corresponding multiple of row $k$. Finally $jv_3$ must reduce to zero. These tests are necessary and sufficient for stability because they cover all four generating rows.

The search starts at index two and finishes the first successful index. For every lattice it increases total length from three, checks all 41 starts and all unequal cuts, and keeps every witness at the first successful length. The cumulative census contains 89 lattices and 632 witnesses. A lattice is counted once up to renaming the output. The unit-index code cannot distinguish either order.

| First lag | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kernels | 4 | 3 | 13 | 5 | 17 | 6 | 13 | 4 | 6 | 4 | 6 | 4 | 4 |

Multiplication by $\rho$ cycles the five contrasts, so they either coincide or all remain distinct. A constant reading fails the direction test. Among the lags reached here only 10 and 11 allow the endpoints to decide direction. At lag 11 all four kernels give both orders. At lag 10 two kernels of index 121 and two of index 251 give just one start each. The two remaining kernels are the pair above.

## 4. Controls

Change only the indicated requirement. These are minima for centre labels alone.

| Change | Minimum image | First lag |
|---|---:|---|
| None | 271 | 10 |
| No direction check on the endpoints | 31 | 2 or 4 |
| Either order can occur among the shortest agreements | 80 | 11 |
| One pair of endpoints suffices as a witness | 121 | 10 |
| Use full local rows for the endpoint direction check | 121 | 9 |
| Allow all intervening centre labels in the direction check | 131 | 12 |

At $j=3\bmod121$ the first agreements are 9 then 1 at positions 2, 12, 22 and 32. The full row endpoints at that lag can read the direction everywhere. The centre endpoints fail on the four aligned blocks. Keeping the uncentred values $1+u$ in the two winning kernels also changes the result. Each then has just one first start at lag 13. The contrast and the permission to discard the interior both matter.

Why does the smaller factor 41 of $\Phi_5(10)$ fail? With $\rho=10\bmod41$, normalize two consecutive full contrasts to $1,10$. Already $1+5\cdot10=10$ and $1=2\cdot1+4\cdot10$ modulo 41. These are agreements of lengths 6 then 1 and 1 then 6 at different positions across the same boundary. Both precede the desired comparison.

This isolates the open assumption. The temporal test supplies a scale. The arithmetic test asks for a repeatable first agreement whose direction survives forgetting the interior. No part of the H3 update obliges a local observer to ask that second question.

## Replay

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/arrows.py --canon reproduce/h3-referenced-record/verify.py
~~~

The program reconstructs the field, checks the transport and collision operations against the H3 reference, checks the receiver over 400 starts, and searches the index in increasing order. Expected values are checked after the minimization. This exploratory calculation makes no change to the public law.
