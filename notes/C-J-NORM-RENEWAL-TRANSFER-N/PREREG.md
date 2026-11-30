# Frozen finite audit: norm renewal and retained order

**NON-CANONICAL / NO AUTHORITY.** Candidate `C-J-NORM-RENEWAL-TRANSFER-N`.
Owner: A. M. Thorn / Codex-Norm-Renewal-20261130; issue #2175.
Placement: NOT_APPLICABLE, exact arithmetic and observation.
PUBLIC basis: `43831646f7fc4b099a17ddb2897046ac69d4339b`, Public Canon v118.

This is a result-exposed audit specification. The paper identities and
symbolic examples in WORD, RETURN, CLOSURE and SUPPORT were derived before
this contract. No numerical scientific search or audit for this candidate
has run. The user's previous cross-block-renewal counts are unverified and
are not expected output for these programs.

## 1. Frozen objects, equations and equality

The actual shortcut rule on integers is

```
b = n mod 2 in {0,1};  S(n)=(3^b*n+b)/2;  W(n)=n^2+n-1.
```

Words are chronological strings of zeroes and ones, with the first character
applied first. Their affine coefficients start at `(c,d,A)=(1,1,0)` and
append b by

```
(c,d,A) -> (3^b*c, 2d, 3^b*A+b*d).
k=c-d; U=A-k; V=A; t=2A-k;
eta=A-k*phi=U*phi+V*(1-phi);
D=A^2-A*k-k^2; E=D-5*c*d; R=D*E.
```

Here `phi^2=phi+1`, `bar(phi)=1-phi`; equality in `Z[phi]` is equality
of both coefficients in the basis `(1,phi)`. Rational field computations
use exact fractions or cleared integer denominators. Define

```
N(a+b*phi)=a^2+a*b-b^2;
B(x,y)=N(x+y)-N(x)-N(y).
```

For the few quartic witnesses, use `O=Z[j]/(1+j+j^2+j^3+j^4)`, literal
coefficient equality, `sigma(j)=j^2`, conjugation `j->j^4`,
`phi=-j^2-j^3`, and `h(x)=x*bar(x)`. No floating point, randomized
primality test, measured tolerance, decimal assertion, or hidden algebraic
identification is admitted.

All prime factorizations must be exact and complete, certified by exhaustive
trial division or a deterministic standard-library method that proves every
reported remaining factor prime. Factor caches and a sieve of trial primes
are permitted. Every factorization must reconstruct its positive input.
The value 1 has empty factorization. No numerical multiplicative-order
search is required or admitted in this audit.

### Paper assertions audited

The general proofs remain in the four named papers. Finite agreement alone
does not establish their infinite scope. The finite tests target:

- the lossless `(length,odd-count,D)` code, its positive trace branch,
  polarized concatenation and repeated-word norm;
- nonzero two-factor resultants, root-aware prime-power bounds, exact
  adjacent gcds, the dyadic recurrence budget and the size/diversity bound;
- the exact binary-tree LCM aggregator and its coarse all-pair bound;
- the `110` diversity bound `10*K>3*R`, and the sharper same-root
  repeated-word valuation bound;
- affine polarized closure, complete reference inversion, the precise
  finite fibres of W and the displayed full-residue quartic counterexample;
- actual prime-power increments and finite fixed-input closure certificates.

The S-unit theorems, their rank count, effective height bound and infinite
consequences are checked as written proofs and source applications. A small
enumeration will not be described as verifying those external theorems.

## 2. Frozen finite domains and mandatory checks

### A. Word relation and its arithmetic code

**A1.** Enumerate all binary words of lengths `ell=0,...,12`, including
the empty word once. Within a length, enumerate increasing binary strings.
Compute the affine coefficients both from their defining weighted sum and
from the branch composition (independent exact methods within each program
are allowed). Check equality, U,V nonnegativity, and positive t and nonzero D
for nonempty words. For the empty word check `(c,d,A,k,t,D)=(1,1,0,0,0,0)`.
Check `4D+5k^2=t^2`, recover A by the nonnegative exact integer square root,
recover the initial residue `a=-c^(-1)A mod d`, and reproduce the complete
word by actual S steps from `a` if positive and from d otherwise.
The inverse modulo 1 for the empty word is handled by the explicit value
`a=0`, not an undefined operation. For every `(ell,s)`, require exactly
`binomial(ell,s)` different D values. Total words: 8191.

