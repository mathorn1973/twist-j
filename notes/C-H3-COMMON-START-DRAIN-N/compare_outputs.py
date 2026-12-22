#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Observational comparison of the two frozen #2145 transcripts.

Adapted from the published #2143 comparison. Initially authored statically
from the frozen source schemas before the new outputs were supplied. This
program reads committed Git objects and printed JSON/integer observations
only. It never imports a scientific source or executes a native transition.
It is a subsequent comparison, not a new blind scientific implementation.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess


SOURCE_PIN = "dcd2f7e6fe4181a142f4e360fccfdfed9e6ef3b9"
BASE = "notes/C-H3-COMMON-START-DRAIN-N/"

ACTUAL = list(product(range(5), repeat=2))
CROSSED = list(product(range(5), range(5), range(2)))
CUTS = [(107, "full")] + [(t, s) for t in range(108, 111) for s in ("post-C", "full")]
COMPONENTS = {"archive_reference": "OLD", "bank108": "BANK108",
              "buffer109": "BUFFER109", "read108": "READ108",
              "ready_cell": "READY", "receiver110": "RECEIVER110"}
GATES = {"LOCAL_DISCRIMINATOR": "LOCAL_PRETEST", "BANK_ARCHIVE107": "BANK_ARCHIVE107",
         "ACTUAL_WRITE": "ACTUAL_WRITE", "CROSSED_WRITE": "CROSSED_WRITE",
         "DRAIN111_ACTUAL": "DRAIN111_ACTUAL", "DRAIN111_CONTROL": "DRAIN111_CROSSED",
         "DRAIN111": "DRAIN111", "LOCAL32": "LOCAL32", "SUM32": "SUM32",
         "DRAIN111_AND_LOCAL32": "DRAIN_LOCAL32", "DRAIN111_AND_SUM32": "DRAIN_SUM32"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(value):
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True, sort_keys=True)


def digest(value):
    return hashlib.sha256(encoded(value).encode("ascii")).hexdigest()


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, "duplicate JSON key: " + key)
        out[key] = value
    return out


def decode(raw):
    return json.loads(raw, object_pairs_hook=unique_object)


def keys(values):
    result = [tuple(x) for x in values]
    require(len(set(result)) == len(result), "duplicate input or label")
    return result


class Comparison:
    def __init__(self):
        self.categories = defaultdict(Counter)
        self.mismatches = []
        self.metrics = Counter()
        self.variations = []
        self.field_hashes = []
        self.loss_census = defaultdict(Counter)
        self.format_variations = []
        self.unresolved = []

    def equal(self, category, where, primary, alternate):
        self.categories[category]["checked"] += 1
        if primary == alternate:
            self.categories[category]["matched"] += 1
        else:
            self.categories[category]["mismatched"] += 1
            self.mismatches.append(dict(category=category, context=where,
                                        primary=primary, alternate=alternate))

    def family(self, where, p, a, domain, compound_account, initial=False):
        self.equal("family_input_order", where, keys(p["inputs"]), keys(a["inputs"]))
        require(keys(p["inputs"]) == domain and a["complete_domain"], where + ": incomplete family")
        require(p["cases"] == len(domain), where + ": incorrect case count")
        self.equal("ordered_field_family_hash", where,
                   p["ordered_field_sha256"], a["fields_sha256"])
        self.field_hashes.append(dict(context=where, inputs=len(domain),
                                     primary=p["ordered_field_sha256"], alternate=a["fields_sha256"]))
        self.metrics["ordered_fields_covered_by_equal_domain_hash_comparisons"] += len(domain)
        self.metrics["compound_hash_pairs_intentionally_not_compared"] += 1
        if initial:
            for key in domain:
                self.equal("complete_compound_account_by_input", [where, key],
                           compound_account, a["compound_account"])
        else:
            for name in ("distinct_fields", "distinct_compounds"):
                self.equal("family_distinct_counts", [where, name], p[name], a[name])
            pa = expand(p["active_account_classes"], "account", domain)
            aa = expand(a["active_accounts"], "account", domain)
            ca = expand(a["compound_accounts"], "account", domain)
            for key in domain:
                self.equal("active_account_by_input", [where, key], pa[key], aa[key])
                self.equal("complete_compound_account_by_input", [where, key], compound_account, ca[key])


def expand(groups, value_key, domain):
    out = {}
    for group in groups:
        for key in keys(group["inputs"]):
            require(key in domain and key not in out, "overlapping/out-of-domain profile")
            out[key] = group[value_key]
    require(set(out) == set(domain), "profile expansion omits an input")
    return out


def add_accounts(*accounts):
    # Addition of already printed accounts only; no ring norm is evaluated.
    return [[sum(a[i][j] for a in accounts) for j in range(4)] for i in range(3)] + [sum(a[3] for a in accounts)]


def primary_events(groups, domain, phase, first, last, columns=None):
    out = {key: [] for key in domain}
    for g in groups:
        if g["phase"] != phase:
            continue
        require(g["absolute_tick"] == g["tick"] + (0 if phase == "first" else 114), "event absolute cut")
        require(g["count"] == len(keys(g["inputs"])), "event group count")
        require(first <= g["tick"] <= last, "event outside declared range")
        if columns is not None and g["event"][0] not in columns:
            continue
        event = [g["tick"]] + g["event"]
        for key in keys(g["inputs"]):
            require(key in out, "event has undeclared input")
            out[key].append(event)
    for events in out.values():
        require(len({tuple(x) for x in events}) == len(events), "duplicate timed B event")
        events.sort()
    return out


def alternate_events(summary, domain):
    out = expand(summary["profiles"], "all_events", domain)
    first, last = summary["relative_interval"]
    for group in summary["profiles"]:
        events = group["all_events"]
        require(len({tuple(x) for x in events}) == len(events), "duplicate alternate event")
        require(all(first <= e[0] <= last and e[1] in (5, 6, 7) for e in events), "alternate event range")
        counts = Counter((x, tag) for _, x, _, tag in events)
        require(group["counts"] == [[x, tag, n] for (x, tag), n in sorted(counts.items())], "event profile counts")
    return {key: sorted(events) for key, events in out.items()}


def first_event(events, columns):
    candidates = [(e[0], key, e[1:]) for key, rows in events.items() for e in rows if e[1] in columns]
    if not candidates:
        return None
    t, key, event = min(candidates)
    return dict(relative=t, absolute=114 + t, stage="full", input=list(key), event=event)


