# Relative comparisons and the scalar response

**NON-CANONICAL · proposed inline mathematics for §8 · L1 only**

The four identifiers below are proposals. No dictionary, instrument, gate or empirical claim changes. The selected classes are exact scalar functions on the stated rings or queries on labelled occurrences. Equal functions mean agreement on the entire specified domain. No equality of physical implementations is inferred. The candidate text starts below.

---

### Relative comparisons, sparse access and scalar weights

**RELATIVE-COMPARISON-CLOSURE.** Let $G$ be the group of fourth, fifth or twentieth complex roots of unity. A finite list of $n$ labelled occurrences has phases $s_a\in G$. Repeated values retain distinct labels. A query of ordered endpoints returns $r_{ab}=s_a^{-1}s_b$ from one unchanged list. There is no absolute reference, supplied histogram, noise or cost for reuse. For $n>0$, the exact worst-case deterministic query count is $n-1$, both for reconstruction modulo common phase and for the single value $|\sum s_a|^2$. For the empty list both costs and the scalar vanish.

Fix a spanning tree, give its root phase 1 and propagate by the edge answers, using inverses on reversed edges. This reconstructs the list up to common phase. Each path product telescopes. Conversely, reply 1 to every query. Fewer than $n-1$ queries leave a disconnected graph even for an adaptive procedure. Rotating one proper component of size $k>0$ by $g\ne1$ preserves the transcript and decreases the value from $n^2$ by $2k(n-k)(1-\operatorname{Re}g)>0$.

Allow empty paths, reversal and concatenation. Identify path records iff they agree under every independent restriction of start and end labels, leaving the interior unrestricted. Singletons separate different ordered endpoints, and equal endpoints pass precisely the same restrictions. Hence a connected list gives $n^2$ distinguishable endpoint classes, including self-comparisons. In a disconnected graph their number is $\sum_c n_c^2$. A simultaneous restriction by the same subset at both ends would instead identify opposite orders. These are different observation contracts.

On a connected list the inventory of classes has counts $h_d=\sum_g m_g m_{gd}$, where $m_g$ counts the reconstructed phases. Its character sum satisfies
$$
\sum_d h_d d=\sum_{a,b}\overline{s_a}s_b
=\left|\sum_a s_a\right|^2.
$$
It can be computed by one traversal and one final scalar product. For fixed complex coefficients, the identity $\sum_{a,b} w_{ab}r_{ab}=|\sum s_a|^2$ holds for all label assignments exactly when $w_{ab}=1$ off the diagonal and $\sum_a w_{aa}=n$. Multiply by $s_c\overline{s_d}$ for $c\ne d$ and take the finite uniform average over assignments. The powers with exponents $\pm1,\pm2$ average to zero, leaving $w_{cd}$. The plain average gives the diagonal sum. This is character orthogonality and uses no occurrence probabilities. Taking only the real part with real coefficients fixes $w_{ab}+w_{ba}=2$ for $a\ne b$. The diagonal split and implementation are not identified by the value. With phase-dependent multiplicities even the entire histogram can be preserved by moving all $m_g^2$ equal-phase entries onto $m_g$ self-entries of weight $m_g$ each.

The same tree also computes the fourth power. Thus reconstruction, closure of comparisons and choice of scalar are distinct. The next characterizations start from numerical tests on separate preparations. They do not assume a linear sum of comparisons, a number of measurement roles, a polynomial degree, a quadratic response or a probability rule.

**SPLIT-PROBE-DIFFERENCES.** Take a commutative ring $R$ with an element $g$ of finite multiplicative order. A response is a function $F:R\to\mathbb R_{\ge0}$ with $F(0)=0$, $F(1)=1$. At one fixed background $z$, prepare two separate runs for each probe $a$ and compare two such totals by one bit
$$
S_z(a)=F(z+a)+F(z-a),\qquad B_z(a,b)=[S_z(a)\le S_z(b)] .
$$
Allow either common update of the probes, $T(a)=ga$ or $T(a)=Da$ where $D=1+g$. For each fixed $z,T$ require the output bit to depend only on the input bit. Equivalently, for all $a,b,c,d$,
$$
B_z(a,b)=B_z(c,d)\quad\Longrightarrow\quad B_z(Ta,Tb)=B_z(Tc,Td).
\tag{B1}
$$
These are explicit assumptions about preparations, addition of responses on separate runs, the observation retained and the permitted updates. The background stays fixed. All preparations may be repeated. The two responses are added after separate evaluations.

