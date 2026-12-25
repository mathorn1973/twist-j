# C-J-UNIT-DISTANCE-TOWER-N

Status: NON-CANONICAL incubation. No authority. No formal public probe.
Owner: A. M. Thorn / Claude Code session UNIT-DISTANCE-20261225.
Issue: #2404. Date: 2026-12-25.
Basis: public main 08352d069ede39cdada10b856776d501a6478095,
Public Canon v122, tag canon-v122,
content 64a08203836e8f81d76befd5fa0781ce027f15bd.
Action layer: L1 scalar arithmetic. Planar distances are those of one
complex embedding of a number field. They are mathematical comparison
objects, not a physical L2 lift. No existing scientific owner is claimed.

External source [R]: N. Alon, T. F. Bloom, W. T. Gowers, D. Litt,
W. Sawin, A. Shankar, J. Tsimerman, V. Wang, M. M. Wood, Remarks on the
disproof of the unit distance conjecture, arXiv:2605.20695v1, 20 May 2026.
PDF SHA-256 c00042707168d1f208e4830ebb9f80b17fdd1913c6e27a5ba4afd0a9aeaa4053.
Its Theorem 1.1 is an external theorem and is not re-proved here.

Exposure before this pin: the session read [R] in full. It computed
exactly that N(2+j)=11, that 2+j^4 is the complex conjugate of 2+j, and
that (2+j)/(2+j^4)=(12+10j+3j^2+6j^3)/11 has norm one. No other quantity
in the frozen domains below was computed before this file was pushed.
No script exists at the time of this pin.

## 1. Frozen objects

Let j=exp(2 pi i/5), K=Q(j), O=Z[j], Phi_5(j)=0. For a in {1,2,3,4} let
sigma_a be the embedding j->j^a; sigma_1 is the identity embedding into C.
On K, c=sigma_4 is complex conjugation. Put phi=-j^2-j^3, K+=Q(phi), so
sigma_2(phi)=1-phi. Let P1 be the set of rational primes p with p=1 mod 5.

For an integer D>=1:

    U_D = { u in K : D u in O and |sigma_1(u)| = 1 }.

For a finite set P in K, nu(P) is the number of unordered pairs {x,y}
in P with x != y and |sigma_1(x)-sigma_1(y)|=1, and deg_P(x) is the number
of y in P with |sigma_1(x-y)|=1.

For a positive rational R and an integer D>=1:

    W(R,D) = { x in D^(-1) O : |sigma_1(x)| <= R and |sigma_2(x)| <= R }.

For p in P1 choose a prime ideal P of O above p and a generator pi of P
(the class number of K is one). Put beta_p=pi/c(pi) and
gamma_p=sigma_2(beta_p).

## 2. Claims and proof obligations

Written proofs go in PROOF.md and remain candidate-T.

A1. For u in K, |sigma_1(u)|=1 if and only if u c(u)=1, if and only if
|sigma_a(u)|=1 for every a.

A2. For every D>=1, U_D is exactly the set of products

    zeta * prod_{p in P1, p | D} beta_p^(a_p) gamma_p^(b_p),
    zeta^10 = 1,  |a_p| <= v_p(D),  |b_p| <= v_p(D),

with a unique representation. Hence

    |U_D| = 10 * prod_{p in P1} (2 v_p(D) + 1)^2.

U_1 is the group of the ten roots of unity +-j^k. The prime 5 and primes
not congruent to 1 mod 5 contribute nothing. Another choice of P or pi
changes beta_p by a root of unity and permutes or inverts beta_p and
gamma_p; the set U_D does not change.

B1. For every D>=1 and every finite P in D^(-1)O, deg_P(x) <= |U_D| for
every x in P, so nu(P) <= |U_D| |P| / 2. For P in O, nu(P) <= 5 |P|.

B2. For integers R>=4 and D>=1,
|W(R,D)| >= (2 floor(RD/4)+1)^4 >= (2D+1)^4 and
nu(W(R,D)) <= 5 tau(D_1^2)^2 |W(R,D)|, where D_1 is the P1-part of D and
tau is the divisor function. Hence for every epsilon>0 there is
C_epsilon with nu(W(R,D)) <= C_epsilon |W(R,D)|^(1+epsilon) for all
integers R>=4 and D>=1. This bounds windows and sets with controlled
denominators. It is NOT claimed that every finite subset of K has
n^(1+o(1)) unit distances; that question is left open.

