# Finite-horizon record protection and an approximate bound-sector filter

**Status: NON-CANONICAL. Analytical L1 proposal for review. No computational
gate was executed. No physical detector, occurrence law, reset mechanism,
Canon promotion, or frontier closure is claimed.**

## 1. Frozen premise and precise contribution

The premise is the specified model of
`HOMOGENEOUS-CAPTURE-CURRENT-RECORD` in Public Canon v105, public main
`892a0b11089d34e241e1eb76d2c03247022d18e6`, content commit
`b8cdfd6ea58ae798545bc6000c817147fa0f0dcc`. The normative Canon has SHA-256
`73894f331dac3226fe30c86f1ccd893bc2761b0220557e0bfb374d049aa2fa31`.

Primary source:
[the pinned Canon](https://github.com/mathorn1973/twist-j/blob/892a0b11089d34e241e1eb76d2c03247022d18e6/canon/CANON.md).
The connected theorem begins at line 27411; its carrier and local law are
at 27438–27566; isolated-branch estimates at 27644–27709; outgoing effect
at 27855–27889; record asymptotics at 27925–27984; explicit remaining
finite-protocol obligations at 28176–28201.

This note proves two finite mathematical statements which the asymptotic
limit alone does not supply:

1. A geometric carrier buffer protects the already written receiver for an
   explicitly prescribed number of actual macrosteps, with an exact
   operator bound for imperfect, coherent preparations.
2. Explicit finite Laurent-polynomial filters distinguish the selected
   object bound branch from the complement of a slightly wider momentum
   band, with quantitative leakage. They can be combined with that buffer
   into a mathematical joint effect.

The effect detects a selected **free-object bound sector plus a buffered
record at the read time**. It is not equal to the Canon's full asymptotic
event `Q_full` or `Q_win`: their energy window, pulse-band and direction
conditions are not all imposed here. Nor does the filter implement itself
in the native gate alphabet. These distinctions are part of the result.

Use the Canon's one-pair, one-carrier carrier. A carrier is either a token
at `y` or a pulse at `x`. Put `carr=y` or `x` in the corresponding direct
summand. The fixed receiver stands at `z=100`. Its code space has dimension
26, with basis `d_0,...,d_25`. All operators below are tensored with the
identity on every admitted occupied spectator and arbitrary reference.
One macrostep is the specified pair of synchronized microticks.

The actual law is

\[
U_{\rm rec}=\mathcal T(U\otimes I)\mathcal T^*,\qquad
U=U_0C,
\]

with the on-site contact, object walk `W`, pulse coin and pulse edge
exactly as declared in the Canon. Its only receiver-memory coupling is
the pulse edge between `z-1` and `z`:

\[
D_{\rm rec}=\frac1{\sqrt5}
\begin{pmatrix}I&-2\mathsf J\\2\mathsf J&I\end{pmatrix}.
\]

Contact can exchange the token/pulse arrangements but does not move the
carrier's site or act on receiver memory. The token does not stream. The
pulse moves by at most one site per macrostep. Object streaming does not
change the carrier position.

## 2. Exact finite-horizon record protection

Write

\[
D_1=|d_1\rangle\langle d_1|,\quad
P_{\rm wrong}=I-D_1,\quad
G_h=1_{\{\mathrm{carr}\ge z+h\}}D_1\quad(h\in\mathbb N_0).
\]

The spatial indicator uses the token/pulse direct-sum definition above.
`G_h` permits either arrangement, every object state, all carrier labels,
and arbitrary correlations with reference systems.

**Proposition 1 (buffer protection).** For every integer `L>=0` and every
`s=0,...,L`,

\[
P_{\rm wrong}U_{\rm rec}^sG_L=0,
\qquad
U_{\rm rec}^{-s}P_{\rm wrong}U_{\rm rec}^s\le I-G_L.       \tag{1}
\]

Consequently any density operator `rho`, including an entangled or mixed
one, obeys

\[
\operatorname{Tr}\!\left(P_{\rm wrong}U_{\rm rec}^s\rho
 U_{\rm rec}^{-s}\right)
\le\operatorname{Tr}((I-G_L)\rho),\qquad 0\le s\le L.     \tag{2}
\]

**Proof.** If `h>=1`, a carrier initially at `carr>=z+h` cannot encounter
the receiver edge during this macrostep. Its position after the step is
at least `z+h-1`, and its receiver value stays `d_1`. All possible contact
conversions occur at the same carrier site, so they do not invalidate the
argument. Thus

\[
U_{\rm rec}\operatorname{Ran}G_h\subset\operatorname{Ran}G_{h-1}.
\]

Iteration proves the first identity in (1). The left-hand operator in
the second identity is an orthogonal projection whose range is
orthogonal to `Ran G_L`; therefore it is at most `I-G_L`. Taking a trace
proves (2). This proof does not remove off-diagonal density-matrix terms
or assume that the good and bad parts decohere. In fact their cross terms
vanish in this particular wrong-record expectation because the
Heisenberg wrong-record projection annihilates `G_L`. QED.

Thus a preparation with bad-buffer weight `delta` has wrong-memory weight
at most `delta` at each specified later boundary, rather than only a
generic square-root estimate. This is a statement about each time's
mathematical effect. It does not introduce a stochastic joint law for
several observations.

The carrier margin is sharp for this uniform geometric contract. For
`L>=1`, put a pulse at `z+L-1`, in bank 1, with label `p_j`, `j!=1`,
and receiver `d_1`. Choose the object sufficiently far away to avoid all
contacts for these `L` steps. The unique leftmost pulse path has routing
factor `(-4/5)^L`, with the common global phase and object unitary
suppressed: at each step the on-site coin sends bank 1 to bank 2 and the
edge sends it one site left to bank 1. Its last crossing of `(z-1,z)`
exchanges labels and gives receiver `d_j` with nonzero amplitude. Hence
replacing `G_L` by `G_{L-1}` does not give (1) on the complete declared
carrier.

The proposition protects the record. It does not protect object binding
against a later token/pulse contact and does not certify that a preceding
write was a capture event.

## 3. Explicit polynomial filter for the selected object branch

Use the Canon's isolated eigenprojection `Pi_b(P)` and eigenphase
`Omega(P)` of the free object walk `W(P)`, and put

\[
z_g=e^{-ig},\quad g=2\pi/5,\quad
a=1/100,\quad b=1/12,\quad L_b=165/13.
\]

Define object projections

\[
\mathcal B_a=\int_{|P|\le a}^{\oplus}\Pi_b(P)\,\frac{dP}{2\pi},
\qquad
\mathcal B_b=\int_{|P|\le b}^{\oplus}\Pi_b(P)\,\frac{dP}{2\pi},
\]

understood as zero outside their displayed momentum windows. These
projectors concern the specified relative bound branch, not a physical
species or a native checkpoint predicate.

Let `T_R` be unit translation of the object center. Both

\[
A_R=(2I+T_R+T_R^*)/4,\qquad
A_W=(2I+\overline{z_g}W+z_gW^*)/4                         \tag{3}
\]

are positive contractions, and they commute because `W` is translation
invariant in the center coordinate. In a `P` fiber, `A_R` is multiplication
by `cos^2(P/2)`. On a `W(P)` eigenvalue `lambda`, `A_W` has value

\[
\frac{2+\overline{z_g}\lambda+z_g\overline\lambda}{4}
 =1-|\lambda-z_g|^2/4.
\]

### 3.1 Exact spectral margins

The Canon proves `delta_0=27/110`, a rank-one Riesz projection enclosed by
`|w-z_g|=1/8` for `|P|<=b`, and

\[
\|W(P)-W(0)\|\le |P|,\qquad
|\Omega(P)-g|\le L_bP^2.                                \tag{4}
\]

On the bound branch throughout this whole interval,

\[
|e^{-i\Omega(P)}-z_g|\le L_bb^2=55/624,
\qquad A_W>499/500.                                     \tag{5}
\]

The last inequality is exact: `(55/624)^2/4=3025/1557504<1/500`.

Every spectral value other than this bound eigenvalue satisfies

\[
|\lambda-z_g|\ge\delta_0-|P|\ge107/660>4/25,
\qquad A_W<621/625.                                     \tag{6}
\]

To justify the first inequality, normal spectral variation puts each
spectral value of `W(P)` within `|P|` of the spectrum of `W(0)`. A value
whose nearby point is `z_g` lies strictly inside the Riesz circle, since
`|P|<=1/12<1/8`, so is the unique bound eigenvalue. Every other value
must lie within `|P|` of the complementary `W(0)` spectrum, which is at
distance at least `delta_0` from `z_g`. This also covers continuous
spectral values; it is not a finite-matrix eigenvalue argument.

For the center filter,

\[
 A_R\ge39999/40000\quad(|P|\le a),\qquad
 A_R\le624/625\quad(|P|\ge b).                            \tag{7}
\]

The first uses `sin^2(P/2)<=P^2/4`. The second uses
`sin(1/24)>=1/24-(1/24)^3/6=3455/82944>1/25`, together with
monotonicity of sine on `[0,pi/2]`. Principal momentum is in `[-pi,pi]`.

The threshold `t_R=999/1000` therefore has pass margin at least
`39/40000` and stop margin at least `3/5000`. The threshold
`t_W=997/1000` has pass margin greater than `1/1000` and stop margin
greater than `17/5000`.

### 3.2 Polynomial and self-contained error bound

For `m>=1`, `0<t<1`, define the finite real polynomial

\[
\mathrm B_{m,t}(x)=
\sum_{j=\lceil mt\rceil}^{m}\binom mj x^j(1-x)^{m-j}.
                                                               \tag{8}
\]

It lies in `[0,1]` on `[0,1]`. If `x>=t+d`, then
`1-B_{m,t}(x)<=exp(-2md^2)`; if `x<=t-d`, then
`B_{m,t}(x)<=exp(-2md^2)`.

Here is an elementary proof rather than an unrecorded statistical premise.
For a Bernoulli variable with parameter `x`, the centered log moment
generating function is

\[
f(s)=\log(1-x+xe^s)-sx.
\]

It has `f(0)=f'(0)=0` and `f''(s)=q_s(1-q_s)<=1/4`, so
`f(s)<=s^2/8` for every real `s`. Apply the exponential Markov inequality
to a sum of `m` independent Bernoulli variables and take `s=4d` for an
upper deviation, or `s=-4d` for a lower one. This gives `exp(-2md^2)`.
The binomial experiment here is only a proof device for the coefficients
of (8), not an occurrence model for TWIST-J. The ceiling causes no loss:
acceptance means an integer count at least `mt`, while failure means a
count strictly below `mt`.

For freely chosen positive integers `n,m`, set

\[
F=\mathrm B_{n,999/1000}(A_R)
  \mathrm B_{m,997/1000}(A_W),
\]
\[
\epsilon_R=\exp[-2n(3/5000)^2],\qquad
\epsilon_W=\exp[-2m(1/1000)^2],\qquad
\epsilon_* =\max(\epsilon_R,\epsilon_W),\quad
\epsilon_+=\epsilon_R+\epsilon_W.                         \tag{9}
\]

**Proposition 2 (quantitative selected filter).**

\[
0\le F\le I,\qquad
\|(I-F)\mathcal B_a\|\le\epsilon_+,
\qquad
\|F(I-\mathcal B_b)\|\le\epsilon_*.                      \tag{10}
\]

**Proof.** The two factors commute and are positive contractions. On
`B_a`, (5) and (7) give the stated two pass errors, and
`1-fg<=(1-f)+(1-g)` for `f,g` in `[0,1]`. On the complement of `B_b`,
either `|P|<=b` and the spectral component is not the isolated branch,
in which case the `W` factor is at most `epsilon_W`, or `|P|>b`, in
which case the center factor is at most `epsilon_R`, irrespective of
every unclassified part of `W(P)` there. Functional calculus proves
the operator-norm bounds. QED.

No sharp classification is asserted on the annulus `a<|P|<b`.
In particular (10) is not uniform approximation to a discontinuous
momentum cutoff with no transition region.

`F` has finite propagation range at most `n+m` in `R` and at most `m`
in `r`. This follows by expanding (8): the center factor uses at most
`n` translations, and each factor of `W` or `W*` moves either coordinate
by at most one. Arbitrarily small specified leakage has explicit finite
degrees; for example it is enough to choose

\[
n\ge\frac{\log(1/\varepsilon)}{2(3/5000)^2},\qquad
m\ge\frac{\log(1/\varepsilon)}{2(1/1000)^2}
\]

to make both errors at most `varepsilon`, with positive integers taken
above these real bounds.

This is an algebraic finite-range construction, not a native gate word.
The divisions by four in (3) add powers of two to the displayed
coefficient denominators. An upper containing coefficient ring is
`O[1/10]` when the object walk is written over `O[1/5]`; no minimality
of this extension or physical admission of the filter is claimed.

## 4. A joint mathematical effect with an exact retention certificate

Extend `F` in the same way on token and pulse arrangements, acting only
on the object. It commutes with `G_L`, the pulse-arrangement projector
`P_P`, every receiver projection, and every carrier-position projection.
Define

\[
J_L=P_PG_L,\qquad K_L=J_LF,\qquad E_L=K_L^*K_L=FJ_LF.     \tag{11}
\]

Thus `0<=E_L<=I`. Its explicitly chosen accepted branch is
`rho -> K_L rho K_L*`; the abstract effect alone would not specify that
post-state. A complementary Kraus operator `(I-E_L)^{1/2}` supplies a
mathematical two-outcome instrument if one elects to add it. Neither
operation is supplied by the native law.

**Corollary 3.**

* An input supported in `I-B_b` has accepted weight at most
  `epsilon_*^2`, including with arbitrary reference entanglement.
* For any input density operator, the unnormalized accepted weight
  outside `B_b` is at most `epsilon_*^2`. If its acceptance weight is
  `p_acc>0`, its conditional outside-band weight is at most
  `min(1,epsilon_*^2/p_acc)`.
* An input supported in `B_a J_L` has accepted weight at least
  `max(0,1-epsilon_+)^2`.
* Every accepted post-state, if nonzero, belongs to `Ran G_L`. The
  receiver remains exactly `d_1` at every subsequent macrostep from
  zero through `L` under the actual `U_rec` law.

The first three assertions follow from (10), the commutations above,
and contraction. The fourth is Proposition 1. None requires empty old
memory, a classical mixture, or discarding reference correlations.

The conditional bound includes the denominator `p_acc` deliberately. A
very rare accepted event requires correspondingly stronger leakage
control; an absolute false-positive bound alone does not give high
conditional fidelity.

The reference family `B_a J_L` is a mathematical input family. Its exact
bound-sector vectors generally do not have finite spatial support.
This corollary does not assert that the fixed v105 incoming preparation
reaches this family at a specified finite time, or assign the earlier
`2/10^28` asymptotic bound to this different effect.

Finite propagation range is also weaker than a finite apparatus. `G_L`
contains a half-line and `F` acts throughout the object lattice. To obtain
a finite active matrix, choose a finite diagonal position box `Q_box`
on the object and carrier coordinates, with identity on labels, memory
and reference, and put

\[
K_{\rm box}=Q_{\rm box}J_LF,\qquad
E_{\rm box}=K_{\rm box}^*K_{\rm box}.                       \tag{11a}
\]

Its input as well as output position support is finite, because `F` has
finite propagation range. Positivity, contraction, the false-click
bound on incoming `I-B_b`, and exact accepted-record retention still
hold. Indeed the extra projection is a contraction and commutes with
`G_L` and `J_L`. For a normalized `psi` in `B_a J_L`, define
`eta_box=||(I-Q_box)psi||`. Then

\[
\|K_{\rm box}\psi-\psi\|\le\epsilon_++\eta_{\rm box},
\qquad
\|K_{\rm box}\psi\|^2\ge
 \max(0,1-\epsilon_+-\eta_{\rm box})^2.                    \tag{11b}
\]

This follows by inserting `Q_box psi` and using (10). A finite box with
any positive specified tail tolerance exists for each fixed vector,
but a usable certificate must give its dimensions and the bound on
`eta_box`. The box generally does **not** commute with `F` or `B_b`.
Consequently the second bullet's postmeasurement bound-sector purity
does not transfer to arbitrary box-truncated inputs without a further
tail bound. The reference Hilbert space may remain infinite and is not
truncated.

For a specified input supported in a finite object box at the read time,
a larger box expanded by `(n+m,m)` contains `F` of that input exactly.
The object part of that truncation then makes no change on that input;
a carrier-window restriction still needs its own support or tail
certificate. A finite active matrix is a mathematical operation, not
an implementation by the declared native local gates.

## 5. Finite preparation: a useful conditional error ledger

For any prescribed read time `T`, any contraction `K`, and normalized
vectors `psi,phi` with `||psi-phi||<=eta`, unitarity gives

\[
\|KU_{\rm rec}^T\psi\|
\ge\max\{0,\|KU_{\rm rec}^T\phi\|-\eta\}.                \tag{12}
\]

Thus a certified ideal acceptance weight `p_T` transfers to the actual
preparation with lower bound `max(0,sqrt(p_T)-eta)^2`. Finite-support
vectors are dense in the active lattice Hilbert space, but this density
fact does not supply a preparation gate, a certified norm error, or a
waiting-time modulus. In particular the Canon's wave-operator limit
does not yet give an explicit `T`, finite input box, or `p_T` for (11).

The present result makes the required next calculation precise: give a
physically admitted finite preparation; bound its distance from a
specified incoming scattering packet; control its finite-time transfer
to the filter's accepted sector; and provide the buffer-weight
certificate at the same read boundary. Equation (2) then supplies the
remaining `L`-step record-retention guarantee without another
asymptotic argument. None of those missing numerical certificates was
computed or asserted in this note.

## 6. Reset and repeated use require accounted output storage

The v105 selected outgoing branch sends

\[
|p_1\rangle\sum_{j=0}^{25}|d_j\rangle|\phi_j\rangle
\longmapsto
\sum_{j=0}^{25}|p_j\rangle|d_1\rangle|\phi_j\rangle.
\]

It transfers the old memory; it does not erase it.

**Proposition 4 (coherent reset resource).** Suppose a unitary is to reset
an arbitrary state of the 26-dimensional carrier-label code to `p_1`,
while preserving all its correlations through an environment initially
in one fixed pure ready state. That environment must have at least 26 mutually
orthogonal output states. More generally, resetting `N` independently
supplied unknown 26-level registers in this sense requires at least
`26^N` orthogonal environment states in total.

**Proof.** For an orthonormal input basis, unitarity preserves pairwise
inner products. If all final system vectors equal `p_1`, the
corresponding environment vectors must be orthonormal. Apply the same
argument to the `26^N` input tensor-product basis. A swap with a fresh
26-level register initialized to `p_1` attains the single-register
bound as an abstract unitary; its preparation, routing, energy and
native realization are additional resources. QED.

The `N`-register condition matters. Repeating the fixed write `d_1` after
the first round does not itself produce `N` independent unknown
records. Neither this dimension bound nor the single-carrier theorem
constructs a repeated physical trial law. The Canon explicitly limits
its unaliased spectral-energy statement to one carrier; a multi-carrier
schedule cannot borrow it without a separate account.

## 7. Scope disposition

| Obligation | What this note supplies | What is still required |
|---|---|---|
| Finite record retention | Exact `L`-step protection from a carrier buffer; linear bad-buffer bound for arbitrary coherent states | A finite preparation/detection procedure that actually supplies the buffer |
| Selective joint read | Explicit finite-range mathematical bound-sector filter, controlled leakage, and a buffered-record Kraus branch | Allowed gate implementation, finite spatial resource bounds, compatibility with the full target event |
| Finite preparation | Conditional error transport (12) | Explicit admitted source and certified preparation/scattering errors |
| Occurrence and sampling | No new occurrence assumption or result | A typed physical event and ordered occurrence law at the appropriate gates |
| Reset/repetition | A reference-preserving reset capacity lower bound | Fresh resources, complete inverse, occupied continuation, actual cycle and energy account |
| Frontier closure | None | Existing complete owner contracts remain in force |

These proofs provide finite analytical building blocks. They do not change
the status of `QDD-INSTRUMENT-APPARATUS`, its two children, or any other
live owner, and do not duplicate or enlarge the current Canon release.
