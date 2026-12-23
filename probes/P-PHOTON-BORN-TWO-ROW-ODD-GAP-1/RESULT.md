# Uniform odd temporal mass on two spatial rows at the Born point

**Disposition.** The proof and both formal Linux audits pass within the frozen L4 geometry. For every m≥1 an open spatial rectangle of 2×m plaquettes with the fixed Born action has its entire positive-support, charge-conjugation-odd transfer spectrum bounded by

$$
\frac{\|T_m|_{\rm odd}\|}{\lambda_1(T_m)}
\le \frac{9+\sqrt{33}}{16}<1,
\qquad E_{\rm odd}\ge \log\frac{16}{9+\sqrt{33}}.
$$

Energy is relative to the Perron vacuum and time is measured in single lattice steps. This covers the state created by a bounded odd observable acting on the even vacuum, including the imaginary part of an oriented face holonomy after compression to the physical support. It does not assert overlap with any particular odd level or determine a physical mass in SI units.

The two exterior transverse links of a one-row face become one per face in the two-row geometry. The true spacetime component now carries activity 1/2 per occupied site. Its three possible nonempty transverse masks each cost 1/4 including the rung. After fixing a path through its projection, attached trees contribute at most 1/2 per added edge, whereas the path has transfer spectral radius (9+√33)/32. The ratio between the two bounds gives the explicit decay. Summing finite auxiliary iid cluster probabilities costs at most one. Reversal of signs on entire components and the physical-sector spectral intertwiner extend the result to all odd vectors. [Complete proof](PREREG.md)

Both independent Linux runs reproduced the 354-byte output. They checked native incidence for every label on a 2×3 rectangle, the exact radical eigenpair, 24 path lengths, two four-time partition traces and the signed-row involution. On the 2×2×4 cylinder all 37,293 candidate component-deletion inequalities and 167 distinct projected activity bounds passed. No frozen falsifier fired. The spectral inequality is uniform by the written proof; the finite cases audit its premises. [Run and output hashes](RUN.md)

This is a candidate theorem for two spatial rows under review. The higher-width, full cubic, even-sector and PHOTON-MASSLESS-PHASE questions retain their distinct scopes. The probe was pinned against Public Canon v119 and changes no Canon content or status.