C1. Take exactly the tower of [R, proof of Theorem 1.1]: T={3,5,7,11,13,17},
S={101, infinity}, the maximal pro-2 extension of Q unramified outside T
and completely split at S, and totally real layers L_i of unbounded
degree. Then K_i=L_i(j) is CM, contains O, is completely split at 101 and
ramified only at primes of T, all tamely, and has root discriminant below
r'=3*5*7*11*13*17=255255. The rest of the proof of [R, Theorem 1.1]
applies with K_i in place of L_i(i) and r' in place of r=510510. This is
conditional on the external theorems that [R] cites: Golod-Shafarevich,
Koch Theorems 11.5 and 11.8, and h_K <= |Disc K| for [K:Q]>=4. No novelty
is claimed. The point sets lie in planar images of 101^(-2k) O_(K_i), not
in K; C1 does not contradict B2.

## 3. Frozen finite audit and predictions

Both scripts use only the Python standard library, exact integers and
Fraction. Floating point is not used anywhere. Every enumeration that is
reported as complete must rest on a coefficient bound that the script
justifies in a comment.

F1 identities. Phi_5 reduction; phi^2=phi+1; (2 phi-1)^2=5; c=sigma_4;
u0=(2+j)/(2+j^4) with N(2+j)=11, u0 c(u0)=1, 11 u0 in O, u0 not in O and
11 u0 = 12+10j+3j^2+6j^3. Prediction: all hold.

F2 split primes. For each p in P1 with p<200 (11, 31, 41, 61, 71, 101,
131, 151, 181, 191), search the box of coefficient vectors with every
|coefficient|<=10 in the basis 1,j,j^2,j^3 for pi with N(pi)=p. Check
that sigma_a(pi)/sigma_b(pi) is not in O for a != b, beta_p c(beta_p)=1,
p beta_p in O and beta_p not in O. Prediction: found and all hold.

F3 complete enumeration. For each D in {1,...,40} and D=55 and D=121,
enumerate U_D completely, compare its size with the formula of A2, and
compare it as a set with the structural set generated from the F2 values
beta_p, gamma_p. Prediction: size 90 for D in {11,22,31,33,55}, size 250
for D=121 and size 10 otherwise; set equality holds.

F4 windows. For (R,D) in {(4,1), (8,1), (1/2,11), (1,11)}, enumerate
W(R,D) completely. Report |W|, nu(W) and the maximum degree. Count nu by
testing x+u for u in U_D. For (4,1) and (1/2,11) also test every
unordered pair directly by the exact condition (x-y)c(x-y)=1 and compare
the two counts. Check that the maximum degree is at most |U_D|. For R>=4
also check |W| >= (2 floor(RD/4)+1)^4. The exact values |W|, nu and the
maximum degree carry no prediction. Prediction: all checks hold.

F5 tower facts. With q*=(-1)^((q-1)/2) q for q in T: of the 64 products
of subsets of {q*}, exactly 32 are positive. Modulo rational squares they
form an F2-space of rank 5 spanned by 5, 13, 17, 21, 33. Each of these is
1 mod 4. The Euler criterion d^50 mod 101 equals 1 for each d in
{5, 13, 17, 21, 33}. 101 is prime, 101 mod 5 = 1, 101 mod 4 = 1,
255255 = 3*5*7*11*13*17, 510510 = 2*255255, every q in T is odd and 5 is
in T. Prediction: all hold. A failed Euler criterion is retained as a
failure of the example in [R] and of C1 with S={101, infinity}.

F6 exponent audit. For (r,p) in {(510510,101), (255255,101)} put
k = ceil(18 r^3 / pi) - 1 and

    E_disp  = log((k+1) pi / (18 r^3)) / (log 36 + 4 (k+1) log p),
    E_lemma = log((k+1) pi / (18 r^3)) / (log 36 + 4 k log p).

