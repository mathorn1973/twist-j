# Independent native current-network runs

The exact [public preregistration readback](https://github.com/mathorn1973/twist-j/issues/2276#issuecomment-7450337047) preceded both runs. Two fresh public clones matched the pinned commit and both file digests, starting and ending with clean worktrees. Both used `LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1`.

```text
pin_commit: 866dc5532b1dbb888c3b20c7518140dd2cfaf33a
prereg_sha256: 0f9de152ff78de1a4d4b049fe92a9adad9094d2f823aa1f74cffd6db15fadb49
prereg_bytes: 15169
verifier_sha256: 16c3e3be5f274e57df1ebdd115908ce8e0c78514719e5160187f12bc5704133c
verifier_bytes: 9276
command: python3 probes/P-PHOTON-CURRENT-VALENCE-STRETCH-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:58:21Z
exit_code: 0
stdout_bytes: 455
stdout_lines: 5
stdout_sha256: 71357845848c64341245fcc10a3cda9e644c2ab1a4deda0441931f13adcf783b
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The x86_64 run on Ubuntu 24.04.1 LTS with Python 3.12.3 started at 2026-12-06T02:58:28Z. It gave the same 455 bytes and hash, with zero exit status and empty stderr. Both exact output texts were compared before `EXPECTED.txt` was recorded.
