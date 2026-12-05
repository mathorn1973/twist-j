# Two independent public-checkout reproductions

pin_commit: 18d04d58aec5571e5f9fa5986c97db609785eae0
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 3bbad33dac13ab7c11b3ac08b5f01917e47ff27630ccce8a0d52c42f6efbbf3b
verifier_sha256: 2028d141a97fa57cca828c91815a990ae8431ba2b9c218bf94df8ba9face3fa9
command: python3 probes/P-CONTACT-TRIAD-PHASE-RECORD-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
exit_code: 0
stdout_sha256: 51f40daeadccaf4a46e232877db286bc013e53d194b831d4c87a0d639eba70df
stdout_bytes: 300
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

This run began at 23:39:08 UTC on 2026-12-05. A separate clean checkout on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3 began at 23:39:06 UTC. Both verified the public branch pin and the two public file digests before execution. Both produced the four identical lines in EXPECTED.txt, exit zero and empty stderr.
