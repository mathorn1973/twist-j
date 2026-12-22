# Formal Linux run

This known-result audit ran from the clean repository root after public readback of the preregistration and verifier. The process used the C locale, UTC, a zero Python hash seed and disabled bytecode writes. [Timestamped pre-execution pin](https://github.com/mathorn1973/twist-j/issues/2164#issuecomment-7260840373)

~~~text
pin_commit: 01cab5e0a767a84d339a36ee0c27ef569eaaada8
command: python3 probes/P-CONTACT-FIVE-OPTICAL-CYCLE-1/verify.py
verifier_sha256: cc4afe9db430a237afdfbcdb4ffc8b16038934f7c007772639b165bbf38c3da2
prereg_sha256: 5a5181623511d057bd522de97517b8c89896b33c17f9a0e6eeacb3d3b09087e2
started_utc: 2026-11-29T18:55:48.108016+00:00
ended_utc: 2026-11-29T18:55:48.240103+00:00
platform: Ubuntu 22.04.5 LTS
architecture: x86_64
python: 3.10.12
exit_code: 0
stdout_bytes: 635
stdout_lines: 8
stdout_sha256: 85da1651ca1749178dfaa67a1ea769ecb4bb0ec1b8e295e12f61b83132fc6466
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
~~~

The required hosted architecture jobs compare the exact verifier and the 635 stdout bytes against [the registered output](EXPECTED.txt).

The first formal run at the pin started at 2026-11-29T18:53:44.249224+00:00 and used the additional Python switch -B. Its output is byte-identical. The first hosted attempt stopped on the missing stdout line count in the run metadata. The run above uses the required literal command and disables bytecode writes through the environment.
