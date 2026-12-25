# Whole capture-carrier coefficient closure and the uniform raw-reduction boundary

**NON-CANONICAL analytical working result. Mathematical layer L1.**

Authoring identity: A. M. Thorn. No public claim status is assigned. No
scientific verifier or new probe was executed for this note. The arguments
below are exact operator and coefficient arguments, not conclusions from
finite numerical checks.

## 1. Inputs and exact scope

The public authority input is `mathorn1973/twist-j` main commit
`892a0b11089d34e241e1eb76d2c03247022d18e6`, Public Canon v105,
`canon/CANON.md`, section `HOMOGENEOUS-CAPTURE-CURRENT-RECORD`.
Its content commit is `b8cdfd6ea58ae798545bc6000c817147fa0f0dcc` and
its declared Canon SHA-256 is
`73894f331dac3226fe30c86f1ccd893bc2761b0220557e0bfb374d049aa2fa31`.

The comparison input is the reviewed, still non-canonical proposal
`C-SOURCE-PHASE-NATIVE-1` at PR #1739 head
`5ce14091995dfdc0e57fe7b256b72aed6f16ac3e`, in particular its coefficient
ring, raw/Hilbert normalization convention and finite-support native factor.
The proofs below reconstruct their needed coefficient identities directly;
the proposal is not treated as already folded authority.

The present carrier is exactly the v105 one-pair, one-token-or-pulse,
one-receiver coded sector, at the stated synchronized macrostep. It includes
all 26 token/pulse labels and all 26 encoded receiver memory labels, with
arbitrary admitted stationary helpers and references in the Hilbert reading.
It is not an arbitrary-occupation or many-carrier extension. The occupation
coordinates and gates remain the specified model's premises.

Let

\[
t=e^{i\pi/10},\quad \mathcal O=\mathbb Z[t],\quad
i=t^5,\quad \zeta=t^4,\quad \mathcal R=\mathcal O[1/5].
\]

Let \(\mathcal B\) be the declared unnormalized coordinate basis of the
active coded sector: positions, four object coins, arrangement, pulse bank
when present, carrier label and receiver memory label. In particular it is
the coordinate basis \(e_1,\ldots,e_4\), not the normalized \(A,B\)
basis. Put

\[
\mathscr M_{\mathcal O}=\bigoplus_{b\in\mathcal B}\mathcal O b,
\qquad
\mathscr M_{\mathcal R}=\bigoplus_{b\in\mathcal B}\mathcal R b.
\]

These direct sums mean finite support. Matrix coefficients are taken in this
fixed basis. No state-dependent change of lattice or normalization is part
of the statements.

The v105 macrostep before receiver calibration is

\[
U=U_0C,\qquad
U_0=\zeta^{-2}(\Gamma S M_2\otimes I_{\rm tok})
\oplus\zeta^{-2}(\Gamma S M_2\otimes V),
\]

where

\[
M_2=\frac{(I+2iX)\otimes(I+2iX)}5,
\quad
V(k)=\frac15
\begin{pmatrix}
1-4e^{ik}&-2-2e^{ik}\\
2+2e^{-ik}&1-4e^{-ik}
\end{pmatrix}.
\]

The receiver law is
\(U_{\rm rec}=\mathcal T U\mathcal T^*\), where \(\mathcal T\)
is the specified position-dependent exchange of carrier and memory labels.
It is a permutation in \(\mathcal B\), preserves arrangement, and preserves
finite support. Tensor identities on stationary auxiliaries and references
are understood where appropriate.

## 2. Exact closure with optimal common raw denominator

### Statement

The full \(U_{\rm rec}\), including occupied encoded receiver memory, is
a finite-range automorphism of \(\mathscr M_{\mathcal R}\). Its adjoint
also preserves this module. Among subrings of \(\mathbb C\) containing
the specified \(\mathcal O\), \(\mathcal R\) is the minimal coefficient
ring whose full free coordinate module is invariant under this update.

The operator

\[
\mathsf D=25U_{\rm rec}
\]

has coefficients in \(\mathcal O\), preserves finite support, and obeys

\[
\mathsf D^*\mathsf D=\mathsf D\mathsf D^*=625I.
\]

More precisely, for a scalar \(\kappa\in\mathcal O\),

\[
\kappa U_{\rm rec}\mathscr M_{\mathcal O}
 \subseteq\mathscr M_{\mathcal O}
\quad\Longleftrightarrow\quad \kappa\in25\mathcal O.
\tag{1}
\]