Produce SHA-256 of the following canonical stream, with no header or spaces:
one ASCII line `ell,s,word,A,D\n` for each word in the declared order, using
`-` for the empty word and ordinary signed decimal integers. This digest is
for cross-implementation comparison, not a preclaimed numerical outcome.

**A2.** For every ordered pair of words of lengths `0,...,4` inclusive,
check chronological composition of c,d,A, the equality
`eta_uv=c_v*eta_u+d_u*eta_v`, and

```
D_uv=c_v^2*D_u+d_u^2*D_v+c_v*d_u*B(eta_u,eta_v),
2*B(eta_u,eta_v)=t_u*t_v-5*k_u*k_v.
```

There are 31 words and 961 ordered pairs. Empty-word composition is included.

**A3.** For every nonempty word of lengths `1,...,5`, and `r=1,...,6`,
check the direct repeated string against

```
U_r=sum_(q=0)^(r-1) c^(r-1-q)*d^q,
eta_(w^r)=U_r*eta_w, D_(w^r)=U_r^2*D_w.
```

Also check the identity for U_r after multiplying by c-d. All 372
word/repetition cases are mandatory.

### B. Actual positive trajectories, returns and LCM trees

For every initial integer `n0=1,...,256`, form 33 actual positive states
`n_0,...,n_32`. Require positivity and exact integer steps. Factor every
W value used. Check that all prime factors are five or are 1 or 4 modulo
five; v_5 is exactly the residue rule in SUPPORT. These are 8448 state
occurrences, with caching permitted but without dropping occurrences.

**B1.** Check all 32 adjacent transitions in each history against

```
gcd(W(n),W(S(n)))=gcd(n-3,11)          if n is even,
gcd(W(n),W(S(n)))=gcd(3n+8,31)        if n is odd.
```

Print the histogram of actual gcd values, whose allowed values are 1,11,31.
Total adjacent transitions: 8192.

**B2.** For all pairs `0<=i<j<32` in each history, derive the actual
intervening word and its c,d,A. Require the affine endpoint equality,
nonzero D and E, and

```
gcd(W(n_i),W(n_j)) divides abs(D*E).
```

For every common prime with `e=min(v_p W(n_i),v_p W(n_j))>0`, check the
complete root classification: p=5 has e=1 and the same-root congruence;
for p!=5 exactly one of `n_j-n_i` and `n_j+n_i+1` is zero modulo p, and
that same factor is zero modulo p^e. Require p^e to divide D or E in the
corresponding case, and require `p^e<9^(j-i+1)`. Check
`abs(D*E)<24*81^(j-i)` for every pair. Total pairs: 126976.
Print disjoint counts of common prime powers by same/switch/ramified
category: p=5 is counted only as ramified and must divide D. Count one
event per (initial input, index pair, common prime), not every lower power.

Produce SHA-256 of ASCII lines `n0,i,j,g,D,E\n` in increasing n0,i,j,
where g is the actual positive gcd. There is no header or whitespace
other than the final newline of each line.

**B3.** For `L in {2,4,8,16,32}`, take the first L states of each history.
Use exactly the balanced contiguous binary tree. For every split prime in
these norms set `E_p=sum e_i-max e_i`; require
`p^E_p<9^(L*log2(L))`. Check the equality of E_p with the sum of child-max
minima. Five may additionally be checked by the same formula, but it is
not counted in K. Define M as the minimum state and K as the number of
different split primes excluding five. Whenever K<L, require

```
M^(2*(L-K)) <= 5^(L-K)*9^(K*L*log2(L)).
```

Whenever `M^2>5*9^(L*log2(L))`, require `2K>L`.

Let `P=product W(n_i)` and `Q=lcm W(n_i)`. At each internal node compute
the actual gcd of the two child LCMs and also the LCM of all absolute
cross-pair resultants. Require both exact identities/divisibilities:

```
P/Q = product(child-LCM gcds),
P/Q divides B_tree=product(cross-pair-resultant LCMs),
B_tree divides product_(i<j) abs(R_ij).
```

Require `Q*24^(L*(L-1)/2)*81^(L*(L^2-1)/6)>P`. The exponents are
integers and must be calculated exactly. Total windows: 1280.
For each L report count 256 and the maximum of bit_length(P/Q) and the
maximum of bit_length(B_tree) over its 256 windows;
do not print their potentially large decimal expansions.

### C. Repeated words and finite input cost

