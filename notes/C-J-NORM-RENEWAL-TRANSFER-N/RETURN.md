# Norm renewal along Collatz words: return bounds and finite prime budgets

**NON-CANONICAL / NO AUTHORITY.** Candidate `C-J-NORM-RENEWAL-TRANSFER-N`.
Owner: A. M. Thorn / Codex-Norm-Renewal-20261130.
Claim: <https://github.com/mathorn1973/twist-j/issues/2175>.
PUBLIC comparison basis: `43831646f7fc4b099a17ddb2897046ac69d4339b`,
Public Canon v118. Placement: NOT_APPLICABLE, pure arithmetic.

Status: **candidate-T, self-contained written proofs**. This file records no
scientific execution. The user's earlier execution reports and counts are
unverified inputs, not evidence for these proofs. No global positive Collatz
convergence, independence from the same session, or mathematical priority is
claimed. All valuations below are valuations of nonzero integers unless a
different domain is explicitly stated.

## 1. Carrier, primes and affine words

Let

    W(n)=n^2+n-1,
    S(n)=(3^b*n+b)/2, b=n mod2 in {0,1}.

For phi^2=phi+1, W(n)=N_Q(sqrt(5))/Q(n+phi). Every positive integer n has
W(n)>=n^2>=1. There are no factors 2 or 3 in W(n). If 5 divides W(n), then
n=2+5a and

    W(n)=5*(1+5a+5a^2),

so v_5(W(n))=1 exactly. For any other prime p dividing W(n),

    (2n+1)^2=5 mod p,

with 2n+1 nonzero modulo p. Such a prime is split in Q(sqrt(5)). This file
uses "split prime" for these primes and excludes the ramified prime 5.

For a nonempty binary word of length ell, with s ones, the corresponding
formal affine composition of the shortcut branches is

    F(n)=(c*n+A)/d,
    c=3^s, d=2^ell,
    A=sum(b_t*2^t*3^(sum(b_u,u>t))).                 (1)

The equation is a statement about the actual trajectory when that trajectory
has the declared word. No branch sequence is assumed valid without this
condition. All coefficients in (1) are integers, c,d are positive, and c!=d.
The last assertion follows from unique factorization and ell>=1.

Appending a bit changes (c,d,A) to

    (3^b*c, 2d, 3^b*A+b*d).

Induction gives

    0<=A<=3^ell-2^ell,
    1<=c<=3^ell, d=2^ell.                           (2)

Put

    u=c-d,
    D=A^2-A*u-u^2,
    E=D-5cd.                                       (3)

Both D and E are nonzero. In fact D is the norm of A+u*alpha for a root
alpha of alpha^2+alpha-1=0. Since u!=0, its vanishing would give a rational
root of that irreducible quadratic. Likewise E is the norm of
(A+d)+(c+d)*alpha, whose second coefficient is positive.

## 2. Pair returns: same root and switched root

Let m=F(n) be a positive integer reached through the declared word, and let

    e=min(v_p(W(n)),v_p(W(m)))>0.

The prime p is odd and not three, so every denominator d is a p-adic unit.

For p!=5, the identity

    W(m)-W(n)=(m-n)(m+n+1)                          (4)

shows that one of the factors on the right is divisible by p^e. They cannot
both be divisible by p: that would imply p divides 2n+1 and W(n), hence
p divides 5. Thus there are two distinct possibilities:

    same root:     m-n=0 mod p^e;
    switched root: m+n+1=0 mod p^e.                 (5)

This is an elementary finite-congruence formulation; no choice of a global
square root or unrecorded extension of the carrier is needed. For p=5,
e=1 and n=m=2 mod5, so the same-root congruence in (5) is still available.

For arbitrary integers v,B,n there is the elimination identity

    B^2-Bv-v^2
      =v^2*W(n)-(vn+B)(vn+v-B).                    (6)

In the same-root case d(m-n)=un+A. Applying (6) with (v,B)=(u,A) gives

    e<=v_p(D).                                     (7)

In the switched-root case d(m+n+1)=(c+d)n+A+d. Applying (6) with
(v,B)=(c+d,A+d) gives

    e<=v_p(E).                                     (8)

The p=5 case is covered by (7), not by an assertion of two simple roots.

### Exact resultant

