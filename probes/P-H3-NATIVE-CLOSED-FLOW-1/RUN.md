# Accepted local execution

pin_commit: 89c0b863611c4baa62494e61335c8af94bad3479
verifier_sha256: db244b7e4f6fe64d6862460bdaab23481a1821a5413b3e7ef0c0a287551050b9
command: python3 probes/P-H3-NATIVE-CLOSED-FLOW-1/verify.py
platform: Linux
architecture: x86_64
python: 3.12.16
exit_code: 0
stdout_sha256: 412ceab3268325b9054f89792cb19c4a006f3910c3d9c17feb7fcef511a3a208
stdout_bytes: 107896
stdout_lines: 2
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0

The immutable source pin was committed, pushed and publicly read back before
the first clean-checkout run. The deterministic environment is the one
prescribed by the repository runner. This record supplies one x86_64 leg.

Public two-architecture reproduction is established by the unchanged
required workflow at the pull-request head, not by this local record.
