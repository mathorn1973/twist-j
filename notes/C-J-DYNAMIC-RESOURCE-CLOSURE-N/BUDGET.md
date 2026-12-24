# Dynamic resource bounds: a constructive certificate and its finite-control boundary

**NON-CANONICAL / NO AUTHORITY.** Candidate
`C-J-DYNAMIC-RESOURCE-CLOSURE-N`, owner
`Codex-Dynamic-Resource-20261130`, issue #2177.
All propositions and their proofs below have status **candidate-T**.
Placement: NOT_APPLICABLE, ordinary integer arithmetic and finite graphs.
This is a proof-only contribution. No scientific program, numerical search,
verifier import or experimental run was used to produce it.

The supplied shortcut Collatz map and norm are

\[
 S(n)=\begin{cases}n/2,&n\text{ even},\\(3n+1)/2,&n\text{ odd},\end{cases}
 \qquad W(n)=n^2+n-1,\qquad n\ge1.
\]

The question is whether a bound on the future prime-power account can be
derived from one fixed initial input. Merely assuming that account bounded
would assume the desired boundedness of the integer orbit, since
\(n^2\le W(n)\). This note supplies a finite sufficient certificate, proves
why a broad finite-control construction cannot furnish it uniformly, and
shows explicitly that prime renewal occurs during strict descent.
It does not decide the Collatz conjecture or construct a new TWIST-J
physical realization. No mathematical priority claim is made.

## 1. Exact affine words

For a chronological binary word \(w=b_0\cdots b_{\ell-1}\), composing the
two supplied affine branches gives

\[
 F_w(n)=q_w n+\beta_w=\frac{c_w n+A_w}{d_w},
 \quad c_w=3^{\sum b_t},\quad d_w=2^\ell,
\]

\[
 A_w=\sum_{t=0}^{\ell-1}b_t2^t
       3^{\sum_{u=t+1}^{\ell-1}b_u}\ge0.
\]

The formula describes an actual orbit segment only when all its declared
parities are valid. In particular, the all-odd word of length \(L\) is
realized by

\[
 n_0=2^L h-1,\qquad
 S^t(n_0)=3^t2^{L-t}h-1\quad(0\le t\le L),
 \qquad h\ge1.
\tag{1}
\]

For \(t<L\), the right side is a positive odd integer, so this is a
direct proof using the genuine branch rule. Its strict growth is also
explicit. Formula (1) varies the initial input; it is not an infinite
growing trajectory from one fixed positive input.

