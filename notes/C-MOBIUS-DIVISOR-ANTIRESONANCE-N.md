# C-MOBIUS-DIVISOR-ANTIRESONANCE-N

**Title:** Möbius divisor antiresonance: prime-power first response and the zeta-ratio bridge  
**Author:** A. M. Thorn  
**Date:** 27 September 2026  
**Status:** NON-CANONICAL RESEARCH NOTE. No public scientific status is created by this file.  
**Object lock:** issue #1193  
**Public baseline:** Public Canon v92  
**Scope:** arithmetic and analytic number theory only. No L1 to L6 physical lift.

## 0. Purpose

This note makes one narrow use of the word **antiresonance** precise.

For each positive integer $n$, define the Möbius divisor response

```math
A_n(w)
:=
\sum_{d\mid n}\mu(d)d^{-w}.
```

Because only squarefree divisors survive, the response factorizes as

```math
\boxed{
A_n(w)=\prod_{p\mid n}\left(1-p^{-w}\right).
}
\tag{1}
```

For $n>1$, every factor vanishes at $w=0$. The response therefore has an exact zero there. The order of this zero is not arbitrary: it is exactly the number of distinct prime divisors of $n$.

This gives a sharp arithmetic statement:

> **Prime powers are the unique simple-zero class of the Möbius divisor antiresonance.**

Equivalently, all $n>1$ cancel at zero response, but prime powers are the only integers whose cancellation is broken already by the first derivative.

The note then connects the local filter to the global zeta function through the exact two-variable identity

```math
\boxed{
\sum_{n\ge1}\frac{A_n(w)}{n^s}
=
\frac{\zeta(s)}{\zeta(s+w)}.
}
\tag{2}
```

Differentiating at $w=0$ recovers the von Mangoldt series

```math
\boxed{
\sum_{n\ge1}\frac{\Lambda(n)}{n^s}
=
-\frac{\zeta'(s)}{\zeta(s)}.
}
\tag{3}
```

These identities are standard arithmetic consequences of Möbius inversion and Euler products, reorganized here as one exact cancellation picture. No novelty or priority is claimed for the underlying number-theoretic identities.

Local labels in this note are descriptive only:

```text
[T, elementary]   proved directly in this note
[KNOWN]           standard established mathematics
[H]               proposed follow-up question
[F]               explicitly excluded interpretation
```

None changes `canon/REGISTRY.tsv`.

---

## 1. The finite interference form

Let

```math
\operatorname{rad}(n)=\prod_{p\mid n}p,
\qquad
\omega(n)=|\{p:p\mid n\}|.
```

Only squarefree divisors contribute to $A_n$, so

```math
A_n(w)=A_{\operatorname{rad}(n)}(w).
\tag{4}
```

If the distinct prime divisors are $p_1,\ldots,p_r$, then every squarefree divisor corresponds to a subset
$`S\subseteq\{1,\ldots,r\}`$. Hence

```math
\boxed{
A_n(w)
=
\sum_{S\subseteq\{1,\ldots,r\}}
(-1)^{|S|}
\exp\!\left(
-w\sum_{j\in S}\log p_j
\right).
}
\tag{5}
```

On the imaginary axis $w=it$,

```math
A_n(it)
=
\sum_S
(-1)^{|S|}
e^{-it\log d_S},
\qquad
d_S:=\prod_{j\in S}p_j.
\tag{6}
```

Thus $A_n(it)$ is literally a finite signed sum of unit-modulus phases.

At $t=0$, every phase equals one and

```math
A_n(0)
=
\sum_S(-1)^{|S|}
=
(1-1)^r.
\tag{7}
```

Therefore

```math
\boxed{
A_n(0)=0
\qquad
(n>1).
}
\tag{8}
```

**[T, elementary.]** The zero is exact finite inclusion-exclusion. No limiting argument and no analytic continuation are involved.

This is the entire sense in which the word **antiresonance** is used here: nonzero channels are present in the finite sum, while the signed response vanishes exactly.

No physical energy is defined by (5) or (6).

---

## 2. Order of the antiresonance

For one prime $p$,

```math
1-p^{-w}
=
1-e^{-w\log p}
=
w\log p+O(w^2).
\tag{9}
```

Let $r=\omega(n)$. Multiplying the $r$ factors in (1),

```math
A_n(w)
=
w^r\prod_{p\mid n}\log p
+
O(w^{r+1}).
\tag{10}
```

Therefore:

### Theorem 2.1

