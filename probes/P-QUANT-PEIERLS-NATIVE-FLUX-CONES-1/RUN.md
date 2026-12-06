# Independent magnetic fiber checks

Both Linux runners fetched the [published pin](https://github.com/mathorn1973/twist-j/issues/2275#issuecomment-7450280082), checked file digests and ran from the root of an independent clean detached checkout. Both trees remained clean.

```text
pin_commit: 08d2198ebe78973c0f2bca501edda2625a62ea52
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 1490c0ccd7054a5261becc0ebd90e51b8be716b6f469367e150ecb789397238b
prereg_bytes: 5978
verifier_sha256: 0db2031480b50008d623c7ad27ba265dee1c75a156129eea068ade86fdc8d954
verifier_bytes: 4570
command: python3 probes/P-QUANT-PEIERLS-NATIVE-FLUX-CONES-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:53:17Z
exit_code: 0
stdout_sha256: 3ae179e52c1bbefac00bfe005f6ec21475202e62f6a5de72da5b8e538c70a953
stdout_bytes: 317
stdout_lines: 3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

A second checkout on Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T02:53:23Z and gave byte-identical output, exit zero and empty stderr.
