# Native joint transfer and its coherent augmentation factorization

**C-U-NATIVE-JOINT-AUGMENTATION-N. NON-CANONICAL / NO AUTHORITY.**

A. M. Thorn, 14 September 2026. Original proof and code: Apache-2.0.
Public preregistration and custody: mathorn1973/twist-j, issue #1001.

**Status:** candidate-T for the proofs; candidate-C for the finite audits.
Scope: L1 exact mathematics. No physical amplitude preparation, subsystem
identification, exclusive event, occurrence law, QDD apparatus or layer lift
is supplied. The rational representation below is not the native checkpoint
space. All six-coordinate arithmetic is in F5; all amplitude and Gram
arithmetic is in characteristic zero. They must not be interchanged.

## 1. The question and its premises

The preceding #1000 identifies the augmentation representation of a native
five-state source orbit with K=Q(j), j^5=1, j!=1. Under the counting form,
its centered vertices have Gram delta_st-1/5. The literal initial pistons of
those five preparations are STILL zero. They are not five supported inputs
of the canonical literal-piston QDD read. A representation of the whole
source family is a different, explicitly declared mathematical object.

The requested successor must derive a joint map from the actual six native
coordinates before interpreting it on amplitudes. An arbitrary desired
instrument, tensor factorization chosen to match its effect, or an extra
controlled-addition instruction is not an input.

The unchanged native maps, in x=(a,b,c,d,q,r), are

    g_a(x)=(b,a,d,c,q,r),
    g_b(x)=(-c,-d,-a,-b,-q,-r),
    g_c(x)=(2-c,1-d+r,2-a,1-b-r,1-q,-r),
    g_d(x)=(2-a,1-b,3-c,4-d,1-q,1-r),
    g_e(x)=(2-a,1-b,3-c,4-d,2-q,1-r).

Write z=sum(x) mod5. The actual native step is

    T_theta(x)=g_(z+2theta mod5)(x),
    (g_0,...,g_4)=(g_a,g_b,g_c,g_d,g_e),
    theta_n=popcount(n) mod2.

The declared architecture, not a purported unique derivation of it from J,
is the premise. No external geometric or quantum law enters the finite
coordinate calculation.

## 2. Exact six-coordinate shot

Let F denote the chronological word ace, hence F=g_e g_c g_a. Direct
substitution gives

    F(a,b,c,d,q,r)=(d,c-r,b+1,a+r+3,q+1,r+1).              (1)

This is a global affine kernel-word identity. To see it, after a and c the
state is

    (2-d,1-c+r,2-b,1-a-r,1-q,-r);

applying e gives (1).

At native origin zero the three driver bits are 011. On the entire
X0={x:z(x)=0}, the first actual selected generator is a and preserves z=0;
the next is c and gives z=2; the next is e and gives z=1. Thus

    U^3(0,x)=(3,F(x)) for every x in X0.                  (2)

This is a 3125-state claim, not only a five-input witness. F is a bijection
X0->X1 since it is a composition of invertible affine maps and maps the
first hyperplane onto the second. It is NOT the actual three-step map on
all native states. For example, x=(0,0,0,0,1,0) selects b,b,d, giving
(2,1,3,4,0,1), whereas (1) gives (0,0,1,3,2,1).

## 3. A genuinely Cartesian preparation and a derived joint law

Keep the raw fiber (q,r) as source and the four pistons as receiver. Use the
entire product of the fiber line q=-r and the zero-sum piston hyperplane.
It has 5*125=625 native states. Its fixed input chart is

    X(s,t,alpha,beta)=(t,alpha,-t-alpha-beta,beta,-s,s),
    s,t,alpha,beta in F5.                                (3)

Source and receiver are independently variable in this domain: source s
changes only q,r, and receiver t,alpha,beta changes only the pistons. The
sum of all six coordinates is zero, so (2) applies to every preparation.
The common blank piston preparation is t=alpha=beta=0. Choosing this product
domain and origin-zero preparation is a mathematical contract, not a derived
physical procedure that prepares or repeats it.

