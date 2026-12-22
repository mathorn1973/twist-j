# The finite Li conductor has a constructive upper bound

Under RH the least admissible denominator D_N=4·5^A for the first N Li coefficients, with the invariant character allowed, satisfies

    log D_N ≤ N log N + O(N).

Splitting between adjacent nodes makes the integration error quadratic in the mesh width. The factorial in the cardinal-polynomial denominators pays for one power of N per degree. The repair stays below the mass already present at each selected node. These estimates give the leading coefficient one.

Under RH, together with [#2328](https://github.com/mathorn1973/twist-j/pull/2328) the normalized logarithm has limsup one if a true normalized angle is irrational, and limit one if a true rational angle lies outside all admissible grids. These two consequences rest on the separate probe #2328, and the lower growth bound quoted in the preregistration rests on [#2319](https://github.com/mathorn1973/twist-j/pull/2319). The proof of the upper bound uses no result of either probe and refers to #2328 only for the model conventions. It does use the published explicit zero-count estimate cited in the preregistration. The arithmetic of the actual angles and the common-vector hypothesis remain open.

**Status.** Conditional theorem at L6 submitted for review. No Canon, registry or frontier row changes. The proof is analytic. All four exact audit gates passed, including signed repairs on D=4 and D=20. No falsifier fired. [Proof and gates](PREREG.md) · [Execution](RUN.md) · [Expected output](EXPECTED.txt)
