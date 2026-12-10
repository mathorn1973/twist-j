#!/usr/bin/env python3
"""Post-freeze comparison of two independently authored detector audits.

Reads all 150 saved outputs and executes one forward schedule to compare its
literal command list. It does not rerun the 150 complete detector experiments.
"""

import hashlib
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PRIMARY = HERE.parent / "native-detector"

# Authenticate this helper's frozen program, its completed output and report
# before loading the primary implementation for the first time in this script.
frozen = {}
for line in (HERE / "universal_reader_FROZEN.sha256").read_text().splitlines():
    digest, filename = line.split("  ")
    assert hashlib.sha256((HERE / filename).read_bytes()).hexdigest() == digest
    frozen[filename] = digest

import universal_reader_verify as own
sys.path.insert(0, str(PRIMARY))
spec = importlib.util.spec_from_file_location("primary_universal", PRIMARY / "verify_universal_detector.py")
primary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(primary)

a = json.loads((HERE / "universal_reader_results.json").read_text())
b = json.loads((PRIMARY / "universal-results.json").read_text())
native_rows = json.loads((HERE / "RESULTS.json").read_text())["cases"]
native_lookup = {(x["d"], x["k"], x["p"]): x for x in native_rows}
labels = {"1": "ONE", "J2": "J2", "J-2": "INVJ2"}


def canonical_j(v):
    jj = tuple(v[3*i % 5] for i in range(5))
    assert all((jj[i]-jj[4]) % 5 == 0 for i in range(4))
    return tuple((jj[i]-jj[4]) // 5 for i in range(4))


def trace_rho(a):
    coefficients = tuple(a) + (0,)
    return tuple(5*coefficients[(2*i) % 5]-sum(coefficients) for i in range(5))


by_key = {(x["family"], x["k"], x["p"], x["old_memory"]): x for x in b["rows"]}
assert len(by_key) == len(a["cases"]) == a["detector_cases"] == b["cases"] == 150
compared = 0
for x in a["cases"]:
    key = labels[x["d"]], x["k"], x["p"], x["archive_in"]
    y = by_key[key]
    nat = native_lookup[x["d"], x["k"], x["p"]]
    signed = x["classes_first84"][0]-x["classes_first84"][2]
    assert y["new_memory"] == x["archive_out"]
    assert y["signed_blocks_84"] == signed
    assert y["signed_blocks_84"] % 5 == x["A_at_84"]
    assert y["negative_flag"] == int(x["W"] < 0)
    assert y["native_Q_current_84_each_cut"] == 5*signed
    assert y["Q"] == x["Q_total"]
    # The source repeats exactly at 84, and every scan restores it. Therefore
    # the second 84-block source marker inventory equals the first inventory.
    assert [y["marker_counts_168"].get(str(i), 0) for i in range(4)] == [2*n for n in x["classes_first84"]]
    source_q = x["Q_total"]-53
    assert y["max_abs_source_Q_deviation"] == max(abs(n-source_q) for n in x["source_Q_range"])
    assert y["counts"]["F_ticks"] == x["source_F"] == 168
    assert y["counts"]["extra_contacts"] == x["added_C_attempts"] == 16850
    assert y["counts"]["native_contacts"] == 16*x["source_F"]
    assert [y["counts"]["B"+str(i)] for i in range(3)] == [n*(168//nat["T"]) for n in nat["tags"]]
    initial = own.Detector(x["d"], x["k"], x["p"], x["archive_in"])
    initial_primary = primary.seed(*key[:2], key[3])
    assert [canonical_j(w) for w in initial.words] == initial_primary
    ac = own.account(initial.words)
    assert tuple(canonical_j(w) if i < 3 else w for i, w in enumerate(ac)) == primary.b.accounts(initial_primary)
    final_primary = primary.seed(key[0], key[1], y["new_memory"])
    final_trace = tuple(trace_rho(w) for w in final_primary)
    endpoint = hashlib.sha256(json.dumps([final_trace, key[2]], separators=(",", ":")).encode()).hexdigest()
    assert endpoint == x["final_state_sha256"]
    compared += 1

# One actual complete forward execution of the helper's gate composition.
# No primary routine supplies or selects any command in this execution.
det = own.Detector("1", 0, 0, 0)
for _ in range(84):
    det.f()
    det.sample(1)
det.K(own.A, own.Z, 3, 1)
det.K(own.A, own.Z, 4, 1)
for _ in range(84):
    det.f()
    det.sample(-1)
assert det.operations == primary.PROGRAM
assert len(det.operations) == 17018
schedule_hash = hashlib.sha256(json.dumps(det.operations, separators=(",", ":")).encode()).hexdigest()
assert schedule_hash == b["schedule_sha256"]

print(json.dumps({
    "status": "PASS",
    "frozen_helper_files": frozen,
    "saved_complete_outputs_compared": compared,
    "literal_program_commands": len(det.operations),
    "literal_program_sha256": schedule_hash,
    "compared_fields": [
        "source family, phase, initial bit and initial archive",
        "output archive and complete 39-word endpoint",
        "signed 84-step accumulator and accumulator modulo 5",
        "current sign and all-cut 84-step current",
        "168-step marker inventory (second half follows exact source return)",
        "complete initial linear/Hermitian/scalar accounts",
        "source scalar-account back action",
        "F count, additional C count, native C count and all B counts",
        "literal fixed command schedule"
    ],
    "not_compared": [
        "primary per-primitive transcript hashes for all 150 cases",
        "primary accepted/refused-C counts not recorded in helper JSON"
    ],
    "scope": "same-session post-freeze comparison; not external acceptance"
}, sort_keys=True, indent=2))