Equal probes force true to remain true. If any updated comparison is false, all false comparisons remain false, so the whole order including ties is preserved. Otherwise the updated total is constant across probes. Multiplication by $g$ is bijective and has finite order. Comparing $a$ with $ga$ around the finite orbit forces
$$
S_z(ga)=S_z(a).
$$
Writing $T_x f(z)=f(z+x)$ and $\Delta_x=T_x-I$, the difference of the two totals is $\Delta_{(g+1)a}\Delta_{(g-1)a}F(z-ga)$. Consequently
$$
\Delta_x\Delta_y\Delta_t F=0
\qquad (x,y\in (g+1)R,\ t\in(g-1)R).
$$

Indeed let $x=(g+1)a$, $r=(g-1)a$, $y=(g+1)b$, $s=(g-1)b$. Expand the identity at $a+b$ by $\Delta_{x+y}=\Delta_x+T_x\Delta_y$. The two unmixed terms vanish, leaving
$$
T_r\Delta_x\Delta_sF+T_x\Delta_y\Delta_rF=0.
$$
Apply $\Delta_x$. Commutation and $\Delta_x\Delta_rF=0$ give $\Delta_x^2\Delta_sF=0$. This holds independently for every $x,s$ in the two images. Replacing $x$ by $x+y$ in the last identity with $s=t$ leaves $2T_x\Delta_x\Delta_y\Delta_tF=0$. Translation and the factor two cancel. No polynomial assumption occurred.

*Form calculation used below.* Suppose a nonzero nonnegative real quadratic form $P$ on the integral coordinates has $P(gx)=P(x)$ and $P(Dx)$ induces precisely the order of $P(x)$, including ties. Then $P(Dx)=\beta P(x)$ for some $\beta>0$. Fix $y$ with $P(y)>0$ and compare $nx$ with $my$ for all positive integers $n,m$. The two ratios against $y$ and $Dy$ agree relative to every threshold $(m/n)^2$, which are dense. The zero level is fixed. This argument derives the gain.

Let $A$ be the associated symmetric bilinear form. Polarizing the two identities gives $A((g+g^{-1})x,y)=(\beta-2)A(x,y)$. When powers of $g$ span, $c=A(1,1)>0$. Otherwise every power has zero diagonal and nonnegativity kills its entire row. The sequence $b_k=A(1,g^k)$ has $b_{-k}=b_k$ and
$$
b_{k+1}+b_{k-1}=(\beta-2)b_k .
$$
Nonnegativity on $1\pm g$ gives $|b_1|\le c$. Write $\cos\theta=b_1/c$ with $\theta\in[0,\pi]$. The recurrence gives $b_k=c\cos(k\theta)$. Thus $P$ agrees on every pair of spanning vectors with the form $c|\sigma(x)|^2$ for the evaluation $\sigma(g)=\exp(i\theta)$ whenever that evaluation respects the defining relations. We check them separately below.

For any such evaluation, an additive $L$ bounded by $|L(x)|\le P(x)$ vanishes if some $t$ has real image $q\in(0,1)$. From $x=tx+(1-t)x$ any bound $|L|\le CP$ improves by the factor $q^2+(1-q)^2<1$. Iterate. This uses no assumed continuity of $F$.

**J-SPLIT-PROBE-ORDER.** On $O=\mathbb Z[j]$ with $j=\exp(2\pi i/5)$, use $g=j^2$, $D=J=1+j^2$ in (B1). Exactly two functions pass,
$$
F(x)=|x|^2\quad\text{or}\quad F(x)=|\sigma_2(x)|^2,\qquad \sigma_2(j)=j^2 .
$$
The comparison $S_0(J)<S_0(1)$ selects the first. No limit, polynomial degree, input phase invariance, multiplication of output values or rule for probabilities is assumed.

Here $J^{-1}=-j-j^2$, so both updates preserve the order of the totals. The ideal $I=(g-1)O$ is the kernel of $s:O\to\mathbb Z/5$ given by $j\mapsto1$, since $j=g^3$ and $\Phi_5(1)=5$. The difference conclusion applies for arbitrary $x,y$ and $t\in I$. Thus $\Delta_x\Delta_t F$ is constant and biadditive in these increments. Since $5O\subset I$, define
$$
A(x,y)=\tfrac1{10}\Delta_x\Delta_{5y}F(0).
$$
This is symmetric because $\Delta_{5x}\Delta_{5y}F=5\Delta_x\Delta_{5y}F$. For $P(x)=A(x,x)$, the differences $\Delta_t(F-P)$ are constant for $t\in I$. They define an additive map on $I$, extended by evaluating at $5x$ and dividing by 5. Hence
$$
F(x)=P(x)+L(x)+H(s(x)),\qquad H(0)=0
$$
with additive $L$. Nonnegativity on $5nx$ implies $P\ge0$.

