# Formal Linux run

The [public-branch readback](https://github.com/mathorn1973/twist-j/issues/2193#issuecomment-7445365898) preceded both runs. Two clean Linux checkouts fetched the public pin and verified the two file digests before invoking the checker from their repository roots. Both used `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no optimisation, and a 180-second timeout. Both checkouts remained clean.

```text
pin_commit: aabbcae9d86ec99d8474be598fba86bd676eb791
prereg_sha256: dfcbb46c0fb2471a4327339498e0a6afe044a2cc4a8abfe79d5a4d7f22941ba7
prereg_bytes: 10816
verifier_sha256: bf07039257ce430603758fef987c307e77a1529ab73a5e6b602a0caed853101a
verifier_bytes: 7711
command: python3 probes/P-PHOTON-ELEMENTARY-CURRENT-MINIMUM-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T21:06:31Z
exit_code: 0
stdout_sha256: 7a4545f59598b4d1139ee3289efe58a2279aa3c7cb1e657181971b5c8303713b
stdout_bytes: 519
stdout_lines: 6
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

A second clean Linux run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, began at 2026-12-05T21:06:37Z. It exited zero with empty stderr and produced byte-identical stdout. `EXPECTED.txt` contains the exact 519 bytes. Hosted workflow receipts are independent of these two local reproductions.