**[T, elementary.]** For every $n>1$,

```math
\boxed{
\operatorname{ord}_{w=0}A_n(w)=\omega(n).
}
\tag{11}
```

Equivalently,

```math
A_n^{(k)}(0)=0
\qquad
(0\le k<\omega(n)),
\tag{12}
```

and the first nonzero derivative is

```math
\boxed{
A_n^{(\omega(n))}(0)
=
\omega(n)!
\prod_{p\mid n}\log p.
}
\tag{13}
```

So the number of distinct prime divisors is exactly the order of the local cancellation.

This gives a clean stratification:

```math
\begin{array}{c|c}
\omega(n) & \text{response at }w=0\\
\hline
1 & \text{simple zero}\\
2 & \text{double zero}\\
3 & \text{triple zero}\\
\vdots & \vdots
\end{array}
```

Prime powers are precisely the integers with $\omega(n)=1$.

---

## 3. The first response is the von Mangoldt function

Differentiate the divisor sum directly:

```math
A_n'(0)
=
-\sum_{d\mid n}\mu(d)\log d.
\tag{14}
```

The standard Möbius identity for the von Mangoldt function is

```math
\Lambda(n)
=
-\sum_{d\mid n}\mu(d)\log d,
\tag{15}
```

with $\Lambda(1)=0$. Hence:

### Theorem 3.1

**[T, elementary.]**

```math
\boxed{
A_n'(0)=\Lambda(n).
}
\tag{16}
```

Therefore

```math
A_n'(0)
=
\begin{cases}
\log p,&n=p^k, k\ge1,\\
0,&\text{otherwise}.
\end{cases}
\tag{17}
```

This is the exact first-response statement.

Every $n>1$ is at antiresonance at $w=0$, but the response leaves zero to first order if and only if $n$ is a prime power.

The distinction is important:

```math
\boxed{
\text{prime powers are not exceptions to cancellation;}
\quad
\text{they are the lowest-order cancellation class.}
}
\tag{18}
```

---

## 4. Positive response intensity

Define the nonnegative scalar

```math
I_n(t):=|A_n(it)|^2.
\tag{19}
```

By (1),

```math
|1-e^{-it\log p}|^2
=
4\sin^2\!\left(\frac{t\log p}{2}\right),
```

so

```math
\boxed{
I_n(t)
=
\prod_{p\mid n}
4\sin^2\!\left(\frac{t\log p}{2}\right).
}
\tag{20}
```

Since

```math
4\sin^2(x/2)=x^2+O(x^4),
```

we obtain

```math
\boxed{
I_n(t)
=
t^{2\omega(n)}
\prod_{p\mid n}(\log p)^2
+
O\!\left(t^{2\omega(n)+2}\right).
}
\tag{21}
```

Thus

```math
\boxed{
\lim_{t\to0}
\frac{I_n(t)}{t^{2\omega(n)}}
=
\prod_{p\mid n}(\log p)^2
\qquad
(n>1).
}
\tag{22}
```

In particular:

### Corollary 4.1

**[T, elementary.]** For every $n>1$,

```math
\boxed{
\lim_{t\to0}\frac{|A_n(it)|^2}{t^2}
=
\Lambda(n)^2.
}
\tag{23}
```

For a prime power the limit is $(\log p)^2$. For an integer with at least two distinct prime divisors the limit is zero.

This is a positive version of the same first-response selector. It is still an arithmetic scalar, not a physical energy.

---

## 5. Examples

### $n=8$

Only the prime $2$ occurs:

```math
A_8(w)=1-2^{-w}.
```

Hence

```math
A_8(0)=0,
\qquad
A_8'(0)=\log2,
```

and

```math
I_8(t)=4\sin^2\!\left(\frac{t\log2}{2}\right)
=t^2\log^22+O(t^4).
```

### $n=12$

The distinct primes are $2$ and $3$:

```math
A_{12}(w)
=
(1-2^{-w})(1-3^{-w})
=
1-2^{-w}-3^{-w}+6^{-w}.
```

Thus

```math
A_{12}(0)=0
```

and

```math
A_{12}'(0)
=
\log2+\log3-\log6
=
0.
```

The first nonzero term is quadratic:

```math
A_{12}(w)
=
w^2\log2\log3+O(w^3).
```

### $n=30$

The distinct primes are $2,3,5$, so

```math
A_{30}(w)
=
(1-2^{-w})(1-3^{-w})(1-5^{-w})
```

has a zero of order three:

```math
A_{30}(w)
=
w^3\log2\log3\log5+O(w^4).
```

The hierarchy is exact.

---

## 6. The global zeta-ratio bridge

Define

```math
\mathcal F(s,w)
:=
\sum_{n\ge1}\frac{A_n(w)}{n^s}.
\tag{24}
```

Take

```math
\Re s>1,
\qquad
\Re(s+w)>1.
\tag{25}
```

The function $A_n(w)$ is multiplicative in $n$, and for every $k\ge1$,

```math
A_{p^k}(w)=1-p^{-w}.
\tag{26}
```

Therefore the local Euler factor is

```math
\begin{aligned}
\sum_{k\ge0}A_{p^k}(w)p^{-ks}
&=
1+(1-p^{-w})\sum_{k\ge1}p^{-ks}\\
&=
1+(1-p^{-w})\frac{p^{-s}}{1-p^{-s}}\\
&=
\frac{1-p^{-(s+w)}}{1-p^{-s}}.
\end{aligned}
\tag{27}
```

Multiplying over primes gives:

### Theorem 6.1

**[T, elementary Euler product.]** In the absolute-convergence domain (25),

```math
\boxed{
\mathcal F(s,w)
=
\sum_{n\ge1}\frac{A_n(w)}{n^s}
=
\frac{\zeta(s)}{\zeta(s+w)}.
}
\tag{28}
```

At $w=0$,

```math
\mathcal F(s,0)=1.
\tag{29}
```

This is the global form of the local cancellation: all $n>1$ disappear at $w=0$, leaving only $n=1$.

Differentiation at $w=0$ is valid locally in the absolute-convergence domain and gives

```math
\sum_{n\ge1}\frac{A_n'(0)}{n^s}
=
-\frac{\zeta'(s)}{\zeta(s)}.
\tag{30}
```

Using Theorem 3.1:

### Corollary 6.2

**[KNOWN, recovered directly here.]**

```math
\boxed{
\sum_{n\ge1}\frac{\Lambda(n)}{n^s}
=
-\frac{\zeta'(s)}{\zeta(s)},
\qquad
\Re s>1.
}
\tag{31}
```

So the prime-power source in the logarithmic derivative of $\zeta$ is exactly the first variation of a divisor filter whose zeroth-order response cancels every $n>1$.

That is the strongest exact statement in this note.

---

## 7. What the word antiresonance does and does not buy

The terminology is useful only if its scope is kept narrow.

For fixed $n$, equation (6) is a finite signed phase sum. At $t=0$, every individual phase has modulus one while the signed total is zero. That is structurally analogous to destructive interference.

But the mathematics established here is only

```math
\text{finite phase sum}
\longrightarrow
\text{exact zero}
\longrightarrow
\text{order of zero}
\longrightarrow
\Lambda(n)
\longrightarrow
-\zeta'/\zeta.
```

It does **not** establish

```math
\text{arithmetic cancellation}
\longrightarrow
\text{physical vacuum or plenum energy cancellation}.
```

Those are different statements.

A physical antiresonance requires a specified physical amplitude, dynamics, observable and coupling. None is supplied here.

---

## 8. Hard boundaries

### 8.1 The Möbius function is already in the construction

The filter begins with

```math
A_n(w)=\sum_{d\mid n}\mu(d)d^{-w}.
```

Therefore the squarefree prime-divisor structure is already encoded in the coefficients.

**[F]** This note does not derive the existence of primes from a prime-free substrate.

It reorganizes known arithmetic information into a useful exact response hierarchy.

### 8.2 Prime powers, not primes alone

Because

```math
A_n(w)=A_{\operatorname{rad}(n)}(w),
```

the filter does not see prime exponents.

Thus

```math
A_p(w)=A_{p^2}(w)=A_{p^3}(w)=\cdots.
```

**[F]** The first-response theorem is not a primality test. It is a prime-power selector.

### 8.3 The parameter is not physical time

The variables $w$ and $t$ are analytic parameters introduced by definition.

**[F]** No identification with physical time, energy, frequency, action or a TWIST-J clock is made.

### 8.4 No physical vacuum claim

TWIST-J uses **plenum**, not vacuum, for its structured substrate.

This note constructs no Hamiltonian, no quantum field theory, no stress-energy tensor and no gravitational coupling.

**[F]** It does not address the cosmological constant problem.

### 8.5 No Connes or Hilbert-Pólya realization

The zeta-ratio identity is an Euler-product identity in the absolute-convergence half-plane.