Let f(X)=X^2+X-1 and g(X)=d^2*f((cX+A)/d). Reducing g modulo f gives

    g(X)=U*X+V mod f,
    U=c*(2A+d-c),
    V=c^2+A^2+Ad-d^2.

Taking its norm across the two roots of f gives

    Res(f,g)=V^2-UV-U^2=D*(D-5cd)=D*E.              (9)

Consequently

    gcd(W(n),W(m)) divides abs(D*E).                (10)

The full gcd can use primes from both factors. It need not divide one
chosen factor, even though each individual prime power is controlled by
one of (7)-(8).

### Adjacent states: exact gcd formulas

If n is even, then 4W(n/2)-W(n)=n-3. Conversely, W(n)=11 modulo n-3.
Because W(n) is odd,

    gcd(W(n),W(S(n)))=gcd(n-3,11).                  (11)

If n is odd, then 4W((3n+1)/2)-9W(n)=3n+8. Also
9W(n)=31 modulo 3n+8. Neither W(n) nor 3n+8 is divisible by three, so

    gcd(W(n),W(S(n)))=gcd(3n+8,31).                (12)

Here D=-1 in both cases and E is respectively -11 and -31, consistent
with (9). Thus adjacency alone allows only the indicated switched-root
primes; it does not imply pairwise coprimality across a longer segment.

## 3. Repetition of one word: a sharper same-root bound

Suppose the same word is executed r times and let

    U_r=(c^r-d^r)/(c-d)
       =sum(c^(r-1-i)*d^i, i=0,...,r-1).             (13)

This is a nonzero integer. Iterating the affine map gives

    F^r(n)=(c^r*n+A*U_r)/d^r,
    F^r(n)-n=U_r*(un+A)/d^r.                       (14)

If n and F^r(n) share a root to precision p^e, where e is at most both
norm valuations, then

    e<=v_p(D)+v_p(U_r).                             (15)

To prove (15), suppose the contrary. Then e>v_p(D). In (6), the term
u^2W(n) is divisible by p^e. It follows that

    v_p((un+A)(un+u-A))=v_p(D)<e,

so v_p(un+A)<=v_p(D). Equation (14), whose denominator is a p-adic unit,
contradicts p^e dividing F^r(n)-n. This proof never divides by u modulo p.
It therefore remains valid when p divides c-d.

In particular the proposed weaker bound

    e<=v_p(D)+v_p(c^r-d^r)

is valid in the same-root case, but unnecessarily includes v_p(c-d).

For a switched-root return the appropriate bound is instead

    e<=v_p(D*U_r^2-5*c^r*d^r).                     (16)

Indeed the repeated word has coefficients c^r,d^r,A*U_r and its same-root
factor is D*U_r^2. Its switched-root factor follows from (9).

### A necessary root-switch distinction

For the word 110,

    F(n)=(9n+5)/8, D=19, E=-341=-11*31.

The positive input 315 executes two repetitions of 110. Its block starts
315 and 355 are respectively 7 and 3 modulo eleven. Both are roots of W
modulo eleven, and both norms have valuation one at eleven:

    W(315)=99539=11*9049,
    W(355)=126379=11*11489,

where the quotients are not divisible by eleven. But D=19 and U_1=1 have
zero eleven-adic valuation. Thus (15) would be false if the same-root
condition were silently dropped. This is an exact integer witness, not
a numerical audit result.

### Cycles and signs

If an actual positive trajectory closes under a word, then

    (d-c)n=A.

It must have c<d, since A>=0 and n>0. In particular a word with c>d has
no positive fixed point, and its repetitions cannot form a positive cycle.
The general pair bounds do not exclude cycles. When F(n)=n, identity (6)
simply gives D=(c-d)^2W(n), which is consistent with all bounds above.

## 4. Arbitrary dyadic segments: a per-prime recurrence budget

Consider L=2^h consecutive states n_0,...,n_(L-1) of a positive shortcut
trajectory. In this section h>=1. For a prime p write

    e_t=v_p(W(n_t)),
    E_p=sum(e_t)-max(e_t).                          (17)

For i<j, apply Section2 to the actual intervening word of length ell=j-i.
Set M_ell=3^ell. From (2), A<M_ell, abs(c-d)<M_ell and c,d<=M_ell. Hence

    abs(D)<3*9^ell,
    abs(E)<8*9^ell<9^(ell+1).                       (18)