def event_witness(w):
    if w is None:
        return None
    return dict(relative=w["tick"], absolute=w["absolute_tick"], stage=w["stage"], input=w["input"], event=w["event"])


def compare_events(c, where, p, a, domain, category):
    for key in domain:
        c.equal(category, [where, key], p[key], a[key])
        c.metrics[category + "_timed_events"] += len(p[key])


def label_for(key, feature):
    old = int(key[0] == 1)
    fresh = key[2] if len(key) == 3 else int(key[1] == 1)
    return [old, fresh] if feature.endswith("_joint") else old if feature == "old" else fresh


def normalized_class(p, a, feature):
    cut = [p["tick"], p["stage"], p["absolute_tick"]]
    require(cut[2] == 114 + cut[0], "class witness absolute cut")
    candidates = []
    for kind in ("split", "collision"):
        witness = p[kind]
        if witness is None:
            continue
        labels = [witness["label"]] * 2 if kind == "split" else witness["labels"]
        values = witness["values"] if kind == "split" else [witness["value"]] * 2
        rows = sorted([[key, lab, val] for key, lab, val in zip(witness["inputs"], labels, values)])
        candidates.append(dict(cut=cut, kind=kind, rows=rows))
    require(p["kind"] == [x["kind"].upper() for x in candidates], "class witness kind inventory")
    alt = dict(cut=[a["relative"], a["stage"], a["absolute"]], kind=a["kind"],
               rows=sorted([[a["input"], a["label"], a["value"]],
                            [a["other_input"], a["other_label"], a["other_value"]]]))
    for witness in candidates + [alt]:
        rows = witness["rows"]
        require(len(rows) == 2 and rows[0][0] != rows[1][0], "invalid class witness pair")
        for key, lab, _ in rows:
            require(lab == label_for(key, feature), "witness label does not match input")
        if witness["kind"] == "split":
            require(rows[0][1] == rows[1][1] and rows[0][2] != rows[1][2], "invalid split")
        else:
            require(witness["kind"] == "collision" and rows[0][1] != rows[1][1] and rows[0][2] == rows[1][2], "invalid collision")
    return candidates, alt


def compare_class(c, where, p, a, feature, initial_values):
    if p is None or a is None:
        c.equal("retention_class_failure", [where, feature], p, a)
        if p is None and a is None:
            c.metrics["class_failures_both_absent"] += 1
        return
    candidates, alt = normalized_class(p, a, feature)
    matches = [w for w in candidates if w["kind"] == alt["kind"]]
    require(len(matches) == 1, "alternate failure kind absent from primary witness")
    primary = matches[0]
    c.loss_census[where.split("/")[-1] + ":" + feature][encoded(alt["cut"] + [alt["kind"]])] += 1
    if primary == alt:
        c.equal("retention_class_failure", [where, feature], primary, alt)
        c.metrics["class_failures_exact_after_pair_orientation"] += 1
    else:
        # Different representatives are accepted only with identical first cut,
        # kind, class/value pairs and all overlapping input assignments. Full
        # nested values are compared before only their digest enters the report.
        shape = lambda w: dict(cut=w["cut"], kind=w["kind"],
                               class_values=sorted([[r[1], r[2]] for r in w["rows"]], key=encoded))
        c.equal("retention_class_failure", [where, feature], shape(primary), shape(alt))
        for pr in primary["rows"]:
            for ar in alt["rows"]:
                if pr[0] == ar[0]:
                    c.equal("shared_input_class_witness_value", [where, feature, pr[0]], pr[1:], ar[1:])
        if shape(primary) == shape(alt):
            c.variations.append(dict(context=where, feature=feature, cut=alt["cut"], kind=alt["kind"],
                primary_inputs=[r[0] for r in primary["rows"]], alternate_inputs=[r[0] for r in alt["rows"]],
                class_value_sha256=digest(shape(alt)["class_values"]),
                reason="Different same-class representative; exact cut, kind and full values agree."))
    if alt["cut"][:2] == [110, "full"]:
        for who, witness in [("primary", primary), ("alternate", alt)]:
            for key, _, val in witness["rows"]:
                c.equal("full110_class_witness_against_printed_feature_table", [where, feature, who, key], initial_values[tuple(key)], val)


def literal_primary(w):
    if w is None:
        return None
    return dict(relative=w["tick"], absolute=w["absolute_tick"], stage=w["stage"],
                input=w["input"], value=w["actual"], full110=w["expected"])


def compare_retention(c, where, p, a, domain, pcells, pevents, aevents):
    c.equal("retention_coverage", where, [p["full110_checked"], p["subsequent_ticks"], p["subsequent_cuts"]], [True, 32, a["cuts"] - 1])
    require(a["cuts"] == 65, "retention does not cover all65 cuts")
    for feature in ("LOCAL", "SUM"):
        c.equal("retention_family_gate", [where, feature], p["gates"][feature.lower()], a[feature])
    values = {}
    for cut, features in p["feature_groups"].items():
        require(cut in ("110", "142"), "unexpected feature cut")
        for feature, groups in features.items():
            val = expand(groups, "value", domain)
            for group in groups:
                require(all(group["label"] == label_for(key, feature) for key in group["inputs"]), "feature table labels")
            if cut == "110":
                values[feature] = val
    for key in domain:
        c.equal("full110_local_feature_against_contact_cell", [where, key], values["local"][key], pcells[110, "full"][key][:2])
    for feature in ("local", "sum"):
        values[feature + "_joint"] = {key: [values["old"][key], values[feature][key]] for key in domain}
    failures = p["first_losses"]
    af = a["failures"]
    for feature, aw in (("local", af["LOCAL"]["literal"]), ("sum", af["SUM"]["literal"]), ("old", af["old_literal"])):
        pw = literal_primary(failures[feature + "_literal"])
        c.equal("retention_literal_failure", [where, feature], pw, aw)
        if pw is not None:
            require(pw["absolute"] == pw["relative"] + 114 and pw["value"] != pw["full110"], "literal witness is not a loss")
            c.equal("literal_reference_against_printed_full110_feature", [where, feature], values[feature][tuple(pw["input"])], pw["full110"])
    for feature, name, aw in (("local", "local_classes", af["LOCAL"]["two_donor"]),
            ("local_joint", "local_joint", af["LOCAL"]["four_joint"]),
            ("sum", "sum_classes", af["SUM"]["two_donor"]),
            ("sum_joint", "sum_joint", af["SUM"]["four_joint"]),
            ("old", "old_classes", af["two_old"])):
        compare_class(c, where, failures[name], aw, feature, values[feature])
    compare_events(c, where, pevents, aevents, domain, "retention_B_events_by_input")
    for name, columns in (("first_receiver_B", (6,)), ("first_archive_B", (5, 7))):
        c.equal("first_retention_B_event", [where, name], event_witness(failures[name]), first_event(aevents, columns))


