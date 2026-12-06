# Independent isovector response runs

The [public pin and blob readback](https://github.com/mathorn1973/twist-j/issues/2283#issuecomment-7450809517) preceded both formal runs. Two independent clean public Linux clones verified the commit, both input hashes and clean status on entry and exit. Both ran the command from the repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The two stdout payloads were compared as complete byte strings before EXPECTED.txt was recorded.

    pin_commit: 5531de825a0fd67094bc73ccb8a1940501e34094
    prereg_sha256: 7d0895e7da0d014b2e627f6a62ccc9901c25438691290ba5b993a6e75c68f156
    prereg_bytes: 11450
    verifier_sha256: 02e79ca1ddf884fc4e37b1a3f72955b80587f681770f42b97c672b2e192fcb6d
    verifier_bytes: 6327
    command: python3 probes/P-NEUTRON-COTTINGHAM-LEPTON-1/verify.py
    platform: Debian GNU/Linux 12
    architecture: aarch64
    python: 3.11.2
    started_utc: 2026-12-06T03:34:59Z
    exit_code: 0
    stdout_bytes: 409
    stdout_lines: 6
    stdout_sha256: ce2b51c1ffca79b5cd085b5cc020ff507c8e2778ab769b87f766151fab032eee
    stderr_bytes: 0
    stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

The second run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3 began at 2026-12-06T03:34:55Z. It returned exit 0, identical 409-byte stdout and empty stderr with the same recorded hashes.
