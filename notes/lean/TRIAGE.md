# Triage of all Canon `T` rows for Lean formalization

Status: **NON-CANONICAL**. Working planning table only; creates no authority and
changes no claim status, scope, evidence, registry row, or frontier row.
Formalizing an identity in Lean never promotes a candidate and never turns an
algebraic statement into a physical conclusion.

## Scope from Public Canon v117 through v121

The inventory uses `canon/REGISTRY.tsv` and `canon/NORMATIVE.tsv` at
Public Canon v121 (`fa807cea2a5ebf4053099dbc54c0878595465a00`).
The earlier snapshots are v117 (`6f2e112aafc4f3aca4222bb4bf3dced1d79fe2ed`),
v118 (`ea68c81e46f42bc478adcdd36bd6ddfedbfe23c4`),
v119 (`25a055708bdc3342d6ccd387dbb29b7a02bdfdea`) and
v120 (`a760a5a1e9c886d65e831937baeff71cc4c5264f`).

- **Public Canon v117 baseline**: **483 `T` rows** in total (`331` with
  `normative_layer = L1` in `canon/NORMATIVE.tsv`, `88` pure mathematical /
  dictionary rows with `normative_layer = NOT_APPLICABLE`, and `64` rows across
  `L2` to `L6` and `MULTI`; of the 483 rows, `255` contain the literal token
  `L1` in their `REGISTRY.tsv` prose `scope`).
- **Public Canon v118 additions (+5 `L1` `T` rows)**:
  `RELATIVE-CONTACT-FOUR-SLOT-LINEAR-GROUP`,
  `RELATIVE-CONTACT-FINITE-PATH-GUARDED-GROUP`,
  `RELATIVE-CONTACT-DENOMINATOR-TWO-CLASSIFICATION`,
  `RELATIVE-CONTACT-FIVE-SLOT-LEADING-DIRECTION`,
  `RELATIVE-CONTACT-FIVE-SLOT-ISOLATED-SEGMENT`.
- **Public Canon v119 additions (+4 `L1` `T` rows)**:
  `RELATIVE-CONTACT-FIVE-SLOT-OPTICAL-MINIMAX`,
  `U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON`,
  `J-INERT-NORM-ORDER`,
  `H3-SIGNED-CURRENT-PHASE-READ`.
- **Public Canon v120 additions (+3 `L1` `T` rows)**:
  `H3-REFERENCE-CIRCULATION`, `H3-RECIPROCAL-AXIS-PHASE-CONTROL`,
  `H3-C-CONTACT-CURRENT-QUANTIZATION`.
- **Public Canon v121 additions (+2 `L1` `T` rows)**:
  `H3-ONE-SEED-METRIC-AMBIGUITY`, `H3-BALANCED-PAIR-PROJECTION`.
- **Public Canon v121 complete inventory** covers all 497 `T` rows, including
  345 in `L1`. The original 492 rows are unchanged. The five additions use
  `V8` and have `OPEN` Layer 0 coverage. Three require statement splitting
  and two need frozen definitions. Their exact gaps are in `TRIAGE-T.tsv`.

## Classification axes

1. **`formalizability_class`** (readiness for `Challenge/` statement freeze):
   - `READY_STATEMENT`: Pure mathematical statement expressible directly over
     Mathlib 4.33.1 plus Layer 0/1 algebraic types (`Z[zeta_5]`, `Q(zeta_5)`,
     `Q(sqrt 5)`, `F_5`, matrices, polynomials, finite groups, elementary real or
     complex analysis). Ready to author in `Challenge/` against `canon/CANON.md`.
   - `NEEDS_FROZEN_DEFINITIONS`: Mathematical theorem whose statement first
     requires freezing reusable TWIST-J domain definitions in `Challenge/` and
     reviewing them against the Canon before proof work starts (for example the
     origin-zero native update `U` on `N_0 x F_5^6`, relative two-slot/multi-slot
     contact operators, QDD lattice Gram `G = I - u*u^T/5`, H3 torus step
     `Phi = B o C_p`, `U_RF` reduction tuples, or `O_lambda` Haar Koopman
     operators).
   - `NEEDS_STATEMENT_SPLITTING`: Multi-clause Canon entry whose `scope` joins an
     exact mathematical theorem with boundary exclusions, external encoding
     assumptions, or multi-part audit clauses that must first be split into
     atomic mathematical declarations before freezing in `Challenge/`.
   - `OUT_OF_LIBRARY_SCOPE`: Higher-layer continuum, field-theoretic,
     cosmological, or Standard-Model / metric physical-dictionary entries whose
     substantive content lies outside the discrete/algebraic Lean library target.
     Even when an entry contains a rational arithmetic formula (such as
     `89/5 = 18 - 1/5` or `3/13`), excluding the row prevents trivial rational
     equalities from being misread as formal proofs of physical claims.

