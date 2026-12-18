# The first ten Li coefficients require successively finer angles

For the specified compact J spectrum, the smallest angular denominator that fits the first ten genuine Li coefficients simultaneously is 62,500. Adding the eleventh coefficient already rules out that entire grid. The coefficients and the separating inequalities were evaluated directly at s=1, independently of any assertion about the location of zeta zeros.

| Number of consecutive Li coefficients, beginning at λ₁ | Minimum allowed common denominator |
|---|---:|
| 1–2 | 4 |
| 3–5 | 500 |
| 6–7 | 2,500 |
| 8 | 12,500 |
| 9–10 | 62,500 |
| 11 | At least 312,500 |

At each upper endpoint, positive Lagrange weights give an explicit exact finite vector. For example, the five coefficients at denominator 500 use residues 0, 1, 2, 5 and 6. To see the jump at the sixth, form the degree-five polynomial with those same five angular coordinates as roots. It is the product of the nonnegative coordinate and two pairs of factors from neighboring nodes. It is nonnegative on the entire grid, whereas its expectation from the first six Riemann Li coefficients is strictly negative. The other lower bounds use the same test with different node sets. The periods are restricted to the registered family 4·5^A.

The analytic enclosures and the certificates passed on both Linux architectures. These are exact results at finite order. Existence of one vector satisfying every Li coefficient in the v119 hypothesis remains open. [Proof and all fixed tests](PREREG.md) · [Independent runs](RUN.md)
