# Native phase-selected closed circulation

**NON-CANONICAL. Candidate-C finite witnesses; candidate-T exact deductions.**

The unchanged native H3 law admits a closed, reversibly repeating process
whose directed arithmetic current is selected by relative phase. Active
reciprocal J contacts change the very CORR words carrying that current
and thereby change the next transport admission. The construction uses
one supplied finite preparation on a supplied 4 by 2 torus.

The strongest comparison has the same initial matching bit, identical
complete conserved accounts and identical initial norm of every rail
word. Changing only CORR's phase relative to the live CLK reference gives
opposite full-period currents:

```text
Q = 160,   least complete period = 12,
k=0: W_Q = -5, mean current = -5/12 per bond per tick,
k=1: W_Q = +5, mean current = +5/12 per bond per tick.
```

The mean is a ratio of an exact integer transfer and exact tick count.
It is a native account reading, with no physical unit assigned. The
complete field, reference, material and matching bit all return. The
finite witnesses therefore repeat indefinitely without additional input.

## 1. Complete preparation

Use the literal H3 law in [PREREG.md](PREREG.md), with
rho=j^2, J=1+rho, I=J^-1, phi=-j^2-j^3 and Theta=h(J)=2-phi.
Every site has material rails (d,-d). The table gives the other two
rails in positive x coordinate order. The initial matching bit is p.

| Rail and row | x=0 | x=1 | x=2 | x=3 |
|---|---|---|---|---|
| CLK, y=0 | -2 | 0 | 2 | 0 |
| CLK, y=1 | -2 | 0 | 2 | 0 |
| CORR, y=0 | 2 rho^k | 0 | -2 rho^k | 0 |
| CORR, y=1 | 0 | 0 | 0 | 0 |

All thirty combinations of d in {1,J^2,I^2}, k=0..4 and p=0,1 were
fixed before the original execution. There are no later preparations,
reset instructions, supplied branch choices or external reflections.
CLK participates in the actual onsite exchanges and is restored by the
native inverse branch. It is included in every account.

The preserved quantities are the two linear sector sums Qm and Qr,
the complete Hermitian sum Qh=sum(v conjugate(v)), and its positive
scalar account Q=Tr(Qh)/2. Here Qm=Qr=0. The complete stocks are:

| Material gap d | Qh | Q |
|---|---|---:|
| 1 | 40 | 80 |
| J^2 | 104-48phi | 160 |
| J^-2 | 56+48phi | 160 |

The two Q160 families have different Qh. Within a fixed d family, all
launch phases and matching bits have the same complete accounts.

## 2. Why a local contact changes direction

Call a field ready when it has exactly the displayed pattern for one of
the five k values, retaining its actual matching bit. From a ready state,
two C stages advance CORR by rho. The intermediate row consists of four
odd nonzero words, so its B radiation-parity test refuses. After the
second C, the nonzero peaks have radiation half-gap
f=plus or minus (1+rho^e), where e=k+1 modulo five.

The Hermitian norms of these gaps for e=0,1,2,3,4 are

```text
4, Theta, Theta^-1, Theta^-1, Theta.
```

The literal B guards compare them with h(d), selecting these peak tags:

| d | e=0 | e=1 | e=2 | e=3 | e=4 |
|---|---:|---:|---:|---:|---:|
| 1 | 0 | 1 | 2 | 2 | 1 |
| J^2 | 0 | 2 | 0 | 0 | 2 |
| J^-2 | 0 | 0 | 1 | 1 | 0 |

Every active event occurs on both circulating peaks. It changes all four
rail words at those sites. At the next matching, exactly six vertical
contacts and two horizontal CORR contacts refuse modulo two. All other
contacts fix their words. B then applies the reciprocal branch and restores
the ready field. That recovery consumes a tick, so it flips the matching
bit seen at the next ready cut.

At those same carrying bonds, the field immediately before the active B
would admit the next C and change its words. Both implementations check
this counterfactual at the same actual matching bit. This is direct
feedback from B to the transporting C operation. The reference does not
carry a separate independent oscillator alongside the stream.

A block beginning at bit p transfers 5*(-1)^p of Q and
(2+phi)*(-1)^p of Qh through each of the four positive x bonds. It takes
two ticks when quiet and three when active. Every vertical current and
every row-one CORR current is zero at each actual stage. No hidden
compensating transport through the other row supplies the winding.

For d=J^2,k=0,p=0 the exact block history is:

| Ready phase change | Tick interval | Starting bit | Direct peak B tag | Q transfer per bond |
|---|---|---:|---:|---:|
| 0 to 1 | 0 to 3 | 0 | 2 | +5 |
| 1 to 2 | 3 to 5 | 1 | 0 | -5 |
| 2 to 3 | 5 to 7 | 1 | 0 | -5 |
| 3 to 4 | 7 to 10 | 1 | 2 | -5 |
| 4 to 0 | 10 to 12 | 0 | 0 | +5 |

The sum is -5. Each direct B2 is followed by B1 on the two same sites.
There are four B1 and four B2 site events in the complete orbit. The
first matching bit returns, as do all the words. The inverse check
recovers both the preceding full field and its C cut at every tick.

## 3. Phase selects the sign with equal resources

Keep d=J^2 and p=0, and compare k=0 with k=1. The native law, CLK
reference and material are identical. In every individual initial rail
slot, h(v), q(v), v modulo 2O and v modulo (1-j) coincide. The two global
linear sector sums, Qh and Q also coincide. Exact local radiation linear
sums and exact CORR words need not coincide and are not claimed equal.

The phase changes the sequence of B-selected waits and yields W_Q=-5
versus +5 at the same least complete period twelve. Thus equality of
these initial norm and residue observations does not determine the
later signed native circulation. The exact relative phase remains
in the state and is dynamically used.

