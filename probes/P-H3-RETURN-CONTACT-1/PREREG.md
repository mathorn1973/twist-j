# P-H3-RETURN-CONTACT-1

[Claim #2411](https://github.com/mathorn1973/twist-j/issues/2411) · L1 · public proof audit. NON-CANONICAL. The statements, the times and
the examples below were known before this pin. See section 4.

## 1. Equation and proposed results

Use the unchanged [integer H3 law and accounts](https://github.com/mathorn1973/twist-j/blob/canon-v124/canon/CANON.md?plain=1#L18578-L18613).
Write $O=\mathbb Z[j]$, $\rho=j^2$, $J=1+\rho$, $I=1/J$, $h(v)=v\bar v$, $T=h(J)$
and $q(v)=\mathrm{Tr}\,h(v)/2$. The torus is $2\times20$, a site is
(column, row). For $L\ge0$ put
$$
D_L=\frac{8\cdot4^L-5}{3}=1,9,41,169,\ldots,\qquad D_0=1,\quad D_L=5+4D_{L-1}.
$$
Then $D_L\equiv1$ modulo 20 for even $L$ and $D_L\equiv9$ for odd $L$.

### A. The free column

Occupy r0 only. Let $z=\pm\rho$, $u\in O\setminus2O$ and put
$(2^Luz^i,0)$ on rows $(2i,2i+1)$ of column 0, $0\le i<10$. Column 1 may carry
any r0 words. For either initial bit, column 0 first returns at $D_L$, with
reversed bit. This is also the first positive time with a zero at row 1. The
least period of the column including the bit is $2D_L$.

*Proof.* All radiation words vanish, so no B is active and the columns evolve
alone. The form $(az^i,bz^i)$ is preserved, since $z^{10}=1$. Under bit $p$ all
pairs of the column are admitted together, exactly when $a-z^{-p}b\in2O$, and
then $(a,b)$ is multiplied by
$$
E_p=\tfrac12\begin{pmatrix}1+\rho&(1-\rho)z^{-p}\\(1-\rho)z^p&1+\rho\end{pmatrix}.
$$
$E_p$ fixes $(1,z^p)$ and multiplies $(1,-z^p)$ by $\rho$. So $E_p^5=1$, and
$E_p^k$ arises by replacing $\rho$ by $\rho^k$ in the entries with $z$ fixed.
Two has order four modulo five, so $O/2O$ is a field with sixteen elements, and
$1+\rho^k$ is nonzero there for $1\le k\le4$. Modulo two, $2E_p^k$ has the line
of $(1,z^p)$ as image and as kernel. The two lines, $p=0,1$, are distinct, and
$(u,0)$ lies on neither.

Take a word of $m\ge1$ alternating nontrivial powers of $E_0,E_1$. By the
previous lines $2^m$ times its value on $(u,0)$ is, modulo two, a nonzero
vector on the line of the last factor, so both entries are nonzero there. No
nonempty word therefore fixes $(u,0)$ or gives a zero entry.

Start from $2^L(u,0)$. After a reduced word of length $m<L$ both matchings are
admitted. At $m=L\ge1$ only the matching of the last factor is, and at $L=0$
neither is. Let $D_l$ be the time in which a state with $l=L-m$ remaining levels,
entered with the matching other than its last factor, returns with reversed
bit. For $l=0$ the pair is refused and $D_0=1$. For $l\ge1$ five steps of that
matching occur, and after its powers $1,2,3,4$ the other matching starts an
excursion with $l-1$ levels, which returns with reversed bit after the odd time
$D_{l-1}$. The fifth step closes the power. Hence $D_l=5+4D_{l-1}$. Between the
ends the word is nonempty, which excludes an earlier return or zero. The same
holds from the other bit, so the period is $2D_L$. $\square$

The return time and the period are a special case of P-H3-DYADIC-RETURN-1,
part A. The first zero is not stated there.

### B. An autonomous contact

Start at bit zero. Let $e_y$ be the digits `0104410221` repeated twice, and put
$c_y=(-1)^y\rho^{e_y}$, $0\le y<20$. Prepare

- r0 in column 0: $(3\cdot2^Lz^i,0)$ on rows $(2i,2i+1)$;
- r2 in column 0: $c_y-1$;
- r0 in column 1: $\varepsilon c_y$ with one fixed sign $\varepsilon=\pm1$;
- (CLK, CORR) $=(2+\rho,-\rho)$ at $(0,1)$ only.

All other words are zero. The stock is $Q=180\cdot4^L+100$. **CORR at $(0,1)$ first
changes at tick $10D_L$.** There B1 is the only active branch and acts by
$$
(0,-2,2+\rho,-\rho)\longmapsto(\rho,-2-\rho,2,0).
$$

*Proof.* Before any B acts, $2+\rho$ and $-\rho$ are odd and face zeros, so they
stay. At every other site CLK $-$ CORR vanishes, which excludes B1 and B2. C
commutes with a common translation, so r2 is the free clock minus one. On r0
in column 0 all words stay multiples of three.

*The clock.* The words of a pair have opposite signs. Equal exponents give
centre zero and both advance by one. Unequal exponents are odd against each
other and are refused. Following the digits by this rule, twenty ticks restore
them, and the word at row 1 is $-1$ at cut 10 and at no other cut from 0 to 19.

*The filter.* After C the cell at $(0,1)$ is $(x,-1-w,2+\rho,-\rho)$ with
$x\in3O$, $w^5=1$. If B acts, then $d=(x+1+w)/2$ and $f=J$, so $h(d)=1$ or
$h(d)=T^2$. Modulo three $d\equiv-(1+w)$. In the basis $1,\rho^2+\rho^3$ the values
$h(1+w)$ are $(4,0),(1,-1),(2,1)$ for $w=1,\rho^{\pm1},\rho^{\pm2}$, while $1$ and $T^2$
are $(1,0)$ and $(2,-3)$. Only $w=1$ with $h(d)=1$ is possible, and then
$d\equiv1$ modulo three. If $d\ne1$, then $q(d-1)\ge9\cdot2=18$, because $q(v)\ge2$
for $v\ne0$. But $|d-1|\le2$ in both embeddings gives $q(d-1)\le8$. So $d=1$ and
$x=0$. Conversely $x=0,w=1$ gives the displayed B1.

*The time.* Hence the first active B is the first $t>0$ with $x=0$ and $w=1$. By
part A with $u=3$ the first condition means $D_L\mid t$. The second means
$t\equiv10$ modulo 20. As $D_L\equiv1$ or $9$, the least solution is $10D_L$.
Until then the evolution is free, by induction. $\square$

### C. Equal norms, another time

Take $\varepsilon=-1$ and replace $c_y$ by $\bar c_y$ in both occurrences, keeping
everything else. Every single initial word keeps its $h$, and every row keeps
its sums $Q_m,Q_r$ and its accounts $Q_h,Q$. **The first change of CORR at $(0,1)$ moves from
$10D_L$ to $11D_L$ for even $L$ and to $19D_L$ for odd $L$.**

*Proof.* $h(\bar c-1)=h(c-1)$, and a row contributes $(c_y-1)-c_y=-1$ from the
two clocks in either case. In the given digits every pair under bit zero has
unequal exponents, so the cuts 0 and 1 of the clock agree. Conjugation turns C
into its inverse on the same pair. So the conjugate clock at cut $t$ is the
conjugate of the original clock at cut $1-t$ modulo 20, and its word at row 1
is $-1$ exactly at $t\equiv11$. The filter in B is unchanged. The least $m$ with
$mD_L\equiv11$ modulo 20 is 11 for $D_L\equiv1$ and 19 for $D_L\equiv9$. $\square$

So neither the norms of all initial words nor the row accounts determine when
the first change occurs.

## 2. Code

`verify.py` uses only the Python standard library and integers.
Run from the root as `python3 probes/P-H3-RETURN-CONTACT-1/verify.py`.

## 3. Carrier and data

The statements concern every $L\ge0$ on the stated torus. The finite checks are:

- part A for all fifteen nonzero residues of $u$ and one large $u$ at $L\le2$, three
  residues at $L=3$, both signs of $z$ and both bits, over the full period;
- the full clock period for both digit sequences, and the residues modulo three;
- parts B and C on the complete torus for $L\le2$, both signs of $z$ and both
  signs $\varepsilon$, followed from the preparation to the first change;
- all initial norms and row accounts of the pairs in C;
- two controls outside the claim at $L=1$.

No external data enter.

## 4. Systematics and limits

The results were derived before the pin in private non-canonical work of the
same project. Two readers had
read the proofs, and separately written programs had already replayed the
statements. `verify.py` was assembled from one
of them. Its assembled gates have not been executed. Only its ring and tick
primitives were compared with the earlier program. This is an audit of a known
proof and no prediction.

The initial bit and the factor three matter. At $L=1$ the change occurs at tick
90. With the same digits and initial bit one it occurs at tick 9, and with
amplitude 2 in place of 6 at tick 1. Both are controls and not cases of B.

The formula for $D_L$ is not new. In Canon v124
RELATIVE-CONTACT-RHYTHM-CLASSIFICATION gives the least period
$2(4^{L+1}-1)/3-1=D_L$ for a three-slot class. New here are the first zero in
this column, the contact and the pair in C.

The all-$L$ statements rest on the proofs and not on the finite checks.

## 5. Frozen falsifiers

- A: an earlier return or an earlier zero at row 1, or another least period.
- B: a first change of CORR at $(0,1)$ at another tick, an earlier active B, or
  another local transition.
- C: unequal initial norms or row accounts, or another time of first change.

Any failed assertion rejects the corresponding conclusion. A code error or
incomplete execution supplies no positive evidence. All comparisons are exact.

## 6. Action layer

L1 only. Ticks count updates of the law. No duration, energy unit, apparatus,
probability, decoder selection or layer lift is inferred. Any Canon action
requires a separate reviewed fold.
