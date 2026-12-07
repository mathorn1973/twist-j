# Independent Linux reproductions

Before running the four gates both clean Linux checkouts verified the public preregistration commit and the two file hashes. Both used a 90-second timeout and LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. Both confirmed a clean checkout after execution. [Public pin](https://github.com/mathorn1973/twist-j/issues/2315#issuecomment-7452030192)

```text
pin_commit: e01dfea74f356faf236d7a7f69803bd33c1a9e49
prereg_sha256: c50171d9173848551f88e47e5c137d5c049e4ddcdfb2fc46d8f4735327ee796c
prereg_bytes: 9694
verifier_sha256: 4861b22768d1ff0810ef1d0fe03aa4350bb17bada6a424ac07ca78d050700535
verifier_bytes: 6902
command: python3 probes/P-PHOTON-LOCAL-ACTION-INVERSE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:07:53Z
exit_code: 0
stdout_bytes: 296
stdout_lines: 4
stdout_sha256: cbb48095071fc06175144b807c33e9d813a6b629ea446ef6fee0702bbbaa88f3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS on x86_64 with Python 3.12.3 started at 2026-12-06T05:07:51Z and independently gave the same 296-byte stdout, empty stderr and exit zero.
