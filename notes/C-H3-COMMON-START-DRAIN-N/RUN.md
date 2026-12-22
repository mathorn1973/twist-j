# Frozen-source execution record

NON-CANONICAL incubation. NO AUTHORITY. L1. Claim #2145.
Candidate C-H3-COMMON-START-DRAIN-N.

## Joint pin and release

Both scientific programs and all their inputs were published together at
`dcd2f7e6fe4181a142f4e360fccfdfed9e6ef3b9`. The GitHub connector read back
all seven source/input files by exact Git blob and byte count before execution.
The source inventory is in CUSTODY.md. The alternate author froze its source
before seeing the new primary; both authors reported no scientific imports,
dry runs or executions before the joint release. The two full-source static
reviews preceded execution and found no gate/domain defect.

The coordinator released execution in
[issue comment 7247165132](https://github.com/mathorn1973/twist-j/issues/2145#issuecomment-7247165132)
at **2026-11-28 23:03:10 UTC**, then read that comment back before starting.
Public main was freshly confirmed at
`6f2e112aafc4f3aca4222bb4bf3dced1d79fe2ed` before release.

## Commands and runtime

From a clean checkout of exactly the joint source pin:

```sh
python3 -B -u notes/C-H3-COMMON-START-DRAIN-N/verify.py
python3 -B -u notes/C-H3-COMMON-START-DRAIN-N/break.py
```

Both commands used Linux, CPython3.12, `PYTHONHASHSEED=0`,
`PYTHONDONTWRITEBYTECODE=1`, `LC_ALL=C`, and `TZ=UTC`, with the
preregistered1800-second limit per command. The commands were captured by an
external execution wrapper; all stdout/stderr and receipts were kept outside
the checkout while running. Every run began and ended with the exact same
HEAD, a clean worktree and unchanged hashes of both programs, model, native
law, preregistration, clarification and conditional proof.

| Program | Architecture | CPython | Start UTC on 2026-11-28 | End UTC | Measured seconds | Exit | Stderr bytes |
|---|---|---|---|---|---:|---:|---:|
| primary | x86_64 | 3.12.14 | 23:03:21.094810 | 23:03:25.075072 | 3.980240 | 0 | 0 |
| primary | aarch64 | 3.12.3 | 23:03:22.328433 | 23:03:25.168456 | 2.840003 | 0 | 0 |
| alternate | x86_64 | 3.12.14 | 23:03:47.459427 | 23:03:54.700310 | 7.240862 | 0 | 0 |
| alternate | aarch64 | 3.12.3 | 23:03:49.090343 | 23:03:53.553833 | 4.463470 | 0 | 0 |

RUN-RECEIPTS.json contains the complete neutral capture records, including
system release, measured durations, all source hashes and empty-stderr hashes.
All four runs completed within the frozen limit. No scientific run failed,
was truncated, retried or replaced. No frozen source was modified.

## Exact stdout custody

| Logical stream | Bytes | Lines | SHA256 |
|---|---:|---:|---|
| EXPECTED.txt | 290220 | 7 | `722ff41d327321b7e64f9943539b004e291e347f6d87c4c2e0f8389663d11190` |
| BREAK.txt | 191334 | 7 | `7fb9a00d95610085191e1c34daa52aa60aad506fe51a643339d6fb18fd001504` |

The two primary captures were compared as complete byte strings and are
identical across architectures. The two alternate captures likewise are
byte-identical. The second architecture's complete captures and receipts were
transferred losslessly with chunk and assembled SHA256 checks before that
comparison. Identical metadata or a green execution marker was not substituted
for the actual byte comparison.

Each stream is smaller than4MiB, so the preregistered single-file form applies.
OUTPUT-MANIFEST.json binds every byte, the file path, offset, size and digest.
No multipart fallback or post-run storage deviation was needed. All captured
scientific stdout is retained. Empty stderr contributes no missing evidence.

The primary and alternate have deliberately different report formats. They
are not expected to have the same stdout hash as each other. Their exact
scientific observations are compared by compare_outputs.py, with the separate
COMPARISON.json and COMPARISON.md record. The comparator only parses committed
outputs; it does not execute either scientific implementation or native law.

## Scope of execution evidence

The primary uses the unchanged public four-coefficient H3 law and original
preparation. The standalone alternate uses the previously published cyclic
five-coefficient arithmetic and its separately written preparation and tests.
The authors are helpers of the same session. This is an alternate implementation
and architecture reproduction, not independent external confirmation.

These are NON-CANONICAL note runs. Ordinary repository CI does not execute
this unregistered note and is recorded separately at the final pull-request
head. Neither four clean runs nor byte agreement promotes a public status,
closes a formal probe, proves an all-time statement or identifies the supplied
H3 carrier with native U. The strict32 scientific failures remain failures.
