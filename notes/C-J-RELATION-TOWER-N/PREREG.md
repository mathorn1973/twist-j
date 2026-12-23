# Relation tower: frozen finite audit contract

NON-CANONICAL / NO AUTHORITY. Candidate C-J-RELATION-TOWER-N.
Owner: A. M. Thorn / Codex-Relation-Tower-20261130.
Claim: https://github.com/mathorn1973/twist-j/issues/2173
PUBLIC basis: 43831646f7fc4b099a17ddb2897046ac69d4339b, Public Canon v118.
Placement: NOT_APPLICABLE, pure arithmetic and observation, no L1-L6 lift.

## 1. Exposure, custody and status

The equations, proposed proofs and explicit witnesses below were derived in
conversation before this contract. This is a result-exposed exact audit, not
blind discovery. No program implementing this candidate has yet run.

Publish and read back this contract before authoring the accepted programs.
The primary and opposition programs are authored separately from this contract.
The opposition author must not read verify.py before freezing break.py in Git.
Both accepted source files must then be publicly pinned and read back byte for
byte before either executes. Compilation/static source review is not execution.
Record the contract commit, execution-source commit and all three SHA-256 hashes.
No amendment, rebase, force push, threshold change or silent retry is admitted.

One completed run per accepted program, in sequence, is the prospective audit.
Each runs from the repository root on Linux, CPython 3.12, standard library only,
with LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and
PYTHONDONTWRITEBYTECODE=1. Per-program ceiling: 600 seconds.
All scientific arithmetic is integer or exact rational arithmetic. No floats,
sampling, fitted data, external service or unpinned scientific dependency.

Save complete stdout as EXPECTED.txt and BREAK.txt. RUN.md records commands,
source readback, runtime, exit codes, byte counts, stderr disposition, hashes,
timings and source integrity before/after. RESULT.md compares every scope below.
Written all-domain proofs are candidate-T; finite execution is candidate-C on
its actual architecture. Same-session assistance is not external independence.
Notes-only repository CI does not execute these programs and is not another
scientific architecture. No Canon promotion, merge or release is included.

## 2. Fixed carriers and conventions

O = Z[j], Phi_5(j)=0; J=1+j^2; phi=-j^2-j^3; sigma(j)=j^2;
c=sigma^2; h(x)=x*c(x); delta_K(x)=(sigma(x)-x^2)/2.
All divisions by two used on O must be verified coefficientwise exact.
The real ring is A=Z[phi], phi^2=phi+1, kappa(phi)=1-phi,
delta_E(a)=(kappa(a)-a^2)/2. On Z use delta_0(n)=(n-n^2)/2.
For a coefficient vector modulo 2^n, v_2 is the minimum coefficient valuation,
capped at n; zero has capped value n. For a nonzero ordinary integer, v_2 is
the usual exact exponent in its absolute value. Never assign a finite v_2(0).

Two unramified quadratic presentations are used:

* lower: base A0=Z, u=phi, u^2-u-1=0, d=-1, residue size q=2;
* upper: base A1=Z[phi], u=phi*j, u^2-u+phi^2=0, d=phi^2,
  residue size q=4. Its top ring is O. The identity j=(phi-1)*u gives
  an integral comparison of this tower basis with the cyclotomic basis.

For x=a+b*u in either quadratic level:

    T(x)=2a+b
    N(x)=a^2+a*b+d*b^2
    conjugate(x)=(a+b)-b*u
    w=2u-1, Delta=1-4d, w^2=Delta
    R(x)=(T(x),T(u*x))=(2a+b, a+(1-2d)b).

The reference inverse is

    a=((1-2d)R0-R1)/Delta, b=(2R1-R0)/Delta.

Delta is a unit at two. A norm, a trace and a reference reading must never be
silently interchanged. These are finite algebraic readings, not devices.

## A. Norm and trace fibres, all inputs in frozen finite rings

Enumerate every x in the lower quadratic ring modulo 2^n for n=1,...,7,
and every x in the upper quadratic ring modulo 2^n for n=1,2,3.
There are respectively sum(4^n)=21844 and sum(16^n)=4368 inputs.
Group the ACTUAL values of N, (T,N) and R before comparison with predictions.

