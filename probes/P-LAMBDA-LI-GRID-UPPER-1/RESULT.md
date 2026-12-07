# The finite Li conductor has a constructive upper bound

Under RH the least admissible denominator for the first N Li coefficients satisfies

    log D_N ≤ N log N + O(N).

Splitting between adjacent nodes makes the integration error quadratic in the mesh width. The factorial in the cardinal-polynomial denominators pays for one power of N per degree. The repair stays below the mass already present at each selected node. These estimates give the leading coefficient one.

Together with [#2328](https://github.com/mathorn1973/twist-j/pull/2328) the normalized logarithm has limsup one if a true normalized angle is irrational, and limit one if a true rational angle lies outside all admissible grids. The arithmetic of the actual angles and the common-vector hypothesis remain open.

**Status.** Conditional theorem submitted for review. The proof is analytic. All four exact audit gates passed, including signed repairs on D=4 and D=20. No falsifier fired. [Proof and gates](PREREG.md) · [Execution](RUN.md) · [Expected output](EXPECTED.txt)