E_disp uses delta = p^(-2(k+1)) as displayed after [R, (2.2)]; E_lemma
uses delta = p^(-2k). Compute k exactly and certified rational
enclosures of both quotients. Print a value only if both endpoints of the
enclosure round to the same three significant digits. Prediction:
E_disp(510510,101) prints 6.24e-38, the approximation displayed in
[R, (2.2)]. A different certified value records that the displayed
approximation was not reproduced. It does not falsify [R, Theorem 1.1],
which needs only a positive exponent. The r'=255255 values carry no
digit prediction. They are predicted to be certified positive.

## 4. Output certificate

Each script writes exactly one JSON document to stdout,
json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=True) followed by
one newline, and nothing to stderr. Keys and value types:

    candidate  "C-J-UNIT-DISTANCE-TOWER-N"
    F1  { "N_2_plus_j": int, "conj_is_sigma4": bool, "phi_square": bool,
          "sqrt5_square": bool, "u0_norm_one": bool,
          "u0_integral": bool, "u0_times_11": [int, int, int, int] }
    F2  list over p ascending of
        { "p": int, "found": bool, "four_distinct_primes": bool|null,
          "beta_norm_one": bool|null, "p_beta_integral": bool|null,
          "beta_integral": bool|null }
    F3  list over D ascending of
        { "D": int, "count": int, "predicted": int,
          "matches_structure": bool }
    F4  list in the order (4,1), (8,1), (1/2,11), (1,11) of
        { "R": "4"|"8"|"1/2"|"1", "D": int, "points": int,
          "unit_pairs": int, "max_degree": int, "U_D": int,
          "degree_bound_holds": bool,
          "all_pairs_count": int|null, "all_pairs_agree": bool|null,
          "lower_bound": int|null, "lower_bound_holds": bool|null }
    F5  { "positive_products": int, "rank": int,
          "spanned_by_5_13_17_21_33": bool, "generators_1_mod_4": bool,
          "euler_101": {"13": int, "17": int, "21": int, "33": int,
                        "5": int},
          "p101_prime": bool, "p101_mod_5": int, "p101_mod_4": int,
          "r_prime": int, "r": int, "T_odd": bool, "five_in_T": bool }
    F6  list in the order 510510, 255255 of
        { "r": int, "p": 101, "k": int,
          "E_disp": str, "E_lemma": str }
    failures  sorted list of str

The Euler values are printed as 1 or -1. An F6 value is printed as
"d.dde-NN", using mantissa digits and a two-digit negative decimal
exponent, or as "UNCERTIFIED". A null appears only where a preceding
search failed. The failure strings are "F1:<key>",
"F2:p=<p>:<key>", "F3:D=<D>:<key>", "F4:R=<R>,D=<D>:<key>",
"F5:<key>" and "F6:r=<r>:<key>". Each names the key whose value
contradicts the prediction. For F6 that is a value that is not
certified, or for r=510510 a value of E_disp other than 6.24e-38.

A failed prediction never stops a script. It is recorded and the script
exits 0. A nonzero exit or any stderr output is a programming failure,
not a scientific result.

verify.py represents elements by coefficient vectors over Z in the basis
1, j, j^2, j^3 and enumerates by coefficient boxes. break.py represents
K as K+ + K+ j with K+ = Q(phi) and enumerates through norm equations over
Z[phi]. They must also compute pi and the logarithms in F6 by different
series. Both are frozen together in one commit before either is executed
on the frozen domains above. They have the same session author, so this
is a representation cross-check, not blind independent-agent review.

## 5. Discipline and exclusions

No threshold, domain or prediction changes after this pin. A programming
defect is distinguished from a scientific failure and kept in the run
record. No bound is promoted from a bounded scan.

No native Omega-to-O map, U dynamics, physical distance, energy, force,
particle, measure or observable is constructed or claimed. The planar
distance is that of one chosen embedding; no physical selection of the
embedding is claimed.

Written proofs remain candidate-T, and C1 is conditional on the named
external theorems. Finite audits remain candidate-C. One x86_64 run is
not a two-architecture gate. Ordinary repository CI for a notes-only pull
request need not execute these scripts. This note never edits Canon.
