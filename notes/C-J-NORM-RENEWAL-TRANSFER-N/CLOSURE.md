# Exact norm closure, polarized references and their limits

**NON-CANONICAL / NO AUTHORITY.** Candidate `C-J-NORM-RENEWAL-TRANSFER-N`.
Owner: A. M. Thorn / Codex-Norm-Renewal-20261130.
Claim: <https://github.com/mathorn1973/twist-j/issues/2175>.
PUBLIC comparison basis: `43831646f7fc4b099a17ddb2897046ac69d4339b`.
Placement: NOT_APPLICABLE, pure arithmetic; no physical layer lift.

**Status: candidate-T, explicit symbolic proofs.** This document contains
no numerical run, finite audit count or independent external confirmation.
The complete classes stated below are mathematical classes with their
hypotheses displayed. No extra compatibility condition is adopted as a
physical law.

## 1. Typed norms and the question of closure

Let E/F be a quadratic field extension of characteristic zero. Write

$$\bar z=\iota(z),\qquad T(z)=z+\bar z,\qquad N(z)=z\bar z,$$

and use the symmetric bilinear form

$$B(z,w)=T(z\bar w)=N(z+w)-N(z)-N(w). \tag{1}$$

The form B is nondegenerate. In particular, if `B(z,w)=0` for every z,
then taking z=w gives `2N(w)=0`, whence w=0.

A map f:E->E will be called **norm-autonomous** here precisely when there
exists a set map `g:N(E)->F` such that

$$N(f(z))=g(N(z))\quad\hbox{for every }z\in E. \tag{2}$$

The function g is not assumed polynomial, continuous or linear. Thus a
failure of (2) is a failure of any deterministic update from this single
norm observation, not just of a proposed polynomial update.

For the golden quadratic layer we use

$$E=\mathbb Q(\varphi),\qquad
\varphi^2=\varphi+1,\qquad
\bar\varphi=1-\varphi,\qquad N(\varphi)=-1.$$

Its completion at two is `Q_2(sqrt(5))`; the same displayed formulas apply
there. This lower norm differs from the upper Hermitian norm
`h(x)=x*c(x)` on `K=Q(j)`, where `c(j)=j^-1`. In particular, the upper
norm of a real element y is y squared, not its lower norm N(y).

## 2. Complete classification for affine maps

**Theorem.** Let `f(z)=L(z)+eta`, where L is F-linear and eta belongs to E.
Then (2) holds if and only if f belongs to one of these complete classes:

1. a constant map;
2. `f(z)=a*z`, with `a in E` nonzero;
3. `f(z)=a*bar(z)`, with `a in E` nonzero.

For the last two classes the induced norm update is multiplication by
N(a). No nonconstant member has a nonzero translation eta.

### Proof

Write `E=F(w)`, `w^2=D`, where D is a nonsquare in F. Then
`N(x+y*w)=x^2-D*y^2`. The quadratic form `Q(z)=N(L(z))` has a unique
expression

$$Q(x+yw)=A x^2+2Cxy+H y^2.$$

First suppose Q is constant on every fibre of N. Conjugation changes
y to -y and preserves N, so C=0. For every t in F, the element

$$v_t=\frac{1+tw}{1-tw}
=\frac{1+Dt^2}{1-Dt^2}+\frac{2t}{1-Dt^2}w$$

has norm one. Its denominator cannot vanish, since D is a nonsquare.
The equality `Q(v_t)=Q(1)=A` gives

$$A(1+Dt^2)^2+4Ht^2=A(1-Dt^2)^2.$$

Hence `H=-AD`, and therefore

$$N(L(z))=A N(z). \tag{3}$$

If A=0, anisotropy of the field norm implies L=0. If A is nonzero, L is
injective and hence bijective. Put a=L(1), so N(a)=A, and define
`M(z)=a^-1 L(z)`. Then M(1)=1 and M preserves N, hence also its
polarization B. Writing `M(w)=u+v*w`, the equality
`B(1,M(w))=B(1,w)=0` gives u=0. Norm preservation gives v squared equal
to one. Thus M is either the identity or conjugation, proving the
classification of L.

Now allow eta. Comparing z and -z in (2) yields

$$0=N(Lz+\eta)-N(-Lz+\eta)=2B(Lz,\eta). \tag{4}$$

Consequently `N(Lz)=g(Nz)-N(eta)` is itself constant on norm fibres.
The preceding classification applies. If L=0 the map is constant. In
every other case L is onto, so (4) and nondegeneracy of B force eta=0.
Conversely all three stated classes plainly satisfy (2). This completes
the proof without a regularity assumption on g.

