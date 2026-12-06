# P-CONTACT-FIVE-OPTICAL-CYCLE-1

**NON-CANONICAL, L1. Known-result formal audit.** The matched pair, its candidate optimum, the sixteen branches and the candidate uniform minimax value were known from exploratory work before preregistration. This verifier freezes the input pair and the separating vector and adds explicit finite rational error margins. The optical interface and standard quantum-channel laws below are hypotheses. No laboratory observations enter the probe.

The base is Public Canon v118, public main and release commit `ea68c81e46f42bc478adcdd36bd6ddfedbfe23c4`. The source arithmetic is the public integral guarded contact and five-slot path. [Guarded contact](https://github.com/mathorn1973/twist-j/blob/ea68c81e46f42bc478adcdd36bd6ddfedbfe23c4/canon/CANON.md#L14612) · [Five-slot path](https://github.com/mathorn1973/twist-j/tree/ea68c81e46f42bc478adcdd36bd6ddfedbfe23c4/probes/P-CONTACT-FIVE-LEADING-DIRECTION-1)

## 1. Equation

Let \(O=\mathbb Z[j]\) for a primitive fifth root \(j\), \(\rho=j^2\), and \(\pi=1-j\). The input consists of five labelled words. Schedule first \(12,34\), then \(23,45\), with the listed bit order. A pair \((p,q)\) passes iff \(p-q\in2O\), including \(p=q\). A passing gate preserves the sum and multiplies the difference by \(\rho\). A refusal leaves the pair fixed. Write \(F\) for the resulting guarded cycle and \(U_b\) for the linear cycle on one forced four-bit mask \(b\).

Assume the marked embedding \(j=e^{2\pi i/5}\), a fixed phase reference and common fixed gain \(\kappa\ne0\). The input state is \(A_x=|\kappa x\rangle\langle\kappa x|\), a product of five coherent states. Its prescribed output is \(A_{F(x)}\). Use one deterministic completely positive trace-preserving (CPTP) channel \(\Phi\), with the same input-independent auxiliaries for every trial and no preparation label. All outcomes are included. With \(D(\sigma,\tau)=\|\sigma-\tau\|_1/2\), the hypothesis under test gives
\[
\inf_\Phi\sup_{x\in O^5}D(\Phi(A_x),A_{F(x)})=15/16 .
\]
The same value is predicted on the zero-sum carrier with all slots zero modulo \(\pi\). We use the coherent-product squared overlap \(e^{-\|\alpha-\beta\|^2}\), the pure-state distance \(\sqrt{1-|\langle a|b\rangle|^2}\), channel contraction, the effect bound and trace-distance convexity. Each selected \(U_b\) is passive in the marked embedding because its individual factors fix the symmetric mode and phase the antisymmetric mode. The quantum channel of this passive unitary sends \(A_x\) to \(A_{U_bx}\). [Glauber, coherent states](https://doi.org/10.1103/PhysRev.131.2766) · [He and Bergou, passive coherent transformations](https://arxiv.org/abs/0804.4499)

## 2. Code

The accepted verifier is `verify.py`, SHA-256 `cc4afe9db430a237afdfbcdb4ffc8b16038934f7c007772639b165bbf38c3da2`. It uses signed integer coefficients in \(1,j,j^2,j^3\), exact coefficient divisibility, exact Galois substitution and rational Taylor bounds. It uses the Python standard library and reads no external inputs. Run from the repository root with assertions enabled.

~~~sh
python3 -B probes/P-CONTACT-FIVE-OPTICAL-CYCLE-1/verify.py
~~~

The only formal source files in the initial pin are this preregistration and its verifier. Record the public pin and both SHA-256 values before executing the formal gate. The run contract requires exit zero, empty stderr and byte-identical stdout across the two prescribed architectures.

## 3. Carrier or data

Write \(q(z)=\tfrac12\operatorname{Tr}_{\mathbb Q(j)/\mathbb Q}(z\bar z)\), \(Q(x)=\sum_iq(x_i)\). On the finite pair take \(\lvert\kappa\rvert^2=1/10\) and
\[
a=\pi(-\rho,-1,-1+2\rho,j,-j),\qquad
b=\pi(1,-1,-2+\rho,j,-j).
\]
Define \(m=-1+\rho,\ w=\rho^2,\ t_0=\rho j\). Freeze the two literal target fields
\[
Fa=\pi(-\rho,m-w,m+w,t_0,-t_0),\qquad
Fb=\pi(\rho,m-w,-1-\rho+w,t_0,-t_0).
\]
The two masks are \(0011,1011\). All their admitted edges move. The five slots are occupied in both inputs. They have matched corresponding Hermitian norms, sum \(\pi(\rho-2)\), marked residues zero and \(Q=45\). Their squared amplitude separations at the marked embedding before multiplication by \(\kappa\) are \(d=10-4\sqrt5\) and \(d+10\). The increment equals 10 under all four Galois embeddings.

For the minimax claim the account and amplitude are unbounded. For every mask take its seed and the one common ray defined below. Use \(k=0,1,4,8,16\) and integer gains \(1,4,31,T\) for the arithmetic checks on \(x_{b,k}=Tv+u^ks_b\), with the corresponding gain replacing \(T\) in the smaller controls. Here \(T=32B\) for the positive integer \(B\) specified below. These integer ray multipliers always leave the chosen optical gain fixed.

## 4. Systematics and controls

* Evaluate both input and target fields, stage-ordered masks and movement, reversed order with inverse phase, conserved word sum and total Hermitian norm, all marked residues and half-trace accounts. Compare input and output separations under every embedding. The detector tests one common displacement on ports 1 and 3 followed by joint vacuum. Only these ports differ between the two target fields.
* Enumerate all 16 masks, their full scaled matrices and 64 prefix-cut tests. Audit their Gram matrices and all 120 distinct pairs of target centers for an explicit separating vector. Compare all 320 integral perturbations with the exact guarded law. Bound the coherent overlaps and displacements by rational estimates at one finite scale.
* The code audits finite identities and certificates. The all-channel and unrestricted-input quantifiers are proved by the limiting argument below. Finite \(Q=45\) and the unrestricted minimax have different preparation promises. The fixed auxiliary state conveys no information about the preparation. A known mask supplied to the receiver would allow an exact passive implementation of that branch.

## 5. Failure threshold

Every exact comparison is mandatory. A wrong mask, unchanged admitted edge in the finite pair, inverse or endpoint mismatch, unmatched account, incorrect gap, failed rational interval, unitary or residue mismatch, coincident target centers, failed finite bound or architecture disagreement fails its corresponding audit. For the unrestricted claim, a deterministic light-only channel with worst error strictly below \(15/16\), or an allowed preparation on which the proposed uniform mixture exceeds \(15/16\), falsifies the respective bound. A fired falsifier must remain in the record.

## 6. Action layer

L1, NON-CANONICAL. The exact arithmetic statements concern integral guarded contacts. All channel and detector conclusions are conditional on the declared external coherent-state encoding, gain, quantum probabilities and output metric. The probe measures no physical apparatus and assigns no native optical interpretation or promoted Canon status.

## The finite optical decision

Put \(t=d/10=1-2\sqrt5/5\). Input and target trace distances are \(s_i=\sqrt{1-e^{-t}}\) and \(s_o=\sqrt{1-e^{-(1+t)}}\). Displace modes 1 and 3 by the negatives of the corresponding \(Fa\) amplitudes. Both ideal outputs are coherent products, so the difference in the probabilities of joint vacuum is \(1-e^{-(1+t)}\). For any shared channel the corresponding contrast is at most \(s_i\), since its adjoint maps the vacuum effect to an input effect. The exact certificates give \(s_i<1/3\) and ideal contrast \(>5/8\).

In fact the optimal worst-of-two trace-distance loss is \((s_o-s_i)/2>1/4\). The lower bound is the triangle inequality and contraction. For attainment let \(c_i=\sqrt{1-s_i^2}\), \(c_o=\sqrt{1-s_o^2}\). Choose phases with positive real overlap within each pair. In their normalized symmetric/antisymmetric basis the two Bloch vectors are \((\pm s_i,0,c_i)\), and the targets have corresponding coordinates \((\pm s_o,0,c_o)\). Isometrically align the two spans. Apply identity with probability \((1+c_o/c_i)/2\) and the Pauli \(X\) with complementary probability. The resulting vectors are \((\pm s_i,0,c_o)\), with the claimed loss on each input. Measuring the input-span projection first and preparing a fixed state on its complement extends this recipe to the full Fock space.

Squaring rational endpoints yields \(559/250<\sqrt5<9/4\) and \(1/10<t<66/625\). At \(a_0=66/625\) the cubic Taylor lower bound for \(e^{-a_0}\) exceeds \(1-(19/60)^2\). The degree-six Taylor lower bound for \(e^{11/10}\) exceeds \(1/(1-(49/60)^2)\). Thus \(s_i<19/60,\ s_o>49/60\). Their half-difference exceeds \(1/4\).

## Branch realization and separation

Color the vertices of the path from left to right by 0 or 1, beginning at 0. Retain the color across each requested passing edge and switch it across each refusal. For mask \(b\) write this vector as \(c_b\). For a vector \(x\) use \(L(x)=5x-(\sum_i x_i)\boldsymbol 1\). The seed \(s_b=\pi L(c_b)\) has zero sum and all slots divisible by \(\pi\). Its passing pairs are equal and its refusing pairs differ by \(\pm5\pi\), nonzero modulo 2. Thus \(F(s_b)=s_b=U_b s_b\). Adding any \(4O^5\) perturbation preserves the entire mask. It preserves the first matching tests and their output perturbation is still even for the second matching.

Only edge \(i,i+1\) crosses the cut after \(i\). If it is used, its nonzero off-diagonal block remains nonzero after multiplication by the other invertible block-diagonal factors. Thus the four prefix cuts identify the branch. The verified ray
\[
v=4\pi L(1,2,4,8,16)
\]
has 16 pairwise distinct images \(U_bv\), all integral. Take \(\eta=j+j^{-1}=(\sqrt5-1)/2\) at the marked embedding and \(u=\eta^6\). The identities \(\eta^2+\eta=1\) and \(u\equiv1\bmod4\) give an integral unit, with \(0<u<1/8\). Hence \(x_{b,k}=Tv+u^ks_b\) realizes mask \(b\) for every positive integer \(T\) and \(k\ge0\). At fixed \(T\), all optical inputs approach the common coherent state at \(Tv\). Their targets approach the 16 centers \(P_b=A_{TU_bv}\).

## Sharp lower and upper bounds

For fixed \(T\), feed the common center \(A_{Tv}\) through a proposed channel and call its output \(\omega\). If the worst loss is \(\epsilon\), contraction and the triangle inequality imply \(D(\omega,P_b)\le\epsilon+2\delta_k\) for every label, where \(\delta_k\to0\) bounds each actual input and each target's distance to its own center. The sixteen coherent target vectors have Gram matrix with unit diagonal and off-diagonal magnitudes bounded by \(\mu_T\to0\) as \(T\to\infty\), by distinctness of the images and fixed \(\kappa\ne0\). The norm of the sum of their projectors equals the norm of the Gram matrix, at most \(1+15\mu_T\) by the absolute row-sum bound. The effect \(P_b\) gives
\[
1-\epsilon-2\delta_k\ \le\ \tfrac1{16}\textstyle\sum_b\operatorname{Tr}(\omega P_b)
\ \le\ (1+15\mu_T)/16.
\]
First take \(k\to\infty\) at fixed \(T\), then \(T\to\infty\), obtaining the lower bound \(15/16\). It already applies with zero sum and zero marked residues. Conversely select one of the sixteen passive branch unitaries with uniform probability and apply it to the light. On every input the true branch has weight \(1/16\) or more on the prescribed output. Convexity and \(D\le1\) give worst loss at most \(15/16\), attained as a supremum. This proof does not assert a finite maximizing input.

For a finite certificate at \(\lvert\kappa\rvert^2=1/10\), write \(g=\sum_i|(U_bv-U_cv)_i|^2\) for each distinct pair. This positive real algebraic integer has positive conjugate \(g'\) under \(j\mapsto j^2\), with \(gg'\) a positive rational integer. Take \(B\) as the maximum of 1 and the sums of absolute power-basis coefficients of these 120 conjugates. Then \(g\ge1/B\). At \(T=32B\) every target overlap magnitude is at most \(\exp(-T^2/(20B))<2^{-32}\). For each seed the sum of squared coefficient one-norms bounds its squared embedded length. With \(M\) the maximum of these bounds, at \(k=16\) each trace-distance perturbation obeys \(\delta_k^2\le M/(10\cdot8^{32})<2^{-64}\), since \(1-e^{-z}\le z\) and \(U_bs_b=s_b\). The exact finite lower certificate exceeds \(15/16-2^{-30}\); the limit and the uniformly mixed channel give the equality.
