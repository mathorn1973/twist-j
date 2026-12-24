# Run record for conserved-charge dilution

pin_commit: fab6e9735f8bc0fa5d3d9edf560599f6afa5cba4
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 02b9d7a02eba453426a4df5b39ebcfea1cc54632e3a43d4f5c303fe7d8ed8d7f
verifier_sha256: bf087f39641e7b661bebe5a705cdee2ad3214c90ad03646a02024bf533e372d7
command: python3 probes/P-DE-CONSERVED-CHARGE-DILUTION-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
exit_code: 0
stdout_sha256: 3f1e36e0de12268b41a3d13cae7c84ba86c325fb93a1b3e2fc5319e9557331df
stdout_bytes: 367
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

The first reproduction began on 2026-12-05 at 22:37:35 UTC. A separate clean public checkout on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3 began at 22:37:37 UTC. Both verified the public preregistration and verifier digests before execution. Both returned the four identical lines in EXPECTED.txt, exit 0 and empty stderr.
