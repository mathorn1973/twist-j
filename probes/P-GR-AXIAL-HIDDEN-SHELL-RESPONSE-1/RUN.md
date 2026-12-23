# Formal Linux runs

Both fresh checkouts independently fetched the public branch after readback of the [public issue pin](https://github.com/mathorn1973/twist-j/issues/2204#issuecomment-7446912624), branch reference and both public blobs. Each runner detached the exact commit, verified the two file digests, and verified a clean checkout before and after executing the accepted verifier from the repository root.

```text
pin_commit: cfb84f5dfb44013c8b81c02454290c676586d2b5
prereg_sha256: 43672c9000b63c6105e9e349aa58f1583e425afbcadc21e80cfce6abe51078d7
prereg_bytes: 11626
verifier_sha256: 5bc2745ee52b5df82719f226a341a22c0fc5393fed812bb2df01607b37c49428
verifier_bytes: 5788
command: python3 probes/P-GR-AXIAL-HIDDEN-SHELL-RESPONSE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T22:36:36Z
exit_code: 0
stdout_sha256: 50b0580d0e8bdccdeeb703b5275263f489ffaf3982217d55a37a8420a8c3e281
stdout_bytes: 337
stdout_lines: 6
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The other run used Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, starting at 2026-12-05T22:36:41Z. Both runs used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, unset PYTHONOPTIMIZE and a 180-second ceiling. The x86_64 run returned exit zero with byte-identical stdout and empty stderr. EXPECTED.txt stores these 337 bytes.
