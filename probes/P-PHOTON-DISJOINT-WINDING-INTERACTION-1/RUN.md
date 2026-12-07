# Two independent native winding counts

Each Linux system fetched the [public pin](https://github.com/mathorn1973/twist-j/issues/2302#issuecomment-7451634729) into a fresh directory. The head and both content digests matched before the gate. Each detached checkout stayed clean.

```text
pin_commit: 735fe00537e519155a6c271c0520ba9aecaa9f39
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: c31380a950b96b94d58321f2a3f460bf988e74f55892410ceea90eca29351fbf
prereg_bytes: 11610
verifier_sha256: d2dd57b615b6c6a40629da61f073e4180cd0dc776df185e8c9f961e76c59ed94
verifier_bytes: 6332
command: python3 probes/P-PHOTON-DISJOINT-WINDING-INTERACTION-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:36:32Z
exit_code: 0
stdout_sha256: a67ad6dd0eb25415718859df186928cddb76e2ad5b76f7b0c0f021e93a20d6be
stdout_bytes: 401
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 using Python 3.12.3 started independently at 2026-12-06T04:36:28Z. Exit zero, empty stderr and byte-identical scientific output.
