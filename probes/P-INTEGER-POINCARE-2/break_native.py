#!/usr/bin/env python3
"""Blind fixed-word countercheck from Lane D preregistration and Canon formulas."""

from collections import Counter, deque
import json


ZERO = (0,) * 6
UNITS = tuple(tuple(int(i == j) for i in range(6)) for j in range(6))
FRAME = (ZERO, *UNITS)
KLEIN = ((0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0))


def native(letter, point):
    p1, p4, p1p, p4p, q, r = point
    match letter:
        case "a":
            value = (p4, p1, p4p, p1p, q, r)
        case "b":
            value = (-p1p, -p4p, -p1, -p4, -q, -r)
        case "c":
            value = (-p1p + 2, -p4p + 1 + r, -p1 + 2, -p4 + 1 - r, 1 - q, -r)
        case "d":
            value = (2 - p1, 1 - p4, 3 - p1p, 4 - p4p, 1 - q, 1 - r)
        case "e":
            value = (2 - p1, 1 - p4, 3 - p1p, 4 - p4p, 2 - q, 1 - r)
        case _:
            raise ValueError(letter)
    return tuple(x % 5 for x in value)


def apply_letter(letter, frame):
    return tuple(native(letter, point) for point in frame)


def letter_word(word):
    """Use group multiplication order, with the rightmost letter acting first."""
    frame = FRAME
    for letter in reversed(word):
        frame = apply_letter(letter, frame)
    return frame


def recurrent_frames():
    known = {FRAME}
    pending = deque((FRAME,))
    while pending:
        current = pending.popleft()
        for letter in "bde":
            following = apply_letter(letter, current)
            if following not in known:
                known.add(following)
                assert len(known) < 101, "recurrent closure reached the fixed cap"
                pending.append(following)
    return known


def columns(frame):
    origin, *images = frame
    return tuple(
        tuple((value - shift) % 5 for value, shift in zip(image, origin, strict=True))
        for image in images
    )


def interpolate(frame, point):
    origin = frame[0]
    weights = (1 - sum(point), *point)
    return tuple(
        sum(weight * sample[j] for weight, sample in zip(weights, frame, strict=True)) % 5
        for j in range(len(origin))
    )


def order(frame, group_order):
    result = FRAME
    for exponent in range(1, group_order + 1):
        result = tuple(interpolate(frame, point) for point in result)
        if result == FRAME:
            return exponent
    raise AssertionError("order exceeds the computed group order")


def enclosure(frame):
    p1, p4, p1p, p4p, q, r = columns(frame)
    p_columns = (p1, p4, p1p, p4p)
    assert all(column[4:] == (0, 0) for column in p_columns)
    assert q[:4] == (0, 0, 0, 0) and q[5] == 0
    delta = q[4]
    assert delta in (1, 4) and r[4:] == (0, delta)
    choices = [
        (epsilon, permutation)
        for epsilon in (1, 4)
        for permutation in KLEIN
        if all(
            column[:4] == tuple(epsilon * int(i == j) for i in range(4))
            for column, j in zip(p_columns, permutation, strict=True)
        )
    ]
    assert len(choices) == 1, ("piston block outside enclosure", frame)
    epsilon, permutation = choices[0]
    return {"epsilon": epsilon, "permutation": permutation, "delta": delta,
            "alpha": r[:4], "translation": frame[0]}


def compose_diagonal(left, right):
    epsilon_left, perm_left, delta_left = left
    epsilon_right, perm_right, delta_right = right
    return (epsilon_left * epsilon_right % 5,
            tuple(perm_left[i] for i in perm_right),
            delta_left * delta_right % 5)


def diagonal_group(definitions):
    steps = [(item["epsilon"], item["permutation"], item["delta"])
             for item in definitions.values()]
    identity = (1, KLEIN[0], 1)
    known = {identity}
    pending = deque((identity,))
    while pending:
        for_step = pending.popleft()
        for step in steps:
            result = compose_diagonal(step, for_step)
            if result not in known:
                known.add(result)
                pending.append(result)
    return known


def audit():
    for letter in "abcde":
        assert letter_word(letter * 2) == FRAME, ("not an involution", letter)
    group = recurrent_frames()
    assert len(group) == 100
    linear_fibers = Counter(columns(frame) for frame in group)
    assert len(linear_fibers) == 4
    translations = {frame[0] for frame in group if columns(frame) == UNITS}
    assert translations == {(0, 0, 0, 0, q, r) for q in range(5) for r in range(5)}

    commutators = {}
    for x, y, expected in (("d", "e", (3, 0)), ("b", "d", (3, 3)), ("b", "e", (1, 3))):
        frame = letter_word(x + y + x + y)
        assert columns(frame) == UNITS
        assert frame[0] == (0, 0, 0, 0, *expected), (x, y, frame[0])
        commutators[x + y] = frame[0]
    orders = Counter(order(frame, len(group)) for frame in group)
    assert 3 not in orders
    assert all(len(group) % exponent == 0 for exponent in orders)

    definitions = {letter: enclosure(letter_word(letter)) for letter in "abcde"}
    diagonals = diagonal_group(definitions)
    assert len(diagonals) == 8
    assert all(epsilon == delta for epsilon, _, delta in diagonals)
    assert all(compose_diagonal(left, right) == compose_diagonal(right, left)
               for left in diagonals for right in diagonals)
    return {
        "recurrent_order": len(group),
        "recurrent_linear_part_fiber_sizes": sorted(linear_fibers.values()),
        "recurrent_fiber_translations": len(translations),
        "recurrent_element_order_histogram": dict(orders),
        "recurrent_commutator_translations": commutators,
        "all_five_generator_enclosure_data": definitions,
        "all_five_generated_diagonal_order": len(diagonals),
        "all_five_generated_diagonal_abelian": True,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))