Thus 25 is the optimal common scalar denominator in the ideal sense, not
merely an upper bound obtained by multiplying displayed denominators.
The raw map \(\mathsf D\) is injective but not onto
\(\mathscr M_{\mathcal O}\).

### Proof of the cancellation

At each contact and each label, introduce the unnormalized vectors

\[
u=|R=s,r=0;e_2-e_3;y=s,t_j\rangle,
\qquad
v=|R=s,r=0;e_1-e_4;x=s,e_1,p_j\rangle.
\]

Their norms are \(\sqrt2\). The canonical orthonormal contact vectors
are \(\alpha=iu/\sqrt2\), \(\gamma=v/\sqrt2\). The prescribed
rotation is

\[
C\alpha=\frac35\alpha+\frac45\gamma,
\qquad
C\gamma=-\frac45\alpha+\frac35\gamma.
\]

Consequently, with the sum over these mutually orthogonal contact ports,

\[
\mathsf K:=5(C-I)
=\sum_{s,j}\bigl[-uu^*-vv^*-2i(vu^*+uv^*)\bigr].
\tag{2}
\]

All coefficients in (2) lie in \(\mathcal O\). Both factors
\(1/\sqrt2\) have disappeared in the outer products, and their remaining
denominator 2 is canceled by the prescribed contact numerators. The
appearance of \(\sqrt2\) in an orthonormal contact basis therefore does
not require adjoining \(\sqrt2\) to the coordinate coefficient ring.

Let \(\mathsf M\) denote \(M_2\) acting on the object coin in both
arrangements. Directly,

\[
M_2(e_2-e_3)=e_2-e_3,
\qquad M_2(e_1-e_4)=e_1-e_4.
\]

For example, \(X\otimes I+I\otimes X\) annihilates each vector and
\(X\otimes X\) acts as \(-I\), so the numerator
\(I+2i(X\otimes I+I\otimes X)-4X\otimes X\) acts as \(5I\).
It follows that

\[
\mathsf M(C-I)=C-I,\qquad
\mathsf M C=\mathsf M+\mathsf K/5.
\tag{3}
\]

Write \(\mathsf L=I_{\rm tok}\oplus V\), and let
\(\mathsf G=\Gamma S\) act on the object. The two independent free
coin factors commute, so

\[
U=\zeta^{-2}\mathsf G\mathsf L\mathsf M C,
\]

and (3) gives the exact integral factorization

\[
25U=\zeta^{-2}\mathsf G(5\mathsf L)(5\mathsf M+\mathsf K).
\tag{4}
\]

Here \(5\mathsf L=5I_{\rm tok}\oplus(5V)\), \(5\mathsf M\),
\(\mathsf K\), \(\mathsf G\) and its inverse all have integral
cyclotomic coefficients; \(\mathsf G\) is a routed diagonal unit phase.
Every factor is finite range. Conjugating (4) by the label permutation
\(\mathcal T\) proves integrality and locality of \(\mathsf D\).

A naive multiplication of the contact, object and pulse denominators would
give 125. Identity (3) proves that the extra factor 5 is unnecessary. This
cancellation concerns the specified contact vectors and coin; it is not a
general rule for other contact laws.

Unitarity of \(U_{\rm rec}\) proves the Gram identity. Conjugation on
\(\mathcal O\) preserves the ring, so both \(\mathsf D\) and
\(\mathsf D^*\) are integral and local, proving two-sided closure over
\(\mathcal R\).

### Proof of optimality and minimal localization

Take a pulse input away from contact and the receiver edge: for example
object coordinates \((R,r)=(0,2)\), object coin \(e_1\), pulse bank 1
at \(x=10\), arbitrary fixed encoded labels. Contact is inactive.
The output with object \((R,r)=(-1,2)\), coin \(e_1\), the same
pulse position and bank has coefficient

\[
\langle b',U_{\rm rec}b\rangle=\zeta^{-2}/25.
\tag{5}
\]

Indeed the object diagonal coin coefficient and the unshifted pulse
bank-1 coefficient are each \(1/5\). No second path reaches this same
coordinate, and the target relative coordinate is not a contact site.
The half-line label calibration is the identity at these pulse positions.

If \(\kappa U_{\rm rec}\) is integral, (5) forces
\(\kappa\zeta^{-2}/25\in\mathcal O\). Since \(\zeta\) is a
unit, \(\kappa/25\in\mathcal O\). This proves the necessary half
of (1); (4) gives sufficiency. A coefficient ring containing
\(\mathcal O\) and the whole update must likewise contain \(1/25\),
hence \(1/5=5/25\), proving minimality of the localization.