def compare_stock(c, where, p, a):
    c.equal("stock_slot_count", where, p["radiation_slots"], a["count"])
    require(p["material_slots"] == 0, "material preparation entered stock")
    manifest = [[v["raw_index"], v["coordinate"], v["value"]] for v in p["incoming"]]
    c.equal("stock_manifest", where, manifest, a["manifest"])
    for raw, coordinate, value in manifest:
        x, r = divmod(raw, 24)
        y, rail = divmod(r, 4)
        require(coordinate == [x, y, rail] and rail in (2, 3) and len(value) == 4, "stock coordinate")
        c.metrics["supplied_radiation_slots_compared"] += 1
    c.equal("stock_complete_account", where, p["incoming_account"], a["account"])


def compare_pretest(c, where, p, a, par):
    ppar = {k: v for k, v in p["parameters"].items() if k not in ("m", "k")}
    c.equal("local_pretest_parameters", where, ppar, par)
    fields = {"pass": p["passes"], "fminus": p["fminus"],
              "negative_in": p["negative"]["before"], "negative_out": p["negative"]["after"],
              "negative_tag": p["negative"]["tag"], "positive_in": p["positive"]["before"],
              "positive_out": p["positive"]["after"], "positive_tag": p["positive"]["tag"]}
    for key, value in fields.items():
        c.equal("local_pretest_observation", [where, key], value, a[key])
    b, w, ft = (p["parameters"][n] for n in ("b", "w", "ft"))
    d0 = p["negative"]["before"][0]
    center = [b[i] + 2*w[i] + ft[i] for i in range(4)]
    expected = [ft, [-v for v in ft], [center[i]+d0[i] for i in range(4)], [center[i]-d0[i] for i in range(4)]]
    c.equal("local_pretest_positive_expected_cell", where, expected, a["positive_expected"])
    checks = [("negative_tag", a["negative_tag"], 0), ("negative_cell", a["negative_out"], a["negative_in"]),
              ("positive_tag", a["positive_tag"], par["tag"]), ("positive_cell", a["positive_out"], a["positive_expected"]),
              ("positive_radiation_difference", [a["positive_out"][2][i]-a["positive_out"][3][i] for i in range(4)], [2*x for x in d0])]
    failures = [dict(clause=k, actual=v, expected=e) for k, v, e in checks if v != e]
    c.equal("local_pretest_failure_witnesses", where, p["failures"], failures)


def transcripts(raw):
    rows = defaultdict(list)
    other = []
    for line in raw.decode("ascii").splitlines():
        if " {" in line:
            tag, data = line.split(" {", 1)
            rows[tag].append(decode("{" + data))
        else:
            other.append(line)
    return rows, other


def norm_gate(value):
    return "INCOMPLETE" if value in ("INCOMPLETE", "NOT_COMPLETED") else value


def norm_cut(w):
    if w is None:
        return None
    absolute = w.get("absolute_tick", w.get("absolute"))
    stage = {"full-after-exchange": "after-source-SWAP",
             "full-before-exchange": "before-source-SWAP",
             "before-SWAP": "before-source-SWAP",
             "after-SWAP": "after-source-SWAP"}.get(w["stage"], w["stage"])
    return dict(absolute=absolute, relative=absolute - 114, stage=stage)


def norm_witness(w):
    if w is None:
        return None
    out = {**norm_cut(w), "input": w.get("input"),
           "actual": w.get("actual", w.get("got", w.get("value"))),
           "expected": w.get("expected", w.get("full110"))}
    if "raw_index" in w:
        out["raw_index"] = w["raw_index"]
    return out


def compare_contacts(c, where, p, wrapper, domain):
    a = wrapper["contact_observations"]
    c.equal("contact_input_coverage", where, keys(p["computed_inputs"]), keys(a["inputs"]))
    require(keys(p["computed_inputs"]) == domain and not p["not_run_inputs"], "primary contact domain")
    require(keys(a["inputs"]) == domain and wrapper["checked"] == len(domain) and not wrapper["not_run"], "alternate contact domain")
    prows = {tuple(row["input"]): row for row in p["input_reports"]}
    require(list(prows) == domain, "primary per-input contact reports")
    acomp = {}
    for name, comp in a["components"].items():
        require(comp["checked"] == len(domain), "alternate component coverage")
        failures = {tuple(row["input"]): row["failure"] for row in comp["failure_witnesses"]}
        failed = keys(comp["failed_inputs"])
        require(set(failed) == set(failures) and comp["passed"] == len(domain) - len(failed), "alternate component inventory")
        acomp[name] = {key: failures.get(key) for key in domain}
    groups = {
        "BANK_AND_READ108": (("bank108", "read108"), ("BANK108", "READ108")),
        "READY_BUFFER_RECEIVER": (("ready_cell", "buffer109", "receiver110"), ("READY", "BUFFER109", "RECEIVER110")),
        "OLD_ARCHIVE": (("archive_reference",), ("OLD",)),
    }
    for key in domain:
        prow = prows[key]
        apass = key in keys(a["passed_inputs"])
        c.equal("contact_overall_gate_by_input", [where, key], prow["passes"], apass)
        for group, (pn, an) in groups.items():
            pf = [prow["first_failures"][name] for name in pn if prow["first_failures"][name] is not None]
            af = [acomp[name][key] for name in an if acomp[name][key] is not None]
            c.equal("contact_equivalent_conjunction_by_input", [where, key, group], not pf, not af)
            if pf or af:
                # These reports retain component-first witnesses, and components
                # group some atoms differently. Compare overlapping full values;
                # preserve unpaired evidence rather than inventing a match.
                overlap = []
                for pw in pf:
                    for aw in af:
                        pp, aa = norm_witness(pw), norm_witness(aw)
                        if pp == aa:
                            overlap.append(pp)
                if not overlap:
                    c.unresolved.append(dict(context=[where, key, group],
                        reason="Failed conjunction agrees or disagrees above; component-first witness shapes need separate interpretation.",
                        primary=pf, alternate=af))
                else:
                    for witness in overlap:
                        c.equal("contact_shared_failure_witness", [where, key, group], witness, witness)
        c.equal("contact_primary_row_consistency", [where, key], prow["passes"], not any(prow["first_failures"].values()))
    c.equal("contact_family_gate", where, p["passes"], wrapper["pass"])
    c.equal("contact_first_failing_input", where, p["first_failing_input"], wrapper["first_failing_input"])
    for pn, an in COMPONENTS.items():
        c.equal("contact_primary_component_inventory", [where, pn], p["components"][pn]["status"],
                "FAIL" if any(prows[key]["first_failures"][pn] is not None for key in domain) else "PASS")
    pcells = {}
    for row in p["receiver_cells"]:
        cut = row["tick"], row["stage"]
        require(cut not in pcells, "duplicate receiver cut")
        pcells[cut] = expand(row["cells"], "value", domain)
    require(set(pcells) == set(CUTS), "primary receiver cut coverage")
    acells = expand(a["receiver_cell_profiles"], "receiver_cells", domain)
    for key in domain:
        require([(t, s) for t, s, _ in acells[key]] == CUTS, "alternate receiver cut order")
        for t, stage, cell in acells[key]:
            c.equal("receiver_cell_by_input_and_cut", [where, key, t, stage], pcells[t, stage][key], cell)
    phase = "control" if len(domain[0]) == 3 else "second"
    pe = primary_events(p["intervening_B_events"], domain, phase, 108, 110)
    ae = expand(a["intervening_B_profiles"], "all_B_108_110", domain)
    compare_events(c, where, pe, {key: sorted(v) for key, v in ae.items()}, domain, "contact_B_events_by_input")
    c.metrics["contact_inputs"] += len(domain)
    return pcells, pe


