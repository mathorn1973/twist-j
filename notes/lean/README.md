# TWIST-J in Lean

Status: **NON-CANONICAL**. This directory lives under `notes/lean/` and changes no
claim, status, scope, evidence, registry row, frontier row, or Canon line.
Formalizing an algebraic or combinatorial statement in Lean never promotes a
candidate, never grants `PASS` to a probe, and never establishes a physical
claim or cross-layer lift.

## Direction and boundary

Owner direction of 2026-11-25: Lean is intended to become the formal route to
mathematical theorem status, while Python verifiers audit finite-range facts and
falsifiers. Adopting any new status gate in `POLICY.md` requires a separate
policy change and has not been made; current `POLICY.md` and `STATUS.md` remain
the sole governing rules, and this directory is `NON-CANONICAL` preparation.

`canon/CANON.md` (Public Canon v121 snapshot at
`fa807cea2a5ebf4053099dbc54c0878595465a00`, content commit
`bb1eaa6932ec9164834e75cdb65c23945010d1c8`) is the authority on what a claim
states. Every Lean statement is judged against the Canon text, never the
reverse. A Lean theorem whose statement is weaker, stronger, or different from
its Canon row covers nothing beyond what its exact Lean type says.

## Two-surface architecture and external `con-leche` check

The failure mode of machine-authored formalization is mistranslating the
statement while proving something valid about the wrong object. This directory
keeps two surfaces strictly separated:

```text
statement surface   Challenge/<Module>.lean
                    definitions and theorem types only, every proof replaced by
                    `sorry`, reviewed against Canon text and frozen by SHA-256
                    in STATEMENT_SURFACE.tsv before proof work (mandatory rule
                    for Layer 1 and all subsequent layers)

proof surface       TwistJ/<Module>.lean
                    untrusted proof file; accepted only when both the pinned
                    Lean 4.33.1 kernel and the external checker `con-leche`
                    verify that it uses only standard Lean axioms (no `sorryAx`
                    and no project axiom) and matches every definition and
                    theorem type of `Challenge/<Module>.lean`
```

Prospective pre-proof freezing of the statement surface in `Challenge/` and
`STATEMENT_SURFACE.tsv` is the mandatory workflow for **Layer 1 and all
subsequent layers**.

**Layer 0 (`Kernel.lean`) was retrospectively aligned, compared, and frozen**,
not frozen ahead of its initial proof commit. Its exact public chronology and
SHA-256 digests are:

```text
initial 10-identity witness (task prompt)
  TwistJ/Kernel.lean    ee3b71a0e8cc40fe38267504bf6a9d5f05d70b35160f463d450f1fbe4d91e222

4bfac539e7a8826408f16456b15ceba7b9110ff4  (2026-11-25 13:35:38 UTC, first public proof commit)
  TwistJ/Kernel.lean    a9e4afcd7685ca0f7ae76a8c9140d05658c287c9915891be96c0f4f3fc958f0a  (5639 B)
  (16 ring identities + 2 Mathlib cyclotomic-field witness theorems; no Challenge/Kernel.lean yet)

335692f0e9544fd9b4eb6b7a141a01c19f3cd67e  (2026-11-25 17:01:03 UTC, first Challenge/Kernel.lean)
  Challenge/Kernel.lean da2a12f4a72b12d1f67b712c548e269e5031dc885377b29490198ab5308c880b  (4335 B)
  TwistJ/Kernel.lean    a9e4afcd7685ca0f7ae76a8c9140d05658c287c9915891be96c0f4f3fc958f0a  (5639 B)

00cd6a36d243b69aef0bd5a155e6cc1158ad044a  (2026-11-25 17:04:26 UTC, PR #2099 head after pairing header)
  Challenge/Kernel.lean 9ed12f1bc5a266ec7c0adecd3232b83baa2f4d085959ac5defd1c513f114f784  (5124 B)
  TwistJ/Kernel.lean    a9e4afcd7685ca0f7ae76a8c9140d05658c287c9915891be96c0f4f3fc958f0a  (5639 B)

92cb028d1a821cb51a0d46af3cbee008fc06d6fe  (2026-12-06, STATEMENT_SURFACE.tsv + SHA256SUMS added;
                                           one trailing blank LF byte removed at EOF of both Kernel.lean
                                           files for clean `git diff --check`)
  Challenge/Kernel.lean 532f3bd9b0f0373728e1c7e424c441791b39de3342d65363c370c149f1f6be00  (5123 B)
  TwistJ/Kernel.lean    e0278eeaa0907d77a899e34423e8fa054413efdb8a027361a8758c6167d5e430  (5638 B)
```

