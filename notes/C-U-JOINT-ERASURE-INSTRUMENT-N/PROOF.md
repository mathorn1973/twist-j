# From native joint transfer to a conditional measurement instrument

**C-U-JOINT-ERASURE-INSTRUMENT-N. NON-CANONICAL / NO AUTHORITY.**

Author: A. M. Thorn. Date: 2026-09-14. Original proof and code: Apache-2.0.
Public preregistration and source custody: mathorn1973/twist-j issue #1002.
This is a completed successor of #1001, not a reopening of any predecessor.

**Status:** candidate-T for the theorems below; candidate-C for finite audits.
All statements are L1 mathematics on declared native and comparison carriers.
The requested physical measurement is NOT derived. The conditional instrument
explicitly admits phase measurement, its classical outcome record, conditional
phase correction and terminal projector measurement. Those premises cannot be
hidden inside a claim that measurement follows from U.

## 1. Scope, sources and the distinction being tested

The native source is the unchanged autonomous architecture

    Omega = N_0 x F5^6,
    theta_n = popcount(n) mod2,
    U(n,x) = (n+1,g_(z(x)+2theta_n mod5)(x)),
    z(x)=sum(x), (g_0,...,g_4)=(a,b,c,d,e).

The architecture is a declared premise, not a unique consequence of J alone.
The actual preparation rectangle, shot and counting-form joint representation
are the completed candidate mathematics of #1001. They do not place arbitrary
linear combinations of preparations inside Omega.

The new question has two separate answers. A phase-sensitive operation on the
retained source can conditionally restore all receiver coherence and yields a
complete correct algebraic instrument when a terminal measurement is admitted.
But no amount of native waiting on the frozen preparation/split supplies that
operation. This distinction is the scientific result, not an inconvenience to
omit from a positive summary.

The standard environment-assisted correction idea is prior art, not a new
TWIST-J mechanism. See M. Gregoratti and R. F. Werner, *Quantum Lost and Found*,
arXiv:quant-ph/0209025 (2002), DOI 10.1080/09500340308234541. Its abstract and
bibliographic record were checked. No theorem or code from that paper is
required by the self-contained proofs below, and it provides no native
TWIST-J implementation or physical selection law.

The current public QDD-INSTRUMENT-NONSELECTION theorem already warns that a
coupling controlled by target projectors is not independent selection evidence.
The conditional construction here respects that boundary: its last projector
measurement is explicitly an input, not a newly derived physical effect.

## 2. Native maps and the complete prepared shot [candidate-T]

Write a checkpoint as x=(a,b,c,d,q,r); generator letters and coordinate letters
are distinguished by context. All checkpoint arithmetic in this section is F5.
The five maps, read from the current reproduce/census/verify.py, are

    g_a(x)=(b,a,d,c,q,r),
    g_b(x)=(-c,-d,-a,-b,-q,-r),
    g_c(x)=(2-c,1-d+r,2-a,1-b-r,1-q,-r),
    g_d(x)=(2-a,1-b,3-c,4-d,1-q,1-r),
    g_e(x)=(2-a,1-b,3-c,4-d,2-q,1-r).

Their total-trace maps are respectively z, -z, 2-z, 2-z, 3-z. Thus trace
histories are functions of the starting trace and clock only. Every point of
X0={z=0} has, at origin-zero bits 0,1,1, the generator sequence a,c,e and trace
sequence 0,0,2,1. Direct composition gives the global affine WORD

    F(x)=g_e g_c g_a(x)
        =(d,c-r,b+1,a+r+3,q+1,r+1).                        (1)

U^3 equals (1) on X0. No assertion is made that it equals this word on all
F5^6. The distinction between a word in the kernel group and an actual
chronological U segment remains mandatory.

The 625-state Cartesian preparation is

    X(s,t,alpha,beta)=(t,alpha,-t-alpha-beta,beta,-s,s).     (2)

The source fiber depends only on s. Its receiver piston depends only on the
three independent variables t,alpha,beta. Every preparation lies in X0.
Equation (1) yields

    F X=(beta,-t-alpha-beta-s,alpha+1,t+s+3,1-s,1+s).       (3)