def compare_motion(c, where, p, a, family):
    prows = {tuple(row["input"]): row for row in p["histories"]}
    arows = {tuple(row["input"]): row for row in a}
    require(len(prows) == len(p["histories"]) and len(arows) == len(a), "duplicate motion input")
    common = sorted(set(prows) & set(arows))
    if set(prows) != set(arows):
        c.format_variations.append(dict(context=where, reason="Primary prepares all original full0 states; alternate screens p sequentially.",
                                       primary_only=[list(k) for k in sorted(set(prows) - set(arows))],
                                       alternate_only=[list(k) for k in sorted(set(arows) - set(prows))]))
        for key in set(prows) - set(arows):
            c.equal("unexecuted_primary_motion_scope", [where, key], norm_cut(prows[key]["last_checked_cut"]),
                    dict(absolute=0, relative=-114, stage="full"))
    for key in common:
        pr, ar = prows[key], arows[key]
        c.equal("motion_source_identity", [where, key], pr["source_identity"], [ar["source_identity"]["p"], ar["source_identity"]["q"]])
        c.equal("motion_last_checked_cut", [where, key], norm_cut(pr["last_checked_cut"]), norm_cut(ar["last_checked"]))
        for pn, an in (("CORR0", "0"), ("CORR7", "7")):
            pw, aw = pr["first_motion"][pn], ar["first_motion"][an]
            pp, aa = norm_witness(pw), norm_witness(aw)
            if pp is not None:
                pp.pop("input", None)
            if aa is not None:
                aa.pop("input", None)
            c.equal("motion_first_witness_by_input_and_slot", [where, key, pn], pp, aa)
            c.equal("motion_disposition", [where, key, pn], "MOVED" if pw is not None else "NO_MOVEMENT_OBSERVED", ar["disposition"][an])
            if family == "crossed":
                inherited = ar["inherited_first_motion"][an]
                c.equal("motion_inherited_marker", [where, key, pn],
                        bool(pw is not None and pw["inherited"]), inherited is not None)
        if family == "actual":
            c.equal("motion_observed_cut_count", [where, key], pr["own_checked_cuts"], ar["cuts_checked_in_this_scan"])
        else:
            c.equal("motion_inherited_boundary", [where, key], pr["inherited_through_relative"], ar["branch_relative"])
            c.equal("motion_explicit_swap_observation_count", [where, key], pr["own_checked_cuts"] + 1, ar["cuts_checked_in_this_scan"])
            c.format_variations.append(dict(context=[where, key],
                primary_own_checked_cuts=pr["own_checked_cuts"], alternate_own_checked_cuts=ar["cuts_checked_in_this_scan"],
                reason="Alternate explicitly observes the material-only bank SWAP107; primary inherits full107 and observes108..110. Difference is exactly one checked boundary."))
        c.metrics["motion_histories_compared"] += 1


DRAIN_CLAUSES = (
    ("drain_neighbor_at_full110", 183, "D7_FULL110"),
    ("drain_post_C111_material_unchanged", 156, "POSTC111_MATERIAL_R0"),
    ("drain_post_C111_material_unchanged", 157, "POSTC111_MATERIAL_R1"),
    ("drain_post_C111_CLK_unchanged", 158, "POSTC111_CLK"),
    ("drain_post_C111_CORR", 159, "POSTC111_CORR"),
    ("drain_B111_idle", None, "B111_IDLE"),
    ("drain_full111_material_unchanged", 156, "FULL111_MATERIAL_R0"),
    ("drain_full111_material_unchanged", 157, "FULL111_MATERIAL_R1"),
)


def drain_alternate_values(row, parameters):
    before, mid, full = (row[n] for n in ("receiver_full110", "receiver_postC111", "receiver_full111"))
    corr = [x + y for x, y in zip(parameters["rplus"], [1, 0, -1, 0])] if row["a"] else parameters["b"]
    return ((row["corr_pair_full110"][1], parameters["D"]),
            (mid[0], before[0]), (mid[1], before[1]), (mid[2], before[2]),
            (mid[3], corr), (row["receiver_B111"], 0), (full[0], before[0]), (full[1], before[1]))


