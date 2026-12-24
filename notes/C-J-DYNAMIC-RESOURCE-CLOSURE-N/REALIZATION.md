# Reversible realization, finite capacity and the address resource

**NON-CANONICAL / NO AUTHORITY.** Candidate
`C-J-DYNAMIC-RESOURCE-CLOSURE-N`, owned by
`A. M. Thorn / Codex-Dynamic-Resource-20261130` under
[issue #2177](https://github.com/mathorn1973/twist-j/issues/2177).
PUBLIC comparison basis:
`43831646f7fc4b099a17ddb2897046ac69d4339b`.

**Status: candidate-T, explicit symbolic proofs.** The abstract dynamics
below has action layer `NOT_APPLICABLE`. Its comparison with the supplied
L1 contact carrier is conditional and creates no native realization or
physical layer lift. No scientific program, finite search or numerical
audit was executed in this proof-only note.

The question is whether a conservative reversible realization can supply
the missing fixed-input bound for shortcut Collatz. A finite closed
realization is already obstructed by a known bounded trajectory. An
infinite-address realization, in contrast, can conserve the same finite
amplitude account while implementing the entire scalar map. The resource
distinction is essential.

## 1. Existing finite-account premise

Use the explicitly supplied contact carrier

\[
 O=\mathbb Z[j],\qquad \Phi_5(j)=0,\qquad
 h(z)=z\bar z,\qquad q(z)=\tfrac12\operatorname{Tr}_{\mathbb Q(j)/\mathbb Q}h(z).
\]

The adopted relative contact and whole-slot SWAP preserve the total
positive account \(Q=\sum_i q(z_i)\). For
\(z=a_0+a_1j+a_2j^2+a_3j^3\), the existing contact proof gives

\[
 q(z)=\frac{5\sum_{i=0}^{3}a_i^2-(\sum_{i=0}^{3}a_i)^2}{2}
 \ge\frac12\sum_{i=0}^{3}a_i^2.
 \tag{R1}
\]

The minimum nonzero account is two. See the current
[relative-contact proof, Sections 2 and 7](https://github.com/mathorn1973/twist-j/blob/43831646f7fc4b099a17ddb2897046ac69d4339b/notes/C-J-INTEGRAL-RELATIVE-CONTACT-N/PROOF.md).
That source already proves that a fixed finite contact word on finitely
many slots has a finite fixed-account shell and a purely periodic orbit.
The finite-permutation fact itself is elementary and is not a novelty
claim here.

For an explicit capacity estimate, let there be \(N\ge1\) marked slots
and \(K\ge1\) complete controller states, with all controller, program,
phase and clock states included in that finite count. For an integer
account ceiling \(Q\ge0\), set

\[
 M=\lfloor\sqrt{2Q}\rfloor,\quad B=\lfloor Q/2\rfloor,\quad
 A=(2M+1)^4.
\]

The complete state carrier with account at most \(Q\) has cardinality
at most

\[
 \boxed{\mathcal C(N,Q,K)
 =K\sum_{r=0}^{\min(N,B)}\binom Nr(A-1)^r
 \le K(2\lfloor\sqrt{2Q}\rfloor+1)^{4N}.}
 \tag{R2}
\]

Indeed, every coefficient is between \(-M\) and \(M\), every occupied
slot costs at least two, and choosing its location and nonzero value
gives the first bound. It overcounts possible account combinations, so
no sharpness of (R2) is asserted.

This conclusion uses both finite account and finitely many addresses.
A finite account alone on infinitely many marked addresses does not
give a finite set of complete states.

## 2. Complete finite reversible realizations

**Theorem R1 [candidate-T].** Let \(Y\) be finite, let
\(F:Y\to Y\) be a bijection, and let \(R:Y\to X\) be any fixed
map into any set \(X\). For every \(y_0\in Y\), the complete output
sequence

\[
 x_t=R(F^t y_0),\qquad t\ge0,
\]

is periodic from its first term. Its period is at most \(|Y|\).
No continuity, linearity, injectivity or bounded numerical range is
assumed for \(R\).

**Proof.** The finite orbit of a bijection is a cycle. If its length is
\(P\le|Y|\), then \(F^{t+P}y_0=F^t y_0\) for every \(t\ge0\).
Apply \(R\). The output may have a shorter period, but cannot acquire
a transient prefix. \(\square\)

Conversely, every periodic sequence with period \(P\) has such an
abstract realization: take \(Y=\mathbb Z/P\mathbb Z\), use addition
by one, and label the cycle by the sequence. Thus an individual
sequence has a finite autonomous reversible realization with a fixed
state-only reader **if and only if it is periodic from the beginning**.
The converse is an abstract cycle construction, not contact compilation.

If a map \(f:X\to X\) is required to satisfy
\(R\circ F=f\circ R\) on a forward-invariant simulation set, this
theorem applies to every represented start. In particular, no represented
output orbit may have a nonperiodic transient followed by a cycle.

### Silent ticks and first-return reading do not remove the obstruction

Suppose the reader returns either an output in \(X\) or `SILENT`, and
discard silent ticks. Equivalently, choose a fixed acceptance subset
\(E\subseteq Y\). On the physical cycle through \(y_0\), either
there are no accepted states, or there are \(r\ge1\) accepted states.
In the second case they recur in the same cyclic order forever.
Starting from the first accepted state, the accepted output sequence is
periodic from its first term with period at most \(r\le|Y|\).

This also describes the first-return permutation on the accepted part
of the physical cycle. A finite controller does not change the result
when it is included in the complete reversible state. A changing reader,
an unbounded counter, externally chosen observation times, or an
irreversible controller is a different hypothesis. The claim does not
silently classify those cases.

## 3. A known Collatz transient rules out the finite bridge

Let

\[
 S(n)=\begin{cases}n/2,&n\text{ even},\\(3n+1)/2,&n\text{ odd},\end{cases}
 \qquad n\in\mathbb Z_{>0}.
\]

The symbolic trajectory

\[
 3\longmapsto5\longmapsto8\longmapsto4\longmapsto2
 \longmapsto1\longmapsto2\longmapsto1\longmapsto\cdots
 \tag{R3}
\]

is exact by the displayed branch formulas. The value three never returns.
This is an exposed analytic witness, not a finite experimental result.

**Corollary R2 [candidate-T].** No finite autonomous reversible system
with a fixed state-only reader produces the entire sequence (R3),
whether at every tick or through the fixed silent/event convention of
Section 2.

**Proof.** A periodic output beginning with three must return to three;
(R3) does not. \(\square\)

Consequently, a fixed finite-slot, finite-account, finite-controller
contact apparatus of the stated reversible kind cannot be an all-time
exact scalar simulator for every positive Collatz input. It cannot
even satisfy that contract for the one start three. This failure is
independent of the unresolved question of unbounded Collatz orbits.

It would therefore be invalid to assume such a realization, derive a
finite state bound, and present the bound as progress toward Collatz
convergence. The assumed realization already conflicts with a known
convergent orbit. Finite-horizon simulation, a reader activated only
after a transient, or an unbounded complete carrier is a different
contract requiring its resources to be stated.

The public native state contains an unbounded counter
\(\Omega=\mathbb N_0\times\mathbb F_5^6\); its finite checkpoint is
not its complete state. R1 does not apply to that complete native
carrier, nor does it identify the native update with the supplied
contact permutation.

### A scalar conserved account cannot bound scalar height

There is an independent obstruction even before a simulator is chosen.
If a function \(E:\mathbb Z_{>0}\to A\) into any set satisfies
\(E(S(n))=E(n)\) for every positive \(n\), then

\[
 E(2^k n)=E(n)\qquad(k\ge0).
\]

This follows by applying the even branch \(k\) times. Every nonempty
level set of \(E\) is therefore infinite and contains arbitrarily
large integers. In particular, no real-valued invariant of the current
scalar state alone can have finite sublevel sets or tend to infinity
with \(n\).

This does not exclude a decreasing size-control function, nor a
conserved account on a larger state retaining a bank, input or history.
It proves that the missing positive height control cannot be supplied
by a conserved scalar function of the current Collatz integer alone.

## 4. The sharp finite-prefix capacity statement

For a nonempty finite sequence \(x_0,\ldots,x_T\), define its least
prefix period to be

\[
 p_* = \min\{1\le p\le T+1:
 x_{t+p}=x_t\text{ whenever }0\le t\le T-p\}.
 \tag{R4}
\]

The condition for \(p=T+1\) is empty, so \(p_*\) always exists.

**Theorem R3 [candidate-T].** The smallest number of states in an
abstract autonomous permutation system whose fixed reader emits
\(x_0,\ldots,x_T\) as its initial output prefix is exactly \(p_*\).
The same minimum holds when fixed silent ticks are allowed.

**Proof.** If the physical initial orbit has length \(P\), the output
prefix has period \(P\) whenever \(P\le T+1\). Hence \(P\ge p_*\);
if \(P>T+1\), this inequality is automatic. For sufficiency use the
\(p_*\)-cycle and label its residue \(i\) by \(x_i\) for
\(0\le i<p_*\). Repeatedly subtracting \(p_*\) and using (R4)
proves that all prescribed prefix positions match. For silent ticks,
apply the same lower bound to the accepted-state cycle, which has at
most as many states as the whole physical orbit; the construction
needs no silent ticks. \(\square\)

In particular, if \(x_t\ne x_0\) for every \(1\le t\le T\),
then \(p_*=T+1\). Every length-\(T+1\) prefix of (R3) therefore
requires at least \(T+1\) complete states in such a finite reversible
realization, even though its visible values eventually use only
\(\{1,2\}\). The forgotten occurrence of the initial transient still
has to be distinguished by the complete reversible state.

For a contact realization covered by (R2), a necessary condition is

\[
 T+1\le\mathcal C(N,Q,K)
 \le K(2\lfloor\sqrt{2Q}\rfloor+1)^{4N}.
 \tag{R5}
\]

Only the abstract state-count minimum is sharp. The coefficient-count
bound and any inferred account bound may be loose. The cycle attaining
the abstract minimum labels a prescribed finite prefix; it does not
derive a native reader or compile that prefix into contacts.

### What merging initial histories forces

There is a separate elementary memory constraint. Suppose a finite set
of starts \(I\) is encoded by \(e:I\to Y\) with
\(R(e(x))=x\), and the simulator represents \(f^t(x)\) through a
fixed time \(T\). For every terminal value \(z\),

\[
 |R^{-1}(z)|\ge
 |\{x\in I:f^T(x)=z\}|.
 \tag{R6}
\]

The input code is injective because its reader recovers the input.
Bijectivity preserves distinct complete states through time \(T\),
so all merging visible histories require distinct hidden states.
Equation (R6) counts distinctions; it does not assert that a simulator
must store every past step as a separate bit.

## 5. An explicit reversible extension of the whole scalar map

The shortcut map is surjective on positive integers. Every \(m\ge1\)
has the even predecessor \(2m\). It has an additional odd predecessor
precisely when \(m\equiv2\pmod3\), namely
\((2m-1)/3\). These are all predecessors.

Define the countable carrier

\[
 Y_\infty=\mathbb Z_{>0}\times\mathbb Z.
\]

For \((n,h)\in Y_\infty\), put \(m=S(n)\) and define

\[
 \boxed{
 F(n,h)=
 \begin{cases}
 (m,h),&m\not\equiv2\pmod3,\\
 (m,2h),&m\equiv2\pmod3\text{ and }n\text{ even},\\
 (m,2h+1),&n\text{ odd}.
 \end{cases}}
 \tag{R7}
\]

An odd input always has \(m\equiv2\pmod3\), so the cases partition
the complete carrier.

**Theorem R4 [candidate-T].** The map (R7) is a bijection, with the
complete inverse

\[
 \boxed{
 F^{-1}(m,k)=
 \begin{cases}
 (2m,k),&m\not\equiv2\pmod3,\\
 (2m,k/2),&m\equiv2\pmod3\text{ and }k\text{ even},\\
 ((2m-1)/3,(k-1)/2),&m\equiv2\pmod3\text{ and }k\text{ odd}.
 \end{cases}}
 \tag{R8}
\]

The fixed projection \(R(n,h)=n\) obeys
\(R\circ F=S\circ R\) on **every** state.

**Proof.** When \(m\not\equiv2\pmod3\), there is exactly one
scalar predecessor, and the first case in each formula is inverse to
the other. When \(m\equiv2\pmod3\), \(2h\) ranges bijectively
over the even integers and \(2h+1\) over the odd integers. These
disjoint classes identify the two possible scalar predecessors and
recover \(h\) exactly. The inverse odd predecessor is a positive
odd integer. This proves both compositions are the identity, including
negative history coordinates. The projection identity is part of the
definition. \(\square\)

This construction is one fixed elementary rule. It does not use a
precomputed trajectory, a stopping-time oracle, a convergence
assumption or an externally changing schedule. Its resource is an
unbounded hidden integer. The construction is an abstract reversible
extension of the scalar law, not a native contact realization.

### Which predecessor choices the history records

For the common forward preparation \(h_0=1\), define

\[
 b_t=n_t\bmod2,\qquad
 a_t=\mathbf1_{\{n_{t+1}\equiv2\pmod3\}}.
\]

Because \(b_t=1\) implies \(a_t=1\), the complete history update is

\[
 h_{t+1}=2^{a_t}h_t+b_t.
 \tag{R9}
\]

At a target with a unique scalar predecessor nothing is appended. At
a target with two predecessors, the binary history appends zero for
the even predecessor and one for the odd predecessor. If there have
been \(r\) ambiguous-predecessor targets, the binary expansion of
\(h_t\) is the sentinel one followed by exactly those \(r\) choice
bits; in particular

\[
 2^r\le h_t<2^{r+1}.
 \tag{R10}
\]

This follows by induction from (R9). The history does not separately
encode the number or positions of intervening unique-predecessor
steps. The complete inverse uses the current scalar state as well.
One bit is necessary to distinguish the two predecessors at a single
ambiguous target, but (R10) is a cost of this explicit append scheme,
not a general information lower bound for an entire trajectory.

In fact, \(h_t\longrightarrow+\infty\) from this preparation for
every positive input. Every positive scalar orbit has infinitely many
odd steps: after a hypothetical last odd step, repeated halving of a
fixed positive integer would eventually cease to be integral. Every
odd step appends a one, so there are infinitely many strict increases
of the nondecreasing history coordinate. This conclusion makes no
assumption about the long-term size of the scalar orbit.

For example, starting from \((1,1)\), each complete visible cycle
\(1\mapsto2\mapsto1\) changes \(h\) to \(2h+1\). After
\(r\) such cycles,

\[
 F^{2r}(1,1)=(1,2^{r+1}-1).
 \tag{R11}
\]

The visible state is periodic while this complete state is not.
Negative histories are part of the full inverse contract: the distinct
preparation \(h=-1\) makes the visible \(1,2\) cycle a complete
cycle as well. Thus the append-history growth is not an intrinsic
necessity for a trajectory that starts on a cycle. The impossibility
for the transient start three follows from Section 3 and does not
depend on this particular history representation.

## 6. Exact scalar simulation at a constant amplitude account

Let the marked address set be \(\Lambda=Y_\infty\) and consider
finite-support fields \(z: \Lambda\to O\). The bijection (R7)
induces one fixed site permutation

\[
 (\Pi z)(F(\lambda))=z(\lambda).
 \tag{R12}
\]

On the one-token sector, prepare the value \(1\) at address
\((n_0,1)\), with zero at every other address. Read the first
coordinate of the occupied address.

**Corollary R5 [candidate-T].** This single fixed permutation is an
all-time exact realization of every positive shortcut Collatz orbit
under that mathematical reader. It preserves

\[
 \sum_\lambda z(\lambda)=1,\qquad
 \sum_\lambda h(z(\lambda))=1,\qquad
 \sum_\lambda q(z(\lambda))=2,
 \tag{R13}
\]

and the complete value and residue histograms, at every time.

**Proof.** A site permutation preserves the multiset of all slot values.
The one-token address evolves by \(F\); apply R4. The root value
\(1\) has \(h(1)=1\) and \(q(1)=2\). \(\square\)

The address set may be explicitly coded by nonnegative integers. For
\(h\in\mathbb Z\), let \(u(h)=2h\) if \(h\ge0\) and
\(u(h)=-2h-1\) otherwise. Then

\[
 c(n,h)=\frac{(n-1+u(h))(n+u(h))}{2}+u(h)
 \tag{R14}
\]

is the usual pairing bijection from \(\mathbb Z_{>0}\times\mathbb Z\)
to \(\mathbb N_0\). Explicitly, for a given address \(c\), choose
the unique integer \(v\ge0\) with
\(v(v+1)/2\le c<(v+1)(v+2)/2\), set
\(u=c-v(v+1)/2\), and recover \(n=v-u+1\) and the inverse of the
displayed parity code \(u(h)\). The integer \(v\) is obtained by an
integer square root. Conjugating (R7) by this bijection gives an
explicit computable permutation of integer addresses. This does not
make it local or turn it into a fixed finite contact/SWAP word.

R5 isolates a precise limitation: conservation of amplitude accounts,
bijectivity and a fixed reader do not by themselves pay for address
information. The infinitely many addresses are the unbounded resource.
No native gate implementation, geometry, local reader, physical
preparation or contact-only compilation is asserted. It would be
incorrect to call this a finite-resource realization merely because
its displayed amplitude account is two.

## 7. Local transport also leaves the address resource open

The preceding scalar permutation is generally nonlocal. Even imposing
bounded-range local transport does not make the amplitude account
alone a state-capacity bound.

Consider a supplied two-rail field on
\(\mathbb Z\times\{0,1\}\). Define two layers of disjoint
whole-slot SWAPs:

1. \(A\) swaps \((i,0)\) and \((i,1)\) for every \(i\).
2. \(B\) swaps \((i,1)\) and \((i+1,0)\) for every \(i\).

Each infinite parallel layer is well defined on all fields, and
preserves finite support. Its pairs are disjoint, and it is an
involution. The fixed tick \(T=B\circ A\) sends an address by

\[
 T(i,0)=(i+1,0),\qquad T(i,1)=(i-1,1).
 \tag{R15}
\]

Its inverse is \(A\circ B\). Every tick uses two bounded-range
layers, and no changing program state is supplied.

**Proposition R6 [candidate-T].** A value-one token initially at
\((0,0)\) has position \((t,0)\) at time \(t\), with the same
three accounts (R13) for all \(t\). The fixed mathematical reader
\(R(z)=|i|+1\) on one-token fields produces \(1,2,3,\ldots\).

**Proof.** Apply (R15) inductively. The account assertion follows from
slot permutation. \(\square\)

Thus finite amplitude account, exact reversibility and finite-range
locality together still permit an unbounded position-valued reading
on an infinite supplied carrier. This is a separate simple model,
not a Collatz simulation and not a claim about the registered native
H3 or U law. The two rails, infinitely many addresses, SWAP layers and
position reader are explicit premises.

## 8. Consequence for the decisive bridge

These results separate three contracts.

| Complete carrier and reading contract | What follows |
| --- | --- |
| Finite slots, finite positive account, finite reversible controller, fixed reader | Every output, including a fixed accepted-event output, is periodic from its first term; the Collatz start three rules out the proposed all-time bridge. |
| Infinite addresses with the explicit permutation (R7) and one token | Exact all-state Collatz semiconjugacy at constant amplitude account; unbounded address/history resources are retained and locality is not supplied. |
| Infinite two-rail carrier with the fixed local SWAP tick | Constant amplitude account and local reversible motion admit unbounded position readings; locality alone does not charge geometric extent. |

A useful new realization must therefore specify which resource controls
the complete address/clock/controller and the numerical range of its
reader. A coercive account on a *finite* complete carrier cannot be
imported into the scalar system through a bridge already disproved by
(R3). Conversely, preserving a noncoercive amplitude account on an
infinite carrier supplies no scalar height ceiling.

An infinite-address carrier with a reader uniformly bounded by the
amplitude account is not excluded. In fact CONTACT.md, Section 6,
proves exactly such a bound for its fixed four-port linear reader:
\(Q\ge(35/82)|L|^2\) whenever L is rational-valued. The unresolved
obligation is to realize every next scalar step on that complete
carrier with a sufficient finite input-derived budget, actual preparation
and occupied-memory continuation. The finite-carrier theorem does not
settle this broader class, and the address-only encoding of Section 6
does not provide the required coercive numerical reading.

This does not prove or disprove Collatz convergence. It does decide
two proposed shortcuts: the finite closed reversible bridge fails even
for a known convergent input, and account conservation alone remains
compatible with an explicit all-time reversible extension of the
scalar rule. The missing dynamic height inequality must use additional
proved structure; it cannot be replaced by either of those premises.

## Attribution and scope

The finite-permutation observation is elementary and already appears in
the cited public contact proof. Retaining information to make an
irreversible computation reversible is established computation theory,
not a new TWIST-J principle. See C. H. Bennett, *Logical Reversibility
of Computation*, IBM Journal of Research and Development **17** (1973),
525-532, [DOI 10.1147/rd.176.0525](https://doi.org/10.1147/rd.176.0525),
[publisher abstract](https://ieeexplore.ieee.org/abstract/document/5391327)
and [original-paper scan](https://www.dna.caltech.edu/courses/cs191/paperscs191/bennett1973.pdf).
That source supplies the general historical-information and reversible
computation background, not a claimed attribution of (R7).
The formulas (R7)-(R10) provide the full
particular construction used here, with their inverse and scope; no
priority is claimed. The scalar map and all address/reader choices
are supplied mathematical inputs. These results neither close
`QUADRATIC-MEMORY-NATIVE-CONTACT` nor identify any of these auxiliary
maps with the public native update.