Substitution in (1) yields

    FX=(beta,-t-alpha-beta-s,alpha+1,t+s+3,1-s,1+s).        (4)

The output is again a Cartesian domain: the fiber has q+r=2, and the piston
sum is 4. Its fixed LOCAL charts, in output y=(y1,...,y6), are

    s'=y6-1,
    t'=y4-3, alpha'=y3-1, beta'=y1.

The first reads only the fiber; the other three read only the receiver.
Their missing coordinates are recovered from the two displayed sum
conditions. These charts are bijections, with no discarded state. Hence the
complete effective joint transformation is

    (s,t,alpha,beta) -> (s,t+s,alpha,beta).                 (5)

The two spectator receiver coordinates are preserved. Formula (5) has been
DERIVED from all six native coordinates and actual selector choices, not
specified as an additional gate. At the blank it reproduces

    I_s=(0,0,0,0,-s,s),
    O_s=(0,-s,1,3+s,1-s,1+s).

The abstract coordinate expression (5) has fifth power identity, but its
input and output are different native preparation domains and local charts.
Repeatedly applying it as a newly initialized shot would require a separate
physical rearming/reset law. Actual U after tick3 stays synchronized.

### Rational representation of the derived map

For any finite set A, Q[A] denotes its free rational vector space with its
counting form: distinct basis labels are orthonormal. The set-theoretic
Cartesian product in (3) supplies the tensor representation

    Q[F5] tensor Q[F5^3].

Linear extension of the ACTUAL bijection (5) is the permutation isometry

    C(e_s tensor e_t tensor e_(alpha,beta))
      = f_s tensor m_(t+s) tensor e_(alpha,beta).          (6)

Input and output basis symbols name the two local charts. Fixing the
spectators reduces this to the active 25-state map. It is not yet an action
on physical superpositions in Omega, nor a globally unitary lift of U.

For completeness, after scalar extension to K, put v_k=sum_t j^(kt)e_t.
Then C(e_s tensor v_k)=f_s tensor j^(-ks)v_k, by changing the summation index
to t+s. This exact phase formula requires no square-root normalization.
It is a representation identity, not a new physical Fourier gate.

## 4. Correct coherent restriction, rather than a false copy

On each active five-label space let

    c=(1/5)sum_s e_s,   ||c||^2=1/5,
    H=ker(sum),        u_s=e_s-c,
    Pi=I-11^T/5.

The direct sum E=Qc orthogonal-sum H is fixed by the counting form. In the
output spaces use c_f,c_m and u_s^f,u_s^m. Let W be (6) with blank receiver:
W e_s=f_s tensor m_s. The well-defined joint amplitude encoding is the
RESTRICTION Gamma=W|H. Consequently

    Gamma(u_s)=f_s tensor m_s-(1/5)sum_t f_t tensor m_t.   (7)

It follows immediately that sum_s Gamma(u_s)=0. Also W^*W=I on E, hence
Gamma^*Gamma=I_H. This provides a coherent isometric embedding of the
four-dimensional source into the actual tensor output representation.
It is not an onto equality H=H_f tensor H_m.

There is no contradiction with #1000. The rejected rule prescribed
u_s -> u_s^f tensor u_s^m. Formula (7) does not do that. Nor does W itself
annihilate the constant line of E. One must distinguish its restriction to
H from trying to descend W unchanged through the quotient E/Qc. With the
canonical representative Pi, the quotient map is W Pi, not W.

### Complete orthogonal sector decomposition

For x=sum_s x_s e_s in H, so sum_s x_s=0, identify
x_f=sum_s x_s u_s^f and x_m=sum_s x_s u_s^m. Expanding f_s=c_f+u_s^f and
m_s=c_m+u_s^m in W x gives

    Gamma(x)=c_f tensor x_m+x_f tensor c_m+T(x),
    T(x)=sum_s x_s u_s^f tensor u_s^m.                    (8)

