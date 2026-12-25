# Native two-slot exchange: transfer, timing, and the pure-transport boundary

**C-U-NATIVE-TWO-SLOT-EXCHANGE-N. NON-CANONICAL / NO AUTHORITY.**

Author: A. M. Thorn. Date: 2026-09-13. Original proof and code: Apache-2.0.
Public preregistration and immutable source custody: issue #994 in
mathorn1973/twist-j. The preceding #993 is complete and unchanged.

**Status:** candidate-T for the proofs, candidate-C for the executed finite
audits. All statements are L1 mathematics on a specified native carrier.
The physical interpretation of two coordinate slots is not adopted. No
physical force, intercell coupling, scattering, occurrence law, QDD instrument,
new source, preparation/reset law, or L1-to-L5/L6 gate is supplied.

## 1. What is being derived

The source is one unchanged native checkpoint, not a product of new copies.
The declared native architecture, rather than J alone, is the premise. We
ask whether two fixed coordinate blocks exchange information under actual U,
then distinguish this fixed-slot dependence from changes to moving packets.
The latter distinction is essential: pure transport must not be sold as a
new scattering interaction or a derivation of a physical force.

The prior factor theorem concerns a complete six-coordinate receiver which
must follow its own T_t. Here the two slots have two coordinates each. Their
JOINT evolution will be derived from U; neither is assumed to be another
independent native cell. This is an explicit change of mathematical target,
not a repair or reopening of #993.

Let x=(a,b,c,d,q,r) in F5^6, with a=p1, b=p4, c=p1p, d=p4p. The native
maps from reproduce/census/verify.py are

    g_a(x)=(b,a,d,c,q,r),
    g_b(x)=(-c,-d,-a,-b,-q,-r),
    g_c(x)=(2-c,1-d+r,2-a,1-b-r,1-q,-r),
    g_d(x)=(2-a,1-b,3-c,4-d,1-q,1-r),
    g_e(x)=(2-a,1-b,3-c,4-d,2-q,1-r).

All coordinate arithmetic is in F5. Write z=sum(x),

    T_t(x)=g_(z+2t mod5)(x), (g_0,...,g_4)=(g_a,g_b,g_c,g_d,g_e).

The actual U increments n and takes t=theta_n=popcount(n) mod2. We use the
existing names Snap for t=0 and Flow for t=1 without identifying either
finite map with a different historical projection or continuum operator.

The invariant synchronized carrier is X14={x:z(x) in {1,4}}. The following
selector table is obtained by substitution, not by choosing a gate:

| input z | t | selected generator | output z |
|---|---:|---|---:|
| 1 | 0 | b | 4 |
| 1 | 1 | d | 1 |
| 4 | 0 | e | 4 |
| 4 | 1 | b | 1 |

The known synchronization and no-write results remain prior inputs. We do
not reopen the initial transient or use g_c at an unprovided later time.

## 2. A complete native two-slot normal form [candidate-T]

The piston part of both d and e is the reflection

    p -> (2,1,3,4)-p.

Its unique fixed point is c0=(1,3,4,2), since 2 is invertible in F5 and
2c0=(2,1,3,4). The b piston map also fixes c0. This center is derived from
the native operations before choosing the message code, not fitted to it.

Define two centered slots

    u=(a-1,b-3), v=(c-4,d-2).

The original state is recovered from (z,u,v,r) by

    a=1+u1, b=3+u2, c=4+v1, d=2+v2,
    q=z-u1-u2-v1-v2-r.

The piston center sums to 10=0 in F5. Thus this is a bijection

    X14 <-> {1,4} x F5^2 x F5^2 x F5,

with all six original coordinates retained. It adds no state.

Let S(u,v)=(v,u), eta=1_[z=1], and e=eta xor t. Then the full update is

    z'=4-3t,
    (u',v')=-S^e(u,v),                                    (1)
    r'=1-e-r.

The q output is reconstructed by the inverse chart above.

**Proof.** When e=1 the selector table chooses b, whose centered piston
map is (-v,-u) and whose r output is -r. When e=0 the selected map is d or e,
whose centered piston map is (-u,-v) and whose r output is 1-r. The trace
column gives z'=4-3t. The inverse chart then fixes q uniquely. QED.

Equation (1) is therefore an exact rewriting of actual U, not an added SWAP
instruction. On a known input phase sheet every step remains a bijection;
the complete two-sheet finite update is not being called globally invertible.

For any nonempty binary control word w of length L,

    (u_L,v_L)=(-1)^L S^[eta_0 xor w_(L-1)](u_0,v_0).        (2)

