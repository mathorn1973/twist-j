# Independent Linux runs

Two fresh public clones verified the pin, file digests and a clean worktree before execution and after it. The [public readback](https://github.com/mathorn1973/twist-j/issues/2261#issuecomment-7449668654) preceded both runs. Their common environment was `LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1`.

```text
pin_commit: 251341c4d627b32f1e15de406c4c84899c0f2b2f
prereg_sha256: 651efdc11d99f0111c7754ec0064153c370ccd15ddd77f24ca1f4ae1051ed63e
prereg_bytes: 12986
verifier_sha256: 6da4c12796b22ab00e2ffc053b6f27577370f0d140a90da0d6991bc55e193a92
verifier_bytes: 5797
command: python3 probes/P-PHOTON-SCREENING-GAP-POLARITY-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:05:15Z
exit_code: 0
stdout_bytes: 398
stdout_lines: 4
stdout_sha256: c78f94a5e661333823c9b9897cdbd87f69734f78218cd17c2c9986b8409a6b16
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The x86_64 Ubuntu 24.04.1 LTS run used Python 3.12.3 and started at 2026-12-06T02:05:08Z. It yielded the same four lines, exit zero and empty stderr. Both exact stdout strings were compared before `EXPECTED.txt` was stored.