For every prime power common to the two norms, (7)-(8) therefore give

    p^min(e_i,e_j)<9^(j-i+1).                       (19)

If the minimum is zero the same strict inequality still holds. This covers
the ramified prime five by its exact valuation-one statement, and primes
which do not occur at all by zero exponents.

Split the interval repeatedly into equal halves. At an internal node I,
let a_I and b_I be the largest e_t in its two children. The identity

    sum(e_t,t in I)-max(e_t,t in I)
      =E_left+E_right+min(a_I,b_I)

telescopes to

    E_p=sum(min(a_I,b_I), internal nodes I).         (20)

Choose positions achieving the two child maxima. Their distance plus one
is at most the width abs(I). Equation (19) bounds the corresponding
prime power by 9^abs(I). At each of the h internal levels the widths
sum to L. Multiplying gives the claimed exact bound

    p^E_p<9^(L*h), h>=1.                            (21)

For h=0, L=1 and E_p=0, the strict assertion would read 1<1 and is false.
The corrected version at L=1 is equality with a non-strict sign. This
endpoint correction does not affect any later argument using h>=1.

## 5. Size versus the number of split primes

Let K be the number of distinct split primes occurring in all L norms,
excluding five, and let M=min(n_t). Assume K<L. For each split prime choose
one index at which its norm valuation is largest. Remove these indices and,
if necessary, additional indices until exactly K indices have been removed.

There remain L-K norms. The total exponent of each split prime in their
product is at most E_p. Each remaining norm contains five to exponent at
most one. Therefore

    M^(2*(L-K))
      <= product(W(n_t), remaining indices)
      <= 5^(L-K)*product(p^E_p, split p)
      <= 5^(L-K)*9^(K*L*h).                        (22)

The non-strict last sign includes K=0. It is strict when K>0. No maximum
ordinary state or assumed probability of parity words enters this argument.

In particular

    M^2>5*9^(L*h)  implies  K>L/2.                 (23)

If K<=L/2, divide (22) by 5^(L-K). Its left side then exceeds its right
side, because L-K>=K. This proves (23). The user's sufficient condition
M>=5*3^(L*h) is valid but stronger than needed. An integer-only sufficient
condition is M>=3^(L*h+1).

### Conditional consequence for an unbounded orbit

An unbounded orbit of a deterministic map on positive integers cannot
repeat a state: repetition would make its entire later orbit periodic and
bounded. It therefore eventually leaves every finite set, so n_t tends
to infinity in the ordinary sense.

For every fixed dyadic L>=2, condition (23) consequently holds for every
sufficiently late length-L block. Such blocks contain more than L/2 split
primes. In particular an unbounded positive Collatz orbit has infinitely
many split prime divisors among the values W(n_t).

This statement is conditional on unboundedness. It does not prove that an
unbounded Collatz orbit exists or that none exists. No uniform time at which
the bound holds for increasing L has been established.

## 6. A K-free least-common-multiple statement

This section applies to any finite segment of L>=2 states; L need not be
a power of two. Let

    P=product(W(n_t)),
    Q=lcm(W(n_0),...,W(n_(L-1))).

For every pair i<j let R_ij be the nonzero resultant (9) of the actual
intervening word. One immediate integer divisibility is

    P/Q divides product(abs(R_ij), i<j).            (24)

A sharper explicit aggregator uses any binary tree whose leaves are the
indices. For each internal node v, with leaf sets I_v,J_v in its children,
define

    B_v=lcm(abs(R_ij), i in I_v, j in J_v),
    B_tree=product(B_v, internal nodes v),          (25)

using the intervening word in chronological order for each unordered pair.
Then

    P/Q divides B_tree,
    B_tree divides product(abs(R_ij), i<j).         (26)

To prove this, let Q_I be the lcm of the norms in a subtree. Telescoping the
identity Q_left*Q_right=Q_parent*gcd(Q_left,Q_right) gives

    P/Q=product(gcd(Q_left,Q_right), internal nodes).

Prime by prime,

    gcd(lcm(a_i),lcm(b_j))=lcm(gcd(a_i,b_j), all i,j).

Each pairwise gcd divides its corresponding resultant by (10), proving
the first assertion of (26). Every unordered pair appears in the cross-set
of exactly one node, its least common ancestor. This proves the second.