The field hypothesis matters. This theorem is not stated for a split
quadratic algebra, whose norm has nonzero isotropic vectors, nor for an
arbitrary nonlinear map or a restricted subset of E.

## 3. The exact missing observation for a fixed affine block

For scalar `c,d in F`, with d nonzero, and fixed `eta in E`, consider

$$z'=\frac{cz+\eta}{d}.$$

Set

$$N=N(z),\qquad R=B(z,\eta),\qquad D=N(\eta).$$

Direct polarization gives the closed system

$$\boxed{
N'=\frac{c^2N+cR+D}{d^2},\qquad
R'=\frac{cR+2D}{d}.
} \tag{5}$$

The coefficient D is constant for repeated applications of this fixed
block. The term R is precisely the cross term omitted by a norm-only
description. For `c*eta` nonzero the theorem above proves that a single
norm observation cannot replace (N,R) on all of E.

This pair has an exact equality relation. If eta is nonzero, put
`w=z/eta`. Then

$$N(w)=N(z)/D,\qquad T(w)=R/D.$$

The trace and norm determine the roots of
`X^2-T(w)*X+N(w)`, so (N,R) determines z exactly up to

$$z\longleftrightarrow \frac{\eta}{\bar\eta}\bar z. \tag{6}$$

This reflection commutes with the displayed affine block. Thus (5) is an
exact quotient dynamics, with the entire remaining ambiguity identified.
It is not asserted to recover the oriented state. Nor is the same
two-component reading with fixed eta automatically sufficient when the
next translation is changed to an unrelated eta.

## 4. Two fixed references in the golden layer

Choose the fixed references

$$\eta_0=\varphi,\qquad \eta_1=\bar\varphi.$$

They form an integral basis of `Z[phi]`. Their polarized Gram matrix is

$$G=\begin{pmatrix}
B(\eta_0,\eta_0)&B(\eta_0,\eta_1)\\
B(\eta_1,\eta_0)&B(\eta_1,\eta_1)
\end{pmatrix}
=\begin{pmatrix}-2&3\\3&-2\end{pmatrix},\qquad \det G=-5. \tag{7}$$

Indeed the diagonal entries are `2N(phi)=-2`, while the off-diagonal
entry is `T(phi^2)=3`.

For `z=U*phi+V*bar(phi)`, define two fixed readings

$$R_0=B(z,\varphi),\qquad R_1=B(z,\bar\varphi).$$

Then

$$R_0=-2U+3V,\qquad R_1=3U-2V,$$

and the exact inverse and norm are

$$\boxed{
U=\frac{2R_0+3R_1}{5},\qquad
V=\frac{3R_0+2R_1}{5},\qquad
N(z)=\frac{R_0^2+3R_0R_1+R_1^2}{5}.
} \tag{8}$$

Thus these two fixed linear readings recover the entire oriented state.
The norm is redundant once they are known. On the global integral
lattice, the exact image consists of integer pairs satisfying
`R0=R1 mod5`, and has index five. Modulo `2^k`, five is invertible, so
the two readings recover z at the same precision, for every k. At five
the determinant is not a unit; no same-precision inverse at that prime
is claimed. This distinction is the actual arithmetic role of five in
this reference system.

For the word relation `eta_w=A-k*phi` in [WORD.md](WORD.md), these same
readings are

$$R_0(\eta_w)=A+2k=\frac{t+5k}{2},\qquad
R_1(\eta_w)=A-3k=\frac{t-5k}{2}.$$

Thus the word code `(ell,s,D)` recovers `k=3^s-2^ell` and the positive
`t=sqrt(4D+5k^2)`, and therefore recovers both oriented readings directly.
This connects the word code and the reference chart within the same
quadratic carrier; no change of algebraic or construction order is involved.

The readings can also be written as

$$R_i=N(z+\eta_i)-N(z)-N(\eta_i).$$

If they are obtained from raw norm measurements, they share the baseline
N(z). Equation (8) is not a statement that two unspecified norm values
recover an arbitrary quadratic state.

### Varying translations

Let the next block have `eta=U*phi+V*bar(phi)`. With

$$D=-U^2+3UV-V^2,$$

the same two fixed references give the complete update

$$\boxed{
\begin{aligned}
R_0'&=\frac{cR_0-2U+3V}{d},\\
R_1'&=\frac{cR_1+3U-2V}{d},\\
N'&=\frac{c^2N+c(UR_0+VR_1)+D}{d^2}.
\end{aligned}
} \tag{9}$$

