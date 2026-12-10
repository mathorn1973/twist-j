# Native closed H3 current, phase selection and matching-order memory

Status: **NON-CANONICAL**. Exact L1 research; no public claim promotion.
Written deductions are candidate-T. The finite recorded executions are
candidate-C until any separately reviewed public fold. Owner and authority
are fixed in [PREREG.md](PREREG.md) and [SOURCES.md](SOURCES.md).

The unchanged native H3 law admits a prepared closed circulation with
positive conserved arithmetic stock, exact reversal and a least complete
period of ten ticks. It also admits small closed reciprocal-J phase
selectors. The four registered attempts to put active J contacts in the
circulating row all close in thirty ticks but have zero integrated current.
This is a useful separation of three exact facts, not a Maxwell or
Poincare-space identification.

## 1. A circulating native process

Use the native 4 by 2 periodic carrier, initial matching bit zero, all
rails zero except row-zero CORR:

```text
x:       0   1    2   3
CORR:    2   0   -2   0
```

There is one preparation, followed only by the unchanged C, B and matching
bit update. B is naturally idle in this sector. With rho=j^2 and D=1-rho,
the first two full field rows are

```text
(2,0,-2,0) -> (J,D,-J,-D) -> rho*(2,0,-2,0).
```

Both successive matchings are integrally admitted. The same relation
continues indefinitely. The exact accounts and complete period are

```text
(Qm,Qr,Qh,Q) = (0,0,8,16),
F(2k) = rho^k F(0),
least period of (all rails,matching bit) = 10.
```

For each oriented native C pair define current before the computation as
the target endpoint gain of h(v)=v*conjugate(v), or of
q(v)=Tr(h(v))/2. The source endpoint loses the same amount. B preserves
the site total, giving exact full-tick site continuity. Every executed
row contact in this example transfers Hermitian account 2+phi and scalar
account 5 in the positive x direction. Each bond executes five times per
period. The winding through every full torus cut is therefore

```text
W_h = 5*(2+phi),     W_Q = 25.
```

The two real embeddings of the contact current are 2+phi and 3-phi,
both positive. This is stronger than positivity of only their trace.
Winding counts account crossing a cut repeatedly; it is not newly created
stock and need not be bounded by the stock present at one instant.

The [proof](PROOF-FLOW.md) also establishes, for every native binary C
contact, the divisibility law Delta_Q in 5 Z. It derives the family

```text
row = (1+n,1-n,-1-n,-1+n),  n any integer,
Q = 8*(n^2+1),     period = 10,     W_Q = 25*n.
```

Nonzero scalar circulation in this anti-periodic family needs Q at least
16, attained in both directions. This is a family-specific minimum. No
global minimum across all H3 preparations or physical energy unit is
claimed. The verifier checks n=-3 through 3 in addition to the proof.

## 2. Equal accounts do not determine the current

Five fixed profiles all have the complete accounts (0,0,8,16) and period
ten. Only their phase placement differs. Each has the row (a,b,-a,-b).

| Profile | a | b | Scalar winding | Hermitian winding |
|---|---|---|---:|---|
| Forward | 2 | 0 | 25 | 5(2+phi) |
| Reverse | 0 | 2 | -25 | -5(2+phi) |
| Zero | 1+rho^2 | 1-rho^2 | 0 | 0 |
| Density alias | J | -(1-rho) | -25 | -5(2+phi) |
| Trace blind | J | 1-rho | 0 | 5(1-2phi) |

Zero and density alias have equal scalar rail densities at every even
full cut, with different scalar windings. Zero and trace blind have equal
scalar rail densities at every full cut and every C cut, and equal zero
scalar currents, with different Hermitian currents. A trace observation
loses the opposite currents in the two real embeddings. Neither control
claims a general uniqueness requirement for physical readings.

## 3. A phase step with an accounted J contact

The [phase proof](PROOF-PHASE.md) uses all four native rails on an even
torus. At each site write the zero-center state as (d,-d,f,-f) and let
epsilon=(-1)^(x+y). Start with

```text
d=1,   f=epsilon*J.
```

Every C rotates the radiation gap by rho. B alternates the literal
reciprocal branches (d,f)->(Jd,J^-1 f) and their inverses. The complete
state has period ten and Q=10 times the number of sites. At even cuts the
material has returned and two forward ticks multiply the radiation gap
by rho^2=j^-1; eight forward ticks give j. Both norm contributions are
counted. No bare J multiplication is called norm preserving. The spatial
current of this particular phase orbit is zero even at each C contact.

A relative live reference makes the contact decision phase sensitive:

```text
d=1,   f=1+epsilon*rho^k,    k=0,1,2,3,4.
```

A ready state means d+=d-=1 and f++f-=2. The first next ready state
advances k by one modulo five. Its waiting time is one tick on the idle
advance to phase zero and two ticks on each of the other four advances.
An active B changes local parity so that the next C refuses; the next B
reverses the exchange. No external waiting instruction is supplied.
Five advances take nine ticks and restore the field with the opposite
matching bit. The least complete period is eighteen. The audit expands
all five preparations on both 2 by 2 and 4 by 4 tori, with complete
accounts Q=12 times the number of sites.

