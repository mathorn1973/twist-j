# A direct all-frequency lower bound from the conserved-sector signal

**PUBLIC, NON-CANONICAL. candidate-T corollary, pending separate review.**
Owner: #1213, C-PHOTON-ALL-FREQUENCY-SECTOR-LOWER-N.
Author: A. M. Thorn <thorn@twistj.com>. Date: 27 September 2026.
License: Apache-2.0.
Authority: Public Canon v92. Reviewed main: 2294a75656ea10eeef2e11e04ac31f5d57ffdd8d.

This is an explicitly attributed combination of two existing finite results,
not a new assumption about the Gibbs phase. It removes an unnecessary equality
bridge from one sufficient route to a positive scalar P1 coefficient. It does
NOT prove the remaining nondegenerating sector signal.

## 1. Fixed inputs and conventions

Retain exactly the selected W measure, all even periodic volumes L>=4, the
score normalization, temporal electric sign and finite transfer carrier of
#1133. Its proof is Git blob 5b17dd1c5fd414eaee108844954b7705efb4a625.
No zero-topology or ground-state-first restriction is introduced.

In that convention the finite axis contrast is

    Delta_L(q)=Q_(01,01)^L(q e0)-Q_(23,23)^L(q e0),
    q=2*pi*k/L, k not 0 modulo L.

The fixed contact identity converts this to the same surface-current contrast
used in the P1 chain, after a simultaneous coordinate relabeling where needed.
It is not a new observable or a replacement of the ordered limit.

Let b_L(t), 1<=t<L, denote the positive separated plane sequence, NOT the
transverse coefficient named b in the P1 split. #1133 proves

    b_L(t)=kappa^2[c_B,L(t)+C_E,L(t)]
          =integral_(0,1] [r^t+r^(L-t)] dnu_L(r),       (1)

with nu_L a positive finite measure. C_E is the Hermitian electric-transfer
covariance; the raw Euclidean temporal score has the opposite sign. It also
proves the exact character identity

    Delta_L(q)=sum_(t=1)^(L-1) [1-cos(qt)] b_L(t).     (2)

The t=0 term was removed by the exact Delta_L(0)=0 symmetry relation, not by
an arbitrary contact subtraction.

Define

    P_L=L b_L(L/2).                                    (3)

The newer sector result #1208 / merged PR #1209 is read from
notes/C-PHOTON-SLOW-MODE-SECTOR-MAZUR-N/PROOF.md at the reviewed main.
Its 125 conserved sectors have

    p_w=tr_(S_w)(T^L)/tr(T^L),
    m_w=E_w[bar E_i],
    m_w=-E_w[R_i]/(kappa L^(3/2)),
    Gamma_L=(1/L^2) sum_w p_w (E_w[R_i])^2.             (4)

All expectations use the actual finite thermal transfer weights, not a
uniform law on sector labels.

## 2. All-frequency dominance of the midpoint

For 0<r<=1 and j=min(t,L-t), since L is even,

    r^t+r^(L-t)-2r^(L/2)
      =r^j [1-r^(L/2-j)]^2 >=0.                        (5)

Integrating in (1) proves b_L(t)>=b_L(L/2) at every separated time. For every
nontrivial L-th character,

    sum_(t=1)^(L-1)[1-cos(qt)]=L.                      (6)

The weights in (6) are nonnegative. Subtracting the midpoint in (2) therefore
gives the exact positive decomposition

    Delta_L(q)-P_L
      =sum_(t=1)^(L-1)[1-cos(qt)]
                       [b_L(t)-b_L(L/2)] >=0.         (7)

In particular

    Delta_L(q)>=P_L                                    (8)

holds simultaneously at EVERY allowed nonzero frequency, not just the lowest
one. At q=0 it is generally false: Delta_L(0)=0 while P_L can be positive.

## 3. Insertion of the sector-Mazur bound

The existing sector theorem gives for every 1<=t<L

    C_E,L(t)>=sum_w p_w m_w^2.                         (9)

For clarity its finite proof discards only nonnegative off-diagonal terms in
an eigenbasis of T within each sector, then uses weighted Cauchy on the
remaining diagonal. It requires both T and the electric insertion to preserve
the same sectors, as proved in #1208. It is not a claim of spectral gaps,
independent loops or a classical instantaneous autocorrelation.

Since the magnetic term in (1) is nonnegative, (9) implies

    b_L(t)>=kappa^2 sum_w p_w m_w^2.

At the midpoint, or directly after summing (6),

    P_L>=kappa^2 L sum_w p_w m_w^2
       =(1/L^2)sum_w p_w(E_w R_i)^2=Gamma_L.            (10)

Combining (8)-(10),

    BOXED: Delta_L(q)>=P_L>=Gamma_L>=0                 (11)

for all even L>=4 and all nonzero allowed q.

