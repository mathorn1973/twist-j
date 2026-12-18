# P-H3-ONE-SEED-MEETING-1 · preregistration

Status: NON-CANONICAL. Owner: A. M. Thorn / OneSeedMeeting-20261218.
[Reservation #2374](https://github.com/mathorn1973/twist-j/issues/2374).
Branch `probe/P-H3-ONE-SEED-MEETING-1`.
Base `a760a5a1e9c886d65e831937baeff71cc4c5264f`, Public Canon v120.

**Question.** Starting with one occupied site, does the native update
select a first active meeting at an initially empty site, write a temporary
pair and later deliver a transverse signal? Which aspects of the supplied
graph can an observer recover from the record?

The preparations, several event times and free periods were found in
prior exploration. This is a prospective public check of disclosed
predictions. No blind discovery or external data are claimed.

## 1. Equation

Use [the native law and accounts](../../canon/CANON.md#1-the-whole-native-state-and-its-exact-law).
Work in O = Z[j], with j a primitive fifth root. Set rho = j^2,
J = 1+rho, I = -j-j^2 = 1/J, h(w) = w conjugate(w), T = h(J),
q(w) = Tr(h(w))/2, K = 1-rho and E = 1-rho^2.

A tick pairs (p+2k,p+2k+1) vertically on r0,r2,CLK and horizontally
on CORR. On even differences C preserves the mean and multiplies the
half-difference by rho. On odd differences C fixes both words. At each
site B fixes both means. Both differences must be even. In branch order,
for d=(r0-r2)/2, f=(CLK-CORR)/2, apply

    B1   d != 0, h(f) = T h(d)   -> (J d, I f)
    B2   f != 0, h(d) = T h(f)   -> (I d, J f)

and otherwise leave the site alone. Flip p. A meeting is a nonidentity
B. Joint receipt after C, admission and a nonzero transfer are separate
observations. Tick t ends at cut t. Cut 0 is the supplied state.

## 2. Code

The sole accepted program is `verify.py` in this directory, SHA-256
`4ee7fbb409fadc87bb9d8aee1690f46e9a0bdccb2f33dda89494920a4aa9c915`.
After pushing and reading back the two-file pin, run from its clean root

    python3 probes/P-H3-ONE-SEED-MEETING-1/verify.py

Use Python 3.12 and the standard library. The four signed integer
coefficients are in order 1,j,j^2,j^3. There is no data file, random
choice, search over observations, floating threshold or parameter fitting.

## 3. Carrier, inputs and predictions

Every torus has even sides at least 2. Unless stated otherwise p=0,
the only occupied site is (0,0) with (16u,0,8v,0), and u,v are signed
odd integers. The predicted accounts (Qm,Qr,Qh,Q) are

    (16u, 8v, 256u^2+64v^2, 512u^2+128v^2).

**First meeting.** At heights at least 6 expect a meeting iff |u|=|v|.
At (0,1) joint receipt already occurs after C at tick 1 with words
8uK,4vK on the two incoming rails. Predict the first active B, a single
B2 at (0,1) in tick 11, for equal magnitudes. Write

    M=2JE, R=2E, V=(2+rho)E, D=rho E.
    (uM,0,vR,0) -> (uV,uD,vV,-vD).

The incident pair is also tested on misses. Reflect both coordinates
for initial bit 1. Replay width 4, heights 6,8,10,12,16, both bits and
(u,v) in {(1,1),(1,-1),(-1,1),(-1,-1),(9,9),(3,-3),(1,3),(3,1),(0,1),(1,0)}
through tick 11. The last two controls remove a rail.

**All-time exclusion.** Until a first B, follow the two individual free
rails with inputs 16 and 8. Predict first returns including p as follows.

| Height | 16 | 8 |
|---|---:|---:|
| 6 | 426578 | 11858 |
| 8 | 5458 | 338 |
| 16 | 5458 | 338 |

Require support within distances 4 and 3 respectively. At each site and
post-C tick parity compare all pairs of h values obtained from even,
nonzero words on the two rails. Require the set of reduced
positive odd/odd ratios |v/u| compatible with either guard to be exactly
{1} at each height. Use the period gcd, a zero separator on the wide
ring and odd scaling to justify the extension. For heights 2 and 4
separately predict proportional free rails, no B and first full return 10
in the normalized two-column test.

**Temporary pair and transverse motion.** Compare 4 by 12 with u=v=9
and 12 by 12 with u=v=1 through tick 3131. Compare all nonzero cells
in signed coordinates at both cuts of every tick after scaling by nine,
and require identical B events and matching bits. Predict 139 active B
per run. At (0,1) the new pair (r2,CORR) balances at cut 11 and vanishes
at cut 12. First B at (0,-1), (0,2) and the seed occurs at 217,290,3112
respectively. On the smaller board the pair at (0,-1) is exactly

    ((18,0,18,9),(9,18,0,18))

at each cut 917 through 925, with second word -rho times the first,
q=810 each and both zero at 926. On the unit board require the seed's
CORR to change from 0 to 2rho in B at 3112 and split into J rho and
K rho in C at 3113. First off-column occupancy must be at (1,0) at
3113, then (-1,0) at 3122, restricted to CORR throughout this run.

## 4. Systematics and scope tests

* Check all four accounts after C and B on full boards, disjoint rail
  coverage, exact half-integrality, inverse branches, inverse ticks and
  trace identities. Digest full native and control paths in fixed order.
* On the smaller board separately omit only the live B at (11,0,1),
  (917,0,-1) or (3112,0,0), in (tick,x,y) order. Expect first transverse
  occupancy 361 and 3435 through 3600, and none through 3113 respectively.
  These altered updates are sensitivity controls outside the native claim.
* Test two additional 2 by 2 boards with diagonal sites
  (V,D,V,-D) and (V,-D,V,D) in opposite orders, other sites blank.
  For both p, compare sitewise r0, CLK, r2+CORR and each word's h,q
  and parity, with identical global accounts. Require identical readings
  before the step but distinct readings after it, via opposite B branches.
  This tests sufficiency on general states. No one-seed reachability of
  these two boards is presumed.
* Seek a proof that every word at graph distance r from initial support
  belongs to K^r O and that the matched unit seed stays within radius 5
  for all time. Check this radius at every replayed native cut. Test the
  scope of reconstruction by comparing 12 by 24 and 16 by 18 analytically.
  The record includes all words, bit, nonzero C transfers and active B,
  up to one fixed site bijection, without a list of unused adjacencies.
  No independent choice of relabelling at successive times is allowed.

## 5. Failure threshold

One mismatch rejects the affected assertion. A completed scientific miss
prints `FALSIFIED` and concludes `REJECT`. A clean positive run must end
in `P-H3-ONE-SEED-MEETING-1 PASS`. Preserve adverse results. An internal
invariant failure or incomplete execution supplies no successful run.
Reproduction requires exit zero, empty stderr and byte identity against
the one recorded stdout. A missing proof or a counterexample defeats
the corresponding extrapolation even if the replay passes.

## 6. Action layer

L1 only. Times, sites, ordered rails and words are literal state readings.
Nine equal sampled pairs make a temporary record. No identity of a moving
object, minimal cost, permanent memory, spontaneous input, choice of number,
reconstruction of space, generation of the axes or cross-layer lift is
claimed. The event geometry uses already supplied adjacency and matching.
No Canon, registry, workflow or release change is part of this probe.