The historical digest `a9e4afcd7685ca0f7ae76a8c9140d05658c287c9915891be96c0f4f3fc958f0a`
printed inside the `Challenge/Kernel.lean` doc comment records that pre-trim
`4bfac539`/`00cd6a36` proof file; the current frozen digests of both files are
pinned in `STATEMENT_SURFACE.tsv` and `SHA256SUMS`.

The statement-equality checker `con-leche` (`https://github.com/leanprover/con-leche`,
verified external commit `5dc36dc15b7bee891a02406b78a8ac816a47baad`) is invoked
as an external binary outside this repository so that the checker does not carry
its own soundness proof inside the library under check.

## Pinned toolchain and frozen digests

```text
Lean toolchain          leanprover/lean4:v4.33.1 (commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6)
Mathlib                 0df444a360eaa60ab8c11dca51a86af692955474
Lake manifest           lake-manifest.json (all 9 packages pinned to full 40-hex SHAs)
Challenge/Kernel.lean   532f3bd9b0f0373728e1c7e424c441791b39de3342d65363c370c149f1f6be00
TwistJ/Kernel.lean      e0278eeaa0907d77a899e34423e8fa054413efdb8a027361a8758c6167d5e430
Audit.lean              0c2707ea95da268a5525327a45797a1bfb7fd035be0455936b0fec9f3f1e8702
```

## Build and verification

From `notes/lean/` with Lean 4.33.1 and a pre-fetched Mathlib cache:

```bash
lake build
lake build Challenge
lake env lean Audit.lean
```

`Audit.lean` prints the axiom footprint of all 18 theorem declarations. Every
ring identity depends only on `[propext, Quot.sound]` (`one_sub_J` on
`[propext]`), and the two cyclotomic-field witness theorems depend on
`[propext, Classical.choice, Quot.sound]`, with zero `sorryAx` and zero custom
axioms.

External `con-leche` verification (verified on Debian GNU/Linux 13, `x86_64`,
against `con-leche` commit `5dc36dc15b7bee891a02406b78a8ac816a47baad`):

```bash
LP=$(lake env printenv LEAN_PATH)
con-leche --check-graph --search-path="$LP" TwistJ.Kernel Challenge.Kernel
con-leche --olean --module --search-path="$LP" TwistJ.Kernel
con-leche --olean --module --compare --search-path="$LP" Challenge.Kernel TwistJ.Kernel
```

Verified outputs (all three exit `0`):

1. `--check-graph`: import graph acyclic and complete on search path.
2. `--olean --module TwistJ.Kernel`: `con-leche: accepted 23 declarations (--verified)`.
3. `--olean --module --compare Challenge.Kernel TwistJ.Kernel`:
   `con-leche: accepted 0 declarations (--verified)` and
   `con-leche: 23 declarations of Challenge.Kernel are the loaded constants of their names`,
   confirming exact equality of all 4 definitions (`Phi5`, `J`, `phi`, `Jbar`),
   the `cyc5` instance, and all 18 theorem types between `Challenge/Kernel.lean`
   and `TwistJ/Kernel.lean`.

To run the dependency-free static and registry-triage check from the repository
root on any Python 3.12 machine:

```bash
python3 -B notes/lean/verify_lean_surface.py
```

### CI boundary

Repository policy (`AGENTS.md` and `tools/check_policy.py`) restricts GitHub
Actions to the single `.github/workflows/policy.yml` workflow and forbids adding
or modifying workflows without a separate explicit policy change. Accordingly,
on GitHub `PR #2099`, CI runs the two-architecture repository policy, Canon,
ledger, gate-contract, and unit checks (`architecture-x86_64`,
`architecture-aarch64`, and `check`) within the `notes/lean/`-only
scope, while the pinned Lean 4.33.1 + Mathlib
`0df444a360eaa60ab8c11dca51a86af692955474` build, axiom audit, and standalone
`con-leche` check are verified from a clean checkout of the exact PR head on
Linux `x86_64`. Adding a GitHub Actions Lean build job requires a
separate authorized change to `POLICY.md`, `tools/check_policy.py`, and
`.github/workflows/policy.yml`.

