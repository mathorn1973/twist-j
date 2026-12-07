# Two Linux reproductions

Each runner cloned a new sparse checkout of the public pin, checked both input hashes, verified a clean tree before and after the execution, and captured the two output streams outside the checkout.

```text
pin_commit: 0f3694f9ce945139c66bd602b947e1b3dd3df03d
prereg_sha256: 6ef756862cd7cd33a645784e8cba79df6188f663e4482f84b2eccc9dc056832d
prereg_bytes: 13431
verifier_sha256: 2de26fabd5396f6ca5766b86d494ae69dd43c6719c0d45b0745f28bc75e46482
verifier_bytes: 8093
command: python3 probes/P-PHOTON-CONDITIONED-CUBE-CURRENT-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:53:31Z
exit_code: 0
stdout_sha256: 3c1147d707cebdeb80ae2671d4377e4c013d3e15338f719bb897fa79dde40f2e
stdout_bytes: 429
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The separate Ubuntu 24.04.1 LTS x86_64 run used Python 3.12.3, started at 2026-12-06T04:53:29Z, returned zero and produced the same stdout bytes and empty stderr. Both used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1 with PYTHONOPTIMIZE unset and a 600-second timeout.
