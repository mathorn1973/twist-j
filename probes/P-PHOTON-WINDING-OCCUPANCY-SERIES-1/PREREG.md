# Winding occupation and correlations on the original four-torus

## Carrier, action and measured quantities

[Reservation #2289](https://github.com/mathorn1973/twist-j/issues/2289), on Public Canon v119, commit 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. Work at the L4-to-L6 finite conditional gauge action on the ordinary isotropic cubical torus of side L≥2, with its labeled oriented plaquettes and edges. The one-parameter study uses weight 1+2y cos(2πF/5), with 0<y≤1/2; y=1/2 is the native Born value. Write A(y) for the sum of y^F over all ternary plaquette fields n with ∂n=0 mod 5, F=|supp n|. B(y) restricts the same sum to the zero class in H₂(T⁴;F₅). Both constant terms are one. Character orthogonality gives A for zero external twist and B for the normalized sum over all 15625 external twists. The use of twists and character expansions in lattice gauge theory is established. Compare [Tomboulis, twisted partition functions](https://doi.org/10.22323/1.020.0311). Our counts use the stated signed ternary fields and the native distinction between the two ensembles.

Let ΔX be their difference in mean occupied fraction, in the order A minus B. Let H_i be the six components of the current homology, and K the number of nonzero components in the A ensemble. We ask for the first two occupation orders and the leading departure from independent winding-plane occupations. All expansions below are at fixed finite L. In particular the result does not identify an infrared phase or stipulate the sign of ΔX at every physical size at y=1/2.

## Ground sheets and the first extra area

Direct differentiation and the common empty state give

    6L⁴ ΔX = y d log(A/B)/dy,
    6L⁴ ∫₀ʸ ΔX(s) ds/s = −log Pr_A([n]=0) > 0.

The strict sign at y>0 follows by exhibiting one wrapping sheet. Fix a nonzero homology component in the i,j plane. Projection onto that two-torus sends the original chain to the same nonzero coefficient on all L² plaquettes, because its boundary vanishes. Each projected column thus has at least one plaquette of that orientation. At F=L² equality forces one sign everywhere and a fixed transverse location. There are six orientations, L² transverse locations and two signs, giving 12L² sheets.

Here is a stability argument for L≥3. Regard the i,j coefficients at each base site as a vector u_x of ternary entries indexed by transverse position. Its sum modulo five is the fixed nonzero projected class. If two neighboring vectors differ, their ordinary integer ℓ¹ distance is at least two. Label all vectors by their values. Each longitudinal unit of incidence discrepancy must be supplied by a mixed face at that edge. This counting remains valid modulo five: the local discrepancy of two ternary entries has magnitude at most two, equal to its least cyclic magnitude. Thus the sum over base edges of the ℓ¹ distances is at most twice the number of mixed faces. A nontrivial two-color cut of the L×L base has at least four edges, with equality only for a singleton or its complement. To see this, count at least two horizontal boundary edges per partially occupied row and two vertical edges per partial column. If all rows or all columns are constant, any nonconstant cut has at least 2L edges. Otherwise there is at least one partial row and one partial column. Equality requires there to be exactly one of each. The remaining full or empty rows must agree, as must the remaining columns, giving the singleton assertion. For a multicolor labeling use the cut for each color and divide the total boundary by two. Three or more colors require at least six changing edges.

At F≤L²+4 the nonconstant case therefore has exactly four mixed faces and precisely one signed i,j plaquette per column. Two distinct transverse locations appear and one is used just once. Each of the four mixed faces must supply its two longitudinal discrepancies, forcing the two locations to be nearest neighbors in a single transverse direction. Conversely moving one plaquette to that neighbor and filling the four sides gives the boundary of a unit bulge. The old layer is uniquely recovered from the majority. For L≥3 the four transverse neighbors are distinct. There are 48L⁴ such fields. In the constant case longitudinal planes are entire layers. Two already cost 2L²>L²+4. Up to four remaining nonlongitudinal plaquettes would be separately closed. At these periods an occupied plaquette has four distinct edges and any other plaquette can share at most one, so no nonempty field of size ≤4 is closed. The same observation shows B=1+O(y⁵) at L≥3. Thus

    ΔX = 2y^(L²) + 8(L²+4)y^(L²+4) + O_L(y^(L²+5)).

At L=2, parallel distinct cells can share two edges. The registered finite enumeration shall independently test all nontrivial-homology fields through size eight, fixing the 01 component and restoring symmetries only after the full number of nonzero components is known. It will separately enumerate all closed chains through four without a projection requirement. Predicted counts for the entire torus are 48 at area four and 2376 at area eight, 1224 with one nonzero component and 1152 with two. No intervening weight occurs and B=1+O(y⁵). The squared leading term in log(A/B) subtracts half of 48² at order eight. Therefore

    ΔX = 2y⁴ + 102y⁸ + O(y⁹).

## Two winding directions

If two specified planes have nonzero projected homologies, the area is at least 2L². At equality there are no other orientations, there is a single plaquette per column for each projection, and each component has a fixed sign ±1. For disjoint planes all edge equations separate, leaving independent flat sheets. There are L⁴ fields per ordered choice of signs.

If the planes share an axis, relabel them 01 and 02. Edges in direction 1 or 2 force constancy along direction 0. Thus in each layer of fixed coordinate 3 we have a directed flow on a two-torus with axes 1 and 2. By reflecting axes its two directions can be taken positive. Each signed coefficient is 0 or 1 and imbalance is at most two, so mod-five conservation is ordinary conservation. Across the layers we have exactly L east and L north edges. Decomposition into directed simple cycles leaves two possibilities. A single-axis cycle contributes at least L steps on its axis and is a straight wrap; if one occurs, the remainder is a straight cycle on the other axis. There are L⁴ choices of the two sheets. Otherwise one mixed simple cycle uses all L steps of each kind and lies in one layer.

The rooted step words number L² binom(2L,L) per layer. A proper subwalk repeats a vertex only if it consumes all L steps of one kind and none of the other. This happens for exactly 2L cyclically indexed words (one run of each direction). Remove these words and divide by the 2L distinct possible roots of each simple directed support. Translation replicas are physical configurations. The added support count for one choice of signs is

    d(L) = L² binom(2L,L)/2 − L³ > 0.

There are L⁴+d(L) fields per sign pair sharing an axis. In either case each single plane has active probability 2L² y^(L²)+O_L(y^(L²+1)), since A(0)=1. Its leading product with the other plane is 4L⁴ y^(2L²). Hence the disjoint covariance vanishes through order 2L², while the shared-axis covariance is 4d(L)y^(2L²)+O_L(y^(2L²+1)). There are twelve shared-axis pairs and three disjoint pairs. Cubic symmetry and the Bernoulli variance of each individual indicator now give

    Var_A(K) − E_A[K](1−E_A[K]/6) = 96d(L)y^(2L²)+O_L(y^(2L²+1)).

In particular the variance strictly exceeds the independent-plane value at all sufficiently small positive activity for every fixed L. This positive correlation has a geometric origin in additional winding staircases. No physical-size extrapolation or universal activity interval is used.

## Formal controls and falsifiers

The sole prospective verifier is verify.py, 6020 bytes, SHA-256 b697e5370bfab28b459fda76d32ad58ac32c02e12bca9634bd0364b251780a90. The derivation, candidate numbers, a helper's algebraic estimate of the first occupation correction and an independent exploratory C++ enumeration through support eight are disclosed before pin. No physical run is used as a gate. Formal checks begin after the complete candidate and file hashes have been publicly read back.

1. Enumerate signed chains of area ≤4 at L=2 by matching two ordered subsets of at most two faces, with exact mod-five boundary. Verify both the count and the homology status of every nonempty closed result.
2. Fix the nonzero 01 projection, exhaust all 3⁴ possible signed columns on each of four sites, then complete disjoint halves of the remaining area using exact mod-five incidence in all 64 edge components. Verify the predicted area and homology counts including the distinct multiplicity for each of the other five winding directions.
3. Independently enumerate every binary cut of the periodic 3×3 and 4×4 grids and every unrooted signed-fixed monotone staircase on sides 2 through 5. Compare the counts to the general formulas and the exceptional logarithmic coefficient.

A failed projection, non-unique counted subdivision, extra mixed cycle, smaller nontrivial cut, disagreement in either signed count, normalization error, or unjustified change of physical ensemble falsifies the implicated gate. We will report both independent Linux outputs and their exact byte comparison.
