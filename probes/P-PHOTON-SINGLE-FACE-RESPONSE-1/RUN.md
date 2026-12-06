# Independent Linux reproductions

Two clean Linux clones verified the public commit and both file hashes before invoking the four gates. Both used a 90-second timeout and LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. Both checked the checkout was clean on completion. [Public pin](https://github.com/mathorn1973/twist-j/issues/2301#issuecomment-7451645429)

```text
pin_commit: 67f257c74f36841231e0f1a14e2fab3faab31052
prereg_sha256: 7439ef3194babf348a2f99989fb4aae2ad718f6257ff776d2533f80f1a6d427f
prereg_bytes: 10303
verifier_sha256: 62803ee8d032e4457f4c3fb1a821acca74a7eb18e77aaee5768b418ff1724c7e
verifier_bytes: 12488
command: python3 probes/P-PHOTON-SINGLE-FACE-RESPONSE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:37:11Z
exit_code: 0
stdout_bytes: 646
stdout_lines: 6
stdout_sha256: ea28ed4f6bb60072fd7502848329c7b4f411887bcb497c679facd19f134b2b97
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS on x86_64 with Python 3.12.3 started at 2026-12-06T04:37:08Z, exited zero and reproduced the same 646-byte stdout and empty stderr.