**C1.** For `R=1,...,5` and `m=1,...,4`, start at `n0=8^R*m-5`.
Check 3R actual shortcut steps, their exact word `(110)^R`, and every
block-start formula `n_(3j)=9^j*8^(R-j)*m-5` for `0<=j<R`.
Factor the R block-start norms; exclude the additional final endpoint
from the count K. Require `10*K>3*R`, hence also `K>=ceil(R/4)`.
For R>=2 and every split prime, check

```
p^(sum e_j-max e_j) < 19*2^(R-2)*9^(4*(R-1)).
```

All 20 families and 60 block-start state occurrences are mandatory. Print
the ordered rows `R,m,n0,K` as actual results.

**C2.** Independently of factorization, for `R=1,...,16` and
`m in {1,3,5}`, check the same actual positive prefix and exact block-start
formulas. Require `v_2(n0+5)=3R`, `n0>=8^R-5`, and that the next three
actual parity bits are not 110. These are 48 finite input-budget witnesses.

**C3.** Enumerate every growth word of lengths `1,...,4`, meaning c>d.
For each word, `r=1,2,3`, and `q=0,1`, compute the initial residue a of
the repeated word w^r, and start at `n0=a+q*2^(ell*r)` (growth words have
a>0; require this rather than silently replacing an input). Check the
actual repeated prefix, all r block-start states, and
`ell*r<=v_2((c-d)*n0+A)`. Factor the r block-start norms. For each pair
of block-start positions with separation j and every common split prime p,
set e to the minimum of its two norm valuations and check

```
same root: e<=v_p(D)+v_p(U_j),
switched root: e<=v_p(D*U_j^2-5*c^j*d^j),
U_j=sum_(q=0)^(j-1)c^(j-1-q)*d^q.
```

Do not apply the same-root bound to a switched root. Print the actual
number of growth words, families and common prime-power events, counting one
event per (word, r, q, block-start pair, common prime). Require 11 growth
words, 66 families and 132 block-start occurrences. Separately check
the exposed witness 315 -> 355 under 110, both eleven-adic valuations one,
opposite roots 7 and 3 modulo eleven, and failure of the same-root bound if
its premise is deliberately removed. This negative control is expected.

### D. Norm closure, fixed references and precision

**D1.** For every `z=a+b*phi` with `a,b=-8,...,8`, and every word of
length `0,...,4`, compute `eta`, c,d and the exact affine output. Check
the two equations for `(N(z),B(z,eta))` under this fixed affine map and
the two fixed-reference update equations in CLOSURE. On every input also
check the inverse formulas for the coefficients of z in `(phi,bar(phi))`
and `5N(z)=R0^2+3R0R1+R1^2`. Include the exact Gram matrix with determinant
-5. Total input/block cases: 8959. A zero eta or negative norm is admitted;
no division by N(eta) is needed in this finite test.

**D2.** For `k=1,...,12`, enumerate every residue `n=0,...,2^k-1`.
Require precisely `2^(k-1)` different W residues, each with exactly two
opposite-parity inputs n and `-n-1 mod2^k`. Require the pair of W residue
and parity to distinguish every input. Total inputs: 8190.

For every even integer `n=0,2,...,4096`, compare the exact states n and
-n-1. Require equality of current W and

```
W(S(-n-1))-W(S(n))=n*(2n+1).
```

For n>0 require the valuation of this nonzero difference to equal
`v_2(W(n)+1)`. For n=0 require the exceptional two fixed points, without
taking a valuation of zero. There are 2049 pairs. For k=2,...,16 check
the exposed positive pair 1 and `2^k-2`; for k>=3 require different next
W residues modulo four. For k=2,...,12 and n=0,...,15 also check that
inputs n and n+2^k have the same parity and equal W mod2^k, while their
next W difference has valuation exactly k-1.

**D3.** In the quartic ring put `t=j+j^-1`,
`x=(1+2j)^2`, `y=(1+2j)(1+2j^-1)`. Check their complete residue 1 mod2,
equal h, and, for every integer `gamma=-3,...,3`, compute the actual
predecessor F_gamma formula with representative r=1. Require

```
h(F_gamma(x))=28+4t,
h(F_gamma(y))=50+13t,
h(F_gamma(x)) != h(F_gamma(y)).
```

Finally compute the actual admitted contact on `(2,2j)` and `(2,2j^-1)`
with rho=j^2. Check the equal input norm pair (4,4), the respective first
output norms `3+2phi` and `5-2phi`, distinct outputs, and total norm eight
in both cases. This audits an explicitly supplied arithmetic contact;
it does not identify it with Collatz or with a native physical rule.

### E. Prime-power ledgers and finite closure certificates