A1. For the relative norm, the zero fibre has q^(2*floor(n/2)) inputs.
Every nonzero image has even valuation and every possible base-ring value
of even valuation below n occurs. Each nonzero fibre has
(q+1)*q^(n-1) inputs. In particular the unit-kernel sizes are
3*2^(n-1) and 5*4^(n-1) on the lower and upper levels.
On the upper rings also compose the two norms and verify the absolute norm
unit-kernel count 15*8^(n-1). This finite absolute check does not substitute
for the general degree-four proof.

A2. For x=a+b*u put r=v_2(b), capped at n. The fibre of (T,N) containing x
has exactly 2*q^r inputs if n>2r, and q^floor(n/2) otherwise.
Check this for every enumerated x against the actual grouped fibre.
The total number of distinct (T,N) outputs must equal

    q^n + ((q-1)*q^n/2) * sum(q^(n-1-2r), r=0,...,floor((n-1)/2)).

Use integer operations or Fraction for this count, never a float.
The governing identity is

    N(x+c*w)-N(x)=-Delta*c*(c+b).

Check this identity on all coefficient triples a,b,c in {-1,0,1} on the
lower level and all triples from {(a0,a1): a0,a1 in {-1,0,1}} on the upper
level, using integral arithmetic, not only reduction modulo two.

A3. R has q^(2n) distinct outputs and its displayed inverse recovers every
enumerated x exactly modulo 2^n.

A4. Uniform orbit recovery: from each grouped (T,N) output at precision
M=2n-1, all its inputs reduce to ONE conjugate orbit modulo 2^n.
Use lower target n=1,2,3,4 and upper target n=1,2, reusing A2 domains.
Do not assert that the orbit is oriented. Check sharpness on both levels for
n=1,...,16 using x=0, y=2^(n-1)w: equal traces exactly, equal norms modulo
2^(2n-2), but distinct orbits modulo 2^n.

A5. Natural shrinking-precision trace histories do not recover everything.
For n=2,...,16 and k=0,...,n-1, compare x=0 with scalar y=2^(n-1):

    T(delta^k(y)) = 0 mod 2^(n-k).

Both levels must pass. Compute with the required decreasing precision or
exact integers; never evaluate a lost digit by choosing an arbitrary lift.

## B. Integral sections, dynamics and nonuniqueness

Let Rset contain 0, the five j^a and the ten sums j^a+j^b for 0<=a<b<5.
It is the section r:O/2O -> O with at most two roots in its support.
Verify all 16 residues are distinct and the anchors r(0)=0,r(1)=1,r(J)=J.
Verify r(j^a*z)=j^a*r(z) and r(sigma^b*z)=sigma^b*r(z) for every residue,
a=0,...,4 and b=0,...,3.
The actual exact hermitian norm fibres of Rset must be
0:1, 1:5, phi^2:5, phi^(-2)=2-phi:5.

For gamma in {-1,0,3} define

    F_gamma(x)=delta_K(x)+(x+r(x mod2))^2/2
                 +gamma*delta_K(r(x mod2)).

B1. For all integer n=-64,...,64, F_gamma(n) is shortcut Collatz
S(n)=(3^b*n+b)/2, b=n mod2 in {0,1}. For each x with four cyclotomic
coefficients in {-1,0,1}, check integrality, Galois equivariance
F_gamma(sigma x)=sigma F_gamma(x), and phase covariance
F_gamma(j*x)=j^2*F_gamma(x). For all ten root pairs and all gamma check

    F_gamma(u+v)=2u^2+(3-gamma)u*v+2v^2.

The states F_0(J) and F_3(J) must be different. This is an intentional
negative control to uniqueness, not a failed scientific assertion.

B2. Exact precision drop: use all 81 x above, every nonzero a in Rset,
k=1,...,6 and all gamma. For y=x+2^k*a verify

    v_2(F_gamma(y)-F_gamma(x))=k-1.

For each of 16 branches r(a)+2O, each gamma and n=1,2, enumerate every
tail u modulo 2^n and require that F_gamma(r(a)+2u) modulo 2^n has exactly
16^n distinct images. This asserts a finite branch permutation, not that
the branch is onto the global integral ring O.

B3. On scalar n=-8,...,8 and all phases a=0,...,4, gamma, and t=0,...,4,
verify the exact ray law F_gamma^t(n*j^a)=j^(2^t*a)*S^t(n).
Check the exact delta orbit of J through eight iterates, and the four-state
tail's state/relative-trace/norm periods 4/2/1. Compare the entire four-step
norm cycle with the fixed point -1. No finite run is a proof of all-time
blindness; the finite cycles in the written proof supply that conclusion.

