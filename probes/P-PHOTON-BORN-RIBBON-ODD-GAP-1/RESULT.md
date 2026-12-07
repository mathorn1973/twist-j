# Uniform odd-sector temporal gap on an open plaquette ribbon

**Status.** Proof survives at the preregistered L4 scope. The three exact finite premise audits passed on Linux aarch64 and x86_64. This is a candidate theorem for a reduced spatial geometry under review.

For every number $m\ge1$ of edge-sharing square plaquettes in a single open row, the unmodified positive Born plaquette action obeys

$$\frac{\|T_m|_{\mathrm{odd}}\|}{\lambda_1(T_m)}\le\frac34,\qquad E_{\mathrm{odd}}\ge\log(4/3).$$

Here charge conjugation reverses link phases, a time step has unit length and energy is relative to the Perron vacuum on the positive Gauss support. All odd physical transfer eigenvectors obey the bound. A bounded odd observable acting on the vacuum therefore has temporal autocorrelation bounded in magnitude by its vacuum squared norm times $(3/4)^t$. This includes the imaginary part of any oriented elementary spatial plaquette holonomy, represented on the physical support by compression of the gauge-invariant multiplication operator $f(g)=\sin(2\pi g_i/5)$. The theorem bounds its correlation whenever it overlaps an odd mode; a specific pole or a lowest-mode overlap is not assumed.

On the dual spacetime strip the occupied face labels form connected components. Each has one independent sign, activity $1/4$ per occupied site and a factor $1/2$ per boundary edge. Deleting a specified component and comparing its weight with iid site percolation bounds the probability that a component joins rows separated by $t$. Testing arbitrary odd row functions and transferring the spectrum by the polar map proves the uniform result. The complete proof and the order of its limits are in [PREREG.md](PREREG.md).

[RUN.md](RUN.md) records two independent clean Linux runs with exit zero, empty stderr and identical 436-byte stdout. The checker compared the exact gauge incidence, the transfer and component partition sums, odd correlations, deletion probabilities and conditional sign flips. No scientific falsifier fired. The cutoff $3/4$ is a proved bound, with no claim of optimality. Three-dimensional cubic slices, the full even sector and the registered PHOTON-MASSLESS-PHASE decision remain outside this proof. No normative Canon status changes in this probe.
