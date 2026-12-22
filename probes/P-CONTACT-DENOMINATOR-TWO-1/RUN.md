# Formal Linux run

The public contents API returned the frozen input bytes and their digests were published before the first formal execution at this pin. This is a known-result audit. [Timestamped input receipt](https://github.com/mathorn1973/twist-j/issues/2153#issuecomment-7258640187)

```text
pin_commit: b4fea02c3471002190813e43877821ad3ba5bc63
command: python3 probes/P-CONTACT-DENOMINATOR-TWO-1/verify.py
platform: Ubuntu 22.04.5 LTS
architecture: x86_64
python: 3.10.12
verifier_sha256: c12b1fe5fe0da8f1de48c2a6a3bf8d05d59d1f27ea29f4d99c587dd53f19c782
started_utc: 2026-11-29T16:17:54.258330+00:00
ended_utc: 2026-11-29T16:17:56.747783+00:00
exit_code: 0
stdout_bytes: 1760
stdout_lines: 15
stdout_sha256: a2a633cdd86607aa121124c1d4ce1b9e1fd18f6bc97b814bae4b99e6559c10cf
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The command ran from the clean repository root with the C locale, UTC, hash seed zero and disabled bytecode writes. The hosted pull-request jobs compare the verifier output with the exact bytes in [EXPECTED.txt](EXPECTED.txt) on Linux x86_64 and aarch64. Their readbacks are linked from [the public reservation](https://github.com/mathorn1973/twist-j/issues/2153).

The separate pinned breaker also ran on the recorded local architecture with `python3 -B probes/P-CONTACT-DENOMINATOR-TWO-1/break_c_contact_denominator_two_n.py`. Its 21 lines and 1,824 bytes had SHA-256 `b3f145b929a29dd9ed96aa699ec49a27e9e8c9387b0728ffa0a951484fe59f17`, with exit code zero and empty stderr. Both streams matched their respective original frozen records byte for byte.

The first formal execution at the pin used the same command with the additional Python `-B` switch at 2026-11-29T16:08:53.647062+00:00. It produced exactly the same stdout with empty stderr. The initial hosted attempt stopped on the spelling of the command field. The invocation recorded above repeated the pinned verifier with the repository's required literal command and the same bytecode environment.