Using the fixed LOCAL output charts

    s'=r'-1,
    (t',alpha',beta')=(p4p'-3,p1p'-1,p1'),

(3) becomes

    (s,t,alpha,beta)->(s,t+s,alpha,beta).                   (4)

This controlled addition is derived before representation. It is not an
added gate at checkpoint level. The input/output charts differ, so abstract
iteration of (4) is not a native repeated-shot or reset law.

For t=alpha=beta=0, (2) is I_s=(0,0,0,0,-s,s), and (3) is

    O_s=(0,-s,1,3+s,1-s,1+s).                             (5)

The finite-set linearization of this blank-ready restriction is W e_s=f_s
 tensor m_s, where f_s=(1-s,1+s) and m_s=(0,-s,1,3+s) label the actual
fiber and piston outputs. They are basis labels, not scalar amplitudes.
All 25 pairs (f_s,m_t) occur in the active part of the output rectangle:
choose the initial receiver value t-s and spectators zero.

## 3. Scalar types, augmentation and the canonical QDD marking

Let E_Q=Q^5 with orthonormal label basis e_0,...,e_4. Define

    c=(1/5)sum_s e_s,
    Pi=I5-11^T/5,
    H_Q=ker(sum:E_Q->Q),
    u_s=Pi e_s=e_s-c.

The five u_s have the sole relation sum_s u_s=0 and Gram delta_st-1/5.
The correct joint encoding is Gamma=W restricted to H_Q. In particular

    Gamma(u_s)=f_s tensor m_s-(1/5)sum_t f_t tensor m_t,    (6)
    Gamma^*Gamma=I_(H_Q).

Equation (6) is a restriction to a canonical subspace, not a factorization of
raw W through the quotient E_Q/Qc without specifying a section. It retains
all the joint components established in #1001.

For the phase comparison extend COEFFICIENTS to K=Q(j), Phi5(j)=0, with
j*=j^-1. Put E_K=K tensor_Q E_Q and H_K=K tensor_Q H_Q. Their dimension over K
is five and four. The positive Hermitian interpretation is after the fixed
embedding into C; arithmetic identities are exact over K and therefore also
hold on the corresponding complex extension. This coefficient extension is
not the identification of the rational four-dimensional space H_Q with the
field K as a Q-vector space. Neither construction is a physical preparation
law. Field extension here is declared L1 comparison algebra, not a physical
L1-to-L5 or L6 lift.

There are also two legitimate but different cyclotomic MARKINGS of QDD.
Current Canon uses

    iota_B0(v)=v1+v2*j+v3*j^2+v4*j^3,
    iota_B0(1,1,1,1)=-j^4.

Its LOW line is Q*(-j^4), not Q*1. The #1000 shifted marking is

    A(v)=sum_(i=1)^4 v_i j^i=j*iota_B0(v),
    A(1,1,1,1)=-1.

Multiplication by j is an isometry of Tr(x*y*)/5. It carries the first marked
LOW line to Q*1. This explains the apparent naming discrepancy without
changing any canonical target or selecting a physical context after a test.
The constant line Qc OUTSIDE H_Q is neither of these LOW lines.

In simplex coordinates use the injective map B:Q^4->H_Q,

    Bv=sum_(i=1)^4 v_i u_i,
    B^*B=G=I4-11^T/5.

Freeze, as in the preregistration,

    P0=(5/4)u0 u0^*,
    P1=Pi-P0.                                             (7)

They are self-adjoint orthogonal projections and sum to identity on H. Their
pullbacks are E_low=11^T/4 and E_high=I4-E_low. If s=sum_i v_i, then

    m(v)=||Bv||^2=sum_i v_i^2-s^2/5,
    w0(v)=||P0 Bv||^2=s^2/20,
    w1(v)=||P1 Bv||^2=sum_i v_i^2-s^2/4.                  (8)

All comparisons in this note keep the same marking and these exact targets.

## 4. All-time native retention of the distinguishing source [candidate-T]

### Theorem 1

For every preparation (2), every n>=3 has

    r_n(s,t,alpha,beta)=epsilon_n*s+rho_n,
    epsilon_n=(-1)^(n-3) in F5,                            (9)

