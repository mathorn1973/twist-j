#!/usr/bin/env python3
"""Fresh result-exposed verifier proposal. Do not run before public pin."""
from hashlib import sha256
from math import gcd, isqrt

LIMIT = 100_000
DIRECT = 1_000
ONE = (1, 0, 0, 0)
J = (1, 0, 1, 0)
Z = (0, 1, 0, 0)
I2 = (1, 0, 0, 1)
A = (0, 1, 1, 1)


def require(condition, *witness):
    if not condition:
        raise AssertionError(witness)


def primes_below(n):
    flags = bytearray(b'\x01') * n
    flags[:2] = b'\x00\x00'
    for q in range(2, isqrt(n - 1) + 1):
        if flags[q]:
            flags[q*q:n:q] = bytes(len(range(q*q, n, q)))
    return [q for q in range(2, n) if flags[q]]


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def distinct_factors(n):
    require(n >= 1, 'positive factor input', n)
    factors = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors.append(n)
    return factors


def mul4(a, b, p):
    # First convolve in the five-element cyclic group, then eliminate x^4.
    c = [0]*5
    for i, ai in enumerate(a):
        for k, bk in enumerate(b):
            c[(i+k) % 5] += ai*bk
    return tuple((c[i] - c[4]) % p for i in range(4))


def add4(a, b, p):
    return tuple((x+y) % p for x, y in zip(a, b))


def neg4(a, p):
    return tuple(-x % p for x in a)


def mul2(a, b, p):
    w, x, y, z = a
    f, g, h, k = b
    return ((w*f+x*h) % p, (w*g+x*k) % p,
            (y*f+z*h) % p, (y*g+z*k) % p)


def power(a, n, one, mul, p):
    require(n >= 0, 'nonnegative exponent', n)
    acc = one
    while n:
        if n & 1:
            acc = mul(acc, a, p)
        n >>= 1
        if n:
            a = mul(a, a, p)
    return acc