## C. Local Teichmuller and norm-tower identities

C1. For n=1,...,16 construct the lift omega in Z[phi]/2^(n+2) of
t=phi-1 modulo2 satisfying omega^2+omega+1=0. The computation must retain
the two extra input digits needed for two delta operations. Verify
kappa(omega)=omega^2, delta_E(omega)=0 at the advertised precision,
beta=1+2omega, beta^2=-3, and the six norm-three states:

    beta <-> 1-omega; -beta <-> 1-omega^2;
    omega-1 fixed; omega^2-1 fixed.

All norms are 3; the fixed traces are -3 and each two-cycle has traces
0,3. Require six distinct states modulo 2^n for n>=2 only.
Check tau(J mod2)=j*omega by a separate Teichmuller lift of J, its order15
already modulo2, and the exact modular identity J*phi*omega=j*omega.
For the last identity retain its intended meaning J=(j*omega)/(phi*omega),
using the anchor J*phi=j; no floating-point root or global omega is admitted.

C2. For every x in the 81-element cyclotomic coefficient box and every
y in the 9-element real coefficient box, check exactly

    h(x)=T_c(delta_K x)-delta_E(T_c x),
    N_E(y)=T_kappa(delta_E y)-delta_0(T_kappa y).

Also check on the real box the exact identity

    4*N_E(delta_E y)=N_E(y)-T(y)^3+3*N_E(y)*T(y)+N_E(y)^2.

These formulas have different typed traces and norms. The general tower
proof is not inferred from these two finite boxes.

## D. Actual Collatz correction deadlines, not free quadratic coordinates

Shortcut S and delta_0 are defined on all integers. An omitted correction
means applying delta_0 to the CURRENT modified state y_t. All other modified
steps use S(y_t). The original positive state always uses S(x_t).
The deadline of a nonzero correction at t is d_t=t+2*v_2(x_t+b_t).
A first parity difference at time D means equality at every time 0,...,D-1
and inequality at D. Record it by a direct trajectory comparison.

D1. Fixed four-correction family: h=0,...,4095,

    x0=4351+65536h, omitted times {0,8,12,14}, d=16.

The first 16 original parities must be 1^8 0^4 1^2 0 1, with depths
8,4,2,1 at the four omissions. The suffix parities are 0,1,0,1.
Independently compute the direct difference x16-y16 and the polynomial
specified by

    m=17+256h; w=6971+104976h;
    v=1743+26244h; z=7843+118098h;
    A=2187*m^2;
    B=A+(w-16*A)^2;
    C=9*B+3*(v-4*B)^2;
    P(h)=3*C+3*(z-2*C)^2.

Require x16-y16=P(h)>0, P(h)=12h(7+5h) mod32, and actual first parity
difference exactly 16+v_2(P(h)). Negative modified states are allowed and
must not be mistaken for positive Collatz orbits.

