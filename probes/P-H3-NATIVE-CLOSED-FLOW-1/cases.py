# SPDX-License-Identifier: Apache-2.0
"""Frozen preparations, independent of successful target matching."""

from core import ZERO, ONE, RHO, J, INVJ, add, sub, neg, scale, power, blank, freeze

COUPLED_CEILING = 32768


def row_field(a, b):
    field = blank(4, 2)
    for x, word in enumerate((a, b, neg(a), neg(b))):
        field[2*x][3] = word
    return freeze(field)


def checker_field(nx, ny, k, relative=False):
    field = blank(nx, ny)
    mark = power(RHO, k)
    for x in range(nx):
        for y in range(ny):
            sign = 1 if (x+y) % 2 == 0 else -1
            f = scale(sign, J) if relative else add(ONE, scale(sign, mark))
            field[x*ny+y] = [ONE, neg(ONE), f, neg(f)]
    return freeze(field)


def memory_field(offset):
    field = blank(4, 2)
    for x, coefficient in enumerate((offset+1, offset-1, offset+1, offset)):
        field[2*x][3] = scale(coefficient, ONE)
    return freeze(field)


def roster():
    cases = []
    def put(key, field, p, nx, ny, ceiling):
        cases.append({'key': key, 'field': field, 'p': p, 'nx': nx, 'ny': ny,
                      'max_ticks': ceiling})
    delta = sub(ONE, RHO)
    rho2 = power(RHO, 2)
    profiles = (('FORWARD', scale(2, ONE), ZERO),
                ('REVERSE', ZERO, scale(2, ONE)),
                ('ZERO', add(ONE, rho2), sub(ONE, rho2)),
                ('DENSITY_ALIAS', J, neg(delta)),
                ('TRACE_BLIND', J, delta))
    for name, a, b in profiles:
        put('flow_'+name, row_field(a, b), 0, 4, 2, 10)
    for n in range(-3, 4):
        put('flow_n_'+str(n), row_field(scale(1+n, ONE), scale(1-n, ONE)), 0, 4, 2, 10)
    for nx, ny in ((2, 2), (4, 4)):
        for k in range(5):
            put(f'phase_{nx}x{ny}_k{k}', checker_field(nx, ny, k), 0, nx, ny, 18)
        put(f'relative_{nx}x{ny}', checker_field(nx, ny, 0, True), 0, nx, ny, 10)
    for offset in (0, 1):
        for p in (0, 1):
            put(f'memory_offset{offset}_p{p}', memory_field(offset), p, 4, 2, 18)
    product = [list(cell) for cell in row_field(scale(2, ONE), ZERO)]
    for x, coefficient in enumerate((2, 0, 2, 1)):
        product[2*x+1][3] = scale(coefficient, ONE)
    put('product', freeze(product), 0, 4, 2, 90)
    for dname, d in (('J', J), ('INVJ', INVJ)):
        for sign_name, a, b in profiles[:2]:
            field = [list(cell) for cell in row_field(a, b)]
            for cell in field:
                cell[0], cell[1] = d, neg(d)
            put('coupled_'+dname+'_'+sign_name, freeze(field), 0, 4, 2, COUPLED_CEILING)
    return cases