def exact_order(a, bound, one, mul, p):
    # A bound is a certified multiple, not a claimed order.
    require(power(a, bound, one, mul, p) == one,
            'invalid order multiple', p, a, bound)
    result = bound
    for q in distinct_factors(bound):
        while result % q == 0 and power(a, result//q, one, mul, p) == one:
            result //= q
    require(power(a, result, one, mul, p) == one,
            'order does not return', p, a, result)
    for q in distinct_factors(result):
        require(power(a, result//q, one, mul, p) != one,
                'order is not least', p, a, result, q)
    return result


def first_return(a, bound, one, mul, p):
    y = one
    for n in range(1, bound + 1):
        y = mul(y, a, p)
        if y == one:
            return n
    raise AssertionError(('first return missing', p, a, bound))


def phi4(p):
    return (0, 0, p-1, p-1)


def check_inert(p):
    phi = phi4(p)
    minus_one = neg4(ONE, p)
    bound = 2*(p+1)
    M = (p+1)*(p*p+1)
    require(p % 5 in (2, 3), 'inert domain', p)
    require(power(Z, 5, ONE, mul4, p) == ONE and Z != ONE,
            'torsion order', p)
    require(mul4(J, phi, p) == Z, 'J phi = j', p)
    require(mul4(phi, phi, p) == add4(phi, ONE, p) and phi != ONE,
            'golden relation', p)
    require(power(phi, p, ONE, mul4, p) == add4(ONE, neg4(phi, p), p),
            'A Frobenius', p)
    require(power(phi, p+1, ONE, mul4, p) == minus_one, 'A sign', p)
    pi = exact_order(A, bound, I2, mul2, p)
    pi4 = exact_order(phi, bound, ONE, mul4, p)
    require(pi == pi4 and bound % pi == 0, 'A Pisano orders', p, pi, pi4)
    require(gcd(5, pi) == 1, 'B coprimality', p, pi)
    # The quartic J order starts from the inherited norm-kernel bound only.
    k = exact_order(J, M, ONE, mul4, p)
    require(k == 5*pi, 'B J order', p, k, pi)
    norm_product = ONE
    conjugate = J
    for _ in range(4):
        norm_product = mul4(norm_product, conjugate, p)
        conjugate = power(conjugate, p, ONE, mul4, p)
    require(conjugate == J and norm_product == ONE
            and power(J, M, ONE, mul4, p) == ONE, 'norm', p)
    i = bound//pi
    require(M % k == 0 and 10*(M//k) == (p*p+1)*i,
            'index identity', p, pi, k, i)
    if p == 2:
        require((pi, i, k, M//k) == (3, 2, 15, 1), 'D binary', p)
    else:
        require(i % 2 == 1 and gcd(5, i) == 1 and (p*p+1) % 10 == 0,
                'C odd index', p, i)
        require(M//k == ((p*p+1)//10)*i, 'C factorization', p)
    if p == 3:
        require((pi, i, k, M//k) == (8, 1, 40, 1), 'D ternary', p)
    require((k == M) == (p in (2, 3)), 'E attainment', p, k, M)
    if p < DIRECT:
        require(first_return(phi, bound, ONE, mul4, p) == pi,
                'direct phi return', p)
        require(first_return(J, bound*5, ONE, mul4, p) == k,
                'direct J return', p)
        require(first_return(A, bound, I2, mul2, p) == pi,
                'direct matrix return', p)
        for a in range(1, 5):
            ja = add4(ONE, power(Z, a, ONE, mul4, p), p)
            conjugate_order = exact_order(ja, M, ONE, mul4, p)
            require(conjugate_order == k,
                    'Galois no-exponent-selection', p, a, conjugate_order, k)
    return pi, i, k, M


def main():
    primes = primes_below(LIMIT)
    small_sieve = [p for p in primes if p < DIRECT]
    small_trial = [p for p in range(2, DIRECT) if trial_prime(p)]
    require(small_sieve == small_trial, 'prime coverage', small_sieve, small_trial)
    inert = [p for p in primes if p % 5 in (2, 3)]
    require(inert[:2] == [2, 3], 'boundary coverage')
    full = []
    direct_count = 0
    anchors = {}
    sum_pi = sum_k = 0
    table_digest = sha256()
    for p in inert:
        pi, i, k, M = check_inert(p)
        sum_pi += pi
        sum_k += k
        table_digest.update(f'{p} {pi} {k}\n'.encode('ascii'))
        if k == M:
            full.append(p)
        if p < DIRECT:
            direct_count += 1
        if p in (2, 3):
            anchors[p] = (pi, i, k, M)
    require(full == [2, 3], 'full group census in audit', full)
    require(anchors[2][1] % 2 == 0, 'reject odd i at two')
    p = 11
    pi11 = first_return(A, p*p-1, I2, mul2, p)
    k11 = first_return(J, p*p-1, ONE, mul4, p)
    require((pi11, k11) == (10, 10) and k11 != 5*pi11,
            'reject unrestricted k = 5*pi at p=11', pi11, k11)
    p = 3
    M3 = (p+1)*(p*p+1)
    require(power(Z, M3, ONE, mul4, p) == ONE
            and first_return(Z, 5, ONE, mul4, p) == 5 < M3,
            'reject norm-one implies generator')
    require(power(phi4(3), 4, ONE, mul4, 3) == neg4(ONE, 3) != ONE,
            'reject plus sign at three')
    print('P-J-INERT-NORM-ORDER-1')
    print('G01 PASS exact prime coverage below', LIMIT, 'inert', len(inert))
    print('G02 PASS cyclotomic and golden identities; Frobenius and signed norm')
    print('G03 PASS Pisano period in two representations; five coprime')
    print('G04 PASS independent quartic J orders; residue norm by two routes')
    print('G05 PASS odd index and exact integer factorization; binary exception')
    print('G06 PASS p=2 pi=3 i=2 J=15; p=3 pi=8 i=1 J=40')
    print('G07 PASS full norm-one group attained exactly at 2,3 in audit')
    print('G08 PASS direct first returns and conjugate orders', direct_count)
    print('G09 PASS scope controls p=2, p=3, p=11')
    print(f'DATA sum_pi={sum_pi} sum_k={sum_k} table_sha256={table_digest.hexdigest()}')
    print('VERIFY RESULT 9/9 ALL PASS')


if __name__ == '__main__':
    main()
