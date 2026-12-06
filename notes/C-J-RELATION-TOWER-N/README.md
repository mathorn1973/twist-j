# Relation tower: transfer, observation and delayed correction

**NON-CANONICAL / NO AUTHORITY.** Candidate **C-J-RELATION-TOWER-N**.
Owner: A. M. Thorn / Codex-Relation-Tower-20261130.
Claim: [#2173](https://github.com/mathorn1973/twist-j/issues/2173).
Placement: **NOT_APPLICABLE**, pure arithmetic and observation maps.

This package studies one precise question: when a quadratic relation becomes
another arithmetic value, which structure survives the transfer and which
information is lost? It supplies exact proofs and a separately frozen finite
audit. It supplies no physical apparatus or unstated lift between L1-L6.

The all-domain derivations are **candidate-T**. Numerical audit outcomes and
their actual runtime scope belong to RESULT.md and RUN.md. A same-session
opposition program is not independent external confirmation. No mathematical
priority is asserted for these formulations or their classical ingredients.

Both frozen first-run programs completed all A-E domains with zero failures
and zero undefined cases on Linux x86_64, CPython 3.12.14. Their observed
fibre counts, four-correction delay distribution and complete 124-witness
digest agree. [Exact comparison](RESULT.md) and [source/run custody](RUN.md)
state the finite evidence and its limits.

## 1. Main results

| Result | Exact scope | Proof |
|---|---|---|
| A relative norm is the defect between taking a trace and applying the Frobenius correction in the opposite order | Every stage of an unramified quadratic two-adic tower | [NORM.md](NORM.md) |
| Norm fibres and trace-norm fibres have explicit finite sizes | Every precision n, with residue size q as specified | [NORM.md](NORM.md) |
| Trace and norm at precision 2n-1 determine a conjugate orbit at precision n; 2n-2 does not suffice uniformly | Both quadratic stages, and the stated general unramified setting | [NORM.md](NORM.md) |
| Two fixed linear reference readings recover the oriented element at precision n | The explicit trace pairing, not two isolated norm measurements | [NORM.md](NORM.md) |
| The odd-s two-correction form is literally a norm in the lower two-adic layer of Q_2(zeta_5) | Q_2(sqrt(-3))=Q_2(sqrt(5)); no global identification | [NORM.md](NORM.md#11-the-two-correction-quadratic-form-in-this-tower) |
| The anchors 0,1,J and phase/Galois covariance select one integral section of the 16 binary residue classes | O=Z[zeta_5], with the anchors included as assumptions | [DYNAMICS.md](DYNAMICS.md) |
| The same scalar Collatz map and the same symmetries permit a free mixed coefficient 3-gamma | The explicit family F_gamma, gamma in Z | [DYNAMICS.md](DYNAMICS.md) |
| Odd N common-deadline omissions have delay 0; N=2 has delays 1 or 2; every even N>=4 admits every positive delay | Actual positive original Collatz inputs, altered comparison trajectories | [DEADLINES.md](DEADLINES.md) |
| A fixed four-omission schedule admits every additional delay at least three | x0=4351+65536h, omitted times 0,8,12,14 | [DEADLINES.md](DEADLINES.md) |
| A fixed five-adic reading permits arbitrarily long strict growth, with sharp entry cost | x0=2^N*5^r-1, its first N actual positive steps | [SIZE.md](SIZE.md) |

## 2. The transfer identity and the two different axes

Write

\[
O=\mathbb Z[j],\quad \Phi_5(j)=0,\quad J=1+j^2,
\quad\sigma(j)=j^2,\quad\delta(x)=\frac{\sigma(x)-x^2}{2}.
\]

The numerator is divisible by two in O. The basic quadratic relation is

\[
\delta(x+y)=\delta(x)+\delta(y)-xy.
\]

For a quadratic conjugation c commuting with sigma, define
T(x)=x+c(x) and N(x)=x*c(x). Then

\[
\boxed{N(x)=T(\delta x)-\delta(Tx).}
\]

The product between the two conjugate contributions is exactly the correction
needed to compare the two orders of operation. The norm lands in the lower
ring, where the same construction applies again. In the unramified tower

\[
A_r=W(\mathbb F_{2^{2^r}}),\quad A_0=\mathbb Z_2,
\]

this gives at every quadratic step

\[
N_r=T_r\delta_r-\delta_{r-1}T_r.
\]

There are two indices with different meanings. Increasing n in A_r/2^n A_r
adds precision to a fixed carrier. Increasing r enlarges the carrier itself.
The fixed four-dimensional two-adic completion of Q(j) is r=2; arbitrarily
large r is not already contained in that field. Neither index is a theorem
about TIL type order, physical time, or a self-interpreting physical reader.

The Frobenius correction and its addition/product laws are classical
p-derivation identities. The predecessor
[C-J-FROBENIUS-TRANSFER-N](https://github.com/mathorn1973/twist-j/tree/7cdfe0a4a98063e0b85114c369e8b34205a63782/notes/C-J-FROBENIUS-TRANSFER-N)
records the immediate arithmetic transfer and its scope. This package extends
the observation and delay analysis; it does not rename the predecessor.

## 3. Information loss is an exact fibre, not an unspecified disappearance

For units modulo 2^n the norm kernels in the fixed tower have sizes

\[
\begin{array}{c|c}
K_2\to E&5\cdot4^{n-1}\\
E\to\mathbb Q_2&3\cdot2^{n-1}\\
K_2\to\mathbb Q_2&15\cdot8^{n-1}.
\end{array}
\]

Here K_2=Q_2(j) and E=Q_2(sqrt(5)). Two units have equal norms precisely when
their ratio belongs to the appropriate kernel. These counts describe exactly
how many inputs a norm reading identifies. They do not require a probability
distribution, a Shannon entropy, or a physical storage model.

Adding the trace helps but still loses precision near the fixed subring. In
the trace-one basis x=a+bu, u^2-u+d=0, the collision condition is exactly

\[
c(c+b)=0\pmod{2^n}.
\]

If r=v_2(b), the fibre has 2q^r elements when n>2r, and q^floor(n/2)
otherwise. This produces the sharp uniform orbit threshold 2n-1.

By contrast, the pair of fixed linear readings

\[
R(x)=(T(x),T(ux))
\]

has a unit determinant 1-4d, so it recovers the entire oriented element at
the same precision. Realizing those readings by norm polarization also uses
the common baseline norm. The statement is not a measurement-count shortcut.

Infinite repetition of a lossy reading need not repair it. Under delta the
four-state tail of J has full-state/trace/norm periods 4/2/1; its norm history
also agrees with the fixed state -1. In the local quadratic layer there are
six exact states of norm three whose norm histories agree forever, although
two are fixed and four belong to two-cycles. These are complete cycle proofs,
not conclusions extrapolated from a finite sample.

## 4. Relation strength is not fixed by the shared symmetry alone

The selected section is

\[
R=\{0\}\cup\mu_5\cup J\mu_5\cup\sigma(J)\mu_5.
\]

It consists of the unique sums with at most two distinct fifth roots. Its
exact norm fibres have sizes 1,5,5,5, at values 0,1,phi^2,phi^(-2).

For its section r define

\[
F_\gamma(x)=\delta(x)+\frac{(x+r(\bar x))^2}{2}
                +\gamma\delta(r(\bar x)),\qquad\gamma\in\mathbb Z.
\]

Every member preserves O, equals shortcut Collatz on Z, commutes with sigma,
satisfies F_gamma(jx)=j^2 F_gamma(x), and drops the precision of a nonzero
same-branch difference by exactly one. Yet for distinct fifth roots u,v,

\[
\boxed{F_\gamma(u+v)=2u^2+(3-\gamma)uv+2v^2.}
\]

Thus even all scalar Collatz histories and these two symmetries leave the
mixed relation coefficient free. This is a proved obstruction to that stated
uniqueness inference. It does not dispute the uniqueness of delta once its
Frobenius lift sigma has been fixed. Selecting F_0 is an additional declared
rule; a physical selection of gamma would require its own evidence.

## 5. Delays and the limit of a single parity bit

For corrections sharing deadline d, the normalized difference satisfies

\[
q_{t+1}=3^{b_t}q_t
\]

at an ordinary step, and

\[
q_{t+1}=3^{b_t}q_t+(m_t-2^{k_t}q_t)^2
\]

at an omitted correction. At the deadline it is a positive sum of odd
squares with weights powers of three. Therefore

\[
q_d\equiv N_0+3N_1\pmod8.
\]

The first different parity occurs at d+v_2(q_d). This determines the complete
two-omission case. At four or more even omissions the lowest residue can
vanish while higher input digits determine arbitrarily deep additional
cancellation. The realization theorem in DEADLINES.md constructs actual
positive input classes for every prescribed suffix-parity word.

For the fixed four-omission schedule the difference P(h) has degree sixteen.
For each r in {0,1}, G_r(H)=P(2H+r)/8 is an integral polynomial with odd
linear coefficient and even higher coefficients. It is consequently an
isometry and a permutation modulo every power of two. Choosing a residue of
H forces any prescribed finite delay at least three. The theorem is this
all-precision argument, not a count of successful examples.

The unbounded delay does not imply unbounded positive Collatz growth: the
comparison orbit has been altered and may be negative. SIZE.md states the
separate exact positive-growth fact and its entry cost.

The two-correction expression has a more specific connection to the norm
tower. Write s=2r+theta and u=3^r*m, so Q=z^2+3^theta*u^2. At theta=1,
the local element beta=1+2omega in E satisfies beta^2=-3 and
Q=N_(E/Q2)(z+u*beta). Its argument has exact valuation one, so its norm
has valuation two. At theta=0 the Gaussian norm is ramified at two and
gives valuation one for odd z,u. At five the former quadratic form is
anisotropic and the latter splits. This is an exact local explanation of
the same parity switch, with its global and ramified-ring limitations
stated in NORM.md Section 11.

## 6. Evidence and custody map

- [PREREG.md](PREREG.md): the published finite audit contract, frozen before
  program authorship and scientific execution.
- NORM.md, DYNAMICS.md, DEADLINES.md, SIZE.md: self-contained proof scopes.
- verify.py and break.py: separately authored complete audit implementations;
  the opposition source is frozen before its author may see the primary.
- EXPECTED.txt and BREAK.txt: complete first-run scientific stdout.
- RUN.md: source pins, full public byte readback, commands and neutral runtime.
- RESULT.md: condition-by-condition comparison, actual limitations and verdicts.
- PROMO-C-J-RELATION-TOWER-N.md: bounded handoff for possible later review.

The two programs intentionally use different arithmetic representations and
data paths. Agreement on one architecture is a finite cross-check. The
repository's ordinary two-architecture checks do not execute these notes
programs and do not promote this evidence.

## 7. Public basis and collision boundary

The public basis is main commit
`43831646f7fc4b099a17ddb2897046ac69d4339b`, Public Canon v118. STATUS, POLICY,
AGENTS, CORE and FRONTIER were read before this work. The declared content,
annotated tag, five normative hashes and required main checks were verified.
This branch changes only the named notes directory.

Existing owners CARRY-PENTAD, CARRY-QUADRATIC-SYMMETRY,
J-BINARY-NORM-DESCENT, J-BINARY-NORM-INDEX and RAMIFIED-TM-LIFT remain
unchanged. The order-15 binary layer and the five-point quadratic geometry
are already owned results, not new discoveries here. Open predecessor work
#2171/#2172 and #2080 retains its own scope. Earlier Collatz work and the
user's reported finite counts are context, not evidence silently imported
into this candidate. The exact present domains are those in PREREG.md.

No attached historical Canon, discussion transcript or higher internal
version is treated as current authority. No Canon, registry, workflow,
formal probe, release or site is modified by this package.