Thus the useful exact lower bound is Q>=P/B_tree. It requires no count K
and can retain more cancellation information than the all-pairs product.
No better universal asymptotic order is claimed solely from (25).

For a simple word-length-only bound, (18) gives

    abs(R_ij)<24*81^(j-i).

The identities

    number of pairs=L*(L-1)/2,
    sum(j-i,i<j)=L*(L^2-1)/6

yield

    Q > P / [24^(L*(L-1)/2)*81^(L*(L^2-1)/6)].     (27)

This cubic word-length exponent is an unconditional coarse bound. The
integer divisibility (26) is the stronger object for an actual finite word.

## 7. Repeated 110: a linear diversity bound without an order search

Suppose a positive trajectory executes R>=1 repetitions of 110. Count
the R block-start norms, at indices j=0,...,R-1. Since

    F(n)=(9n+5)/8,
    F(n)+5=(9/8)*(n+5),

integrality after all R repetitions implies

    n_0=8^R*m-5, m>=1,
    n_j=9^j*8^(R-j)*m-5.                           (28)

Conversely these inputs do realize the R declared repetitions: every
block start before the last endpoint is 3 modulo eight. Block starts
increase, and their minimum is

    M=n_0>=8^R-5.                                  (29)

Let E_p have the meaning (17) on these R sampled states. For every split
prime p!=5 and R>=2 we prove

    p^E_p < B_R,
    B_R=19*2^(R-2)*9^(4*(R-1)).                    (30)

No multiplicative-order table or search is part of this proof.

### The elementary lifting lemma used here

For an odd prime p, if p does not divide XY and p divides X-Y, then

    v_p(X^k-Y^k)=v_p(X-Y)+v_p(k), k>=1.             (31)

Here is the source and proof of the required lifting-of-exponent step.
Write X=Y+z. If k is prime to p, the first term kzY^(k-1) in the binomial
expansion has valuation v_p(z), and every other term has larger valuation.
For k=p, the first term has valuation v_p(z)+1. The middle binomial
coefficients are divisible by p and their terms have valuation at least
v_p(z)+2. The last term z^p has valuation at least v_p(z)+2 because
p>=3 and v_p(z)>=1. Iterating the p case and then the coprime case proves
(31). Thus no external unproved LTE assertion is used.

For the unit 9/8 modulo p let f be its multiplicative order. Then f>=2,
since 9-8=1. Put a_p=v_p(9^f-8^f). By (31),

    v_p(9^(fk)-8^(fk))=a_p+v_p(k),
    p^a_p<=9^f-8^f<9^f.                            (32)

If f does not divide r, the valuation of 9^r-8^r is zero. The factorial
bound used below is

    p^v_p(q!)<=2^q, q>=0.                          (33)

Indeed v_p(q!)=sum floor(q/p^j)<=q/(p-1), and p<=2^(p-1).

### Two nonexceptional root classes

Put z_j=n_j+5. Then

    W(n_j)=z_j^2-9z_j+19,
    z_(j+1)=(9/8)*z_j.                             (34)

First take p!=19. If p occurs in a norm, z_j is a unit modulo p, since
the constant term in (34) is 19. The two roots, when reached by the orbit,
therefore give two distinct index classes modulo f. Each nonempty class
is an arithmetic progression of indices throughout 0,...,R-1.

In one such class, choose an index with largest norm valuation. Since
v_p(D)=v_p(19)=0, the same-root bound (15) shows that every other valuation
is at most a_p+v_p(k), where k is its signed progression distance from
the chosen index. If there are N_i indices in this root class, the sum
after removing its maximum is at most

    (N_i-1)*a_p+v_p((N_i-1)!).                     (35)

The two sides of the chosen index give factorials q! and (N_i-1-q)!;
their product divides (N_i-1)!, which proves the displayed bound.
Also N_i-1<=(R-1)/f.

If both root classes occur, the complete E_p is the sum of their two
internal excesses plus the smaller of their two maximal valuations.
Let r be the distance between indices realizing those two maxima. For 110,
the switched-root factor from (16) is

    T_r=19*(9^r-8^r)^2-5*9^r*8^r
       =19*9^(2r)-43*72^r+19*8^(2r).              (36)

For x=(8/9)^r in (0,1),

    -5<19-43x+19x^2<19.

