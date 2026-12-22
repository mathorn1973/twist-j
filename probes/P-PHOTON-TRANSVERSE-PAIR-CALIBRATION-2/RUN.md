# Formal Linux run

The [new public-branch readback](https://github.com/mathorn1973/twist-j/issues/2201#issuecomment-7445867964) preceded both runs. Two clean Linux checkouts independently fetched the pinned public branch and verified both file hashes before invoking the checker at the repository root. Both used `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no optimisation and a 180-second timeout. Each checkout remained clean after its run.

```text
pin_commit: ff0843c534d4282959ed3d31dd8da321067b921d
prereg_sha256: 7bc40be4e88c102e0eb1fd815545cfa356e229363101edd7daa8fe8ca8a84baa
prereg_bytes: 10855
verifier_sha256: e4c21b8aba4d406b1dc38aa2e1d25184ba3d2b5bab977f48c21252e2fc564031
verifier_bytes: 9281
command: python3 probes/P-PHOTON-TRANSVERSE-PAIR-CALIBRATION-2/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T21:39:19Z
exit_code: 0
stdout_sha256: c32c0375353ec9661c25a5156023c7a510a42a7977e2e34b84556a6a4b114757
stdout_bytes: 466
stdout_lines: 6
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

A second Linux run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, began at 2026-12-05T21:39:24Z. It exited zero with empty stderr and byte-identical scientific output. `EXPECTED.txt` contains the exact 466 bytes.