## Layer 0: `TwistJ/Kernel.lean`

`TwistJ/Kernel.lean` proves 16 identities in an arbitrary commutative ring `R`
from the single fifth-cyclotomic hypothesis
`Phi5 j : j ^ 4 + j ^ 3 + j ^ 2 + j + 1 = 0` (which cannot be weakened to
`j ^ 5 = 1`), plus 2 witness theorems instantiating `Phi5` on Mathlib's
generator of `CyclotomicField 5 ℚ`:

```text
j^5 = 1
J * phi = j                                J = 1 + j^2, phi = -j^2 - j^3
(J - 1)^3 = j
phi^2 = phi + 1,   phi * (1 - phi) = -1
J * (-j - j^2) = 1
J^5 * phi^5 = 1
(1 + j^2)(1 + j^4)(1 + j^6)(1 + j^8) = 1
(1 + j^2) + (1 + j^4) + (1 + j^6) + (1 + j^8) = 3
J * (a + b*j + c*j^2 + d*j^3) = (a - c + d) + (b - c)*j + a*j^2 + (b - c + d)*j^3
J * Jbar = 2 - phi,   (2 - phi) * phi^2 = 1    Jbar = 1 + j^3
1 - J = -j^2,   (1 - J)^5 = -1,   (1 - J)^10 = 1
J^4 - 3*J^3 + 4*J^2 - 2*J + 1 = 0
phi5_of_isPrimitiveRoot,   phi5_cyclotomicField
```

Note on scope: `norm_J` and `trace_J` prove the ring-level product and sum of
the four images `1 + j^(2t)`. Tying them to Mathlib's `Algebra.norm`,
`Algebra.trace`, and `Matrix.det M_J` is kept separate for Layer 1:

```text
J-GOLDEN-BRIDGE    all three displayed ring equations proved
J-STEP             step formula and characteristic polynomial proved; det M_J,
                   tr M_J, Algebra.norm/trace, and their equality remain open
J-MODULUS-CHORD    J * Jbar = 2 - phi and (2 - phi) * phi^2 = 1 proved in R
J-TENTH-ROOT       1 - J = -j^2, (1 - J)^5 = -1, (1 - J)^10 = 1 proved; exact
                   order 10 (primitivity) and exp(-i*pi/5) remain open
J-UNIT             explicit inverse and ring-level 4-image product proved;
                   Algebra.norm J = 1 in Q(zeta_5) remains open
J-PROJECTIONS      open (archimedean embedding in Complex)
```

## Full T-row triage

`TRIAGE.md` and `TRIAGE-T.tsv` classify all **497 `T` rows** in Public Canon
v121 by normative layer, formalizability class, vocabulary and effort.
The 483 rows at v117 gained 5 in v118, 4 in v119, 3 in v120 and 2 in v121.
The last five concern H3. Each still has `OPEN` Layer 0 coverage.

## Relation to earlier Lean notes

`notes/lean-j-cyclotomic/` is untouched and is not imported. Historical
unmerged branches `notes/lean-twistj-*` (Lean 4.30.0) and `notes/lean-v119-6b48f2`
(`92cb028d1a821cb51a0d46af3cbee008fc06d6fe`) are preserved unchanged on their
refs. Relative to `00cd6a36d243b69aef0bd5a155e6cc1158ad044a` on `notes/lean-1`,
five files retain their exact `00cd6a36` SHA-256 digests (`lean-toolchain`,
`lakefile.toml`, `lake-manifest.json`, `TwistJ.lean`, and `Audit.lean`), while
`Challenge/Kernel.lean` (`9ed12f1b...` to `532f3bd9...`) and `TwistJ/Kernel.lean`
(`a9e4afcd...` to `e0278eea...`) differ from `00cd6a36` solely by removing the
trailing blank LF byte at EOF; `STATEMENT_SURFACE.tsv`, `SHA256SUMS`,
`verify_lean_surface.py`, and the complete 492-row Public Canon v119 triage
(`TRIAGE-T.tsv`, superseding the partial `TRIAGE-L1-T.tsv`) were added in
`f71cc931915f27059ea55234276e5bc147785ad9`. The v121 update keeps those
492 triage rows, the proof and statement files, and the toolchain pins
byte for byte. The build history uses neutral platform descriptions.
