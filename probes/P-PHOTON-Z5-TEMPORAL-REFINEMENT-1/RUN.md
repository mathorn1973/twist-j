# Formal Linux run

The [public preregistration readback](https://github.com/mathorn1973/twist-j/issues/2185#issuecomment-7444870210) preceded both runs. Two clean Linux checkouts fetched the public pin and verified the two file digests before invocation. Both fixed LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1 and disabled optimization, with a 600-second timeout.

```text
pin_commit: 38bed3c01dc7bacd9b5095d4e5d2ce7fc9f27238
prereg_sha256: cf9fd6ac6585fbabb7850c8935cfd48c128d31003a9b697a5f8218e97139ffac
prereg_bytes: 15479
verifier_sha256: 7b17d50d1495e62487f66940e06db845e2ec5e4e08b8880afb322e56a14d2b54
verifier_bytes: 11233
command: python3 probes/P-PHOTON-Z5-TEMPORAL-REFINEMENT-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T20:30:17Z
exit_code: 0
stdout_sha256: 2651a882d8d3ebe4eb905702535d7761a6eca470343d82e2419b9b219c057290
stdout_bytes: 666
stdout_lines: 14
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

A second clean Linux run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, began at 2026-12-05T20:30:21Z. It exited zero with empty stderr and produced byte-identical stdout. Both checkouts remained clean. Hosted workflow receipts are independent of these two local reproductions.
