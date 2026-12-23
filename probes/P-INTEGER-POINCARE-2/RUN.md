# Accepted local execution

pin_commit: b6e03b3a66ab60e57a75f9f80794f87d30a89e26
verifier_sha256: d97f956079cfb47bfa787457a975e1bb90b864eafc573694c843a24efc13af0e
command: python3 probes/P-INTEGER-POINCARE-2/verify.py
platform: Linux
architecture: x86_64
python: 3.12.16
exit_code: 0
stdout_sha256: b25e59c298d155d50985474e75ee02397e117f5e358ea60effa4b735726f335f
stdout_bytes: 15291
stdout_lines: 2
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0

The immutable source pin was committed, pushed and read back before the
clean-checkout run. The deterministic environment is the one prescribed
by the repository runner. This record supplies one x86_64 leg only.

Public two-architecture reproduction is established by the unchanged
required workflow at the pull-request head, not by this local record.