where rho_n is independent of all four preparation variables. The five
source-fiber outputs are pairwise distinct at every such fixed time.
For each fixed s, the map from the 125 receiver preparations to its current
piston output remains injective.

**Proof.** All preparations have the same initial trace. The trace update
above proves that they share every subsequent trace and selected generator.
At n=3, (3) gives z=1 and r=s+1, so epsilon_3=1 and rho_3=1.
On {z=1,4}, direct selection gives

    (z,theta)=(1,0): b, output trace4;
    (z,theta)=(1,1): d, output trace1;
    (z,theta)=(4,0): e, output trace4;
    (z,theta)=(4,1): b, output trace1.

Thus this set is closed. Only b,d,e occur afterwards. Each negates r and adds
respectively 0,1,1. If delta_n is that selected constant, then

    epsilon_(n+1)=-epsilon_n,
    rho_(n+1)=delta_n-rho_n.

This proves (9) by induction for every n, without a finite-prefix inference.
Its slope never vanishes, hence different s always give different r.
The complete q,r fiber is likewise independent of t,alpha,beta. For fixed s,
the piston part at every step is an affine permutation of its four
coordinates with invertible signed-permutation linear part; the c step's
r-dependent displacement is fixed on that slice. An injective initial
receiver map therefore stays injective. QED.

Theorem 1 does not infer a physical observer from this persistent information.
It identifies an obstruction for the declared raw fiber/piston split.

### Corollary 1: native waiting does not enlarge the detector effect class

At a fixed n>=3 the finite representation has the form

    V_n(e_s tensor b)=f_(n,s) tensor A_(n,s)b,              (10)

where the five source vectors f_(n,s) are orthonormal, and A_(n,s) is an
isometry from the initial 125-dimensional receiver representation into its
current raw piston representation. For a normalized, source-independent
receiver density R and any detector-only effect 0<=D<=I, the induced source
matrix has entries

    <f_(n,s),f_(n,t)> Tr(R A_(n,s)^* D A_(n,t)).

It is therefore diag(w_s), with

    w_s=Tr(R A_(n,s)^* D A_(n,s)), 0<=w_s<=1.

On H its effect is

    F(w)=Pi diag(w) Pi.                                   (11)

This conclusion includes arbitrary coherent or mixed initial receiver readies
and arbitrary processing ending on the detector alone. The same result is
valid before n=3 as well, but no extra claim is needed for the waiting test.
It does not include an intermediate state-changing measurement, reset,
source-dependent ready, adaptive stopping which changes the contract, or a
different physical subsystem partition.

For completeness, the map w->Pi diag(w) Pi is injective for five coordinates.
If it vanishes on H, evaluating its quadratic form on e_i-e_j gives
w_i+w_j=0 for each i!=j. Three distinct indices imply all w_i=0. Therefore
the UNIQUE coefficients for P0 are

    w=(5/4,0,0,0,0),                                      (12)

since Pi e0e0^* Pi=u0u0^*. They violate 0<=w<=1. Consequently waiting for any
finite number of actual future U ticks cannot repair #1001's sharp-detector
obstruction on this fixed family and split. This is an all-time scoped
negative theorem, not a finite numerical absence result.

## 5. A target-independent conditional phase eraser [candidate-T]

Let S f_s=f_(s+1), with indices modulo five, be the marked source C5
permutation. Define

    v_k=sum_s j^(ks) f_s,
    R_k=v_k v_k^*/5=(1/5)sum_(t=0)^4 j^(kt) S^t,
    Z m_s=j^s m_s.                                        (13)

The root sum sum_s j^(ks) is five for k=0 and zero for k!=0. Hence

    v_k^*v_l=5 delta_kl,
    R_k^*=R_k,
    R_k R_l=delta_kl R_k,
    sum_k R_k=I5,
    Z^*Z=I5.

These are spectral projectors of the marked native source symmetry. A
spectral projector is a LINEAR COMBINATION of symmetry powers, not a
chronological composition of them. Its existence in a representation is
not an operation executed by the next native U step.

### Theorem 2: conditional recovery