At ready cuts, the mathematical mark CORR(0,0)/2 advances by rho each
block. Three advances give rho^3=j. In the k=0, d=J^2 case this cut
occurs at tick seven. This is a local fifth-order phase reading of this
prepared process. It is not a global C5 charge or a 2I representation.

## 4. All thirty native cases and sixty controls

For initial p=0, the scalar winding through each positive x bond is:

| d | Least complete period | k=0 | k=1 | k=2 | k=3 | k=4 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 14 | +5 | -5 | +5 | -5 | +5 |
| J^2 | 12 | -5 | +5 | +5 | +5 | -5 |
| J^-2 | 12 | +15 | +15 | -15 | +15 | +15 |

Initial p=1 reverses every sign. The Hermitian winding is W_Q*(2+phi)/5.
It has that sign at both real embeddings since 2+phi and 3-phi are
positive. Every native case has both B branches and nonzero winding.

Each same seed also has two separately specified altered-law controls:

- NO_B retains C and the bit flip. Its period is ten, W_Q=25*(-1)^p,
  and vertical current is zero, independent of launch phase.
- NO_C retains B and the bit flip. Its complete period is two and spatial
  current is zero. Its field can alternate in active launch phases;
  field stationarity at every cut is not assumed.

For the same k=0, d=J^2, p=0 preparation, deleting B changes the mean
from -5/12 to +25/10=+5/2. This diagnostic demonstrates B's effect on
the direction in this preparation. It does not show that B is necessary
for circulation in all H3 sectors. The equal-phase-stock comparison
above keeps the law unchanged and therefore supplies a different,
complementary control.

## 5. What is verified, and how

The prospective [proof](PROOF-REFERENCE.md),
[independent analytical review](REFERENCE-REVIEW.md) and
[exact predicates](PREREG-REFERENCE.md) were frozen before the original
execution. They derive the first-ready blocks and primitive periods,
not only a finite observed recurrence. The finite audit retains all
integer rails and checks each admitted/refused contact, each inverse,
the full accounts at both stages, and local current continuity.

The [source-custody verifier](verify.py) compares independent four- and
five-coefficient implementations over thirty native certificates and
sixty control certificates. These include whole-trajectory digests at
both C and B cuts, exact periods, branch counts and all cut currents.
All ninety descriptors agree in this successor run:

```text
native digest:
87492021e52cdaff41fe81cf85a3f517dcfad29214f6175f2b2037efc709f324
control digest:
10c6c7eb40b68a03c954e0096f9c81e9e5c164600f8cbda9d9f8e1992545abe0
```

[EXPECTED.txt](EXPECTED.txt) is the exact 131422-byte completed stdout.
[RUN.md](RUN.md) records the first clean source-pin local execution.
The unchanged public workflow must reproduce these bytes on x86_64 and
aarch64 at the reviewed head. Its actual run is the architecture evidence;
the local record alone is one x86_64 leg.

The predecessor comparison failed on an outer-list versus outer-tuple
predicate, and is preserved unchanged in PR #2351. This successor's
[correction](CORRECTION.md) changes only that expected container type.
All scientific predicates and the primary source are unchanged. The two
engines were authored independently within this session. The successor
fix was made with the predecessor results known, so it is explicitly
result-exposed, not a fresh blind confirmation or external acceptance.

## 6. Scientific boundary and next obligations

This establishes an interacting, autonomously repeating native arithmetic
current on a prepared H3 carrier. The full stock includes material and
the live reference. B is an onsite exchange; only C transports through
space. The radiation subtotal can change internally, so the complete
system's conservation does not by itself supply source-free Maxwell
equations for the radiation rails.

There is a further exact limitation on the natural phase reading. Its
ready mark advances by rho over both two- and three-tick blocks. If a
single per-tick multiplier eta described this same mark throughout actual
native time, it would require eta^2=eta^3=rho. This implies eta=1 and
rho=1, a contradiction. This consequence of the registered return data
rules out that single-frequency interpretation of this mark. It does
not forbid a Fourier decomposition of a finite periodic trajectory or
a different, separately justified Maxwell reading.

No topology was generated: the torus and its seam were supplied. A
nontrivial torus winding test cannot be carried unchanged to a homology
sphere with H1=0. Closed null-homologous currents there remain possible.
No nonabelian deck action, central spinor return, 2:3:5 selection, native
U factor or full Thue-Morse counter is supplied by the examples.

These are named research obligations, not changes to public GATES.tsv:

| Check | Layer | Required next evidence |
|---|---|---|
| RF-PREP-L1 | L1 state | A fixed native preparation including supplying/resetting resources |
| RF-READ-L1 | L1 state | A native phase/current reader with its memory, stock and back action |
| RF-GROUP-L1 | L1 state | Realized native noncommutative transitions and complete path memory |
| RF-SPACE-L1-L2 | L1 to L2 | A target-independent geometric reading and a discriminator among finite SU(2) quotients |
| RF-BOUNDARY-L2-L3 | L2 to L3 | An admitted oriented boundary and native incidence dictionary |
| RF-SUPPORT-L3-L4 | L3 to L4 | A fixed support map compatible with native contact and identifications |
| RF-STREAM-L4-L5 | L4 to L5 | A fixed field/current map satisfying the declared Maxwell operator equations |
| RF-MEASURE-L5-L6 | L5 to L6 | A physical positive-energy and measurement reading with its full accounts |

The local interacting-current existence check has a witness in the
specified class. The public Canon, registry, open frontier and registered
gates are unchanged. In particular the different native-U/common-ready
obligations and Poincare geometry are not closed by this witness.