Indeed eta_(j+1)=w_j, so the parity of all exchange exponents telescopes:

    (eta_0 xor w_0) xor (w_0 xor w_1) xor ...
      xor (w_(L-2) xor w_(L-1)) = eta_0 xor w_(L-1).

All factors -I and S commute, and S^2=I. This proves (2) for every word, not
merely the words in the finite audit. The empty word gives the identity.

## 3. The exchange schedule is already in the native clock [candidate-T]

After a synchronized step, eta_n=theta_(n-1). Consequently

    e_n=theta_(n-1) xor theta_n.                           (3)

The exchange is executed exactly when two consecutive clock bits differ.
It occurs for both 01 and 10, not only on Snap or only on Flow. The onset
of the *physical* meaning of contact is still not supplied by equation (3).

Every even/odd adjacent pair of Thue-Morse bits is complementary:

    theta_(2m)=theta_m, theta_(2m+1)=1-theta_m.

Therefore no three consecutive bits are equal. Gaps between consecutive
changes are lengths of constant-bit runs and belong to {1,2}. Exchanges
continue indefinitely. This proof does not substitute a sampled clock
prefix for an all-time statement.

If an initial synchronized state is assigned at origin zero with eta_0=1,
the first step t=0 is already an exchange. No theta_(-1) is asserted. The
formula with a previous clock bit applies after the first step, or from
any established synchronized current state of an origin-zero trajectory.

## 4. A local code that carries zero without confusing it with absence [candidate-T]

In either F5^2 slot define

    BLANK -> (0,0),
    PRESENT(s) -> the two representatives +/-(s,1-s), s in F5.

The five positive representatives have coordinate sum 1; the five negative
ones have sum -1=4. They are mutually distinct and nonzero. Together with
zero they form an 11-point, negation-closed code C.

The fixed local reader is

    L(0,0)=BLANK,
    L(w)=PRESENT(w1/(w1+w2)) for w in C minus {0}.           (4)

No nonblank denominator vanishes. Negating w changes numerator and
denominator together, so L(-w)=L(w). This is F5 division, not division of
measured real amplitudes. In particular PRESENT(0) is represented by
(0,1) or (0,-1), neither of which is BLANK.

The larger sign quotient F5^2/{+1,-1} has 1+(25-1)/2=13 classes. This is
only a statement about sign-invariant local messages, not a physical bit
bound or uniqueness of the selected six-label code.

The full chosen native code carrier is

    X_C={x in X14:u in C and v in C}.

Its size is 2*11*11*5=1210. It is closed under both native controls by (1).
The entire 6250-point synchronized carrier is larger and still obeys (1).

Let alpha=L(u), beta=L(v). The exact induced update on the CLOSED semantic
state (eta,alpha,beta) is

    K_t(eta,alpha,beta)=(t,S^[eta xor t](alpha,beta)).        (5)

The semantic state has 2*6*6=72 points; every point is realized. Equation
(5) is a factor with its own explicitly derived joint update, not the
six-coordinate target update forbidden by #993. Its fields are readings
of existing coordinates, not extra registers written beside U.

## 5. Transfer with an identical raw receiver and identical raw q,r [candidate-T]

A dependency between decoded quantities can be spurious if source changes
also change the receiver preparation or its environment. Here a direct
family of raw native states avoids that issue at the declared scope:

    x_s=(1+s,4-s,4,2,0,0), s in F5.                       (6)

All five have z=1. They differ ONLY in the first two source coordinates.
The receiver coordinates (c,d)=(4,2) and both raw q=r=0 are identical. The
centered source is (s,1-s), the centered receiver is zero.

At t=0 the actual selector is 1 for all five inputs. Hence

    T0(x_s)=(1,3,4-s,1+s,0,0)=y_s.                        (7)

The post-step source is blank and the post-step receiver is
(-s,s-1)=-(s,1-s). Its local reader gives PRESENT(s). Thus

    (PRESENT(s),BLANK) -> (BLANK,PRESENT(s))               (8)

is performed by one actual native step, including s=0. No separately
applied port, source-controlled timing choice, native-age reset, or added
occupancy coordinate is used. At s=0 the literal witness is

    (1,4,4,2,0,0) -> (1,3,4,1,0,0).

An occupied zero therefore causes a receiver-coordinate change even though
its numerical payload is zero.

For two independently chosen occupied payloads s,t, take

    u=(s,1-s), v=(t,1-t), z=1, r=0, q=4.

In raw coordinates this is

    (1+s,4-s,4+t,3-t,4,0).

