# First completed local run

NON-CANONICAL L1. All eleven prospective source files were published and
read back byte-for-byte before the first scientific execution. The local
checkout had the identical source tree and no uncommitted changes.

```text
pin_commit: 86586de3c7620af70d67088db332ce8ed89732d9
verifier_sha256: 4eb8cd250711f429db382cab3c5cbd30412152097795bfe766a934ae542dc4c1
command: python3 probes/P-H3-AUTONOMOUS-CONTROL-HANDOFF-1/verify.py
platform: Debian GNU/Linux 13 (trixie)
architecture: x86_64
python: 3.12.16
exit_code: 0
stdout_sha256: 323a4abfbd4eded31c4ebb11423769e8383856a8591cc60f8d3fe48e06919fc2
stdout_bytes: 264065
stdout_lines: 2
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

Environment: LC_ALL=C LANG=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 TZ=UTC.
Ordinary repository timeout: 600 seconds. Run from the repository root.

Both independently authored evolution panels returned PASS, with no fired
assertion. The complete canonical packets agree, including every full
state, post-C and post-B field, native guard tag, oriented contact and
current. Their common SHA-256 is
`8af78b564fd54aab2525f57b7915d8957508a3b985d4a0b7f84ade950e7b3d6c`.
The relations checker accepted both packets. Each panel executed 1500
native ticks and 500 separately altered NO_B ticks, all 25 causal pairs
from those existing histories, and all 961 alphabet contacts.

EXPECTED.txt retains the specified compact summaries, literal input,
cut3 and final states, all causal/alphabet witnesses, explicit incidence
transforms and primitive cycles. Full histories were compared in memory
and hashed before their omission from redundant public summaries. They
are reproducible from the source pin; no scientific source was changed
after that pin.

The initial independent primary source hash was
`866d3df08b0dcf1b2bed3093a59f30751e625872ee913a308727547ee432b453`.
The initial independent breaker hash, before static comparison, was
`71b7d67bdf9e9d85c12a808ddee4a9a4f3188b303a0fd2d23441feaefc02fcf1`.
Static cross-review identified an extra six-tick material-current
assertion absent from the scientific contract. Its narrow pre-pin
correction yielded the executed breaker hash
`2182851d43fe2eea1ec28e25e622da31f3495699c601b0cb1b98e9ffee85fc33`.
The contract and full thirty-tick checks remained unchanged. Source
authorship, static comparison and runtime agreement are distinct records.

This is one local x86_64 lane. The final-head PR receipt must identify
the actual required same-attempt x86_64/aarch64 jobs, aggregate check,
tree, verifier hash and identical output. This local record does not
replace that pair or external scientific review. No registered claim
is promoted by either code agreement or a successful workflow.
