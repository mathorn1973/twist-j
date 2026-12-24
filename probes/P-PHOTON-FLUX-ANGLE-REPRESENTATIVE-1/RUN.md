# Two disjoint Linux runs

Each runner created a new clean sparse checkout of the public pin, compared both file hashes, captured exact stdout and stderr outside the checkout and rechecked worktree cleanliness.

```text
pin_commit: 692712bb437349a8ba44a26ac3b0e12da677d45d
prereg_sha256: 3cb30fe7334da8a78bd164a4e2fa7f28c3f0f03827aeade888d5ea724f299afb
prereg_bytes: 18674
verifier_sha256: 1fd00489f3d087cae3232038b7da377d51d859de6d0da968bf3452ae361f128c
verifier_bytes: 9026
command: python3 probes/P-PHOTON-FLUX-ANGLE-REPRESENTATIVE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:15:47Z
exit_code: 0
stdout_sha256: cb27085133dc369e38564ddf84831070583df99aabacdf608f10834f15f58867
stdout_bytes: 490
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The independent Ubuntu 24.04.1 LTS x86_64 run used Python 3.12.3, began at 2026-12-06T05:15:52Z, returned zero and produced the same output bytes with empty stderr. Both runs used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1, with PYTHONOPTIMIZE unset and a 600-second timeout.
