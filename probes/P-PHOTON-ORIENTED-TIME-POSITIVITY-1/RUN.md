# Independent Linux reproductions

Both clean Linux checkouts compared the Git commit and both tracked file hashes to the public pin before their first gate execution. Each used a 90-second timeout with LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1, and remained clean afterwards. [Public preregistration](https://github.com/mathorn1973/twist-j/issues/2310#issuecomment-7451859421)

```text
pin_commit: 59d9f7eef162965af79f1b4b92eb27ed66675d00
prereg_sha256: 297d77e87baf4fd625ffb76b689b1853e311e2d8a894776a6dab7bb7ea257601
prereg_bytes: 10981
verifier_sha256: 964d254e56c17d31919d8dd2e6782aa5cdbd29771125099fb45fa1f6e6617e6b
verifier_bytes: 9475
command: python3 probes/P-PHOTON-ORIENTED-TIME-POSITIVITY-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:55:17Z
exit_code: 0
stdout_bytes: 263
stdout_lines: 4
stdout_sha256: 35c4eced530e76bbff1c92a0d45b01721e9a2d553a25ad92d3fbc81974b0ed13
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS on x86_64, Python 3.12.3, started at 2026-12-06T04:55:15Z and completed with exit zero, identical stdout and empty stderr.