There is no c_f tensor c_m component. The three terms in (8) occupy mutually
orthogonal subspaces Qc_f tensor H_m, H_f tensor Qc_m, and H_f tensor H_m.

The first two maps have pullback Grams I_H/5 because ||c||^2=1/5. For the
third, write G_st=delta_st-1/5. Then

    <T(x),T(y)>
      =sum_(s,t) x_s y_t G_st^2
      =(3/5)sum_s x_s y_s+(1/25)(sum_s x_s)(sum_t y_t)
      =(3/5)<x,y>.                                      (9)

Thus the three exact norm multipliers are

    1/5, 1/5, 3/5, with sum 1.                           (10)

These are algebraic squared-norm ratios. They are not outcome probabilities,
measured frequencies, masses or energy shares. Keeping only H_f tensor H_m
would lose 2/5 of the full squared norm for every nonzero x. Renormalizing
that projection would be a different map, not the native representation.

Let R=sum_t u_t^f tensor u_t^m. The centered correlation image is

    T(u_s)=u_s^f tensor u_s^m-R/5.                        (11)

Its sum is zero. Among rules that subtract one common tensor from all five
uncorrected images, R/5 is the unique possible correction. This subtraction
is not a new native operation: it comes from applying an existing linear
map to the centered INPUT u_s. The inherited uncorrected rule still fails,
since ||R||^2=5*(4/5)^2+20*(1/5)^2=4.

**Two different constant lines.** Qc is the trivial representation inside
the free five-label module. QDD LOW is instead the scalar line Q*1 INSIDE
the nontrivial four-dimensional field carrier K~=H, corresponding to u_0.
Retaining Qc here neither redefines LOW nor turns the fifth coordinate into
a physical extra particle or register.

## 5. Cyclotomic factorization of the correlation term

Use the #1000 marked isometries u_s^f->j^s and u_s^m->j^s and the form

    <x,y>_K=(1/5)Tr_(K/Q)(x conjugate(y)).

For a=1,2,3,4 put sigma_a(j)=j^a. The map

    Xi: K tensor_Q K -> K direct-sum K direct-sum K direct-sum K,
    Xi(x tensor y)_a=x sigma_a(y)                        (12)

is an algebra isomorphism. Indeed K tensor_Q K is K[Y]/Phi5(Y), and over K
that polynomial splits into the four distinct linear factors Y-j^a.
Evaluation at those roots is the Chinese-remainder isomorphism (12).

Its metric is

    <z,w> = (1/25)sum_a Tr(z_a conjugate(w_a)).            (13)

To verify (13), it suffices to use elementary tensors x tensor y and u
tensor v. Summing over a gives

    sum_a Tr(x conjugate(u) sigma_a(y conjugate(v)))
      =Tr(x conjugate(u))*Tr(y conjugate(v)),

which is precisely 25 times their tensor-product inner product. Bilinearity
completes the proof. The automorphisms commute with complex conjugation.

For A in K there is a unique zero-sum coefficient tuple (x_0,...,x_4) such
that A=sum_s x_s j^s. Uniqueness follows because the only relation among
1,j,...,j^4 is the constant-coefficient relation. Then

    Xi(T(A))_a=sum_s x_s j^((1+a)s).

For a=1,2,3 this is sigma_(a+1)(A), while for a=4 it is sum_s x_s=0.
Therefore

    Xi(T(A))=(sigma_2(A),sigma_3(A),sigma_4(A),0).         (14)

Likewise

    Xi(R)=(0,0,0,5).                                   (15)

So (11) removes exactly the relation-bearing invariant component. The three
nonzero Galois channels in (14), each with the metric scale (13), give
3 Tr(A conjugate(A))/25, independently reproducing (9).

These are components of ONE tensor under an algebra isomorphism, not three
or four separately prepared physical copies. The complete isometry remains
(8), which also contains the two one-constant sectors.

## 6. Exact limitation for a locally preserved source amplitude

