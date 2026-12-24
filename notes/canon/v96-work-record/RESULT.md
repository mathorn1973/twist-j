# v96 work-record preparation: result and remaining gates

NON-CANONICAL / reviewed mathematical proposal and development implementation.
Public Canon v95 remains ACTIVE. This package does not change public authority.
All new work is under notes; the scientific pins, law, thresholds, Canon and
workflows are unchanged. It continues the #1315/#1317 owners on a separate
integration branch based on #1318, without reserving duplicate scientific IDs.

Status today (Public Canon v122): the fold proposed here was done in v96. The
three claims are the Canon rows FIELD-CONSERVATIVE-CHAIN-LAW,
FIELD-CHAIN-FIRST-WORK and FIELD-LOCAL-WORK-RECORD, all [T] at L1. Statements
in this file and in the notes/v96-* directories that v95 is active, that no T
is assigned, or that the fold is still to come describe 2026-10-01. The
reserve, controller, custody and cartridge parts are not in the Canon and
remain unqualified engineering prototypes.

## Delivered result

The mathematical fold is reduced to three proposed conditional L1 claims:
the complete conservative chain law, all-length first work with controls,
and reversible local C5 recording with bounded retention. PROOF.md is
self-contained. CLAIM_MAP.tsv distinguishes proved/imported/assumed content;
DEPENDENCIES.tsv binds55 inspected source files. A separately authored review
of the consolidated proof found no mathematical or scope defect. The old
source reviews and the new editorial review are identified separately.

The exact reserve certifier propagates correlated energy forms across11 banks
and donor-fed auxiliary resets, checks12 configuration/horizon classes with
812 layer snapshots, and produces a separately checkable rational certificate.
It preserves the9.560J/9.780J counterexample. Its supplied bounds are explicitly
hypothetical. Meter uncertainty is distinguished from true energy, including
a separate hold-difference uncertainty; loss cannot be hidden by injection.
It returns CONDITIONAL or a concrete failed inequality/abstract witness,
never QUALIFIED. RESERVE_THEOREM.md does not add a fourth Canon claim.

The parameterized integer runtime and RTL implement the actual fixed law,
not the expected experiment tables. The supervisor separates break, execution,
settled read and commit; invalid observations latch ERROR rather than pretend
to reverse a partial physical change. Its fixed calendar supports both200s
inverse orders. Reference matching, width analysis and a separate source
review support the stated digital scope. Actual generic synthesis reports
38,814 core cells; the supervisor report has 261 cells including two
black-box law instances. These are generic operator counts, not FPGA LUTs.
[SYNTHESIS.md](../../v96-controller/SYNTHESIS.md) records the receipts and
unfinished Arty mapping, resource fit, placed timing and HIL.

The custody package supplies closed target projection, two tri-state forward
predicates, framed nonce commitments, all400 verdict locking and independent
acquisition/time-attestation interfaces. It preserves nested synthetic
provenance and missing local measurements, separates source provenance from
target satisfaction, and refuses an overall physical campaign PASS. A second
review found and repaired four fail-open cases, retained in its REVIEW.md.
Production trusted providers and the complete physical audit remain absent.

The single-cartridge package supplies a disconnected-sensing design candidate,
component references, geometry, a real SCPI adapter through injected transport,
empirical energy-map handling and an injection-aware hold evaluator. Its exact
construction/review disposition is in [its README](../../v96-cartridge/README.md). No
component or assembled cartridge has been measured or qualified in this work.

## Actual validation

The following are executions, not inferred CI coverage:

* The three unchanged scientific reproduction bridges #1310/#1312/#1316
  replayed successfully on Ubuntu22.04/WSL2 x86_64, CPython3.10.12, using
  `tools/check_reproduce.py --base b8ba1a07ad776cdd8d878fe0a407e07312c0e263`.
  Their exact source/stdout hashes are in REVIEW.md.
