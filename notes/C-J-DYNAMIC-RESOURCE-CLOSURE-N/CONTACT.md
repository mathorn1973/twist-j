# What a fixed contact apparatus must prepare

**NON-CANONICAL / NO AUTHORITY.** Candidate
`C-J-DYNAMIC-RESOURCE-CLOSURE-N`, owner issue
<https://github.com/mathorn1973/twist-j/issues/2177>.
PUBLIC comparison basis:
`43831646f7fc4b099a17ddb2897046ac69d4339b`.

**Status: candidate-T, symbolic proofs only.** No scientific program was
executed to obtain the claims in this file. These are statements about the
supplied integral relative-contact model and the ordinary scalar shortcut
map. They do not identify that model with native U, close an existing
physical owner, or assume a conservative realization of Collatz.

## 1. Frozen apparatus class and the existing residue invariant

Let `O=Z[j]`, `Phi_5(j)=0`, `rho=j^2`, `pi=1-j`, and let
`epsilon:O -> O/(pi)=F_5` be the residue map. Thus `epsilon(j)=1` and,
for `phi=-j^2-j^3`, `epsilon(phi)=3`.

There are N labelled slots. The allowed primitive contacts are exactly

$$C(x,y)=
\begin{cases}
((x+y+\rho(x-y))/2,(x+y-\rho(x-y))/2),&x-y\in2O,\\
(x,y),&x-y\notin2O.
\end{cases}$$

The apparatus is a **fixed finite word** in these total contacts and
whole-slot permutations. The ordered word is independent of the input.
The contact's own admitted/refused branch remains part of each primitive;
it is not replaced by its linear extension. Data-dependent selection of
whole-slot permutations is outside this alphabet. For repeated operation,
one tick applies the same complete word W.

The public `RELATIVE-CONTACT-INTEGRAL-LAW` and
`RELATIVE-CONTACT-FIXED-WORD-RESIDUE-BOUNDARY` already prove the underlying
invariant. On an admitted pair, with `t=(x-y)/2`,

$$x'-x=(\rho-1)t\in(\pi),\qquad
  y'-y=-(\rho-1)t\in(\pi).$$

On refused pairs neither slot changes. Consequently each contact fixes
every **labelled** residue, not merely the residue histogram. Composing
with the fixed slot permutations gives one permutation p of the N labels
such that, for every complete input x,

$$\boxed{\epsilon((Wx)_i)=\epsilon(x_{p(i)})\quad(1\le i\le N).} \tag{1}$$

All input-dependent admission decisions disappear from this residue
equation. In particular,

$$\epsilon((W^t x)_i)=\epsilon(x_{p^t(i)}). \tag{2}$$

