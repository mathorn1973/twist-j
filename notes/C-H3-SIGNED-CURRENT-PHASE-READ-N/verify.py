"""Verify the frozen one-word read using the public H3 dynamics verbatim."""

import hashlib
import importlib.util
import itertools
import sys
from collections import Counter
from pathlib import Path


root = Path(__file__).resolve().parents[2]
source = root / "reproduce/h3-referenced-record/verify.py"
expected_hash = "4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd"
if hashlib.sha256(source.read_bytes()).hexdigest() != expected_hash:
    raise ValueError("H3 source differs from the frozen kernel")
spec = importlib.util.spec_from_file_location("public_h3", source)
h3 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = h3
spec.loader.exec_module(h3)

D = h3.sub(h3.ONE, h3.RHO)
J2 = h3.mul(h3.J, h3.J)
v = h3.sub(h3.ONE, J2)
bias = h3.mul(h3.scale(-1, h3.add(h3.ONE, J2)), D)
phases = [h3.ONE]
for _ in range(4):
    phases.append(h3.mul(phases[-1], h3.RHO))
height = 4
signs = (-1, 0, 1)
matter_sites = ((0, 1), (3, 2), (5, 2))
wave_sites = ((1, 0), (2, 2), (3, 3), (5, 3), (6, 2))


def require(test, name):
    if not test:
        raise ValueError(name)


def prepare(sign, phase, control):
    field = [h3.ZERO] * (h3.NX * height * 4)
    matter_factor = -1 if control == "mirror" else 1
    if control != "no-bias":
        field[1] = h3.scale(matter_factor, bias)
    for i, (x, y) in enumerate(matter_sites):
        a = signs[(signs.index(sign) + i) % len(signs)]
        for rail in (0, 1):
            field[h3.index(height, x, y, rail)] = h3.scale(2 * a * matter_factor, v)
    for i, (x, y) in enumerate(wave_sites):
        if i == 0 and control == "no-wave":
            continue
        wave = h3.mul(h3.J, phases[(phase + i) % 5])
        field[h3.index(height, x, y, 3)] = h3.scale(-4, wave)
    return tuple(field)


def ledger(field):
    matter = h3.ring_sum(word for i, word in enumerate(field) if i % 4 < 2)
    radiation = h3.ring_sum(word for i, word in enumerate(field) if i % 4 >= 2)
    quadratic = h3.ring_sum(h3.h(word) for word in field)
    return matter, radiation, quadratic, h3.scalar_account(quadratic)


def trajectory(initial):
    cuts = [initial]
    events = []
    account = ledger(initial)
    for bit in (0, 1):
        middle = h3.transport(cuts[-1], height, bit)
        final, tags = h3.collide(middle, height)
        require(ledger(middle) == ledger(final) == account, "ledger at a native cut")
        undo_b, _ = h3.collide(final, height)
        undo_c = h3.transport(undo_b, height, bit, backward=True)
        require(undo_b == middle and undo_c == cuts[-1], "reverse at a native cut")
        cuts.extend((middle, final))
        events.append(tags)
    return cuts, events


def predicted_word(sign, phase):
    factor = {1: h3.add(h3.J, h3.ONE), 0: h3.scale(2, h3.J),
              -1: h3.mul(h3.J, h3.add(h3.J, h3.ONE))}[sign]
    return h3.scale(-1, h3.mul(factor, h3.mul(D, phases[phase])))


def residue(word):
    return tuple(x % 2 for x in word)


def radiation(field):
    return tuple(word for i, word in enumerate(field) if i % 4 >= 2)


def run():
    labels = tuple(itertools.product(signs, range(5)))
    decoder = {predicted_word(s, k): (-s, k) for s, k in labels}
    require(len(decoder) == 15, "alias in fixed decoder")
    out = {}
    accounts = {}
    waves = set()
    next_site = set()
    unbiassed = {}
    for s, k in labels:
        for control in ("baseline", "no-wave", "no-bias", "mirror"):
            initial = prepare(s, k, control)
            cuts, events = trajectory(initial)
            accounts[s, k, control] = ledger(initial)
            first = cuts[2][3]
            if control == "baseline":
                reference_cuts, reference_events = cuts, events
                incoming = cuts[1][0]
                current = incoming[3] - incoming[1]
                expected_intake = h3.scale(s, h3.mul(D, v))
                require(incoming == expected_intake and current == -s, "signed intake")
                tag = next((t for x, y, t in events[0] if (x, y) == (0, 0)), 0)
                require(tag == {1: 1, 0: 0, -1: 2}[s], "receiver branch")
                require(decoder.get(first) == (current, k), "wrong blind output")
                far = cuts[3][h3.index(height, 7, 0, 3)]
                expected_far = (h3.scale(-1, h3.mul(h3.J, h3.mul(h3.mul(D, D), phases[k])))
                                if s == 0 else h3.ZERO)
                require(far == expected_far, "downstream pickup")
                next_site.add(far)
                out[s, k] = current, tag, first, far
            elif control == "no-wave":
                waves.add(first)
            elif control == "no-bias":
                unbiassed[s, k] = first
            else:
                require(events == reference_events, "global matter reversal branch change")
                require(all(radiation(a) == radiation(b) for a, b in zip(cuts, reference_cuts)),
                        "global matter reversal radiation change")
    require(waves == {h3.ZERO}, "read with no incident wave")
    require(all(unbiassed[1, k] == unbiassed[-1, k] for k in range(5)), "bias deletion")
    require(len({accounts[s, k, "baseline"] for s, k in labels}) == 1, "unequal funding")
    require(len(next_site) == 6, "downstream output count")
    multiplicity = Counter(residue(word) for word in decoder)
    bins = list(itertools.product((0, 1), repeat=4))
    require(max(multiplicity[r] for r in bins) == 5, "one-edge parity bound")
    require(len({h3.transport_pair(h3.ZERO, word, False)[0] for word in decoder}) == 6,
            "sharpness at blank neighbour")
    print("s\tk\tcurrent\tbranch\treceiver_CORR_tick1\tblank_CORR_tick2_post_C")
    for (s, k), (current, tag, word, far) in out.items():
        print(s, k, current, tag, word, far, sep="\t")
    print("s\tshell_H_of_receiver_CORR\tQ_CORR")
    for s in signs:
        shell, = {h3.h(out[s, k][2]) for k in range(5)}
        q_corr = h3.scalar_account(shell)
        require(q_corr == 20 - 5 * s, "scalar corollary of the registered shells")
        print(s, shell, q_corr, sep="\t")
    print("control\tM,U,H,Q (distinct initial ledgers, lexicographically ordered)")
    for control in ("baseline", "no-wave", "no-bias", "mirror"):
        for account in sorted({accounts[s, k, control] for s, k in labels}):
            print(control, account, sep="\t")
    print("residue_j_basis\tcompatible_codewords")
    for r in bins:
        print("".join(map(str, r)), multiplicity[r], sep="\t")
    print("PASS 15 joint symbols, 45 control preparations, 6 downstream outputs.")


if __name__ == "__main__":
    run()
