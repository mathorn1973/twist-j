# Formal Linux run

The [public pin readback](https://github.com/mathorn1973/twist-j/issues/2211#issuecomment-7447124716) preceded both runs. Two clean Linux checkouts independently retrieved that pin, verified the two file digests, and ran the accepted verifier from the repository root. Both used `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no optimisation, and a 180-second timeout. Their worktrees remained clean.

```text
pin_commit: 0522fbb03e18d77608675561db209f91225f56b3
prereg_sha256: 5b4e505ae1c2c6da20a3663a4b8749a36c66e943fb700392178e678d81567728
prereg_bytes: 12887
verifier_sha256: f91c527bd3e21d438a6d484230f0a38c911c1bce03511de209817a76531d1d71
verifier_bytes: 9287
command: python3 probes/P-PHOTON-APERTURE-COVARIANCE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T22:52:38Z
exit_code: 0
stdout_bytes: 326
stdout_lines: 4
stdout_sha256: 2a33fc1786c5e9b4791420b8ddf9065d60023646b9920230a3e26d0ad09917e2
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

A second Linux run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, began at 2026-12-05T22:52:44Z. It exited zero with empty stderr and byte-identical scientific output. `EXPECTED.txt` contains the exact 326 bytes.