* Controller:6 software tests;10,948 RTL vectors against the pinned separate
  scalar reference; both200s roundtrips and12 injected fault scenarios,
  actually run using Icarus11.0. Command: `python3 -B
  notes/v96-controller/check.py --output /tmp/twistj-v96-controller`.
* Reserve:17 software regressions and the separate arithmetic checker over
 72,156 exact inequalities. Final development certificate:
 55,208,887 bytes, SHA-256
  `8070517d9108058ea598ebef3bf691da17e042486e8068ae9530dba8cdf2a83d`.
  It includes hold uncertainty, whole-horizon non-G absolute work, and
  complete-slot passive/read swap disturbance. Earlier development
  certificates remain outside Git and are superseded for this result.
* Custody:22 tests. Cartridge acquisition and numerical hold evaluation:24
  tests. Both underwent separate adversarial review and a coordinator replay
  after repairs. Fixtures remain SOFTWARE/SYNTHETIC.
* Repository integrity: policy, Canon, ledger and gate-contract checks pass.
  All 172 repository unit tests passed on Ubuntu 22.04 / WSL2 x86_64,
  CPython 3.10.12. This is separate from the new development tests above.

Generated certificate files, simulator binaries, package downloads, synthesis
transcripts and other large generated material stay outside the repository.
[SOURCE_SHA256SUMS](SOURCE_SHA256SUMS) binds the final new source files,
excluding that manifest itself, not the generated report/transcript bytes.
Existing repository CI does not discover these notes-only development tests;
its green architecture/check status must not be described as hardware,
custody, or new reserve-theorem qualification.

## Scope by work item and next concrete gate

| Item | Present disposition | Next gate |
| --- | --- | --- |
| C96-01 | Independently reviewed self-contained mathematical content proposal | Separate content-fold review and exact selection of retained public dependencies |
| C96-02 | Conditional finite-horizon theorem/implementation with hypothetical budgets | Qualified per-serial maps and complete donor-fed cut0 loss/convergence/deadline bounds; a separately pinned formal audit before status promotion |
| C96-03 | Exact source/RTL, software and simulation; generic synthesis scope separately recorded | Reviewed board IO constraints and placed timing, then bindings to independently qualified physical feedback and HIL |
| C96-04 | Detailed cartridge design and tested software; A1 INCOMPLETE | Finish independently observed pole-state/timing measurement with bounded energy coupling and vendor temperature configuration; circuit/fixture review, then actual assembled 100s/200s holds |
| C96-05 | Physical Stage B not started | Actual Stage A PASS for all three source-cell banks before assembly/qualification |
| C96-06 | Reviewed custody/evaluator software with closed interfaces | Implement and qualify acquisition/reduction/archive and independent attestation providers; authenticate full-state/provenance audit inputs |
| C96-07 | Complete mechatronic assembly not started | Actual Stage B PASS, then detailed fixtures and measured swap/pointer qualification |
| C96-08 | Confirmation not started and not represented as execution-ready | Qualified complete apparatus, independently owned physical gate and newly frozen custody/readiness/roster |
| C96-09 | Three-claim content delta and evidence/review map | Author-approved separate fold/release procedure |

**Decision:** the three mathematical claims are reviewable for a separate
content fold at precisely their conditional L1 scope. Physical work-to-record
confirmation is BLOCKED by actual qualification and custody integration.
No QDD apparatus/class/terminal-event owner or MINIMAL-READ-DERIVATION is
closed. Success or failure of one capacitor implementation cannot prove or
disprove the mathematical theorem or the entire physical apparatus class.

## Separate release checklist

No release action is authorized by this result. A later release task must
refresh public authority and owner state; review/apply only earned content;
preserve frozen evidence; execute the entire required reproduction inventory
on both architectures; freeze the content commit; create the separate
STATUS/README/CITATION release-form commit; pass the actual release gate;
merge without squash/rebase; publicly read back the tree; tag the correct
merge; obtain the successful tag-job manifest; verify downloaded draft
assets; and only then publish an immutable release. Current v95 authority
remains until that process actually completes.
