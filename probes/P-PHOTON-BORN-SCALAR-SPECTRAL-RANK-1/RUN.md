# Independent Linux reproductions

Both workers read the published pin from clean independent Git checkouts, hash-checked both frozen files before execution, ran with a 90-second timeout and confirmed a clean tree after execution. The environment contained LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. [Prospective public pin](https://github.com/mathorn1973/twist-j/issues/2322#issuecomment-7452389117)

```text
pin_commit: 96cd207a2783637d0ad2b10887fc368afae8e0e0
prereg_sha256: 6bd3c4c9371cefa3cec95c32e8b2f81528868fa111a944a112ba46ae8c9eb541
prereg_bytes: 11486
verifier_sha256: eacaf059b0b4ae960e64f19adff24fcd2a3ef9493cf9ebbc4440d1ad10b5a044
verifier_bytes: 7201
command: python3 probes/P-PHOTON-BORN-SCALAR-SPECTRAL-RANK-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:35:06Z
exit_code: 0
stdout_bytes: 381
stdout_lines: 4
stdout_sha256: 8f2d3617b9f4821944e2e014a87bfcdb528b2db441f79112c2b4702d98069bcb
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent x86_64 run on Ubuntu 24.04.1 LTS with Python 3.12.3 began at 2026-12-06T05:35:04Z. Its four stdout lines and all 381 bytes matched the aarch64 run. It also exited zero with empty stderr.