Unlike (5), the references in (9) remain fixed while the block changes.
This is just the original affine dynamics in an explicitly invertible
observation coordinate system. It is not an enlargement of the carrier.

## 5. Actual shortcut steps and the positive affine line

Let

$$S(n)=\frac{3^b n+b}{2},\qquad b=n\bmod2,$$

with b in {0,1}, and put `z=n+phi`. Then

$$\boxed{2z'=3^b z+\eta_b,\qquad
\eta_0=\varphi,\quad\eta_1=\bar\varphi.} \tag{10}$$

In this line the readings and norm are

$$R_0=n-2,\qquad R_1=n+3,\qquad
W(n)=N(n+\varphi)=n^2+n-1. \tag{11}$$

In particular `R1-R0=5`. Equation (9) specializes to

| b | R0 after the step | R1 after the step |
|---|---|---|
| 0 | `(R0-2)/2` | `(R1+3)/2` |
| 1 | `(3R0+3)/2` | `(3R1-2)/2` |

The norm equation is

$$\boxed{4W(S(n))=3^{2b}W(n)+3^b R_b-1.} \tag{12}$$

For a general actual word with `F(n)=(cn+A)/d`, the translated argument
is `(cz+eta)/d`, with `eta=A-(c-d)*phi`. Equations (5) and (9) apply
directly. The admissible positive cone, word composition and recovery of
the word from its norm at fixed length and number of odd steps are proved
separately in [WORD.md](WORD.md). No chronology classification is assumed
for arbitrary affine coefficients here.

### A necessary domain distinction

For positive ordinary integers, W is strictly increasing:

$$W(n+1)-W(n)=2n+2>0.$$

It therefore determines n, with the exact inverse on its image

$$n=\frac{\sqrt{4W(n)+5}-1}{2}. \tag{13}$$

Consequently an autonomous update of W exists on this restricted positive
image: first recover n by (13), then apply S and W. The classification in
Section 2 does not prohibit it, since that classification quantifies over
the whole quadratic field. Calling W information-losing on this positive
affine line would be incorrect. Equally, this set-theoretic reconstruction
does not supply a descent inequality or prove Collatz convergence.

## 6. Complete two-adic fibres of W and the missing parity

The precise statement changes on `Z_2` or on finite residue rings.

**Theorem.** Every odd `w in Z_2` has exactly two preimages under W. They
are `n` and `-n-1`, one even and one odd. Modulo `2^k`, every odd value
likewise has exactly two preimages, one of each parity. The pair
`(W(n) mod2^k, n mod2)` determines `n mod2^k` exactly.

### Proof

The identity

$$W(a)-W(b)=(a-b)(a+b+1) \tag{14}$$

shows that W preserves the valuation of differences between inputs of
the same parity. Hence it is injective on each parity branch modulo
`2^k`. Each branch has `2^(k-1)` elements, exactly the number of odd
residues; both branches therefore map bijectively to those residues.
These compatible bijections give the assertion on `Z_2`. Finally
`W(-n-1)=W(n)`, and the two arguments have opposite parity, so these
are exactly the two preimages.

This is a complete fibre calculation on the specified affine line. It
does not assert a corresponding two-element fibre for the full quadratic
norm on `Z_2[phi]`.

### Exactly when the next norm distinguishes the two preimages

Choose the even member `n=2u` of a fibre. Then

$$S(n)=u,\qquad S(-n-1)=-3u-1,$$

and direct substitution gives

$$\boxed{W(S(-n-1))-W(S(n))=n(2n+1).} \tag{15}$$

This vanishes only at n=0 in `Z_2`, since `2n+1` is a unit. Thus the
pair of exact successive readings

$$\bigl(W(n),W(S(n))\bigr)$$

determines n everywhere except for the single pair `{0,-1}`. Both of
those states are fixed under S and have W=-1 forever. This is an exact
all-input equality classification, not a finite-run observation.

For any other fibre, writing `w=W(n)`, equation (15) yields the exact
precision of its ambiguity:

$$\boxed{
v_2\!\left(W(S(-n-1))-W(S(n))\right)=v_2(w+1).
} \tag{16}$$

Indeed `w+1=n(n+1)`, and n is even. An exact current w together with the
next norm modulo `2^m` distinguishes the two branches precisely when
`m>v_2(w+1)`. There is no uniform finite m over all nonexceptional fibres.

### Finite precision still loses parity among positive inputs

For every `k>=2`, the positive integers

$$n=1,\qquad m=2^k-2$$

