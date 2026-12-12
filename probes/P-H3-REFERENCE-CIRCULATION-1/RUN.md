# Completed local execution

pin_commit: 7b094a4911dfdd7dc7ec0487c184336848fa3a1b
verifier_sha256: 259c013ab575049ad910cc8daad2bfc430b21f179a2770803fe5387f5990bb66
command: python3 probes/P-H3-REFERENCE-CIRCULATION-1/verify.py
platform: Linux
architecture: x86_64
python: 3.12.16
exit_code: 0
stdout_sha256: 97df7ff15e3ad1cbda6463ff961819853d68a01b0556438246913233058c04c0
stdout_bytes: 114406
stdout_lines: 2
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0

This clean immutable source was committed, pushed and read back before the
run. The verifier completed and reported a rejected independent component.
Its exact stdout is preserved; this is not an abandoned pin. The local
execution supplies one x86_64 leg in the repository deterministic environment.
The public workflow must reproduce the same rejection on both architectures.
