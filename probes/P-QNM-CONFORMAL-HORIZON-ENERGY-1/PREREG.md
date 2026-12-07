# The horizon energy cost of a conformal shadow ambiguity

## Carrier, source and endpoint

Reservation [#2271](https://github.com/mathorn1973/twist-j/issues/2271), Public Canon v119 at 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. This is an external classical-gravity inference test for the shadow and quasinormal-frequency frontier. The action layer is L6 comparison physics restricted to the stated test-field experiment. It does not supply the missing map to the Canon parameter μ. The reference is four-dimensional Schwarzschild with mass M>0, f=1−2M/r, in geometrical units G=c=1. Denote by q the unit sphere metric and by dΩ its area measure.

Consider every static conformal metric ĝ=u(r,angles)⁻²g, where u>0 is C² and regular, finite and nonzero at and just across the future horizon in ingoing coordinates. It tends uniformly to one at infinity. The effective matter convention is 8πT=G[ĝ], with zero cosmological constant. Impose the null energy condition in the entire open exterior, but no pointwise assumption on timelike energy. The horizon cross-section has intrinsic area A=4M²∫u_H⁻² dΩ. Define ρ_H as the limiting energy density in the normalized static frame U=u f⁻¹ᐟ² ∂_t, approached from outside; this scalar limit exists under the stated regularity. The frame itself has no timelike limit at the Killing horizon. Integrals below use the actual conformal horizon area element dA. The integral of this density has geometrical dimension zero and is distinct from a mass charge.

The predicted bound is

    ∫_H ρ_H dA ≤ −(1−√(A/(16πM²))) − (1/(8π)) ∫_{S²} |∇log u_H|² dΩ.

If the left side is nonnegative, the entire exterior is exactly Schwarzschild. In particular the weak energy condition throughout the exterior forces rigidity in this conformal class. At any prescribed strictly smaller positive area the displayed area term is sharp, even within the radial subclass satisfying the full exterior null energy condition. Compare these conclusions with the optical and Maxwell data of the same metric.

## Exact proof

For a g-affinely parameterized null ray with tangent k, conformal transformation of the Ricci tensor on a Ricci-flat background gives Ric[ĝ](k,k)=2u⁻¹ Hess_g(u)(k,k). Null vectors of the two metrics coincide. The energy condition thus makes u convex along each such ray. For every point with r>3M there is a complete Schwarzschild null ray turning at that point and escaping to infinity in both directions. Indeed the radial first integral is ṙ²=E²−L² f/r², and f/r² is strictly decreasing there. A convex function on the full affine line with limit one at both ends is identically one. Continuity extends this conclusion to r=3M. This use of complete scattering geodesics is the conformal-focusing mechanism of [Folkestad and Hernández-Cuenca](https://arxiv.org/abs/2106.09037).

Outgoing radial vacuum rays have constant nonzero dr/dλ. Thus u_rr≥0 at fixed angle down to the horizon by continuity. Since u=1 above 3M, u_r≤0, u_H≥1, A≤16πM², and comparison of the inner derivative with the secant on [2M,3M] gives M u_r(2M)≤1−u_H. Directions are held fixed in this statement.

The time-symmetric spatial slice h has vanishing scalar curvature before the conformal change. Its conformal scalar curvature or direct contraction of the four-dimensional Einstein tensor gives

    8πρ = 2uf u_rr + u(f′+4f/r)u_r − 3f u_r²
          + (2u Δ_q u − 3|∇_q u|²)/r².

This formula extends to r=2M as a scalar limit. Multiply the limiting expression by 4M²u_H⁻² dΩ. Integration by parts on the closed unit sphere gives the exact identity

    8π ∫_H ρ_H dA = 2M ∫ (u_r/u)_H dΩ − ∫ |∇_q log u_H|² dΩ.

Insert the secant estimate, then use ∫u_H⁻¹ dΩ≤4π√(A/(16πM²)) by Cauchy–Schwarz. This proves the claimed bound. If the integrated density is nonnegative, A must equal the reference value. Since u_H≥1 is continuous, u_H=1 everywhere. Radial monotonicity between equal endpoints forces u=1 in the collar as well. For the rigidity conclusion alone it also suffices to use the radial null condition and the integrated identity together with the limiting constant at infinity: u_r≤0 throughout, and vanishing horizon derivatives and radial convexity imply u_r=0.

## Sharp examples and optical observables

Fix a>1 and δ∈(0,M). Choose a C∞ nonincreasing cutoff χ equal to one from 2M through 3M−δ, then decreasing from one to zero across width δ, with χ(t)+χ(1−t)=1 in the unit transition coordinate. Thus I=∫χ dr=M−δ/2. Define u(r)=1+K∫_r^{3M}χ(s)ds below 3M and u=1 above, with K=(a−1)/I. A smooth continuation across 2M exists. The piecewise cubic cutoff 1−3t²+2t³ is a separate C¹ cutoff giving a C² metric with exactly the same I for the rational controls. All these examples have u_H=a, u′≤0, u″≥0. For every vacuum null geodesic

    d²u/dλ² = u″ ṙ² + u′ L²(1−3M/r)/r³ ≥ 0,

using ṙ² above and continuity at turning points. The examples satisfy the full null energy condition. Their areas are exactly 16πM²/a², and their integrated densities are −(1−1/a)/(1−δ/(2M)). At fixed area they approach −(1−1/a) as δ decreases to zero. A strictly smaller area demands negative limiting static energy somewhere in the exterior arbitrarily close to the horizon.

Conformal light rays have identical unparameterized spacetime paths. Beyond 3M these metrics coincide under the energy condition, so the same exterior observer, source and clock give the same vacuum shadow, light paths and travel times. In four spacetime dimensions the Hodge star on two-forms is invariant under positive conformal rescaling. Thus the source-free Maxwell equations for the field strength and the retarded exterior scattering experiment are identical, including each electromagnetic quasinormal pole wherever that boundary problem is defined. Ingoing regularity is preserved by the regular conformal factor and the exterior normalization at infinity is identical. This Maxwell property is already known for conformally rescaled black holes. [Toshmatov et al.](https://arxiv.org/abs/1705.03654) The normalized static Killing surface gravity also stays 1/(4M): in regular ingoing coordinates the horizon derivative of the vanishing Killing norm and the corresponding lowered Killing vector acquire the same conformal factor. The sharp energy price above describes what those data permit about the horizon area in this family. The propagation of gravitational perturbations of matter requires its own dynamics.

## Code, systematics and failure threshold

The accepted verifier is verify.py, 5797 bytes, SHA-256 6da827311fd77202f716a07372dbf468305048312c323afa4ef29573ae48fa21. The prospective numerical gates use rational arithmetic only. The proof and the proposed families above are disclosed before formal checks. From the registered public pin, compute the actual four-dimensional Ricci contraction by independent Taylor jets and Christoffel symbols at nine preselected fixtures, including an angular local perturbation, radial examples and vacuum. Compare the six squared Maxwell constitutive coefficients before and after scaling. Check the normalized spherical gradient contribution from z and (1−z²)cos(2φ). Finally, on thirty collars test the independent radial and angular null inequalities and the exact deficit and its convergence at fixed physical area. A single failed equality, invalid null-direction sign, nonregular horizon condition, or failure of the boundary normalization invalidates the associated gate. No gravitational quasinormal spectrum, astronomical likelihood or freely falling horizon density is being inferred.