For every x=sum_s x_s e_s in H_K,

    A_k x := (R_k tensor I) Gamma x
            =(v_k tensor Z^(-k)x)/5,                     (14)

and with the ADMITTED receiver correction Z^k,

    E_k x := (I tensor Z^k) A_k x
            =(v_k tensor x)/5.                           (15)

Moreover E_k^*E_k=I_H/5 and sum_k E_k^*E_k=I_H.

**Proof.** Since R_k f_s=j^(-ks)v_k/5, applying R_k to the source factor in
Gamma x=sum_s x_s f_s tensor m_s proves (14). Multiplying each receiver m_s
by j^(ks) proves (15). Since ||v_k||^2=5, the pullback Gram of (15) is
5/25 times identity. Summing five recorded alternatives gives identity.
QED.

There are no square roots in these exact branch formulas. At the normalized
complex-state level one could use v_k/sqrt5, but that representation is not
needed for the arithmetic.

The source state after a fixed corrected branch is v_k independent of x;
the receiver contains x. There are not two independent copies of the unknown
amplitude. The operation has erased the source's distinguishing label in
this conditional description, not cloned it.

### The consequence of forgetting the phase without correction

For every density operator rho on H, source contraction of (14) gives

    Tr_f(A_k rho A_k^*)=(1/5) Z^(-k) rho Z^k.

Summing k without its correction gives

    (1/5)sum_k Z^(-k) rho Z^k=diag(rho_00,...,rho_44).     (16)

Indeed an off-diagonal entry s,t gains the root sum
(1/5)sum_k j^(k(t-s)), which vanishes exactly when s!=t. By contrast,

    sum_k Tr_f(E_k rho E_k^*)=rho.                         (17)

Equations (16)-(17) show why reading only the old detector record is
insufficient. The missing phase record and correction are consequential,
not optional notation. However the note does NOT supply the physical
operations which produce that record or execute that correction.

## 6. A complete conditional QDD instrument [candidate-T]

Now explicitly admit a terminal receiver measurement of the target pair
(7). This is the only point where those targets enter the recovery scheme.
It is NOT an independently derived native measurement.

For k in F5 and o in {0,1}, define the ten branch maps

    B_(k,o)=(I tensor P_o Z^k)(R_k tensor I) Gamma.

By (15),

    B_(k,o)x=(v_k tensor P_o x)/5.                         (18)

### Theorem 3: effects and complete post-states

The branch effects satisfy

    B_(k,o)^* B_(k,o)=P_o/5,
    sum_k B_(k,o)^* B_(k,o)=P_o,
    sum_(k,o) B_(k,o)^* B_(k,o)=I_H.                       (19)

For every density matrix rho supported on H, the outcome-o receiver map
obtained by retaining o, tracing out the source and forgetting k is exactly

    I_o(rho):=sum_k Tr_f(B_(k,o)rho B_(k,o)^*)
             =P_o rho P_o.                               (20)

**Proof.** Equation (18), v_k^*v_k=5 and P_o^*P_o=P_o imply the first equality
in (19), and the other two follow by summation. For the full post-state,

    B_(k,o)rho B_(k,o)^*
      =(v_k v_k^*) tensor (P_o rho P_o)/25.

Its source trace is (1/5)P_o rho P_o. Summing k proves (20). The proof applies
to every matrix, not merely diagonal densities. QED.

P0+P1=Pi, so the instrument is complete on the DECLARED H domain. An ambient
implementation on E5 can use P0 and I5-P0; these act the same on supported
H inputs. This observation changes neither the declared target nor its
native realization status.

For a normalized pure input x and a nonzero branch, the conditional receiver
state is the ray of P_o x, or in density notation

    rho_o=P_o |x><x| P_o / ||P_o x||^2.                   (21)

It is rank one. This repairs the post-state defect as well as the effect
weights, but only under the explicit extra operations of (13)-(18).
The unnormalized algebraic branch weights are ||P_o x||^2/5 for each k, and
sum_k yields ||P_o x||^2. They become operational probabilities only after a
physical interpretation of instruments and occurrence is independently
provided. U alone has not selected an actual k or o.

### Ordered repeatability, not a claim of native apparatus reset

