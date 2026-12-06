# Why the native detector has a finite-energy vacuum line on the eight-cube

NON-CANONICAL. This finite-volume statement is independent of Monte Carlo and applies to every periodic spatial side L≥3. Use a single transverse plaquette polarization at the first momentum, with the same spatial factor 1/√V as in the measurements. Its equal-time vacuum response has strictly positive mass at some energy 0<E<∞. The proof yields no numerical energy ceiling or useful volume-uniform lower residue.

Let D be multiplication by the product of the spatial plaquette weights on one time slice. The Born weight at every Z₅ residue is strictly positive. In the Hilbert space of spatial links with normalized Haar measure, let K be the temporal convolution followed by projection onto gauge-invariant functions. Normalize its constant eigenvalue to one. The transfer operator is T=√D K√D. Its unique normalized Perron vector Ω is strictly positive in link coordinates, because the temporal coordinate kernel and D are strictly positive. Gauge, spatial translations and electric center commute with T and fix Ω. Normalize energies by the Perron eigenvalue λ₀.

Let O denote the complex Fourier coefficient of the spatial plaquette sine, regarded first as a function of the links and then as a multiplication operator. A sine consists of two oppositely oriented elementary loop characters with coefficients ±1/(2i). For L≥3 the translated loop characters and their inverses are distinct on the independent links. Each is gauge-invariant, and uses four different links with charges ±1. Single-link convolution by 2+2 cos(2πf/5) has eigenvalues 1, 1/2, 0, 0, 1/2 after the constant normalization. Thus K O=O/16 and ‖O‖²=1/2 for one Fourier polarization.

In particular the vacuum first moment satisfies

    C_vac(1) = ‖√K √D OΩ‖² / λ₀
             ≥ |⟨O, √D OΩ⟩|² / (16 λ₀ ‖O‖²) > 0.

The inequality projects onto the one-dimensional span of O inside the eigenvalue-1/16 subspace of K. The last scalar product integrates |O|² √D Ω and is strictly positive. In the spectral expansion, zero-transfer contact contributes zero at lag one. Nonzero spatial momentum excludes the unique Perron state. At finite volume the remaining sum is finite and nonnegative. At least one strictly positive transfer eigenvalue below λ₀ therefore has positive vacuum weight for the original detector. Its energy and the position of any lower levels with zero detector overlap require additional information.

As an independent check of the actual measuring routine on 8³, the deterministic fixture in ../sheets-eight/q-check places an explicitly known pair of opposite magnetic plaquettes in every polarization in turn. An eight-slice prescribed time modulation fixes all five lag values analytically. A second copy translated by L/2 cancels at the first harmonic and remains visible at the second. The fixture reads the original six Fourier channels and checks both conditions. This is a test of momentum selection and normalization.
