# Incubation replay

Source pin `3054213dde48b1790c8f12ac4fff586ee8f1f4ae`. Run from the repository root with standard Python 3 and assertions enabled.

```sh
p=notes/C-H3-SIGNED-CURRENT-PHASE-READ-N
export LC_ALL=C PYTHONHASHSEED=0
set -eu
out=$(mktemp -d)
python3 -B "$p/verify.py" > "$out/primary"
python3 -B "$p/break.py" > "$out/breaker"
cmp "$p/EXPECTED.txt" "$out/primary"
cmp "$p/BREAK.txt" "$out/breaker"
```

| Fresh replay of the Git pin | Python | Output comparison |
|---|---|---|
| Linux aarch64 | 3.11.2 | Both files byte-identical |
| Linux x86_64 | 3.12.3 | Both files byte-identical |

Primary output SHA-256 `b70bea0e671c8623d159af4fa429d0a068fb5983f552679da3454f8476fa676b`. Breaker output SHA-256 `bd526aa393ffb06f97430681731cbacf70d3e8b60d9088b038f5abe066808949`.

The primary executes the native public four-coordinate kernel. The blind checker was written against the preregistration and the existing public law without access to the candidate verifier or its outputs. It represents ring elements by five cyclic coefficients modulo a common additive constant and separately implements the two transitions, inverse and ledger. Its source was frozen at `843e9262d3ff991d4a8150dcd2498b702d37d591` before comparison. Both implementations checked 60 preparations, 240 intermediate or final cuts and 60 two-tick rewinds. The two architecture runs replay those implementations. Status is notes-only incubation.