On the same fixed target pair, the abstract second instrument has

    I_p(I_o(rho))=P_pP_o rho P_oP_p
                 =delta_po P_o rho P_o.                  (22)

Thus nonzero branches are repeatable in the mathematical instrument sense.
Equation (22) assumes that the conditional apparatus operations are available
for each use. It is NOT a demonstration that the native transient returns to
its initial ready, that a pointer is reset, or that records persist in a
physical apparatus.

For a nonzero rational v with x=Bv, the normalized algebraic weights are

    q0=s^2/[20 sum_i v_i^2-4s^2],
    q1=1-q0.                                               (23)

The exact witnesses, not measured data, are

| v | m | w0 | w1 | (q0,q1) |
|---|---:|---:|---:|---|
| (1,1,1,1) | 4/5 | 4/5 | 0 | (1,0) |
| (1,0,0,0) | 4/5 | 1/20 | 3/4 | (1/16,15/16) |
| (1,-1,0,0) | 2 | 0 | 2 | (0,1) |
| (0,0,0,0) | 0 | 0 | 0 | ZERO_SUPPORT |

If x=0, all ten maps return zero and no normalization is performed. If x!=0
but P_o x=0, that branch is NO_BRANCH, not a normalized zero vector or a
physical event of amplitude zero. Algebraic support tagging is distinct from
the native distinction between no arrival and a present zero-valued label.

## 7. Minimum erasure resources in the frozen class [candidate-T]

Consider any finite rank-one source effect family

    E_lambda=a_lambda a_lambda^*,
    sum_lambda E_lambda=I5,

and a diagonal unitary receiver correction D_lambda for each recorded
outcome. After contraction with a_lambda on the source, the receiver map
before correction is

    K_lambda=diag(conjugate(a_(lambda,s))).                (24)

The class requires universal recovery: each nonzero branch on ALL H is a
scalar multiple of identity after its correction,

    D_lambda K_lambda|H=c_lambda I_H.                     (25)

### Theorem 4

Every nonzero branch satisfying (25) has equal coordinate magnitudes and
state-independent coefficient

    p_lambda=|a_(lambda,s)|^2=|c_lambda|^2,
    0<p_lambda<=1/5.

Completeness gives sum_lambda p_lambda=1, so at least five nonzero rank-one
outcomes are necessary. The five spectral projectors (13) attain equality.
A single universally recovering postselected branch has coefficient at most
1/5 in this class.

**Proof.** Let d_s be the diagonal entries of D_lambda K_lambda. Applying
(25) to e_i-e_j forces d_i=d_j=c_lambda for every pair, hence each
|a_(lambda,s)|=|c_lambda|. If c_lambda=0, all entries of a_lambda vanish,
so the effect is zero and can be dropped. Otherwise the effect has the sole
nonzero eigenvalue ||a_lambda||^2=5p_lambda. Since the other effects are
positive and the family sums to identity, E_lambda<=I5, giving 5p_lambda<=1.
Each diagonal entry of completeness gives sum_lambda p_lambda=1. At least
five nonzero summands, each at most1/5, are required. Taking
 a_lambda=v_lambda/sqrt5 in the complex comparison realizes p_lambda=1/5
for all five. The square root here only describes normalized effect vectors;
the exact projectors and executed arithmetic remain square-root-free. QED.

Even demanding only the branch norm to be a scalar multiple of identity on
H forces equal magnitudes, because diagonal compression to H is injective
as proved below (11). Thus unequal label magnitudes cannot be hidden by a
phase correction. This observation does not enlarge the theorem to arbitrary
physical recovery architectures or quantify physical memory cells.

The number five is a rank-one effect resource bound at the specified scope.
It is not a proof of five physical worlds, a new independent clock, a minimum
physical outcome-storage dimension for all measurements, or a Born law.

## 8. Native support obstruction before any QDD target [candidate-T]

### Theorem 5

In the frozen raw preparation/output representation, the phase eraser
R0 tensor I cannot be implemented on Gamma H by a finite native continuation,
nor by a composition of monomial raw maps and diagonal filters.

