# Accepted local execution

pin_commit: 1122e2da23cbd57405ab010927f8043aa86042a0
verifier_sha256: 4ee7fbb409fadc87bb9d8aee1690f46e9a0bdccb2f33dda89494920a4aa9c915
command: python3 probes/P-H3-ONE-SEED-MEETING-1/verify.py
platform: Linux
architecture: x86_64
python: 3.12.3
exit_code: 0
stdout_sha256: 8474efe6f92cf4bc5b27996a5dfc094a0a85871bcc69fbd2ce2fb1fa3e71286f
stdout_bytes: 3150
stdout_lines: 29
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0

The pushed pin had one parent, Public Canon v120 at
`a760a5a1e9c886d65e831937baeff71cc4c5264f`. Both sources were
read back and compared before execution. The SHA-256 of `PREREG.md`
is `21960014bb97d0e79eb9711c1fe4c607336aca9af236f1cf9d8895baebe1bbe8`.

This first execution used a clean detached checkout of the exact public
pin at the repository root, with the probe present via sparse checkout.
Both input hashes were checked there again. The environment used TZ=UTC,
LC_ALL=C, LANG=C, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1.
The captured stdout became `EXPECTED.txt` without transcription.
See `RESULT.md` for the separate portability check.
