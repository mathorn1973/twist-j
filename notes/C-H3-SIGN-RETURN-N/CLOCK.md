# The two return phases inside a fifty-tick orbit

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378)**

[Launch family](RECEIVER.md) · [First nonzero return](RETURN.md) · [Complete field check](clock.py)

A complete period can be read using two successive comparisons of difference with sum. The first comparison is between the source and its initial partner. The second compares that pair with the remaining radiation. **The slower digit advances exactly on the step after the receiving site clears.** An observer restricted to the two original sites can replace knowledge of the initial radiation by observing one actual change of their joint sum.

## 1. A factor of the unaltered dynamics

Keep the assumptions in [the minimum-cost experiment](RECEIVER.md). Write $R=4\beta$ for the conserved sum of all radiation words. At a complete cut let X and Y denote the two original sites. Put
$$
x=\mathrm{CLK}_X+\mathrm{CORR}_X,\qquad
y=\mathrm{CLK}_Y+\mathrm{CORR}_Y,\qquad A=x+y .
$$
These are site sums. In [the first-return test](RETURN.md) the two words used for the fast phase were CLK alone. Both readings give the same fast phase on these orbits.

For $t=10a+i\bmod50$ with $0\le a<5$, $0\le i<10$, put $k=\lceil i/2\rceil\bmod5$ and let $b=1$ when the **next** matching is the initial one. Then
$$
\begin{aligned}
x-y&=\rho^k A,\\
A-(R-A)&=\rho^a R.
\end{aligned}
$$
Both denominators A and R are nonzero. All fifty triples $(a,k,b)$ occur once per period. They satisfy
$$
(a,k,b)\longmapsto
\big(a+(1-b)[k=0],\ k+b,\ 1-b\big)
$$
with the first two entries taken modulo five. In particular
$$
t=10a+\big((2k+b-1)\bmod10\big)\pmod{50}.
$$
The pairing bit belongs to the H3 state. Its interpretation here uses the location of the original edge. Y is completely blank exactly when $k=0$. On the first such cut $i=9$ the inner comparison has returned, and the next transport changes A. On the second, $i=0$, the next transport restarts the inner cycle. The two blank cuts carry different roles.

## 2. Derivation from C and B

Suppress the common material phase $\alpha$ and radiation phase $\beta$. Let
$$
v_a=1+\rho^a,\quad u_a=1-\rho^a,\quad c=1+G,\quad e=1-G,\quad G=J\text{ or }I.
$$
Represent $(d,-d,f,g)$ by $[d,f,g]$. Let Z be the vertical neighbor of X opposite Y, and H its horizontal partner on the other matching. In every block of ten cuts the outer sites are fixed at
$$
Z=[u_a,c u_a,0],\qquad H=[0,0,e u_a].
$$
Use $D(w)=[Gw,2w,0]$ and $E(w)=[w,cw,ew]$. The whole remaining field is

| Within block | X | Y |
|---|---|---|
| $i=0$ | $D(v_a)$ | blank |
| $1\le i\le8$, $a=0$, i odd | $E(v_k)$ | $E(u_k)$ |
| $1\le i\le8$, $a=0$, i even | $D(v_k)$ | $D(u_k)$ |
| $1\le i\le8$, $a\ne0$ | $[Gv_a,v_a v_k,0]$ | $[0,v_a u_k,0]$ |
| $i=9$ | $E(v_a)$ | blank |

Everything else vanishes. The table starts at the prescribed launch. To verify it, use these facts.

* On an admitted C edge, $(v_j,u_j)$ goes to $(v_{j+1},u_{j+1})$, also with any common factor. B interchanges $D(w)$ and $E(w)$ for nonzero w by its two norm tests.
* For $1\le j\le4$, both $v_j$ and $u_j$ are nonzero modulo two. The quotient modulo two is a field, since the order of 2 modulo 5 is four. The words $G,c,e$ are also nonzero there. On the first block the first eight entries follow by applying C on the initial edge, B, then a blocked transport on the other matching and the inverse B.
* In a later block the material entry at X is odd against the empty Y material rail. The two CLK words alone make the inner turns. Between turns they meet zeros or, at X, an odd CLK at Z. In the latter case the two odd words need not block one another. **The X to Z edge must be checked separately**, as below. The local B at Y lacks matter and at X the radiation difference is odd.
* At $i=9$ the inner turn sends CLK back to X. B there produces $E(v_a)$ and Y is empty. On the next matching the material and CLK contacts X to Z and the CORR contact X to H all see the same $(v_a,u_a)$, with factors $1,c,e$. They advance a together. The inverse B at X restores $D(v_{a+1})$. For nonzero $u_{a+1}$ the radiation difference at Z is odd. H has only CORR. Neither fires.

### The intermediate matching

