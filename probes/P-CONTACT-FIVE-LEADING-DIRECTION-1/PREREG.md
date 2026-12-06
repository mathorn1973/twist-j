# Leading directions and the cyclic obstruction on five linear slots

**NON-CANONICAL. Known-result formal audit.** The leading-direction and cyclic criteria, the short-segment observations and contextual failures were reported before this pin in exploratory work on one architecture. The author of this audit read the prior approach, program and reported results. The sample schedule used to locate the contextual control intentionally reflects that exposure. The frozen verification is a public exact audit of these known phenomena.

The scientific base is `81f7710e484736316fe95bb66cd7be3f86b34b76`. The neighboring four-slot and guarded-path probe records the open scope of the five-slot linear faithfulness question. [Four-slot and guarded-path preregistration](https://github.com/mathorn1973/twist-j/blob/81f7710e484736316fe95bb66cd7be3f86b34b76/probes/P-CONTACT-FOUR-SLOT-AND-GUARDED-PATH-1/PREREG.md)

## 1. Equation

Write \(O=\mathbf Z[j]\) with \(j\) a primitive fifth root of unity, \(\rho=j^2\), \(k=O/2O\), and \(r=\bar\rho\). Here \(k\simeq\mathbf F_{16}\): the order of two modulo five is four. The four simple roots on five literal slots are \(b_i=e_i-e_{i+1}\), in order \(A,B,C,D\). The linear action of an edge power is
\[
T_i^a=I+\frac{\rho^a-1}{2}b_i b_i^{\mathsf T}.
\]
It is the identity at \(a=0\) and multiplies the edge root by \(\rho^a\). Denote the ordered root frames \((b_A,b_C)\), \((b_B,b_D)\) by \(U_E,U_F\). A block uses one parity and a pair of exponents in \(\{0,1,2,3,4\}^2\setminus\{(0,0)\}\). It is full when both exponents are nonzero and half otherwise. Words apply their blocks in the printed order, using alternating parities.

For an \(m\)-block word \(w\), let \(P(w)\) be the matrix of its linear action and \(d(w)\) the least nonnegative \(d\) with \(2^dP(w)\) integral. With \(D_\ell=\operatorname{diag}(r^{a_\ell}-1,r^{b_\ell}-1)\), and \(L=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\), define
\[
K(w)=D_m M_m D_{m-1}\cdots M_2 D_1,\qquad
 M_\ell=\begin{cases} L & \text{incoming block has parity }E,\\
 L^{\mathsf T}&\text{incoming block has parity }F.
 \end{cases}
\]
The term at \(2^{-m}\) survives, equivalently \(d(w)=m\), exactly when \(K(w)\ne0\).

## 2. Code

The companion standard-library verifier is `verify.py`. Its SHA-256 is `b96cabb741ceb33b44fd188369b5e0f4ed090446d1c15399ef2ba20693700e56`. It uses four signed integer coefficients in \(1,j,j^2,j^3\), reducing products by \(j^5=1\) and \(1+j+j^2+j^3+j^4=0\). It independently multiplies literal five-slot numerators and determines the denominator depth by common coefficient divisibility. Field multiplication is obtained by reducing the same ring modulo two. It reads no files or network data. Run `python3 probes/P-CONTACT-FIVE-LEADING-DIRECTION-1/verify.py` from the repository root.

## 3. Carrier or data

The carrier is the linear action on \(O[1/2]^5\) in literal slot coordinates, and its reduction modulo two after scaling by \(2^m\). Both parity block subgroups have two disjoint order-five generators. The inputs are generated alternating block words and a fixed commutator. The \(2^{-m}\) assertion concerns the operator, with the initial slot vector free. The guarded total maps investigated in the neighboring probe constitute a separate carrier.

## 4. Systematics

- Exhaust both starting parities and all alternating words of one through three blocks, \(2(24+24^2+24^3)=28848\). Compare the literal scaled matrix's nonzero residue against the direction procedure and against absence of a bad linear transfer.
- Check exact denominator agreement on the first 128 of 4000 seeded words of lengths 4 through 40.
- Check the cyclic prescription on all 1152 length-two words and the first 256 of 6000 seeded even-length words of lengths 4 through 30. Cover zero, one, and multiple bad transfers. For count zero use the original word. For count one cut immediately before the receiving half of the unique bad transfer. The cyclic commutator control is \(A D A^4 D^4\), with four bad transfers including wraparound and exact product \(I\).
- Check a single \(A\) block whose incoming null direction is \(\infty\), while its full operator has depth one.
- Search at most 4000 additional seeded words of lengths 4 through 30 for a contextual control. The word must have exactly one bad linear transfer, at least one full block between its endpoints, exact loss \(m-d(w)>1\), and exact loss one for that closed interval computed as a standalone word. Emit the first such word and both exact losses.
- The proposal generator uses the fixed seed \(2026112916\) and the three consecutive batches described in the code. Probability comparisons use a 53-bit integer draw. The prior exploratory figures informed this search. The sampled checks carry no population inference. The all-length conclusions rely on the proof below.

## 5. Failure threshold

Any exact disagreement in the declared audited comparisons, any cyclic word in scope whose prescribed rotation lacks depth \(m\), any departure from the fixed commutator or fixed-input controls, or failure to find the declared contextual witness within the frozen sample fails the audit. For the mathematical claim, a word for which the displayed residue factorization or direction criterion fails, or a cyclically alternating identity with at most one bad transfer, is a falsifier. A nonempty reduced word representing identity under the declared disjoint-edge commutations is a potential falsifier of the separate open faithfulness question, which this probe does not resolve.

## 6. Action layer

L1, on the declared linear five-slot carrier. The result concerns the dyadic filtration of these matrices. There is no cross-layer gate.

## Proof of the leading-direction criterion

Same-parity roots are orthogonal and have squared norm two. For a block of parity \(s\), its numerator is \(2I+U_s\operatorname{diag}(\rho^a-1,\rho^b-1)U_s^{\mathsf T}\). The mixed Gram matrix \(U_E^{\mathsf T}U_F=-L\), with its transpose for the other orientation. Signs disappear modulo two. Multiplying the block numerators therefore gives
\[
\overline{2^mP(w)}=\bar U_{s_m}K(w)\bar U_{s_1}^{\mathsf T}.
\]
Each frame has independent columns modulo two, since it consists of nonzero roots on disjoint slot pairs. Its transpose is consequently onto the two-dimensional coordinate space. The outside factors therefore preserve the rank of \(K(w)\). Common divisibility by two of the full numerator is equivalent to \(K(w)=0\).

The block diagonal matrices of full blocks and both mixed Gram matrices are invertible over \(k\). Before the first half block the leading operator has rank two. At the first half block it has rank one and its image is exactly the selected coordinate axis, independently of the preceding full blocks. A half block has a one-dimensional kernel and can kill some inputs even while the operator is nonzero.

Once rank one has been reached, use its image direction \(z=y/x\) in the current block frame, with \(z=\infty\) for \(x=0\). Write \(t_a=r^a-1\). The two full block updates, with the projective values at poles, are
\[
 z\mapsto (t_b/t_a)(1+z) \quad(E),\qquad
 z\mapsto (t_b/t_a)z/(1+z)\quad(F).
\]
A half block kills exactly the following incoming directions:
\[
 A:\infty,\qquad C:1,\qquad B:1,\qquad D:0.
\]
Otherwise it sets the outgoing axis to \(0\) for \(A,B\), or \(\infty\) for \(C,D\). These formulas are the coordinate outputs of \(D_\ell M_\ell\). Zero rank is absorbing at this leading level. The all-full case stays at rank two throughout.

## Proof of the cyclic obstruction

A transfer runs from a half block through the intervening full blocks to the next half block. The initial half selects an axis. The intervening maps are invertible. The terminal half applies a linear functional and selects its own axis. The intervening scalar is zero exactly for a bad transfer. Equivalently, writing the rank-one factors as \(u_i v_i^{\mathsf T}\), the scalars are of the form \(v_{i+1}^{\mathsf T} F_i u_i\) with \(F_i\) the intervening matrix product. A linear word's first and last full sections are invertible on its two-dimensional leading coordinates. Its leading product vanishes exactly when some internal half-to-half scalar is zero. When a bad transfer is tested in isolation this decides loss of the highest possible level. It gives no formula for the exact loss at lower levels, where the surrounding context can matter.

A cyclically alternating word is an even nonempty alternating word whose first and last blocks are in opposite parities. With at least two half blocks count transfers in oriented cyclic order, including wraparound. With zero or one half block set the count to zero and use the linear argument directly. For count zero the original word has depth \(m\). For count one cut immediately before the receiving half of the unique bad transfer. This makes the bad transfer the wraparound transfer, and all internal transfers of the rotation are good, so the rotation has depth \(m\). Every cyclic rotation of an invertible block product gives a conjugate product. Consequently the original word is nonidentity. The obstruction asserts a necessary condition for cyclically alternating identities. The commuting \(A,D\) example in the free-product block syntax has four bad transfers, and proves no sharpness at two. Imposing the disjoint-edge commutations identifies this example with the empty word before taking its linear image. The full five-slot linear presentation remains open.

## Limits of the angle interpretation

For an odd chain of \(N=2s+1\) slots the corresponding mixed Gram matrix up to sign is the unit lower bidiagonal \(s\times s\) matrix \(L_s\). On the first root span the operator \(4P_E P_F P_E\) has matrix \(L_sL_s^{\mathsf T}\), since the root frame in each parity is orthogonal with norm squared two. Its eigenvalues are \(4\cos^2(k\pi/N)=2+\zeta_N^k+\zeta_N^{-k}\), \(1\le k\le s\). Indeed the unsigned adjacency matrix of the path of \(2s\) roots is the block matrix with off-diagonal blocks \(L_s,L_s^{\mathsf T}\). Its sine eigenvectors give eigenvalues \(2\cos(k\pi/N)\), whose opposite pairs yield the displayed squares. For odd \(N\ge7\) the primitive real trace has degree \(\varphi(N)/2>2\), so the global spectrum cannot lie in the real quadratic subfield of \(\mathbf Q(j)\). This global reasoning cannot imply local exclusion. The field \(\mathbf Q_2(j)\) is the unramified quartic extension with residue field \(\mathbf F_{16}\). Hensel lifting the nonzero residue elements gives every root of unity of order dividing 15. For \(N=15\) the eigenvalues above thus lie in \(\mathbf Q_2(j)\), and the simple spectrum splits there. This observation concerns eigenvalues and the algebraic eigenspaces. It asserts no orthonormal eigenbasis over the local field.