have opposite parity and satisfy `W(n)=W(m) mod2^k`. For `k>=3` their
next norm readings already differ modulo four: `W(S(1))=5=1 mod4`,
whereas `S(m)=2^(k-1)-1=3 mod4` and `W(S(m))=3 mod4`.

Thus arbitrarily accurate finite norm values, without the branch bit,
do not uniformly determine even the next norm modulo four, despite
the exact injectivity on positive integers. There is no contradiction:
exact equality and equality to a fixed precision are different claims.

With parity supplied, an input norm modulo `2^(k+1)` determines the next
norm modulo `2^k`. One extra input digit is in general needed. For
`k>=2`, take inputs n and `n+2^k` of the same parity. Their S images
differ by `3^b*2^(k-1)`, and those images still have the same parity.
Equation (14) then makes their next norm difference have valuation exactly
k-1. This establishes the uniform precision limitation directly.

## 7. The predecessor's mixed family does not close under h

This section uses precisely the ring, residue section and family of
[the predecessor DYNAMICS.md](https://github.com/mathorn1973/twist-j/blob/e7b82ade9bb9577a7309f5d24efa0c119886ac7c/notes/C-J-RELATION-TOWER-N/DYNAMICS.md).
Let

$$O=\mathbb Z[j],\quad \Phi_5(j)=0,\quad
\sigma(j)=j^2,\quad c=\sigma^2,\quad
\delta(x)=\frac{\sigma x-x^2}{2}.$$

The section consists of zero, the five roots and the ten sums of two
distinct roots. Write r for the section representative of `x mod2`.
For every integer gamma,

$$F_\gamma(x)=\delta(x)+\frac{(x+r)^2}{2}+\gamma\delta(r). \tag{17}$$

All members have the same scalar shortcut restriction and the declared
Galois and fifth-root phase covariances, but their mixed values differ.
No scalar law or those covariances select gamma. Requiring an autonomous
upper-norm update cannot select a member either: none exists.

### A global counterexample with the same complete residue

Put `t=j+j^-1=phi-1`, so `t^2+t=1`, and take

$$x=(1+2j)^2,\qquad
y=(1+2j)(1+2j^{-1})=5+2t.$$

Both are elements of O with the same complete residue 1 modulo two.
Their Hermitian norms are exactly equal:

$$h(x)=h(y)=(5+2t)^2.$$

On this branch every gamma gives

$$F_\gamma(z)=\frac{\sigma z+2z+1}{2}.$$

Directly,

$$F_\gamma(x)=2+4j+6j^2+2j^4,\qquad F_\gamma(y)=7+t,$$

and multiplication by the conjugates gives

$$\boxed{h(F_\gamma x)=28+4t,\qquad
h(F_\gamma y)=50+13t.} \tag{18}$$

They differ by `-22-9t`, which is nonzero. This obstruction holds for
every integer gamma. It survives supplying the full residue branch, and
uses global integral states rather than merely a local inverse or the
elementary sign pair 1,-1.

### Exactly which residue branches permit norm closure

On a fixed branch write

$$F_\gamma(x)=\frac{L_r(x)+a_r}{2},\qquad
L_r=\sigma+2M_r,\qquad
a_r=(1-\gamma)r^2+\gamma\sigma(r), \tag{19}$$

where `M_r(x)=r*x`. The map L_r is `Z_2`-linear and bijective on the
completion `O_2`: composing with sigma inverse gives `I+2M` for an
integral `Z_2`-linear map M, invertible by a convergent geometric series.
No E-linearity of sigma is used or asserted.

Suppose h(F_gamma(x)) depends only on h(x) for all x in the fixed branch.
The inputs x and -x lie in that same branch. Their output norm difference
from (19) is

$$\frac12 T_c\bigl(L_r(x)\overline{a_r}\bigr).$$

It must vanish on the entire coset `r+2O_2`. Subtracting its values at
`r+2u` and r proves `T_c(L_r(u)*bar(a_r))=0` for every u. Since L_r is
onto, take `L_r(u)=a_r` to obtain `2h(a_r)=0`, hence a_r=0.

For a root representative r, `sigma(r)=r^2`, so a_r=r squared is
nonzero. For a sum r=u+v of distinct roots,

$$a_r=uv\left(u/v+v/u+2-2\gamma\right).$$

The quantity `u/v+v/u` is t or `-phi`, both irrational over Q; therefore
a_r is nonzero for every integer gamma. All fifteen nonzero branches
are excluded. The remaining branch r=0 does close:

$$\boxed{h(F_\gamma(x))=\kappa(h(x))/4\quad(x\in2O_2),} \tag{20}$$

where kappa is sigma restricted to the real quadratic layer. This proves
the complete branch classification within the declared family.

This classification is separate from Section 2: sigma is not linear over
the fixed real quadratic field. The proof above explicitly uses only
`Z_2`-linearity and the relative trace pairing, so it does not silently
apply an affine theorem outside its hypotheses.

## 8. Comparison with the conservative contact

The public reference is the adopted arithmetic contact described in
[CORE.md](https://github.com/mathorn1973/twist-j/blob/43831646f7fc4b099a17ddb2897046ac69d4339b/canon/CORE.md)
under `RELATIVE-CONTACT-INTEGRAL-LAW`, with its complete construction in
[the contact proof](https://github.com/mathorn1973/twist-j/blob/43831646f7fc4b099a17ddb2897046ac69d4339b/notes/C-J-INTEGRAL-RELATIVE-CONTACT-N/PROOF.md).
It is not identified here with a native-U implementation.

On the admitted domain `x-y in2O`, put `rho=j^2` and

$$x'=\frac{(1+\rho)x+(1-\rho)y}{2},\qquad y'=x+y-x'.$$

For the individual first-slot norm, polarization gives exactly

$$\begin{aligned}
4h(x')={}&(2+\rho+\rho^{-1})h(x)
 +(2-\rho-\rho^{-1})h(y)\\
 &+T_c\!\left((\rho-\rho^{-1})x\bar y\right).
\end{aligned} \tag{21}$$

The cross term changes sign in the other slot, so their total norm is
conserved. Conservation of that sum does not determine the individual
transferred norm. For example the admitted inputs `(2,2j)` and
`(2,2j^-1)` have the same pair of initial slot norms `(4,4)`, whereas
their first output norms are respectively `3+2phi` and `5-2phi` by
(21).

The Hermitian Gram matrix of the two inputs retains the cross term and
transforms by `G' = U*G*U^*` for the displayed contact matrix U. This is
the precise shared algebraic feature with (5) and (9): a diagonal norm
observation omits the polarized relation needed to update a component.
No equality of the contact dynamics and F_gamma or S, no physical energy
identification and no implementation of the reference readings follows.

### Conditional cost of an unscaled scalar encoding

This is a proof-only consequence of the same contact account, not an
additional finite audit domain. For a real element `z=a+b*phi` the contact's
positive rational account is

$$q(z)=\frac{\operatorname{Tr}_{K/\mathbb Q}h(z)}2
      =\operatorname{Tr}_{E/\mathbb Q}(z^2)
      =2N_{E/\mathbb Q}(z)+5b^2.$$

In particular the specified scalar line has the exact identity

$$\boxed{q(n+\phi)=2n^2+2n+3=2W(n)+5.} \tag{22}$$

For the word relation itself, the same positive account is

$$q(\eta_w)=2D_w+5k_w^2=\frac{t_w^2+5k_w^2}{2}.$$

This is a cost for storing that literal algebraic element in a marked slot,
conditional on that encoding. It is not a claim that the contact prepares
the element or implements the word's scalar map.

Suppose a finite closed contact system conserves a finite total account Q,
all slot accounts are nonnegative, and a marked slot contains literally
`n_t+phi` at every readout. Then

$$2W(n_t)+5\le Q,\qquad
n_t\le\left\lfloor\frac{\sqrt{2Q-5}-1}{2}\right\rfloor
\quad(n_t\ge1).$$

An unbounded positive scalar orbit cannot have this unscaled encoding with
fixed Q. Adding auxiliary slots while preserving the same total Q does not
remove this particular obstruction. A different encoding leaves the
hypotheses and needs a separate realization proof. No existence of the
stated encoding, no implementation of S by contacts, and no boundedness of
all scalar Collatz orbits is asserted. The conserved account belongs to the
contact model; importing it into S without such a realization would assume
the missing bridge.

## 9. What a norm ledger preserves

Each exact W(n) on the positive affine line determines its state n. A
least-common-multiple ledger of several such values instead records the
largest prime valuation encountered for each prime. These are different
observations. Even among actual positive shortcut segments of the same
length, the segments `1,2` and `2,1` have the same ledger `lcm(1,5)=5`
and different terminal states. Their next individual W values are also
different. This example concerns recovery of the state and next individual
norm; it is not a claim that their next ledger values differ.

The norm-only obstruction on a full field, the exact positive-line
inverse, the finite-precision branch bit, and the fixed-word encoding in
WORD.md therefore coexist without contradiction. A claimed new resource
must state which one of these observations is actually retained and what
its equality relation is. None of the closure formulas by itself bounds
long-term positive Collatz growth or supplies a new physical law.
