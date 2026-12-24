# Notes intake 2026-12-24

**NON-CANONICAL. This page is an index and has no scientific authority.**

It lists 84 notes packages that were stored in one step from open pull
requests. Storing a package accepts no claim, closes no obligation and changes
no Canon status. Each package keeps its own label, and new results in it remain
candidates until a sealed public fold says otherwise. The only authority is the
Canon declared in `STATUS.md`.

Some notes were written against an older Canon and name statuses that have
changed since. Read them with the current `canon/REGISTRY.tsv`.

## How to read "draft", "pending" and "do not merge"

Many packages describe themselves as drafts, as waiting for review, or as not to
be merged. These sentences date from before this intake. The owner approved the
storage on 2026-12-24. The missing independent review is still missing, and no
package may be promoted because it is stored here. These packages asked directly,
in their text, a review or the pull request, not to be merged yet or to wait for
a review: #1163, #1304, #1403, #1411, #1501, #1503, #1510, #1596, #1744, #1837, #1839, #1841, #1843, #2103, #2105, #2107, #2110, #2112, #2114, #2116, #2118, #2120, #2122, #2124, #2126, #2128, #2130, #2132, #2134, #2136, #2138.
Many others say that no merge was requested.

## What the intake checked

- one reader studied each package without knowing the opinion of another reader,
  looked for false or overclaiming sentences and recomputed main numbers;
- a second reader tried to refute every proposed correction and read again the
  packages that had none;
