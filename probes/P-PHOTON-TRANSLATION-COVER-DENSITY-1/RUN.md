# Formal Linux executions

Both independent runners fetched the public pin into clean new clones after the [public issue readback](https://github.com/mathorn1973/twist-j/issues/2234#issuecomment-7448601594). Each validated the pin and independently computed both source hashes before execution. Both checked a clean tree afterward.

```text
pin_commit: d125e0aa4b7ce97a47adfc1821911e9714093509
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 49aee0ef9af5778db8eab7d85383e620ec81375ddd40a66df4fcbb738a5131d5
prereg_bytes: 8210
verifier_sha256: ee7329a813dfb696e94f5d0658b1545d003045adc756801903f06400c8648863
verifier_bytes: 5612
command: python3 probes/P-PHOTON-TRANSLATION-COVER-DENSITY-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T00:44:14Z
exit_code: 0
stdout_sha256: 57f7fa0585d0257a51c23bb9cb2e1dce28471984975c3e0a688b724ae7eaa102
stdout_bytes: 405
stdout_lines: 5
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent Ubuntu 24.04.1 LTS x86_64 execution with Python 3.12.3 started at 2026-12-06T00:44:08Z. It produced byte-identical stdout and empty stderr with exit code zero.