There is a useful complete theorem about preparation, stronger than testing
a few detector vectors. Let B=E_m tensor Q[F5^2] include the spectator
coordinates, and let S add one to the active receiver coordinate t. For
any pure source-independent b in B, the derived map is

    W_b x = C(x tensor b)=sum_s x_s f_s tensor S^s b.

Then

    W_b(H) subset H_f tensor B  iff  S b=b.               (16)

**Proof.** Membership in H_f tensor B is equivalent to vanishing after
applying the source coefficient-sum functional. For every x in H this is

    sum_s x_s S^s b=0.

Using x=e_s-e_0 gives S^s b=b for every s, hence S b=b. Conversely, if S b=b,
that sum vanishes for every zero-sum x. Moreover in that case

    C(x tensor b)=x_f tensor b,                          (17)

so the receiver contains no source-dependent change. QED.

The shift-fixed subspace has dimension one on the active five-label
receiver and dimension 25 with spectators: vectors uniform in t, with an
arbitrary spectator vector. This theorem is homogeneous in b and does not
require an irrational normalization to be silently inserted. If normalized
states are discussed, normalization is a separate convention in the chosen
scalar field. No analogous stronger mixed-state support theorem is needed
or claimed here.

Thus within THIS exact coupling and independent-ready contract one cannot
both keep the complete local source inside H_f and obtain information in
the receiver. The full joint isometry (7) remains valid. This is not a general
no-measurement theorem: other encodings, joint input preparations and other
subsystem algebras are outside the class.

## 7. Arbitrary coherent pointer preparation does not repair QDD effects

We can also decide detector-only readout without assuming a basis-ready
pointer. Let R_B be any source-independent positive receiver state of trace
one, allowing the spectator coordinates, and let 0<=D<=I be any positive
detector-only effect. These are mathematical operators on the declared
counting-form representation; the proof also holds under complexification.
They are not physical preparation or occurrence laws.

The joint transformation of a source matrix unit is

    |e_s><e_t| tensor R_B
      -> |f_s><f_t| tensor S^s R_B S^(-t).

Tracing the source in the scalar detector response removes s!=t because
<f_t,f_s>=delta_st. The effective source operator is therefore

    diag(w_0,...,w_4),
    w_s=Tr(D S^s R_B S^(-s)),  0<=w_s<=1.                (18)

Compressing to H gives exactly the class

    F(w)=Pi diag(w) Pi restricted to H.                 (19)

The UNION over all admitted readies and effects is the whole class (19):
a basis ready at t=0 with fixed spectators has five orthogonal shifted
outputs, and a diagonal D realizes any tuple w in [0,1]^5. For the rational
operator class the tuples are rational; the proof is unchanged over R/C.
Arbitrary detector-only processing or detector-only ancillas are included
whenever their pulled-back effect is such a D. An additional JOINT
source-detector operation is not included.

This shows why rewriting W|H correctly does not evade #999. With
u_0=Pi e_0, the registered sharp marked projector is

    P0=(5/4)u_0 u_0^*.

The map w->F(w) is injective. Indeed if it vanishes, evaluating its quadratic
form on every e_i-e_j gives w_i+w_j=0 for all i!=j. Three distinct indices
force each w_i=0 in characteristic zero. Since Pi diag(1,0,0,0,0) Pi is
u_0u_0^*, the unique coefficients for P0 are

    (5/4,0,0,0,0),                                     (20)

which violate w_0<=1. No source-independent coherent or mixed receiver ready
in this coupling, followed only by passive detector processing, realizes
P0. The blank-ready marked effect remains (4/5)P0. A QDD input v=(1,1,1,1)
therefore has target normalized LOW response 1 and comparison response 4/5.
These are exact operator responses, not measured probabilities.

The complete passive-effect boundary from #999 is retained, now with an
explicit native rectangular realization and arbitrary ready preparations.
Neither postselection, multiplying a readout by 5/4, nor deleting sectors
of (8) is a native remedy. Correct effects and post-states would still need
their own demonstration.

