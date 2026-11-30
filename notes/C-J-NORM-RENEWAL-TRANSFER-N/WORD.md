# A quadratic norm that retains a finite Collatz word

Status: NON-CANONICAL, candidate-T. Action layer: NOT_APPLICABLE.
This is exact arithmetic on a supplied map, not a native TWIST-J evolution,
a physical memory implementation, a priority claim or a convergence proof.

## 1. Conventions and the two unit increments

Let `E = Q(phi)`, `phi^2 = phi + 1`, and let a bar denote its nontrivial
automorphism, so `bar(phi) = 1 - phi`. Write

```
N(z) = z bar(z),       B(x,y) = x bar(y) + bar(x) y,
S(n) = (3^b n + b)/2,  b = n mod 2.
```

For the marked affine line `z = n + phi`, the norm is
`W(n) = n^2 + n - 1`. The two scalar branches lift exactly to

```
2 z_next = 3^b z + eta_b,
eta_0 = phi,           eta_1 = bar(phi).
```

Both increments have trace one and norm minus one. Their complete bilinear
table is

```
             eta_0  eta_1
eta_0          -2      3
eta_1           3     -2
```

For example, the off-diagonal entry is `Tr(phi^2) = 3`; the diagonal
entry is `2 N(phi) = -2`. The determinant is `-5`. The difference between
the two pairings is exactly five. This is a relative-norm discriminant
calculation, not a selection of a physical interaction or of an update law.

## 2. Every word has an integral relation

A word `w = b_0 ... b_(ell-1)` is written in chronological order. It
specifies the composition of the two affine scalar branches, whether or not
an initial integer has yet been supplied. Define

```
c_w = 3^(sum b_t),             d_w = 2^ell,
A_w = sum_(t=0)^(ell-1) b_t 2^t 3^(sum_(u=t+1)^(ell-1) b_u),
F_w(n) = (c_w n + A_w)/d_w.
```

Set `k_w = c_w - d_w`. The same word on the marked line has the exact form

```
d_w z_next = c_w z + eta_w,
eta_w = A_w - k_w phi.
```

If `u` is followed by `v`, the chronological concatenation is `uv`, with
`F_uv = F_v o F_u`. Therefore

```
c_uv = c_v c_u,
d_uv = d_v d_u,
A_uv = c_v A_u + d_u A_v,
eta_uv = c_v eta_u + d_u eta_v.
```

The last equality follows either from the affine action or by comparing
the rational and `phi` coefficients. It retains the order of composition.

Write the relation in the integral basis `(phi, bar(phi))`:

```
eta_w = U_w phi + V_w bar(phi),
U_w = A_w + d_w - c_w,         V_w = A_w.
```

The one-letter vectors are `(1,0)` and `(0,1)`. Concatenation has positive
integer weights `c_v,d_u`, so `U_w,V_w >= 0`; for every nonempty word their
sum is positive. No empirical sign assumption is being added here.

## 3. The norm of the relation

Define its scalar norm and trace by

```
D_w = N(eta_w) = A_w^2 - A_w k_w - k_w^2
    = -U_w^2 + 3 U_w V_w - V_w^2,
t_w = Tr(eta_w) = U_w + V_w = 2 A_w - k_w.
```

The discriminant identity is

```
4 D_w + 5 k_w^2 = t_w^2.
```

For a nonempty word, `t_w > 0` and `D_w != 0`. To prove the latter,
`N(eta_w)=0` in the field would force `eta_w=0`, hence `U_w=V_w=0`, which
contradicts positivity. Equivalently, five is not a rational square.
The empty word has `c=d=1`, `A=k=t=D=0`.

### Theorem: the norm code is lossless with its declared context

The map

```
w -> (ell, s, D_w),       s = sum b_t,
```

is injective on all finite binary words, including the empty word. The
complete word can be recovered by exact integer arithmetic.

**Proof.** From `(ell,s)` obtain `c=3^s`, `d=2^ell`, `k=c-d`. The
nonnegative square root of `4D+5k^2` is exactly `t=U+V`, and

```
A = (k + sqrt(4D + 5k^2))/2.
```

Thus the scalar norm, together with length and odd count, recovers the full
affine numerator. The root is an exact integer square root, not a real
approximation or a choice made after examining an outcome.

For completeness, the affine numerator uniquely determines the word when
`c,d` are fixed. Let

```
a = -c^(-1) A mod d,     0 <= a < d.
```

