# Probability cost of admitting one or several Born current quanta

Owned formal claim [#2215](https://github.com/mathorn1973/twist-j/issues/2215). Public authority is Canon v119 at `25a055708bdc3342d6ccd387dbb29b7a02bdfdea`. Branch `probe/P-PHOTON-APERTURE-QUANTUM-COST-1`.

## Six-field test contract

1. **Equation.** For the aperture specified below let $P_k=\nu(J_L=k)$ and $U_L(k)=-\log(P_k/P_0)$. Prove $U_L(1)\asymp L^{-2}$ for sufficiently large L and $U_L(k)/U_L(1)=k^2[1+O(k^2/L^2)]$ uniformly for $1\le |k|=o(L)$. Establish the two-sided continuous physical source bound on the whole Fourier circle, the point-mass estimates and the subsequential coefficient characterization used below.
2. **Code.** Accepted stdlib `verify.py` SHA-256 `a6a15468ea1bd5ac1e43766e146771936ad113379fadad3d7ff5ae8060a59e38`. G1 computes a two-variable five-clock Haar sum in the tenth cyclotomic ring; compares with a separate closed-current expansion and simultaneous positive scalar subtractions in two blocks. G2 reconstructs every ternary filling on a new three-square right-angle patch of native four-dimensional cubes via a separately computed mod-five boundary rank, checks both source signs and exact parity/dominant Fourier mode. G3 uses exact trinomial coefficients and rational logarithm brackets for scaled costs, with auxiliary laws of different asymptotic cost and an equal-variance separation.
3. **Carrier and data.** The full rectangular periodic 4D $\mathbb Z_5$ link ensemble, all periods at least three, and ordinary sum over all sectors, with physical positive plaquette weight $w(q)=1+\cos(2\pi q/5)$. For real plaquette-angle shifts use the specified extension $1+\cos(2\pi q/5+B_p)$. Its dual is the ternary field $n$ on oriented plaquettes with $\partial n\equiv0\ (5)$, probability proportional to $2^{-|\mathrm{supp}\,n|}$. Pick any coordinate direction for time and any slice, including across a periodic seam. The spatial aperture is a contiguous cube of L sites per axis, each spatial period strictly greater than L. The time period can be any integer at least three. No link or plaquette outside the aperture is fixed. No empirical measurements enter the proof.
4. **Systematics.** Constants are uniform over these finite hosts, centres, L and slice. All signs are signed integer currents. Locally forbidden vacancies can occur under exterior conditioning. The positive scalar subtraction works after returning the entire modified sum to physical link variables. Subtracting a scalar in link variables changes the zero-residue coefficient, which includes several dual fillings. The distinguished response is a real angular shift $B=(t/5)df$ in an ordinary unconditioned aperture. The characteristic function on this line is real and nonnegative. A full closed cross-section has zero flux and lies outside the aperture hypotheses. The reduced fixtures test algebra and native geometry independently without simulating a thermodynamic torus.
5. **Failure threshold.** Failure of the conditional Fourier majorant, global physical comparison, angular Jensen/finite-energy bound, harmonic inversion, positive central probabilities in the stated regime, asymptotic uniformity, or any of G1–G3 rejects the affected conclusion. Each formal Linux run must exit zero with empty stderr and identical stdout. A changed verifier or scope needs a new preregistration.
6. **Decision.** Accept the scoped probability-cost and source claims if the proof and pinned controls pass. The absolute coefficient is characterized on actual weakly convergent subsequences; its uniqueness in the original ensemble remains open.

**Action layer.** L6, static finite-ensemble current probabilities on the specified Born carrier.

**Priority, discovery and independent checks.** Canon v119 already has [PHOTON-CONDITIONAL-VARIANCE-FLOOR](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/canon/CANON.md#photon-conditional-variance-floor-t), the all-source upper bound appears in [#1241](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/notes/C-PHOTON-SECTOR-ORIENTATION-CANCELLATION-N/PROOF.md), and [#2212](https://github.com/mathorn1973/twist-j/pull/2212) already proves area-order ordinary flux variance and a 21-face local spanning identity. The physical band-limited characteristic identity and geometry are prior inputs. Classical lattice-field Fourier local-limit arguments include [Dobrushin and Tirozzi (1977)](https://www.brunellotirozzi.it/listing/Papers/DobrushinTirozzi.pdf). Here individual frozen exteriors can forbid the vacant filling, and a Gaussian limit or a mixing assumption is unavailable. The new uniform Fourier comparison, quadratic cost proof and a separate two-square exploratory control all preceded this pin. Two independent mathematical readers checked the source sign, free host, scalar subtraction and logarithmic error. The three fixtures described above are fresh prospective controls.

## Physical angular source on the whole Fourier circle

Write $w_-=1-\cos(\pi/5)=(3-\sqrt5)/4$. Let f be the indicator of the positive time links emanating from the aperture in the single specified time slice. Then $j=\partial n/5$ is integer-valued, $J_L=\langle f,j\rangle$ and $df$ has precisely $M=6L^2$ nonzero entries $\pm1$. This count includes hosts whose spatial sides are just L+1. Opposite walls still correspond to distinct links. The trigonometric expansion gives $Z(B)/Z(0)=E_\nu e^{i\langle B,n\rangle}\ge0$ for every real B since the shifted physical factors remain nonnegative. Thus $\varphi_L(t)=E e^{itJ_L}=Z((t/5)df)/Z(0)$ is real, even and $2\pi$-periodic.

Put $D=2^{21}+4\cdot2^6$, $\delta=\min(2/D,w_-^{21}/2)$, $\beta=\delta/(3750\cdot2^{21})$. For every real plaquette field, including extensive backgrounds,

$$0\le Z(B)/Z(0)\le\exp[-\beta\sum_p(1-\cos(5B_p))].$$

Here are details that allow the estimate to apply on a free host. On the block of 21 faces centred at p use the four signed boundaries $s_i$ of the transverse unit cubes oriented with basal coefficient −1, and $m=5p+\sum_i s_i$. Their ten signed variants have zero boundary mod five and weights $a_0=2^{-21}$ for each sign of m and $a_i=2^{-6}$ for each sign of $s_i$. All remain distinct at period three. For fixed boundary residue $\alpha$ let K denote the local unnormalised Fourier sum. At $\alpha=0$ set aside $2a_i$ of the mass of the vacant field separately for each pair, possible since $\sum2a_i<1$. Each triple then contributes $2a_i(1+\cos u_i)\ge0$, with $u_i$ the phase of its signed pattern. The triangle inequality on all remaining terms gives a deficit $\sum2a_i(1-\cos u_i)$. Using the unit-circle chord triangle inequality for $5B_p=u_0-\sum_{i>0}u_i$, then weighted Cauchy, bounds the deficit below by $(2/D)(1-\cos5B_p)$. For every residue,

$$|K(\alpha;B)|\le K(\alpha;0)-\mathbf1_{\alpha=0}d_p,\qquad d_p=\delta(1-\cos5B_p).$$

Take blocks with disjoint incident edge sets. For each fixed exterior their kernels multiply with boundary residues supplied by the exterior. After triangle, sum over all allowed exteriors. The resulting majorant is exactly the unshifted physical Haar integral with every block product $F_b=\prod_{p'\in b}w((da)_{p'})$ replaced by $F_b-d_p$. Indeed, subtracting a scalar from $F_b$ removes only Fourier coefficient zero on its incident links. The inequalities $w_-^{21}\le F_b\le2^{21}$ imply $0\le F_b-d_p\le(1-d_p/2^{21})F_b$ pointwise. The product estimate follows after integration. The anchors of conflicting blocks differ by at most two periodic steps in each coordinate, with six possible orientations, so 3750 colours suffice including each anchor itself. Choose a colour carrying at least that fraction of the displayed sum. This proves the claimed all-source upper bound, even though conditioning on a particular exterior can forbid a vacant block.

On the aperture line the above upper bound has a matching lower bound. Uniformly for $|t|\le\pi$,

$$e^{-CM(1-\cos t)}\le\varphi_L(t)\le e^{-\beta M(1-\cos t)}.$$

For $|t|\le\pi/2$ use Jensen on the unshifted physical average of the ratio of the physical factors. The linear part of $\log w(\theta+B)-\log w(\theta)$ has zero expectation by reversal. On the segments $|B|\le\pi/10$ the curvature of $-\log(1+\cos\theta)$ equals $1/(1+\cos\theta)\le1/(1-\cos(\pi/10))$. This gives $-\log\varphi_L(t)\le Mt^2/[50(1-\cos(\pi/10))]$. Elsewhere on the Fourier circle, set the at most 4M links touching the affected plaquettes to zero. At most 24M unshifted factors see these links. Their prescribed assignment has conditional probability at least $5^{-4M}(w_-/2)^{24M}$ for every configuration of the other links. On this event the ratio of shifted to original weights is at least $[(1+\cos(\pi/5))/2]^M$. The integrand on the complement is nonnegative. This proves the lower bound with $C=\max\{\pi^2/[100(1-\cos(\pi/10))],4\log5+24\log(2/w_-)+\log[2/(1+\cos(\pi/5))]\}$.

## Local mass and relative cost

Fourier inversion yields $P_0=(2\pi)^{-1}\int_{-\pi}^{\pi}\varphi_L(t)dt\asymp1/L$, and

$$P_0-P_k=(2\pi)^{-1}\int_{-\pi}^{\pi}(1-\cos kt)\varphi_L(t)dt\asymp L^{-1}\min(1,k^2/L^2).$$

For the upper bounds use $1-\cos t\ge2t^2/\pi^2$ on the Fourier circle and $1-\cos(kt)\le\min(2,k^2t^2/2)$. For the lower side $\varphi_L(t)\ge e^{-3C}$ on $|t|\le1/L$. The difference integral there gives $e^{-3C}[1-\sin(k/L)/(k/L)]/(\pi L)$. The bracket is comparable to $\min(1,k^2/L^2)$ by Taylor at zero, strict positivity off zero, and its limit one at infinity. In particular zero is the unique mode, $P_1/P_0=1-\Theta(L^{-2})$, and $P_k>0$ throughout a sufficiently narrow central band $|k|\le\epsilon L$ once L is large enough.

Write $\Delta_k=P_0-P_k$. The global inequality $|1-\cos v-v^2/2|\le v^4/24$ and $\int t^4\varphi_L(t)dt=O(L^{-5})$ imply

$$|\Delta_k-k^2\Delta_1|\le C_1(k^4+k^2)L^{-5}.$$

As $\Delta_1\asymp L^{-3}$, its k² multiple has relative error $O(k^2/L^2)$ for integers $k\ne0$. Let $x_k=\Delta_k/P_0$. Choose a universal $\epsilon>0$ small enough that $0\le x_k\le1/2$ when $1\le|k|\le\epsilon L$. Uniformly there, $-\log(1-x_k)=x_k[1+O(x_k)]$. Therefore

$$U_L(1)\asymp L^{-2},\qquad \frac{U_L(k)}{U_L(1)}=k^2[1+O(k^2/L^2)].$$

In particular the relative error tends to zero for every sequence $1\le|k|=o(L)$, uniformly in the surrounding host. This compares probabilities within the ordinary unconditioned flux distribution. The auxiliary real phase source is an exact way of measuring its Fourier transform. The ratio assigns no global torus twist, free-field action or particle energy to the different integers.

## What decides the absolute coefficient

The existing variance upper bound makes $J_L/L$ tight. Along any weakly converging subsequence let $\phi(u)$ be the limit characteristic function. The physical bounds imply $e^{-3Cu^2}\le\phi(u)\le e^{-3\beta u^2}$. Fourier inversion gives an entire density g with $g(0)>0$ and $g''(0)<0$. On $[-\pi L,\pi L]$ the integrands $\varphi_L(u/L)$ are dominated by $\exp(-12\beta u^2/\pi^2)$. Dominated convergence first gives $LP_0\to g(0)$ and then $L^3\Delta_1\to-g''(0)/2$ by $L^2(1-\cos(u/L))\le u^2/2$. Consequently

$$L^2U_L(1)\longrightarrow -g''(0)/[2g(0)]$$

on this subsequence. Uniqueness of this curvature ratio for every actual subsequential limit is necessary and sufficient for an absolute limiting coefficient. A unique complete limiting law would suffice and is stronger.

The two-sided Fourier estimates, even with an exactly fixed variance coefficient, do not by themselves give this uniqueness. As an auxiliary counterexample take $N=L^2$ independent lazy symmetric ternary steps of variance $v$, with characteristic function $[1-v(1-\cos t)]^N$. Along one subsequence take $v=1/8$; along the other take the equal mixture of the entire N-step laws with $v=1/12$ and $1/6$. Both have variance $N/8$ and admit the same positive Fourier-circle envelopes. Expanding the fixed-u logarithm gives respectively a centred Gaussian and a mixture of two centred Gaussians. The corresponding limiting curvature ratios are 4 and $9-3\sqrt{2}$. These distinct limits demonstrate the precise insufficiency of the bounds; the example is an auxiliary probability model. The actual Born coefficient remains an open question.
