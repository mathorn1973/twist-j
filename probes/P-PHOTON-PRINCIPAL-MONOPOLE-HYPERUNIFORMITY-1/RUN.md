# Independent Linux runs

Both fresh single-branch clones checked out the immutable pin, verified the two public digests, and reported a clean worktree before and after the command. The runs followed the [public readback](https://github.com/mathorn1973/twist-j/issues/2250#issuecomment-7449287132). Their common environment was `LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1`.

```text
pin_commit: 1545a204c5bdeaee2629ec52521863ef51e89c2c
prereg_sha256: 71155eab88af4ec543e00a90ac47512a80b933ed585e5497cea2f1345a3eb307
prereg_bytes: 12538
verifier_sha256: 3805a54736ced9a3a27420c6dddc6a5b817cad4325ea209a030f5813593333b7
verifier_bytes: 7321
command: python3 probes/P-PHOTON-PRINCIPAL-MONOPOLE-HYPERUNIFORMITY-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T01:35:13Z
exit_code: 0
stdout_bytes: 376
stdout_lines: 4
stdout_sha256: e867c273d7cf9ddb9f4ba52315c48c78b4746fddb86d23d1c8ead82a1009f07c
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T01:35:08Z. The independent run produced the same four lines and digests, exit zero and empty stderr. The exact stdout strings from the two runs were compared before storing `EXPECTED.txt`.
