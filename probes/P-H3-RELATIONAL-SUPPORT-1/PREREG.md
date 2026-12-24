# P-H3-RELATIONAL-SUPPORT-1 preregistration

Status: NON-CANONICAL prospective research. No authority or promotion.
Owner: A. M. Thorn / Astra-RelationalSpace-20261210.
Reservation: https://github.com/mathorn1973/twist-j/issues/2353.
Branch: `probe/P-H3-RELATIONAL-SUPPORT-1`.
Base: `aec3b579fe6ec3c77d44a555bc2f773017ded43f`, ACTIVE Public Canon v119.
Action layer: L1 for all native state, account, intervention and gate-map
predicates. The abstract graph and chain controls are mathematical readings,
not an adopted L2 manifold or a passed physical cross-layer gate.

## 1. Equation and question

Use the literal even-torus H3 definition in the canonical subsection
"Native law, full accounts and a funded long-wave sector", first part
"The whole native state and its exact law". The general law applies to
even nx,ny>=2. Its particular long-wave theorem has a narrower carrier;
this probe borrows the full definition and account identity, not that
theorem's approximation or spatial reading.

Let O=Z[j], j^5=1 with 1+j+j^2+j^3+j^4=0, rho=j^2,
J=1+rho, I=J^-1=-j-j^2, phi=-j^2-j^3, h(a)=a*conj(a),
Theta=h(J)=2-phi, q(a)=Tr(h(a))/2. A complete state is all four
rails (r0,r2,CLK,CORR) at each marked site, plus the bit p. Each
native tick performs C, then B, then flips p. C uses the positive
matched pairs (p+2k,p+2k+1), modulo the even axis. The first three
rails move along y, CORR along x. For an even difference a-b,

```text
(a,b) -> ((a+b+rho*(a-b))/2,(a+b-rho*(a-b))/2).
```

Otherwise that pair is fixed. B fixes material and radiation means.
If both differences are even, set d=(r0-r2)/2, f=(CLK-CORR)/2 and
apply these ordered guards:

```text
d!=0 and h(f)=Theta*h(d): (d,f)->(J*d,I*f), tag1;
f!=0 and h(d)=Theta*h(f): (d,f)->(I*d,J*f), tag2;
otherwise unchanged, tag0.
```

Odd differences refuse B. Both positive conserved accounts and sector
sums include every slot, including initially zero ones. These rules
and actual parity decisions are never replaced during the native panel.

The question is whether two perpendicular closed arithmetic currents
can causally affect each other through this native B, what relation
graph their measured events supply, and what topological information
remains undetermined. A known one-axis positive circulation from #2352
motivates a different, prospectively derived 4x4 preparation. Its source,
predictions and outcome are not altered or resumed here.

## 2. Code

`native.py` is the primary four-coefficient implementation using
byte-identical `core.py` from the sealed #2352 source. The independently
authored `blind_two_axis.py` uses byte-identical five-coefficient
`blind_core.py`. Its author read the mathematical specification and
`COMPARISON.md`, not the new primary source or output, before freezing
the checker and `OWN-ASSESSMENT.md`. Both new programs are unexecuted
at this preregistration. The reusable engines have been exercised in
earlier publicly recorded probes. This is a fresh independent panel
implementation, not a claim that the arithmetic engines are new.

The independent author's frozen files were handed over before the
coordinator's source safety review. No new scientific runs precede the
public pin. `graph_topology.py` separately implements signed incidences,
an integral spanning-tree chart and Smith reduction with unimodular
row/column operations. This chain implementation is not independently
rewritten; its topological predictions and proofs are separately
reviewed. Both native implementations independently build the live
site/port graphs and their components. `verify.py` binds all source,
proof and contract hashes before importing code. No network or external
data enter a scientific run.

## 3. Carrier and exact predictions

The complete 30-case roster, means, phase steps, first return, currents,
tag tables and two changed launch states are fixed in
`PREREG-TWO-AXIS.md`. On a supplied 4x4 torus let
s=t=(1,0,-1,0), r=rho^k, d in {1,J^2,I^2}, k=0..4, p=0,1:

```text
r0(x,y)=d, r2(x,y)=-d,
CLK(x,y)=-2*s_x+2*t_y*rho*r,
CORR(x,y)=-2*t_y*rho+2*s_x*r.
```

The first positive complete-state return is sought only up to tick16.
Predicted least periods are 14,12,12, complete Q=320,480,480.
The prediction is for every one of the thirty seeds, without exceptions.
Every period has 320 admitted C pairs,160 changing pairs and exactly
32*(period-10) refusals. Native inverse, full sector/h/q accounts and
site continuity are required at every C/B cut. A ready phase advances
by rho in two or three actual ticks. All varying durations are due to
the unchanged guards, not a supplied scheduler.

