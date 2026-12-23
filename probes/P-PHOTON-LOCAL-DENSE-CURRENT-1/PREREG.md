# Local dense-current probabilities at the four-dimensional Born coupling

Owner A. M. Thorn. Formal claim [#2203](https://github.com/mathorn1973/twist-j/issues/2203). Authority Public Canon v119 on `25a055708bdc3342d6ccd387dbb29b7a02bdfdea`. Branch `probe/P-PHOTON-LOCAL-DENSE-CURRENT-1`.

## Six-field test contract

1. **Equation.** Prove the two-sided four-dimensional logarithmic order for each of the two local events $G\subseteq H$ specified below. In particular $\limsup L^{-4}\log\mu(H)\le -B(5\rho-1)<0$ and $\mu(G)\ge\exp(-C L^4)$ for any feasible prescribed sequence at density $1/5<\rho\le 2/5$. The upper coefficient is a bound; the exact limiting rate is not supplied.
2. **Code.** Accepted standard-library `verify.py` SHA-256 `8735d296260191a0cd594d403f729fbd86a2783350571df6dd3003d74b7ce037`. G1 exhausts the full mod-five two-cycle space of the 26-plaquette finite control described below, filters ternary representatives, and checks exact weighted probabilities, vacancy, insertion, and three moment bounds. G2 compares all 64 nonnegative source masks on a $2\times3$ rectangle with all finite reservoir cuts and independent directed integer flows. G3 reconstructs a new larger signed four-dimensional current by programming the horizontal rings and distinct transverse walls directly, checks its entire integer boundary and the local cone. G4 compares an independent spatial-grid sum with the exact finite shell corrections and rationally encloses the optimised endpoint coefficient.
3. **Carrier and data.** The full measurement uses the original periodic four-dimensional $\mathbb Z_5$ plaquette model at fixed Born weight $1+\cos(2\pi f/5)$. Its dual probability is $\mu(n)=Z^{-1}2^{-|\operatorname{supp}n|}$ on ternary two-chains with $\partial n\equiv0\pmod5$. All four host periods can vary independently and must each be at least $10(L+4)$. The separate finite control has freely summed links and all included plaquettes at the same coupling. It is an auxiliary exact test and does not replace the full periodic measure. No fitted or empirical input enters.
4. **Systematics.** Work with signed integer currents $\partial n$, including their factor five, before taking transverse sums. Keep the integrated event $H$ and the individually measured event $G$ distinct. The exterior of the measurement fluctuates in both. The lower bound needs an actually admissible array, a local vacancy event and a bounded-size filling. For the upper bound the inherited full-measure moment inequality applies to deterministic real face weights without assuming independence. Distinguish the volume of the tested region from the number of linear constraints. Fix the density independently of L in the limiting assertion.
5. **Failure threshold.** A violation of the local cone, a feasible array that lacks the stated uniform-size witness, an invalid vacancy or source inequality, an incorrect asymptotic coefficient, or any mismatch in frozen G1–G4 rejects the affected claim. Formal Linux reproductions must exit zero with empty stderr and byte-identical scientific output. Follow repository policy for any failed formal run.
6. **Decision.** If the proof and pinned gates pass, accept the stated local probability order in the original measure. The result concerns dense unbalanced local current measurements. The bulk photon mass and the isotropic Coulomb phase remain separate open questions.

**Action layer.** L6, probability in the full finite-volume Born ensemble. Uniform inequalities hold as the host periods grow beyond the named embedding threshold.

**Prior work and exploration.** The full-measure face-source moment inequality is already in [#1241, proof §2](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/notes/C-PHOTON-SECTOR-ORIENTATION-CANCELLATION-N/PROOF.md). Positivity under deletion is a standard finite character-expansion inequality. The variational two-source cost is separately treated in [#2202](https://github.com/mathorn1973/twist-j/pull/2202). The local cone, the compact ring construction, both event definitions and the predicted bounds were known before the pin. Separate readers audited the geometric lift and the probability argument. Preliminary tests included individual witnesses and small haloes. The new exact finite-control enumeration, family of all rectangular cut masks, affine-colour held-out witness and rate cross-checks have not been executed before registration.

## Events and theorem

Fix the positively oriented xy unit plaquette $P$ at planar coordinate zero. Let $U=\{0,\ldots,L-1\}^2$ in the transverse zt factor and $S\subseteq U$, $N=|S|$, $g_y=5\mathbf1_S(y)$. Say the array is feasible when a finite-support ternary integer two-chain on $\mathbb Z^4$ has complete boundary $\sum_y g_y\partial P_y$. Put $E=5N-L^2>0$, $R=\lfloor E/(4L)\rfloor$ and let $D_R$ be all planar footprint squares at Manhattan distance at most R from P. Consider every oriented common edge e between two neighbouring footprint squares in $D_R$. The value of $\partial P$ at e is zero except on the four sides of P.

- $H$ requires $\sum_{y\in U}(\partial n)_{e,y}=5N(\partial P)_e$ on each of these edges.
- $G$ requires $(\partial n)_{e,y}=g_y(\partial P)_e$ on each of the same edges and each $y\in U$.

The weak event $H$ specifies $O(R^2)$ sums, each over $L^2$ transverse positions. Individual currents within a measured sum are free. The stronger event still leaves all other links unrestricted. For every feasible array there is an absolute C independent of S,L and the host such that

$$e^{-CL^4}\le\mu(G)\le\mu(H)\le\exp\left[-L^2\sum_{r=1}^R4r I(z_r)\right],\qquad z_r=(E-4Lr)/L^2,$$

$$I(z)=\tfrac12[(1+z)\log(1+z)+(1-z)\log(1-z)].$$

Use continuous endpoint values. If $N/L^2\to\rho>1/5$ through feasible arrays, $e=5\rho-1\le1$ and

$$\limsup L^{-4}\log\mu(H)\le-B(e),\qquad B(e)=\tfrac14\int_0^e(e-z)I(z)\,dz\ge e^4/96+e^6/1440.$$

Both local events consequently have negative log probabilities of order $L^4$. At $e=1$ the bounding coefficient is $(8\log 2-5)/48$.

## Upper bound in the full periodic ensemble

Let $V(x)=\sum_{y\in U} n_{xy}(x,y)$ for planar footprint x, and $W(x)=5N\mathbf1_P(x)-V(x)$. On a common edge of adjacent footprints the two horizontal plaquette contributions have opposite signs. Summation over U of the four possible mixed plaquettes on each transverse site telescopes to the boundary of U, leaving at most $4L$ unit incidences along that planar edge. The definition of H therefore implies $|W(x)-W(x')|\le4L$ for all neighbouring footprints in the disk. Since $|V(P)|\le L^2$, $W(P)\ge E$. Consequently $-V(x)\ge E-4Lr$ whenever $1\le d(x,P)=r\le R$. Only interior edges of the measured disk are used.

The inherited full-measure inequality is $\mathbb E\exp\langle h,n\rangle\le\prod_p\cosh h_p$ for arbitrary real face coefficients h. For completeness, Fourier-expand the physical link partition sum with plaquette arguments shifted by $-ih_p$. Its ratio to the original partition sum is the moment generating function. Taking absolute values replaces $|1+\cos(u-ih_p)|$ by $\cosh h_p+\cos u$. Its finite Fourier coefficients equal the original ones with the empty coefficient multiplied by $\cosh h_p$. Positivity of the dual weights gives the asserted product bound on the same periodic complex, without any restriction on its harmonic sectors.

Choose $h=-\operatorname{arctanh}z_r$ on each horizontal plaquette over a distance-r footprint and $y\in U$, zero elsewhere. Every measured aggregate has the needed fixed sign on H. The exponential Markov bound and $\sup_t(tz-\log\cosh t)=I(z)$ give the finite upper estimate. If $z_r=1$ use the limit in t. Feasibility implies $E-4L\le L^2$ by the cut on U below. The $4r$ footprints in a shell give the limiting coefficient $B(e)$ by a Riemann sum. Twice differentiating $I$ gives $I''=1/(1-z^2)$; hence $B^{(4)}(e)=1/[4(1-e^2)]$ with its first four initial Taylor data zero. This proves the two displayed coefficient terms. At $e=1$, integrating $\frac1{24}(1-u)^2/(1+u)$ over $0\le u\le1$ gives the stated endpoint.

## Compact native witness for every feasible positive array

Fix one oriented edge of P. Its full target implies $g=a+\operatorname{div} b$ on the transverse lattice with $|a_y|\le2$ from the two horizontal neighbours and $|b|\le1$ from the mixed faces. Divergence counts net outgoing flux. Every finite transverse set $V$ therefore satisfies $\sum_{V}g\le2|V|+|\delta V|$.

For nonnegative g these inequalities conversely give an integral solution $0\le a\le2$, $|b|\le1$ on the graph of U with a single exterior neighbour layer, zero beyond. Connect a supersource to each demanded site with capacity $g_y$ and every vertex to a sink with capacity two. Each transverse bond has unit capacity in either direction. The finite max-flow min-cut theorem yields the full demanded flow if every vertex subset has enough collection and outgoing capacity. For a subset Q of the finite graph put $V=Q\cap U$. Its demand is unchanged. Every infinite-lattice bond leaving V is inside the graph; bonds no longer counted after enlarging V to Q have distinct outside endpoints in Q, since an external vertex has at most one neighbour in the rectangle U. Thus $2|Q|+|\delta_{graph}Q|\ge2|V|+|\delta V|$. Integer capacities give integer flows. Subtract opposing bond flows if necessary. The collector flow is a and the lattice flux is b.

Let $D=\{a=2\}$, let $M=L+3$, and translate in a transverse coordinate direction $v$. Define $F_0=\mathbf1_{a>0}+\mathbf1_{D+Mv}$. The shifted set is disjoint from the initial halo. For $1\le j\le M+1$ put $F_j=\mathbf1_{D+(M-j+1)v}-\mathbf1_D$. Then $F_0-F_1=a$, $F_{M+1}=0$, and every $F_j$ is ternary, including where shifted and unshifted copies overlap. Set $b_0=b$. For $j>0$, translation of one copy by one step gives a bond flow with $\operatorname{div} b_j=F_{j+1}-F_j$; distinct translated sites use distinct bonds. Take the sign corresponding to outgoing divergence.

Let $C_j$ be the oriented planar square patch of side $2j+1$, concentric with $C_0=P$. Its boundary edge sets at different j are disjoint. The finite native filling is

$$n^*=\sum_{j=0}^M \big[C_j\times(F_j-F_{j+1})+\partial C_j\times b_j\big].$$

At a planar face in ring $C_k\setminus C_{k-1}$ the horizontal factors telescope to $F_k$. All mixed walls have distinct boundary footprints by layer. The cubical product boundary contributes $\partial C_j\times(F_j-F_{j+1}+\operatorname{div} b_j)$, leaving exactly $\partial P\times g$. The planar rings together have $O(L^2)$ faces and the sum of their perimeters is also $O(L^2)$. Each $F_j$ and $b_j$ uses $O(L^2)$ transverse cells. Thus $|\operatorname{supp}n^*|\le C_1L^4$ and each coordinate span is $O(L)$, directly bounded by the stated embedding threshold.

The cut on U gives $5N\le2L^2+4L$, so every limiting density satisfies $\rho\le2/5$. This interval is nonempty all the way to its endpoint. Colour transverse sites by $z+2t\bmod5$ and occupy two colour classes. Each source sends one unit to each of its three neighbours of the other classes and every nonsource receives two. Thus the whole periodic pattern has $g=2+\operatorname{div}b$. Finite restrictions and thinnings inherit the inequalities by positivity and are feasible by the preceding construction. This supplies examples at every $1/5<\rho\le2/5$.

## Insertion and lower bound

In the periodic host let K contain the support of $n^*$ and every plaquette incident to any individually measured edge $(e,y)$, $y\in U$. All the latter faces together number at most $CL^2(1+R)^2=O(L^4)$. The probability that all K are empty is at least $2^{-|K|}$. In the physical link representation, forcing their Fourier labels to zero deletes factors $w(f)=1+\cos(2\pi f/5)$ whose constant coefficient is one. The undeleted factors are nonnegative and $w\le2$, so the original partition sum is at most $2^{|K|}$ times the deleted one. On such vacant configurations, adding the embedded $n^*$ injects into G, keeps all field coefficients ternary, preserves full mod-five closure and changes the dual weight by exactly $2^{-|\mathrm{supp} n^*|}$. This proves the host-uniform exponential lower bound.

## Finite independent control

G1 uses a native elementary xy square and four signed transverse unit cups with the same boundary. A sixth-face cubic surface attaches on the positive-z cap. The resulting 26-face subcomplex has a spectator degree of freedom coupled through the shared cap. The control builds the full edge-face incidence matrix and enumerates its nullspace over $\mathbb F_5$, rather than enumerating only the proposed witness family. Positive and negative entire target currents, vacancy probabilities, direct weighted moments at real sources proportional to $\log2$, and the shifted native witness are checked using integer weights scaled by $2^{26}$. G3 uses an $8\times8$ box with the two colours specified in the verifier and one prescribed vacancy. G4 compares independent grid and shell sums at four fixed sizes and encloses the endpoint coefficient using the positive Taylor series and an independent rational interval for $\log2$. These controls audit the finite ingredients. The analytic argument supplies the claims for all arrays, all larger hosts, and the asymptotic quantifiers.
