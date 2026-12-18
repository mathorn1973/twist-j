# Full-state vacuum population from the separately sampled neutral center twists

NON-CANONICAL. This prospective analytic reduction uses only the prespecified neutral experiment's endpoint labels and its independently qualified purity. It does not average magnetic data from the two center prescriptions. The optional use with any qualified full-transfer T128 magnetic measurement is an explicit population estimate for that physical ensemble.

Let a∈Z5³ label electric-center charge and Ω(n) the unitary center translation. The projected sampler at physical time T samples the twist n with probability

    p_T(n) = Tr[Ω(n) T_op^T] / [125 Z_N(T)].

Every numerator is the partition function of a strictly positive twisted link integral. At the split endpoint each of the two individual twists has this law at T16. At the sewn endpoint the sum n+m modulo five has this law at T32. Character orthogonality therefore gives the exact identities

    Z_a(T)/Z_N(T) = E_{p_T} cos(2π a·n/5),
    A_T = Z_full(T)/Z_N(T) = 125 p_T(0),
    P_full(16) = P_N(16) A_32 / A_16².

The trace in charge a is nonnegative. The native cubic action makes all signed permutations of a equivalent. There are nine nonzero classes from the multiset of three entries abs(a_i)∈{0,1,2}. Average the Fourier character over its class before estimating the joint conditional count/value error. Use all eight prespecified chains; keep the two split-copy samples together as one correlated snapshot. Require the neutral parent gate and its positive stress threshold, split Rhat ≤1.10 for every additional class and zero-twist count, at least three untwisted observations in each independent start at each time, and compatibility of each empirical three-error envelope with the physical intervals 0≤Z_a/Z_N≤1 and 1≤A_T≤125. These marginal stress tests have no calibrated joint coverage. The thin 3×1×1 fixtures check all 125 charges separately without cubic averaging; CONTROL.py also tests the existing retained projected calibration traces against those exact values.

Let R bound Σ_{neutral,i>0}r_i^16 from the projected purity. At T=16j, j=1,2, define A_j^+ as the smaller of the direct upper 125p(0) and 1 plus the orbit-size-weighted sum of upper character ratios. For each nonzero class of size d_a, bound its individual charge trace relative to λ₀^(16j) by

    S_{a,j} = (1+R^j) min[U_{a,j}, (A_j^+−1)/d_a].

Each particular state in that individual charge satisfies r_i^(16j)≤S_{a,j}. For any exponent e≥32, nonnegativity and superadditivity of powers yield

    J(e) = R^(e/16) + Σ_classes d_a min_j S_{a,j}^(e/(16j))
             ≥ Σ_{i>0, full} r_i^e .

Consequently p0,full(128) ≥ 1/(1+J(128)). A separate upper Z32'=Z_full(32)/λ₀^32 is min[1+J(32), (1+R²) A_32^+]. The contamination comparison factor for a full T32 observable to the same full T128 observable is bounded by

    Z32' max[ R^6, max_classes min_j S_{a,j}^(6/j) ].

This upper bounds p_i(128)/p_i(32) for every excited initial state, including charged states. The result is available if the separate unprojected seam experiment fails. It neither uses its purity nor promotes its failed correlators.

Even without a qualified earlier full magnetic stream, for each lag d=0…4 the absolute excited-initial-state contribution to the full T128 moment is at most 200 J(128−d). Indeed the sum over the second transfer index of |O_ij|² r_j^d is at most the squared norm of the native Fourier sensor. For one oriented sine with the original √V normalization on the 8³ cube, each term has absolute sine at most sin(2π/5). The maximum projection of eight Fourier phases with real coefficients of magnitude one is 2/sin(π/8), by summing the four consecutive positive half-plane projections and their opposites. Hence ||O||² ≤ V·[2/(8 sin(π/8))]²·sin²(2π/5) < 200. The average over six directions respects the same constant. Divide by the physical trace normalization, which is at least one in units λ₀^128. The long magnetic measurement itself retains its own independent qualification requirement. Report a thermal proxy if either necessary gate fails.

Run check.py for the exact finite Fourier reproduction, CONTROL.py RAW for the retained calibration audit, and characters.py NEUTRAL_SUMMARY RAW for the cubic transform.
