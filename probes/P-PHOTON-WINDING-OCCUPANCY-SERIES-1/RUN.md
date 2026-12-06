# Independent winding enumerations

After the [public pin readback](https://github.com/mathorn1973/twist-j/issues/2289#issuecomment-7450881540), each runner fetched this candidate into a separate empty directory, matched the commit and both file digests and executed the fixed verifier from a clean detached checkout.

```text
pin_commit: 03e10d017624181929e0fee0803519bc1278810e
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 23309041eb79ddb5ecc9becffa10a596782273056ce6ffa0d4e83421eea5f160
prereg_bytes: 9461
verifier_sha256: b697e5370bfab28b459fda76d32ad58ac32c02e12bca9634bd0364b251780a90
verifier_bytes: 6020
command: python3 probes/P-PHOTON-WINDING-OCCUPANCY-SERIES-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T03:40:36Z
exit_code: 0
stdout_sha256: 65de06dd5d227a3ee371bcad484a0dd174eca8d05d88dd0b3e5676ff2258327a
stdout_bytes: 415
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS on x86_64, Python 3.12.3, started at 2026-12-06T03:40:31Z. Exit zero, empty stderr, and byte-identical stdout. Both detached worktrees remained clean after the check.
