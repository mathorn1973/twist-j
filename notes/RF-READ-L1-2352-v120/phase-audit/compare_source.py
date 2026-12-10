#!/usr/bin/env python3
"""Compare all complete C/B states to the pinned primary source.

Run only after verify_phase.py. This comparison is not a second independently
authored proof; the independent dynamics are in verify_phase.py.
"""
import importlib.util
import json
from pathlib import Path
import verify_phase as own

SOURCE = Path(__file__).resolve().parents[1] / "source/probes/P-H3-REFERENCE-CIRCULATION-2/core.py"
spec = importlib.util.spec_from_file_location("pinned_core", SOURCE)
primary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(primary)


def canonical_j(v):
    # rho=j^2, so the trace coordinates in the j basis are v_(3*i mod 5).
    jj = tuple(v[3*i % 5] for i in range(5))
    assert all((jj[i]-jj[4]) % 5 == 0 for i in range(4))
    return tuple((jj[i]-jj[4]) // 5 for i in range(4))


def canonical_field(field):
    return tuple(tuple(canonical_j(w) for w in cell) for cell in field)


count = 0
for label in own.MATERIALS:
    for k in range(5):
        for bit in (0, 1):
            state = own.seed(label, k)
            p = bit
            while True:
                new, pp, mid, tags, currents = own.tick(state, p)
                other = primary.audit_step(canonical_field(state), p, 4, 2)
                assert other["c"] == canonical_field(mid)
                assert other["b"] == canonical_field(new)
                assert other["p"] == pp
                assert other["tags"] == tags
                flux = tuple((a, b, rail, canonical_j(dh), dq, accepted)
                             for a, b, rail, dq, dh, accepted in currents)
                assert other["flux"] == flux
                assert primary.account(canonical_field(state)) == tuple(
                    canonical_j(x) if i < 3 else x for i, x in enumerate(own.conserved(state)))
                count += 1
                state, p = new, pp
                if state == own.seed(label, k) and p == bit:
                    break
assert count == 380
print(json.dumps({"status": "PASS", "cases": 30, "complete_ticks": count,
                  "comparisons": ["full C fields", "full B fields", "bits", "all B tags",
                                  "all directed C currents", "full conserved accounts"]}, indent=2))
