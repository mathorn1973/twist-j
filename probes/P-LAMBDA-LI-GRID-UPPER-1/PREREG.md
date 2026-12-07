# Constructing exact positive Li prefix models on the fivefold grid

**Reservation and scope.** [#2336](https://github.com/mathorn1973/twist-j/issues/2336), L6. Let D_N be the least D = 4·5^A (integer A ≥ 0) admitting nonnegative real spectral weights for the first N ordinary Li coefficients, including the invariant character. Prefixes may use different weights. We prove under RH that log D_N ≤ N log N + O(N), with a uniform absolute implied constant. The argument and exploratory controls were known before this pin.

## From the observable to a moment problem

For each distinct positive zero height γ with multiplicity m, put θ = 2 arctan(1/(2γ)), x = 1 − cos θ = 2/(1+4γ²). Under RH the true measure μ puts mass 2mx at x and has finite total M = λ₁. Pairing conjugate zeros in Li's sum gives λ_k = ∫H_k dμ where H_k(u) = [1−T_k(1−u)]/u. Its value at zero is k² and it has degree k−1 with nonzero leading coefficient. Thus the first N observables prescribe the integrals of every polynomial through degree n=N−1. The folded grid has nodes u_h = 1−cos(2πh/D), 0 ≤ h ≤ D/2. A positive weight at a folded node is realizable as a squared eigencomponent on its corresponding character orbit eigenvalue. The invariant node is allowed. See the [fixed proof and model conventions of #2328](https://github.com/mathorn1973/twist-j/blob/381445093f195dd886d95bfca1d476bad38c39b4/probes/P-LAMBDA-LI-ATOM-LOCALIZATION-1/PREREG.md).

## Select N distinct atoms with quantitative mass and separation

Write Z(T) for the number of positive heights ≤ T **with multiplicity**. Put F(T)=T log(T/(2πe))/(2π). The published estimate |Z(T)−F(T)| ≤ 0.1038 log T + O(log log T) gives

    Z(T+4)−Z(T) ≥ (4/(2π)−2·0.1038) log T − O(log log T) > 0

for every sufficiently large T, since F'(T)=log(T/(2π))/(2π). Pick one height γ_i in (8(N+i),8(N+i)+4] for i=0,…,n. All lie in [8N,16N] and |γ_i−γ_j| ≥ 4|i−j|. Multiplicities cannot turn heights in disjoint windows into the same height. [Hasanalizade, Shen and Wong, Corollary 1.2](https://arxiv.org/abs/2107.06506)

On the band, |u'(t)| = 16t/(1+4t²)² ≥ 16/(25t³) ≥ 1/(6400N³). Thus the selected x_i are separated by at least |i−j|/(1600N³). Each carries at least 4/(1025N²) in true mass. Both assertions hold for all sufficiently large N.

## Positive splitting, a signed residual, and its exact inverse

The grid width in u is at most s=2π/D by the mean value theorem. Replace each atom at x in a gap [l,r] by its barycentric split onto l,r, keeping an on-grid atom in place. Countably many contributions aggregate absolutely into a finite nonnegative grid measure ν₀. This preserves mass and first moment. For R(p)=∫p d(μ−ν₀), the linear interpolation error at x is bounded in modulus by (x−l)(r−x) sup|p''|/2. Hence

    |R(p)| ≤ M s² sup_[0,2]|p''| / 8.

Let y_i be the endpoint receiving at least half the i-th selected atom. Then ν₀({y_i}) ≥ 2/(1025N²). If s ≤ 1/(6400N³), these are distinct and |y_i−y_j| ≥ |i−j|/(3200N³). Define L_i(u)=∏_{j≠i}(u−y_j)/(y_i−y_j). The denominator in absolute value is at least

    (3200N³)^(−n) i!(n−i)! ≥ (3200N³)^(−n) n! / 2^n.

Each factor of the numerator is bounded by 2 on the full interval. Differentiating twice gives at most n(n−1) terms of size 2^(n−2). For n≥2 this yields

    ||L_i''||∞ ≤ n(n−1) 2^(n−2) (6400N³)^n/n!
                ≤ N² (76800N²)^n.

The last step uses n! ≥ (n/3)^n and N/n ≤ 2. In particular this is at most exp(2N log N + C₁N), uniformly in i. The factorial from all the distinct separations is essential to this estimate.

Add δ_i=R(L_i) to the mass at y_i. Since p=Σ_i p(y_i)L_i for deg p ≤ n, the corrected measure integrates all such p exactly. Choose the first permitted D ≥ exp(N log N+C₂N), with 2C₂>C₁. For all sufficiently large N the separation condition holds, and M(2π)² exp(2N log N+C₁N)/(8D²) < 1/(1025N²). Thus every corrected node retains strictly positive mass and all others remain nonnegative. The grid round-up costs a factor less than five. Fitting a sufficiently long prefix also fits each shorter prefix, so increasing the absolute constant covers every N ≥ 1.

## Dual check of feasibility and sign

For any polynomial p through degree n nonnegative on the grid, ν₀ already contributes at least Σ_i ν₀({y_i}) p(y_i) to ∫p dν₀. Interpolation bounds |R(p)| by Σ_i |R(L_i)| p(y_i). The established strict reserve at every y_i implies ∫p dμ ≥ 0. Equivalently the true moment vector belongs to the cone spanned by the finite grid moment columns: this cone is closed (its mass-one slice is the convex hull of finitely many points), and any separating functional would give a polynomial violating the inequality. This checks the feasibility criterion separately from the sign convention used to update the weights.

## Rate and scope

Under RH, [#2319](https://github.com/mathorn1973/twist-j/pull/2319) supplies liminf D_N log N/N² ≥ π²/4. If at least one true θ/(2π) is irrational, [#2328](https://github.com/mathorn1973/twist-j/pull/2328) and the present upper bound give limsup log D_N/(N log N)=1. If a true normalized angle is rational outside the admissible hierarchy, the full limit equals 1. The construction leaves the subleading term and the arithmetic types of actual angles open. RH enters in the positive source measure. The proof does not establish RH or one common vector for all prefixes.

## Frozen checks

Run the standard-library verify.py after public pin and readback. G1 checks separation, reserve, factorial and count-window constants using integers and fractions on synthetic heights. G2 checks the interpolation error identity including its sharp quadratic constant and on-grid endpoints. G3 checks two actual permitted folded grids, D=4 and three consecutive nodes at D=20, with exact specified corrected weights and all required moments. G4 splits rational Cayley fixtures on fine rational u-grids, corrects the original signed residual with cardinal polynomials, compares every prescribed moment, and checks a strict positive reserve and a nonzero raw quadratic error. A failed assertion or nonzero exit fails the associated gate. The finite tests neither identify actual zeta zeros nor replace the asymptotic proof. All scientific output must agree byte for byte on the required Linux architectures.
