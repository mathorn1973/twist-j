#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Post-run observational comparison of the two frozen #2143 transcripts.

This program reads committed Git blobs, JSON and integers only. It does not
import either scientific program, evaluate the native update law, construct
new candidates, or rerun a trajectory. It was written after both transcripts
were available; it is not another blinded scientific implementation.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess


OUTPUT_PIN = "ac50eff03fa1dce9dc7d66e333a119853f76bdc6"
SOURCE_PIN = "04665d8fff34c6d6ce8b61c5cbfc2ee8e6539538"
BASE = "notes/C-H3-COMMON-START-LINK-N/"
PRIMARY_SHA = "ca5d289e41ac5db352daa43c551144439a0b0fe3faef0ad0c7922a4f24115904"
ALTERNATE_SHA = "b6f88c98985e538c21730382af03df7e4227a84460a66203380966eed8d1c922"
PRIMARY_SOURCE_SHA = "9716e697462b5f1c4a9c8677d95be32c422904f5d9618b3fe944912d73f15a2d"
ALTERNATE_SOURCE_SHA = "41f5086593aea9e46a24705dc1d2d4541a6589503d5879c5842b636bb47aaf7e"
ACTUAL = list(product(range(5), repeat=2))
CROSSED = list(product(range(5), range(5), range(2)))
LABELS = list(product(("TAIL", "RING"), (1, 2), range(1, 9), range(5)))
CUTS = [(107, "full")] + [(t, s) for t in range(108, 111) for s in ("post-C", "full")]
COMPONENTS = {"archive_reference": "OLD", "bank108": "BANK108",
              "buffer109": "BUFFER109", "read108": "READ108",
              "ready_cell": "READY", "receiver110": "RECEIVER110"}
GATES = {"LOCAL_DISCRIMINATOR": "LOCAL_PRETEST", "ORIGINAL_WORK": "ORIGINAL_WORK",
         "BANK_ARCHIVE107": "BANK_ARCHIVE107", "ACTUAL_WRITE": "ACTUAL_WRITE",
         "CROSSED_WRITE": "CROSSED_WRITE", "LOCAL32": "LOCAL32", "SUM32": "SUM32"}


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


def compare_contacts(c, where, p, a, domain, diagnostic=False, pretest=None):
    required = {"OLD", "BANK108", "READ108"} if diagnostic else set(COMPONENTS.values())
    require(keys(p["computed_inputs"]) == domain and not p["not_run_inputs"], where + ": truncated contacts")
    require(keys(a["inputs"]) == domain and set(a["components"]) == required, where + ": contact domain")
    c.equal("contact_input_coverage", where, keys(p["computed_inputs"]), keys(a["inputs"]))
    # The committed run has no contact failure. Fail closed if a changed output
    # requests unsupported clause-name normalization across different check layouts.
    require(not p["input_reports"] and not a["failed_inputs"], where + ": unexpected contact failure schema")
    require(keys(a["passed_inputs"]) == domain, where + ": pass coverage")
    c.equal("contact_overall_gate", where, p["passes"], True)
    for pn, an in COMPONENTS.items():
        pc = p["components"][pn]
        if an not in required:
            require(pc == {"status": "NOT_REQUIRED", "first_failure": None}, "A_ONLY extra receiver assumption")
            continue
        ac = a["components"][an]
        require(ac["checked"] == len(domain) and ac["passed"] == len(domain), "contact component coverage")
        require(not ac["failed_inputs"] and not ac["failure_witnesses"], "unexpected alternate contact witness")
        for key in domain:
            c.equal("contact_component_gate_by_input", [where, key, an], pc["status"], "PASS")
            c.equal("contact_component_failure_by_input", [where, key, an], pc["first_failure"], None)
    pcells = {}
    for row in p["receiver_cells"]:
        cut = row["tick"], row["stage"]
        require(cut not in pcells, "duplicate primary receiver cut")
        pcells[cut] = expand(row["cells"], "value", domain)
    require(set(pcells) == set(CUTS), "receiver cut coverage")
    acells = expand(a["receiver_cell_profiles"], "receiver_cells", domain)
    for key in domain:
        require([(t, s) for t, s, _ in acells[key]] == CUTS, "alternate receiver cut order")
        for t, stage, cell in acells[key]:
            c.equal("receiver_cell_by_input_and_cut", [where, key, t, stage], pcells[t, stage][key], cell)
        if pretest is not None:
            bit = key[2] if len(key) == 3 else int(key[1] == 1)
            branch = pretest["positive" if bit else "negative"]
            c.equal("observed_receiver_matches_pretest_input", [where, key], pcells[110, "post-C"][key], branch["before"])
            c.equal("observed_receiver_matches_pretest_output", [where, key], pcells[110, "full"][key], branch["after"])
    phase = "control" if len(domain[0]) == 3 else "second"
    pe = primary_events(p["intervening_B_events"], domain, phase, 108, 110)
    ae = expand(a["intervening_B_profiles"], "all_B_108_110", domain)
    require(all(len({tuple(x) for x in rows}) == len(rows) for rows in ae.values()), "duplicate contact event")
    compare_events(c, where, pe, {k: sorted(v) for k, v in ae.items()}, domain, "contact_B_events_by_input")
    c.metrics["contact_inputs"] += len(domain)
    return pcells, pe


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


