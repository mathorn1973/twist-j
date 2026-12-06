# Finite Li index certificates on two architectures

Two independent clean Linux environments fetched the frozen public branch and checked the pinned commit and both file hashes before running. Both working trees were clean after execution.

```text
pin_commit: cf448eefe817b991da6b588b7a17efabd4590b67
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 336309d266c4fd1b21a4ab5b3b44561b9cb90219c2427fbff5ed656c81b4595d
verifier_sha256: bf8adf819dfefa1d4824d1471291bfc0dce0ca513d8d7b82218373b668bfb5dd
command: python3 probes/P-LAMBDA-LI-FINITE-CONDUCTOR-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:00:12Z
exit_code: 0
stdout_sha256: f769f20392e1fd507f367e42a096f4df142a0d2db06102c7b53552d2d3012cf0
stdout_bytes: 885
stdout_lines: 12
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T05:00:19Z and produced the same 885 bytes with empty stderr and exit 0. [Public pin readback](https://github.com/mathorn1973/twist-j/issues/2313#issuecomment-7451916447)