The raw map is injective by its Gram identity. Its inverse on the Hilbert
space is \(\mathsf D^*/625\). The transpose-conjugate of the unit
matrix entry furnished by (5) therefore gives an inverse coefficient
\(\zeta^2/625\) for a basis output. It is not an algebraic integer:
otherwise multiplication by the unit \(\zeta^{-2}\) would make the
rational number \(1/625\) an algebraic integer. That basis output has
no preimage in \(\mathscr M_{\mathcal O}\), proving nonsurjectivity.

## 3. A forced loss in every uniform scalar raw mod-5 reduction

Let either of the two maps used in the source proposal be

\[
\rho_2:\mathcal O\to\mathbb F_5,\quad t\mapsto2,
\qquad
\rho_3:\mathcal O\to\mathbb F_5,\quad t\mapsto3.
\]

Each is well-defined because its argument is a root modulo 5 of
\(\Phi_{20}(t)=t^8-t^6+t^4-t^2+1\). Both send
\(\zeta=t^4\) to 1 and 5 to zero. Apply either map coefficientwise
to integral raw matrices on the same coordinate module.

### Statement

Every scalar \(\kappa\) satisfying (1) has the following property:
the residue of \(\kappa U_{\rm rec}\) has zero token-output block.
Every token input supported away from the contact ports is in its kernel.
In particular the residue has a nontrivial finite-support kernel for both
\(\rho_2\) and \(\rho_3\).

### Proof

The factor \(5\mathsf L\) in (4) is \(5I\) on the token output
arrangement. The subsequent \(\mathsf G\), and the two receiver
calibrations, preserve arrangement and have integral coefficients. Thus
every token-output coefficient of \(\mathsf D\) is a multiple of 5.
This is true for inputs in either arrangement, including pulse-to-token
contact conversion.

For a token basis input \(b\) away from the contact ports,
\(\mathsf Kb=0\). Equation (4) then remains wholly in the token
arrangement, with the common factor 5. Equivalently,

\[
\mathsf D b=25\zeta^{-2}Wb
=5\zeta^{-2}(5W)b\in5\mathscr M_{\mathcal O}.
\]

It follows that \(\overline{\mathsf D}\,\bar b=0\), although
\(\bar b\ne0\). All scalar clearings are
\(\kappa=25a\), and their raw matrices are \(a\mathsf D\), so
the same conclusion holds for every such clearing. No assertion about a
Hilbert norm over \(\mathbb F_5\) is used.

One concrete family is

\[
b_{j,k}=|R=0,r=2,e_1;y=10,t_j\rangle\otimes|d_k\rangle,
\qquad 0\le j,k<26.
\tag{6}
\]

All its elements are distinct nonzero basis states, all have zero reduced
output after one uniformly cleared macrostep, and their genuine complex
outputs remain pairwise orthogonal under \(U_{\rm rec}\). Thus the
loss is in this residue reading, not in the reversible coherent evolution.
It already occurs without an auxiliary reference and cannot be repaired by
claiming preservation of arbitrary references in the unreduced evolution.

### Exact implication for an injective factor

Let \(\bar U_\kappa\) be this reduced raw update. Let \(B\) be any
injective target update; the finite-support four-neighbor operator from
#1739 is one example. Suppose a factor map \(F\), not necessarily
linear, obeys

\[
F\bar U_\kappa=BF.
\tag{7}
\]

For two states \(a,b\) with
\(\bar U_\kappa a=\bar U_\kappa b\), (7) and injectivity give
\(F(a)=F(b)\). Consequently every such factor must identify all the
states in (6). If additionally \(F(0)=0\), it sends each of them to
zero. The same argument applies to time-indexed readouts satisfying
\(F_{n+1}\bar U_\kappa=BF_n\) on a common clock slice.

This rules out a factor of the stated form that must retain distinct
standing-token labels, occupied-memory labels, or token presence on those
inputs. It does **not** rule out a lossy semiconjugacy that deliberately
identifies these states. In particular noninjectivity of a source update
alone never rules out an injective quotient update. Nor is this a theorem
about differently weighted coefficient lattices, arrangement-dependent
normalizations, added retained labels, counters, histories, or other
encodings. Those are new carrier contracts to be analyzed separately.

As in #1739, direct reduction of the localized amplitude ring is unavailable:
a unital map \(\mathcal O[1/5]\to\mathbb F_5\) would send
\(5(1/5)=1\) to zero. Normalizing a complex state first therefore does
not circumvent the raw-reduction result.

## 4. Whole coherent state, occupied memory and physical-cut current

For a nonzero finitely supported raw preparation \(a_0\), set