Again q,r do not depend on either payload. Native b exchanges the two
message labels. Varying s while holding the entire receiver and raw q,r
fixed produces all five receiver outputs; the reverse direction does the
same when t varies. Holding steps d/e negate each local vector but leave
its message unchanged and are source-blind on the same payload family.

These are exact counterfactual source-dependence statements for native
states, not experiments or physical intervention/independence certificates.
The initial preparation family and physical assignment of slots remain
choices. In particular, changing *occupancy* rather than the value of an
occupied payload may require changing q to stay in the same trace sheet.
The same-raw-q assertion is not extended to BLANK versus PRESENT by fiat.

### Dependence cannot be removed by separate local relabelings

At an exchange, the centered B output is -u, independent of its old v.
For two distinct admitted sources with the same receiver, this gives distinct
outputs. Any bijective reparameterization of the source, or separate
bijective reparameterization of the receiving slot, preserves that
distinction. It therefore cannot turn the receiving output into a function
of its prior local state alone. This remains true for local relabelings
chosen for the known phase and time, provided they do not move coordinates
across the fixed subsystem boundary.

A *joint* or phase-dependent permutation of the two slot identities changes
that boundary contract. Such a transformation is possible and is the next
mandatory control, not something to hide.

## 6. Exact account, clearing by departure, and the zero control [candidate-T]