def run(repo):
    c = Comparison()
    get = lambda name, pin=OUTPUT_PIN: subprocess.check_output(["git", "-C", str(repo), "show", pin + ":" + BASE + name])
    manifest_raw = get("OUTPUT-MANIFEST.json")
    manifest = decode(manifest_raw)
    require(manifest["source_commit"] == SOURCE_PIN, "wrong source pin")
    custody = [dict(path="OUTPUT-MANIFEST.json", bytes=len(manifest_raw), sha256=hashlib.sha256(manifest_raw).hexdigest())]
    # Manifest shape is frozen here. Only line-aligned byte concatenation is used.
    payloads = {}
    for stream in manifest["streams"]:
        chunks = []
        offset = 0
        for part in stream["parts"]:
            data = get(part["path"])
            require(part["byte_offset"] == offset and len(data) == part["bytes"], "part offset/size mismatch")
            require(hashlib.sha256(data).hexdigest() == part["sha256"], "part SHA mismatch")
            require(len(data.splitlines()) == part["last_line"] - part["first_line"] + 1, "part line count")
            custody.append(dict(path=part["path"], bytes=len(data), sha256=part["sha256"]))
            offset += len(data)
            chunks.append(data)
        raw = b"".join(chunks)
        require(len(raw) == stream["bytes"] and len(raw.splitlines()) == stream["lines"], "stream shape")
        require(hashlib.sha256(raw).hexdigest() == stream["sha256"], "stream SHA mismatch")
        payloads[stream["logical_name"]] = raw
    primary, alternate = payloads["EXPECTED.txt"], payloads["BREAK.txt"]
    require(hashlib.sha256(primary).hexdigest() == PRIMARY_SHA, "unexpected primary transcript")
    require(hashlib.sha256(alternate).hexdigest() == ALTERNATE_SHA, "unexpected alternate transcript")
    for name, sha in (("verify.py", PRIMARY_SOURCE_SHA), ("break.py", ALTERNATE_SOURCE_SHA)):
        source = get(name, SOURCE_PIN)
        require(source == get(name), "scientific source changed after joint pin")
        require(hashlib.sha256(source).hexdigest() == sha, "source SHA mismatch")
        custody.append(dict(path=name, bytes=len(source), sha256=sha))
    p, pother = transcripts(primary)
    a, aother = transcripts(alternate)
    require(len(p["CANDIDATE"]) == 160 and len(p["LOCAL_PRETEST"]) == 80 and len(a["BREAK LABEL"]) == 160, "census size")
    require(all(len(v) == 1 for k, v in p.items() if k not in ("CANDIDATE", "LOCAL_PRETEST")), "duplicate singleton primary record")
    require(all(len(v) == 1 for k, v in a.items() if k != "BREAK LABEL"), "duplicate singleton alternate record")
    require(len(pother) == 1 and pother[0].startswith("BASIS "), "primary trailer/prefix")
    require(len(aother) == 1 and aother[0].startswith("BREAK PASS:"), "alternate completion")
    contract = p["CONTRACT"][0]
    require(contract["primary_sha256"] == PRIMARY_SOURCE_SHA and a["BREAK CUSTODY"][0]["source"] == ALTERNATE_SOURCE_SHA, "transcript source identity")
    require(keys(contract["actual_inputs"]) == ACTUAL and keys(contract["controlled_inputs"]) == CROSSED, "contract input order")
    for name, sha in contract["input_sha256"].items():
        require(hashlib.sha256(get(name)).hexdigest() == sha, "contract input pin: " + name)
        c.equal("input_custody_crosscheck", name, sha, a["BREAK CUSTODY"][0]["inputs"][name])
    for name, sha in a["BREAK CUSTODY"][0]["inputs"].items():
        require(hashlib.sha256(get(name)).hexdigest() == sha, "alternate input pin: " + name)
    basis = a["BREAK BASIS"][0]
    require("END121_SHA256 " + basis["reference121"] in pother[0], "reference121 digest mismatch")
    c.metrics["reference121_ordered_field_hash_matches"] = 1
    residues = [[v["p"], s["row"], s["residue_mod_eta"]] for v in p["VALUATION_AUDIT"][0]["initial"] for s in v["slots"]]
    c.equal("valuation_initial_residues", "all30", residues, a["BREAK VALUATION"][0]["initial_quotient_residues"])
    c.equal("valuation_old_receiver_exclusion", "all40targets", len(p["VALUATION_AUDIT"][0]["old_receiver_excluded"]) == 40,
            a["BREAK VALUATION"][0]["old_uniform_receiver_excluded"])
    pcs, acs = p["CANDIDATE"], a["BREAK LABEL"]
    c.equal("label_order", "primary/alternate", [tuple(v["label"]) for v in pcs], [tuple(v["label"]) for v in acs])
    require([tuple(v["label"]) for v in pcs] == LABELS, "wrong preregistered label order")
    pretests = {tuple(v["label"]): v for v in p["LOCAL_PRETEST"]}
    require(list(pretests) == list(product((1, 2), range(1, 9), range(5))), "pretest order")
    gates_report = []
    for pc, ac in zip(pcs, acs):
        label = pc["label"]
        where = ":".join(map(str, label))
        pre = pretests[tuple(pc["local_pretest"])]
        require(pc["local_pretest"] == label[1:], "pretest reference label")
        compare_stock(c, where, pc["stock"], ac["stock"])
        compare_pretest(c, where, pre, ac["local_pretest"], ac["parameters"])
        for pg, ag in GATES.items():
            c.equal("candidate_gate", [where, pg], pc["gates"][pg], ac["gates"][ag])
        alternate_screen = ac.get("screen")
        screened = "NOT_RUN" if alternate_screen is None else "PASS" if alternate_screen["pass"] else "FAIL"
        c.equal("source_boundary_gate", where, pc["gates"]["SOURCE_BOUNDARY"], screened)
        c.equal("screen_selected_gate", where, pc["gates"]["SCREEN"], screened)
        for component, primary_component in (("READ108", "read108"), ("BUFFER109", "buffer109"), ("RECEIVER110", "receiver110")):
            projected = pc.get("actual_contacts", {}).get("components", {}).get(primary_component, {}).get("status", "NOT_RUN")
            c.equal("contact_gate_projection", [where, component], projected, ac["gates"][component])
        gates_report.append(dict(label=label, primary=pc["gates"], alternate=ac["gates"]))
        if not pre["passes"]:
            require(set(pc) == {"label", "local_pretest", "stock", "gates"}, "rejected primary label advanced")
            require(all(v == "NOT_RUN" for k, v in pc["gates"].items() if k != "LOCAL_DISCRIMINATOR"), "rejected primary gate advanced")
            require("screen" not in ac and all(v == "NOT_RUN" for k, v in ac["gates"].items() if k != "LOCAL_PRETEST"), "rejected alternate label advanced")
            continue
        ps, ass = pc["screen"], ac["screen"]
        c.equal("screen_first_failure", where, ps["first_failure"], ass["failure"])
        c.equal("screen_overall_gate", where, ps["passes"], ass["pass"])
        require(ps["passes"] and ass["pass"], "fixed transcripts have an unexpected early prefix stop")
        c.equal("screen_first_input_coverage", where, ps["coverage"]["first_inputs_last_full_tick"], [[i, 114] for i in ass["first_inputs_complete"]])
        c.equal("screen_second_input_coverage", where, ps["coverage"]["second_inputs_last_full_tick"], [[list(k), 107] for k in keys(ass["second_inputs_complete"])])
        require(keys(ass["original_second_inputs_complete"]) == ACTUAL and ps["coverage"]["source_swaps"] == 25, "original/source coverage")
        require(all(v is None for v in ps["component_first_failures"].values()), "hidden screen component failure")
        require(len(pc["initial"]["complete_accounts"]) == 1, "noncommon initial compound account")
        budget = pc["initial"]["complete_accounts"][0]
        c.equal("initial_complete_budget", where, budget, ass["compound_account"])
        c.family(where + "/actual/full0", pc["initial"]["full0"], ac["initial_states"], ACTUAL, budget, initial=True)
        pactive0 = expand(pc["initial"]["full0"]["active_account_classes"], "account", ACTUAL)
        require([r[0] for r in ass["initial_accounts"]] == list(range(5)), "initial account p coverage")
        for input_p, active, compound in ass["initial_accounts"]:
            for q in range(5):
                c.equal("active_account_by_input", [where, "full0", [input_p, q]], pactive0[input_p, q], active)
                c.equal("initial_budget_by_preparation", [where, input_p, q], budget, compound)
        control_budget = pc["controlled_stock"]["complete_accounts"]
        require(len(control_budget) == 1, "noncommon crossed compound account")
        control_budget = control_budget[0]
        c.equal("controlled_complete_budget", where, control_budget, ac["crossed_contacts"]["compound_account"])
        c.equal("controlled_added_stock_account", where, control_budget, add_accounts(budget, pc["controlled_stock"]["incoming_donor_account"]))
        require(ps["full107"] == pc["actual_contacts"]["full107"], "screen/contact state disagreement")
        for family, pn, rn, domain, bgt in (("actual", "actual_contacts", "ACTUAL", ACTUAL, budget),
                                           ("crossed", "controlled_contacts", "CONTROL", CROSSED, control_budget)):
            pf, af = pc[pn], ac[family + "_contacts"]
            c.equal("contact_wrapper_pass", [where, family], pf["passes"], af["pass"])
            require(af["checked"] == len(domain) and not af["not_run"], "alternate contact wrapper coverage")
            cells, contact_events = compare_contacts(c, where + "/" + family, pf, af["contact_observations"], domain, pretest=pre)
            for t in (107, 110, 142):
                pstate = pf["full" + str(t)] if t != 142 else pc["retention"][rn]["full142"]
                c.family(where + "/" + family + "/full" + str(t), pstate, ac[family + str(t)], domain, bgt)
            pr = pc["retention"][rn]
            pe = primary_events(pr["receiver_archive_B_events"], domain, "second" if family == "actual" else "control", 111, 142)
            ae = alternate_events(ac["retention_B"][family], domain)
            compare_retention(c, where + "/" + family, pr, ac["retention"][family], domain, cells, pe, ae)
            first = first_event(ae, (6,))
            printed = ac["retention_B"][family]["first_receiver_B"]
            expected = None if first is None else dict(input=first["input"], relative=first["relative"],
                events=[e for e in ae[tuple(first["input"])] if e[0] == first["relative"] and e[1] == 6])
            c.equal("alternate_first_receiver_event_inventory", [where, family], expected, printed)

    # Reconstruct each selection from the complete ordered label records.
    census = p["CENSUS"][0]
    for gate, observed in census.items():
        selected = [row["label"] for row in pcs if row["gates"][gate] == "PASS"]
        c.equal("primary_census_record", gate, observed, dict(count=len(selected), first=selected[0] if selected else None, labels=selected))
    selection = a["BREAK SELECT"][0]
    for gate in selection["counts"]:
        counts = dict(Counter(row["gates"][gate] for row in acs))
        selected = [row["label"] for row in acs if row["gates"][gate] == "PASS"]
        c.equal("alternate_census_record", gate, selection["counts"][gate], counts)
        c.equal("alternate_selected_label", gate, selection["selected"][gate], selected[0] if selected else None)
    for pg, ag in GATES.items():
        c.equal("cross_program_selected_label", pg, census[pg]["first"], selection["selected"][ag])
    c.equal("primary_completion_verdict_inventory", "all160", p["COMPLETE"][0]["verdicts"], [dict(label=r["label"], gates=r["gates"]) for r in pcs])

    # A_ONLY is a diagnostic, outside the160-label candidate selection.
    po, ao = p["A_ONLY"][0], a["BREAK A_ONLY"][0]
    require(po["diagnostic_only"] and ao["diagnostic_only"] and not po["eligible_for_candidate_selection"] and po["no_new_receiver_target"], "A_ONLY scope")
    require(ao["receiver_assumption"] == "none; no new g, receiver tag, or receiver target values", "alternate A_ONLY target assumption")
    compare_stock(c, "A_ONLY", po["stock"], ao["stock"])
    for name, an in (("original_work", "original_work_failure"), ("bank_archive", "bank_archive107_failure"), ("source_boundary", "source_boundary_failure")):
        c.equal("A_ONLY_screen_component_failure", name, po["original_screen"]["component_first_failures"][name], ao[an])
    budget = po["initial"]["complete_accounts"][0]
    require(len(po["initial"]["complete_accounts"]) == 1, "A_ONLY compound budget")
    c.family("A_ONLY/actual/full0", po["initial"]["full0"], ao["initial_states"], ACTUAL, budget, initial=True)
    cells, ce = compare_contacts(c, "A_ONLY/actual", po["read_and_cell_observations"], ao["contact_observations"], ACTUAL, diagnostic=True)
    require([s["relative"] for s in ao["states"]] == [107, 110, 142], "A_ONLY state cuts")
    for state in ao["states"]:
        t = state["relative"]
        ps = po["read_and_cell_observations"]["full" + str(t)] if t != 142 else po["retention_diagnostics"]["full142"]
        c.family("A_ONLY/actual/full" + str(t), ps, state, ACTUAL, budget)
    require(po["original_screen"]["full107"] == po["read_and_cell_observations"]["full107"], "A_ONLY107 consistency")
    prefix = po["original_screen"]["prefix_receiver_archive_B"]
    first = primary_events(prefix, ACTUAL, "first", 1, 114, (6,))
    altfirst = dict(ao["first_absolute_receiver_B"])
    require(sorted(altfirst) == list(range(5)), "A_ONLY first event p coverage")
    for key in ACTUAL:
        c.equal("A_ONLY_first_interval_receiver_events", key, first[key], altfirst[key[0]])
    before = primary_events(prefix, ACTUAL, "second", 1, 107)
    after = primary_events(po["retention_diagnostics"]["receiver_archive_B_events"], ACTUAL, "second", 111, 142)
    all_second = {key: sorted(before[key] + [e for e in ce[key] if e[1] in (5, 6, 7)] + after[key]) for key in ACTUAL}
    alt_second = alternate_events(ao["second_receiver_archive_B"], ACTUAL)
    compare_events(c, "A_ONLY/full1..142", all_second, alt_second, ACTUAL, "A_ONLY_all_second_interval_archive_receiver_events")
    alternate_after = {k: [e for e in v if e[0] >= 111] for k, v in alt_second.items()}
    compare_retention(c, "A_ONLY/actual", po["retention_diagnostics"], ao["retention_observations"], ACTUAL, cells, after, alternate_after)
    result = dict(schema="h3-common-start-observational-comparison-v1", status="NON-CANONICAL candidate-C; observational comparison only",
        verdict="MATCH" if not c.mismatches else "MISMATCH", output_commit=OUTPUT_PIN, joint_source_commit=SOURCE_PIN,
        comparison_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        method=dict(authored_after_transcripts_available=True, native_code_imported_or_executed=False,
                    new_trajectories=0, inputs="Committed Git objects only; exact primary part concatenation",
                    compound_hashes="Not compared: declared serialization domains differ",
                    event_order="All timed event relations expanded per input and sorted by tick,x,y,tag; printed primary groups do not preserve within-tick emission order",
                    witness_normalization="Cut, kind, input labels and full nested values; pair orientation ignored. Different input representatives recorded only after exact class/value-pair equality."),
        custody=custody, logical_streams=[dict(name="EXPECTED.txt", bytes=len(primary), sha256=PRIMARY_SHA), dict(name="BREAK.txt", bytes=len(alternate), sha256=ALTERNATE_SHA)],
        category_counts={k: dict(checked=v["checked"], matched=v["matched"], mismatched=v["mismatched"]) for k, v in sorted(c.categories.items())},
        metrics=dict(sorted(c.metrics.items())), mismatches=c.mismatches, allowed_witness_variations=c.variations,
        class_failure_cut_census={k: dict(sorted(v.items())) for k, v in sorted(c.loss_census.items())},
        label_gates=gates_report, ordered_field_family_hashes=c.field_hashes,
        selection=dict(primary=census, alternate=selection),
        limits=["No native rerun; equality of stored digests is checked, not recomputed from unprinted full fields.",
                "Primary-only feature tables, complete outgoing radiation inventories and donor slot inventories have no separately printed alternate counterpart. Shared supplied stock manifests, complete stock accounts, all reported active/compound accounts, and full ordered field digests are compared.",
                "A_ONLY full0 has no separately printed alternate active account; its compound account and field-family digest are compared.",
                "Primary A_ONLY first-interval archive-column events have no alternate counterpart; first-interval receiver events and all second-interval receiver/archive events are compared.",
                "Different internal cache and inverse-audit request counts are not equated.",
                "This report adds no status promotion or unlimited-time retention claim."])
    return result