**Proof.** The vector u0=(4,-1,-1,-1,-1)/5 has all five coordinates nonzero.
Therefore Gamma(u0) has exactly five nonzero coefficients, on f_s tensor m_s.
Every finite deterministic native map sends each raw basis state to one raw
basis state. Its linearized matrix has exactly one nonzero entry per input
column, whether or not it is globally injective. Consequently a linear
combination of five basis states has at most five output support points.
On the fixed trace slice the native map is in fact injective, by Theorem 1,
but injectivity is not needed for the upper bound. Diagonal filters cannot
create new nonzero coordinates, and monomial maps only move/rescale them.
The same bound survives arbitrary finite compositions of these operations.

By contrast, (14) with k=0 gives

    (R0 tensor I)Gamma(u0)=(v0 tensor u0)/5.

Every one of its 25 coordinates is nonzero because v0 is the all-ones vector
and u0 has no zero coordinate. It cannot equal the output of any admitted
native/monomial sequence on Gamma(u0). QED.

The support count is in the ACTUAL active output rectangle, where all 25
pairs are allowed native state labels, not in an artificially duplicated
space. A sum of symmetry matrices is not a product of their native steps.
Neither changing notation nor finding the projector in a group algebra
executes that projector.

Theorem 5 is deliberately representation-specific. It does not exclude a
non-monomial preparation encoding, an extra resource state, another subsystem
partition, a history-based physical reading, or a separately justified
coupled apparatus law. It proves that this proposed operation is not
already provided by the frozen raw U continuation.

## 9. What has, and has not, reached measurement

The exact mathematical chain now reads

    native prepared U^3
      -> Gamma x
      -> ADMITTED source phase measurement R_k
      -> ADMITTED phase record k and receiver correction Z^k
      -> recovered receiver amplitude x
      -> ADMITTED target measurement P_o
      -> exact branch weights and P_o rho P_o.

The recovery segment preceding P_o is independent of the target projector.
It does not remove the physical debt of R_k or Z^k. The last segment includes
measurement in its premises. Thus a statement that this whole chain derives
measurement from U would be circular.

The physical apparatus manifest therefore has the following disposition:

| Obligation | What this candidate supplies | Physical status |
|---|---|---|
| Native finite preparation family | Explicit625-state Cartesian family | No law realizing arbitrary amplitudes |
| Source/receiver split | Raw fiber/piston mathematical split | No spatial or physical identification |
| Coupling | Actual origin-zero U^3 on that family | Only that finite prepared scope |
| Joint amplitude carrier | Exact Gamma and counting-form scalar extension | No physical superposition premise derived |
| Phase-sensitive source reading | Explicit complete spectral R_k | Operation not native; admitted |
| Outcome phase record and correction | Exact conditional Z^k recovery | Record/actuation not provided by U |
| Sharp target effects | Exact after explicitly admitting P_o | Not independently realized or selected |
| Post-state | Exact conditional P_o rho P_o on all supported densities | No physical realization certificate |
| Exclusive event/occurrence | Algebraic ten-branch family | No actual selected k,o or sampling law |
| Zero support | Total algebraic tags, no division by zero | No physical zero-arrival event semantics |
| Persistence/update/reset | Only native retained source theorem | No new instrument archive or reset law |
| Complete physical apparatus class | Two narrow mathematical classes | Physical class completeness unprovided |
| L1-to-L5 and L6 gates | None asserted or passed | Open |

Assigning k=n mod5 would name a phase but would not apply R_k. A reader may
label a trajectory; a label cannot stand in for a proved source-state update.
Similarly a coherent dilation describes a branch structure without selecting
one actually observed branch. Neither a mixture of branch matrices nor their
algebraic normalization supplies an occurrence mechanism.

The completed result is therefore a conditional instrument and a native
boundary. QDD-INSTRUMENT-APPARATUS remains O; its physical fields are not
partially certified by this note. No necessity of a new fundamental axiom,
no exhaustion of all L1 readings, and no forced move to L2 is claimed.

## 10. Preregistration, audit and exact custody

The public specification is issue #1002, created2026-09-14T16:06:23Z. Its
complete sources were frozen in comment5667084913 before either scientific
execution. They were read back from GitHub and their returned Git identities
match the local content identities:

