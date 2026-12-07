# Formal Linux run

The [independent public-branch readback](https://github.com/mathorn1973/twist-j/issues/2189#issuecomment-7445138390) preceded both runs. Two clean Linux checkouts fetched the public pin, verified the two file digests, and executed the verifier from their repository roots. Both used `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no optimisation, and a 180-second timeout. Both checkouts remained clean.

```text
pin_commit: 52074d1e235afdd41e2a42146696d30ec704b7c8
prereg_sha256: 8a46f482a4a371c5316c2d6264fba9b3984810c050f863faa6352e272e1190b5
prereg_bytes: 12859
verifier_sha256: cc8e4a0f88d0c15eaf7fbc2092d8efeca0c22ca705e8ac909a85266953c53729
verifier_bytes: 7436
command: python3 probes/P-PHOTON-BORN-RIBBON-ODD-GAP-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T20:49:42Z
exit_code: 0
stdout_sha256: 4f573ee993c0b5c69cb80e868d9623d69c794f2da9000246f83b390caddd0153
stdout_bytes: 436
stdout_lines: 6
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

A second clean Linux run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, began at 2026-12-05T20:49:48Z. It exited zero with empty stderr and produced byte-identical stdout. `EXPECTED.txt` contains those exact 436 bytes. Hosted workflow receipts are independent of these two local reproductions.