- the scripts of the packages were run on Linux x86_64, with two gaps. Of the 78
  scripts in #2333 only some replay and check scripts were run, and no sampler.
  The tools of #1319 that need input files were not run; their unit tests pass.
  Where a script that was run has a stored output, the output agreed, apart from
  a printed Python version (#1862, #1865), a Canon claim count that has grown
  since (#1958) and the last floating-point digits in two outputs of #2333;
- the reproduction directories below replay byte for byte;
- policy, privacy, Canon, ledger, gate and status-label checks pass on the
  merged tree.

All readers were assistants of one session. This was not an independent
scientific review, and the scripts of the notes were run on one architecture only.

## Scripts that stop

- Three scripts are kept on purpose as the first faulty version:
  `dual_basis_original.py` and `local_material_original.py` in #2112 and
  `synthesis_original.py` in #2128.
- The note verifiers of #1304, #1306, #1308, #1319 and #1607 check files of the
  Canon version they were written for, so they stop on a later `main`. For
  #1304, #1306 and #1308 the programs in `reproduce/` run.
- `joined/replay_compact.py` and `thermal-mass/replay_bands.py` in #2333 need the
  `.npz` files that were left out.

## Files that were left out

- `reproduce/FIELD-THREE-CELL-DELAYED-TRANSFER-N` (#1319): it can pass only at
  Canon v95.
- 22 `.npz` files and one picture of #2333: the public tree admits only text and
  archives of text. They remain in the history of that pull request.

## New reproduction directories

- `reproduce/C-FINITE-HAMILTONIAN-READOUT-N`
- `reproduce/C-HOMOGENEOUS-RECORD-RETENTION-BALANCE-N`
- `reproduce/C-HOMOGENEOUS-RECORD-RETENTION-N`
- `reproduce/C-THERMAL-LAUNCH-CAPACITY-N`
- `reproduce/FIELD-CYCLOTOMIC-WINDOW-AUDIT-N`
- `reproduce/FIELD-L5-ENERGY-FUNDED-COUPLING-N`
- `reproduce/FIELD-TWO-CELL-ENERGY-TRANSFER-N`
- `reproduce/field-finite-chain-first-delivery-n`
- `reproduce/field-work-record-unit-n`

## Not stored

#2043, #2062 and #2069 proposed Canon texts for v114 and v117. Their results are
in the Canon now, so these three pull requests are closed without a merge.

## Packages

The last column names what was changed when the package was stored. The exact
wording is in the commit "Correct the stored package of #N"; where its message and
this table differ, the table is right. An empty cell means that the package is
stored as submitted.

| PR | Head | Path under `notes/` | Title | Change at storage |
|---|---|---|---|---|
| #693 | `221a5f34c13c` | `canon/C-GENERATIONS-L3-TYPED-PREDEFINITION-N.md` | notes: type the GENERATIONS-L3 predefinition | state at v122 added (two quoted rows changed) |
| #695 | `64dc0ed88120` | `canon/C-QS-COUPLING-REV4-TYPED-PREDEFINITION-N.md` | notes: type the QS coupling Rev 4 predefinition |  |
| #812 | `901ec09d3143` | `canon/C-J-PAIR-LOCAL-INCIDENCE-BREAKER-AUDIT-1.md`<br>`canon/C-J-PAIR-LOCAL-INCIDENCE-BREAKER-AUDIT-1` | Record incidence breaker audit and signed-reduction boundary |  |
| #910 | `5dfbcbaa9193` | `C-TT-SHIFT-CONSTRAINT-N` | Add C-TT-SHIFT-CONSTRAINT-N: lapse, shift, exact gauge invariance and constraint propagation (NON-CANONICAL) | sign and factor in two equations; the staggering is one choice, not the only one; degree of the root; a rational factorization outside the class; scope of the P5 check; `D` must be invertible for sections 5 and 6; state at v122 added |
| #966 | `a7dc6c267a59` | `C-TM-MOBIUS-DIGIT-ANTIRESONANCE-N.md` | notes: digit antirezonance, filtration alignment, and Möbius Walsh transfer | the bound at dyadic points follows from RH and is not equivalent to it |
| #1008 | `8c1bb1ae68f8` | `NOTE-BAUER-IKOSAEDR-KROUCENA-STOPA-2026-09-15.check.py`<br>`NOTE-BAUER-IKOSAEDR-KROUCENA-STOPA-2026-09-15.md` | Add NON-CANONICAL note on the Bauer series and the twisted closure trace on X(5) | own labels marked as proposals; the sum converges only conditionally |
| #1014 | `6931773efcc5` | `NOTE-VIETE-ZLATY-ZLOMEK-2026-09-15.check.py`<br>`NOTE-VIETE-ZLATY-ZLOMEK-2026-09-15.md` | Add NON-CANONICAL note on the Viete product, the golden continued fraction and the two halves of J | the spiral fails for p = 3; one identity and the fixed-point statement limited to odd primes; own labels marked as proposals |
| #1021 | `dd9d5d5d974c` | `canon/RH-PROGRAM-DEPENDENCE-PATCH-2026-09-16.md` | notes: refresh RH program-dependence proposal on Public Canon v87 | pointer to a draft that was never merged; state at v122 added |
| #1104 | `87ccd4b80575` | `C-PHOTON-POLE-S1-S7-N`<br>`canon/PHOTON-FINITE-TRANSFER-SCOPE.md` | notes: finite photon transfer, Gauss dynamics, and Canon scope | reader note: the statuses in the text are those of v91 |
| #1163 | `0c534baaf1db` | `C-PHOTON-BCHI-DIRECT-BOUND-N` | notes(photon): positive wiring of the full two-replica measure |  |
| #1189 | `f4eb29c57abf` | `C-PHOTON-CONTACT-ENTROPY-BUNDLE-XI-N` | NON-CANONICAL: product-bundle signed Xi bound | the bound is limited to base paths with no two parallel edges at distance one; a counterexample outside this class is given |
| #1194 | `5f781238d339` | `C-MOBIUS-DIVISOR-ANTIRESONANCE-N.md` | NON-CANONICAL: Möbius divisor antiresonance and prime-power first response | formulas with lost backslashes restored |
| #1211 | `71edc52d1abf` | `C-PHOTON-SECTOR-FLUX-DIAGNOSTIC-N` | NON-CANONICAL: record inconclusive sector-flux diagnostic | private machine label removed; escaped code marks repaired in RESULT.md and RUN.md |
| #1222 | `f5a3f9e3d2e9` | `C-PHOTON-DISCRETE-DEFECT-CONTRAST-N` | notes: reduce photon twist response to integer defect contrast | private machine label removed; escaped code marks repaired |
| #1234 | `8324b6e0f2e5` | `STATUS-MAP-V92-2026-09-27.md` | notes: status map at Public Canon v92 and non-photon attack order (NON-CANONICAL) | two overclaims, one quotation, one count, one path; state at v122 added |
| #1235 | `943469d9c71b` | `RH-PROGRAM-OVERVIEW-2026-09-27` | notes: RH program overview at Public Canon v92 | private machine label removed; two overclaims; notes that are now on main |
| #1304 | `dcfde46760bd` | `C-FIELD-CYCLOTOMIC-WINDOW-AUDIT-N` | Audit exact cyclotomic field lattice and L5 image on both architectures | the bridge in `reproduce/` skips only the v95 source hash check; storage notes added |
| #1306 | `869998eb8c1c` | `C-FIELD-L5-ENERGY-FUNDED-COUPLING-N` | Construct local L5 coupling with exact energy account and Gauss retention | the bridge in `reproduce/` skips only the v95 source hash check; storage notes added |
| #1308 | `23d57d1a0397` | `C-FIELD-TWO-CELL-ENERGY-TRANSFER-N` | Transfer the L5 surplus to fund a second cell reversibly | the bridge in `reproduce/` skips only the v95 source hash check; storage notes added |
| #1319 | `fa0f248b87f6` | `C-FIELD-FINITE-CHAIN-FIRST-DELIVERY-N`<br>`C-FIELD-THREE-CELL-DELAYED-TRANSFER-N`<br>`C-FIELD-WORK-RECORD-UNIT-N`<br>`C-WORK-RECORD-CARTRIDGE-DEVICE-N`<br>`canon/v96-work-record`<br>`v96-cartridge`<br>`v96-controller`<br>`v96-custody`<br>`v96-reserve` | Prepare reviewed v96 work-record fold and engineering prototypes | state at v122 added; `reproduce/FIELD-THREE-CELL-DELAYED-TRANSFER-N` left out, because it can pass only at v95 |
| #1375 | `4a7a89e6aba0` | `C-COMPLETE-STATE-OBSERVATION-SEPARATION-N` | Formalize complete-state, observation, and event-geometry separation | formulas with lost backslashes restored; v97 is no longer the current Canon |
| #1403 | `30095fff125e` | `C-PHOTON-D3-COCHAIN-SPECTRUM-N` | D3 transverse cochain modes and integer-step obstruction (NON-CANONICAL) |  |
| #1409 | `52bdadc8987c` | `C-CHARGE-DEFECT-MOBILITY-N` | Charge mobility: bound-charge obstruction, resonant hops and robustness failure (NON-CANONICAL) |  |
| #1411 | `62487b6e249f` | `C-D3-STRING-TRANSPORT-N` | Exact five-state string endpoint transport and photon-energy bridge boundary (NON-CANONICAL) | the translation law is limited to strings of even length |
| #1413 | `efa63d234348` | `C-ENDPOINT-GAUGE-HAMILTONIAN-SEAM-N` | Common endpoint/gauge Hamiltonian and work, with quantum/native boundary explicit (NON-CANONICAL) |  |
| #1415 | `7b219ed86f3c` | `C-ENDPOINT-NATIVE-PHASE-BRIDGE-N` | Integer endpoint work phase and the exact native reader boundary (NON-CANONICAL) | one sentence put in the past tense |
| #1417 | `8a45b2b7c11f` | `C-U-SYNCHRONIZATION-COHERENCE-DILATION-N` | Common-ready preservation through native synchronization and the phase location test (NON-CANONICAL) |  |
| #1420 | `c5f5697470d5` | `C-INTEGER-CYCLOTOMIC-PHASE-WORK-CONTACT-N` | Integer cyclotomic phase contact with reciprocal channel energy (NON-CANONICAL) |  |
| #1501 | `c34baa826cb8` | `C-TWO-USE-CONTROL-ARCHIVE-N` | A2: conditional two-use control and retained signed archive |  |
| #1503 | `f341b04f7378` | `C-FIVE-SOURCE-PREDICTIVE-SEPARATION-N` | [A3][INCUBATION] C-FIVE-SOURCE-PREDICTIVE-SEPARATION-N (#1500) | the carrier has 705 elements, not 869; three points, not four |
| #1510 | `75b72a01974d` | `C-HB-TWO-PROJECTION-INTERFACE-N` | [INCUBATION] Two-projection contact factor and occupied-wave propagation boundary |  |
| #1527 | `4663229d9c1b` | `C-HB-REFRESH-MEMORY-BOUNDARY-N` | notes: sharp three-coordinate two-contact memory and exact refresh boundary | one personal name replaced |
| #1596 | `a6d2b0d30b9d` | `C-J-AREA-COMMON-CARRIER-JUNCTION-N` | N: typed common-carrier contract and STOP_UNTYPED boundary (L1) | state at v122 added |
| #1606 | `4e708468e6c2` | `C-FUNDED-AREA-INDEPENDENT-REVIEW-N` | notes(C-FUNDED-AREA-INDEPENDENT-REVIEW-N): Independent Review R2 of P-FUNDED-AREA-PHASE-RECORD-1 (#1585 / #1588) | bare T and C labels removed; the claimed two-architecture check reduced to the one recorded x86_64 run; errors in the frozen files listed |
| #1607 | `5a0a9e1b33bc` | `C-J-PHASE-CHAIN-INDEPENDENT-REVIEW-N` | notes: phase-chain review with preserved-pin errata (#1598) | state at v122 and a working run instruction added; a claim ID that does not exist removed |
| #1608 | `4888f8ee2d9f` | `C-NATIVE-EXTENDED-BOUNDARY-REVIEW-N` | [REVIEW][NON-CANONICAL] Native versus extended boundary: independent audit of #1592 and #1596 | the acceptance of #1596 is withdrawn; false statements are listed at the top and corrected or marked in the text; the wrong sizes, hashes and platforms in the table of section 2.1 are left as they were |
| #1621 | `5baf51d3019b` | `C-NATIVE-OCCUPIED-EXCHANGE-ENERGY-BOUNDARY-N` | notes: ready exchange and reference constraints on energy selection | one space in two formulas, with a note |
| #1716 | `c811809c85eb` | `C-HODGE-BOUNDARY-CURRENT-N` | [NON-CANONICAL L1] Boundary-current obstruction and complete arithmetic Hodge map | the pulse model is a chosen auxiliary model from a private draft |
| #1730 | `f6577662eaa0` | `ARROW-IN-MODULUS-2026-10-23` | [NON-CANONICAL] The arrow of time sits in the modulus, not the phase | one false formula and several overclaims; own labels marked as the author's |
| #1744 | `af8a4991cfbb` | `C-HOMOGENEOUS-RECORD-RETENTION-N` | [NON-CANONICAL][L1] Quantitative record retention on the v105 homogeneous capture-current-record law |  |
| #1752 | `e19b07183c3e` | `C-FINITE-HAMILTONIAN-READOUT-N` | [NON-CANONICAL][L1] Finite Hamiltonian readout with a sharp-energy battery |  |
| #1762 | `9b641ecbe372` | `C-THERMAL-LAUNCH-CAPACITY-N` | [NON-CANONICAL][L1] Sharp thermal launch capacity and a guarded two-pair source |  |
| #1772 | `3abf054e435e` | `C-FULL-RECORD-SCALE-LIFT-N` | [NON-CANONICAL][L1] Preserve full-step scale and delimit the selected energy logarithm |  |
| #1835 | `e16a95ae350b` | `C-UNWRAPPED-KINEMATIC-REFERENCE-N` | notes: unwrapped boost, position and clock reference with integer ten-step comparison |  |
| #1837 | `54631cb5128f` | `C-PRIME-TWO-BODY-CHANNELS-N` | notes: exact prime-ideal selection of two-body channels over Z[phi] |  |
| #1839 | `4e8ff2b48b97` | `C-PRIME-ELASTIC-CONTACT-N` | notes: reversible arithmetic contact and exact Dirac chart obstruction |  |
| #1841 | `139453c6dfa9` | `C-W-P0-SCATTERING-N` | notes: exact P=0 scattering matrix of the existing W and transparent fifth-root phase |  |
| #1843 | `1e3737ab7ed6` | `C-GOLDEN-CELL-COMPOSITION-N` | notes: common-frame golden-cell addition and normalized Dirac total obstruction |  |
| #1862 | `85255b14f40a` | `C-COLLATZ-CONTACT-STEP-RECORD-N` | Finite contact Collatz step with two retained depth records | one local path removed |
| #1865 | `b67b5f0783a8` | `C-CONTACT-AFFINE-NUMERATOR-CASCADE-N` | Direct contact affine numerator and retained division-depth cascade | one local path removed; what the count 213750 contains |
| #1869 | `941650ec3349` | `C-CONTACT-FUNDED-TWO-PASS-RENEWAL-N` | notes: funded native source renewal on a fixed Collatz cylinder |  |
| #1880 | `9e2d05020358` | `C-COLLATZ-CONTACT-STEP-RECORD-N-REVIEW-1` | notes: independent blind review of #1862 (review 1) - PASS WITH NOTES | NON-CANONICAL label added; README.md, PREREG.md and review.py marked as frozen phase 1 texts |
| #1889 | `c8c3d9bba4fe` | `C-CONTACT-AFFINE-NUMERATOR-CASCADE-N-REVIEW-1` | notes: independent blind review of PR #1865 (affine numerator cascade), review 1 | NON-CANONICAL label added; README.md, PREREG.md and review.py marked as frozen phase 1 texts |
| #1919 | `d3d167eb3eb8` | `C-CONTACT-INTERFACE-RESPONSE-BOUNDARIES-N` | Record contact response bounds and exact return hypotheses | one personal name replaced; two statements limited to their real scope; five source packages are now on main |
| #1958 | `e8f61772feeb` | `STAVBA-STROJE-2026-11-08`<br>`canon/DEF-FINITE-APPARATUS-ASSEMBLY-CONTRACT.md` | notes: STAVBA-STROJE-2026-11-08, map of the finite apparatus build and an assembly contract (NON-CANONICAL) | state at v122 added; the readers were not independent |
| #2071 | `948ddd240340` | `C-RH-SEMISTABLE-FRAME-N` | RH algebra: sharper slope bound and commutator certificate (rounds 8-19) | one review title no longer says independent; one space in a formula |
| #2103 | `8f0e854c9134` | `C-J-RAMIFIED-CROSSING-N` | [NON-CANONICAL][L1] C-J-RAMIFIED-CROSSING-N: finite crossing, commutator and reader boundary |  |
| #2105 | `6b8af9ea0741` | `C-J-TRACE-DUAL-NATIVE-RAIL-N` | [NON-CANONICAL][L1] C-J-TRACE-DUAL-NATIVE-RAIL-N: paired H3 transport and finite dual-pairing reader |  |
| #2107 | `96330623ecad` | `C-H3-GALOIS-ADDRESS-MOTOR-N` | [NON-CANONICAL][L1] C-H3-GALOIS-ADDRESS-MOTOR-N: signed Galois motor and closed paired return |  |
| #2110 | `9956a4c879a6` | `C-H3-NEUTRAL-COEFFICIENT-TRANSPORT-N` | [NON-CANONICAL][L1] C-H3-NEUTRAL-COEFFICIENT-TRANSPORT-N: clean phase shuttle and four-stroke transport | the obstruction is stated for the one encoding that was proved |
| #2112 | `85c17c405066` | `C-H3-GALOIS-LOCAL-PAIRED-READER-N` | [NON-CANONICAL][L1] C-H3-GALOIS-LOCAL-PAIRED-READER-N: simultaneous tracks and dual integral cyclic bases |  |
| #2114 | `dc7fae61abf0` | `C-H3-NATIVE-COINCIDENCE-N` | [NON-CANONICAL][L1] C-H3-NATIVE-COINCIDENCE-N: native coincidence mark and binary strip |  |
| #2116 | `ac38dfde5e1a` | `C-H3-SEPARATED-SOURCE-READER-N` | [NON-CANONICAL][L1] C-H3-SEPARATED-SOURCE-READER-N: separated native interrogation and capture boundary |  |
| #2118 | `873c5cd84d1a` | `C-H3-SOURCE-ECHO-N` | [NON-CANONICAL][L1] C-H3-SOURCE-ECHO-N: exact source restoration with retained remote records |  |
| #2120 | `1505baef63e9` | `C-H3-CAPTURE-CLOCK-N` | [NON-CANONICAL][L1] C-H3-CAPTURE-CLOCK-N: native timing gate and held equal-account source recovery |  |
| #2122 | `289b63b47566` | `C-H3-READER-ARCHIVE-RESET-N` | [NON-CANONICAL][L1] C-H3-READER-ARCHIVE-RESET-N: worker recovery boundary and delayed native archive | the step from which the return is counted |
| #2124 | `4608516e88d6` | `C-H3-COMMUNICATION-BALANCE-N` | [NON-CANONICAL][L1] C-H3-COMMUNICATION-BALANCE-N: exact worker restitution and compensated relative archive |  |
| #2126 | `32d469651b9b` | `C-H3-TWO-INDEPENDENT-READS-N` | [NON-CANONICAL][L1] C-H3-TWO-INDEPENDENT-READS-N: retained-archive input substitution and renewal obstruction |  |
| #2128 | `cd59f6d8dd0c` | `C-H3-ARCHIVE-INTERFACE-N` | [NON-CANONICAL][L1] C-H3-ARCHIVE-INTERFACE-N: native communication restitution and independent second write |  |
| #2130 | `6bb84fb873e7` | `C-H3-WRITABLE-SILENT-MEMORY-N` | [NON-CANONICAL][L1] C-H3-WRITABLE-SILENT-MEMORY-N: native write and finite silent storage |  |
| #2132 | `f96db81df668` | `C-H3-INTEGRATED-SILENT-ARCHIVE-N` | [NON-CANONICAL][L1] C-H3-INTEGRATED-SILENT-ARCHIVE-N: native absorbing archive and finite isolation |  |
| #2134 | `1976ae88894e` | `C-H3-SECOND-CORRECTION-BANK-N` | [NON-CANONICAL][L1] C-H3-SECOND-CORRECTION-BANK-N: late-pulse rank obstruction and averaged clock | one hypothesis named |
| #2136 | `a5d5a276c16c` | `C-H3-REFUSAL-CLOCK-N` | [NON-CANONICAL][L1] C-H3-REFUSAL-CLOCK-N: native parity escapement and paired timing gate |  |
| #2138 | `524dd4622cf2` | `C-H3-CLOCK-CONTACT-N` | [NON-CANONICAL][L1] Preinstalled refusal clock and retained second material record |  |
| #2144 | `b87bc1747f59` | `C-H3-COMMON-START-LINK-N` | notes: common original-start H3 transfer with exact retention failures | pointer to the later execution |
| #2178 | `a2b934ba6e1d` | `C-J-DYNAMIC-RESOURCE-CLOSURE-N` | Candidate: exact contact digit transfer and dynamic resource bounds | one space in a formula |
| #2333 | `02540f0a0f84` | `experiments/E-PHOTON-FIRST-MOMENTUM-ENERGY-1` | Track first-momentum magnetic energy and detector weight on growing periodic lattices | the failed long mixing campaign reported; 23 binary files left out of the tree, with a pointer to the commit that holds them |
| #2338 | `ed6af35aa752` | `PHOTON-HOMOLOGY-VARIANCE-ROOTS` | [NON-CANONICAL] Classify every finite-strip variance crossover | the starting work #2331 is no longer an open proposal |
| #2342 | `efbbf8f8b04b` | `C-H3-NATIVE-U-FACTOR-N`<br>`canon/H3-NATIVE-U-FACTOR-OWNER-PROPOSAL.md` | [NON-CANONICAL][L1] C-H3-NATIVE-U-FACTOR-N: H3 to native U factor question and owner proposal | v119 is no longer the current Canon |
| #2356 | `ce61709e7561` | `canon/C-NATIVE-RELATIONAL-SPACE-N.md`<br>`canon/PROMO-C-NATIVE-RELATIONAL-SPACE-N.md` | NON-CANONICAL: v120 native-current intake and remaining spatial bridge | marked as a historical proposal; the intake was done in v120 |
| #2368 | `99dafe8106f3` | `C-H2-PERIODIC-FLOW-N` | [NON-CANONICAL] h=2: nativní proudy, místní energetická překážka a ostré minimum kruhu | the minimum is stated for the constrained carrier |
| #2369 | `058282b88c4e` | `H3-BALANCED-COPY-2362` | [NON-CANONICAL L1] H3 balanced copy in 16 ticks and a copy-controlled contact |  |
| #2373 | `f25825fb491c` | `C-U-V-DIVIDER-N` | [NON-CANONICAL][L1] C-U-V-DIVIDER-N: the second clock bit as a relative sign | the basis is v120, not the current state |
| #2379 | `fd5d26e74452` | `C-H3-SIGN-RETURN-N` | [NON-CANONICAL][L1] H3 sign memory, two pasts in one run and the 41-cycle of the least full return | one space in a formula |
