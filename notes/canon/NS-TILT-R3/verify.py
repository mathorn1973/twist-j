#!/usr/bin/env python3
"""NON-CANONICAL. Check the proposed witness on published decimal summaries."""
import csv
from datetime import datetime, timedelta, timezone
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BAR = Q(322, 125)
CUTOFF = datetime(2029, 1, 1, tzinfo=timezone.utc)  # Exclusive, for A only.
A = Q("137.035999190")
DA = Q("0.0000000005")
N0 = 1 - 5 / A
LO, HI = (1 - 5 / a for a in (A - DA, A + DA))
# Source edition, printed mean, symmetric 68% halfwidth, comparison role.
ROWS = {
    "PLANCK18": ("1807.06209v4", "0.9649", "0.0042", "context"),
    "PACT-DR6": ("2503.14452v2", "0.9709", "0.0038", "context"),
    "SPA-BK": ("2512.10613v2", "0.9682", "0.0032", "context"),
    "SPA-BK-DESI-DR2": ("2512.10613v2", "0.9728", "0.0029", "context"),
    "CMB-SPA": ("2506.20707v2", "0.9679", "0.0033", "control"),
    "CMB-SPA-DESI-DR2": ("2506.20707v2", "0.9726", "0.0028", "B only"),
}


def distance(mean, width, dm=0, ds=0):
    """Absolute distance over a closed input box, including a zero crossing."""
    if dm < 0 or ds < 0 or width <= ds:
        raise ValueError("invalid reporting interval")
    left, right = mean - dm - HI, mean + dm - LO
    return max(0, left, -right) / (width + ds), max(abs(left), abs(right)) / (width - ds)


def compare(lo, hi):
    if not 0 <= lo <= hi:
        raise ValueError("invalid bounds")
    return "AT_OR_ABOVE" if lo >= BAR else "BELOW" if hi < BAR else "STOP"


def window(freeze, checked, first_release=None, matches=0):
    """A only. Supply the first official v1, even if it has zero usable columns.

    None means a verified absence through 'checked'. Publication identity,
    timestamps, prior exposure and column eligibility require a source audit.
    """
    times = (freeze, checked) if first_release is None else (freeze, checked, first_release)
    if any(t.utcoffset() is None for t in times):
        raise ValueError("timestamps must include a UTC offset")
    if checked < freeze or type(matches) is not int or matches < 0:
        raise ValueError("invalid observation record")
    if first_release is None and matches:
        raise ValueError("columns without a publication")
    if first_release is not None and first_release > checked:
        raise ValueError("publication later than observation")
    if freeze >= CUTOFF:
        return "STOP"
    if first_release is None:
        return "WAIT" if checked < CUTOFF else "EXPIRED"
    if first_release >= CUTOFF:
        return "EXPIRED"
    if first_release <= freeze or matches != 1:
        return "STOP"
    return "EVALUATE"


def check_window():
    # Illustrative instants only. No real DR3 value is accessed.
    second = timedelta(seconds=1)
    freeze = datetime(2027, 1, 1, tzinfo=timezone.utc)
    last = CUTOFF - second
    cases = (
        (last, None, 0, "WAIT"),
        (CUTOFF, None, 0, "EXPIRED"),
        (CUTOFF, CUTOFF, 1, "EXPIRED"),
        (CUTOFF, last, 1, "EVALUATE"),
        (last, freeze - second, 1, "STOP"),
        (last, freeze, 1, "STOP"),
        (last, freeze + second, 1, "EVALUATE"),
        (last, last, 0, "STOP"),
        (last, last, 2, "STOP"),
    )
    for checked, release, matches, expected in cases:
        if window(freeze, checked, release, matches) != expected:
            raise ArithmeticError("prospective publication window")
    print("A synthetic window checks", len(cases), "PASS | exclusive cutoff", CUTOFF.isoformat())


def main():
    if (compare(BAR, BAR), compare(0, BAR), compare(0, BAR / 2)) != (
        "AT_OR_ABOVE", "STOP", "BELOW"
    ) or distance(N0, Q(1))[0] != 0:
        raise ArithmeticError("threshold or zero crossing")
    if distance(HI + BAR, Q(1))[0] != BAR or distance(LO - BAR, Q(1))[0] != BAR:
        raise ArithmeticError("both tails include equality")
    alpha = (ROOT / "reproduce/alpha-value/EXPECTED.txt").read_text(encoding="utf-8")
    if "both ends read 137.035999190" not in alpha:
        raise ValueError("recheck ALPHA-VALUE-DIGITS against the source")
    with (ROOT / "data/EXTERNAL_SOURCES.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    print("NON-CANONICAL | no status decision | bar", BAR)
    check_window()
    print("n_star", LO, HI)
    for key, (version, mean, width, role) in ROWS.items():
        row, = [r for r in rows if r["source_id"] == "SRC-NS-" + key]
        if (row["value"], row["uncertainty"], row["DOI_or_record"]) != (
            mean, width, "https://arxiv.org/pdf/" + version
        ):
            raise ValueError("source drift: " + key)
        m, s = Q(mean), Q(width)
        nominal = distance(m, s)
        # All six inputs quote four decimal places. This wider box checks
        # reporting sensitivity only. It never replaces the decision rule.
        wider = distance(m, s, Q(1, 20000), Q(1, 20000))
        z = (m - N0) / s
        if not wider[0] <= nominal[0] <= abs(z) <= nominal[1] <= wider[1]:
            raise ArithmeticError(key)
        print(key, role, "z0", z, "abs", *nominal, compare(*nominal))
        print("  rounding", *wider, compare(*wider))
        if role != "context":
            expected = "BELOW" if role == "control" else "AT_OR_ABOVE"
            if compare(*nominal) != expected or compare(*wider) != expected:
                raise ArithmeticError("reported evidence disagrees with the note")


if __name__ == "__main__":
    main()
