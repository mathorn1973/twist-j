# P-PHOTON-Z5-TEMPORAL-REFINEMENT-1

Public claim [#2185](https://github.com/mathorn1973/twist-j/issues/2185). Frozen prospective protocol. Owner A. M. Thorn. The source is Public Canon v119 at tag `canon-v119`, main `25a055708bdc3342d6ccd387dbb29b7a02bdfdea`. The branch is `probe/P-PHOTON-Z5-TEMPORAL-REFINEMENT-1`.

## Prospective contract

1. **Equation.** Determine the exact time regions and all homogeneous stochastic convolution roots for both five-point kernels, the uniform total-variation exclusions, and the rank bounds, entropy limit and enclosure in the propositions below. Gauss support and the isolated charge-five motif were previously identified in [#1104](https://github.com/mathorn1973/twist-j/pull/1104).
2. **Code.** Accepted verifier `verify.py`, SHA-256 `7b17d50d1495e62487f66940e06db845e2ec5e4e08b8880afb322e56a14d2b54`. G01 checks exact quadratic-field spectra and Jensen identities. G02 checks all 961 nonempty sumset pairs and separation certificates. G03 enumerates six finite graphs by two methods. G04 and G05 test cycle and charge packings on cubic tori. G06 exhausts compatible one-site port signatures, checks reflection and plane insertion and tests independent fillings of blocks of side two.
3. **Carrier and data.** The two normalized kernels on the group of order five, labelled connected graphs, positive spatial multipliers and the three-dimensional periodic cubic slices defined below. No measured parameters enter. Port orientation, zero-mode convention and positive-time definition are fixed below.
4. **Systematics.** Distinguish stochastic convolution roots from spectral powers, congruence from similarity, modulo-five from integer conservation and rank entropy from thermodynamic correlation decay. Exact arithmetic uses integer loops and rational pairs in the quadratic field. Face gluing, seam parity, arbitrary side lengths and the independence of block choices are separate steps.
5. **Failure threshold.** Any admitted counterexample to any asserted bound, sign, root classification, asymptotic enclosure or carrier identification rejects the affected claim. All G01–G06 must pass with exit zero, empty stderr and byte-identical scientific output in the Linux reproductions. An execution or fixture defect follows the repository policy for an incomplete gate. Finite tests alone cannot establish the universal propositions.
6. **Action layer.** L4, finite Euclidean lattice transfer algebra and its explicitly defined sequence of finite spatial volumes. No promotion to an L6 physical photon observable. The wider PHOTON-MASSLESS-PHASE decision requires a correlation or a theorem satisfying its separate hypotheses.

## 1. Carrier and normalization

Write $\phi=(1+\sqrt5)/2$, $G=\mathbb Z/5$, and $\widehat f(j)=\sum_{a\in G}f(a)\exp(-2\pi ija/5)$. Denote by $P_p$ the stochastic one-link transfer with kernel $p(b-a)$, normalized to row sum one. For the primal and dual weights the probabilities and character eigenvalues are

$$
p=(4,\phi^2,\phi^{-2},\phi^{-2},\phi^2)/10,
\qquad \widehat p=(1,1/2,0,0,1/2),
$$

$$
p_d=(2,1,0,0,1)/4,
\qquad \widehat p_d=(1,A,B,B,A),\qquad
A=\phi^2/4,\quad B=\phi^{-2}/4 .
$$

Indeed $2\cos(2\pi/5)=\phi^{-1}$ and $2\cos(4\pi/5)=-\phi$. Normalizing the dual by its own total mass is essential. [Public rational and cyclotomic normalization](https://github.com/mathorn1973/twist-j/tree/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/probes/P-PHOTON-WILSON-VILLAIN-BRIDGE-1)

## 2. Rank on a finite Gauss-invariant space

Let $\Gamma=(V,E)$ be any nonempty finite connected oriented graph with no loops. Parallel labelled edges are permitted. Put $b=|E|-|V|+1$. The slice Hilbert space is $\ell^2(G^E)$ with uniform counting measure. Vertex gauge transformations act by $a\mapsto a+d\lambda$, $(d\lambda)_{xy}=\lambda_y-\lambda_x$. On the invariant subspace let $K=P_p^{\otimes E}$ and $T=MKM$, with $M$ multiplication by any strictly positive vertex-gauge-invariant function. For a finite periodic cubical slice, choosing $M^2$ to be the product of strictly positive spatial Born plaquette weights supplies the Born transfer after gauge projection. Overall positive constants preserve all ranks. No tuning of the positive spatial couplings is needed for this statement.

The characters $\chi_j(a)=\exp(2\pi i\sum_e j_ea_e/5)$ are orthogonal. Gauge averaging projects on $\partial j=0$ in $G^V$, with $\partial$ the signed edge incidence. Fix a spanning tree. The $b$ off-tree labels range freely over $G^b$. Solving the vertex laws inward from the leaves determines the tree labels uniquely, and the final root equation holds since the total divergence vanishes. The Gauss-invariant dimension is $5^b$. The eigenvalue of $K$ on $\chi_j$ is $2^{-|\{e:j_e\ne0\}|}$ when every $j_e$ has a representative in $\{0,-1,1\}$, and zero otherwise. Thus the exact rank is the number of such ternary flows with divergence zero modulo five. Any surviving flow has ternary off-tree labels and is uniquely determined by them. Since $M$ preserves the invariant subspace and is invertible there,

$$
\operatorname{rank}(T)=\operatorname{rank}(K)\le3^b,\qquad
\frac{\operatorname{rank}(T)}{\dim\mathcal H_{\rm Gauss}}\le(3/5)^b.
$$

The range of $MKM$ is $M(\operatorname{ran}K)$. For $b>0$ the nullspace excludes $c\exp(-\tau H)$ with $c,\tau>0$ and a finite self-adjoint Hamiltonian on the entire Gauss-invariant space. On its positive range $T$ admits a logarithm. Congruence by $M$ preserves rank and need not preserve eigenvectors or individual eigenvalues. The cubic finite-slice support and the existence of the supported Hamiltonian were previously established in the public noncanonical [PR #1104, transfer proof](https://github.com/mathorn1973/twist-j/blob/87ccd4b80575143ba1d3418171a7171c6e7d82e4/notes/C-PHOTON-POLE-S1-S7-N/TRANSFER.md). That proof left growth of the support count open.

On the periodic simple cubic $L^3$ lattice with $L\ge3$ one has $b=2L^3+1$. For even $L$, take every other elementary square in each $xy$ plane by checkerboard color and all $L^2$ straight $z$ cycles. Their edge supports are pairwise disjoint (shared vertices are permitted). Each cycle can independently carry $0,+1,-1$ with exact integer Gauss law. Counting gives

$$
3^{L^3/2+L^2}\le\operatorname{rank}T\le3^{2L^3+1}\quad (L\text{ even},\ L\ge4).
$$

The upper bound on the fraction is valid for both parities. The finite charge-five construction in [PR #1104, dynamics](https://github.com/mathorn1973/twist-j/blob/87ccd4b80575143ba1d3418171a7171c6e7d82e4/notes/C-PHOTON-POLE-S1-S7-N/DYNAMICS.md) already distinguishes mod-five from integer divergence. In a $2\times3\times3$ box connect neighboring vertices along $x$ directly and by the four length-three detours through $\pm y,\pm z$. The signed sum has 13 edges, integer divergences $-5,+5$ at its ends, and zero elsewhere. For $6\mid L$, disjoint boxes pack $L^3/18$ copies. Independent choices of the original, reversed or zero current produce $3^{L^3/18}$ distinct allowed modes, among which exactly one has integer divergence zero. This counts independent configurations and gives no probability or free-energy law for them.

## 3. Exact fractional Euclidean time on one link

For $t>0$, $P^t$ denotes the unique nonnegative-spectral power of the self-adjoint positive semidefinite matrix $P$ (with $0^t=0$). This phrase refers to operator positivity; entrywise positivity is tested separately.

For $P_p$, Fourier inversion gives $5P_p^t(0,j)=1+2^{1-t}\cos(2\pi j/5)$. Its minimum is $1-\phi 2^{-t}$ in these units. The stochastic nonnegative entries criterion holds exactly when $t\ge\log_2\phi$.

For $P_{p_d}$ one has $5P_{p_d}^t(0,\pm2)=1-\phi A^t+\phi^{-1}B^t$. Algebra gives $A=\phi^{-1}+\phi^{-2}B$, $\phi^{-1}+\phi^{-2}=1$, $0<B<A<1$. Strict concavity of $x^t$ on positive numbers for $0<t<1$ proves strict negativity. At $t=1$ the entries vanish. Strict convexity gives strict positivity for $t>1$. The entries at $\pm1$ have numerator $(1-B^t)+\phi^{-1}(A^t-B^t)>0$. The diagonal entries and row sums are positive, with all row sums one. Thus $t\ge1$ is necessary and sufficient on this orientation. The identity at $t=0$ is outside both stated positive-time classifications.

The self-adjoint one-link Hamiltonian for the dual is $H=-\log P_{p_d}$. Its nearest-neighbor entries are strictly negative and its next-nearest ones strictly positive. For the latter sign use the strict logarithmic Jensen bound $\log A>\phi^{-2}\log B$; for the former use $\log B<\log A<0$, giving $\phi^{-1}\log A-\phi\log B>0$. These are the derivatives at zero of the corresponding transfer entries with the overall minus sign for $H$. In the triangle $(0,1,2)$ the product $H_{01}H_{12}H_{20}$ is positive. Diagonal multiplication of basis vectors by arbitrary unit phases preserves this product. If all off-diagonal entries were real and nonpositive the same product would be negative. Accordingly no such diagonal change of basis makes the dual one-link Hamiltonian stoquastic. An unrestricted change of basis includes the Fourier basis and lies outside this sign statement.

## 4. All stochastic convolution roots and quantitative separation

A normalized nonnegative kernel commuting with translations on $G$ is $P_q$ for a probability $q$, with no reflection symmetry imposed. Its $m$-step distribution is $q^{*m}$. Let $u=|\widehat q(1)|$, $v=|\widehat q(2)|$. Fourier inversion at the translate whose first harmonic is within $\pi/5$ of angle $\pi$ gives

$$
v\ge (\phi/2)u-1/2 .
$$

For independent $X,Y\sim q$ one has $1-|\widehat q(k)|^2=\mathbb E[1-\cos(2\pi k(X-Y)/5)]$. The maximum ratio of the two deficits ($k=2$ over $k=1$ for nonzero $X-Y$) is $4\cos^2(\pi/5)=\phi^2$. Therefore $v^2\ge1-\phi^2(1-u^2)$.

If $q^{*m}=p$, then $v=0$ while $u=2^{-1/m}\ge1/\sqrt2>1/\phi$ for $m\ge2$, a contradiction. If $q^{*m}=p_d$, its support has three elements. On $G$ every nonempty pair of sets satisfies $|A+B|\ge\min(5,|A|+|B|-1)$; this five-point fact is checked over all 961 nonempty pairs. Hence no $m\ge3$ is possible. For $m=2$, only $\{2,3\}$ squares to the required support; both atoms must have weight $1/2$. This gives the stochastic square root, whose negative Fourier eigenvalue distinguishes it from the nonnegative-spectral square root. In particular neither orientation admits a homogeneous continuous Markov clock on this five-state carrier commuting with translations. Gaussian or Coulomb continuum limits on other carriers require their own criteria.

These exclusions persist at uniform positive total-variation distance, where $d_{\rm TV}(f,g)=\tfrac12\sum_j|f(j)-g(j)|$. A Fourier coefficient changes by at most $2d_{\rm TV}$. If $d_{\rm TV}(q^{*m},p)\le1/1000$, then $u^m>0.49$ and $v^m\le0.002$. For $m=2$, $u>0.7$ and $v^2>(0.8\cdot0.7-0.5)^2>0.002$. For $m=3$, $u>63/80$ and $v^3>(0.8(63/80)-0.5)^3>0.002$. For $m\ge4$, $u^2>0.7$ and $\sum_{j=0}^4u^{2j}>\phi^2$, hence $v^2\ge u^{10}$ and $v^m\ge(u^m)^5>0.49^5>0.002$.

If $d_{\rm TV}(q^{*m},p_d)\le1/100$ and $m\ge3$, then $u^m>0.63$, $v^m<0.12$, and $u^2>0.73$. Now $\sum_{j=0}^3u^{2j}>\phi^2$ gives $v^2\ge u^8$ and $v^m\ge(u^m)^4>0.63^4>0.12$. The same bounds hold for translated and automorphism images of the target since translations preserve character magnitudes and multiplication by a unit simply relabels the two harmonics with their negatives. These are one-link bounds, without a proposed tensorized total-variation bound or arbitrary hidden degrees of freedom.

## 5. Relation to massless phases

Fröhlich and Spencer, *Communications in Mathematical Physics* 83, 411–454 (1982), announce an intermediate massless phase for four-dimensional cyclic gauge groups for sufficiently large order. Their large-order conclusion by itself supplies neither an admissible $N=5$ coupling interval nor comparison constants for the hard-zero Born transfer. This construction uses the finite Born weights at their stated normalization, with no Wilson/Villain coupling match or infinite-volume phase assignment. The new conclusions concern support size and the specified Euclidean clock. They do not decide exponential or power-law decay of a spatial or temporal photon observable in a thermodynamic limit. [Original paper, DOI](https://doi.org/10.1007/BF01213610) · [Canon v119 live decision condition](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/canon/FRONTIER.md)


## 6. Thermodynamic rate of the Gauss-sector rank

Let $N_L$ count the periodic ternary currents on the spatial cubic torus of side $L$. For $l\ge1$, let $F_l$ count fillings of a block of $l^3$ vertices by ternary currents on all internal edges and on all $6l^2$ external half-edges. Impose conservation modulo five at every vertex, including boundary vertices. Each port carries a signed current in the globally positive coordinate direction. An ordered boundary signature records all ports on all six faces. In particular its two opposite face arrays need not agree.

Cutting the torus of side $kl$ into $k^3$ blocks determines a filling of every block and is injective. Hence $N_{kl}\le F_l^{k^3}$. Some signature $b$ has a fiber of size $D\ge F_l/3^{6l^2}$. For even $k$, independently select a filling of this same fiber for each block indexed by $a\in\{0,\ldots,k-1\}^3$. Reflect its vertex coordinates about the center of the block on every axis with odd $a_i$. Write $R=\mathrm{diag}((-1)^{a_i})$. Transform the current, in global edge directions, by $\det(R)R$. An edge whose direction reverses is indexed at its new lower endpoint. Conservation transforms by the common sign $\det R$. Across an interface normal to axis $i$, the two normal reflection parities differ, so both faces read the same original face with the same tangential indexing. The multiplier on the normal component is $\prod_{j\ne i}(-1)^{a_j}$ on both sides. Even $k$ guarantees this property at the periodic seams too. The glued current is valid and restricting and undoing the known reflections recovers every choice. Thus $N_{kl}\ge D^{k^3}$.

For rectangular periodic boxes each side can be increased by one injectively. Insert a plane of vertices into one periodic seam, copy each old crossing current into both segments of its subdivided edge, and put zero on all tangential edges of the new plane. The new vertices conserve, the old incidences are preserved, and removing the inserted plane recovers the input. Starting at side at least two suffices. For fixed $l$ and arbitrary large $L$, squeeze $N_L$ between those for the nearest lower and upper even multiples of $l$. Both bounding side lengths divided by $L$ tend to one. Consequently
$$
\frac{\log F_l}{l^3}-\frac{6\log3}{l}
\le \liminf_{L\to\infty}\frac{\log N_L}{L^3}
\le \limsup_{L\to\infty}\frac{\log N_L}{L^3}
\le \frac{\log F_l}{l^3}.
$$
The width tends to zero, proving existence of $s=\lim_L L^{-3}\log N_L$. Each $F_l$ is a finite integer given by direct enumeration of $3l^2(l-1)+6l^2$ ternary entries with the stated local tests. The enclosure therefore computes $s$ to any prescribed precision in principle. No practical runtime for large $l$ is claimed. The checkerboard and tree bounds give $(\log3)/2\le s\le2\log3$. Since the kinematic Gauss dimension is $5^{2L^3+1}$, the logarithm of the surviving fraction per vertex tends to $s-2\log5<0$. These counts describe the rank of the transfer at one slice, independently of the strictly positive spatial weights, and supply no correlation-length estimate.
