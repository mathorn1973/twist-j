#!/usr/bin/env python3
"""Deterministic static verifier for the NON-CANONICAL notes/lean surface."""

from __future__ import annotations

import hashlib
from pathlib import Path
import re


LEAN_DIR = Path(__file__).resolve().parent
REPO_ROOT = LEAN_DIR.parents[1]

EXPECTED_PINNED_HASHES = {
    "lean-toolchain": "3aac669c7a910ec2389f4e4f921b605adf6ebf2d1e0c9b9cd0be4d33f3f5db71",
    "lakefile.toml": "503ac3aed41c5d70056eb2aa35a67467472f791d66fee35bdb73bca42c15d873",
    "lake-manifest.json": "1690abd4d5df1f08d27619d8e6eab4bec45742fa2d29153f8d4d4186fd628c09",
    "TwistJ.lean": "e1c0409b9e8511087e9ffd505248a7c2ffb5a87a02e44bc187706d89646c6fe2",
    "TwistJ/Kernel.lean": "e0278eeaa0907d77a899e34423e8fa054413efdb8a027361a8758c6167d5e430",
    "Challenge/Kernel.lean": "532f3bd9b0f0373728e1c7e424c441791b39de3342d65363c370c149f1f6be00",
    "Audit.lean": "0c2707ea95da268a5525327a45797a1bfb7fd035be0455936b0fec9f3f1e8702",
}

DECL_RE = re.compile(r"^(def|theorem|instance|lemma|abbrev)\s+([A-Za-z0-9_']+)")
FORBIDDEN_PROOF_TOKENS = re.compile(r"\b(sorry|sorryAx|admit|axiom|unsafe)\b")

ALLOWED_CLASSES = {
    "READY_STATEMENT",
    "NEEDS_FROZEN_DEFINITIONS",
    "NEEDS_STATEMENT_SPLITTING",
    "OUT_OF_LIBRARY_SCOPE",
}
ALLOWED_VOCAB = {f"V{i}" for i in range(11)}
ALLOWED_DIFF = {"E", "S", "H", "N/A"}


def sha256_file(path: Path) -> str:
    data = path.read_bytes()
    if b"\r" in data:
        raise SystemExit(f"FAIL: CR byte in {path.relative_to(REPO_ROOT)}")
    return hashlib.sha256(data).hexdigest()


def extract_declarations(path: Path) -> list[tuple[str, str]]:
    items: list[tuple[str, str]] = []
    in_block_comment = 0
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        in_block_comment += line.count("/-") - line.count("-/")
        if in_block_comment > 0 or line.startswith("--") or line.startswith("/-"):
            continue
        match = DECL_RE.match(line)
        if match:
            items.append((match.group(1), match.group(2)))
    return items


def check_no_forbidden_proof_tokens(path: Path) -> None:
    in_block_comment = 0
    for lineno, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        code = raw_line.split("--", 1)[0]
        if "/-" in code or "-/" in code or in_block_comment > 0:
            in_block_comment += raw_line.count("/-") - raw_line.count("-/")
            continue
        hit = FORBIDDEN_PROOF_TOKENS.search(code)
        if hit:
            raise SystemExit(
                f"FAIL: forbidden token {hit.group(1)!r} at {path.name}:{lineno}"
            )


