# Independent formal Linux runs

The [immutable public readback](https://github.com/mathorn1973/twist-j/issues/2239#issuecomment-7448711543) preceded both runs. Two clean Linux checkouts independently fetched the public pin and reported its exact preregistration and verifier digests. Both remained clean after running with `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0` and `PYTHONDONTWRITEBYTECODE=1`.

```text
pin_commit: 6a1a68958bd374c4fdaf820644cbf80daecf26d2
prereg_sha256: fec29e097fcc1b3e0d0e8d1004492bea0789681c03c80b3d8487ef999b408bce
prereg_bytes: 12827
verifier_sha256: de6495bf6bc249b67b6042a2ca03618bee4df4288caa2f38aa82190f67213723
verifier_bytes: 5373
command: python3 probes/P-PHOTON-VACUUM-MOMENTUM-DENSITY-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T00:52:03Z
exit_code: 0
stdout_bytes: 315
stdout_lines: 4
stdout_sha256: 104e39619f80301eb36a7a96b67723b1d078c5b01afae782706ec963159127fa
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent Ubuntu 24.04.1 LTS x86_64 run started at 2026-12-06T00:52:09Z under Python 3.12.3. It gave exit zero, zero stderr bytes and the same four lines, 315 stdout bytes and SHA-256. `EXPECTED.txt` was taken from the first Linux output and compared directly with the second.