D2. Expand P over Z symbolically using coefficient arrays. Its degree is16;
every nonconstant coefficient is divisible by4. For r=0,1 form
G_r(H)=P(2H+r)/8 over Z. Its linear coefficient is odd and every coefficient
of degree>=2 is even. This certifies v_2(P'(h))=2 for every h, in the
written proof; do not infer that universal fact from sampled derivatives.
For each G_r and k=1,...,12, enumerate H modulo2^k and require 2^k distinct
images. No lookup fit is admitted.

D3. Construct exact delays L=3,...,64, separately for h=2H and h=2H+1.
Using the proved bijection G_r modulo2^(L-2), solve
G_r(H)=2^(L-3) mod2^(L-2) by deterministic bit lifting. Choose the least
nonnegative representative H. Verify P(h) has exact valuation L and use
direct original/modified trajectories to check the first difference at16+L.
This is 124 specified witnesses. Retain the ordered witness digest, input
bit lengths and complete failure counts; individual huge states need not be
printed. The theorem of unbounded delay rests on the isometry proof.

D4. Realize every binary suffix-parity word theta of length N=1,...,6.
Set k_N=1 and, working backwards,

    k_i=2*k_(i+1) if theta_i!=theta_(i+1), else 2*k_(i+1)+1;
    d=2*k_1; t_i=d-2*k_i; e_i=d-k_i.

Build N consecutive constant-parity runs ending at e_i, starting at0,
with alternating parities. Last run parity is 1-theta_N. Append one final
opposite bit at d-1. The i-th selected time t_i lies inside the i-th run;
it need not start that run. The word has length d.

Find its unique residue a in [0,2^d) by the exact Collatz affine formula
(section E). For h=0,...,7 run the true input a+2^d*h and require its
prefix, selected depths k_i, common deadlines and suffix parities to match.
There are 126 words and 1008 direct instances. Compare the direct modified
difference at d with the normalized recurrence

    q_next=3^b*q (ordinary),
    q_next=3^b*q+(m_i-2^k_i*q)^2 (omission).

Require q_d>0, q_d=N0+3N1 mod8 and first difference d+v_2(q_d).
For each word build the polynomial P_theta(h) from its actual affine
m_i(h); every nonconstant coefficient is divisible by4 and its derivative
at h=0 and1 has valuation2. Whenever N0+3N1=0 mod8, also form both
P_theta(2H+r)/8 and verify their coefficient-level isometry criterion.
For odd N the delay is0; for N=2 it is1 or2. A nonzero mod8 prediction
must give exactly its valuation. These are checks of the general proof,
not an assertion that the 1008 instances exhaust all trajectories.

## E. Ordinary size boundary and joint finite residues

E1. For N=1,...,32 and r=1,...,8, check the original positive trajectory

    x0=2^N*5^r-1;
    x_t=2^(N-t)*3^t*5^r-1, 0<=t<=N.

Require the first N parities are1, each step strictly increases, and
v_2(x_t+1)=N-t, v_5(x_t+1)=r, including endpoint t=N.
The minimal-positive-input statement is proved from divisibility, not
established by a search over smaller inputs.

E2. For every binary word of length N=1,...,5, let B be its number of ones
and C_w=sum(b_t*2^t*3^(sum_(u>t)b_u)). Its unique scalar class is
a_w=-3^(-B)*C_w mod2^N. For r=1,2,3 and each DISTINCT residue in
{0,1,2,4,5^r-1}, form the least nonnegative CRT representative R for
x=a_w mod2^N and x=a mod5^r. If R=0 use 2^N*5^r for the least positive
representative. Directly check the word, both residues, interval bound and
2^N*x_N=3^B*x0+C_w. No claim about infinite positive descent follows.

## 3. Falsifiers, output and opposition

Each listed exact condition is load-bearing. One mismatch, nonintegral
division, unexpected zero valuation, undefined case, missing domain, nonzero
exit, nonempty stderr, timeout, source change or custody mismatch prevents a
PASS. Count failures explicitly and end with an overall PASS only if every
part A-E completed with zero failures and zero undefined cases. A legitimate
negative control succeeds only when the stated stronger claim fails exactly.

Each program prints per-layer/domain counts, observed fibre/image summaries,
actual delay distribution for D1, the 124-witness digest under a documented
encoding, and separate part/total verdicts. The two stdout layouts and low-level
check counts may differ; compare their mathematical domains and outcomes.
Do not treat an empty loop as success. Do not compare only aggregate totals.

The breaker must use a separately written arithmetic implementation and a
different data path for the direct Collatz trajectories versus the polynomial
prediction. Its author may read this contract and its cited mathematics, not
the primary source until the opposition source has been committed and frozen.
Any post-freeze defect is recorded; no parameter is moved to make a result pass.

## 4. Sources and excluded conclusions

Mathematical predecessor:
https://github.com/mathorn1973/twist-j/tree/7cdfe0a4a98063e0b85114c369e8b34205a63782/notes/C-J-FROBENIUS-TRANSFER-N

Classical tools: Frobenius lifts and p-derivations, unramified norm/trace,
Hensel lifting, finite residue arithmetic and Collatz parity coding. Primary
references are linked in the proof files. No mathematical priority is claimed.
The user's earlier C-COLLATZ-CORRECTION-DEADLINE-N and its reported counts are
conversation inputs; this contract supplies new explicit domains and does not
claim to reproduce the previously reported 176918 or 867 cases.

No TIL type-order theorem, native H3 implementation, physical time or memory,
global positive Collatz convergence, global identification of Q(sqrt(-3)) with
Q(sqrt(5)), or uniqueness of F_gamma is included. Larger unramified towers are
explicitly larger mathematical carriers, not hidden enlargements of O.
