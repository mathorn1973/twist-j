# First completed local run

NON-CANONICAL L1. All eleven prospective source files were published and
read back byte-for-byte before the first scientific execution. The local
checkout then had the exact source tree and no uncommitted changes.

```text
pin_commit: 0e393b6989ae092f9c71f50afcccb838fdc0c570
verifier_sha256: 9b1c29152d1981a31ad8a249e1e3989d61de3e5e42b94ac6783a689858b9f3c7
command: python3 probes/P-H3-ACQUIRED-CONTROL-PHASE-1/verify.py
platform: Debian GNU/Linux 13 (trixie)
architecture: x86_64
python: 3.12.16
exit_code: 0
stdout_sha256: b23d82ba3a5778432a39d5b17ed62a2a6360f6647865615121894e0152b0d40f
stdout_bytes: 136557
stdout_lines: 2
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

Environment: LC_ALL=C LANG=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 TZ=UTC.
Ordinary repository timeout: 600 seconds. Command executed from repository root.

Both separately authored evolution panels returned PASS. Their full canonical
packets agree, with SHA-256
`ffe6b5c1d1d8517998fba1ac1f1ad440e033065f03497d5a600d56150e106cd3`.
The compact scientific stdout is EXPECTED.txt. It retains all specified
summaries, literal input/output states, causal witnesses, control results
and exact incidence certificates. Full native cuts were compared in memory
and remain reproducible from the pinned source. No scientific source was
changed after the pin.

This is one local x86_64 lane. The required public x86_64/aarch64 pair and
aggregate check on the final head must be inspected in the PR receipt.
Same-session code independence, cross-architecture reproduction and external
review are separate matters. This record supplies only the first of those
execution records and does not stand in for the required public pair.
