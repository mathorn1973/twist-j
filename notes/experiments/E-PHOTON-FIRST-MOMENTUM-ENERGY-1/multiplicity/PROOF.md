# Cubic transverse energies and single-pole oscillator strengths

NON-CANONICAL. This is a retrospective finite-volume deduction from the archived 6³ sewing and the original magnetic data at times 36 and 72. The inputs are individual three-standard-error envelopes with the mixing qualifications recorded in the parent experiment. All conclusions below are conditional on those inputs. The algebra does not assign them simultaneous statistical coverage.

## The multiplicity of an axial transverse level

Take a cubic periodic spatial section of side L>2 and a non-self-inverse axial momentum k. Work in the physical, centre-neutral transfer space, which contains the Perron vacuum Ω and every local plaquette operator applied to Ω. Charge conjugation is odd on the magnetic sine O. The transverse channels O_xy(k), O_xz(k) for k along x transform as the two-dimensional irreducible representation E of the axial square little group. In fact reflection of y gives the first sine a minus sign and preserves the second. Reversing a plaquette orientation shifts its basepoint only in a transverse direction, so its Fourier phase is unchanged. Exchanging y and z interchanges the two vectors. These operations commute with the transfer and fix Ω. Consequently each nonzero spectral projection of one sensor has a partner of the same norm and opposite reflection parity. An arbitrary copy of E in the charge-odd sector also comes in this doublet, whether the sensor sees it or not.

There are six distinct signed axial momenta at either n=1 or n=2 on L=6. Their complex translation eigenspaces are orthogonal. On the real space each conjugate pair instead gives two real standing waves with the same energy, so real versus complex bookkeeping gives the same factor. Every transverse line has at least 12 orthogonal states in the trace. The two stars n=1 and n=2 are disjoint because 1 is not congruent to ±2 modulo 6, including in the event of an accidental energy coincidence.

## Purity as a bound on all axial levels

Let r=λ/λ₀ and s=6. If Tr(ρ_s²)≥P>1/2, the Perron population is at least P. In units of that population the sum of all other weights is below one. From each distinct energy in either transverse star reserve m=12 copies of t_j=r_j^s. For multiple stars keep one entry per star even if energies coincide. Set X=Σ_j t_j and denote the total remaining relative population by S. Squaring all populations gives

    P ≤ (1+mX²+S²)/(1+mX+S)² ≤ (1+mX²)/(1+mX)².

The first inequality groups each of the m lists of t_j, and groups the remaining levels, before squaring. The derivative in S of the middle expression has the sign of S(1+mX)−1−mX²<0 since S<1−mX. The last expression decreases in X<1. Thus the combined budget X is at most (1−P)/(mP+sqrt(m[(m+1)P−1])). With P rounded down to 0.77286911164882 its value is below 0.011532996. In particular each transverse energy exceeds 0.74375719.

The second star has a visible ratio at least 0.20298263 from its first-lag-weighted mean. Deducting its sixth power leaves a budget B=0.011463052 for the first star, including dark transverse states. For the fourth distinct level in that star one can do better than dividing this grouped budget by four. Select 48 states up to that energy, decrease each of their positive relative weights to the smallest t, and remove all other states. These operations increase the purity: the partial derivative in a single relative weight z has the sign of z(1+Σx)−(1+Σx²), which is negative since Σx<1 and z+zΣ_{i≠z}x_i−1 < z+z(1−z)−1 <0. Therefore P≤(1+48t²)/(1+48t)², giving E₄>0.97563048 if present.

## The sector edge and the visible edge

Let μ be the normalized vacuum spectral measure of the original sine, with the contact at r=0 included, and dν=r dμ/M₁, M_j=∫r^j dμ. The correlated three-lag polynomial and the bounds l_d,u_d on p₀(72) times the unnormalized vacuum moments come from the parent analysis. With y=(3−√5)/2, the data give Eν r≥l₂/u₁ and Eν[(r−y)²]≤(measured polynomial plus three errors)/l₁.

