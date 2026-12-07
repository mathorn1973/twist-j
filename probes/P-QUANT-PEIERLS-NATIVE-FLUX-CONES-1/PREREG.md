# Magnetic Bloch cones and spin pairing at the two native fluxes

## Carrier and question

[Reservation #2275](https://github.com/mathorn1973/twist-j/issues/2275), Public Canon v119 at 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. Consider a specified external L6 tight-binding completion relevant to QUANT-SUBSTRATE. This is a single-particle Hamiltonian in two spatial dimensions, using lattice units and a fixed laboratory spin basis. Its microscopic directions, finite differences, hopping, charge phases and spin coupling are part of its definition. For testing the actual five-valued flux, set q=5 and p=±1,±2. The general determinant statement uses odd q≥3 and coprime p. A uniform field of one plaquette phase 2πp/q represents a fixed flux per cell. The flux per cell stays finite here. The Zeeman and cyclotron weak-field continuum problem has its own limiting procedure.

On the q-orbital magnetic Bloch fiber take U=e^(ix)S with S e_n=e_(n+1), V=e^(iy)diag(ζ^(pn)), ζ=e^(2πi/q), so UV=ζ^(−p)VU. Write P_x=(U−U†)/(2i), P_y=(V−V†)/(2i), Q=P_x+iP_y and D=σ_x P_x+σ_y P_y, with D off diagonal in Q†,Q. We ask for the exact bottom of the squared Hamiltonian H=D²/(2m), m>0, the presence or absence of an exactly flat lowest Landau band, and the full normalized low-energy state counts per original lattice site.

Magnetic tight binding and its Dirac spectrum have an established literature. Indeed A=−iσ_x U, B=−iσ_y V obey AB=−ζ^(−p)BA and D=(A+A†+B+B†)/2. For these odd q the factor is a primitive root of order 2q. On a 2q-dimensional fiber this is the magnetic square-lattice Harper algebra at the shifted half flux. Our checks specialize the node velocities, spin pairing and state counts to the fixed laboratory operator and the two native flux magnitudes. [Kimura, Hofstadter problem in higher dimensions](https://academic.oup.com/ptep/article/2014/10/103B05/1545219) and [Endrődi, QCD in magnetic fields](https://arxiv.org/abs/1410.8028).

## Zeros, weights and velocity

Set W=2iQ. Its determinant is a Laurent polynomial in z=e^(ix), w=e^(iy). Conjugation by powers of S and by the magnetic clock permits independent multiplication of z or w by ζ. Thus all exponents are multiples of q. Every datum in each determinant term consumes exactly one of z,z⁻¹,w,w⁻¹ in each of q factors. Its exponents have sum of absolute values at most q and the same total parity as q. For q odd these facts leave just four monomials. Since det S=1 and the magnetic clock has determinant one at odd q, their pure determinants give

    det W = z^q−z^(−q)+i^q(w^q−w^(−q)) = 2i[sin(qx)+i^q sin(qy)].

Both sines must vanish. In the central holonomy torus (qx,qy) modulo 2π this gives four points. In a physical magnetic Brillouin rectangle of width 2π/q in x and 2π in y there are 4q points, counting the periodic edges once. The magnetic Brillouin measure per original site is dx dy/(2π)² with q orbitals for each spin. The zero singular value of W is simple at each such point: a nonzero first derivative of the determinant forces its adjugate to be nonzero. Hence D has one zero in each spin component. Everywhere else Q is invertible. In particular the zero band has zero Bloch area. The winding of det Q around the nodes is ±1 with signs alternating on the grid and net zero.

Let C be the sum of squared absolute values of all (q−1)-minors at the node. At rank q−1 it equals the product of squared nonzero singular values of W. Their product is continuous and stays positive locally. The exact determinant has leading absolute value 2q|δk|, so the bottom positive Dirac energy is (q/√C)|δk|+O(|δk|²). Nonzero singular values stay a finite distance away from zero on a sufficiently small neighborhood. Compactness gives the necessary positive lower bound on the complement of those neighborhoods. At q=5 direct cyclotomic evaluation at all four central holonomies gives

    C_(±1)=(235+25√5)/2,    C_(±2)=(235−25√5)/2.
    v_p=5/√C_p.

The physical replicas have the same C by unitary conjugation. Thus the unit-flux speed is approximately 0.41458 and the double-flux speed approximately 0.52837 in the declared lattice units. With one spin pair and positive energy counted once for D, the four-q cones give

    N_D(0<E'≤E)=q E²/(π v_p²)+o(E²),
    N_H(0≤E'≤E)=4m q E/(π v_p²)+o(E).

The second formula includes both spin components and the zero-measure isolated nodes. It compares actual integrated states per original lattice site. The ratio of the leading H coefficients at |p|=1 versus |p|=2 is (235+25√5)/(235−25√5). Independently of Bloch invariance, for any finite square Q the two squared spin blocks Q†Q and QQ† have exactly the same spectrum, including null multiplicity. Their complete thermal traces therefore agree. A spin-selective preparation or an additional Pauli term would define a different measurement. This finite-flux calculation neither derives a physical substrate coupling nor fixes a radiative Schwinger coefficient.

## Controls, code and decision

The sole accepted verifier is verify.py, SHA-256 0db2031480b50008d623c7ad27ba265dee1c75a156129eea068ade86fdc8d954, 4570 bytes. The analytic derivation and exploratory q=5 cofactor evaluation are disclosed before pin. No future data or fits are used. From the frozen public candidate test all 25 cofactors and the determinant at each of four central holonomies for all four signed nonzero Z5 fluxes in ℤ[ζ₂₀]. Test also the determinant across independent two-variable samples. A separate F421 elimination will test 84 twisted fibers at q=3,5,7. Check the magnetic Brillouin multiplicities and total node winding. Every comparison is exact. Any mismatch, missing factor of two, incorrect normalization per site, extraneous flat zero-energy band or incorrect assumed flux invalidates the associated claim. Run the formal checks on clean independent Linux architectures only after public readback.