def compare_drain(c, where, p, a, domain, parameters, astate110, astate111, budget):
    require(keys(p["computed_inputs"]) == domain and keys(row["input"] for row in a["inputs"]) == domain,
            "drain complete input domain")
    c.equal("drain_family_gate", where, p["passes"], a["pass"])
    c.equal("drain_first_family_failure", where, norm_witness(p["first_failure"]), norm_witness(a["first_failure"]))
    active110 = expand(astate110["active_accounts"], "account", domain)
    active111 = expand(astate111["active_accounts"], "account", domain)
    for pr, ar in zip(p["input_reports"], a["inputs"]):
        key = tuple(pr["input"])
        c.equal("drain_input_order", [where, key], pr["input"], ar["input"])
        c.equal("drain_effective_donor", [where, key], pr["a"], ar["a"])
        require([(row["clause"], row["raw_index"]) for row in pr["checks"]] == [(n, i) for n, i, _ in DRAIN_CLAUSES], "drain clause order")
        avals = drain_alternate_values(ar, parameters)
        for check, (_, _, an), (got, expected) in zip(pr["checks"], DRAIN_CLAUSES, avals):
            c.equal("drain_clause_gate", [where, key, an], check["passes"], ar["clauses"][an])
            c.equal("drain_clause_actual", [where, key, an], check["actual"], got)
            c.equal("drain_clause_expected", [where, key, an], check["expected"], expected)
            c.equal("drain_clause_internal_predicate", [where, key, an], ar["clauses"][an], got == expected)
        c.equal("drain_input_gate", [where, key], pr["passes"], ar["pass"])
        c.equal("drain_input_conjunction", [where, key], ar["pass"], all(ar["clauses"].values()))
        c.equal("drain_input_first_witness", [where, key], norm_witness(pr["first_failure"]), norm_witness(ar["first_failure"]))
        hp = pr["horizontal_pair"]
        for pn, an in (("full110", "corr_pair_full110"), ("post_C111", "corr_pair_postC111"),
                       ("difference", "pair_difference"), ("admitted", "pair_admitted"),
                       ("account_before", "pair_account_before"), ("account_after", "pair_account_after")):
            c.equal("drain_horizontal_pair", [where, key, pn], hp[pn], ar[an])
        c.equal("drain_pair_conserved_account", [where, key], ar["pair_account_before"], ar["pair_account_after"])
        c.equal("drain_admission_from_printed_difference", [where, key], ar["pair_admitted"], all(x % 2 == 0 for x in ar["pair_difference"]))
        for pn, an in (("full110", "receiver_full110"), ("post_C111", "receiver_postC111"), ("full111", "receiver_full111")):
            c.equal("drain_complete_receiver_cell", [where, key, pn], pr["receiver_cells"][pn], ar[an])
        c.equal("drain_vertical_full110_pair", [where, key], [pr["vertical_full110"][n] for n in ("row2", "row3")], ar["vertical_full110"])
        c.equal("drain_B111_tag", [where, key], pr["B111_tag"], ar["receiver_B111"])
        c.equal("drain_B111_archive_receiver_events", [where, key],
                [[111] + event for event in pr["B111_events"] if event[0] in (5, 6, 7)], ar["receiver_archive_B111"])
        for cut, active in (("full110", active110[key]), ("post_C111", active110[key]), ("full111", active111[key])):
            c.equal("drain_active_conserved_account", [where, key, cut], pr["active_accounts"][cut], active)
            c.equal("drain_complete_compound_account", [where, key, cut], pr["complete_accounts"][cut], budget)
        c.metrics["drain_inputs_compared"] += 1


def compare_resources(c, pc, ac, contract, budget, control_budget=None):
    psources = {row["root"]: row for row in contract["source_reserves"]}
    asources = {row["q"]: row for row in ac["incoming_source_stocks"]}
    require(set(psources) == set(asources) == set(range(5)), "source stock input domain")
    for q in range(5):
        c.equal("source_stock_values", q, psources[q]["incoming"], asources[q]["values"])
        c.equal("source_stock_account", q, psources[q]["account"], asources[q]["account"])
    if "initial" not in pc:
        return
    outgoing_values = expand(pc["initial"]["outgoing_radiation"], "values", ACTUAL)
    outgoing_accounts = expand(pc["initial"]["outgoing_radiation"], "account", ACTUAL)
    inventories = {}
    for family in ("actual", "crossed"):
        rows = ac.get(family + "_retained_reserves", [])
        inventories[family] = {}
        for row in rows:
            key = tuple(row["input"])
            reserves = {r["role"]: r for r in row["reserves"]}
            require(len(reserves) == len(row["reserves"]), "duplicate reserve role")
            inventories[family][key] = reserves
            rad = reserves["initial-radiation-out"]
            require(rad["type"] == "R", "outgoing radiation reserve type")
            c.equal("outgoing_radiation_values", [family, key], outgoing_values[key[:2]], rad["values"])
            c.equal("outgoing_radiation_account", [family, key], outgoing_accounts[key[:2]], rad["account"])
            source = reserves["source-out"]
            require(source["type"] == "M", "outgoing source reserve type")
            if pc["gates"]["SOURCE_BOUNDARY"] == "PASS":
                c.equal("outgoing_source_values", [family, key], psources[key[0]]["incoming"], source["values"])
                c.equal("outgoing_source_account", [family, key], psources[key[0]]["account"], source["account"])
            target_budget = budget if family == "actual" else control_budget
            c.equal("retained_reserve_compound_budget", [family, key], target_budget, row["compound_account"])
            state_report = ac.get(family + "110")
            if state_report is not None:
                active = expand(state_report["active_accounts"], "account", keys(state_report["inputs"]))[key]
                c.equal("printed_stock_active_complete_account", [family, key], target_budget,
                        add_accounts(active, *(r["account"] for r in row["reserves"])))
            c.metrics["typed_reserve_values_checked"] += len(rad["values"]) + len(source["values"])
    if control_budget is not None:
        donors = pc["controlled_stock"]["donor_stock"]
        astocks = ac["incoming_donor_stocks"]
        require([row["a"] for row in astocks] == [0, 1], "donor stock order")
        for a, row in enumerate(astocks):
            c.equal("incoming_donor_values", a, donors[a], row["values"])
        c.equal("incoming_donor_combined_account", "both", pc["controlled_stock"]["incoming_donor_account"],
                add_accounts(*(row["account"] for row in astocks)))
        for key, reserves in inventories["crossed"].items():
            other = 1 - key[2]
            require(reserves["donor0"]["type"] == reserves["donor1"]["type"] == "M", "donor reserve types")
            c.equal("unselected_donor_retained_values", key, donors[other], reserves["donor" + str(other)]["values"])
            c.equal("unselected_donor_retained_account", key, astocks[other]["account"], reserves["donor" + str(other)]["account"])
        c.equal("crossed_added_stock_account", "all", control_budget,
                add_accounts(budget, pc["controlled_stock"]["incoming_donor_account"]))


