# Formal run of the fixed-p=7 reader

The first formal run used a clean checkout of the immutable verifier commit. The GitHub contents API returned matching bytes for the preregistration, verifier, receiver and shared H3 kernel before the run started. The GitHub confirmation is timestamped 2026-11-29 08:44:20 UTC. [Public pre-run receipt](https://github.com/mathorn1973/twist-j/issues/2149#issuecomment-7253299908)

```text
pin_commit: 80d0f5e6b1628e21fd9f9092032862bbacd56a31
command: python3 probes/P-H3-P7-QUINTIC-MATERIAL-READER-1/verify.py
platform: Ubuntu 22.04.5 LTS
architecture: x86_64
python: 3.10.12
verifier_sha256: 3e72d9e8a8b832b16cad3d1b2c2d4d137d858911a13fd91b8fd35fcb1379606c
started_utc: 2026-11-29T08:45:36.213525Z
ended_utc: 2026-11-29T08:45:37.227434Z
exit_code: 0
stdout_bytes: 1076
stdout_lines: 15
stdout_sha256: 066c5c5551f03f712c5dd15b3ae1138ea71dd935b884511448a69a0658ad6176
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The process ran from the repository root. The captured stdout bytes are committed verbatim as [EXPECTED.txt](EXPECTED.txt). The PR workflow runs the changed verifier and compares its raw stdout with this file on x86_64 and aarch64. The public job links and architecture-specific output hashes are recorded on the result pull request linked from [issue #2149](https://github.com/mathorn1973/twist-j/issues/2149).