\[
a_n=\mathsf D^n a_0,\qquad
\chi_n=25^{-n}\iota(a_n)=U_{\rm rec}^n\iota(a_0).
\tag{8}
\]

One fixed overall preparation scalar
\(s=\|\iota(a_0)\|^{-1}\) makes \(s\chi_n\) normalized for every
\(n\). All coherent branches use this same scalar. Equation (8) is a
linear operator identity before normalization; it does not normalize
individual ports or individual outcomes.

Receiver calibration is a permutation of the complete carrier and memory
labels. Consequently the closure and (8) include arbitrary encoded occupied
memory, rather than only the ready state. At the Hilbert-space level,
tensoring every identity with \(I_{\rm ref}\) preserves arbitrary
memory-reference entanglement and mixed states. In particular the existing
asymptotic exchange

\[
|p_1\rangle\sum_j|d_j\rangle|\phi_j\rangle
\longmapsto
\sum_j|p_j\rangle|d_1\rangle|\phi_j\rangle
\]

retains its complete correlation content. This paragraph extends an
operator identity by the identity on a reference Hilbert space; it does not
assert that arbitrary complex reference amplitudes themselves have an
\(\mathcal O\)-valued representation or a residue map.

Let \(N_{R,\ell}\) and \(J_\ell\) be the *complete* active physical-cut
charge and current of the v105 theorem, including both object constituents,
the carrier, and receiver charge. For every nonzero raw state \(a\),

\[
\frac{\langle\iota(\mathsf D a),N_{R,\ell}\iota(\mathsf D a)\rangle}
 {\|\iota(\mathsf D a)\|^2}
-\frac{\langle\iota(a),N_{R,\ell}\iota(a)\rangle}{\|\iota(a)\|^2}
=\frac{\langle\iota(a),J_\ell\iota(a)\rangle}{\|\iota(a)\|^2}.
\tag{9}
\]

Indeed both numerator and denominator of the first term acquire the same
factor 625, and the remaining difference is
\(U_{\rm rec}^*N_{R,\ell}U_{\rm rec}-N_{R,\ell}=J_\ell\).
The identity retains the interference term in the pulse-edge current;
no pulse-population-only replacement is made. Stationary occupied helper
charge cancels from the difference, under the same finiteness/domain
conditions as the canonical charge reading. The active charge is bounded,
so (9) is automatic there.

Every bounded Hilbert observable has the analogous normalized pullback under
(8). This observation does not make a spectral projector, logarithmic
energy, or wave operator a finite-range matrix over \(\mathcal R\).
Charge transport and the selected safe-window spectral energy retain their
separate meanings and their existing canonical scopes.

### Finite coefficient approximation, uniform in later evolution and old memory

There is a useful existence corollary, distinct from a physical preparation
protocol. For every fixed unit vector \(\psi\) in the active separable
Hilbert space and every \(\epsilon>0\), there is a nonzero finite-support
\(a\in\mathscr M_{\mathcal O}\) for which

\[
\widehat a=\iota(a)/\|\iota(a)\|,
\qquad \|\widehat a-\psi\|<\epsilon.
\tag{10}
\]

To prove this, \(\mathcal R\) contains \(\mathbb Z[i,1/5]\), which
is dense in \(\mathbb C\). Truncate a square-summable vector and
approximate each of its finitely many coefficients to obtain a finite
\(q\in\mathscr M_{\mathcal R}\) with
\(\|q-\psi\|<\epsilon/2\). After choosing the approximation small
enough that \(q\ne0\), normalization changes it by
\(|\|q\|-1|\le\|q-\psi\|\), giving (10). A common power of 5
clears the finitely many denominators of \(q\) without changing its
normalized vector.

For all integer macrostep times \(n\), unitarity gives

\[
\|U_{\rm rec}^n\widehat a-U_{\rm rec}^n\psi\|<\epsilon.
\tag{11}
\]

Thus the state approximation does not accumulate with the horizon. For
normalized pure states the trace distance is at most the vector distance:
\(\sqrt{1-|\langle\widehat a,\psi\rangle|^2}
\le\|\widehat a-\psi\|\). It follows that every effect
\(0\le E\le I\) has probability error at most \(\epsilon\), and
every bounded self-adjoint observable \(A\) has expectation error at most
\(2\epsilon\|A\|\). In particular, at every later boundary,

\[
|\Delta\langle J_\ell\rangle|
\le2\epsilon(4+8/\sqrt5).
\tag{12}
\]

The same bounds hold uniformly in arbitrary old-memory/helper/reference
states in the v105 preparation. In that construction the incoming
\(\mathcal T_-\) is the identity, so the physical input is of the form