The lower inequality follows from
24-43x+19x^2=(1-x)(24-19x)>0; the upper is immediate. Hence

    abs(T_r)<19*9^(2r).                            (37)

Using (32), the two linear terms in (35) cost less than 9^(2*(R-1)).
Their factorial terms cost at most 2^(N_1+N_2-2)<=2^(R-2) by (33).
The smaller maximum costs less than 19*9^(2*(R-1)) by (16) and (37).
Multiplication proves (30). If only one root class occurs, its internal
bound alone is smaller than B_R, so (30) also holds.

### The exceptional prime nineteen

Modulo nineteen the roots of z^2-9z+19 are zero and nine. Multiplication
by 9/8 preserves whether z_j is a unit. Therefore all occurrences of
nineteen in the norms lie in one and the same root class, even when every
index is an occurrence. Higher powers of nineteen must not be discarded.

Choose an index i with largest norm valuation. Bound (15) gives, for each
other occurring index j,

    e_j<=1+v_19(9^abs(j-i)-8^abs(j-i)).              (38)

For the second term it is safe to include every j!=i. Write

    q_left=floor(i/f),
    q_right=floor((R-1-i)/f),
    q=q_left+q_right<=floor((R-1)/f)<=R-2.

The final inequality uses f>=2 and R>=2. Equations (32)-(33), and the
fact that q_left!*q_right! divides q!, give

    19^E_19
       <19^(R-1)*9^(R-1)*2^(R-2)
       <19*9^(4*(R-1))*2^(R-2)=B_R.               (39)

The second inequality follows from 19<9^3. This proves (30) for every
split prime. The argument explicitly permits arbitrarily large individual
valuations at nineteen; it bounds their excess after one maximum is removed.

### Diversity consequence, including all small R

Let K count the distinct split primes in these R block-start norms, excluding
five. K>=1: already n_0>=3 gives W(n_0)>=11, while a norm with no split
prime factor could only be 1 or 5.

If K>=R there is nothing to prove. Otherwise the maximum-removal argument
of Section5, now using (30), gives

    (M^2/5)^(R-K)<=B_R^K.                          (40)

For R>=2, (29) implies M>=7*8^(R-1). The elementary integer inequalities

    7^14>5^7*19^3,
    8^14>8*9^12

give

    (M^2/5)^7 > B_R^3.                             (41)

For the second inequality one can use 2^13>3^8 and cube it. For the first,
7^2>5*9 and 9^7>19^3 suffice. The difference between the powers of two in
(41) only strengthens the strict inequality: 2^(3R-6)=8^(R-1)/8.

If K<=3R/10, then 3(R-K)>=7K. Cubing (40) and applying (41) gives a
contradiction, since K>=1. Thus

    K>3R/10 for every R>=2.                         (42)

For R=1 the already proved K>=1 gives the same strict inequality. Therefore
the user's K>=ceil(R/4) follows for every R>=1. The slightly stronger
integer conclusion established here is

    K>=floor(3R/10)+1.                             (43)

No optimality is claimed for the constant 3/10. The result concerns exactly
the R block-start norms in a positive trajectory executing R complete 110
blocks, rather than arbitrary R states or the additional final block endpoint.

## 8. Boundaries of the result

The pair, repeated-word and tree bounds are exact divisibility statements.
The general segment statement needs h>=1 for its strict sign. The same-root
bound cannot be applied to a switched-root return, and the ramified prime
five is treated separately by its exact exponent one. All divisions used
modulo relevant primes have explicitly unit denominators; U_r is an integer
sum, so no inversion of c-d is hidden.

The diversity bounds constrain the prime support of norms along trajectories.
They do not convert divisibility into ordinary descent. The unbounded-orbit
consequence is conditional, and the 110 construction proves a finite-prefix
statement for arbitrarily many repetitions, not an infinite positive orbit
with that periodic word. Formula (28) itself shows that no one fixed positive
integer can start every finite repetition length.

The exact lcm aggregator (25)-(26) is suitable for a finite audit without
searching multiplicative orders. The 110 proof uses the existence of an order
and the elementary lifting lemma to obtain a uniform bound; it does not
require finding orders numerically. Any future numerical audit needs its own
frozen input domains and cannot be represented by the user's unverified
earlier execution reports.