def load_evidence(repo, output_pin, source_pin):
    get = lambda path, pin=output_pin: subprocess.check_output(["git", "-C", str(repo), "show", pin + ":" + path])
    manifest_raw = get(BASE + "OUTPUT-MANIFEST.json")
    manifest = decode(manifest_raw)
    require(manifest["source_commit"] == source_pin, "manifest source pin")
    custody = [dict(path=BASE + "OUTPUT-MANIFEST.json", bytes=len(manifest_raw), sha256=hashlib.sha256(manifest_raw).hexdigest())]
    payloads = {}
    for stream in manifest["streams"]:
        chunks, offset = [], 0
        require(stream["logical_name"] not in payloads, "duplicate logical stream")
        for part in stream["parts"]:
            require(part["path"].startswith(BASE) and ".." not in Path(part["path"]).parts, "part outside note")
            raw = get(part["path"])
            require(part["byte_offset"] == offset and part["bytes"] == len(raw), "part byte layout")
            require(hashlib.sha256(raw).hexdigest() == part["sha256"], "part SHA256")
            require(len(raw) <= 5 * 1024 * 1024, "oversized part")
            custody.append(dict(path=part["path"], bytes=len(raw), sha256=part["sha256"]))
            chunks.append(raw)
            offset += len(raw)
        payload = b"".join(chunks)
        require(len(payload) == stream["bytes"] and hashlib.sha256(payload).hexdigest() == stream["sha256"], "logical stream custody")
        if "lines" in stream:
            require(len(payload.splitlines()) == stream["lines"], "logical stream line count")
        payloads[stream["logical_name"]] = payload
    require(set(payloads) == {"EXPECTED.txt", "BREAK.txt"}, "logical stream inventory")
    sources = {}
    for name in ("verify.py", "break.py", "model.py", "PREREG.md", "REPORTING.md"):
        raw = get(BASE + name, source_pin)
        require(raw == get(BASE + name), "source changed after joint pin: " + name)
        sources[name] = hashlib.sha256(raw).hexdigest()
        custody.append(dict(path=BASE + name, bytes=len(raw), sha256=sources[name]))
    law_path = "reproduce/h3-referenced-record/verify.py"
    law = get(law_path, source_pin)
    require(law == get(law_path), "native law changed after source pin")
    sources["native"] = hashlib.sha256(law).hexdigest()
    return payloads, sources, custody, manifest