For $a,k\in\{1,2,3,4\}$ the odd material words at X and Z have difference $Gv_a-u_a\equiv(G-1)u_a\ne0\bmod2$. For CLK the test is
$$
v_a v_k-c u_a\equiv u_a(v_k-c)\pmod2.
$$
Here $v_k-c=\rho^k-G$. Equality modulo two would put the image of G in the order-five phase group. But $G=1+\rho$ or its inverse has order 15 there. Indeed $J=j(j+j^{-1})$ and the second factor has order three by $s^2+s+1=0\bmod2$. Hence the CLK contact is blocked too. CORR at X is zero against the odd CORR at H. The other partners see zeros or a single nonzero odd word. When width is two the horizontal partner is repeated, and the same check applies. This proves the table for either initial matching.

Summing the radiation entries gives, with phases restored,
$$
x=\beta v_a v_k,\quad y=\beta v_a u_k,\quad A=2\beta v_a,\quad R-A=2\beta u_a .
$$
Both displayed phase identities follow. The update, complete period and location of the carry follow without fitting a period to the observed sequence. No other full-state return can occur earlier since the state fixes the three digits.

## 3. What the pair needs to retain

Write $w=w_0+w_1\pi\bmod\pi^2$, $\pi=1-j$, as in [the digit calculation](RETURN.md). Then $A_0=R_0\ne0$, $x_0\ne0$ and
$$
k=\frac{y_1}{x_0},\qquad
a=\frac{R_1}{R_0}-\frac{A_1}{A_0}\pmod5 .
$$
Remembering just $R_1/R_0$ from launch suffices with the two current sums and the matching. This is a five-valued reference. It ignores a common sign.

For a lower bound, suppose the observer can keep an arbitrary fixed function of the launch total R, with the current $x,y,b$ free. Compare two inputs with phases $\beta$ and $\beta\rho^a$, at outer digits a and $5-a$, with the same inner cut. They give the **same** $x,y,b$ because $\rho^a v_{5-a}=v_a$. The outer digits differ for every nonzero a. Thus within each sign the five possible phases pairwise require different marks. The lower bound is attained by the digit above. Reading R directly instead requires access to the remaining radiation.

## 4. Acquiring the reference without a supplied launch label

Let $A'$ be the first changed sum after observing A. The table gives
$$
A'-\rho A=2\beta(1-\rho).
$$
The factor on the right is nonzero. Thus the first change determines $\beta$ uniquely, and hence both phases. No new participant has been added to the observations. H3 still uses the other sites to perform the carry.

In an ordered record with unknown start and no pairing bit, eleven consecutive observations of $(x,y)$ always suffice. They include a change of A, and two successive fast phases give the matching by whether they advance or repeat. Ten do not suffice. The ten cuts 10 through 19 at $\beta=1$ agree in both sums with cuts 40 through 49 at $\beta=\rho$. They have different outer digits. This ambiguity survives provision of the bit.

The calculation gives the first sufficient length for each unknown start. Here sufficiency means predicting all later pairs of site sums without further input. With no matching bit given, for $t=10a+i$ it is
$$
L(t)=\begin{cases}2&a=0,\\11-i&a\ne0.\end{cases}
$$
Indeed $q(A)=32$ exactly at $a=0$, in which case $A=R$. Two neighboring samples fix the matching and one never does. At nonzero a the alternative with $\beta\rho^a$ above survives up to the first change in A. The next altered sums must differ since the reconstruction formula would otherwise give equal launch phases. Thus the change is the first sufficient observation in precisely this case. The 500 possibilities for time and radiation orientation yield 140 starts requiring two samples and 40 for each length from three through eleven. The two gains G remain indistinguishable from these sums, even with their entire history.

Two observations spaced eleven ticks apart also suffice. The change in k is five or six steps, which gives the starting parity. The starting inner cut then fixes the number $d=1$ or 2 of outer advances. Replace $\rho$ by $\rho^d$ in the last identity. A gap of ten can miss parity, as at starts 1 and 2. With the bit given, a gap of ten suffices. These statements concern the phase and the radiation orientation. The two sums alone suppress G and the material orientation throughout.

## 5. What an untimed return forgets

On the normalized J orbit compare cuts 8 and 18. Both have $k=4$ and the same matching. At cut 8 the answer is branch 1 with $\delta=(-1,0,1,0)$ in the power basis. Cut 18 is idle. In both cases the next nonzero change is at cut 51. The entire future list of nonzero changes agrees if the wait is discarded. The waits 43 and 33 even agree modulo five. The outer digits 0 and 1 distinguish the two cuts immediately.

This is an internal cyclic clock on a particular invariant family. The counter describes distinguishable phases of a repeated history. It has no distinguished first cycle and yields no unbounded increasing time or observer ontology.

## Replay

Run `python3 -B clock.py` here. The exhaustive form at the repository root compares every step with the v121 pair and collision functions.

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/clock.py --all --canon reproduce/h3-referenced-record/verify.py
~~~
