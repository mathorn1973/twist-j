# Formal run of the contact group probe

The first formal run used a clean Linux checkout of the public pin. At 2026-11-29 11:09:54 UTC the GitHub contents API had returned the same bytes for the preregistration and verifier, and the issue carried their hashes. The verifier started at 11:11:14 UTC. [Timestamped pre-run receipt](https://github.com/mathorn1973/twist-j/issues/2151#issuecomment-7254923173)

```text
pin_commit: 6966204ba79d58f1104db4a459d14685329fc9fe
command: python3 probes/P-CONTACT-FOUR-SLOT-AND-GUARDED-PATH-1/verify.py
platform: Ubuntu 22.04.5 LTS
architecture: x86_64
python: 3.10.12
verifier_sha256: 930a336f8946678f89a4e714b3a2d829a975a0422473549a870410c7d34ef4d0
started_utc: 2026-11-29T11:11:14.055173Z
ended_utc: 2026-11-29T11:11:14.525113Z
exit_code: 0
stdout_bytes: 841
stdout_lines: 13
stdout_sha256: f7be00cfecad29f1d5e3c4110c899a032b25eef2b1ec016cc9b51e5d281ccd84
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The command ran from the repository root. [EXPECTED.txt](EXPECTED.txt) contains its unmodified stdout. The pull-request jobs replay these bytes with CPython 3.12 on Linux x86_64 and aarch64. Their job links and observed digests are recorded on the pull request linked from [reservation #2151](https://github.com/mathorn1973/twist-j/issues/2151).
