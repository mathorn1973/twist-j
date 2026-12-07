# Formal Linux run

The [public-branch readback](https://github.com/mathorn1973/twist-j/issues/2195#issuecomment-7445499486) preceded both runs. Two clean Linux checkouts fetched the public pin and verified the two file digests before invoking the checker from their repository roots. Both used `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no optimisation, and a 180-second timeout. Both checkouts remained clean.

```text
pin_commit: 1ccab2a4947bc72fab8044d8d514864cb5b3a9e9
prereg_sha256: 07c9644b44992a267d09b80683ced5901461c0676ba4eedf42ca16ff784e0905
prereg_bytes: 13736
verifier_sha256: 697d9d227e553ee84a8151aba10513c104375c5347cd9cdacf87f411b01cee3c
verifier_bytes: 8994
command: python3 probes/P-PHOTON-PLANAR-CURRENT-COST-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T21:16:16Z
exit_code: 0
stdout_sha256: 65c13178793f3a15fef3f618d6fbe23f48d009c2821dfbb3d894c21842837153
stdout_bytes: 630
stdout_lines: 11
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

A second clean Linux run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, began at 2026-12-05T21:16:21Z. It exited zero with empty stderr and produced byte-identical stdout. `EXPECTED.txt` contains the exact 630 bytes. Hosted workflow receipts are independent of these two local reproductions.
