# Formal native word reachability replay

Both independent Linux runners fetched the public pin into fresh clean clones after its [readback on the public issue](https://github.com/mathorn1973/twist-j/issues/2252#issuecomment-7449385639). Each verified both source file digests, executed from the repository root and checked that its worktree was still clean.

```text
pin_commit: 3137f8d379c00f0c5f9a313c30fae8ccda210d28
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: e04a2a34e7cb844ebeec6a1a3035a6c0e016573cf15894e942a9931e9652bec0
prereg_bytes: 9207
verifier_sha256: 78a4e0f0005e3c6f0f0723a8c2b59767f6943b09927c1a9a473d1ffcfcce6a06
verifier_bytes: 9582
command: python3 probes/P-CONTACT-THREE-WORD-REACHABILITY-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T01:42:50Z
exit_code: 0
stdout_sha256: 0613cd18197bb652266f5d018051b07d8ba0f649a058dd74a23bacbebcb7613a
stdout_bytes: 355
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T01:42:46Z. It produced the same 355 stdout bytes, exit zero and empty stderr.
