# Independent conformal geometry checks

Both runners fetched the public pin into separate clean clones after the [field and digest readback](https://github.com/mathorn1973/twist-j/issues/2271#issuecomment-7450181732). They checked both digests, ran the verifier from the repository root and checked the clean tree again.

```text
pin_commit: afc50f1fd03e8af4e6064f0d0f2707513dc8beb8
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 9ce27ea758573d71cb22ca00a136a78be72118b8fc8ff7eb18183151a6309ae6
prereg_bytes: 7748
verifier_sha256: 6da827311fd77202f716a07372dbf468305048312c323afa4ef29573ae48fa21
verifier_bytes: 5797
command: python3 probes/P-QNM-CONFORMAL-HORIZON-ENERGY-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:45:42Z
exit_code: 0
stdout_sha256: 59ce974f0bf8cdbf292fbdb84b87d4759e70f9f4197b1b2b5a862fbe63c553cf
stdout_bytes: 328
stdout_lines: 3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent Ubuntu 24.04.1 LTS x86_64 run with Python 3.12.3 started at 2026-12-06T02:45:38Z and produced the identical three lines, exit zero and empty stderr.