If any transverse level at n=1 had ratio at least a=0.459, all remaining distinct levels in that star would have ratio below b=0.35819 since a⁶+b⁶>B. Thus (r−a)(r−b)≥0 everywhere on the measured support, even if the assumed transverse level is dark. This would force Eν[(r−y)²]≥(a+b−2y)Eν r + y²−ab, strictly above the measured upper bound. Hence the entire sector satisfies E>0.77870. From M₃/M₁≥l₃/u₁ there is a visible energy at most 0.975050. Both the sector minimum and the first visible energy lie in this bracket, with the sector minimum no greater than the first visible energy. At most three distinct sector energies are candidates at or below this upper edge.

## Oscillator strength of an individual line

The revised support upper bound a=0.459 improves the cubic-polynomial window witness. For h=exp(−E*) the function r(r²−h²) is nonpositive on [0,h] and at most a(a²−h²) on [h,a]. Hence μ(E<E*)≥(l₃−h²u₁)/[u₀a(a²−h²)]. The bound already supporting a larger fraction near log(4) in the parent analysis is retained.

The cutoff E*=0.97563 precedes the fourth distinct level. The cubic witness gives a fraction above 0.0017408 below this cutoff, hence at least one of the first three carries more than 0.0005802 of the full equal-time norm at E<0.97563.

A stronger result for these first three uses their shared population budget. Let R be the largest ratio of the entire transverse sector, even if that level is dark. If there is a fourth distinct positive ratio r₄, then R⁶+3r₄⁶≤B. Otherwise set r₄=0. On a bin R∈[D,U] take H as the larger of exp(−1.12) and the smaller of exp(−0.97563048) and [(B−D⁶)/3]^(1/6), rounding every upper cutoff upwards. Every ratio above H occurs in the first three and has E<1.12. On those ratios r(r²−H²)≤U(U²−H²); on the complement it is nonpositive. The fraction in the stated set is thus at least (l₃−H²u₁)/[u₀ U(U²−H²)]. From the edge enclosures 0.37717<R<0.459. The verifier covers this complete interval with 819 bins of width 0.0001, uses integer bisection for the sixth root, and finds the lower bound strictly above 0.2404 on every bin. At least one of the three lowest distinct transverse energies therefore has E<1.12 and more than 8.01% of the full equal-time sine response. This bound includes all dark candidate levels when ranking the energies.

There is also a quantitative result for individual spectral projections, independent of how close neighboring energies are. Denote by w_j the fraction at distinct finite energy E_j, including the whole corresponding eigenspace. Hölder interpolation M₃≤M₁^(3/5)M₆^(2/5) gives M₆≥sqrt(l₃^5/u₁^3)/u₀>0.00253637. Since Σ_j r_j⁶<B, the largest individual w_j exceeds M₆/B. For an energy cutoff with h<y, the contribution to M₆ from r≤h is at most the smaller of h⁶ and [h⁵/(y−h)²]·∫r(r−y)² dμ. The latter integral is bounded above by the measured time-72 polynomial plus three errors divided by l₀, since the other thermal spectral contributions to that nonnegative cubic are nonnegative as well. Dividing the surviving sixth moment by B bounds one individual line inside the cutoff. Dividing the cubic-polynomial window weight by the maximum line count floor(B/h⁶) gives another valid lower bound.

On 6³ some single line has more than 22.12% of the full equal-time strength. Some line with E<1.20 has more than 20.598%, and some line below log(4) more than 21.90%. These statements need not refer to the first visible line or to the same line under all cutoffs. The cube is finite and the comparison to a lower pole remains conditional on its source and residue.

The standard-library verifier pins both source files by SHA-256, tests finite saturating and strict examples and checks the reported decimal inequalities with rational arithmetic and signed Taylor remainders.
