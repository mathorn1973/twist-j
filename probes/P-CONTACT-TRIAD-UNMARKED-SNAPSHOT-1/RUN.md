# Two independent public-checkout reproductions

pin_commit: ad0c2f95a843f334a821d88c84e994999f1c81be
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: bd400b5a44f944951c999b9e41ce9cd61d2f6789f1741111dab45349f6ad6b7d
verifier_sha256: 49f636866b5de438b4f25f81b37e8b39693208d426cf2809cda142eeaa659f10
command: python3 probes/P-CONTACT-TRIAD-UNMARKED-SNAPSHOT-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
exit_code: 0
stdout_sha256: 1c4e6a66020cd5f3f400e767d694595886092b602f09b085ba450516ae202bf2
stdout_bytes: 303
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

The first reproduction began 2026-12-05 at 23:55:58 UTC. The separate x86_64 reproduction began at 23:56:04 UTC on Ubuntu 24.04.1 LTS with Python 3.12.3. Each verified a clean checkout of the exact public pin and both file digests. Both returned exit zero with the four identical lines in EXPECTED.txt and empty stderr.