def run(repo, output_pin, source_pin):
    c = Comparison()
    payloads, sources, custody, manifest = load_evidence(repo, output_pin, source_pin)
    p, pother = transcripts(payloads["EXPECTED.txt"])
    a, aother = transcripts(payloads["BREAK.txt"])
    require(all(len(v) == 1 for v in p.values()) and all(len(v) == 1 for v in a.values()), "duplicate singleton transcript record")
    require(len(p["CANDIDATE"]) == len(a["BREAK CANDIDATE"]) == 1, "one frozen candidate required")
    require(len(aother) == 1 and aother[0].startswith("BREAK COMPLETED:"), "alternate completion line")
    contract, acustody = p["CONTRACT"][0], a["BREAK CUSTODY"][0]
    require(contract["primary_sha256"] == sources["verify.py"] and acustody["source"] == sources["break.py"], "stdout source identities")
    require(contract["native_sha256"] == sources["native"], "native law identity")
    require(keys(contract["actual_inputs"]) == ACTUAL and keys(contract["controlled_inputs"]) == CROSSED, "frozen input domains")
    for name, sha in contract["input_sha256"].items():
        require(sha == sources[name], "primary scientific input custody")
        c.equal("input_custody_crosscheck", name, sha, acustody["inputs"][name])
    for name, sha in acustody["inputs"].items():
        require(sha == sources[name], "alternate scientific input custody")
    pc, ac = p["CANDIDATE"][0], a["BREAK CANDIDATE"][0]
    pre = p["LOCAL_PRETEST"][0]
    compare_stock(c, "fixed preparation", pc["stock"], ac["stock"])
    c.equal("stock_stated_account", "nine slots", pc["stock"]["incoming_account"], pc["stock"]["stated_account"])
    compare_pretest(c, "fixed preparation", pre, ac["local_pretest"], ac["parameters"])
    for pg, ag in GATES.items():
        c.equal("candidate_gate", [pg, ag], norm_gate(pc["gates"][pg]), norm_gate(ac["gates"][ag]))
    c.equal("primary_completion_gate_inventory", "candidate", p["COMPLETE"][0]["gates"], pc["gates"])
    c.equal("alternate_completion_gate_inventory", "candidate", a["BREAK GATES"][0], ac["gates"])
    c.equal("one_candidate_completion", "count", p["COMPLETE"][0]["labels"], 1)
    if pre["passes"]:
        basis = a["BREAK BASIS"][0]
        require(len(pother) == 1 and pother[0].startswith("BASIS "), "primary reference record")
        words = pother[0].split()
        c.equal("reference121_ordered_field_hash", "reference", words[words.index("END121_SHA256") + 1], basis["reference121"])
        c.equal("reference_active_Q", "reference", int(words[words.index("FIELD_Q") + 1]), basis["accounts"][3])
        pd, ad = p["CONDITIONAL_DRAIN_AUDIT"][0], a["BREAK CONDITIONAL_DRAIN"][0]
        for bit, name in ((0, "negative"), (1, "positive")):
            row = pd["contacts"][bit]
            c.equal("conditional_pair_before", bit, row["before"], ad[name + "_pair_before"])
            c.equal("conditional_pair_after", bit, row["after"], ad[name + "_pair_after"])
            c.equal("conditional_B_tag", bit, row["B_tag"], ad[name + "_B_tag"])
        pos = pd["contacts"][1]["cell_before"]
        c.equal("conditional_radiation_difference", "positive", [x-y for x, y in zip(pos[2], pos[3])], ad["positive_radiation_difference"])
        c.equal("conditional_identity_predicates", "primary", pd["passes"], all(row["passes"] for row in pd["identities"]))
        ps, ass = pc["screen"], ac["screen"]
        c.equal("screen_overall_gate", "fixed preparation", ps["passes"], ass["pass"])
        c.equal("screen_first_failure", "fixed preparation", norm_witness(ps["first_failure"]), norm_witness(ass["failure"]))
        first_coverage = [[i, 114] for i in ass["first_inputs_complete"]]
        second_coverage = [[list(k), 107] for k in keys(ass["second_inputs_complete"])]
        if ass["failure"] is not None:
            key = ass["stopped_input"]
            if len(key) == 1:
                first_coverage.append([key[0], ass["reached_absolute"]])
            elif ass["reached_absolute"] > 114:
                second_coverage.append([key, ass["reached_absolute"] - 114])
        c.equal("screen_first_input_coverage", "all executed", ps["coverage"]["first_inputs_last_full_tick"], first_coverage)
        c.equal("screen_second_input_coverage", "all executed", ps["coverage"]["second_inputs_last_full_tick"], second_coverage)
        c.equal("screen_source_swap_count", "all executed", ps["coverage"]["source_swaps"], len(ac["actual_retained_reserves"]))
        combined = [pc["gates"][n] for n in ("ORIGINAL_WORK", "SOURCE_BOUNDARY")]
        p_original = "FAIL" if "FAIL" in combined else "PASS" if all(v == "PASS" for v in combined) else "NOT_RUN" if all(v == "NOT_RUN" for v in combined) else "INCOMPLETE"
        c.equal("original_work_and_source_gate", "combined", p_original, norm_gate(ac["gates"]["ORIGINAL_WORK"]))
        c.equal("screen_gate_inventory", "primary", pc["gates"]["SCREEN"], "PASS" if ass["pass"] else "FAIL")
        require(len(pc["initial"]["complete_accounts"]) == 1, "one initial complete budget")
        budget = pc["initial"]["complete_accounts"][0]
        ainitial = ac["initial_states"]
        if keys(ainitial["inputs"]) == ACTUAL:
            c.family("actual/full0", pc["initial"]["full0"], ainitial, ACTUAL, budget, initial=True)
        else:
            c.format_variations.append(dict(context="actual/full0", reason="Different prepared domains: opaque family hashes are deliberately not equated.",
                                           primary_inputs=pc["initial"]["full0"]["inputs"], alternate_inputs=ainitial["inputs"]))
            c.equal("initial_partial_compound_budget", "shared inputs", budget, ainitial["compound_account"])
        pactive0 = expand(pc["initial"]["full0"]["active_account_classes"], "account", ACTUAL)
        for input_p, active, compound_account in ass["initial_accounts"]:
            for q in range(5):
                c.equal("initial_active_account_by_input", [input_p, q], pactive0[input_p, q], active)
                c.equal("initial_complete_account_by_input", [input_p, q], budget, compound_account)
        if ass["pass"]:
            c.equal("screen_complete_budget", "actual", budget, ass["compound_account"])
        control_budget = None
        if "controlled_stock" in pc:
            require(len(pc["controlled_stock"]["complete_accounts"]) == 1, "one control complete budget")
            control_budget = pc["controlled_stock"]["complete_accounts"][0]
        compare_resources(c, pc, ac, contract, budget, control_budget)
        c.equal("motion_declared_D", "actual", pc["actual_first_motion"]["D"], ac["parameters"]["D"])
        compare_motion(c, "actual", pc["actual_first_motion"], ac["drain_motion_actual"], "actual")
        if "controlled_first_motion" in pc and "drain_motion_crossed" in ac:
            c.equal("motion_declared_D", "crossed", pc["controlled_first_motion"]["D"], ac["parameters"]["D"])
            compare_motion(c, "crossed", pc["controlled_first_motion"], ac["drain_motion_crossed"], "crossed")
        for family, pn, rn, domain, bgt in (("actual", "actual_contacts", "ACTUAL", ACTUAL, budget),
                                           ("crossed", "controlled_contacts", "CONTROL", CROSSED, control_budget)):
            an = family + "_contacts"
            c.equal("contact_execution_disposition", family, pn in pc, an in ac)
            if pn not in pc or an not in ac:
                continue
            pf, af = pc[pn], ac[an]
            cells, contact_events = compare_contacts(c, family, pf, af, domain)
            if family == "actual":
                for gate in ("READ108", "BUFFER109", "RECEIVER110"):
                    component = af["contact_observations"]["components"][gate]
                    observed = "FAIL" if component["failed_inputs"] else "PASS" if component["checked"] == len(domain) else "INCOMPLETE"
                    c.equal("alternate_contact_gate_inventory", gate, norm_gate(ac["gates"][gate]), observed)
            for t in (107, 110):
                c.family(family + "/full" + str(t), pf["full" + str(t)], ac[family + str(t)], domain, bgt)
            if family == "actual":
                c.equal("screen_to_contacts_field_hash", family, pc["screen"]["full107"]["ordered_field_sha256"], pf["full107"]["ordered_field_sha256"])
            has_pr = rn in pc.get("retention", {})
            has_ar = family in ac.get("retention", {})
            c.equal("retention_execution_disposition", family, has_pr, has_ar)
            if not has_pr or not has_ar:
                continue
            pr = pc["retention"][rn]
            for t in (111, 142):
                c.family(family + "/full" + str(t), pr["full" + str(t)], ac[family + str(t)], domain, bgt)
            pe = primary_events(pr["receiver_archive_B_events"], domain, "second" if family == "actual" else "control", 111, 142)
            ae = alternate_events(ac["retention_B"][family], domain)
            compare_retention(c, family, pr, ac["retention"][family], domain, cells, pe, ae)
            compare_drain(c, family, pr["DRAIN111"], ac["drain111"][family], domain, ac["parameters"],
                          ac[family + "110"], ac[family + "111"], bgt)
            c.equal("retention_final_complete_account", family, pr["final_complete_accounts"], [bgt])
            first = first_event(ae, (6,))
            expected = None if first is None else dict(input=first["input"], relative=first["relative"],
                events=[e for e in ae[tuple(first["input"])] if e[0] == first["relative"] and e[1] == 6])
            c.equal("alternate_first_receiver_event_inventory", family, expected, ac["retention_B"][family]["first_receiver_B"])
        if "drain_combined_first_failure" in pc:
            c.equal("drain_combined_first_failure", "actual before crossed", norm_witness(pc["drain_combined_first_failure"]),
                    norm_witness(ac["drain111"]["combined_first_failure"]))
    else:
        c.equal("screen_after_failed_pretest", "presence", "screen" in pc, "screen" in ac)
        require("screen" not in pc and "screen" not in ac, "trajectory after failed pretest")
    verdict = "MISMATCH" if c.mismatches else "PARTIAL" if c.unresolved else "MATCH"
    return dict(schema="h3-common-start-drain-observational-comparison-v1", status="NON-CANONICAL / NO AUTHORITY; candidate-C observational comparison",
        verdict=verdict, output_commit=output_pin, joint_source_commit=source_pin,
        comparison_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        method=dict(initial_structure_authored_before_outputs=True, completed_after_committed_outputs_available=True,
                    native_code_imported_or_executed=False, new_trajectories=0,
                    inputs="Committed Git objects; complete logical stdout reconstructed from the custody manifest.",
                    compound_hashes="Not equated because the two declared reserve encodings differ.",
                    contact_groups="Equivalent BANK/READ and READY/BUFFER/RECEIVER conjunctions; complete printed receiver cells and timed B events compared per input.",
                    event_order="Timed relations sorted by tick,x,y,tag; grouped primary output does not preserve within-tick emission order.",
                    witness_normalization="Exact cuts, labels and full values; allowed different class representatives are recorded after checking class/value-pair equality."),
        custody=custody, logical_streams=[dict(name=name, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest()) for name, raw in sorted(payloads.items())],
        category_counts={k: dict(checked=v["checked"], matched=v["matched"], mismatched=v["mismatched"]) for k, v in sorted(c.categories.items())},
        metrics=dict(sorted(c.metrics.items())), mismatches=c.mismatches, unresolved_comparisons=c.unresolved,
        allowed_witness_variations=c.variations, documented_format_variations=c.format_variations,
        class_failure_cut_census={k: dict(sorted(v.items())) for k, v in sorted(c.loss_census.items())},
        gates=dict(primary=pc["gates"], alternate=ac["gates"]), ordered_field_family_hashes=c.field_hashes,
        observed_first_losses={family: row["first_losses"] for family, row in pc.get("retention", {}).items()},
        limits=["No native rerun. Stored complete-field hashes are compared on identical declared ordered domains; unprinted fields are not reconstructed.",
                "Compound hashes have different declared serialization domains and are not equated; complete accounts and shared reserve values are compared instead.",
                "The alternate prints no separate post-C111 active-account tuple. Its printed conserved trajectory account is compared with all three primary111 account cuts; both frozen programs check the invariant at each executed cut.",
                "The selected displaced control-bank reserve is printed only by the alternate. Its complete account contribution is checked against the shared full-field/compound budget; unselected donor and all shared radiation/source values are compared literally.",
                "Primary-only full110/full142 feature tables and prefix event inventories lack complete separately printed alternate counterparts; retention first witnesses and all108..142 receiver/archive event relations are compared.",
                "Different cache and inverse-audit request counts are not equated.",
                "No scientific threshold, status, scope, or source is changed by this comparison."])


