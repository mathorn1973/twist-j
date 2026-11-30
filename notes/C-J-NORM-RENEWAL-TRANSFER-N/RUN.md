# First-run custody and source receipts

**NON-CANONICAL / NO AUTHORITY.** Candidate `C-J-NORM-RENEWAL-TRANSFER-N`.
Owner: A. M. Thorn / Codex-Norm-Renewal-20261130; issue #2175.
Placement: NOT_APPLICABLE. Scientific execution ceiling: candidate-C.

## 1. PUBLIC authority checked before work

- Main: `43831646f7fc4b099a17ddb2897046ac69d4339b`, Public Canon v118 ACTIVE.
- Declared content: `8eae9ad865a4c43adb2c564ee41a17d21c97b929`.
- Annotated tag object: `bf5c0fdc36b79672c75ae00c2c1b9c5633219106`.
- Peeled tag commit: `ea68c81e46f42bc478adcdd36bd6ddfedbfe23c4`.
- The declared content and peeled tag are ancestors of the pinned main.
- Canon size: 1,651,097 bytes.
- Main workflow: [46299019002](https://github.com/mathorn1973/twist-j/actions/runs/46299019002), completed successfully; aarch64 job 141459407189, x86_64 job 141459407486 and aggregate job 141459742985 succeeded. Their individual step dispositions were read.

STATUS was read first, followed by POLICY, AGENTS, CORE and FRONTIER.
The repository's complete normative checksum file was checked successfully:

| File | SHA-256 |
|---|---|
| canon/CANON.md | `90a803672b13ec663d8f6d224bf54764e511469b43e85534f6dbc379dda0d17b` |
| canon/CORE.md | `8d52ea6da07a207473e7c04255ea3a01d97cb0b27535238d5e98ff003a8bceb9` |
| canon/FRONTIER.md | `2720c8032a31a4a0c3a704b00ca462f6e5faad6696958c0e4e03e3b7b74658cd` |
| canon/REGISTRY.tsv | `e8d3228870b432f3fa51cc5154a85386d8eca398e4a409cd1ad02e60ce290afb` |
| canon/CHANGELOG.md | `5df0849616c5a7ec1957ef9a9ca01b04b4fb955d8a8e0626ae48a6f96b7ddec9` |

Issue, branch, note, probe and registry collisions were checked before the
owner issue was opened. The separate existing owners and predecessor
PR #2174 were not modified. The source publication checked main again and
required it to remain the pinned value above.

These authority checks establish the comparison basis, not authority for
this new candidate. Uploaded project snapshots were not treated as current
public authority. No private operational material is part of this package.

## 2. Contract, separate authorship and public pin

The complete result-exposed contract and its four proof papers were published
at `e9b4c85eb4fd40758862804183ca6ff2dafd7732` before the programs ran.
The user's earlier unpublished cross-block counts, source and timeout report
were not reproduced or imported.

The primary author froze their source in original commit
`6cd43d1f8b69a20f4cb9eae4d23806bee7e64bce`. The opposition author froze
their source in original commit `a15cd1066a543c5589d5f92b8e4c43b45f44f00d`
without reading the primary source. The integrated commits are respectively
`52d2d9d3cc19d252cf8a9f5e3e37cd581b8691d1` and
`b8ae9266408c0668669095ea210677ce0282e172`. Their scientific file bytes are
identical to the respective original source commits.

The primary source uses `(1,phi)` coordinates and four-coefficient quartic
reduction. The opposition uses `(phi,bar(phi))` coordinates and independently
implemented cyclic five-coefficient reduction. Each supplies its own word,
trajectory, exact factorization and ledger routines. Neither imports the
other source or scientific predecessor code. Both authors attest that no
scientific import or execution occurred before source publication. Root read
both sources statically. AST parsing and compilation without execution were
performed; no floating literals occur in either source.

The accepted public source pin for both runs is

`b8ae9266408c0668669095ea210677ce0282e172`.

All eight files present at that pin were read back through the GitHub
connector and compared byte for byte with the checkout before execution.
The repository branch and local HEAD were also checked against this pin.
The frozen execution inputs are:

| File | Bytes | SHA-256 |
|---|---:|---|
| PREREG.md | 17228 | `2873c04817b093d84fb9efa1c59ed2bd702774f9c31fb334c5c091fb461a9d69` |
| verify.py | 50123 | `8b360b87762cd42b334c8f28dc413b2d82d13df0707d27008adad52df24d3593` |
| break.py | 52721 | `ee2129e1ffd6ac170575c98f7c70ba76dc7ec0b0e09bece8d5440c7eaa0d6dfc` |

Before that pin, forward proof-only edits narrowed two uses of
"nonperiodic" to "unbounded" and connected the fixed reference readings to
the conditional positive contact account. They did not change PREREG or add
a finite audit domain. No proof, contract or scientific source was changed
after accepted execution. Subsequent changes are result, custody, checksum,
handoff and navigation records only.

## 3. Exact execution procedure

Environment: Debian GNU/Linux 13, Linux kernel 6.18.57, x86_64,
CPython 3.12.14, standard library only. Fixed environment variables:

```text
LC_ALL=C
LANG=C
TZ=UTC
PYTHONHASHSEED=0
PYTHONDONTWRITEBYTECODE=1
```

From the repository root, exactly once each and sequentially:

```text
python3 notes/C-J-NORM-RENEWAL-TRANSFER-N/verify.py
python3 notes/C-J-NORM-RENEWAL-TRANSFER-N/break.py
```

A custody wrapper enforced the 600-second ceiling for each command, the
public source pin, the three frozen input hashes, a clean tracked checkout
and absence of previous run artifacts. It exclusively created each first
stdout and stderr file and recorded time, return code and post-run integrity.
Only the first stdout was allowed as an untracked file before the second
run. The wrapper did not change or generate scientific inputs.

| Run | Started UTC | Finished UTC | Recorded elapsed seconds | Exit | Timeout |
|---|---|---|---:|---:|---|
| verify.py | 2026-11-30T00:52:27.845271+00:00 | 2026-11-30T00:52:30.132009+00:00 | 2.272016 | 0 | no |
| break.py | 2026-11-30T00:52:37.771331+00:00 | 2026-11-30T00:52:41.055432+00:00 | 3.274003 | 0 | no |

The elapsed decimal values are recorded wall-clock measurements, not
mathematical quantities or performance guarantees. Both executions left all
three frozen inputs and the tracked tree unchanged. Each stderr contained
zero bytes and zero lines, with SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
There was no failed or timed-out scientific run in this candidate.

## 4. Preserved first outputs and comparison

| First stdout | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| EXPECTED.txt | 3355 | 64 | `73edebc2aa529b6f08e8c6481bd3abb27c6bddc8a13867157682ad21b63d704b` |
| BREAK.txt | 5238 | 59 | `891661e31d52bc656567582180604ed7603b0191047d015913c7863fec26df59` |

Their formats intentionally differ. Root compared the existing output data
without importing or rerunning either scientific source. Ninety comparison
items agree, covering all mandatory counts, histogram bins, ordered C1 rows,
per-length maxima, finite sets, prescribed witnesses and the three canonical
data digests. A trailing zero is added only when comparing the four- and
five-coefficient presentations of the same quartic element; the preserved
stdout files are not edited. Full outcomes and coverage limits are in
[RESULT.md](RESULT.md).

Both independent implementations within this same session completed all
registered parts and reported zero failures and zero undefined operations.
This is separate-source, single-architecture agreement, not external
independent confirmation. The term "independent implementations" concerns
their authorship and arithmetic paths only.

Ordinary notes-only repository CI does not run these scientific sources.
Repository checks, including architecture jobs, cannot be reported as a
scientific two-architecture replay. No public computation-grade promotion,
merge, Canon update or release is asserted here.

## 5. Local repository checks

The required local repository checks were run after the first scientific
outputs and review records were assembled. All returned exit code zero:

| Command | Actual result |
|---|---|
| `python3 tools/check_policy.py` | `POLICY PASS` |
| `python3 tools/check_canon.py` | `CANON PASS v118 claims=645` |
| `python3 tools/check_ledger.py` | `LEDGER PASS claims=645 items=710 dependencies=1261 evidence=645 history=1196 gates=28 programs=7` |
| `python3 tools/check_gate_contract.py` | `GATE CONTRACT PASS gates=28` |
| `python3 -m unittest discover -s tools -p 'test_*.py'` | 252 tests, OK |

These check repository structure and existing contracts. They do not add a
second scientific architecture or raise the new candidate's status. The
final pull-request workflow is a separate public receipt for its exact head.