def main() -> None:
    for rel, expected in EXPECTED_PINNED_HASHES.items():
        actual = sha256_file(LEAN_DIR / rel)
        if actual != expected:
            raise SystemExit(f"FAIL: hash mismatch for {rel}: {actual} != {expected}")

    surface_lines = (LEAN_DIR / "STATEMENT_SURFACE.tsv").read_text(encoding="utf-8").splitlines()
    if len(surface_lines) != 2:
        raise SystemExit("FAIL: STATEMENT_SURFACE.tsv must contain header + 1 layer-0 row")
    fields = surface_lines[1].split("\t")
    if fields[3] != EXPECTED_PINNED_HASHES["Challenge/Kernel.lean"]:
        raise SystemExit("FAIL: Challenge/Kernel.lean hash mismatch in STATEMENT_SURFACE.tsv")
    if fields[6] != EXPECTED_PINNED_HASHES["TwistJ/Kernel.lean"]:
        raise SystemExit("FAIL: TwistJ/Kernel.lean hash mismatch in STATEMENT_SURFACE.tsv")

    proof_path = LEAN_DIR / "TwistJ/Kernel.lean"
    challenge_path = LEAN_DIR / "Challenge/Kernel.lean"
    check_no_forbidden_proof_tokens(proof_path)

    proof_decls = extract_declarations(proof_path)
    challenge_decls = extract_declarations(challenge_path)
    if proof_decls != challenge_decls:
        raise SystemExit(f"FAIL: declaration mismatch: {proof_decls} != {challenge_decls}")
    if len(proof_decls) != 23:
        raise SystemExit(f"FAIL: expected 23 declarations, got {len(proof_decls)}")
    theorems = [name for kind, name in proof_decls if kind == "theorem"]
    if len(theorems) != 18:
        raise SystemExit(f"FAIL: expected 18 theorems, got {len(theorems)}")

    audit_lines = [
        line.strip()
        for line in (LEAN_DIR / "Audit.lean").read_text(encoding="utf-8").splitlines()
        if line.strip().startswith("#print axioms ")
    ]
    audited = [line.split()[-1].removeprefix("TwistJ.Kernel.") for line in audit_lines]
    if audited != theorems:
        raise SystemExit(f"FAIL: Audit.lean theorem list mismatch: {audited} != {theorems}")

    # Verify TRIAGE-T.tsv against canon/REGISTRY.tsv and canon/NORMATIVE.tsv
    norm_layers: dict[str, str] = {}
    for line in (REPO_ROOT / "canon/NORMATIVE.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        _, _, cid, status, layer, _, _ = line.split("\t")
        if cid and status == "T":
            norm_layers[cid] = layer

    reg_t_rows: dict[str, tuple[str, str, str]] = {}
    for line in (REPO_ROOT / "canon/REGISTRY.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        cid, status, scope, sec, ev, _ = line.split("\t")
        if status == "T":
            reg_t_rows[cid] = (sec.split(".")[0].strip(), ev, scope)

    triage_lines = (LEAN_DIR / "TRIAGE-T.tsv").read_text(encoding="utf-8").splitlines()
    triage_rows = [line.split("\t") for line in triage_lines[1:] if line.strip()]
    seen_ids = [row[0] for row in triage_rows]
    if len(seen_ids) != len(set(seen_ids)):
        raise SystemExit("FAIL: duplicate claim_id in TRIAGE-T.tsv")
    if set(seen_ids) != set(reg_t_rows):
        missing = sorted(set(reg_t_rows) - set(seen_ids))
        extra = sorted(set(seen_ids) - set(reg_t_rows))
        raise SystemExit(f"FAIL: TRIAGE-T.tsv coverage mismatch: missing={missing[:5]}, extra={extra[:5]}")

    expected_intro = {"v117": 483, "v118": 5, "v119": 4, "v120": 3, "v121": 2}
    by_intro = dict.fromkeys(expected_intro, 0)
    introduced = {}
    history = (REPO_ROOT / "canon/HISTORY.tsv").read_text(encoding="utf-8")
    for line in history.splitlines()[1:]:
        release, cid, event, _, status = line.split("\t")[3:8]
        version = release.removeprefix("canon-")
        if version in expected_intro and version != "v117" and event == "DECLARE" and status == "T":
            introduced[cid] = version
    by_class = {k: 0 for k in sorted(ALLOWED_CLASSES)}
    by_diff = {"E": 0, "S": 0, "H": 0, "N/A": 0}
    wave1_ready_v0_v5 = 0
    v8_split = 0
    for row in triage_rows:
        if len(row) != 11:
            raise SystemExit(f"FAIL: expected 11 columns in TRIAGE-T.tsv row {row[0]}")
        cid, intro, layer, fclass, vocab, diff, l0, sec_num, ev, gap, scope = row
        if intro != introduced.get(cid, "v117"):
            raise SystemExit(f"FAIL: invalid introduced_by {intro!r} for {cid}")
        by_intro[intro] += 1
        if layer != norm_layers[cid]:
            raise SystemExit(f"FAIL: normative_layer mismatch for {cid}: {layer} != {norm_layers[cid]}")
        if fclass not in ALLOWED_CLASSES:
            raise SystemExit(f"FAIL: invalid formalizability_class {fclass!r} for {cid}")
        by_class[fclass] += 1
        if vocab not in ALLOWED_VOCAB:
            raise SystemExit(f"FAIL: invalid vocabulary {vocab!r} for {cid}")
        if diff not in ALLOWED_DIFF:
            raise SystemExit(f"FAIL: invalid difficulty {diff!r} for {cid}")
        by_diff[diff] += 1
        if fclass == "READY_STATEMENT" and vocab in {"V0", "V1", "V2", "V3", "V4", "V5"}:
            wave1_ready_v0_v5 += 1
        if vocab == "V8" and fclass == "NEEDS_STATEMENT_SPLITTING":
            v8_split += 1
        if (fclass == "OUT_OF_LIBRARY_SCOPE") != (diff == "N/A" and vocab == "V10" and l0 == "OUT_OF_SCOPE"):
            raise SystemExit(f"FAIL: inconsistent out-of-scope markers on {cid}")
        exp_sec, exp_ev, exp_scope = reg_t_rows[cid]
        if (sec_num, ev, scope) != (exp_sec, exp_ev, exp_scope):
            raise SystemExit(f"FAIL: registry field drift for {cid}")
        if not gap.strip():
            raise SystemExit(f"FAIL: empty prerequisite_or_gap for {cid}")

    if by_intro != expected_intro:
        raise SystemExit(f"FAIL: unexpected introduction counts: {by_intro}")
    if by_class != {
        "READY_STATEMENT": 107, "NEEDS_FROZEN_DEFINITIONS": 183,
        "NEEDS_STATEMENT_SPLITTING": 183, "OUT_OF_LIBRARY_SCOPE": 24,
    }:
        raise SystemExit(f"FAIL: unexpected formalizability counts: {by_class}")
    if by_diff != {"E": 225, "S": 169, "H": 79, "N/A": 24}:
        raise SystemExit(f"FAIL: unexpected difficulty totals: {by_diff}")
    if wave1_ready_v0_v5 != 94:
        raise SystemExit(f"FAIL: expected 94 READY_STATEMENT rows in V0..V5, got {wave1_ready_v0_v5}")
    if v8_split != 103:
        raise SystemExit(f"FAIL: expected 103 V8 NEEDS_STATEMENT_SPLITTING rows, got {v8_split}")

    triage_md = (LEAN_DIR / "TRIAGE.md").read_text(encoding="utf-8")
    for expected_snippet in (
        "total   225   169    79    24    483    497",
        "(`READY_STATEMENT` in `V0` to `V5`, 94 rows)",
        "**`103` rows in the",
    ):
        if expected_snippet not in triage_md:
            raise SystemExit(f"FAIL: TRIAGE.md missing verified count snippet: {expected_snippet!r}")

    sums_path = LEAN_DIR / "SHA256SUMS"
    inventory = set(EXPECTED_PINNED_HASHES) | {
        ".gitignore", "README.md", "STATEMENT_SURFACE.tsv", "TRIAGE-T.tsv",
        "TRIAGE.md", "verify_lean_surface.py",
    }
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        if rel not in inventory:
            raise SystemExit(f"FAIL: duplicate or unexpected SHA256SUMS entry: {rel}")
        inventory.remove(rel)
        actual = sha256_file(LEAN_DIR / rel)
        if actual != digest:
            raise SystemExit(f"FAIL: SHA256SUMS mismatch on {rel}: {actual} != {digest}")
    if inventory:
        raise SystemExit(f"FAIL: missing SHA256SUMS entries: {sorted(inventory)}")

    intro_counts = ", ".join(f"{v}={n}" for v, n in by_intro.items())
    print("LEAN_SURFACE_PIN_CHECKS=7/7 PASS")
    print(f"KERNEL_DECLARATIONS=23 THEOREMS=18 FORBIDDEN_TOKENS=0 PASS")
    print(
        f"TRIAGE_ROWS={len(triage_rows)} ({intro_counts}) "
        f"READY={by_class['READY_STATEMENT']} DEF={by_class['NEEDS_FROZEN_DEFINITIONS']} "
        f"SPLIT={by_class['NEEDS_STATEMENT_SPLITTING']} OUT={by_class['OUT_OF_LIBRARY_SCOPE']} PASS"
    )


if __name__ == "__main__":
    main()
