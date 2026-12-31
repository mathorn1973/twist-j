# First completed run of P-H3-ADAPTIVE-TREE-1

The pin was pushed and read back from the public probe branch before this run.
The run used a clean checkout of the pin commit, which held only PREREG.md and
verify.py in the probe directory. The tree stayed clean. It ran from the
repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONDONTWRITEBYTECODE=1 and
PYTHONHASHSEED=0. It was the first execution of the gates of `verify.py`.

```text
pin_commit: d550ba07f2279edda056e7a95165bb4694fa4b19
pin_tree: cec7bbc68642ee6c3d3e90e17d1a3dd9f02aec7e
prereg_sha256: 55550b45089e95df4863c84f27f4f7a078f92b86127cfc900a4ae734cfb946c4
verifier_sha256: d1eb45fd4b78099733a9fc4a3705c0c1a3cdfabbe0e226fddffc2af69b111c34
command: python3 probes/P-H3-ADAPTIVE-TREE-1/verify.py
```

```text
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: 3.12.3
start_utc: 2026-12-31T11:11:36Z
finish_utc: 2026-12-31T11:11:53Z
exit_code: 0
stdout_sha256: 402af49e084445c1355002644566ca94e1d6809c5c259ed8acf554b7be1328f4
stdout_bytes: 1037
stdout_lines: 20
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The required GitHub runs on x86_64 and aarch64 are pending.