**[F]** No spectral operator with Riemann zeros as eigenvalues or missing states is constructed.

### 8.6 No RH implication

Equation (28) may of course be meromorphically continued through the known continuation of $\zeta$, but no continuation argument is used here to infer zero locations.

**[F]** No RH result, Mertens estimate, zero-free region or zero-multiplicity theorem follows from this note.

---

## 9. Relation to adjacent TWIST-J work

This object is intentionally separate from two existing non-canonical branches.

### Digit antiresonance

Issue #965 / PR #966, `C-TM-MOBIUS-DIGIT-ANTIRESONANCE-N`, studies:

- Thue-Morse character uniqueness;
- exact digital cancellation;
- digit leakage;
- filtration alignment;
- a possible Möbius-Walsh transfer.

The present note uses no Thue-Morse input. Its cancellation is divisor inclusion-exclusion on the Boolean lattice of distinct prime factors.

### RH Möbius mean channel

Issue #978, branch `notes/c-rh-mobius-mean-channel-n`, studies a specific RH approximation and common-sign Möbius mean-channel obstruction.

The present note supplies no estimate for that channel and does not alter its open endpoint.

The public rows `TRIVIAL-RAPIDITY-EVALUATION-BRIDGE [O]` and
`LAMBDA-COCYCLE-ANGLES [H]` remain unchanged.

---

## 10. Falsifier-first checklist

The written theorem package fails if any one of the following exact statements is false:

1. for some $n$, the divisor sum does not equal the prime product (1);
2. for some $n>1$, the zero order is not $\omega(n)$;
3. for some $n$, $A_n'(0)\ne\Lambda(n)$;
4. the positive identity (20) fails;
5. the limit (23) fails for some $n>1$;
6. one Euler factor in (27) is incorrect;
7. the global identity (28) fails in its declared absolute-convergence domain;
8. the note is interpreted as deriving primes independently of $\mu$, distinguishing primes from prime powers, proving RH, or supplying a physical vacuum/plenum mechanism.

Items 1 through 7 are mathematical falsifiers. Item 8 is a scope falsifier.

No numerical verifier is needed for these finite algebraic derivations. Any future computational promotion is a separate public object.

---

## 11. The next honest questions

The present note suggests several follow-ups, none of which is claimed here.

### H1. Prime-free reconstruction

Can one construct an independent arithmetic operator, not defined with $\mu$, whose first variation is forced to equal $\Lambda$?

That would be materially stronger than the current filter because the prime support would no longer be inserted through Möbius coefficients.

### H2. Higher-response hierarchy

The complete derivative hierarchy

```math
A_n^{(k)}(0)
```

contains more information than the first derivative. The first nonzero level is exactly $\omega(n)$. A natural question is whether the higher derivatives admit a useful global organization with a transparent arithmetic meaning beyond formal derivatives of

```math
\frac{\zeta(s)}{\zeta(s+w)}.
```

### H3. Joined response versus summatory cancellation

The local zero is exact for every $n>1$. It does not imply cancellation of

```math
\sum_{n\le x}\mu(n)
```

or any RH-strength summatory estimate.

Any useful bridge from the local divisor response to a summatory theorem must preserve the relevant joined arithmetic structure rather than replace it by the slogan "destructive interference".

---

## 12. Compact statement

The result can be compressed to four lines.

For

```math
A_n(w)=\sum_{d\mid n}\mu(d)d^{-w},
```

one has

```math
\boxed{
A_n(w)=\prod_{p\mid n}(1-p^{-w}),
\qquad
\operatorname{ord}_{0}A_n=\omega(n),
}
```

```math
\boxed{
A_n'(0)=\Lambda(n),
\qquad
\lim_{t\to0}\frac{|A_n(it)|^2}{t^2}=\Lambda(n)^2
\quad(n>1),
}
```

and

```math
\boxed{
\sum_{n\ge1}\frac{A_n(w)}{n^s}
=
\frac{\zeta(s)}{\zeta(s+w)}
\quad
(\Re s>1, \Re(s+w)>1).
}
```

So the exact arithmetic content of the antiresonance picture is:

> **All nontrivial divisor patterns cancel at zeroth order. Prime powers are precisely the patterns whose cancellation has only first order, and their surviving first response is the von Mangoldt weight.**

Nothing physical is added by that sentence. The mathematics is already enough.

---

**Repository boundary:** NON-CANONICAL note only. Public Canon v92, Registry, Frontier, gates, evidence and releases are unchanged.
