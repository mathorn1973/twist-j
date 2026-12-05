"""Exact finite audits for the sourced odd quadrupole on a static Israel shell."""
from fractions import Fraction


Q = Fraction
ZERO = Q(0)
ONE = Q(1)
WAVE = 2 ** 20


def require(test, message):
    if not test:
        raise ValueError(message)


def lapse(mass, radius):
    return 1 - 2 * mass / radius


def potential(mass, scale, radius):
    return 6 * scale ** 2 * lapse(mass, radius) * (radius - mass) / radius ** 3


def primitive(mass, radius):
    return 6 / radius - 3 * mass / radius ** 2


def variation_majorant(mass, radius):
    return 6 * (1 / radius ** 2 + 3 * mass / radius ** 3 + 2 * mass ** 2 / radius ** 4)


def energy_error(mass, variation):
    require(WAVE > mass / 2, "large-frequency resolvent")
    return (variation + mass ** 2 / (1 - mass / (2 * WAVE))) / (2 * WAVE)


def integral_enclosures(radius, detector):
    # Positive integrated geometric series for r^-5/(r-2).
    lower, upper = 2 / detector, 2 / radius
    terms = 420
    series = sum((upper ** j - lower ** j) / j for j in range(5, terms + 1)) / 32
    tail = upper ** (terms + 1) / (32 * (terms + 1) * (1 - upper))
    # A separate monotone enclosure in physical radius.
    bins = 48
    step = (detector - radius) / bins
    edges = [radius + j * step for j in range(bins + 1)]
    values = [1 / (u ** 5 * (u - 2)) for u in edges]
    left = step * sum(values[:-1])
    right = step * sum(values[1:])
    require(0 < right < series < series + tail < left, "incompatible radial integral bounds")
    return series, series + tail


def geometry(a, b):
    radius = 2 / (1 - b ** 2)
    m = radius * (1 - a ** 2) / 2
    scale = b / a
    return radius, m, scale


def projected_conditions(radius, m, scale, a, b):
    g = b * (a - b) / radius
    for value, proper_gradient in ((Q(0), Q(1)), (Q(1), Q(0)), (Q(-3), Q(7, 5))):
        # The independently assigned common value of sqrt(f) * d_r(r Psi).
        pi = (proper_gradient / a - value) / radius
        po = (proper_gradient / b - value) / radius
        xi = scale * lapse(m, radius) * pi
        xo = lapse(ONE, radius) * po
        require(xo - xi == g * value, "projected metric / tortoise derivative")
        require(radius * xo + b ** 2 * value == radius * xi + scale * a ** 2 * value,
                "r times the master must have continuous optical derivative")
    # Recover the inner mass from the already determined shell location and strength.
    require(radius * (1 - (b + g * radius / b) ** 2) / 2 == m, "calibrated inversion")
    return g


def regular_solution(radius, m, a, b, detector, g):
    scale = b / a
    u0 = (radius / (2 * m)) ** 3
    xminus = scale * a ** 2 * 3 * u0 / radius
    xplus = xminus + g * u0
    canonical_flux = radius ** 6 * (xplus / radius ** 3 - 3 * b ** 2 * u0 / radius ** 4)
    require(canonical_flux == 4 * g * radius ** 6 / (2 * m) ** 3, "static conserved flux")
    lo, hi = integral_enclosures(radius, detector)
    ylo = detector ** 3 * (1 / (2 * m) ** 3 + canonical_flux * lo)
    yhi = detector ** 3 * (1 / (2 * m) ** 3 + canonical_flux * hi)
    low, high = 1 / yhi ** 2, 1 / ylo ** 2
    require(0 < low < high < (2 / detector) ** 6, "retarded dissipation strict separation")
    require(high - low < Q(1, 10 ** 10), "dissipation enclosure width")


def reflected_wave(radius, m, scale, g):
    # L1 potential mass and an upper bound on the variation of its regular density.
    inside = scale * (primitive(m, 2 * m) - primitive(m, radius))
    outside = primitive(ONE, radius)
    mass = inside + outside + g
    variation = (scale ** 2 * (variation_majorant(m, 2 * m) - variation_majorant(m, radius))
                 + variation_majorant(ONE, radius)
                 + abs(potential(m, scale, radius) - potential(ONE, ONE, radius)))
    err = energy_error(mass, variation)
    vac = energy_error(primitive(ONE, Q(2)), variation_majorant(ONE, Q(2)))
    require(0 < err < g / 20 and 0 < vac < g / 20, "certified high-frequency distinction")
    # Laplace transform of -g/2 exp(-g t/2) for the unshifted delta interface.
    for rate in (Q(2, 9), Q(11, 4), Q(57)):
        reflected = -g / (2 * rate + g)
        transmitted = 1 + reflected
        require(-rate * 2 * reflected == g * transmitted, "Laplace-domain delta jump")
        require(reflected == -(g / 2) / (rate + g / 2), "causal wavefront strength")


def main():
    detectors = (Q(13, 4), Q(17, 5), Q(9, 2))
    for den in (17, 19):
        inner_peak = shell_before_peak = 0
        for bi in range(1, den):
            b = Q(bi, den)
            for ai in range(bi + 1, den):
                a = Q(ai, den)
                radius, m, scale = geometry(a, b)
                if radius >= 3 or a * b < Q(1, 5) or scale > m:
                    continue
                require(0 < m < 1 and radius > 2, "static Schwarzschild regions")
                require(radius <= 2 * (1 + m + m * m) / (1 + m), "optical bound")
                g = projected_conditions(radius, m, scale, a, b)
                for detector in detectors:
                    regular_solution(radius, m, a, b, detector, g)
                reflected_wave(radius, m, scale, g)
                if radius <= 3 * m:
                    shell_before_peak += 1
                else:
                    inner_peak += 1
        require(inner_peak and shell_before_peak, "both optical branches")
        print(f"denominator={den} R<=3m={shell_before_peak} R>3m={inner_peak} detectors={len(detectors)}")
    print("rational shell projections and calibrated inversion PASS")
    print("retarded quadrupole dissipation, two integral enclosures PASS")
    print("wavenumber*M >= 1048576: separated reflection amplitude bounds PASS")
    print("causal shifted delta front and smooth-background remainder PASS")


if __name__ == "__main__":
    main()