2. **`vocabulary`** (domain prerequisites):
   - `V0`: General mathematics (finite sets, permutations, graphs, matrices,
     cochains, polynomials, convexity), no TWIST-specific carrier.
   - `V1`: `J = 1 + zeta_5^2` kernel, `Z[zeta_5]` ring/norm/trace, relative
     slot-contact algebra.
   - `V2`: `Z[zeta_5]`-modules, CM5, Galois/Hodge forms, `F_5`/`F_25`, `2I` and
     `SL_2(F_5)` algebra.
   - `V3`: `Q(sqrt 5)`, `Z[phi]`, quadratic characters, Lucas/Fibonacci matrices.
   - `V4`: Thue-Morse, radix carry, rapidity, Dirichlet polynomials, symbolic
     dynamics.
   - `V5`: Five-cell rational/integer register `Q^5` / `Z^5`.
   - `V6`: QDD lattice `Z^4` with `G = I - u*u^T/5`, `G`-adjoint `A^sharp`, and
     stabilizer/instrument algebra.
   - `V7`: Native update `U` on `N_0 x F_5^6`, five kernel generators,
     checkpoints, and observation horizons.
   - `V8`: Discrete apparatus models: H3 torus, plenum, decoder/record/energy
     accounts, `q`-DFAO and `U_RF` reduction tuples.
   - `V9`: Archimedean (`R`, `C`), Hilbert-space, toral/Haar Koopman, logarithm,
     and dilogarithm analysis.
   - `V10`: Higher-layer continuum or physical-dictionary claim (`OUT_OF_LIBRARY_SCOPE`).

3. **`difficulty`** (estimated formalization effort once vocabulary exists):
   - `E`: Explicit finite object, ring identity, or concrete matrix/polynomial
     computation (single section, `linear_combination` / `decide` / `norm_num`).
   - `S`: Universal theorem using standard Mathlib lemmas (one dedicated module).
   - `H`: Substantial multi-lemma development or missing upstream Mathlib theory
     (for example Baker linear forms in logarithms for `LOG-AXES-INDEPENDENCE`
     or analytic `Li_2` functional equations for `WALL-LI2-RUNG`).
   - `N/A`: `OUT_OF_LIBRARY_SCOPE`.

## Summary tables

### By formalizability class

```text
formalizability_class        v117   +v118   +v119   +v120   +v121   v121
READY_STATEMENT               106       0       1       0       0    107
NEEDS_FROZEN_DEFINITIONS      174       5       2       1       1    183
NEEDS_STATEMENT_SPLITTING     179       0       1       2       1    183
OUT_OF_LIBRARY_SCOPE           24       0       0       0       0     24
total                         483       5       4       3       2    497
```

### By normative layer (`canon/NORMATIVE.tsv`)

```text
normative_layer    v117   v121   READY   NEEDS_DEF   NEEDS_SPLIT   OUT_OF_SCOPE
L1                  331    345      37         133           175              0
NOT_APPLICABLE       88     88      64           7             3             14
L2                    7      7       3           4             0              0
L3                    1      1       1           0             0              0
L4                   21     21       1          18             1              1
L5                   16     16       0          11             0              5
L6                    8      8       1           6             0              1
MULTI                11     11       0           4             4              3
total               483    497     107         183           183             24
```

### By vocabulary and difficulty (all 497 `T` rows in Public Canon v121)

```text
vocab     E     S     H   N/A   v117   v121   domain
V0       25     7     3     0     35     35   general mathematics, matrices, cochains, graphs
V1       20     8     5     0     27     33   J kernel, Z[zeta_5], relative-contact algebra
V2       36    27    12     0     75     75   Z[zeta_5]-modules, CM5, F_5/F_25, 2I / SL_2(F_5)
V3       14     4     3     0     21     21   Q(sqrt 5), Z[phi], Lucas/Fibonacci, quadratic forms
V4        5    24     1     0     30     30   Thue-Morse, carry, rapidity, Dirichlet algebra
V5        3     1     0     0      4      4   five-cell register Q^5 / Z^5
V6        3    32     0     0     35     35   QDD lattice Z^4 and G-self-adjoint projections
V7       52    13     6     0     70     71   native update U on N_0 x F_5^6 and kernel census
V8       67    43    38     0    141    148   H3, plenum, decoder, record/energy, U_RF metrology
V9        0    10    11     0     21     21   archimedean C/R, Koopman/Haar, Mahler, Li_2
V10       0     0     0    24     24     24   higher-layer continuum / physical dictionary (excluded)
total   225   169    79    24    483    497
```

## Recommended formalization waves

