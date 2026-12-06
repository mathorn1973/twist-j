# Deterministic Linux runs

The published candidate was fetched and read back before the first formal execution. Each independent Linux clone verified its exact commit, both scientific digests and a clean worktree before execution. Both remained clean afterward.

```text
pin_commit: 320293001b7fce069ff478fb60ef6b18ea2b99a3
prereg_sha256: 6bb1e0f8869f79a875fc26b9eea6168abd25c86b16382a7063cda8b0c3ce817f
prereg_bytes: 8932
verifier_sha256: 7c20a3cf0f68496371cc090815019607ce56faa0e13f98d5d2cfa6bec4d64175
verifier_bytes: 6372
command: python3 probes/P-PHOTON-MIDANGLE-AND-OFFSET-CURRENT-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:46:12Z
exit_code: 0
stdout_sha256: d00d0c8c848a02c475bccec73f6989ae4fe0735792381278ced9478cbbd08f4d
stdout_bytes: 423
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

An independent Ubuntu 24.04.1 LTS x86_64 clone with Python 3.12.3 started at 2026-12-06T02:46:14Z. The command produced the identical five-line byte sequence and digest, with zero exit and empty stderr. Both environments fixed LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1 and left PYTHONOPTIMIZE unset. The 600-second timeout did not fire.