def markdown(result):
    count = sum(row["checked"] for row in result["category_counts"].values())
    lines = ["# Post-run drain transcript comparison", "", "NON-CANONICAL. NO AUTHORITY. L1. Claim #2145. Scope: candidate-C.", "",
             "**" + result["verdict"] + "**: " + str(len(result["mismatches"])) + " mismatches and " + str(len(result["unresolved_comparisons"])) + " unresolved comparisons in " + str(count) + " checks.", "",
             "The initial comparison structure was prepared from frozen source schemas before the outputs were supplied; it was completed and run after the four run captures were committed. It reads only committed Git objects and printed observations. It imports no scientific implementation and executes no native transition.", "",
             "Output commit: `" + result["output_commit"] + "`. Joint source pin: `" + result["joint_source_commit"] + "`.", "",
             "## Observed gate records", "", "| Primary gate | Recorded verdict |", "| --- | --- |"]
    lines.extend("| " + name + " | " + value + " |" for name, value in result["gates"]["primary"].items())
    lines += ["", "These verdicts are copied from the parsed output and compared with the mapped alternate gates. No successful scientific outcome is built into the report.", "",
              "## Coverage", "", "| Category | Checked | Matched | Mismatched |", "| --- | ---: | ---: | ---: |"]
    for name, values in result["category_counts"].items():
        lines.append("| " + name + " | " + " | ".join(str(values[k]) for k in ("checked", "matched", "mismatched")) + " |")
    lines += ["", "## First retained feature failures", "", "| Family | Feature | Relative tick | Stage | Kind |", "| --- | --- | ---: | --- | --- |"]
    for family, failures in result["observed_first_losses"].items():
        for feature, witness in failures.items():
            if witness is None:
                lines.append("| " + family + " | " + feature + " | | | None in the frozen horizon |")
            else:
                kind = ", ".join(witness["kind"]) if "kind" in witness else "B event" if "event" in witness else "Literal change"
                lines.append("| " + family + " | " + feature + " | " + str(witness["tick"]) + " | " + witness["stage"] + " | " + kind + " |")
    lines += ["", "## Representation differences", "",
              str(len(result["allowed_witness_variations"])) + " equivalent class-witness representative differences are recorded with both input pairs, the exact first cut and a hash of the shared full class/value pairs. Pair orientation alone is normalized.", "",
              "The alternate explicitly observes the material-only bank SWAP107 on each control. The primary inherits the checked actual full107 record and observes the six post-C/full cuts108..110. The resulting one-observation difference per control is checked and recorded; no later cut or motion witness is discarded.", "",
              "Contact component names group two checks differently: receiver CORR at full109, and the target-bank material already covered by the complete bank test. The comparison uses the corresponding complete conjunctions and separately compares every printed receiver cell and timed B event.", "",
              "## Custody and limits", ""]
    lines.extend("- " + limit for limit in result["limits"])
    lines += ["", "Reproduce this subsequent comparison from a checkout containing the output commit:", "", "```sh",
              "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3 -B notes/C-H3-COMMON-START-DRAIN-N/compare_outputs.py --output-commit " + result["output_commit"] + " --source-commit " + result["joint_source_commit"], "```", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--source-commit", default=SOURCE_PIN)
    parser.add_argument("--output-commit", required=True)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    result = run(args.repo, args.output_commit, args.source_commit)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "COMPARISON.json").write_text(json.dumps(result, indent=2, ensure_ascii=True, sort_keys=True) + "\n", encoding="ascii")
    (args.output_dir / "COMPARISON.md").write_text(markdown(result), encoding="ascii")
    print(encoded(dict(verdict=result["verdict"], comparisons=sum(x["checked"] for x in result["category_counts"].values()),
                       mismatches=len(result["mismatches"]), unresolved=len(result["unresolved_comparisons"]),
                       allowed_witness_variations=len(result["allowed_witness_variations"]), metrics=result["metrics"])))
    raise SystemExit(1 if result["mismatches"] else 2 if result["unresolved_comparisons"] else 0)


if __name__ == "__main__":
    main()