At d=J^2,k=0,p=0 the scalar current integrated over one complete period
is -5 on each of the 16 x-bonds and each of the 16 y-bonds. Each full
parallel cut contains four such bonds and gives -20. The entire table
is fixed in the component specification. All integrated linear word
transfers vanish. There is no physical-energy or Poynting assignment.

The reader keeps physical edges whose full-period scalar transfer is
nonzero, and retains their endpoints, direction and signed weights.
The coarse site graph has 16 vertices,32 edges and path group F17.
The radiation-port reader keeps CLK and CORR distinct. It adds a local
incidence only at a B event actually changing both radiative words.
Predict exactly 8 such sites,32 port vertices,32 spatial edges and
8 local links, with two components of 16 vertices,20 edges and cycle
rank5 each. A graph path is not a freely selectable native itinerary.

## 4. Systematics and negative controls

For exactly three ticks compare the base d=J^2,k=0,p=0 to H (only
the CORR row y=1 is phase-multiplied by rho^2) and V (only the CLK
column x=1 is phase-multiplied by rho^2). These supplied launch states
must have equal complete accounts, all initial slot h/q and residues
modulo2 and1-j. H leaves every vertical input word unchanged; V
leaves every horizontal input word unchanged. Predict tick-three
vertical target gain0 versus+5 in H and horizontal gain0 versus-5
in V, at the exact pairs named in the component preregistration.
No periodic claim is made for the alternative launches.

Run the explicitly changed NO_B law for the same three launches and
same three ticks. The compared axis remains exactly identical at all
C/B cuts when B is omitted. These are diagnostic counterfactuals, not
an allowed substitution in the native circulation. The two actual
cross-axis differences must disappear under that altered law.

At the reached base second post-C state S, evaluate only the declared
literal local maps L=B at site(0,1) and V=vertical CLK contact
(0,0)->(0,1). Require LV(S)!=VL(S), complete accounts and literal
inverses, and the explicit commutator witness on Y=LV(S). Only one
local ordering occurs in the unmodified chronology. This formal gate
comparison supplies no unrestricted native controller or spatial
parallel transport. The local gate group is nonabelian; since L is
a noncentral involution, that whole group cannot be 2I. This does not
exclude subgroups, composite words, quotient representations or
different admitted controls.

On the identical 16-site/32-edge skeleton, construct all oriented
integer boundary matrices for: no faces; the 16 standard supplied
torus squares; those squares plus a disk along the positive y-loop at
x=0. Require boundary composition zero and integral homology

```text
unfilled: H0=Z, H1=Z^17, H2=0;
squares: H0=Z, H1=Z^2, H2=Z;
squares+disk: H0=Z, H1=Z, H2=Z.
```

The independent topological arguments identify pi1 as F17,Z^2,Z,
respectively, not merely by homology. Positive x/y seam cochains
annihilate all square boundaries, pair with the axis loops as I2,
and have pairing(0,+1) with the added disk. The native uniform
integrated current W on each bond has full-cut values(4W,4W).
The completion changes no native input or reaction. The disk example
belongs to the stated CW class, not a class of closed manifolds.
`PROOF-BRIDGE.md` states the exact seam-preserving obstruction to
targets with finite H1, chronological cyclic-action restriction and
remaining native-space gate. No metric or topology is tuned to output.

## 5. Failure threshold and disposition

Every equality, guard, inverse, complete account, first return,
stage word/hash, current, local intervention, graph incidence/rank,
chain identity and exact independent descriptor comparison has zero
tolerance: one contrary value rejects that assertion. No seed, phase,
deadline, observable, face attachment or source changes after pinning.
The conditional mathematical boundaries in `PROOF-BRIDGE.md` have
their own stated counterexamples. A failed trial in a wider class is
not a universal negative conclusion about H3 or electromagnetism.

The runner records caught assertion or component exceptions as an
explicit completed rejection and exits zero with deterministic stdout.
That outcome is not scientific PASS. A custody failure, uncaught
failure, nonzero exit or timeout follows the abandoned-pin disposition
in POLICY. Sources are preserved in either case. All positive panel
predicates, controls, topology audits and agreement are needed for PASS.

## 6. Public execution and layer limits

After public source commit and byte readback, run from a clean exact-pin
checkout under the repository deterministic environment and timeout:

```text
python3 probes/P-H3-RELATIONAL-SUPPORT-1/verify.py
```

Retain exact EXPECTED.txt, neutral RUN.md and scientific RESULT.md.
The unchanged required workflow must reproduce the same bytes and
verifier hash on x86_64 and aarch64 at one immutable head and attempt,
with aggregate check. The two-Astra/two-Sol same-session team supplies
separate implementation and analytical opposition, not external
acceptance. All new deductions remain candidate-T and finite audits
candidate-C until a reviewed public fold.

There is no native preparation program, emitted manifold, higher-cell
selection, 2I holonomy, Maxwell field/metric/Hodge/Poynting dictionary,
3D isotropy, all-time U factor, Thue-Morse counter or L6 measure in
this scope. No existing Canon or frontier status is changed.