\[
\rho_\psi=
\mathcal T\bigl(|\psi\rangle\langle\psi|\otimes\sigma\bigr)
\mathcal T^*,
\quad \psi=\Omega_-\Psi_{\rm loc},
\]

where \(\psi\) is the fixed pure object/carrier factor, and \(\sigma\)
is any normalized density operator on the encoded memory, stationary helpers
and reference. Approximate this one fixed factor \(\psi\) by (10),
within its unchanged carrier-label subspace, then tensor with the **same**
\(\sigma\) and apply the **same** \(\mathcal T\). Trace norm is
multiplicative on tensor products with a density operator and invariant
under unitary conjugation. The bounds therefore hold for all such
\(\sigma\), including arbitrary memory-reference entanglement, with no
dimension or purity penalty. Subsequent common evolution preserves the
bound. The coefficient approximation acts only on the fixed source factor;
it does not purport to make arbitrary reference amplitudes algebraic.

Applying this bound to the existing asymptotic lifted joint projector
\(P_{\rm out}^{\rm win}\) proves existence of finite coefficient source
factors whose weight differs from the canonical weight by at most
\(\epsilon\). For example any \(\epsilon<1/10^{28}\) gives weight
strictly greater than \(1/10^{28}\), uniformly in \(\sigma\), using
the canonical strict lower bound \(2/10^{28}\). This is still the
asymptotic projector, not a constructed finite detector. The approximating
state is not asserted to retain exactly zero incoming free-bound component.

The density proof chooses an approximation to a fixed interacting vector
abstractly. It gives no computable choice of preparation time, spatial box,
coefficient precision, source capacity, or gate sequence. It provides no
finite-resource physical loader, no effective wave-operator convergence
modulus and no finite-time or future-uniform detector/retention guarantee.
The uniformity in (11) concerns the evolution of a given state
approximation, and must not be substituted for any of those missing
certificates.

## 5. What this result adds, and what it does not supply

The result establishes finite-support coefficient closure for the **whole
declared macrostep**, with the receiver and complete current included. It
also gives a sharp reason why the previous object's injective mod-5
propagation cannot simply be reused while retaining all token and memory
distinctions on that enlarged carrier. The obstruction is more specific
than the generic statement that normalization introduces denominators:
the full free pulse forces denominator 25, while the separated token
uses only denominator 5, and their common scalar clearing erases the latter
under both available characteristic-five readings.

The canonical incoming construction uses sharp momentum/energy restrictions,
spectral density normalization, and an incoming wave operator. It is not
asserted to belong to the finite-support coefficient modules defined here.
For example, a nonzero finitely supported sequence cannot have its Fourier
transform supported in the proper momentum interval
\(|P|\le1/1000\): its trigonometric polynomial would vanish on an open
arc and hence vanish identically. The specified nonzero *free channel*
preparation \(\psi_{\rm in}\) has that strict momentum support. It
therefore has no exact finite spatial support, independently of any question
about algebraicity of its coefficients. This argument is about the free
incoming channel vector, not a claim that the wave-operator-transformed
interacting vector retains the same object-momentum support. No unproved
transcendence assertion is needed.

The joint outgoing event also contains a relative bound-band projection and
asymptotic wave-operator lift. Matrix closure of the evolution does not
provide a finite selective detector for that event, a quantitative finite
preparation error, a retention modulus, a physical occurrence rule, or a
complete reusable reset. In the existing memory exchange the old memory
moves to the outgoing pulse; it is not destroyed or reset on the complete
state.

These are L1 results for the fixed declared carrier. They make no change to
`QDD-INSTRUMENT-APPARATUS`, `QDD-TERMINAL-EVENT-SEMANTICS`,
`QDD-INSTRUMENT-CLASS-COMPLETENESS`, or
`QUADRATIC-MEMORY-NATIVE-CONTACT`. In particular they are not a negative
classification of the complete independently admissible physical apparatus
or native-contact class.

## 6. Falsification and review points

An exact counterexample to any of (2)--(5), to the claim that the calibration
preserves arrangement, or to the matrix-entry witness (5) would invalidate
the associated coefficient theorem. The observed current must be the
complete physical-cut current; omitting its interference term would change
the statement. A proposed native factor that distinguishes two states from
(6) must exhibit which premise of (7), its injective target, or the declared
raw carrier it changes. An extra history or static label is a resource and
cannot silently be supplied as a readout of the erased residues.

The present proof is an analytical candidate for independent review. No
public theorem status, computational status, native implementation, physical
event, or frontier closure is inferred from its preparation.
