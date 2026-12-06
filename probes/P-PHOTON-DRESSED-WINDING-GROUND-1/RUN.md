# Formal Linux runs

Both clean Linux clones independently fetched the [public immutable source](https://github.com/mathorn1973/twist-j/issues/2265#issuecomment-7450052841). Each checked the commit, both file hashes, empty working state before and after, exact stdout and empty stderr. The verifier was invoked at repository root with LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1 and an 80-second timeout.

```text
pin_commit: 5d2d05e88c310672631ee4211e278591179b2032
prereg_sha256: 1c1cea196096d0df205c426753ada48097e5bca26817970b9681cb16e0e2cb4f
prereg_bytes: 8744
verifier_sha256: 91744144aefdb7fc2f67464a28f8ef3cae4aaf298f7c4344a79a50ce93decd01
verifier_bytes: 7598
command: python3 probes/P-PHOTON-DRESSED-WINDING-GROUND-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:35:50Z
exit_code: 0
stdout_bytes: 290
stdout_lines: 4
stdout_sha256: b59994b3e0317a1b7a264f4dab7dff5d924a36cc0cda1e5203685698009a698b
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 on Python 3.12.3 started at 2026-12-06T02:35:48Z and exited zero, with the same stdout and empty stderr hashes.
