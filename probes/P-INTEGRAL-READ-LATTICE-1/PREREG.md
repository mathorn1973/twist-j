# PREREG P-INTEGRAL-READ-LATTICE-1

Public preregistration. Frozen before any formal gate execution. Claimed in
issue #2392.

```text
probe        P-INTEGRAL-READ-LATTICE-1
branch       probe/P-INTEGRAL-READ-LATTICE-1
path         probes/P-INTEGRAL-READ-LATTICE-1/
owner        mathorn1973
informs      MINIMAL-READ-DERIVATION [O]
closes       nothing
basis        Public Canon v122, tag canon-v122
             CONTENT_COMMIT 64a08203836e8f81d76befd5fa0781ce027f15bd
             CANON_SHA256   77c920b667ed99210766ece2883de8a7e756f893628afae4ef501343f4999e2c
             main at branch 26b6a6d2f5adb32fdd72603ff1f74c497db014d5
provenance   incubated outside the repository. The theorem was known and an
             identical verifier had passed before this preregistration.
             The expected outcome is therefore not a blind prediction.
```

## Field 1. Equation and statement

`S(z) = diag(z, 1/z)`. For the pair `{beta_1, beta_3}` of
COIN-SELECTION-CONDITIONAL [T] let `sqrt5 A` be the integer coin matrix
`[[1,2],[2,-1]]` or `[[2,1],[1,-2]]`, and let `G = (I + sqrt5 A)/2` be the
one-rung beat, so `G^2 = G + I`.

**The declared choice, INTEGRAL-READ.** It is a premise. It is not derived
from the registered architecture. The author approved it as an explicit
choice on 2026-12-25. It has three parts:

```text
IR1  the read coin A is the alternator of the ladder beat
IR2  one tick of the read walk is one rung, u -> phi u
IR3  the shift S(z) and the beat G preserve one common finitely generated
     full-rank Z[z,1/z]-lattice; the coefficients are in Z, not in Z[1/2]
```

**Theorem.** On the pair, IR3 for `S(z)` and `G` holds for `beta_1` and fails
for `beta_3`. Hence INTEGRAL-READ selects `beta_1` and `w = 1`.

**Proof.** If a finitely generated full-rank lattice is stable under `S G`,
the characteristic polynomial of `S G` is integral over `Z[z,1/z]`, which is
integrally closed, so `tr(S G)` lies in `Z[z,1/z]`. With `sqrt5 A` having
diagonal `(a, -a)`, `tr(S G) = ((1+a) z + (1-a)/z)/2`. For `beta_3`, `a = 2`
gives `3/2`, a contradiction. For `beta_1`, `G = [[1,1],[1,0]]`, and
`Z[z,1/z]^2` is stable under `S` and `G`. QED

**Unadopted alternatives, named in advance.**

```text
DYADIC-LATTICE   coefficients in Z[1/2]          admits both coins
THREE-RUNG-BEAT  one tick is three rungs         admits both coins
CHECKERBOARD     the lattice x + y even, without
                 stability under the shift       selects beta_3
```

**Consequence, not a premise.** Up to a constant diagonal gauge, a momentum
shift and a phase, `S(z)(I + i m X)` is the walk with coin `[[1,m],[m,-1]]`.
At the registered electron value `m = 2` this is `beta_1`. INTEGRAL-READ does
not use `m = 2`.

## Field 2. Code

`verify.py`: Python standard library, integers, Fraction and Gaussian integer
pairs, no float, deterministic output.

```text
A1 A2     the pair, G^2 = G + I
B1 B2 B3  trace obstruction for beta_3, witness lattice for beta_1
B4        independent route: tr((S G)^n) has denominator 2^n for beta_3
C1 to C4  each unadopted alternative behaves as stated
D1 D2     the gauge identity and its value at m = 2
```

## Field 3. Carrier and data

The two-component walk over `Q(z)`. No external data, file or network input.

## Field 4. Systematics and limits

- IR1 is not registered. The ladder alternator and the read coin share a name;
  no public row identifies them.
- IR2 is motivated by LADDER-LIGHTCONE [T], which does not mention the read walk.
- IR3 is not registered.
- An exact-equality reader can read either cover, so INTEGRAL-READ must not be
  defended by saying that `beta_3` could not be read.
- The proof carries the all-lattice statement. B4 is finite corroboration.

## Field 5. Failure threshold

Exact, no tolerance. The probe fails if any of these fires:

```text
F1  a full-rank finitely generated Z[z,1/z]-lattice stable under S and the
    beta_3 beat is exhibited
F2  the beta_1 witness lattice is not stable under S or G
F3  an unadopted alternative does not behave as stated in field 1
F4  the gauge identity fails
F5  a float appears, or the two architecture transcripts differ
```

## Field 6. Action layer

L1 coin carrier only. No lift is performed. GATE-L5-L1-MINIMAL-READ is not
touched. MINIMAL-READ-DERIVATION stays O and STOP whatever the outcome, because
a declared choice is not a derivation from the architecture and the complete
decoder class is still not registered.

## Proposed rows for a later, separate Canon fold

```text
COIN-INTEGRAL-READ-CONDITIONAL  T  the theorem of field 1. It adopts nothing.
COIN-INTEGRAL-READ              D  the Canon dictionary adopts INTEGRAL-READ
                                   (IR1, IR2, IR3) as an explicit choice; it
                                   selects beta_1. DYADIC-LATTICE,
                                   THREE-RUNG-BEAT and CHECKERBOARD are named
                                   and unadopted. No claim that the decoder
                                   architecture forces the choice.
```

The D row fires if a public derivation from the registered architecture
contradicts IR1, IR2 or IR3, or if the conditional theorem is overturned.
Naming another preference does not fire it. COIN-MINIMAL-READ [D] is unchanged
by this probe. These rows are proposals only.
