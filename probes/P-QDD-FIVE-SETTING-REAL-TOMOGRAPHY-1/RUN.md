# Formal Linux runs

The [public readback](https://github.com/mathorn1973/twist-j/issues/2187#issuecomment-7445029379) preceded the first formal run. Each Linux checkout independently fetched the named public branch, verified the immutable commit, confirmed a clean worktree and checked all three file hashes before invoking Python. Both worktrees remained clean. The fixed environment set LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1, with PYTHONOPTIMIZE unset and a 600-second timeout.

```text
pin_commit: ae8c92bdaed8b86e0ae0476de932141f6faefb37
prereg_sha256: fd787ecdc21b87e4bc7add6e315b071fb62da04e172df0f49fa21bc9cc2aeb8d
prereg_bytes: 6166
proof_sha256: 490091fe18a8c03934edc98de042368c17e9a0bafe65626726a591af8a63cf5c
proof_bytes: 8178
verifier_sha256: 80c0b575e7b49113b6f471d305a7a3d2e7afe283bff92a593f1fb09d33dc1606
verifier_bytes: 4811
command: python3 probes/P-QDD-FIVE-SETTING-REAL-TOMOGRAPHY-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-05T20:41:56Z
exit_code: 0
stdout_lines: 6
stdout_bytes: 346
stdout_sha256: c8fe7f3b75947f151f8d1e3e73abcedcae1f4d255d09def2fc184577f4691b7e
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The other run began on Debian GNU/Linux 12, aarch64, Python 3.11.2 at 2026-12-05T20:41:58Z. It produced exit code zero, empty stderr, and the same 346 stdout bytes and digest. The recorded EXPECTED.txt was extracted from these matching transcripts and its exact bytes and SHA-256 were verified.
