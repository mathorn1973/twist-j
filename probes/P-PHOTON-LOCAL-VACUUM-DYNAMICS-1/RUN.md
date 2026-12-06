# Independent Linux runs

The [public readback](https://github.com/mathorn1973/twist-j/issues/2233#issuecomment-7448516297) preceded both runs. Two fresh, clean checkouts fetched the pinned public commit, checked out that exact object, reported the two file SHA-256 digests and executed the verifier from the checkout root with `LC_ALL=C` and `PYTHONHASHSEED=0`. Both matched the recorded public digests and produced byte-identical stdout with empty stderr.

```text
pin_commit: 421bb9146711f4d03fe627e0c1aad140ab4d2ea3
prereg_sha256: 67191d003e0293c415a8ce5bf6a3923565982f9a9c50e205fe1cdf09751be4f5
prereg_bytes: 10459
verifier_sha256: 8e001f755ae233904d7c02ad3a8900826c33eea44438a570c9366b4a4e06bf1f
verifier_bytes: 7556
command: python3 probes/P-PHOTON-LOCAL-VACUUM-DYNAMICS-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
exit_code: 0
stdout_sha256: bcb438f489315fbc0fdfd78d2f3ab6cd9fe8b57a99dd55e277eb44d3051aefed
stdout_bytes: 312
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The second run used Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3. It produced exit zero, zero stderr bytes and the same 312 stdout bytes and digest. `EXPECTED.txt` contains the first runner's bytes, directly compared with the second runner's bytes.