def markdown(result):
    counts = result["category_counts"]
    lines = ["# Post-run transcript comparison", "", "NON-CANONICAL. NO AUTHORITY. L1. Claim #2143. Scope: candidate-C.", "",
        "**" + result["verdict"] + "**: " + str(len(result["mismatches"])) + " mismatches in the comparisons below.", "",
        "The comparison was authored after both frozen transcripts were available. It reads only committed Git objects; it does not import either scientific program or execute a trajectory.", "",
        "Output commit: `" + OUTPUT_PIN + "`. Joint scientific source pin: `" + SOURCE_PIN + "`.", "",
        "## Exact comparison counts", "", "| Category | Checked | Matched | Mismatched |", "| --- | ---: | ---: | ---: |"]
    for name, values in counts.items():
        lines.append("| " + name + " | " + " | ".join(str(values[k]) for k in ("checked", "matched", "mismatched")) + " |")
    lines += ["", "## Scientific observations", "",
        "The complete160-label order agrees. Six labels fail the local discriminator;154 pass the original-work screen, source boundary, actual native write and all50 crossed controls. No label passes LOCAL32 or SUM32.", "",
        "The crossed S6 donor classes already split at full110. The local donor classes and joint classes collide at full111. These failure cuts, kinds and exact values agree. The old-only class split occurs at full127.", "",
        str(len(result["allowed_witness_variations"])) + " class witnesses choose different same-class input representatives. Every case is listed in COMPARISON.json with both input pairs, the cut, kind and a digest of the exact shared class/value pairs. The primary keeps the first representative; the alternate keeps the latest representative. Pair orientation alone is normalized and is not counted as a different representative.", "",
        "A_ONLY retains its diagnostic status and all25 inputs. Its full0/107/110/142 field digests, compound accounts, shared active accounts, all contact cells/components/events, first-interval receiver events, complete second-interval receiver/archive events and retention failures agree. A_ONLY has no local two-class write at110.", "",
        "## Custody and scope", "",
        "The primary logical stdout is reconstructed by concatenating the two manifest parts with no inserted bytes. All part sizes, offsets, line counts and hashes, both full-stream hashes and both frozen scientific source hashes are checked. The primary's split-file storage is the already documented post-run layout deviation; the bytes remain unchanged.", "",
        "Compound state hashes are deliberately excluded because the two programs declare different reserve serialization formats. Complete compound accounts are compared per input instead. Full ordered field-family hashes use the same declared compact JSON domain.", ""]
    lines += ["- " + limit for limit in result["limits"]]
    lines += ["", "Reproduce this observational comparison from a checkout containing the output commit:", "", "```sh", "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3 -B notes/C-H3-COMMON-START-LINK-N/compare_outputs.py", "```", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    result = run(args.repo)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "COMPARISON.json").write_text(json.dumps(result, indent=2, ensure_ascii=True, sort_keys=True) + "\n", encoding="ascii")
    (args.output_dir / "COMPARISON.md").write_text(markdown(result), encoding="ascii")
    print(encoded(dict(verdict=result["verdict"], category_counts=result["category_counts"], metrics=result["metrics"],
                       mismatches=len(result["mismatches"]), allowed_witness_variations=len(result["allowed_witness_variations"]))))
    raise SystemExit(0 if not result["mismatches"] else 1)


if __name__ == "__main__":
    main()