**E1.** For the 256 histories from B, compute the ledger at each of all
33 states, beginning with `L_-1=1`. Check independently by prime exponents
and gcd/LCM arithmetic that

```
L_t/L_(t-1)=W(n_t)/gcd(W(n_t),L_(t-1)),
v_p(L_t/L_(t-1))=max(0,v_p W(n_t)-max_(s<t) v_p W(n_s)).
```

Distinguish the count of steps introducing at least one new prime, steps
raising at least one existing exponent, and steps with no new prime power.
The first two categories may overlap; print their overlap explicitly.
These E1 categories include five. Do not conflate step counts with the number
of different primes or with the split-prime-only K used in B and C.
Produce SHA-256 of ASCII `n0,t,n,W,L,delta\n` rows in increasing n0,t,
with no header or spaces, where n is the actual state and delta the positive
ledger increment. Total rows: 8448.

**E2.** For each `B in {1,5,11,55,319,2151655}`, construct A(B) from its
complete divisor set and the exact square test `4d+5=r^2`, with odd r>=3.
Compare against exhaustive n from 1 through floor(sqrt(B)), using W(n)|B.
Print every finite set A(B), and the truth value of S(A(B)) subset A(B).
For B=5 require A(B)={1,2} and closure. For B=2151655 require the supplied
subset R={1,2,3,4,5,8} to contain 3, be closed under S, have the stated
norm LCM B, and have only the cycle {1,2}. This is an exposed finite
certificate for n0=3, not a recipe proving every input bounded.

## 3. Implementations, independence and execution custody

Two programs, `verify.py` and `break.py`, will be authored separately from
this public contract. The opposition author may read the four proof papers,
but must not inspect `verify.py` before freezing `break.py`. Neither program
may import or execute the other, or import scientific code from predecessors.
Each must implement its own arithmetic, trajectory, factorization and
ledger checks. Their output formats may differ, but all mandatory counts,
histograms, explicitly ordered rows and the three canonical digests must
agree. Root records actual comparisons without manufacturing matching stdout.

Before accepted execution, commit and publish this contract and both complete
sources, record SHA-256 and byte counts, and read back the public bytes.
Static parse/compile without import is permitted before that pin. Execute
the two sources once each, sequentially, from a clean checkout at the same
public source commit. No scientific source or input change is allowed
between execution and recording.

Commands from the repository root:

```
python3 notes/C-J-NORM-RENEWAL-TRANSFER-N/verify.py
python3 notes/C-J-NORM-RENEWAL-TRANSFER-N/break.py
```

Use Linux x86_64, CPython 3.12, standard library only. Fix `LC_ALL=C`,
`LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`.
Each program has a 600-second ceiling. No floating arithmetic assertions,
network requests, random samples or adaptive domain expansion are allowed.
Record the actual Python and operating-system versions, elapsed times,
exit codes, source integrity, complete stdout and stderr disposition.

Outputs and review records are confined to this candidate directory:
`EXPECTED.txt`, `BREAK.txt`, `RUN.md`, `RESULT.md`, `SHA256SUMS`, and
`PROMO-C-J-NORM-RENEWAL-TRANSFER-N.md`, in addition to the four proof papers,
README, this contract and the two accepted sources. No Canon, registry, old candidate, probe, reproduction,
workflow or release file changes are authorized by this contract.

## 4. Falsifiers and systematics

One exact mismatch on a mandatory identity, count, inverse, prime-power
bound, inequality, orbit prefix, fibre classification or declared certificate
fires that finite assertion. A zero denominator or zero valued argument to a
nonzero valuation operation is a failure unless its explicit exceptional
case is specified above. Incomplete factorization is failure, not a passing
probable-prime result. Preserve the first counterexample and the complete
first-run record; do not move a threshold, silently skip a case or repair
the scientific source and rerun this same frozen audit.

A timeout, runtime error, changed source, unavailable authority or mismatched
public byte pin is STOP, not a mathematical counterexample or a completed
pass. Preserve its actual disposition and create a separately identified
successor if another scientific run is needed. Two programs agreeing do not
constitute an external review. Both run on one local architecture; ordinary
repository CI is not a scientific two-architecture replay of notes programs.

A passing finite result is at most candidate-C. Written proofs and explicit
applications of cited established theorems remain candidate-T at their stated
scope. Nothing in this audit establishes Collatz convergence, optimality of
the diversity constant, a bound on all future primes from an arbitrary fixed
input, an internally produced reference, physical memory or a Canon fold.