| source | bytes | Git blob | SHA-256 |
|---|---:|---|---|
| audit.py | 9720 | 8a876f2886c6c8309ae2f6fe9f117d0fe39d37cb | 96a521f74ca6cdc9157fbbdd5ccc7e6426503a849a44079db10ab475b3ae560c |
| crosscheck.py | 8987 | 92fafc54b305a28246a0a7afaf219dffc51e155c | 4905428dea1829a88b8727919d3c74654d8976cf429694e18483e8c85622391d |

Both first scientific runs passed with unchanged sources, exit0 and empty
stderr. The frozen execution budget was120 seconds per source; neither run
timed out. The runtime is Python3.13.5, Debian GNU/Linux13 (trixie), x86_64,
isolated-I, explicit C.UTF-8 locale, fixed hash seed and UTC.

- audit.py first start2026-09-14T16:17:41.696826Z:246249 assertions;
  stdout380 bytes, SHA-256
  `2222081297d5f9f31d276cb1a39073fdba8281f2d29027ab83c75d7c19602af7`.
- crosscheck.py first start2026-09-14T16:18:02.456558Z:243141 assertions;
  stdout318 bytes, SHA-256
  `96a7f56186626a7c8ebf1ffa0a1404eda55878dbc93f7a38b857bc0dfc5b8599`.
- Complete common summaries are byte-identical:7767 bytes, SHA-256
  `f6af9c526bc32b428c2636d48d93d85e439f42d6dcb3c80aafc44c32679a262b`.
- The complete625 preparation r-histories at129 successive states are retained
  in DETAILS.json:149423 bytes, SHA-256
  `f4eb485b16bc010ec9b898579cd9b4de3ae45890cb3f4b2a7b179d6dd0aedd5f`.

One streaming container invocation was rejected by infrastructure before a
subprocess or run directory existed. A filesystem/process inspection confirmed
no scientific execution. The two ordinary invocations above are the first
runs of the actual programs. No failed scientific run was repaired or hidden.

The first path uses direct six-coordinate maps and Q[X]/Phi5 arithmetic.
The second independently constructs seven-dimensional homogeneous affine
matrices, a cyclic five-term group-ring quotient, spectral projectors from
powers of the source permutation, and complete Kronecker branch matrices.
Neither imports the other or any predecessor verifier. Both test all16
basis dyads of the density map and all625 rational-vector norm cases, including
zero handling. The complete summaries include every shared native trace,
generator, phase frame, target matrix and exact witness, not only a PASS flag.

Total489390 counts exact assertions, not independent experiments. These are
two same-session implementations, not blind independent-agent confirmation.
One architecture is not the public two-architecture gate. Universal statements
are established by the written proofs;128 simulated ticks do not prove an
all-time result. The finite regression has624 supported vectors, one zero,
84 supported zero-LOW cases and4 supported zero-HIGH cases.

## 11. Public basis and non-promotion

Operational authority is Public Canon v85, declared in STATUS.md on main
`7243f81016508574bf731b53d48b54303a6ff03d`. The annotated canon-v85 tag peels to
that commit. Content commit is
`f7b98cb701f120d1cf807955aea1ee035d8376fe`, with declared617994-byte Canon and
SHA-256 `c96d06521305c7c6ab046de0be62a3309f05908eb8a82ed1f1f1c86575718a41`.

STATUS, POLICY, post-cutover AGENTS, CORE, FRONTIER, SHA256SUMS, relevant
Registry rows and the original native maps were read. The same immutable
ancestry/hash validation of the preceding session remains applicable. Required
two-architecture run34745094563 and publication run34748407379 were freshly
confirmed successful, including full activation and immutable-asset validation.
No new local full Canon replay is claimed.

The direct remote-head command failed DNS; the GitHub connector enumerated
130 remote heads. Exact candidate and related-issue searches found no collision.
The code index remains incomplete, so this note claims no complete formal
P-probe preflight. It is analytical incubation with issue and Git-blob custody.
No file commit, PR, Canon, Registry, Frontier, gate, workflow, release, native
operation or predecessor is changed. The ZIP is a reference package, not
scientific authority. A public promotion requires separate review and fold.
