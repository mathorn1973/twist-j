# First momentum on a periodic ring with two collapsed spatial directions

NON-CANONICAL. The spatial volume is L × 1 × 1, Euclidean time is infinite, and the one-step plaquette weight is w(s)=1+cos(2πs/5). All normalization and detector values below are in lattice units.

Write u_x=A_y(x). Then F_xy=u_(x+1)−u_x and F_ty is a time increment of u, since the y-period is one. The A_z spin ring, x,t gauge factor and constant yz plaquettes cancel from the normalized detector correlation. This extends the factorization of [the four-site calculation](https://github.com/mathorn1973/twist-j/pull/2231) to each finite L. The complete spin transfer acting in the resulting channel is T=√W K √W, with spatial multiplication W=∏_x w(u_(x+1)−u_x) and independent one-spin temporal convolutions K. Strict positivity of all primary entries makes the vacuum simple, neutral, translation-invariant and even under spin reversal.

The detector is O=Σ_x exp(2πix/L) sin(2πF_xy(x)/5)/√L. The spatial momentum is fixed separately on each size. Its vacuum vector is odd under spin reversal and neutral under uniform spin shifts. On this neutral space a configuration can be written with u_(L−1)=0 and Haar probability 5^−(L−1). Each temporal Fourier coordinate e_x lies in {−1,0,1} on the positive spectrum. Neutrality is Σ e_x=0 modulo 5. All such coordinates, including total ±5 where present, enter the calculation.

Let F be the unitary Fourier synthesis on the relative spins, with columns restricted to these supported coordinates, and D_ee=2^(−#{x:e_x≠0}/2). Then B=√W F D has T=B B†, and the compressed matrix A=B†B=D F† W F D is positive definite. Group orbits of translations and spin reversal give complete orthonormal bases in the chosen vacuum and odd momentum blocks. The program diagonalizes both entire blocks in double precision. If A v=α v for the normalized leading vacuum vector, the primary vacuum is ψ=Bv/√α. For Q the projector onto the largest odd-block eigenvalue β, the full equal-time norm and peak strength are

    C0 = ||Oψ||²
    Z  = ||Q B† Oψ||² / β
    E  = −log(β/α)

The propagated source is checked to lie in the complete stated block. The contact at transfer eigenvalue zero is included in C0. Its fraction is computed by subtracting the positive-energy spectral weights from one. The computed next distinct ratio and residual refer to the odd block after all its eigenvalues have been enumerated. These are floating-point results. At L=4 the independent rational interval spectrum supplies a known check. At L=3,4,5 a separate primary-spin calculation builds every matrix entry by summing the five possible common time-step shifts; it compares the ratio, absolute weight, full norm, fraction and contact. Other spectator excitations are outside the active spin ring. The cubic-volume massless-phase obligation remains open.
