# Incubation replay

NON-CANONICAL. L1. The source and expected outputs are the package recorded
in `8cd1d6a3c2597145d9daab12ed89ec20436ef5d6`. The source read by
`source_replay.py` has Git blob `bea7b4aba4623d5970db49abeceabebed70e77ed`.
The two preregistration commits and breaker freeze are in README.md.

| Operating system | Architecture | Python | Outcome |
|---|---|---|---|
| Linux | x86_64 | 3.12.16 | Exact primary and supplementary results, all ten output files |
| Linux | aarch64 | 3.11.2 | Replayed the same package, all ten output files byte-identical |

The aarch64 worktree was based on the preregistration branch. The package's
20 file digests matched before replay. All seven program invocations in
README.md completed and every emitted file matched the committed copy via
`cmp`. The computations used standard-library integer arithmetic.
`SHA256SUMS` contains the file commitments for this package.

The apparatus breaker used separately written ring arithmetic from the
frozen conditions. The architecture replay reused the same code. The
public release or probe protocol has not been invoked for these notes.
