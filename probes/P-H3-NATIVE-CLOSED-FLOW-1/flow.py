"""Exact checks for the fixed anti-periodic H3 circulation histories."""

from core import (
    J, ONE, PHI, RHO, ZERO, account, add, audit_step, blank, conj, freeze,
    h, inverse, mul, neg, power, q, scale, sub,
)


NX, NY = 4, 2
CORR = 3


def index(x, y):
    return x * NY + y


def field_for(row):
    field = blank(NX, NY)
    for x, word in enumerate(row):
        field[index(x, 0)][CORR] = word
    return freeze(field)


def anti_row(a, b):
    return a, b, neg(a), neg(b)


def half(word):
    assert all(value % 2 == 0 for value in word)
    return tuple(value // 2 for value in word)


def trace(word):
    return 5 * word[0] - sum(word)


def real_coefficients(word):
    constant, j, j_squared, j_cubed = word
    assert j == 0 and j_squared == j_cubed, word
    return constant, -j_squared


def sign(value):
    return (value > 0) - (value < 0)


def sign_at_phi(coefficients):
    a, b = coefficients
    rational = 2 * a + b
    if rational * b >= 0:
        return sign(rational + b)
    difference = rational * rational - 5 * b * b
    assert difference != 0
    return sign(rational) if difference > 0 else sign(b)


def embedding_data(word):
    a, b = real_coefficients(word)
    coefficients = ((a, b), (a + b, -b))
    return {
        "coefficients_using_principal_phi": coefficients,
        "signs": tuple(sign_at_phi(pair) for pair in coefficients),
    }


def density(field):
    return tuple(tuple(q(word) for word in cell) for cell in field)


def expected_contacts(p):
    horizontal = {
        ((x, y), ((x + 1) % NX, y), CORR)
        for x in range(p, NX, 2) for y in range(NY)
    }
    vertical = {
        ((x, y), (x, (y + 1) % NY), rail)
        for x in range(NX) for y in range(p, NY, 2) for rail in range(CORR)
    }
    return horizontal | vertical


def run_case(name, a, b, wanted_h, wanted_q, stock, expected_signs, keep_history):
    center = half(add(a, b))
    gap = half(sub(a, b))
    rotated_gap = mul(RHO, gap)
    pair_a, pair_b = add(center, rotated_gap), sub(center, rotated_gap)
    transfer_word = mul(mul(center, sub(ONE, conj(RHO))), conj(gap))
    dh = sub(h(pair_b), h(b))
    dq = q(pair_b) - q(b)
    assert dh == add(transfer_word, conj(transfer_word)) == wanted_h, name
    assert dq == trace(transfer_word) == wanted_q and dq % 5 == 0, name
    embeddings = embedding_data(dh)
    assert embeddings["signs"] == expected_signs, name

    row0 = anti_row(a, b)
    row1 = anti_row(pair_a, pair_b)
    initial = field_for(row0)
    expected_account = (ZERO, ZERO, scale(stock // 2, ONE), stock)
    assert account(initial) == expected_account, name
    complete = initial
    p = 0
    history = [{"tick": 0, "p": 0, "field": initial}] if keep_history else []
    periods = [0] * NX
    hermitian_periods = [ZERO] * NX
    complete_densities = [density(initial)]
    stage_densities = []

    for tick in range(1, 11):
        result = audit_step(complete, p, NX, NY)
        post_c = result["c"]
        afterward = result["b"]
        next_p = result["p"]
        factor = power(RHO, tick // 2)
        expected_row = row1 if tick % 2 else row0
        assert post_c == field_for(tuple(mul(factor, word) for word in expected_row)), name
        assert afterward == post_c and next_p == 1 - p, name
        assert result["tags"] == (0,) * (NX * NY), name
        assert account(post_c) == account(afterward) == expected_account, name
        assert inverse(afterward, next_p, NX, NY) == (complete, p), name
        assert ((afterward, next_p) == (initial, 0)) == (tick == 10), name

        seen = set()
        active = []
        for source, target, rail, delta_h, delta_q, admitted in result["flux"]:
            tail, head = source, target
            source, target = divmod(tail, NY), divmod(head, NY)
            edge = source, target, rail
            assert edge not in seen and admitted, (name, tick, edge)
            seen.add(edge)
            assert delta_h == sub(h(post_c[head][rail]), h(complete[head][rail]))
            assert delta_h == sub(h(complete[tail][rail]), h(post_c[tail][rail]))
            assert delta_q == q(post_c[head][rail]) - q(complete[head][rail])
            assert delta_q == q(complete[tail][rail]) - q(post_c[tail][rail])
            if rail == CORR and source[1] == 0:
                assert (delta_h, delta_q) == (wanted_h, wanted_q), (name, tick, edge)
                x = source[0]
                periods[x] += delta_q
                hermitian_periods[x] = add(hermitian_periods[x], delta_h)
                active.append((source, target, delta_h, delta_q))
            else:
                assert (delta_h, delta_q) == (ZERO, 0), (name, tick, edge)
        assert seen == expected_contacts(p) and len(active) == 2, name
        complete_densities.append(density(afterward))
        stage_densities.append(density(post_c))
        if keep_history:
            history.append({
                "tick": tick,
                "old_p": p,
                "post_c": post_c,
                "field": afterward,
                "p": next_p,
                "row_zero_current": active,
                "tags": result["tags"],
            })
        complete, p = afterward, next_p

    assert periods == [5 * wanted_q] * NX, name
    assert hermitian_periods == [scale(5, wanted_h)] * NX, name
    reversed_field, reversed_p = complete, p
    for _ in range(10):
        reversed_field, reversed_p = inverse(reversed_field, reversed_p, NX, NY)
    assert (reversed_field, reversed_p) == (initial, 0), name

    result = {
        "preparation": name,
        "a_b": (a, b),
        "account_qm_qr_qh_q": expected_account,
        "period_including_matching_bit": 10,
        "scalar_current_per_active_row_zero_bond": dq,
        "hermitian_current_per_active_row_zero_bond": dh,
        "hermitian_current_embeddings": embeddings,
        "hermitian_winding_by_bond": hermitian_periods,
        "scalar_winding_by_bond": periods,
        "scalar_winding_at_seam": periods[-1],
        "hermitian_winding_at_seam": hermitian_periods[-1],
    }
    if keep_history:
        result["trajectory"] = history
    return result, complete_densities, stage_densities


def audit():
    d = sub(ONE, RHO)
    rho_squared = power(RHO, 2)
    positive = add(scale(2, ONE), PHI)
    trace_blind = sub(ONE, scale(2, PHI))
    profiles = (
        ("FWD", scale(2, ONE), ZERO, positive, 5, (1, 1)),
        ("REV", ZERO, scale(2, ONE), neg(positive), -5, (-1, -1)),
        ("ZERO", add(ONE, rho_squared), sub(ONE, rho_squared), ZERO, 0, (0, 0)),
        ("DENSITY_ALIAS", J, neg(d), neg(positive), -5, (-1, -1)),
        ("TRACE_BLIND", J, d, trace_blind, 0, (-1, 1)),
    )
    fixed = {}
    complete_read = {}
    stage_read = {}
    for name, a, b, expected_h, expected_q, expected_signs in profiles:
        details, complete, stages = run_case(name, a, b, expected_h, expected_q, 16,
                                            expected_signs, keep_history=True)
        fixed[name], complete_read[name], stage_read[name] = details, complete, stages

    assert complete_read["ZERO"][::2] == complete_read["DENSITY_ALIAS"][::2]
    assert complete_read["ZERO"] != complete_read["DENSITY_ALIAS"]
    assert fixed["ZERO"]["scalar_winding_at_seam"] != fixed["DENSITY_ALIAS"]["scalar_winding_at_seam"]
    assert complete_read["ZERO"] == complete_read["TRACE_BLIND"]
    assert stage_read["ZERO"] == stage_read["TRACE_BLIND"]
    assert fixed["ZERO"]["hermitian_winding_at_seam"] != fixed["TRACE_BLIND"]["hermitian_winding_at_seam"]

    family = []
    for n in range(-3, 4):
        details, _, _ = run_case(f"n={n}", scale(1 + n, ONE), scale(1 - n, ONE),
                                 scale(n, positive), 5 * n, 8 * (n * n + 1),
                                 (sign(n), sign(n)), keep_history=False)
        family.append(details)
    return {
        "scope": "L1; unchanged H3 on the fixed 4 by 2 torus; native account current",
        "fixed_equal_stock_cases": fixed,
        "zero_and_density_alias_equal_even_tick_scalar_rail_densities": True,
        "zero_and_trace_blind_equal_all_stage_scalar_rail_densities": True,
        "trace_quantization_family_n_minus3_to_3": family,
    }