The residue invariant is inherited. The following Collatz and preparation
consequences are explicit applications of that existing theorem; no
priority claim is made for them. The source is the
[current Canon](https://github.com/mathorn1973/twist-j/blob/43831646f7fc4b099a17ddb2897046ac69d4339b/canon/CANON.md),
in the two sections named above. The accounts and finite-horizon
preparations in the existing contact work retain their original scope.

## 2. A sharp slot bound for the convergent orbit starting at three

Use the shortcut map

$$S(n)=\begin{cases}n/2,&n\text{ even},\\(3n+1)/2,&n\text{ odd}.
\end{cases}$$

Its positive trajectory from three is exactly

$$n_0,n_1,n_2,n_3,n_4,n_5,\ldots
   =3,5,8,4,2,1,2,1,\ldots. \tag{3}$$

This equality is a symbolic finite calculation followed by the two
identities `S(1)=2`, `S(2)=1`; it is not a reported computer experiment.

**Theorem.** Fix an integer T>=4. Suppose an apparatus in Section 1,
from any supplied complete initial state x, satisfies

$$ (W^t x)_a=n_t+\varphi\qquad(0\le t\le T) \tag{4}$$

in one fixed marked slot a. Then

$$\boxed{N\ge T+1.} \tag{5}$$

This bound holds for arbitrary initial stock, arbitrary values and retained
remainders in every other slot, any length of W, and every actual
admission/refusal history. No bound on the initial trace account is needed.

**Proof.** The p-cycle containing a has a length r with `1<=r<=N`.
Equation (2) makes the residue of the marked slot r-periodic from time
zero. Subtracting the fixed residue of phi shows that `n_t mod5` must
have this same period wherever both times lie in the required window.
For (3), the value `n_t mod5=3` occurs only at times zero and two.

If r=1, the comparison at times zero and one fails. If r=2, the
comparison at times two and four fails. If `3<=r<=T`, the comparison at
times zero and r fails. Thus r>T, proving (5). In particular no fixed
finite-N apparatus in this class realizes (4) for all future times.

### Sharpness and its precise meaning

For this literal-output problem, the slot bound is sharp. Prepare N=T+1
slots with

$$x_i=n_i+\varphi\qquad(0\le i\le T),$$

and let W be the fixed cyclic whole-slot permutation that moves the next
slot into slot zero at each tick. This is an allowed word in swaps; no
contact is needed. It gives (4) through time T. At time T+1 it returns to
the first stored state and ceases to follow (3).

This is **preloaded history**, not a computation of Collatz from a ready
constant bank. The construction establishes the minimum N in the stated
arbitrary-preparation class; it does not supply an autonomous preparation
procedure, a renewal mechanism, or an implementation for unknown inputs.

The conserved positive account for a literal state is

$$q(n+\varphi)=2n^2+2n+3.$$

The first five costs are `27,63,147,43,15`; their sum is 295. Every
later even time has cost 15 and every later odd time has cost 7. Therefore
the displayed sharp-slot construction has the exact total account

$$\boxed{Q_T=11T+249+2(-1)^T\qquad(T\ge4).} \tag{6}$$

For example the identity gives 295 at T=4 and 302 at T=5. Equation (6)
is the cost of this construction, not a minimum-account theorem. The
lower bound (5) cannot be evaded by increasing Q on fewer slots: it comes
from labelled residue transport, not the number of lattice points below Q.

## 3. The exact binary resolution of a fifth-residue readout

The next statement is scalar arithmetic and does not assume a contact
realization.

**Theorem.** For every t>=1, the function

$$n\longmapsto S^t(n)\bmod5\quad(n\ge1)$$

factors through the pair `(n mod5,n mod2^t)`. Among pairs
`(n mod5,n mod2^r)` with integer r>=0, the least universally sufficient
binary resolution is exactly r=t.

**Sufficiency.** The first t parity bits are determined by `n mod2^t`.
To see this directly, two inputs differing by a multiple of `2^t` have
the same first parity. After one equal-parity step their difference is
`3^b/2` times the old difference and hence divisible by `2^(t-1)`.
Induction gives all t common parity bits. If their chronological word has
s odd steps and affine constant A, then

$$2^tS^t(n)=3^s n+A.$$

Since 2 is a unit modulo five, the displayed two residues determine the
output modulo five.

**Necessity.** For any `r<t`, choose the positive inputs

$$n=2^{t-1},\qquad m=6\,2^{t-1}.$$

They have the same residues modulo five and modulo `2^r`, because
`m-n=5*2^(t-1)`. The first t-1 steps are even for both and leave 1 and
6 respectively. Their next values are

$$\boxed{S^t(n)=2,\qquad S^t(m)=3,} \tag{7}$$

which differ modulo five. Thus no such pair at resolution r<t determines
the desired readout. This establishes a sharp uniform resolution claim,
not an entropy lower bound for an individual input or a count of the
number of prepared slots.

### Consequence for every fixed contact program

Let an initial preparation `P:Z_{>0}->O^N` satisfy the exact condition

$$n\equiv m\pmod5,\quad n\equiv m\pmod{2^r}
  \ \Longrightarrow\
  \epsilon(P(n))=\epsilon(P(m))\quad\text{coordinatewise}. \tag{8}$$

It may otherwise have arbitrary n-dependent size and arbitrarily large
trace account. A fixed contact/permutation program V, including a program
chosen in advance specifically for the readout time t, cannot satisfy

$$ (VP(n))_a=S^t(n)+\varphi\quad\text{for every }n\ge1 \tag{9}$$

when t>r. Indeed the two inputs in (7) have identical complete prepared
residue vectors by (8), so (1) gives identical output residues; (9) would
require the distinct residues of `2+phi` and `3+phi`.

This is a necessary preparation-resolution condition for the fixed
alphabet. Having r=t does not prove that the contacts realize (9).
The program cannot manufacture the required fifth-residue distinction
from coordinates whose complete residues have already identified these
two inputs.

## 4. Polynomial common preparations already fail at one step

Condition (8) holds with r=0 for any preparation whose complete residues
depend only on `n mod5`. In particular it holds for every tuple of
polynomials in n with coefficients in O, regardless of degree and with
arbitrary fixed common auxiliary constants. Polynomial congruence follows
from `5 in(pi)`.

Consequently no finite fixed contact/permutation word sends any such
preparation to the literal output `S(n)+phi` for all positive integers n.
The smallest witness used above is already

$$n=1,\quad m=6,\quad S(1)=2,\quad S(6)=3.$$

The complete polynomial preparations of 1 and 6 agree modulo pi, whereas
the desired output residues do not. Additional polynomial stock and
retained remainders do not repair this contradiction. Nonpolynomial
preparations which already distinguish the relevant parity branches in
their residues, variable-time readings, and controlled permutation
selection lie outside this theorem.

This application is stronger than an account-growth obstruction in this
particular universal-input class: even unlimited n-dependent polynomial
funding fails to supply the missing residue distinction.

## 5. A separate literal funding requirement for one odd step

For completeness, the literal account identifies another independent
restriction. Direct substitution gives

$$q(S(n)+\varphi)-q(n+\varphi)=
\begin{cases}
-n(3n+2)/2,&n\text{ even},\\
(n+1)(5n+3)/2,&n\text{ odd}.
\end{cases} \tag{10}$$

Suppose the initial marked slot contains `n+phi`, and the sum of the
accounts in all other slots is B(n). If an account-preserving transition
places `S(n)+phi` in a marked slot, nonnegativity of all final slot
accounts requires, for odd n,

$$\boxed{B(n)\ge (n+1)(5n+3)/2.} \tag{11}$$

Thus no finite common bank, independent of n, funds one literal shortcut
step for every positive odd n. This is only a necessary condition;
meeting it does not imply admission, preservation of the full Hermitian
account and sum, or realizability by the allowed contact word. Allowing
an n-dependent bank evades (11)'s common-bank corollary but does not evade
the residue obstruction of Section 4 when that bank remains polynomial.

## 6. A positive two-contact transfer into the next ramified layer

The preceding obstructions concern literal output slots or readers which
factor through their first residues. The allowed contact itself can write
parity information into a relation visible one ramified layer higher.
Here is an exact construction on the same four-slot carrier, with no
trajectory table or precomputed Collatz value in its preparation.

Put

$$\delta=1-\rho=1-j^2=\pi(1+j).$$

The factor `1+j` is a unit: its inverse is `-j-j^3`, since their product
is `-j-j^2-j^3-j^4=1`. Thus `(delta)=(pi)` as ideals.

For every integer n, prepare the affine tuple

$$\boxed{P(n)=(n,0,n,1)\in O^4,} \tag{12}$$

and apply the two disjoint total contacts `C_12` and `C_34`. Their order
does not matter. Write the actual output as `Z=(a,v,c,w)`. If
`n=2u+b`, with `u in Z` and `b in {0,1}`, the complete output is

$$\boxed{
\begin{array}{c|c}
b&Z\\\hline
0&(Ju,\delta u,2u,1)\\
1&(2u+1,0,1+Ju,1+\delta u).
\end{array}} \tag{13}$$

**Proof.** When n is even, the pair `(n,0)` admits and `(n,1)` refuses.
The admitted half-difference is u, giving the first row. When n is odd,
the first pair refuses and the second admits with half-difference u and
midpoint `u+1`, giving the second row. These are exactly the declared
total primitives, including their refusal rule. The proof works for
negative integers as well as positive ones. It is not a simulation or
an extrapolation from a bounded search.

### Fixed linear readings and an equivalent quadratic presentation

Define the following fixed K-linear readings of the four output
coordinates, where `K=Q(j)`:

$$\begin{aligned}
\nu&=a+v,\\
r&=(c+w)-(a+v),\\
U&=\frac{v+w-r}{\delta},\\
B&=\nu-2U.
\end{aligned} \tag{14}$$

On the complete prepared output family (13), both pair sums are
conserved, so `nu=n` and `r=1`. The two rows then give, exactly,

$$\boxed{U=u=\lfloor n/2\rfloor,\qquad B=b=n\bmod2.} \tag{15}$$

In particular the quotient in (14) lies in Z on this image. The
reference r is the actual difference of the two pair sums; the unit
offset in (12) is included in the preparation and its account. There
is no uncounted extra slot or externally changing reference.
The division is exact integer arithmetic on this image: explicitly

$$\delta^{-1}=\frac{2-j+j^2-2j^3}{5},$$

as multiplication by `1-j^2` makes the numerator equal to five. Thus
U may be obtained by fixed integral multiplication followed by exact
coefficientwise division by five. No numerical approximation is used.

The fixed homogeneous quadratic reading

$$\boxed{\mathcal S(Z)=Ur+2B(U+r)} \tag{16}$$

satisfies `mathcal S(Z)=S(n)`. If b=0 it gives u; if b=1 it gives
`3u+2=(3n+1)/2`. Thus two actual conservative contacts, followed by
the displayed fixed algebraic readings, recover the quotient, parity
and one shortcut step for every integer input. A linear reading of
the affine preparation alone cannot produce the alternating parity;
the nonlinearity used here is the contact's independently specified
admission/refusal rule.

The quadratic degree is not necessary for the scalar observation. On
the same prepared output family, the fixed K-linear reading

$$\boxed{L(Z)=2\nu-\frac{3v+w-r}{\delta}} \tag{16a}$$

also equals S(n). For even n, `3v+w-r=3delta*u` and `nu=2u`,
so L=u. For odd n, `3v+w-r=delta*u` and `nu=2u+1`, so
`L=3u+2`. Thus `L(Z)=mathcal S(Z)` on the complete family (13),
not on all of `K^4`. The branch-separated coordinates already retain
`v/delta=(1-b)u` and `(w-r)/delta=bu`; the product information is
present before the scalar reading. No intrinsic requirement of a
quadratic scalar reader, or obstruction to a linear reader, follows
from (16).

Equations (16) and (16a) are mathematical observations of the reached
complete state. They provide no additional gate, feedback law, or claim that
the scalar value is physically written into another slot. In particular
the missing preparation of `(S(n),0,S(n),1)` for a second application
is not provided by either reading.
The preparation and reader are explicitly chosen for this arithmetic
task; no unique physical selection or minimum contact/slot count is
asserted for this one-step construction.
In fact the two disjoint contacts commute and each has fifth power
the identity, so repeating their complete word on the same preparation
has period dividing five. It does not iterate either scalar reader.

### Exactly which ramified layer carries the new distinction

**Theorem.** On the output family (13), the complete four-slot residue
modulo `pi^2` determines `U mod5`, the exact bit B, and `S(n) mod5`.
The complete residue modulo pi does not determine any of these three
readings uniformly over positive n. Thus two ramified layers are
necessary and sufficient for these particular finite readouts.

**Proof of sufficiency.** Equation (14) gives nu and r modulo pi
from the output residues. Its numerator `v+w-r` lies in `(delta)=(pi)`
on the family. Knowing it modulo `pi^2` determines its quotient by
delta modulo pi: changing a representative by an element of `pi^2 O`
changes the quotient by an element of `pi O`, since `delta/pi` is a
unit. This yields `U modpi`, which for an integer U is `U mod5`.
Then `B=nu-2U modpi` is known. Because the actual integer B is either
zero or one, its F_5 residue identifies the exact bit. With `r=1`,
equation (16) gives `S(n) mod5`.

**Proof of necessity.** Inputs n=1 and n=6 have coordinatewise equal
preparations modulo pi, and their complete outputs have equal first
residues by (1). More explicitly they are

$$Z(1)=(1,0,1,1),\qquad Z(6)=(3J,3\delta,6,1),$$

which both reduce to `(1,0,1,1)` in `F_5^4`. Yet their quotient
readings are respectively 0 and 3 modulo five, their bits are 1 and
0, and their shortcut outputs are 2 and 3 modulo five. This proves
failure at the first layer. The second coordinate `3delta` has
pi-adic valuation exactly one and is therefore already distinguishable
at the second layer.

The exact unbounded integers U and S(n) require the full output, not
just `O/(pi^2)`. The two-layer assertion concerns exactly the finite
readouts specified above. No claim is made about a uniform finite
precision for the whole scalar state.

### Conserved accounts and the missing continuation

The supplied input has complete sum, Hermitian account and half-trace
account

$$\boxed{\Sigma=2n+1,\qquad H=2n^2+1,\qquad Q=4n^2+2.} \tag{17}$$

Each contact preserves all three and all labelled first residues. The
second copy of n is part of the preparation and costs `2n^2`; it is
not a freely prepared copy. The unit reference contributes account two.
All output coordinates, including the refused pair, remain in the
complete state. No reset or removal of a remainder is used.

### A uniform account bound for this actual linear reader

The bound needed for an amplitude-based reading can itself be proved
for (16a). This is distinct from constructing an all-time transition
which realizes that reading.

Put `g=1/delta`. Because `r=c+w-a-v`, equation (16a) simplifies to

$$L(Z)=\ell_1a+\ell_2v+\ell_3c+\ell_4w,
\qquad \ell=(2-g,\ 2-4g,\ g,\ 0). \tag{18}$$

Let `E=Q(phi)` be the real subfield and set

$$t=g\bar g=\frac1{\delta\bar\delta}=\frac1{2+\varphi}
  =\frac{3-\varphi}{5}.$$

One has `g+bar(g)=1`. The three nonzero coefficient norms are
`2+t`, `-4+16t`, and t, so their sum is

$$\begin{aligned}
C&=\sum_i\ell_i\bar\ell_i=-2+18t
   =\frac{44-18\varphi}{5},\\
C^{-1}&=\frac{13+9\varphi}{82},\qquad
\operatorname{Tr}_{E/\mathbb Q}(C^{-1})=\frac{35}{82}.
\end{aligned} \tag{19}$$

The element C is strictly positive in both real embeddings because it
is the sum of these Hermitian norms and g is nonzero. Alternatively,
`t+t'=1` and `tt'=1/5` give `Tr(C)=14` and `N(C)=164/5`, agreeing
with (19).

**Theorem.** For every `Z in K^4` such that `L(Z)=m in Q`,

$$\boxed{Q(Z)\ge\frac{35}{82}m^2,
\qquad m^2\le\frac{82}{35}Q(Z).} \tag{20}$$

**Proof.** Since m is rational and C is fixed by complex conjugation,
expanding squares gives the exact identity in E

$$\sum_i z_i\bar z_i-\frac{m^2}{C}
 =\sum_i\left(z_i-\frac{m\bar\ell_i}{C}\right)
          \overline{\left(z_i-\frac{m\bar\ell_i}{C}\right)}.$$

Take the trace from E to Q. For any vector in `K^4` the right-hand
side has nonnegative trace, since each of the two real embeddings
reads a sum of absolute squares. The left-hand trace is exactly
`Q(Z)-(35/82)m^2`, proving (20).

The constant is sharp on the whole linear-reader domain, including
integral states with nonzero integer outputs. Equality holds at
`z_i=m*bar(ell_i)/C`. All four coefficients `bar(ell_i)/C` belong to
K and have rational coefficient denominators dividing 410, by the
displayed formulas for g and `C^{-1}`. Choosing m=410 therefore gives
one nonzero integer output and all `z_i in O`, with equality in (20).
Integer multiples give further equality states. This does not assert
that these extremizers lie in the prepared family (13), are reachable
from it under the specified contacts, or minimize its preparation cost.

If these four coordinates are selected ports of an infinite-address
state with finite total nonnegative account `Q_total`, their account
is at most `Q_total`. Therefore the same bound

$$|L(Z)|^2\le\frac{82}{35}Q_{\rm total}$$

is independent of every other address and of any history stored there.
It bounds the numerical value of this rational-valued reading even
when the complete state space is infinite.

### A concrete obstruction to reusing the displayed preparation

The account of `P(7)` is 198. Its actual scalar shortcut sequence begins

$$7\longmapsto11\longmapsto17\longmapsto26.$$

These are direct substitutions in S. Any conservative realization
which starts with only the account of `P(7)` and later reads each
scalar value through the same four-port L would have to satisfy
`35*26^2<=82*198` at the fourth displayed value. The two integers are
23660 and 16236, respectively, so this fails. More generally that
prefix requires

$$\boxed{Q_{\rm total}\ge
 \left\lceil\frac{35\cdot26^2}{82}\right\rceil=289.} \tag{21}$$

This is at least 91 above the account of `P(7)`. It is a necessary
bound for any such reader realization, including one with infinitely
many addresses, not an assertion that this much extra stock suffices
or that 289 is the attainable minimum under the contact invariants.
No numerical run is used: the witness is an exact algebraic consequence
of (20). A larger initially supplied bank changes the hypothesis and
is not excluded by this particular witness.

### No uniformly quadratic initial funding for this reader

The same necessary condition has an unbounded family of exact positive
input witnesses. For each k>=1, set `n_0=2^k-1`. Its first k shortcut
steps are all odd and satisfy

$$n_t=3^t2^{k-t}-1\quad(0\le t\le k),\qquad
  n_k=3^k-1.$$

Indeed, for t<k the displayed value is odd, and substituting it into
`(3n_t+1)/2` gives the formula at t+1. Thus any realization which
represents every positive scalar orbit with the same reader L on four
counted selected ports and a conserved total nonnegative account must
have an initial budget satisfying

$$\boxed{Q(2^k-1)\ge\frac{35}{82}(3^k-1)^2
 \qquad(k\ge1).} \tag{22}$$

The inequality needs only the displayed finite prefix, so it does not
assume any orbit is unbounded. Since
`(3^k-1)/(2^k-1)` is unbounded, (22) rules out a uniform initial
budget `Q(n)=O(n^2)` for an all-input realization with this reader.
In particular the affine preparation (12), whose budget is `4n^2+2`,
cannot supply that all-time contract. The conclusion holds even if
unbounded addresses retain the hidden history, and even if the
transition law is enlarged beyond the original two-contact word:
only the uniform reader inequality and conserved positive account
are used. Larger input-dependent initial budgets remain open; no
upper bound on their sufficient size or impossibility for every
finite input-dependent budget is proved.

This construction proves a concrete transfer: a binary divisibility
decision changes a relation in the next ramified layer while every
first residue remains fixed. A fixed division by the known ramified
factor reads that relation, and the scalar shortcut has the fixed
linear reading (16a) as well as the quadratic presentation (16).
The full input distinction was already present and
nu=n remains recoverable; the contact changes where it is readable,
not the amount of information in the complete reversible state.
It does not establish a native reader, an autonomous
preparer, occupied-memory renewal, an indefinite iteration at fixed
account, or a bound on the original scalar trajectory.

## 7. What is and is not decided

The exact conclusions are different and should not be combined into an
unstated general impossibility theorem:

- A fixed repeated contact word with one literal marked readout needs at
  least T+1 slots to display the actual orbit from three through any
  horizon T>=4. The sharp construction prepares the whole prefix.
- A fixed contact program cannot output the t-th scalar iterate uniformly
  from preparations whose entire residue vector has binary resolution
  r<t in the sense of (8). This is a sharp scalar resolution obstruction,
  with no sufficiency claim for contact synthesis.
- Polynomial common preparations fail already at the first step,
  regardless of their funding. A literal single input with common finite
  stock also fails the independent positive-account requirement.
- The same contact alphabet positively realizes a one-step
  quotient/parity record from the affine preparation `(n,0,n,1)`.
  Fixed linear readings recover the quotient, parity and S(n), with
  an equivalent quadratic presentation of the last value on this image;
  the finite parity and fifth-residue outputs require exactly the second
  ramified layer. This is a reached record and mathematical reading,
  with no literal scalar output or next-step preparation supplied.
- The same fixed linear reader has the uniform positive-account bound
  (20), even on an infinite-address extension. The displayed preparation
  alone fails the necessary funding bound for a known prefix from seven;
  (22) also rules out uniform quadratic initial funding for every-input
  continuation with this reader. A general all-time continuation with
  a larger independently supplied bank remains unconstructed.

An arbitrary encoding or a different reader need not preserve the residue
of the literal scalar. An unbounded address set, a variable-time protocol,
or data-dependent permutation controls changes the apparatus contract.
Their preparation, scheduling, address and readout resources must be named
before a bound is transported back to scalar Collatz. The finite fixed
contact word in this file is not the whole class of conservative dynamics.

In particular, an infinite address set can retain a changing history at
fixed finite amplitude account without making the complete state set
finite. The present obstructions do not rule out an all-time realization
on such a carrier with a fixed amplitude-based reader satisfying an
independently proved bound `|R(z)|<=B(Q(z))`, uniform in every address
and hidden history. Equation (20) already supplies such a bound for
the specific reader L. A faithful all-time realization of that kind would provide
a scalar bound even though the complete state is infinite. Its actual
transition law, preparation and occupied continuation must
all be proved without presupposing scalar boundedness. No such
realization is supplied here, and the open possibility is not excluded
by a theorem about finite complete carriers or by the specifically
literal fixed-word class of Section 2.

These results do not prove that Collatz orbits are unbounded or bounded.
Indeed the strongest slot obstruction uses a trajectory which visibly
converges. It identifies a concrete failure of the proposed route from
fixed conservative contact resources to a scalar growth theorem: within
this literal alphabet, even a known transient is not an indefinitely
reusable output on finitely many marked slots.

**Falsifiers at the stated scope:** a fixed word violating (1); an
apparatus satisfying (4) with T>=4 and N<=T; a smaller binary resolution
determining every t-th residue despite (7); a polynomial preparation and
fixed word satisfying (9); or a literal account-preserving odd transition
violating (11); a prepared output violating (13)-(17), a rational-valued
linear reading or funded realization violating (18)-(22), or a failure of
the displayed first/second ramified-layer distinction. A changed
encoding, variable program or supplied
input-dependent routing is a changed hypothesis, not a falsifier of the
fixed-class statements.