1. **Wave 1 (`READY_STATEMENT` in `V0` to `V5`, 94 rows)**: Pure algebraic,
   cyclotomic, finite-field, matrix, and number-theoretic statements needing only
   Mathlib plus Layer 1 (`21` in `V0`, `14` in `V1`, `40` in `V2`, `10` in `V3`,
   `9` in `V4`, `0` in `V5`; `Z[zeta_5]`, `M_J`, `Algebra.norm`/`trace` tie,
   `Q(sqrt 5)`, `F_5`/`F_25`). Includes completing the open algebraic clauses of
   Section 1 (`J-STEP`, `J-UNIT`, `J-TENTH-ROOT`, `J-RAMIFIED-CHORD`,
   `J-SIGNED-TRACE-MAHLER-RIGIDITY`) and the v119 inert-prime order theorem
   `J-INERT-NORM-ORDER`.
2. **Wave 2 (`Challenge/` definition freeze for `V1` relative contacts, `V6` QDD,
   and `V7` native `U`, 111 `NEEDS_FROZEN_DEFINITIONS` rows, plus 19 remaining
   `V2`/`V4` `NEEDS_FROZEN_DEFINITIONS` rows)**: Author and review exact
   statement-only definitions for the two-slot/multi-slot contact operators on
   `Z[zeta_5]` (`5` in `V1`), the QDD Gram pair `(Q^4, G)` (`35` in `V6`), and
   the five generators plus `U` on `N_0 x F_5^6` (`71` in `V7`), followed by
   the remaining `9` `V2` and `10` `V4` definition-gated rows before unlocking
   proof agents (the other `45` `V8` and `8` `V9` `NEEDS_FROZEN_DEFINITIONS`
   rows sit in Waves 3 and 4, totaling `183` `NEEDS_FROZEN_DEFINITIONS`).
3. **Wave 3 (`V8` discrete apparatus, 148 rows, and non-`V8` statement splitting,
   80 rows)**: The `V8` discrete apparatus block splits into **`103` rows in the
   intersection of `V8` and `NEEDS_STATEMENT_SPLITTING`** plus `45` rows in `V8`
   and `NEEDS_FROZEN_DEFINITIONS`. Together with the `80` non-`V8`
   `NEEDS_STATEMENT_SPLITTING` rows across `V0` to `V5` (`14` in `V0`, `14` in
   `V1`, `26` in `V2`, `11` in `V3`, `11` in `V4`, `4` in `V5`), this accounts
   for all `183` `NEEDS_STATEMENT_SPLITTING` rows; each multi-clause row is
   factored into atomic mathematical lemmas with explicit hypotheses while
   keeping physical and cross-layer exclusions outside the theorem claims.
4. **Wave 4 (`V9` archimedean & ergodic analysis, 21 rows)**: Formalize complex
   cyclotomic projections (`13` `READY_STATEMENT` and `8`
   `NEEDS_FROZEN_DEFINITIONS` rows, including `J-PROJECTIONS`, `PI-FROM-J`,
   `J-MAHLER-MEASURE`, and `BELL-MAGIC-BOUNDARY`), leaving transcendence
   (`LOG-AXES-INDEPENDENCE`, `BRIDGE-DEFECT`) and `Li_2` (`WALL-LI2-RUNG`) gated
   on upstream Mathlib analytic number theory. The remaining `24` `V10`
   `OUT_OF_LIBRARY_SCOPE` rows stay excluded (`94 + 111 + 19 + 148 + 80 + 21 + 24 = 497`).

## Machine-readable schema (`TRIAGE-T.tsv`)

Tab-separated UTF-8 with 11 columns:

1. `claim_id`: unique Canon claim identifier (`status = T`).
2. `introduced_by`: `v117` (483 baseline rows), `v118` (5 rows), `v119` (4 rows),
   `v120` (3 rows), or `v121` (2 rows).
3. `normative_layer`: exact layer from `canon/NORMATIVE.tsv`.
4. `formalizability_class`: `READY_STATEMENT`, `NEEDS_FROZEN_DEFINITIONS`,
   `NEEDS_STATEMENT_SPLITTING`, or `OUT_OF_LIBRARY_SCOPE`.
5. `vocabulary`: `V0` through `V10`.
6. `difficulty`: `E`, `S`, `H`, or `N/A`.
7. `layer0_coverage`: `COVERED_RING_LEVEL`, `PARTIAL_LAYER0`, `OPEN`, or `OUT_OF_SCOPE`.
8. `canon_section`: Canon section number (`1` to `16`).
9. `evidence`: Canon evidence location from `canon/REGISTRY.tsv`.
10. `prerequisite_or_gap`: concrete missing definition, statement split, or
    exclusion reason.
11. `scope`: exact `scope` text from `canon/REGISTRY.tsv`.
