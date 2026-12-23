"""Certified odd-quadrupole resonances on vacuum and hidden-shell backgrounds.

Every disk has integer centre coordinates and radius in units of 2^-190.
All divisions round outwards; isqrt supplies exact integer square roots.
"""

from math import comb, isqrt

P = 190
S = 1 << P


def ceildiv(a, b):
    return -((-a) // b)


def upper_root(a):
    return 0 if not a else isqrt(a - 1) + 1


class Ball:
    __slots__ = ("x", "y", "e")

    def __init__(self, x=0, y=0, e=0):
        self.x = x
        self.y = y
        self.e = e

    def __neg__(self):
        return Ball(-self.x, -self.y, self.e)

    def __add__(a, b):
        if isinstance(b, int):
            return Ball(a.x + b * S, a.y, a.e)
        return Ball(a.x + b.x, a.y + b.y, a.e + b.e)

    __radd__ = __add__

    def __sub__(a, b):
        if isinstance(b, int):
            return Ball(a.x - b * S, a.y, a.e)
        return Ball(a.x - b.x, a.y - b.y, a.e + b.e)

    def __rsub__(a, b):
        return -a + b

    def __mul__(a, b):
        if isinstance(b, int):
            return Ball(a.x * b, a.y * b, a.e * abs(b))
        rr = ceildiv(a.e * b.e + a.center_upper() * b.e + b.center_upper() * a.e, S)
        xn = a.x * b.x - a.y * b.y
        yn = a.x * b.y + a.y * b.x
        return Ball(xn // S, yn // S, rr + (xn % S != 0) + (yn % S != 0))

    __rmul__ = __mul__

    def __truediv__(a, b):
        if isinstance(b, int):
            if b < 0:
                return (-a) / (-b)
            return Ball(
                a.x // b, a.y // b, ceildiv(a.e, b) + (a.x % b != 0) + (a.y % b != 0)
            )
        den = b.x * b.x + b.y * b.y
        low = b.lower()
        if low <= 0:
            raise ValueError("zero in denominator disk")
        xn = (a.x * b.x + a.y * b.y) * S
        yn = (a.y * b.x - a.x * b.y) * S
        x, y = xn // den, yn // den
        rounding = (xn % den != 0) + (yn % den != 0)
        qabs = upper_root(x * x + y * y) + rounding
        return Ball(x, y, rounding + ceildiv(a.e * S + qabs * b.e, low))

    def __rtruediv__(a, b):
        return integer(b) / a

    def __pow__(a, n):
        if n < 0:
            return 1 / (a ** (-n))
        if n == 0:
            return integer(1)
        if n == 1:
            return a
        half = a ** (n // 2)
        out = half * half
        return out if not n % 2 else out * a

    def center_upper(a):
        return upper_root(a.x * a.x + a.y * a.y)

    def upper(a):
        return a.center_upper() + a.e

    def lower(a):
        return max(0, isqrt(a.x * a.x + a.y * a.y) - a.e)

    def mid(a):
        return Ball(a.x, a.y)

    def inflate(a, r):
        return Ball(a.x, a.y, a.e + r)

    def re(a):
        return Ball(a.x, 0, a.e)

    def hi(a):
        return a.x + a.e

    def lo(a):
        return a.x - a.e


def integer(x):
    return Ball(x * S)


def rat(n, d):
    return integer(n) / d


def upper(x):
    return Ball(x.upper())


def lower(x):
    return Ball(x.lower())


def sqrt_real(a):
    assert not a.y and a.lo() > 0
    l = isqrt(a.lo() * S)
    h = upper_root(a.hi() * S)
    c = (l + h) // 2
    return Ball(c, 0, h - c)


I = Ball(0, S)
ONE = integer(1)
ZERO = Ball()


def principal_root(w):
    # Recover a dyadic central approximation; the residual encloses every input.
    assert abs(w.y) > w.e
    u = w.mid()
    norm = Ball(u.center_upper(), 0, 1)
    re = sqrt_real((norm + Ball(u.x)) / 2)
    im = sqrt_real((norm - Ball(u.x)) / 2)
    c = Ball(re.x, (1 if u.y >= 0 else -1) * im.x)
    assert c.x > 0
    return c.inflate(ceildiv((w - c * c).upper() * S, c.x))


def tail_disk(z):
    """Simultaneously certify every backwards ratio disk for n >= 1600."""
    rho = -2 * I * z
    A = principal_root(2 * rho)
    T = rat(1, 40)
    t = (T / 2).inflate((T / 2).upper())
    u = 1 / sqrt_real(1 + t * t)
    E = -u * u / (1 + u) + u * (2 + 2 * rho + (1 + 2 * rho) * t * t)
    d2 = 6 * rho
    d4 = 8 * rho * rho + 2 * rho + 2
    c4 = 4 * rho * rho - 4
    residual = A * (d2 - E + d4 * t * t) + t * (A * A * E + c4 - d4)
    B = upper(1 + 2 * rho)
    aa = A.re()
    A2 = upper(A) ** 2 / 2
    K = 8
    margin = (
        (A * (1 + t * t * E)).re()
        + aa
        + (d2.re() - A2 - K - B) * t
        + B * aa * t * t
        + (d4.re() - B * (A2 + K)) * t**3
    )
    assert residual.upper() < K * margin.lo()
    bound = (
        1 - upper(d2) * T * T - upper(d4) * T**4 - upper(A) * T * (1 + T * T * upper(E))
    )
    assert (
        bound.lo() > ((1 + B * T * T) * K * T * T).hi()
        and ((K + A2) * T).hi() < aa.lo() // 2
    )
    return (1 - A * T).inflate(rat(K, 1600).upper())


def cf(z):
    rho = -2 * I * z
    r = tail_disk(z)
    for n in range(1599, 0, -1):
        a = (n + 1) * (n + 1 + 2 * rho)
        b = 2 * n * n + (8 * rho + 2) * n + 8 * rho * rho + 4 * rho + 3
        g = (n + 2 * rho) ** 2 - 4
        d = b - a * r.mid()
        low = d.lower() - ceildiv(a.upper() * r.e, S)
        assert low > 0
        center = (g / d).mid()
        e = ceildiv(
            (g - center * d).upper() * S + ceildiv(center.upper() * a.upper() * r.e, S),
            low,
        )
        r = center.inflate(e)
    return (1 + 2 * rho) * r - (8 * rho * rho + 4 * rho + 3)


def horizon(R, m, z):
    """Horizon-ingoing optical derivative from a locally regular power series."""
    u = 1 - 2 * m / R
    c = -4 * I * m * z
    cut = 80
    g = rat(5, 2)
    assert c.upper() < 2 * S and (g * u).upper() < S
    t = rat(1, cut)
    assert ((2 + 2 * t + 3 * t * t + 1 / g) / (1 - t * t)).hi() < g.lo()
    p = ONE
    prev = ZERO
    y = ONE
    dy = ZERO
    power = ONE
    for n in range(cut):
        pn = ((2 * n * n + 2 * n + 3) * p + (4 - n * n) * prev) / (
            (n + 1) * (n + 1 + c)
        )
        dy += (n + 1) * pn * power
        power *= u
        y += pn * power
        prev, p = p, pn
    bound = Ball(max(p.upper(), (g * prev).upper()))
    v = g * u
    err = bound * upper(power) * v / (1 - v)
    de = bound * upper(power) / u * (cut * v / (1 - v) + v / (1 - v) ** 2)
    py = y.inflate(err.upper())
    pdy = dy.inflate(de.upper())
    return -I * z + u * (1 - u) ** 2 * pdy / (2 * m * py)


def poly(c, k):
    return [comb(k, j) * c ** (k - j) for j in range(k + 1)] + [ZERO] * (4 - k)


def transfer(r, h, z, deg=32):
    d0 = Ball(r.lower() - 3 * h.upper())
    d2 = Ball((r - 2).lower() - 3 * h.upper())
    assert min(d0.x, d2.x) > 0
    af = 1 + 2 / d2
    ag = 6 / d0**2 + 6 / d0**3 + upper(z) ** 2 * af
    # exp(x) <= 3^ceil(x) for x>=0; integer majorant only.
    ceiling = ceildiv(3 * h.upper() * max(af.hi(), ag.hi()), S * S)
    omitted = ceildiv(S * 3**ceiling, 2 * 3**deg)
    r4 = poly(r, 4)
    d = [x - 2 * y for x, y in zip(r4, poly(r, 3))]
    b = [
        6 * (x - 3 * y + 2 * v) - z * z * w
        for x, y, v, w in zip(poly(r, 2), poly(r, 1), poly(r, 0), r4)
    ]
    p = [(ONE, ZERO, ZERO, ONE)]
    total = list(p[0])
    power = ONE
    for n in range(deg):
        v = [ZERO, ZERO, ZERO, ZERO]
        for j in range(min(4, n) + 1):
            t = p[n - j]
            v[0] += r4[j] * t[2]
            v[1] += r4[j] * t[3]
            v[2] += b[j] * t[0]
            v[3] += b[j] * t[1]
        for j in range(1, min(4, n + 1) + 1):
            k = n + 1 - j
            if k:
                for i in range(4):
                    v[i] -= k * d[j] * p[k][i]
        den = (n + 1) * d[0]
        nxt = tuple(w / den for w in v)
        p.append(nxt)
        power *= h
        total = [a + w * power for a, w in zip(total, nxt)]
    return [v.inflate(omitted) for v in total]


def outgoing(R, z):
    """Outgoing optical derivative along the rotated radial contour."""
    Y = 32
    r = 4 + I * Y
    ball = rat(1, 50)
    speed = 1 + rat(2, Y)
    damp = 2 * (z.re() - 2 * upper(z) / Y)
    vmax = 6 * speed * (1 + rat(1, Y)) / (Y**2)
    assert damp.lo() > 0 and (speed * (vmax + ball**2) / damp).hi() < ball.lo()
    assert (2 * speed * ball / damp).hi() < S
    c = (I * z).mid()
    e = (I * z).e + ball.upper()
    for step in [-I / 2] * 56 + [-I / 8] * 32 + [(R - 4) / 8] * 8:
        A, B, C, D = transfer(r, step, z)
        den = A + B * c
        low = den.lower() - ceildiv(B.upper() * e, S)
        assert low > 0
        v = (C + D * c) / den
        e = v.e + ceildiv(e * S * S, den.lower() * low)
        c = v.mid()
        r += step
    return c.inflate(e)


def determinant(R, m, z):
    b = sqrt_real(1 - 2 / R)
    a = sqrt_real(1 - 2 * m / R)
    scale = b / a
    return outgoing(R, z) - scale * horizon(R, m, z / scale) - b * (a - b) / R


def nanounits(value):
    return (2 * value * 10**9 + S) // (2 * S)


def proposal(R, m, start):
    """Dyadic point estimates pick a box; every subsequent test encloses the entire box."""
    z = start
    h = rat(1, 100000)
    for _ in range(8):
        value = determinant(R, m, z)
        if value.upper() < rat(1, 10**9).lo():
            return rat(nanounits(z.x), 10**9) + I * rat(nanounits(z.y), 10**9)
        slope = (determinant(R, m, z + h).mid() - value.mid()) / h
        z = (z - value.mid() / slope.mid()).mid()
    raise ValueError("the fixed box-selection rule did not converge")


def rouche(fun, c):
    """Cauchy bounds for the second-order remainder and symmetric first derivative."""
    d = rat(1, 1000)
    h = rat(1, 100000)
    w = rat(1, 4000000)
    # The outer disk is slightly inflated to certify a neighbourhood of its closure.
    outer = upper(fun(c.inflate(d.upper() + 1)))
    center = upper(fun(c))
    diff = (fun(c + h) - fun(c - h)) / (2 * h)
    slope = diff.mid()
    error = Ball(diff.e) + outer * h**2 / (d**3 * (1 - (h / d) ** 2))
    t = 3 * w / 2
    remainder = center + error * t + outer * (t / d) ** 2 / (1 - t / d)
    assert slope.lower() > 0
    assert (2 * remainder).hi() < (lower(slope) * w).lo()
    return w


def main():
    vacuum = rat(3736716844, 10**10) - I * rat(889623157, 10**10)
    width = rouche(cf, vacuum)
    print("vacuum Leaver tail, analytic denominators and Rouche PASS")
    for radius, mass in (
        (rat(8, 3), rat(93, 100)),
        (rat(8, 3), rat(7, 8)),
        (rat(27, 10), rat(19, 20)),
    ):
        b = sqrt_real(1 - 2 / radius)
        a = sqrt_real(1 - 2 * mass / radius)
        assert (b / a - mass).hi() < 0 and (a * b - rat(1, 5)).lo() > 0
        vac = lambda z: determinant(radius, ONE, z)
        shell = lambda z: determinant(radius, mass, z)
        rouche(vac, vacuum)
        center = proposal(radius, mass, vacuum)
        rouche(shell, center)
        assert (
            abs(vacuum.x - center.x) > 2 * width.upper()
            or abs(vacuum.y - center.y) > 2 * width.upper()
        )
        # A radius 3w/2 disk covers each complete coordinate square of half-side w.
        shell_lower = shell(vacuum.inflate((3 * width / 2).upper())).lower()
        vac_lower = vac(center.inflate((3 * width / 2).upper())).lower()
        assert min(shell_lower, vac_lower) > rat(1, 10000).hi()
        print(
            "shell radius/mass nanounits",
            nanounits(radius.x),
            nanounits(mass.x),
            "pole centre nanounits",
            nanounits(center.x),
            nanounits(center.y),
        )
    print("three direct shell Jost roots and cross-exclusions PASS")


if __name__ == "__main__":
    main()
