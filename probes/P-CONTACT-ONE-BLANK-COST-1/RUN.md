# Two-architecture execution record

The three pinned input blobs were fetched from the public repository and compared byte for byte with the proposed inputs before either formal execution. Both independent runs cloned the public branch into a new directory, verified the pin and the three SHA-256 hashes and checked clean status before and after execution. Both ran from the repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. Their complete scientific stdout strings matched. [Public readback](https://github.com/mathorn1973/twist-j/issues/2300#issuecomment-7451598983)

```text
pin_commit: 6893d88d5cc434abf7b329c3f2ffcce142363584
prereg_sha256: f308bd1c640033b5eb41ab9bd95d96fe7e9f9bd7908bf23cc556aca2a940600e
prereg_bytes: 9574
verifier_sha256: aad6f9eb6a5c153e2243d0d218b77602c6b4dd5885fdcea6b43f1bb7197d12bf
verifier_bytes: 6601
schedule_sha256: d4a05ba80fb492d151049003cd5bec570d8350767ad32d79ddca19035483023f
schedule_bytes: 2646
command: python3 probes/P-CONTACT-ONE-BLANK-COST-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:33:20Z
exit_code: 0
stdout_bytes: 424
stdout_lines: 6
stdout_sha256: 3f6a8ba1e0eb2e722dcebeeea6952064a4ce95deb04b0a639737ca1db0b6b3c4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The second run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3 began at 2026-12-06T04:33:26Z. It returned exit zero, the identical 424-byte payload and empty stderr.
