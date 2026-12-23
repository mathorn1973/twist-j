#!/usr/bin/env python3
"""Validate the public Canon bundle and its machine-readable registry."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path
import re
import subprocess

from check_status_labels import findings as status_label_findings
from check_public_privacy import private_canon


ROOT = Path(__file__).resolve().parents[1]
CANON_DIR = ROOT / "canon"
REQUIRED_FILES = {
    "CANON.md",
    "CORE.md",
    "FRONTIER.md",
    "REGISTRY.tsv",
    "CHANGELOG.md",
    "SHA256SUMS",
}
HASHED_FILES = (
    "CANON.md",
    "CORE.md",
    "FRONTIER.md",
    "REGISTRY.tsv",
    "CHANGELOG.md",
)
RELEASE_FACING_FILES = (
    "CANON.md",
    "CORE.md",
    "CHANGELOG.md",
    "LEDGER.md",
)
REGISTRY_FIELDS = (
    "claim_id",
    "status",
    "scope",
    "canon_section",
    "evidence",
    "falsifier",
)
STATUSES = {"T-LOCK", "T", "D", "C", "H", "O", "F"}
CLAIM_ID = re.compile(r"^[A-Z][A-Z0-9-]*$")
# A valid id occurs with both required boundaries exactly when it is a
# maximal run of this alphabet. Build each document's index once.
ID_RUN = re.compile(r"[A-Z0-9-]+")
CLAIM_TOKEN = re.compile(r"\b(?:T-LOCK|T|D|C|H|O|F)-[A-Z0-9][A-Z0-9-]*\b")
PLACEHOLDER_FALSIFIERS = (
    "none armed",
    "none fired",
    "not applicable",
    "to be determined",
    "tbd",
    "pending",
    "registered with the hypothesis",
    "no falsifier",
)
FORBIDDEN_CANON_PHRASES = (
    "TWIST_J_Canon_",
    "CROSSPLATFORM_LOCK_RECORD",
    "fold commit",
    "carried forward",
    "internal extraction",
    "synthesis surface",
)
PRIVATE_AUTHORITY_WORD = re.compile(
    r"\b(?:sealed|internal|private|hidden|unpublished)\b", re.IGNORECASE
)
PROVISIONAL_RELEASE_PHRASES = (
    "public canon v1 (candidate)",
    "public canon v1 candidate in genesis",
    "this repository is in genesis",
    "genesis audit surface until",
    "no authority while `status.md` says `genesis`",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def status_fields() -> dict[str, str]:
    path = ROOT / "STATUS.md"
    fields: dict[str, str] = {}
    pattern = re.compile(r"^([A-Z][A-Z0-9_]*):\s*(.*?)\s*$")
    for line in path.read_text(encoding="utf-8").splitlines():
        match = pattern.match(line)
        if match:
            fields[match.group(1)] = match.group(2)
    return fields


fields = status_fields()
state = fields.get("STATE")

if not CANON_DIR.exists():
    if state == "ACTIVE":
        fail("ACTIVE repository lacks canon/")
    print("CANON NOT APPLICABLE")
    raise SystemExit(0)

citation_path = ROOT / "CITATION.cff"
if not citation_path.is_file():
    fail("public Canon bundle lacks CITATION.cff")
citation = citation_path.read_text(encoding="utf-8")
for field in ("cff-version:", "title:", "authors:", "version:", "license:"):
    if field not in citation:
        fail(f"CITATION.cff lacks {field}")
canon_url = "https://twistj.com/canon/"
if state == "GENESIS" and canon_url in citation:
    fail("GENESIS CITATION.cff must not point at the legacy Canon website")
if state == "ACTIVE" and canon_url not in citation:
    fail("ACTIVE CITATION.cff must name the public Canon website")

present = {path.name for path in CANON_DIR.iterdir() if path.is_file()}
missing = sorted(REQUIRED_FILES - present)
if missing:
    fail(f"canon/ lacks: {', '.join(missing)}")

canon = (CANON_DIR / "CANON.md").read_text(encoding="utf-8")
core = (CANON_DIR / "CORE.md").read_text(encoding="utf-8")
frontier = (CANON_DIR / "FRONTIER.md").read_text(encoding="utf-8")
changelog = (CANON_DIR / "CHANGELOG.md").read_text(encoding="utf-8")

for name in RELEASE_FACING_FILES:
    text = (CANON_DIR / name).read_text(encoding="utf-8").lower()
    for phrase in PROVISIONAL_RELEASE_PHRASES:
        if phrase in text:
            fail(f"canon/{name} contains provisional release wording: {phrase}")

for name in HASHED_FILES:
    path = CANON_DIR / name
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = PRIVATE_AUTHORITY_WORD.search(line)
        if match:
            fail(
                f"canon/{name} line {number} invokes non-public authority: "
                f"{match.group(0)}"
            )

canon_title = canon.splitlines()[0] if canon.splitlines() else ""
version_match = re.fullmatch(
    r"# TWIST-J Public Canon v([1-9][0-9]*)", canon_title
)
if not version_match:
    fail("CANON.md lacks an exact positive whole-number Public Canon vN title")
version = version_match.group(1)
if f"Public Canon v{version}" not in changelog:
    fail("CHANGELOG.md lacks the current Public Canon version")
expected_core_identity = f"**Release identity:** Public Canon v{version}."
if expected_core_identity not in core:
    fail("CORE.md release identity differs from CANON.md")
core_versions = set(re.findall(r"Public Canon v([1-9][0-9]*)", core))
if core_versions != {version}:
    fail("CORE.md contains a stale or mixed Public Canon version")

lower_canon = canon.lower()
for phrase in FORBIDDEN_CANON_PHRASES:
    if phrase.lower() in lower_canon:
        fail(f"CANON.md contains internal-history phrase: {phrase}")
if private_canon(canon):
    fail("CANON.md contains a private label")

registry_path = CANON_DIR / "REGISTRY.tsv"
canon_tokens = set(ID_RUN.findall(canon))
with registry_path.open(encoding="utf-8", newline="") as handle:
    reader = csv.DictReader(handle, delimiter="\t")
    if tuple(reader.fieldnames or ()) != REGISTRY_FIELDS:
        fail("REGISTRY.tsv header must be: " + "\t".join(REGISTRY_FIELDS))
    rows = list(reader)

if not rows:
    fail("REGISTRY.tsv has no claims")

claims: dict[str, dict[str, str]] = {}
for number, row in enumerate(rows, start=2):
    if None in row or any(value is None for value in row.values()):
        fail(f"REGISTRY.tsv line {number} must have exactly {len(REGISTRY_FIELDS)} fields")
    claim = (row.get("claim_id") or "").strip()
    status = (row.get("status") or "").strip()
    if not CLAIM_ID.fullmatch(claim):
        fail(f"REGISTRY.tsv line {number} has invalid claim_id")
    if claim in claims:
        fail(f"REGISTRY.tsv duplicates claim_id: {claim}")
    if status not in STATUSES:
        fail(f"{claim} has invalid status: {status}")
    for field in ("scope", "canon_section", "evidence"):
        if not (row.get(field) or "").strip():
            fail(f"{claim} has empty {field}")
    if (row.get("canon_section") or "").strip() not in canon:
        fail(f"{claim} canon_section is absent from CANON.md")
    if status in {"H", "O", "F"}:
        falsifier = (row.get("falsifier") or "").strip()
        if not falsifier:
            fail(f"{claim} with status {status} lacks falsifier")
        low = falsifier.lower()
        for phrase in PLACEHOLDER_FALSIFIERS:
            if phrase in low:
                fail(f"{claim} falsifier is a placeholder: {phrase}")
        if len(falsifier) < 20:
            fail(f"{claim} falsifier is too short to be a condition")
    if claim not in canon_tokens:
        fail(f"{claim} is absent from CANON.md")

    evidence = (row.get("evidence") or "").strip()
    if evidence != "inline" and not evidence.startswith(("https://", "http://")):
        relative_evidence = Path(evidence)
        evidence_path = ROOT / relative_evidence
        if relative_evidence.is_absolute() or ".." in relative_evidence.parts:
            fail(f"{claim} has unsafe evidence path")
        if not evidence_path.exists():
            fail(f"{claim} evidence path does not exist: {evidence}")
    claims[claim] = row

status_problems = status_label_findings(
    canon, {claim: row["status"].strip() for claim, row in claims.items()}
)
if status_problems:
    first = status_problems[0]
    missing = ",".join(first.missing_statuses)
    fail(
        f"CANON.md has {len(status_problems)} sentence-local status labels "
        f"without a matching registry id; first at line {first.line}, "
        f"missing {missing}: {first.sentence}"
    )

for text_name, text in (("CORE.md", core), ("FRONTIER.md", frontier)):
    for token in CLAIM_TOKEN.findall(text):
        if token not in claims:
            fail(f"{text_name} references unregistered claim: {token}")

frontier_claims = claims.keys() & set(ID_RUN.findall(frontier))
expected_frontier = {
    claim for claim, row in claims.items() if row["status"].strip() in {"H", "O"}
}
missing_frontier = sorted(expected_frontier - frontier_claims)
if missing_frontier:
    fail("FRONTIER.md lacks live claims: " + ", ".join(missing_frontier))

FRONTIER_ID = re.compile(r"^\s*-\s+([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+)\b")
for line in frontier.splitlines():
    match = FRONTIER_ID.match(line)
    if not match:
        continue
    token = match.group(1)
    if token not in claims:
        fail(f"FRONTIER.md lists unregistered identifier: {token}")
    if claims[token]["status"].strip() not in {"H", "O"}:
        fail(f"FRONTIER.md list item starts with closed claim: {token}")

sums_path = CANON_DIR / "SHA256SUMS"
sums: dict[str, str] = {}
for number, line in enumerate(sums_path.read_text(encoding="utf-8").splitlines(), start=1):
    match = re.fullmatch(r"([0-9a-f]{64})  (canon/[A-Za-z0-9_.-]+)", line)
    if not match:
        fail(f"SHA256SUMS line {number} has invalid format")
    digest, relative = match.groups()
    if relative in sums:
        fail(f"SHA256SUMS duplicates {relative}")
    sums[relative] = digest

expected_sum_paths = {f"canon/{name}" for name in HASHED_FILES}
if set(sums) != expected_sum_paths:
    fail("SHA256SUMS must cover exactly the five normative Canon files")
for relative, digest in sums.items():
    if sha256(ROOT / relative) != digest:
        fail(f"SHA256SUMS mismatch: {relative}")

if state == "ACTIVE":
    expected = {
        "CANON": f"Public Canon v{version}",
        "AUTHORITY": "mathorn1973/twist-j main",
        "TAG": f"canon-v{version}",
    }
    for field, value in expected.items():
        if fields.get(field) != value:
            fail(f"STATUS.md {field} must be: {value}")
    citation_version = re.search(r'^version:\s*"([^"]+)"\s*$', citation, re.MULTILINE)
    if not citation_version or citation_version.group(1) != version:
        fail(f'CITATION.cff version must be the whole Canon number: "{version}"')
    canon_bytes = (CANON_DIR / "CANON.md").stat().st_size
    if fields.get("CANON_SHA256") != sha256(CANON_DIR / "CANON.md"):
        fail("STATUS.md CANON_SHA256 differs from canon/CANON.md")
    if fields.get("CANON_BYTES") != str(canon_bytes):
        fail("STATUS.md CANON_BYTES differs from canon/CANON.md")
    commit = fields.get("CONTENT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        fail("STATUS.md CONTENT_COMMIT must be a full lowercase SHA")
    if (ROOT / ".git").exists():
        result = subprocess.run(
            ["git", "merge-base", "--is-ancestor", commit, "HEAD"], cwd=ROOT
        )
        if result.returncode:
            fail("STATUS.md CONTENT_COMMIT is not an ancestor of HEAD")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "State: GENESIS" in readme:
        fail("README.md still declares GENESIS while STATUS is ACTIVE")

print(f"CANON PASS v{version} claims={len(claims)}")
