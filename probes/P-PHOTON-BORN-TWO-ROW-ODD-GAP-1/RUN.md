# Formal Linux runs

The [public pin record](https://github.com/mathorn1973/twist-j/issues/2191#issuecomment-7445282838) preceded both runs. Two fresh Linux checkouts fetched the named public branch, checked out the exact pin, confirmed clean state and validated both file digests. Both executed the command from the repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, no Python optimization and a 180-second timeout. Their worktrees remained clean.

```text
pin_commit: 845e1ab537624f3ba36d83ee42fdd9a065d67591
prereg_sha256: 284300cd1c29987d0741a094740fd8371a896134b7677495bd86d2849d472053
prereg_bytes: 12733
verifier_sha256: feb0aa1dfcf5e7f035ebb7cfbf27f5f27d7d6f87b65d23e7e830cae55ee77a08
verifier_bytes: 8520
command: python3 probes/P-PHOTON-BORN-TWO-ROW-ODD-GAP-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T21:00:37Z
exit_code: 0
stdout_sha256: 408e2e5e4b4ba75de40755402dcfcda929427849bfcae7d22871e6556a44d3fe
stdout_bytes: 354
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The second run used Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, starting at 2026-12-05T21:00:44Z. It produced exit zero, zero stderr bytes and the same exact 354 stdout bytes and SHA-256. EXPECTED.txt stores these bytes. Hosted pull-request checks are separate from these two verified runs.
