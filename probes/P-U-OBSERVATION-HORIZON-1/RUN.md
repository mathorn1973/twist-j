# Formal Linux replay

The first formal run used a clean repository root after the two frozen files were fetched back from GitHub. The environment used the C locale, UTC, a zero Python hash seed and disabled bytecode writes. [Pre-execution readback](https://github.com/mathorn1973/twist-j/issues/2167#issuecomment-7261341195)

~~~text
pin_commit: 986644c5b134afe72c19f98269ff6508a4c8f61f
command: python3 probes/P-U-OBSERVATION-HORIZON-1/verify.py
prereg_sha256: 5f91b5f560aee533fa9e5439217d3e6e6a7042a1bc75d824d971218678ad0aed
verifier_sha256: d123018c75f8b40a8a5065c5abe794f60681c7a6241c179030779cb06e65360b
started_utc: 2026-11-29T19:31:18.849908+00:00
ended_utc: 2026-11-29T19:31:21.745777+00:00
platform: Ubuntu 22.04.5 LTS
architecture: x86_64
python: 3.10.12
exit_code: 0
stdout_bytes: 1383
stdout_lines: 16
stdout_sha256: 118a1c7e5f15d277b633bd8dff6d3f751c0c5e5fd98f9f039069e38147dd7726
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
~~~

The architecture workflow compares the verifier and all 1383 stdout bytes with [the exact transcript](EXPECTED.txt).