At a ready cut the fixed positive port reads f-d=rho^k. Three ready
advances give j; from phase zero this occurs at tick six. In the actual
orbit the same radiation gap reads -j^3 at tick three and +j^3 at tick
seven. These are local signed words. They are not a global central -I
return or an SL(2,F5) action. Indeed this carrier excludes a global
negation. Removing the live reference makes B idle; a common rotation of
the entire radiation sector preserves all branch decisions. These controls
separate relative phase selection from common phase relabeling.

## 4. Native matching order can be recorded

The [memory construction](PROOF-MEMORY.md) uses the CORR row
(1,-1,1,0) or its common offset (2,0,2,1). Parity admission leaves a
nine-field carrier. The two matching-stage maps act as five-cycles with
one shared field. Their analytical commutator is a nontrivial three-cycle.
Changing only the initial matching bit gives different native fields
after two ticks. The complete native orbit has period eighteen for both
initial bits. Its winding is zero.

The stage commutator compares maps; it does not authorize an arbitrary
chronological choice of native matchings. A separate joint host combines
the circulating row and this memory row, with period ninety, Q=34 and
winding 225. The rows are decoupled. Powers 45, 30 and 18 of this native
ninety-cycle have orders 2, 3 and 5 but commute. This explicitly fails to
supply the noncommutative binary icosahedral relations. Period ratios alone
cannot select Poincare geometry.

## 5. The registered interacting attempts cancel

Each of four preparations adds uniform matter gaps d=J or J^-1 at all
eight sites to the forward or reverse circulating row. Every preparation
has Q=64. The two directions for a fixed d have identical full accounts;
the Hermitian accounts differ between the two d choices.

| Preparation | First complete return | B1 site events | B2 site events | W_Q on every full cut | W_h on every full cut |
|---|---:|---:|---:|---:|---|
| J, forward | 30 | 20 | 20 | 0 | 0 |
| J, reverse | 30 | 20 | 20 | 0 | 0 |
| J^-1, forward | 30 | 20 | 20 | 0 | 0 |
| J^-1, reverse | 30 | 20 | 20 | 0 | 0 |

All return before the frozen ceiling 32768. The native inverse, accounts,
local continuity and complete trajectories agree between the two engines.
The first-two-tick branch prediction also passes. These are closed active
oscillators, and all four fail the registered nonzero-circulation test.
No assertion failure is hidden by the overall audit PASS: the prospectively
open existence test has the explicit answer false for each of its seeds.

Deleting B in the counterfactual control restores the ten-tick winding
+25 or -25. Deleting C gives period two and zero spatial current.
The diagnostic laws are not allowed interventions on the accepted process.
The observations neither prove a general obstruction to interacting
circulation nor prove that B is necessary for circulation.

## 6. Evidence and limits

[EXPECTED.txt](EXPECTED.txt) contains the complete deterministic result,
including all 33 common finite certificates, accounts, branch counts,
Hermitian and scalar cuts, trajectory hashes, the comparison and controls.
[RUN.md](RUN.md) records the first clean source-pin execution. Every
registered component passed and both independently written implementations
produced the same 33 descriptors, with comparison digest
`a99ee2d1ce499cb7f4e0bb4d85aace6821318e19b5516cb79e8c673b84b18ae9`.

The primary code uses four integral coefficients; the blind code was
written from the frozen specifications in an independent five-coefficient
ring. It was frozen before seeing the primary code or output. Independence
is within one research session; external scientific acceptance is open.
The local record is one x86_64 execution. The required unchanged public
workflow supplies the separate x86_64 and aarch64 reproduction at the
reviewed head. Its actual run, not this sentence, is the evidence for that
architecture gate.

The supplied finite torus, initial words and local readout are explicit
resources. No native preparer, detector, derivation of the torus, Maxwell
constitutive law, physical Poynting vector, native U factor or full
Thue-Morse counter is supplied. The arithmetic Q account is positive and
conserved in L1; naming it electromagnetic energy would require a further
physical reading. This result closes no current public frontier owner.

### Named remaining checks

These are research obligations, not additions to the public GATES registry.

| Name | Scope | Passing evidence still required |
|---|---|---|
| NF-PREP-L1 | L1 state | A fixed native preparation with all supplying and resetting states included |
| NF-INTERACT-L1 | L1 state | A complete closed orbit with nonzero current on a path participating in active J exchanges |
| NF-READ-L1 | L1 state | A native local reader with its stock, memory and back action accounted |
| NF-GROUP-L1 | L1 state | Native transitions and full path records satisfying the specified noncommutative 2I relations |
| NF-SPACE-L1-L2 | L1 to L2 | A target-independent geometric reading, including comparison with the other finite SU(2) quotients |
| NF-BOUNDARY-L2-L3 | L2 to L3 | An admitted oriented boundary and native incidence dictionary |
| NF-SUPPORT-L3-L4 | L3 to L4 | A fixed support map compatible with contacts and all identifications |
| NF-STREAM-L4-L5 | L4 to L5 | A field/current map satisfying the declared discrete Maxwell equations |
| NF-MEASURE-L5-L6 | L5 to L6 | A fixed positive physical energy/measurement reading with the full conservation law |

The actual advance is an exact native circulation and an exact native
reference-controlled phase process. Their successful interacting
combination and the emergence of spatial topology remain open.