Each finite parity word admits precisely this initial residue class. One
can prove this by extending the word one step: a prefix of length `j`
has an odd coefficient `c_j`, so its two lifts modulo `2^(j+1)` give
opposite next parities. Alternatively, reducing the final numerator modulo
`2^j` yields the prefix numerator multiplied by an odd power of three;
integrality at the endpoint therefore implies every prefix integrality.
For the branch `(3^b n+b)/2`, integrality is exactly the parity requirement
`n mod 2=b`.

Choose the positive representative `n=a` when `a>0`, and `n=d` when
`a=0`. Its first `ell` genuine shortcut Collatz parities recover `w`.
Equal codes therefore give equal words. This proof also establishes that
every word is realized by positive integers; it does not assert a common
positive integer realizing arbitrary different infinite words. QED.

At fixed `(ell,s)`, there are consequently exactly `binomial(ell,s)`
different values of `D_w`. The norm alone without its context is not
injective: the distinct one-letter words `0` and `1` both have `D=-1`.

## 4. Composition is an arithmetic of retained relations

Polarization gives the exact law

```
D_uv = c_v^2 D_u + d_u^2 D_v + c_v d_u B(eta_u,eta_v),
B(eta_u,eta_v) = (t_u t_v - 5 k_u k_v)/2.
```

This defines composition directly on valid norm codes: recover each
positive `t` from its code, use the displayed integer expression, and add
the lengths and odd counts. The numerator in the bilinear expression is
even because `t_w` and `k_w` have the same parity. Associativity follows
from the displayed affine composition, and the lossless theorem shows
that the resulting code represents exactly the chronological concatenation.

For appending one bit, the equivalent linear recursion is particularly
small:

```
b=0: (t,k,d) -> (t+d,   k-d,   2d),
b=1: (t,k,d) -> (3t+d,  3k+d,  2d),
initial: (t,k,d) = (0,0,1).
```

The mixed term is not optional: it is what distinguishes composition of
relations from the separate accumulation of their norms.

The following examples are exposed symbolic witnesses, not outcomes of a
blind experiment:

| Word | c | d | A | (U,V) | D |
|---|---:|---:|---:|---|---:|
| 01 | 3 | 4 | 2 | (3,2) | 5 |
| 10 | 3 | 4 | 1 | (2,1) | 1 |
| 110 | 9 | 8 | 5 | (4,5) | 19 |
| 101 | 9 | 8 | 7 | (6,7) | 41 |
| 011 | 9 | 8 | 10 | (9,10) | 89 |

Thus equal length, equal numbers of odd/even steps and equal parity of
the odd count do not determine the relation norm. Conversely, adding that
norm recovers every position of the steps under the declared context.

## 5. Repetition and the exceptional-prime norm

For a nonempty word, `c != d`. Put

```
U_r(c,d) = (c^r-d^r)/(c-d) = sum_(j=0)^(r-1) c^(r-1-j) d^j.
```

The `r`-fold repetition has

```
eta_(w^r) = U_r(c,d) eta_w,
D_(w^r) = U_r(c,d)^2 D_w.
```

This follows by induction from concatenation. The rational fixed point of
the scalar affine map is `n_*=-A/(c-d)`, and

```
W(n_*) = D_w/(c-d)^2.
```

For `110`, this gives `n_*=-5` and `D=19`. The same relation norm occurs
in the exact prime-return determinants in [RETURN.md](RETURN.md). The
prime exceptions are therefore tied to an explicitly stated affine word,
not to a numerical fit or a generic supply of available primes.

## 6. Scope of the transfer

The usual finite parity-cylinder correspondence is established Collatz
arithmetic. A primary reference is D. J. Bernstein and J. C. Lagarias,
*The 3x+1 conjugacy map*, Canadian Journal of Mathematics 48 (1996),
1154-1169, equations (1.5)-(1.6),
<https://doi.org/10.4153/CJM-1996-060-x>. The elementary proof above is
sufficient for the finite use made here.

The additional presentation is the norm code and its exact bilinear
composition in `Z[phi]`. We make no priority claim. Encoding an arbitrarily
long supplied word in a growing integer is not an endogenous memory
construction, an increase in TIL type order, a finite-capacity archive,
or a mechanism for selecting the next bit of one fixed positive orbit.
Those are different assertions. [CLOSURE.md](CLOSURE.md) states precisely
when a norm alone can drive an update; [SUPPORT.md](SUPPORT.md) separates
unlimited arithmetic primes from a proved bound on a fixed orbit.
