# Selecting two clocks from a local return

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · prior result exposure · [exact check](selection.py)**

[The least full return](ONE-RUN.md) · [Reading its period](ORBIT41.md) · [Two signs at the receiver](REFERENCE.md)

Can the two counts be chosen without prescribing either count, the power, the block, an alphabet size, a field or a numerical target? Here is a conditional selection result for the least-cost one-run experiment. Its main extra assumption is an equality between **accumulating within a block** and **passing to the next contrast**. The measured H3 words themselves do not satisfy that equality. We test it in two arithmetic readings and require each to lose only the information necessary for its own return.

## 1. Data from one unmodified orbit

Use the fixed launch $(1,-1,4,0)$ at X with CLK axis at least four. Write $O=\mathbb Z[j]$, $\rho=j^2$. The first four active blocks of the [41-cycle](ORBIT41.md) give two simultaneous words
$$
a_k=1-\rho^k,\qquad b_k=1+\rho^k,\qquad
u_k=(b_k-a_k)/2=\rho^k,\qquad k=1,2,3,4.
$$
Read $b_k$ as the radiation centre at X and $a_k$ as half the sum of the exterior CLK words at distances one and two on the same line. The quantities stay constant throughout a block, even though the two exterior words move. The singleton at the end has $(a_5,b_5,u_5)=(0,2,1)$. Every transition out of a full block satisfies $u_{k+1}=\rho u_k$.

The complete local rows in each block alternate $A_k,B_k$ five times. Clocks see only the **equality pattern** of consecutive local rows ending at the current tick. They receive no numerical word, axis label, external tick, phase or branch. Each clock uses its own fixed yes/no function, the same in all blocks. A yes selects this occurrence of $u_k$ for addition. We require a nonempty selection per active block and seek the shortest sufficient history. Block membership and the contrasts are part of the comparison protocol, not extra inputs to those functions.

## 2. What is to be selected?

Select one of the four measured pairs $(a_h,b_h)$ as the two factors. Select a single positive order n for both. For **each** factor x we ask for the finest nontrivial reading of O with the following properties.

* Equal labels remain equal under a common translation by any word.
* For every word z, its label after n multiplications by x is its initial label.

The kernel contains every $(1-x^n)z$, and conversely the quotient
$$
O/(1-x^n)O
$$
meets both requirements. It also supports multiplication by every word. Thus this is the unique finest partition. We do not assume that a repeated C physically multiplies a word by x. These are arithmetic continuations of a reading.

Finally require the accumulated contrast to be interchangeable with the next contrast in the corresponding quotient. If its clock counts m occurrences this is
$$
m u_k\equiv u_{k+1}\pmod{1-x^n}
\quad\Longleftrightarrow\quad
(1-x^n)\mid(m-\rho),
$$
because $u_k$ is a unit. For the clocks considered below each block gives the same m, including the block just before the singleton. The chosen factor is held fixed across the comparisons. Replacing it by the factor of the current block at every boundary would be a different test.

## 3. The unique shortest solution

**Three local snapshots are necessary and sufficient.** The only solution at that length uses the last active pair, order three, every tick for the exterior factor and precisely the local returns for the centre factor.

| Fixed factor | Tick selected by its clock | Count per block | Quotient size |
|---|---|---:|---:|
| $a_4=1-\rho^4$ | Always | 10 | 271 |
| $b_4=1+\rho^4$ | $R_t=R_{t-2}$ | 8 | 31 |

Uniqueness of the clocks concerns equality patterns actually reached. No rule is inferred on absent patterns.

### Which counts are available?

One row always gives the same equality pattern. Two successive rows always differ. At both lengths each nonempty clock must therefore count every tick. At length three exactly two patterns occur. For the first two ticks of a block all three rows are distinct, including across the singleton. On ticks 3 through 10 the outside rows of the triple coincide and the middle one differs. There are exactly three nonempty choices, of sizes 2, 8 and 10. This uses only past and present rows.

### Bounding all orders

The absolute norm of $m-\rho$ is $\Phi_5(m)=1+m+m^2+m^3+m^4$, at most $11\,111$ even if an arbitrary nonempty subset of the block were admissible. The four conjugate lengths of $a_h$ are $p,p,q,q$, with
$$
p^2=(5-\sqrt5)/2,\qquad q^2=(5+\sqrt5)/2.
$$
Consequently
$$
N(1-a_h^n)\ge ((p^n-1)(q^n-1))^2.
$$
Using $p>7/6,\ q>19/10$ already gives a lower bound above $11\,111$ at n equal to seven. It increases thereafter. This excludes every higher n without enumerating them.

Direct multiplication in the integral basis gives the complete remaining table, independently of h.

| n | $N(1-a_h^n)$ | $N(1-b_h^n)$ |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 31 | 11 |
| 3 | 271 | 31 |
| 4 | 1 271 | 55 |
| 5 | 3 751 | 121 |
| 6 | 8 401 | 341 |

