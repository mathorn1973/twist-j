# P-H3-DYADIC-RETURN-1

[Claim #2410](https://github.com/mathorn1973/twist-j/issues/2410) · L1 · public proof audit. NON-CANONICAL. The statements, the times and
the examples below were known before this pin. See section 4.

## 1. Equation and proposed results

Use the unchanged [integer H3 law and accounts](https://github.com/mathorn1973/twist-j/blob/canon-v124/canon/CANON.md?plain=1#L18574-L18612).
Write $O=\mathbb Z[j]$, $\rho=j^2$, $\varphi=-(j^2+j^3)$. The words r0, r2 are
the matter sector, CLK and CORR the radiation sector.

**Rings.** If one sector vanishes, no B is active, because both branches of B
need two nonzero half-gaps. C does not mix rails or lines and fixes zero
fields. The tick is then the product of independent rings: each column of r0,
r2 or CLK, and each row of CORR, evolves alone under C and the common bit. A
ring has even length $N=2m\ge2$ and words $x_i$, $i$ modulo $N$. Under bit $p$
the matched edges are $(i,i+1)$ with $i\equiv p$ modulo 2. For $N=2$ the two
matchings are $(0,1)$ and $(1,0)$.

Put
$$
t_K=\frac{8\cdot4^K-5}{3}\quad(K\ge0),\qquad
t_0=1,\quad t_K=4t_{K-1}+5,\qquad t_K=1,9,41,169,681,\ldots
$$

**Test.** Let $X\in O$, $z_i\in O$, $x_i=X+2^Kz_i$ and initial bit $p$. On the
$m$ matched edges put
$$
s_i=z_{2i+p}+z_{2i+p+1},\qquad (\Delta s)_i=s_i+s_{i+1},\qquad
g=\Delta^Ks,\qquad e_i=2i+p+K,
$$
with $i$ modulo $m$. The value $g_i$ belongs to the edge $(e_i,e_i+1)$. The
field **passes at** $i$ if $g_i\notin2O$ or if
$$
z_{e_i-r}=z_{e_i+1+r}\qquad(0\le r\le K).
$$

### A. Return theorem

If the field passes at every $i$, then after $t_K$ ticks all words are equal to
the initial ones and the bit is reversed. If moreover some $g_i\notin2O$, this
is the first positive time at which all words return. If the field also passes
at every $i$ for the opposite initial bit, with some $g_i\notin2O$ there too,
then the least period of the state including the bit is exactly $2t_K$.

*Proof.* C commutes with a common translation, so let $X=0$. Let $P$ be the
$\mathbb Q(j)$-linear map which replaces every half-difference $u$ of a pair
matched under $p$ by $\rho u$ and keeps the centres. On a field all of whose
matched differences are even, C is $P$. Also $P^5=1$. Use induction on $K$.

For $K=0$ a matched edge has $z_e+z_{e+1}=g_i$. If $g_i\notin2O$, C refuses. If
not, the test gives $z_e=z_{e+1}$ and C changes nothing. So the words return at
$t_0=1$.

Let $K\ge1$. For $a=1,2,3,4$ put $v^{(a)}=2P^az$. On a matched pair with values
$x,y$ its two values are
$$
(x+y)\pm\rho^a(x-y)\equiv(1+\rho^a)(x+y)\pmod{2O}. \tag{1}
$$
The first tick gives $2^Kz\mapsto P(2^Kz)=2^{K-1}v^{(1)}$, with bit $1-p$.

*The test is inherited.* Let $s',g'$ belong to $v^{(a)}$, exponent $K-1$ and bit
$1-p$. By (1), and since signs do not matter modulo two, the sum of
$v^{(a)}$ on the edge $(2i+p+1,2i+p+2)$ is
$(1+\rho^a)(s_i+s_{i+1})$. Therefore
$$
g'\equiv(1+\rho^a)\,\Delta^{K-1}\Delta s=(1+\rho^a)g\pmod{2O}, \tag{2}
$$
on the same edges $(e_i,e_i+1)$. Here $g'_i$ is indexed by that edge. In the
standard numbering for bit $1-p$ it is $g'_{i+p}$, a shift which commutes with
$\Delta$. Two has order four modulo five, so
$O/2O=\mathbb F_{16}$ is a field in which $\rho$ has order five. Hence
$1+\rho^a$ is a unit modulo two and $g'_i\notin2O$ exactly when
$g_i\notin2O$. If instead the mirror equalities hold at $e_i$ for
$0\le r\le K$, the reflection $n\mapsto2e_i+1-n$ sends matched pairs under
$p$ to matched pairs, and $P^a$ commutes with exchange of the two words of a
pair. The matched partner of a site at distance $r\le K-1$ from the centre
edge lies at distance at most $r+1\le K$. So $v^{(a)}$ satisfies the mirror
equalities for $0\le r\le K-1$.

*The schedule.* By the induction hypothesis $2^{K-1}v^{(a)}$ with bit $1-p$
returns after $t_{K-1}$ ticks. This number is odd, so the bit is $p$ again. The
matched differences of $2^{K-1}v^{(a)}=2^KP^az$ under $p$ are
$2^K\rho^a(x-y)$, hence even, and the next tick gives $2^KP^{a+1}z$. For $a\le3$
this is $2^{K-1}v^{(a+1)}$ with bit $1-p$. For $a=4$ it is $2^KP^5z=2^Kz$. The
total time is $5+4t_{K-1}=t_K$, which is odd.

*No earlier return.* Claim: if some $g_i\notin2O$, then at no time $0<t<t_K$
are all words divisible by $2^K$. For $K=0$ there is no such time. For
$K\ge1$, $g\not\equiv0$ forces $s\not\equiv0$, so by (1) no $v^{(a)}$ is
divisible by two and $2^{K-1}v^{(a)}$ is not divisible by $2^K$. The remaining
times lie strictly inside a run of $2^{K-1}v^{(a)}$, where by (2) and induction
the words are not even all divisible by $2^{K-1}$. The initial words are
divisible by $2^K$, so the claim excludes an earlier return.

*Period.* At time $t_K$ the state is the initial field with bit $1-p$. If the
test holds for that bit too, the next return of all words is at $2t_K$, with
bit $p$. $\square$

Suppose one sector vanishes, several rings satisfy the period statement with
exponents $K_1,K_2,\ldots$, and every other ring is constant. Then the
complete state has least period $2\,\mathrm{lcm}(t_{K_1},t_{K_2},\ldots)$.

### B. A period linear in the stock at fixed size

On the ring of six sites, for every $K\ge0$ and either bit, take
$$
2^K(-1,\ 0,\ \varphi,\ 0,\ 1-\varphi,\ 0).
$$
Its word sum is zero and $\sum z\bar z=4^{K+1}$, so its scalar stock is $Q=8\cdot4^K$. The least
period of the state including the bit is
$$
2t_K=\frac{2Q-10}{3}.
$$
Hence on any fixed torus containing a line of length six the periods of H3 are
unbounded, and the largest period among states of stock at most $Q$
grows at least linearly in $Q$.

*Proof.* Modulo two, $\varphi$ has order three, and the nonzero words are
$1,\varphi,\varphi^2$. For either bit $s$ is a cyclic shift of
$(1,\varphi,\varphi^2)$. Since $1+\varphi\equiv\varphi^2$,
$\Delta^Ks\equiv\varphi^{2K}s$, with no zero entry. Part A applies.
The values $z\bar z$ are $1,\ 1+\varphi,\ 2-\varphi$ with sum 4. $\square$

### C. Lone words

Let $w\notin2O$, $K=2^r-1$ and $N\ge2K+2$. A ring with the single nonzero word
$2^Kw$ first returns at $t_K$ and has least period $2t_K$ with the bit.

*Proof.* All binomial coefficients $\binom Kn$, $0\le n\le K$, are odd, and
$g_i\equiv\sum_n\binom Kn s_{i+n}$. The edges $i,\ldots,i+K$ are distinct
because $m\ge K+1$, and they cover exactly the window
$e_i-K,\ldots,e_i+K+1$. If the word lies in the window, $g_i\equiv w$. If not,
the window is zero and the mirror equalities hold. This works for both bits.
$\square$

The test cannot simply be dropped. For $w\notin2O$ and $N\ge6$ the lone word
$4w$ does not return at $t_2=41$. Its first return is at tick 169 and its least
period with the bit is 338.

*Proof.* Put the word at site 0 and let $N\ge6$. For initial bit 0 the partner
of site 0 is site 1. Bit 1 follows by reflection. As in part A the
field becomes $2v$, $v=((1+\rho^a)w,(1-\rho^a)w)$ on sites 0, 1, with
$1\le a\le4$ and bit 1. The next tick, with $b=1$, and the ticks after each
return of the inner run, with $b=2,3,4$, give on sites $-1,0,1,2$ the words
$$
(1+\rho^a)(1-\rho^b)w,\quad(1+\rho^a)(1+\rho^b)w,\quad
(1-\rho^a)(1+\rho^b)w,\quad(1-\rho^a)(1-\rho^b)w
$$
and bit 0. Call this field $y$. Its outer words are odd and face zeros, so C
refuses there. The middle pair has the even difference $2\rho^a(1+\rho^b)w$, so C
rotates it. After $c$ middle rotations the middle words are
$(1\pm\rho^{a+c})(1+\rho^b)w$. Under bit 1 each of them differs from its outer
neighbour, modulo two, by $\rho^a(1+\rho^b)(1+\rho^c)w$. This is odd for
$1\le c\le4$, so both edges refuse. After five middle rotations and four
refusing ticks, nine in all, $y$ is restored with bit 1. The outer schedule of
part A then applies with 9 in place of $t_0=1$. It gives
$5+4\cdot9=41$ ticks for $2v$ and $5+4\cdot41=169$ for $4w$. The words are odd
somewhere during every run of $y$, and not all divisible by four during every
run of $2v$ and at its ends. So there is no earlier return. The return time is
odd, and the opposite bit has the same first return. $\square$

## 2. Code

`verify.py` uses only the Python standard library and integers.
Run from the root as `python3 probes/P-H3-DYADIC-RETURN-1/verify.py`.

## 3. Carrier and data

Part A concerns every even ring, every $K$ and all admitted words. The finite
checks are:

- the four units $1+\rho^a$ of $O/2O$;
- complete H3 orbits, with B, accounts and the inverse at each tick, of family
  B on the $2\times6$ torus for $K=0,\ldots,4$;
- rings of length 2 to 10 with $K\le3$ from a fixed congruential sequence,
  with common translation, both bits, nonzero and mirror cases, each passing
  field followed to its first return;
- one matter torus and one radiation torus carrying rings with different $K$,
  followed to the predicted joint period;
- lone words for $K=0,1,3$, and lone words $4w$ on 6, 8 and 10 sites.

No external data enter.

## 4. Systematics and limits

The times 9, 41, 169, 681 were first seen numerically in non-canonical work on
a two-component extension of C, where a longer proof was written. The proof
above was written anew for native H3 words. Separately written programs had
already replayed families B and C and several million small rings. Before
this pin the primitives of `verify.py` were compared with such a program on
test inputs. No gate function of `verify.py` was executed. This is therefore an
audit of a known proof and no prediction.

The general statements rest on the written proof, not on the finite checks.
The test is sufficient. Its necessity for a return at $t_K$ is not claimed. A
separate exact search before the pin found no failing field that returns then.
Fields with both sectors nonzero can activate B and are outside part A.
Part B is a lower bound for the growth of the largest period and gives no upper
bound. A separate reader confirmed the proofs of parts A to C on 2026-12-31 and
asked for the index remark after (2).

The formula and the growth of the period are not new. In Canon v124
RELATIVE-CONTACT-RHYTHM-CLASSIFICATION gives the least period
$2(4^{K+1}-1)/3-1=t_K$ for a three-slot class. The ring
$(a,b,c,c,b,a)$ carries that law into H3 with period $2t_K$. Part A adds general
even rings, and part B a family with zero word sum.

## 5. Frozen falsifiers

- A: a passing field whose words differ from the initial ones at $t_K$; an
  earlier return although some $g_i\notin2O$; or a joint period other than the
  stated least common multiple.
- B: a member of the family with another period, stock or nonzero word sum.
- C: a listed lone word with another first return or period.

Any failed assertion rejects the corresponding conclusion. A code error or
incomplete execution supplies no positive evidence. All comparisons are exact.

## 6. Action layer

L1 only. Ticks count updates of the law. No physical duration, frequency,
energy relation, clock mechanism, decoder selection or layer lift is inferred.
Any Canon action requires a separate reviewed fold.