If $P\ne0$, comparing probes $5x,5y$ at zero gives the order of $P$. Both updates preserve it and the finite rotation leaves $P$ invariant. The form calculation applies. Now $g^5=1$ forces $\cos(5\theta)=1$. The zero angle would give $A(1,\sum_{k=0}^4 g^k)=5c$ instead of zero. Thus $\theta=2\pi/5$ or $4\pi/5$. Both choices respect $\Phi_5$ and give the two stated evaluations up to conjugation, with $\beta=(3\pm\sqrt5)/2$.

For $s(z)=r$ the probe-dependent part of $S_z(a)$ is
$$
2P(a)+H(r+s(a))+H(r-s(a)).
$$
Take $s(a)=1$ and make $P(a)$ arbitrarily small. Use $a=1$ if $P=0$, and otherwise $J^{4n}$ or $J^{-4n}$ in the contracting direction, since $s(J)=2$. The three probes $a,Ja,J^2a$ have residues $1,2,-1$. If $H(r+1)+H(r-1)$ differed from $H(r+2)+H(r-2)$, the middle total would be a strict peak or trough for small enough $P(a)$. This contradicts preservation of the first comparison by $J$. Hence $H(r+1)-H(r)$ has period 3 modulo 5, is constant and sums to zero. Thus $H=0$.

Now $|L|\le P$ by nonnegativity at both signs. If $P=0$ calibration fails. Otherwise take $t=j^a+j^{-a}$ for $a=1$ or $2$ with image $2\cos(2\pi/5)\in(0,1)$. The additive term vanishes by the form calculation. Calibration gives $c=1$. Both candidates pass by expansion, since $S_z(a)=2F(z)+2F(a)$ and both updates scale the variable part by positive constants. At the principal choice the values on $1+j^k$ are $4$ for $k=0$, $(3+\sqrt5)/2$ for $k=\pm1$ and $(3-\sqrt5)/2$ for $k=\pm2$ modulo 5.

A residue-only response $[s(x)\ne0]$ passes equality of opposing totals for the five unit directions on every background and preserves comparisons at zero under $J$. At background 1 its totals for $1,J,J^2$ are $1,2,1$, violating (B1). The step beyond unit probes matters.

**SIGNED-TWENTY-PROBE-ORDER.** Start with the formal ring $R=\mathbb Z[g]/(g^{10}+1)$, $u=g^5$, $v=g^{16}$, $g=uv$. This is the additive inventory of twenty phases after forgetting opposite pairs at every background. Each of the ten signed coordinates is the difference of the two opposite counts. A full pentagon $V=\sum_{k=0}^4 v^k$ is still nonzero. Let $\pi(x)\in\{0,1\}$ be the parity of the sum of the coordinates and let $\gamma$ set $u=i$, $v=1$. Under (B1) with $D=1+g$ the following list is exact.

1. $F(x)=\pi(x)$.
2. $F(x)=c|\gamma(x)|^2+\delta\pi(x)+a\operatorname{Re}\gamma(x)+b\operatorname{Im}\gamma(x)$ with $c>0$, $|\delta|<c$, $c+\delta+a=1$, $|a|,|b|\le c+\delta$ and $|a|+|b|\le2c$.
3. $F(x)=|\sigma(x)|^2$ with $\sigma(v)=j^r$, $\sigma(u)=\epsilon i$, $r=1,2$, $\epsilon=\pm1$.

A tie of the probe $2$ with zero at zero background selects case 1. A tie of $V$ with zero there selects case 3, so the single tie implies erasure of pentagons at every background. Within case 3, $S_0(1+v^2)<S_0(1)$ selects $r=1$ and $S_0(1+uv)<S_0(1)$ selects $\epsilon=+1$. These comparisons use the same bit. No calibration values for the faces are needed.

Both $(g+1)R$ and $(g-1)R$ equal the even subgroup $I$ of index two. Setting $g$ to either sign in the defining relation leaves the integers modulo two. Multiplication by either factor is injective since its image has full rank. The difference result on each coset gives
$$
F(x)=Q_e(x)+L_e(x)+c_e,\qquad e=\pi(x),\quad c_0=0 .
$$
Indeed half the second difference for increments in $I$ is constant on each coset and biadditive by the translation rule. Extend its matrix in a lattice basis to real coordinates. Subtract the resulting quadratic form $Q_e$ to leave constant first differences on the coset, hence an affine function. Nonnegativity on lines gives $Q_e\ge0$ on lattice directions and hence on all real directions by rational scaling. For $e=\pi(z)$, $s=\pi(z+a)$,
$$
S_z(a)/2=Q_s(z)+L_s(z)+c_s+Q_s(a),\qquad
S_z(Da)/2=F(z)+Q_e(Da).
$$

