# First audit: rejected auxiliary event census

NON-CANONICAL exploratory work. This records the actual first full audit
failure without environment-specific execution paths.

The source `verify_prepared_receiver.py` in this directory has SHA-256
`4f68c125bf2f6abccd7eb092511061ee3f5da7ad11ce2a4ffe2dc505e4eba8a2`.
It uses the same unchanged arithmetic kernel as the corrected audit:
SHA-256 `2fcbdc722aed5e9ec40e241c65a484b412fe6c07e5f3add826fa0fcd633284dc`.
`CANDIDATE-FREEZE.json` is the original pre-run local freeze record.

The first execution ended with exit code 1 and `AssertionError` at:

```python
assert backreaction == (48 if family == 'ONE' else 26 if negative else 0)
```

The 250 ONE-family cases had completed. The failing next input was
`family=J2, k=0, p=0, m=0, n=0`. Its exact observed count of ticks with
an active odd-site B was 52, while this auxiliary assertion expected 26.
The full final field, memory increment, current, account, least period
and literal 312-step inverse assertions had already passed for that input.

The corrected expectation is 52: two direct odd-site pulses per 24-tick
ready cycle, each followed by its reciprocal recovery, over thirteen
such cycles. The corrected source and rerun are described in the parent
directory's `CORRECTION.md`. No preparation or transition was altered.

To reproduce the historical failure with the unchanged kernel available
from the parent directory:

```bash
PYTHONPATH=.. python3 verify_prepared_receiver.py
```

This failed source is retained as a scientific development record; it is
not the current successful verifier and must not be substituted for it.
