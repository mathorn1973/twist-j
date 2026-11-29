# Formal Linux run

The public contents API returned the frozen input bytes and their digests were published before the first formal execution at this pin. This is a known-result audit. [Timestamped input receipt](https://github.com/mathorn1973/twist-j/issues/2154#issuecomment-7258646503)

```text
pin_commit: 1f24dba780538b3a81a377f5b9058627dc88278b
command: python3 probes/P-CONTACT-FIVE-LEADING-DIRECTION-1/verify.py
platform: Ubuntu 22.04.5 LTS
architecture: x86_64
python: 3.10.12
verifier_sha256: b96cabb741ceb33b44fd188369b5e0f4ed090446d1c15399ef2ba20693700e56
started_utc: 2026-11-29T16:18:30.033177+00:00
ended_utc: 2026-11-29T16:18:32.238743+00:00
exit_code: 0
stdout_bytes: 685
stdout_lines: 6
stdout_sha256: 31d0d4ab863ee9f978d299dddbbe218bee65ed7d5fb2e99e6f58cc9a39a26d4c
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The command ran from the clean repository root with the C locale, UTC, hash seed zero and disabled bytecode writes. The hosted pull-request jobs compare the verifier output with the exact bytes in [EXPECTED.txt](EXPECTED.txt) on Linux x86_64 and aarch64. Their readbacks are linked from [the public reservation](https://github.com/mathorn1973/twist-j/issues/2154).

The first formal execution at the pin used the same command with the additional Python `-B` switch at 2026-11-29T16:08:53.588163+00:00. It produced exactly the same stdout with empty stderr. The initial hosted attempt stopped on the spelling of the command field. The invocation recorded above repeated the pinned verifier with the repository's required literal command and the same bytecode environment.