If $Q_0=0$, nonnegativity gives $L_0=0$. At an odd background all odd probes tie because both inputs are even. They must still tie after $D$, making $Q_1$ constant on the full rank coset which is the image of odd probes. Thus $Q_1=0$, $L_1=0$ and normalization gives parity.

Otherwise the updated total at zero background is nonconstant, so $D$ preserves the order there in both directions. For even probes this says $Q_0(x)$ and $Q_0(Dx)$ give the same order. Double any two probes to extend this statement to all inputs. Rotation similarly preserves $Q_0$. The form calculation applies. Since $b_{n+10}=-b_n$, $\theta$ is an odd multiple of $\pi/10$ in $[0,\pi]$. All five possibilities respect the ring relation. Faithfulness below refers to the phase group. The middle value $\pi/2$ gives $\gamma$. The others give the four faithful evaluations listed above up to conjugation.

For every odd $x$ the probes $2nx,(2n+1)x,(2n+2)x$ are in nondecreasing order after $D$ by $Q_0(Dx)=\beta Q_0(x)$. Thus
$$
(2n)^2Q_0(x)\le (2n+1)^2Q_1(x)+c_1\le(2n+2)^2Q_0(x).
$$
Divide by $(2n+1)^2$ and let $n$ grow. The forms agree on the odd coset of full rank, so agree identically. Write $P=Q_0=Q_1$. At every background the updated total is now nonconstant and has exactly the order of $P(a)$. Hence the original total does too.

For a faithful phase character the element $V$ is odd and $P(V)=0$. The tie of probes $V$ and zero at all backgrounds forces $L_1(z)+c_1=L_0(z)$ for every $z$. Hence $c_1=0$ and $F=P+L$. As in the five-phase calculation, $|L|\le P$ and $t=v^k+v^{-k}$ can have image $2\cos(2\pi/5)$. This kills $L$ and calibration fixes $c=1$.

For $\gamma$, the probes $0,1,1+u$ have values $0,c,2c$ under $P$ and parities $0,1,0$. Strict order at every background gives $|L_1(z)-L_0(z)+c_1|<c$. Thus $L_1=L_0=L$ and $|\delta|<c$ for $\delta=c_1$. The values at $\pm2x$ force $L(x)=0$ on the kernel of $\gamma$. This gives the two displayed real coefficients. The bounds follow at $\pm1,\pm u,\pm1\pm u$. They suffice because decreasing an absolute Gaussian coordinate by two while it is at least two cannot increase the value, using $|a|,|b|<2c$. This reduces to the nine checked points.

Conversely parity collapses to a constant comparison under $D$. In case 2 the comparison has the order of the integer $|\gamma(a)|^2$ for probe $a$, since this integer determines the probe parity and the parity offset is smaller than a unit of the scaled integer order. Rotation preserves this integer and $D$ doubles it. Case 3 passes by direct expansion. The distinguishing tests follow from $\gamma(V)=5$, $\pi(V)=1$ and the two squared moduli $2+2\cos(4\pi r/5)$ and $2-2\epsilon\sin(2\pi r/5)$.

**Consequences and boundary.** For a faithful phase character in either theorem, expanding the product at the last step gives
$$
F\left(\sum_x s_x\right)=\sum_{x,y}\sigma(s_x^{-1}s_y).
$$
The input comparison used two preparations per probe, with no assumption about pairs of the original occurrences. A spanning tree suffices to compute the answer. There is no conclusion about how many comparisons a device performs. A fourth power passes the zero-background tests but at background 1 gives totals 16 and 8 on probes 1 and $i$, violating the consequence of rotation. Without nonnegativity a linear imaginary part could survive because it cancels out of every comparison.

The special principal values recover the algebraic weights of `BORN-FACE-WEIGHTS`. The choice of protocol and the comparisons selecting the principal image are explicit inputs. These results neither select a physical instrument nor give a law for event frequencies. `MEASURE-BORN-VERB` remains a dictionary. No cross-layer lift or closure of `QDD-INSTRUMENT-APPARATUS`, its children or `MINIMAL-READ-DERIVATION` follows.