The finite word formula, the lossless contextual norm code and its exact
composition were already recorded in the immutable predecessor
[WORD.md](https://github.com/mathorn1973/twist-j/blob/68a94c956f140abfab5673691d74aff3b700254e/notes/C-J-NORM-RENEWAL-TRANSFER-N/WORD.md).
The elementary arguments here do not use its finite computations.

## 2. A positive finite certificate for a fixed-input bound

Let \(G=(V,E)\) be a finite directed graph. Each edge \(e:u\to v\)
carries a fixed nonempty parity word, hence fixed positive rational
\(q_e\) and nonnegative rational \(\beta_e\), with

\[
 n'=q_e n+\beta_e.
\]

The graph must come with an independently proved **coverage contract**:
the actual orbit from the declared input has a sequence of marked times
\(0=t_0<t_1<\cdots\), vertices \(v_j\), and edges \(e_j\), such that
the exact actual parity word between \(t_j\) and \(t_{j+1}\) is the word
of \(e_j:v_j\to v_{j+1}\). This is an obligation, not a consequence of
writing down a graph. One way to prove it is to supply state domains,
guards covering each admitted domain, and an exact image-inclusion proof
for each guarded edge, with the input in an initial domain. No finite
integer ceiling is assumed by this contract.

**Proposition B1 [candidate-T].** Suppose the coverage contract holds and
every directed cycle satisfies

\[
 \prod_{e\in C}q_e<1.
\tag{2}
\]

Then positive rational vertex weights \(a_v\) and a rational
\(0<\lambda<1\) can be constructed from the graph alone so that

\[
 a_vq_e\le\lambda a_u\qquad(e:u\to v).
\tag{3}
\]

These give an explicit bound on every state of the actual orbit, and
therefore on all its accumulated norm LCMs.

**Proof.** It is enough to check (2) on the finitely many simple directed
cycles: an arbitrary closed walk decomposes into simple cycles and the
multipliers multiply. Choose a rational \(\lambda\in(0,1)\) such that

\[
 \prod_{e\in C}q_e<\lambda^{|C|}
\]

for every simple cycle. Such a rational exists because finitely many
strict inequalities hold at \(\lambda=1\). This choice can be made
using only rational comparisons: enumerate rational numbers below one
until all the displayed inequalities hold. If the graph has no cycle,
any positive rational less than one is permitted.

Put \(w_e=q_e/\lambda\). For a vertex \(u\), define \(a_u\) as the
maximum product of the \(w_e\) along all directed simple paths starting
at \(u\), including the empty path with product one. This is a maximum
of a finite explicit set of positive rationals. It is also the maximum
over all finite walks starting at \(u\): removing a repeated-vertex
closed part strictly increases its product, since every closed part has
product less than one. Prepending \(e:u\to v\) to a maximizing walk
from \(v\) therefore gives

\[
 a_u\ge(q_e/\lambda)a_v,
\]

which is exactly (3). This checks the direction of the weight inequality.

Let

\[
 H_j=a_{v_j}n_{t_j},\quad
 B=\max_{e:u\to v}a_v\beta_e,\quad
 a_{\min}=\min_v a_v>0.
\]

For a nonempty actual infinite path the edge set is nonempty. Along that
path,

\[
 H_{j+1}\le\lambda H_j+B,
\]

and induction yields

\[
 H_j\le\lambda^jH_0+
       B\frac{1-\lambda^j}{1-\lambda}
 \le C:=\max\{H_0,B/(1-\lambda)\}.
\tag{4}
\]

Consequently the marked states satisfy
\(n_{t_j}\le M:=C/a_{\min}\). To cover the intervening states, list
all prefixes of the finitely many edge words. Write their affine maps
as \(q_{e,r}n+\beta_{e,r}\), including the empty prefix. All their
coefficients are nonnegative. Thus every ordinary shortcut-time state
is bounded by the explicit integer

\[
 N=\left\lfloor
       \max_{e,r}(q_{e,r}M+\beta_{e,r})
     \right\rfloor.
\tag{5}
\]

Since coverage uses nonempty edge words, the marked times tend to infinity
and these prefixes cover the whole orbit. Finally,

\[
 \operatorname{lcm}_{0\le t\le T}W(n_t)
 \ \mid\ \operatorname{lcm}_{1\le n\le N}W(n)
 \qquad\text{for every }T.
\tag{6}
\]

All quantities on the right are finite and derived from the graph and
the initial marked state. No bound on the orbit was assumed. \(\square\)

The conclusion is boundedness and eventual periodicity. To prove entry
into the usual \(1\leftrightarrow2\) cycle, one must additionally
classify the cycles reachable in the finite certified range. Condition
(2) is sufficient, not claimed necessary: state guards can make an
expanding formal graph cycle impossible to repeat.

### A nonempty, infinite-input example of the certificate class

The class is not merely a rewriting of a previously listed finite orbit.
Consider the independently specified invariant set of all positive powers
of two. Use domains

\[
 D_A=\{2^k:k\ge2\},\qquad D_B=\{2\},\qquad D_C=\{1\}.
\]

The exact guarded edges are \(A\to A\) for \(n\ge8\),
\(A\to B\) for \(n=4\), \(B\to C\), and \(C\to B\).
The first three are halving edges with \((q,\beta)=(1/2,0)\);
the last has \((q,\beta)=(3/2,1/2)\).
Coverage follows immediately from the power-of-two definition, without
enumerating that infinite domain. The simple cycles have products
\(1/2\) and \(3/4\), respectively.

For instance \(\lambda=7/8\) and
\((a_A,a_B,a_C)=(4,4,7)\) satisfy every inequality (3), with \(B=2\).
The resulting bound is deliberately loose. Its role is to exhibit an
actual infinite-domain certificate with a proved coverage rule. It is
not a new convergence result for powers of two.

## 3. Why a uniform finite contraction graph cannot cover all inputs

**Proposition B2 [candidate-T].** There is no finite graph of the preceding
kind which both covers the actual trajectories of **all** positive inputs
and has all cycle products strictly less than one, when every edge word
has positive length bounded by a fixed integer \(B_0\).

**Proof.** Let \(m=|V|\). Choose an actual all-odd prefix longer than
\((m+1)B_0\), using (1). Coverage forces at least \(m+1\) consecutive
graph edges wholly inside that prefix. Every one of those edges is an
all-odd word, so its multiplier is
\((3/2)^{\ell_e}>1\). Among the visited vertices there is a repeated
vertex and hence a nonempty directed closed walk with product greater
than one. Decomposing it into simple cycles gives at least one simple
cycle with product greater than one, contradicting (2). \(\square\)

Allowing a fixed finite lookahead does not change this proof: the all-odd
prefix can be chosen longer than that lookahead as well. Allowing a
bounded variable length for each macrostep also does not change it.
The proof does not assume that an expanding formal cycle can repeat
forever from one positive input. Its point is that a finite graph which
forgets the remaining input depth must contain that cycle.

For a **fixed** input, B2 does not rule out a suitable graph with an
independently established coverage contract. The open obligation is to
construct that contract from the input, not to assume that its path
avoids all expanding cycles. An unbounded depth counter or an exact
guard can prohibit repeated traversal of a formal cycle; B2 does not
exclude such a more informative certificate.

## 4. A finite-control obstruction for monotone size heights

Here is a related statement which does not require multiplicative graph
weights. It covers many polynomial or rational height proposals.

Fix a modulus \(M\ge1\), a lookahead length \(r\ge0\), and a finite
control set \(C\). At a marked state \((n,c)\), let the controller
observe

\[
 O_r(n)=(S^j(n)\bmod M)_{0\le j\le r}
\]

and, if desired, the parities in that same fixed window. It chooses a
macrostep length \(1\le h(c,O_r(n))\le B_0\) and a next control
\(f(c,O_r(n))\). The observed integer advances by the actual
\(S^{h(c,O_r(n))}\). The initial control is fixed or depends only on
the same finite residue/lookahead observation. It does not store the
entire initial integer as an unbounded additional state.

For each control value let \(V_c:\mathbb N_{>0}\to\mathbb R\) be
eventually strictly increasing: there is a threshold beyond which
\(x<y\) implies \(V_c(x)<V_c(y)\).

**Proposition B3 [candidate-T].** Such heights cannot satisfy

\[
 V_{c'}(n')\le V_c(n)
\tag{7}
\]

at every marked transition on the actual trajectories of all positive
inputs.

**Proof.** Take

\[
 n_0=M2^L u-1,\qquad u\ge1.
\]

For every \(0\le t<L\), formula (1), with \(h=Mu\), gives an odd
state congruent to \(-1\pmod M\). Provided the lookahead remains
inside this prefix, the controller always sees exactly one observation:
all residues \(-1\) and all parities odd. On that observation it is
a map of the finite set \(C\), with a fixed positive macrostep length
attached to each control state.

After at most \(|C|\) transitions a control state repeats. Choose
\(L>(|C|+1)B_0+r\), so this repetition and all its lookaheads occur
inside the all-odd prefix. Let the repeated control occur at ordinary
times \(a<b\). Its two integer values satisfy

\[
 n_b+1=(3/2)^{b-a}(n_a+1),\qquad n_b>n_a.
\]

The control sequence and these two times are independent of \(u\).
Letting \(u\) grow makes both integers exceed the monotonicity threshold
for the repeated control. Thus \(V_{c_b}(n_b)>V_{c_a}(n_a)\), while
successive applications of (7) give the opposite inequality. This is a
contradiction. \(\square\)

In particular B3 excludes positive-degree polynomial heights with positive
leading coefficient, and rational heights tending to positive infinity,
on every control branch. For a rational function this follows directly
from its leading term: if its numerator degree exceeds its denominator
degree by \(d>0\) and the leading coefficient ratio is \(a>0\),
its derivative is \(ad n^{d-1}(1+O(1/n))>0\) for all sufficiently
large real \(n\). Quasipolynomial heights are covered by adjoining their
fixed residue period to the controller observation modulus.

This is a restricted obstruction. It does not exclude a height with
unbounded arithmetic state, heights with infinitely many size reversals,
an input-dependent unbounded register, an unbounded stopping-time rule,
or a valid decreasing quantity defined only on a separately proved
fixed-input invariant domain. A hypothetical eventual-maximum function
of a convergent orbit would not be licensed as an assumed function here;
constructing and bounding it would be the original unsolved task.

## 5. Prime-power renewal can be large during a single halving

Define

\[
 L_t=\operatorname{lcm}(W(n_0),\ldots,W(n_t)),\qquad
 \Delta_t=L_t/L_{t-1}.
\]

**Proposition B4 [candidate-T].** For every positive even \(n\), if the
account begins at \(n_0=n\), then its first strictly descending step
\(n_1=n/2\) has

\[
 \gcd(W(n),W(n/2))=\gcd(n-3,11),
\]

\[
 \boxed{\Delta_1
   =\frac{W(n/2)}{\gcd(n-3,11)}
   \ge\frac{n^2}{44}.}
\tag{8}
\]

**Proof.** The two integer identities

\[
 4W(n/2)-W(n)=n-3,
 \qquad W(n)=(n-3)(n+4)+11
\]

give the gcd formula, since both norms are odd. The LCM formula gives
the quotient, and \(W(n/2)\ge(n/2)^2\) gives the bound. \(\square\)

For the completely known orbit from \(n_0=2^R\), this gives
\(\Delta_1\ge4^{R-1}/11\), although the integer has just halved and
will continue halving to one. Thus an arbitrarily large increase of the
prime-power account is compatible with immediate strict descent and
known convergence. This is a family of varying initial states, not a
claim of unbounded renewal from one fixed input.

The adjacent gcd identity already occurs in the predecessor
[RETURN.md](https://github.com/mathorn1973/twist-j/blob/68a94c956f140abfab5673691d74aff3b700254e/notes/C-J-NORM-RENEWAL-TRANSFER-N/RETURN.md).
Its use here identifies the resource interpretation that the identity
does and does not support.

## 6. Arbitrarily large new primes in completely descending trajectories

The distinction is not only about raising exponents of old primes.

**Proposition B5 [candidate-T].** For every integer \(h\ge4\), a
positive power-of-two input can be specified whose completely descending
trajectory introduces a prime \(p>h+1\) absent from its initial norm.
Every prime produced by this construction is split in
\(\mathbb Q(\sqrt5)\).

**Proof.** Set \(r=h!\). For every odd prime \(p\le h+1\), the
integer \(p-1\) divides \(r\), and hence

\[
 2^r\equiv1\pmod p,\qquad W(2^r)\equiv1\pmod p.
\]

The first congruence follows from Fermat's elementary theorem; directly,
multiplication by 2 permutes the nonzero residues modulo an odd prime,
and multiplying those residues proves \(2^{p-1}\equiv1\pmod p\).
The prime 2 does not divide \(W(n)\) for any integer \(n\).
Since \(W(2^r)>1\), it therefore has a prime divisor \(p>h+1\).

Choose any such divisor and put

\[
 R=(p-1)(r+1)>r,\qquad n_0=2^R.
\]

Now \(2^R\equiv1\pmod p\), so \(p\nmid W(n_0)\).
After \(R-r\) actual halving steps the orbit reaches \(2^r\), whose
norm is divisible by \(p\). Somewhere on this finite descending segment
there is therefore a first occurrence of \(p\) in the norm account.
The whole orbit continues halving to one and then follows
\(1\leftrightarrow2\).

Finally \(p>5\) and \(p\mid W(2^r)\) imply
\((2^{r+1}+1)^2\equiv5\pmod p\). Equivalently the polynomial of
\(\varphi\) has two distinct roots modulo \(p\), which is exactly
splitting in \(\mathbb Q(\sqrt5)\). \(\square\)

No prime has been selected by an unreported computation: the construction
is an existence proof with exact integer formulas and permits any divisor
of the displayed nonunit. It proves unbounded novelty across an explicit
family of convergent trajectories. It proves no unboundedness for a
single fixed input.

## 7. What the decisive obligation now requires

The positive result B1 gives a precise sufficient mechanism. A successful
fixed-input closure can supply an independently verified affine cover
with contractive cycles, or a more informative certificate which keeps
the exact guards or unbounded counters that prevent growth cycles from
being repeated. It must prove coverage and the needed inequalities from
the supplied rule and input.

B2 and B3 show why discarding that information is substantive: a fixed
finite residue controller with bounded lookahead sees arbitrarily long
growing odd prefixes, even though each such prefix is paid for by a
different input. A finite controller cannot infer the remaining depth of
one actual input merely from its constant local observation.

B4 and B5 show why the norm LCM, by itself, is not a conserved or spent
physical resource. It records arithmetic novelty, including novelty
which arises during known descent. Any transfer of this account to a
TWIST-J finite stock must prove a literal encoding, its actual update,
its complete account and its readout. A mathematical norm factor is not
automatically an occupied material record.

No finite all-future prime enclosure, LCM ceiling or contraction cover has
been derived here for an arbitrary fixed positive Collatz input. That
specific construction remains open. The obstruction statements concern
only their explicitly declared certificate classes, not all possible
proofs or the existing Canon's open physical owners.

## Related literature and ownership

The all-odd prefix obstruction is established background, not a newly
discovered barrier. Polson and Sokolov, *On the Collatz Conjecture:
Martingales, Momentum and Continued Fractions*, edition 1 (2026), state
the fixed-horizon monotone obstruction in Corollary 4.15 and the
finite-residue potential obstruction in Theorem 6.3. Their
[author-maintained results index](https://vsokolov.org/books/collatz/results.html)
identifies both statements. The
[tagged primary source for Theorem 6.3](https://github.com/VadimSokolov/collatz/blob/v1.4.0/book/chapters/ch05c_mmcollatz.tex),
label `thm:ch5c:residue`, exhibits the positive loop at residue minus one
and proves the finite-graph potential criterion. Our proofs are given
in full above for the exact affine, finite-controller and bounded
macrostep contracts used here. We do not claim a complete comparison
with every obstruction in that book or a new version of its results.

The separate TWIST-J owner
[#1861](https://github.com/mathorn1973/twist-j/issues/1861) already covers
odd-head nonautonomy, the obstruction to a proper height depending only
on that head, and arbitrarily long finite sequences of growing complete
blocks. That scope is retained and is not claimed again here. The present
note does not alter any predecessor, contact compiler, prime-return
candidate or Canon owner.