The normalization in (10) is essential: kappa^2 L multiplies a squared
sector mean carrying the denominator kappa^2 L^3, leaving L^-2. No factor
of L or kappa has been fitted or dropped.

## 4. One-sided passage through the original ordered limits

Suppose a future FIXED-MODEL proof supplies numbers delta>0 and epsilon_L>=0
with epsilon_L->0 over the complete admitted even-volume sequence and

    Gamma_L>=delta-epsilon_L                           (12)

for all sufficiently large L. No such bound is asserted in this note.

Take any of the already admitted joint thermodynamic-first profiles of the
original photon program. For each fixed nonzero continuum/lattice axis
frequency in that construction, take its allowed finite-volume approximants.
Equation (11) applies to every one of them, regardless of their frequency.
Every thermodynamic limit or lower limit is therefore at least delta.
The subsequent infrared lower limit remains at least delta. The same is true
for every admitted joint profile, because (12) was uniform in volume and (11)
uniform over frequencies. Hence

    inf_(admitted joint profiles) liminf_IR Delta >=delta>0. (13)

This is a sufficient positive scalar P1 conclusion at the original selected
measure and limit scope. It does not construct a missing limit profile or
assert the broader canonical action-to-physical-photon bridge.

The proof of (13) uses only preservation of a uniform lower bound under
successive limits. It does NOT need

    P_L -> Delta,

nor a full-space weighted second-moment error bounding |P_L-Delta|. Such an
equality bridge may still be needed for estimator identification, tensor
regularity, P2 or spectral S7. It is unnecessary for this LOWER-BOUND argument.
This is the precise qualification to the two-obligation restart stated in
section 10 of the sector-Mazur note.

There is also no q_min substitution: the minimum frequency is not used to
define the limit, and (11) holds for all admitted frequencies at once.

Finally, (13) concerns JOINT differences. It does not automatically prove
inf b -25 sup chi>0 when the independent extrema come from different
profiles. That separate comparison is a stronger sufficient condition, not
an equality that may be inserted without proof.

## 5. Concrete sufficient targets

A collection W_L of sectors with total weight at least p0>0 and
|E_w R_i|>=cL for all w in W_L would give Gamma_L>=p0 c^2 and therefore
Delta_L(q)>=p0 c^2 directly, at every nonzero frequency. The two conditions
remain estimates to be proved for the actual transfer weights.

Using charge conjugation, p_w=p_-w and E_-w R_i=-E_w R_i. For a nonzero
sector w, even one conjugate pair would suffice if

    p_w>=p0>0,           |E_w R_i|>=cL,

uniformly along the prescribed volumes. It would yield

    Delta_L(q)>=2p0 c^2.

These are examples of sufficient estimates, not assumptions adopted as facts.
The congruence R_i=L w_i modulo five does not prove them: the actual sector
support includes values of both signs, as #1208 explicitly demonstrates.

A second sufficient target follows from the full positive mixture rather
than exact conserved-sector means. On r>=1-1/L, Bernoulli gives

    r^(L/2)>=(1-1/L)^(L/2)>=1/2.

Thus

    P_L=2L integral r^(L/2) dnu_L(r)
       >=L nu_L([1-1/L,1]).                            (14)

A lower bound delta/L on this slow band would also imply (13). This note
proves neither that band mass nor the sector estimate (12).

## 6. Necessity is not asserted

Failure to bound Gamma_L from below is not a disproof of P1. The sector
projection retains only part of the thermal electric covariance; other
spectral weight can contribute to P_L and Delta_L.

As an algebraic control, take two equal finite sectors with T=I in each and
E equal to a nonzero off-diagonal symmetric two-by-two matrix in one sector
and its negative in the other. Every sector mean vanishes, so Gamma=0, while
C_E(t)>0 is constant. Then P and every nonzero Delta are positive. This is a
finite-matrix inference control, NOT the selected W model or a phase example.

Likewise a finite-volume positive floor tending to zero cannot substitute for
(12). The old explicit floor in #1133 proves finite positivity only.

## 7. Audit and final boundary

The prospective exact audit source is Git blob
122478c19f7507a6822da385f76336198e242448, publicly pinned in #1213 comment
5856064009 and read back before execution. One Linux x86_64/Python 3.13.5 run
passed with exit zero, no timeout and empty stderr. The audit checks rational
mixtures, all-nontrivial-character identities as exact polynomials, the slow
band, finite two-sector thermal matrices, the sign and L normalization, and
the zero-sector-mean inference control. It does not measure the original
Gibbs model or prove its uniform positive response.

Status of (11), (13) as a conditional implication, and (14): candidate-T,
pending separate review. Finite audit: candidate-C on one architecture.
The actual positive uniform sector/slow-band lower bound remains OPEN.
Full Xi_L, R3, P1 itself, actual P2, S7 application and physical photon remain
OPEN. The R3/Xi route is a separate sufficient approach; (11)-(13) do not
require it first. No Canon, gate, workflow or original source is changed.