## 8. What was obtained and what remains open

The positive result is an exact factorization of an actual native one-shot
on a Cartesian source-receiver domain, and its coherent centered rational
representation. It starts from 625 actual six-coordinate preparations, not
from stipulating how five desired amplitude vertices should copy. Its
restriction (7) respects every amplitude relation and preserves the complete
norm. The three-sector decomposition and the cyclotomic channel formula
make the retained correlations explicit.

The underlying blank-ready native restriction STILL copies a classical
label. A change of mathematical description does not turn it into a
projective measurement. The correct conclusion is not that #1000's
forbidden labelwise tensor copy has somehow become possible. A different,
well-defined centered map was derived.

Unresolved physical obligations include preparation of amplitudes rather
than individual labels, physical identification of subsystem observables,
correct target effects and post-state instruments, realized events and an
occurrence law, persistence/reset, a complete admitted apparatus family,
and the relevant layer gates. The decoder does not feed back into U.

No global completeness of factorization families, physical force, arbitrary
native source reachability, recurrent apparatus, Born law, or new
fundamental-axiom necessity is asserted. The issue is complete at its frozen
L1 scope. A new attack cannot count (19) again as an undecided class.

## 9. Public basis and executed evidence

The public basis is Canon v85, main/tag target
7243f81016508574bf731b53d48b54303a6ff03d, with content predecessor
f7b98cb701f120d1cf807955aea1ee035d8376fe. Declared Canon: 617994 bytes,
SHA-256 c96d06521305c7c6ab046de0be62a3309f05908eb8a82ed1f1f1c86575718a41.
Authority, ancestry and the complete same-tree publication validation were
read remotely; no new local full Canon replay is claimed. Historical
attachments were not used as authority or as new scientific inputs.

Issue #1001 froze the equations and scope before computation. Complete
sources were published, read back, and frozen in comment 5666602407:

| Source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| audit.py | 8265 | a83a9cff60b5b54cac07ceaf601a54e8211c571d | af82a6c1a46472919b0f572f89800d023fc4664aeccc266ffc0dd9ec0b7bcd1f |
| check.py | 7019 | 6f7fa5d9a197c7e94fa9d6da5698b11a6e43c221 | f69484b8a65622270908560c249cb3c88ffa8c4348979a59123431348793d402 |

First executions began 2026-09-14T15:42:05.225601Z and 15:42:06.616513Z.
Both finished on their first runs, exit0, empty stderr and unchanged sources.
The main raw-coordinate/polynomial-quotient path checked 22114 assertions;
the independent affine/Kronecker/companion path checked 3792. Total 25906
counts assertions, not independent experiments. Universal conclusions are
proved above, not extrapolated from the finite balanced grid.

The complete common summaries are byte-identical: 4626 bytes, SHA-256
0a8944f36976042f03ac8136ca87eed2e7b8f979773bdc0bdf612e4a7e3fd1af. They
include the active permutation, raw witnesses, the full16-by-16 Xi matrix,
the effect coefficients and the invariant-ready dimension. Independent
elimination of the effect equations gives rank5, and the pointer-invariance
constraint has rank4. A matrix assertion checks a complete matrix, so the
two programs' assertion counts should not be compared as evidence strength.

Main stdout: 344 bytes, SHA-256
ec32c38afdc57cc73d839ff10972f5585660df59235598e0cfece2e325074179.
Check stdout: 309 bytes, SHA-256
9a60761af1d84c852256e52b82faa7388d2c815532893e987386b6c55dab5794.

Environment and exact commands are recorded in RUN.json and RUN.md. One
x86_64 architecture and two same-session implementations are reproduction
and cross-checking, not blind independent-agent confirmation or the public
two-architecture gate. No public status, Canon, Registry, gate, native
operation, prior probe or release has changed. The issue and immutable
source/proof objects are Git custody; the ZIP is only a reference package.