Order one forgets everything. Norm divisibility against $\Phi_5(2)=31,\ \Phi_5(8)=4\,681,\ \Phi_5(10)=11\,111$ leaves only order three. In particular 11 divides none of these three numbers. The exterior clock now needs ten and the centre clock can have two or eight. Norm divisibility alone cannot decide which input fits.

### The actual marked roots

Each remaining quotient has prime order. Determine the value of $\rho$ by requiring the corresponding cubic expression to vanish at a primitive fifth root in that field. Equivalently divide the actual words in O. The results are

| h | $\rho$ for the exterior quotient | $\rho$ for the centre quotient |
|---:|---:|---:|
| 1 | 244 | 4 |
| 2 | 100 | 2 |
| 3 | 187 | 16 |
| 4 | 10 | 8 |

In each column the value must equal an available count. Only row four works simultaneously. In particular it is impossible to satisfy both equations by two always-count clocks. This completes the lower bound and the selection at length three.

In the original basis the two exact products are
$$
\begin{aligned}
(1-a_4^3)(3+j+3j^2+2j^3)&=10-\rho,\\
(1-b_4^3)(3+j-3j^2-2j^3)&=8-\rho.
\end{aligned}
$$
The complementary factors have norms 41 and 151 respectively. Equality of counts, equality of norms and equality of principal ideals are separate tests.

## 4. Connecting the clocks to the two signs

The [reference comparison](REFERENCE.md) at the initially empty receiver uses the same sixty simultaneous inputs in every row of the next table. Its centre and difference define S and $\Omega$. The relative harmony changes by $\Delta H=S\Omega$. Reduce a linear code on $(w,c)$ in each of the four prime factors of the two block discrepancies. The marked root is $j=m^3$. Each entry counts successful projective directions including the direction c.

| Count | Prime | j | S | $\Delta H$ | $\Omega$ | Exact input |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 31 | 16 | 1 | 0 | 0 | 0 |
| 8 | 151 | 59 | 90 | 80 | 74 | 72 |
| 10 | 41 | 16 | 1 | 2 | 0 | 0 |
| 10 | 271 | 187 | 205 | 195 | 188 | 186 |

The two **return quotients** are 31 and 271. If each is to answer one of S and $\Omega$ using a linear word code, there is only one assignment. The centre-factor quotient can read S via CORR alone. It cannot read the turn. The exterior-factor quotient can read both, for example by $w+\rho^2 c$. In the 31 quotient the twenty nonzero centre words multiplied by the two possible nontrivial gains have overlapping supports, even though CORR still decides S.

The two **block quotients** have sizes $31\cdot151$ and $41\cdot271$. If instead we minimize the arithmetic code with the comparison imposed on the centre alone, the eight-count version gives minimum 31 for S and 151 for each of the other three columns. The proof is the [centre-subgroup bound](REFERENCE.md) with 31 in place of 41. Below 151 the only possible nonzero centre image has size 31 and the remaining factor would have size at most four, too small for any nonzero O-module. In the ten-count version the minima are 41, 41, 271 and 271. Imposing both comparisons on a single common-centre code would kill the centre since the two block norms are coprime.

### One return to unity

Put $u=\rho^h$ and $g_\pm=u(1-(1\mp u)^3)$. These computed words generate the same two ideals as the cubic discrepancies. Their difference is even. One can apply the pair law with rotation u by repeating the same admitted pair operation h times, since the centre stays fixed and the difference rotates by $\rho$ at each application. Directly
$$
C_u(g_+,g_-)=(1,-1-6u^3).
$$
The mean is $-3u^3$ and the rotated half-difference is $3u^3+u^5$. This identity holds for every h here. It does not choose h. The calculation is on the two **derived** words. It does not assert their appearance as two raw words at initially empty sites of the orbit.

## 5. Controls on the selection

* Give each clock the external position inside the block. Any count from one to ten becomes possible. The extra solutions $(n,h,m_a,m_b)$ are $(2,1,2,9)$, $(2,2,8,3)$ and $(2,3,4,4)$. If at least one count must be complete, even this larger set leaves just the selected tuple.
* Permit different orders. Block two already admits order two with eight ticks for the exterior factor and order three with two ticks for the centre factor.
* Permit additional forgetting. In block one take $\rho=8$ modulo 31 for the exterior factor and $\rho=2$ modulo 31 for the centre factor. The two factors $1-8$ and $1+2$ have exact order 30 in their respective fields. Both pass their count comparisons, but those quotients forget more than the order-30 relations require.
* Include the singleton in the full-block calibration. A nonempty selection there would require $\rho=1$, incompatible with either selected prime. The active boundary matters.

The observer class is deliberately narrow. It uses only equality of rows for the ticking rule, a common order, a single pair of factors, the finest return quotients and a substitution of the accumulated contrast for its successor. None of those choices is a logical consequence of a sign changing. The result gives an exact selection **within this protocol**. It supplies no probability rule and no universal law of time.

## Replay

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/selection.py --canon reproduce/h3-referenced-record/verify.py
~~~

The script reads the factors from the field, tests every occurring equality pattern through the first sufficient length, uses a rational tail bound, checks ideal membership by exact division, and tests all marked linear directions on the larger receiver.
