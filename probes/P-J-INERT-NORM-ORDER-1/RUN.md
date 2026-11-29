# P-J-INERT-NORM-ORDER-1 formal run

First formal execution, 2026-11-29. The public branch was read back at the
pin before execution. The preregistration and the verifier were checked by
SHA-256. The run started at the clean repository root.

```text
pin_commit: a1626d57421db2607935a65ab47f3167dca253bd
prereg_sha256: 8486063588767aa68ac9177b69d45da7a5198538535a992edbad5920050697cc
verifier_sha256: 2c8d2931c80e959492855a8c93d92c924db7eda79e4311b2dc88e930f14aef3f
command: python3 probes/P-J-INERT-NORM-ORDER-1/verify.py
platform: Ubuntu 22.04.5 LTS
architecture: x86_64
python: CPython 3.10.12
exit_code: 0
stdout_bytes: 686
stdout_lines: 12
stdout_sha256: 4230655cd416cc481dd68258005ce9e41ffbd999b7adeb4b6da4b5feb04b631d
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The verifier ran with `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`
and `PYTHONDONTWRITEBYTECODE=1`. Standard output was saved byte for byte
as `EXPECTED.txt`. The required pull-request jobs independently compare
their output with that file on x86_64 and aarch64.