Let occ(BLANK)=0 and occ(PRESENT(s))=1 in ordinary integers. Let
nu(BLANK)=0 and nu(PRESENT(s))=s in F5. Equation (5) gives

    occ(beta')-occ(beta)=e*(occ(alpha)-occ(beta)),
    nu(beta')-nu(beta)=e*(nu(alpha)-nu(beta)).              (9)

The opposite changes hold for A. The first equation is an INTEGER equality;
the second is an F5 equality. The total occupancy and, more strongly, the
multiset of the two messages are conserved.

An occupied zero can leave one slot and enter the other. Its occupancy
current is nonzero, while its numerical payload current is zero. These two
accounts must not be conflated. No energy or charge interpretation is
assigned to either of them.

The native exchange does clear a donor slot when it transfers its packet
to a blank receiver. It does so by moving the record, not by erasing it.
When both slots are occupied, both old records survive but change location.
This derives a restricted version of the earlier *assumed* swap mechanism
from U itself. It does NOT synthesize the larger #991 device with an
independent accumulator: if c is defined as nu(beta), (9) is a difference
of the current receiver value, not an additional persistent counter.
Nor is that c the native selector trace z. All payload inputs (6) have the
same z and the same subsequent generator schedule.

## 7. The decisive limitation: this is pure transport [candidate-T]

Define the phase-dependent ordered packet label

    P(eta,alpha,beta)=S^eta(alpha,beta).                   (10)

Using eta'=t and (5),

    P(K_t(eta,alpha,beta))
      = S^t S^[eta xor t](alpha,beta)
      = S^eta(alpha,beta)=P(eta,alpha,beta).

Thus (10) is invariant under BOTH controls. On the full centered raw piston
state the corresponding counter-dependent invariant is

    (-1)^n S^eta_n(u_n,v_n).                              (11)

Equations (10)-(11) track the packets rather than keeping their slot names
fixed. They show exactly what the exchange does and does not accomplish.
At fixed raw slots there is a source-sensitive transfer. Following the
transported packet identities, neither payload changes. There is no new
packet creation, pair scattering into different labels, or fresh independent
source supplied by repeated operation. Such a conclusion is stronger than
merely finding a return in a finite test: it holds at every word length.

The same structure can be seen in the two raw linear modes u+v and u-v:

    (u+v)'=-(u+v),
    (u-v)'=-(u-v) if e=0, and (u-v)'=(u-v) if e=1.

The generated centered piston operator set is {I,-I,S,-S}. A basis that
mixes the two slots diagonalizes these operators. This is consistent with,
not a contradiction of, source-to-receiver dependence at a FIXED raw
partition. Which partition represents physically localized subsystems is
an independent physical question not solved by either basis.

### Repeated use and absence of a growing archive

Starting with one present packet and one blank, the next exchange fills
the receiver and empties the donor. The following exchange returns the
same packet. Under actual Thue-Morse timing the exchanges recur with gaps
one or two. A specific local record is therefore retained only until the
next exchange in this preparation; the global packet persists, but a
permanent receiving-site record is not created.

All these preparations are already in X14 and remain there. Their #992
trace-entry commit count is zero even when local occupancy repeatedly
changes. The local filling of a slot is not another global completion
transition. Assigning a fresh event identity or appending a durable log
would require additional event and storage semantics.

An explicit stronger-claim control is to place payload 1 in BOTH slots.
Every future local label is still 1. The frozen local reader cannot output
the sum 2 as a newly generated payload. An arbitrary joint decoder could
of course calculate that sum, but calculation by a decoder would not
write a new native packet. This statement is scoped to this packet code,
not to all possible nonlinear physical readings or arithmetic devices.

## 8. Relation to #990, #992, and #993

The new two-slot law realizes actual coordinate transfer, without applying
U to a derived difference or adding a standalone swap. It does not realize
the missing #990 protected-memory-to-selector tensor: trace histories remain
source-blind in the demonstrated five-payload family.

It uses no new unsynchronized receiver and therefore does not evade or
contradict #993. Each slot is only two-dimensional, with a coupled effective
update; it is not a six-coordinate native factor with its own autonomous T_t.
The one-shot transient writer #992 and its nonrenewability remain unchanged.

The physical conclusion is deliberately limited. Native internal feedback
was already known; the existence of g_b is not a new discovery. What is
provided here is a complete, target-independent normal form for two declared
slots, a raw-source-independent-ready message-transfer witness, its actual
clock law, and a proof separating fixed-slot transfer from packet scattering.

A physical assignment of slots, sources, interactions, and event identities
has not been established. Neither a coupling between independent native
cells nor a many-site network follows from the two-slot calculation. No
new fundamental axiom is declared necessary. The physical owner remains open,
and pure exchange must not be promoted into a derived force merely by name.

For external orientation only, Schumacher and Werner,
'Reversible quantum cellular automata', arXiv:quant-ph/0405174, define their
lattice/causality setting explicitly. Their work supplies no such lattice,
subsystem identification, or interaction for the present U. None of their
quantum theorems is used as a premise here.

## 9. Evidence and status

The specification is issue #994. Both complete programs were placed in Git
and their hashes frozen in comment 5655552618 before either execution.
Neither imports an older verifier or the other program.

| file | Git blob | bytes | SHA-256 |
|---|---|---:|---|
| audit.py | c9159984fce873cfe4efcb520cb263614cd8964c | 10347 | a98c1ff44db501fd8bf3a1f934b7887cde906dd4851554dc0d084a3c33b732c1 |
| crosscheck.py | d9dcf8af756631c21eec756eaa4d16d2dab1c558 | 6184 | de08821de324b9124865422303d07a1a8b9a1cde118336d121ba23a5c84b9284 |

The first runs began at 2026-09-13T19:28:20Z and 19:28:22Z, after source
freezing. Environment: Debian GNU/Linux 13, Python 3.13.5, x86_64, isolated
Python, fixed hash seed, UTF-8 locale and UTC. Both exited zero, with empty
stderr, unchanged source, and no failed prior execution under this candidate.

Main audit: 1033850 assertions. It covers all 625 candidate centers, all
6250 synchronized native states and both controls, all 1210 code states,
all fixed-raw-receiver payload families, 36792 short-word preparations,
and 4608 actual-clock preparations with 64 steps each. Matrix cross-check:
30973 assertions, independently assembled affine maps, the four-element
piston algebra and 1022 matrix-word cases. Their common 4190-byte summary
matches byte for byte, SHA-256
`f5e261e2539d5b1dc450cc3cf85b8e21027d7b3c5c6478c1f95472354c11c18f`.

- Main stdout: 425 bytes, SHA-256
  `e976f80371853680093979d08140750efcf8b16b34f43e1844ee78adfcef6fe9`.
- Cross-check stdout: 286 bytes, SHA-256
  `78708f2071ecb657d8fd903da686e571b82dfd4e5677912668057c6f96bdd386`.
- DETAILS.json: 1280140 bytes, SHA-256
  `4c106570501c91695f9ef29dbd84a218f282af1fc87370028bd310a4dad40558`.

The total 1064823 counts assertions, not independent experiments. These
are two same-session code paths, not blind independent-agent confirmation.
One x86_64 lane is not the public two-architecture gate. Universal statements
are owned by the proofs, not extrapolated from the finite runs.

The public basis remains Canon v85 at main
`7243f81016508574bf731b53d48b54303a6ff03d`, content
`f7b98cb701f120d1cf807955aea1ee035d8376fe`, with declared Canon SHA-256
`c96d06521305c7c6ab046de0be62a3309f05908eb8a82ed1f1f1c86575718a41`
and 617994 bytes. Remote required checks on this tree were read back; no
new full local Canon replay is claimed. The issue and blobs are incubation
custody, not a formal probe commit or public T promotion. No Canon, registry,
frontier, gate, workflow, release, or predecessor was changed.
