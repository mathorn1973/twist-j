# An exact external Born flux law outside all periodized Gaussians

Reservation #2227 on Public Canon v119. This probe uses the native plaquette weight of PHOTON-WINDOW-COORDINATES, up to a common positive normalization. Its specific carrier is the finite periodic cubical (2,2,2,1) torus with all link fields summed. Each ordinary positively oriented plaquette is counted once per base site even when opposite directions wrap between the same two sites. A unit period in direction 3 leaves a genuine link variable at each site. This carrier is specified explicitly and is outside the all-lengths-at-least-two hypothesis of #2209.

## Equation and physical carrier

Let A be Z₅-valued modulo-five link variables, f their oriented plaquette curl and w(f)=1+cos(2πf/5). Let Z_q be the sum of the product of these weights with q added on every 23 face at x₂=x₃=0, for q∈Z₅. Write R_q=Z_q/Z_0 and F_q=−log R_q. The proposed finite observation is the exact pair

    R₁=(1827365663+738084381√5)/9014111808,
    R₂=(1827365663−738084381√5)/9014111808,
    R₂ < R₁⁴.

The benchmark to be tested is the entire one-parameter family G_j(a)=Σₙ exp[−a(j+5n)²], a>0, normalized by G₀(a). The endpoint, the one-quantum and the two-quantum weights cannot all be proportional to this family on this carrier. The observable is the ratio of external-background partition functions. The probability cost of an unconditioned integer aperture current in #2217 is a different measurement.

## Reduction and independent finite calculations

For μ=0,1,2 periodicity of direction 3 gives f_{μ3}(x)=A₃(x+e_μ)−A₃(x). Thus the positive 012 gauge factor is independent of every compact-direction spin A₃ and of the 23 source, and cancels in the ratio. The remaining system is exactly an eight-spin 2×2×2 torus. Exactly four forward bonds in the 2 direction from x₂=0 are twisted. The four return bonds from x₂=1 are separate factors and are untwisted. The global simultaneous spin shift is free even in the twisted background. Fixing one reference spin multiplies all sectors by the same factor.

The first calculation sums over the remaining 5⁷ configurations, using the exact scaled weights 4w(0)=8, 4w(±1)=3+√5 and 4w(±2)=3−√5. A second calculation works on a four-site slice transverse to direction 2. In the discrete Fourier basis the one-spin transfer coefficients are proportional to τ(0)=2, τ(±1)=1 and τ(±2)=0. The temporal four-spin kernel has only 3⁴ nonzero modes p∈{−1,0,1}⁴, of total charge h=Σp mod 5 and weight d(p)=∏τ(p_i). Expand the eight spatial bonds of one slice into their 3⁸ Fourier currents. Their boundary histogram H(b) has weights ∏τ and satisfies H(b)=H(−b). On each fixed-charge set the spatial multiplication has matrix H(p−p′). A single step therefore has matrix M_h(p,p′)=H(p−p′)d(p′), up to a common scale. This follows by the finite Fourier character sum at each of the four spins. The temporal twist on one of the two steps is the global spin-translation character ζ^{hq}, so Z_q is proportional to Σ_h ζ^{hq} Tr(M_h²). Reversing the chosen Fourier sign exchanges the two conjugate terms. Check both computations exactly in ℚ(√5), including q=0,3,4, and the absence of the discarded gauge factor from every ratio.

## Uniform Gaussian bound

Write B_j=G_j/G₀ and m=(3+√5)/2. We prove B₂>B₁⁴ for every a>0. This is equivalent to F₂<4F₁ for these Gaussian costs. Both scales and the joining regime are included.

If 0<a≤1/4, the five discrete Fourier coefficients of G are positive. Indeed the coefficient of index h equals the sum over l∈ℤ of e^(−al²) exp(−2πihl/5). Poisson summation of the real Gaussian expresses it as a positive constant times Σₘ exp[−π²(m+h/5)²/a]. For every residue h, 1−cos(4πh/5) ≤ m[1−cos(2πh/5)]. Fourier inversion therefore gives (1−B₂)/(1−B₁)≤m. Also B₁<1 by strict positivity of the nontrivial Fourier coefficients. Pairing ±n in G₁ gives B₁≥e^(−a)>3/4. The last inequality follows from e^(1/4)<Σ_{k≥0}(1/4)^k=4/3. Now 1+B₁+B₁²+B₁³>1+3/4+(3/4)²+(3/4)³>m, so 1−B₂<1−B₁⁴.

For a≥1/4 let y=e^(−5a)<3/10, since the first four terms through degree three of the positive exponential series already give exp(5/4)>10/3. Put Z=Σ y^(5n²), M_j=Σ y^(5n²−2jn)/Z. Then B_j=e^(−aj²) M_j. For n≠0, 5n²−2n≥3|n|. Geometric sums give M₁≤(1+y³)/(1−y³) and Z≤(1+y⁵)/(1−y⁵). The terms n=0,1 give M₂≥(1+y)/Z. The elementary series bound log[(1+u)/(1−u)]≤2u/(1−u²) and log(1+y)≥y/(1+y) imply

    4 log[(1+y³)/(1−y³)] + log[(1+y⁵)/(1−y⁵)]
      ≤ 8y³/(1−y⁶) + 2y⁵/(1−y¹⁰) < y/(1+y) ≤ log(1+y).

The strict step follows after dividing by y from (8·9/100+2·81/10000)·1000/999<10/13. Thus M₂>M₁⁴ and the factors e^(−4a) cancel. The coefficient four is sharp in the limit a→∞ since the shortest representatives of classes 0,1,2 are unique and have squares 0,1,4. At a→0 the first nonconstant Poisson harmonic gives F₂/F₁→m. The proof at finite a uses no fitted parameter.

## Source code, scope and prospective gates

The accepted standard-library verifier is verify.py. First obtain both physical ratios independently from the direct spin and Fourier-current calculations above. Check the displayed exact values and reversed strict inequality by integer arithmetic in ℚ(√5). Check the rational and exponential-series inequalities in the analytic bounds. As an independent computational audit of the crossover use x=e^(−a) on the full closed rational interval [3/4,4/5], which contains exp(−1/4). Divide this interval into 64 equal rational subintervals. On each, bound directly the three original sums G_j=Σ x^((j+5n)²), using n=−3,…,3 and a common two-tail bound 10(4/5)^324. Require the interval lower bound on G₂G₀³ to exceed the interval upper bound on G₁⁴ everywhere, including the endpoints. This audit is finite and separate from the analytic proof of strictness over the entire half-line.

The action layer is L6 finite-volume Euclidean partition ratios conditional on the specified L4 action. A single disagreement of the native direct and Fourier sums, either proposed exact value, the sign of the physical inequality, or any of the frozen crossover and scalar gates falsifies the probe. No mass, vacuum dispersion, continuum limit, isotropic thermodynamic law or relation between the two observables in #2217 is inferred. The exact result is limited to this carrier, stack orientation and Gaussian family.
