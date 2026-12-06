# Exact denominator loss of an isolated segment on five linear slots

**NON-CANONICAL, L1. Known-result formal replay and exact proof.** The finite results below were known before registration. The supplied exploratory program and its stdout were inspected. Before this formal pin, the exact attached source and output were verified and replayed on Linux x86_64 and aarch64 using CPython 3.12.3. The formal scope includes an all-length derivation of the isolated loss and a replay of the unchanged program. No sampled case is claimed as an unseen prediction. The scientific reference revision is `81f7710e484736316fe95bb66cd7be3f86b34b76`. The companion leading-direction result is a separate known-result probe. [Leading-direction probe](https://github.com/mathorn1973/twist-j/pull/2157)

## 1. Equation

Let \(O=\mathbf Z[j]\), with \(j\) a primitive fifth root of unity, \(\rho=j^2\), and \(k=O/2O\simeq\mathbf F_{16}\). The degree of \(\Phi_5\) modulo two follows from the order of two modulo five. Write \(b_i=e_i-e_{i+1}\) for the adjacent edge roots of five literal slots. Label them \(A,B,C,D\) in order. The linear map of an edge power is
\[
T_i^a=I+\frac{\rho^a-1}{2}b_i b_i^{\mathsf T},
\qquad a\in\{0,1,2,3,4\}.
\]
The ordered parity frames are \(U_E=(b_A,b_C)\) and \(U_F=(b_B,b_D)\). A block is the product of two maps of the same parity with a nonzero exponent pair. A half block has one nonzero exponent. A full block has two. Read words in chronological application order with alternating block parities.

For an isolated segment \(w=H_1 F_1\cdots F_r H_2\), both endpoints are half blocks and the \(r\ge0\) internal blocks are full. Write \(m=r+2\). Let \(P(w)\) be its linear matrix and \(d(w)\) the least nonnegative \(d\) with \(2^d P(w)\) integral. For each block set \(D_\ell=\operatorname{diag}(\bar\rho^{a_\ell}-1,\bar\rho^{b_\ell}-1)\). Write \(L=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\) and \(M_\ell=L\) for incoming parity \(E\), \(M_\ell=L^{\mathsf T}\) for incoming parity \(F\). The transfer is bad when
\[
K(w)=D_m M_m D_{m-1}\cdots D_2 M_2 D_1=0
\]
over \(k\), and good otherwise. The claim for every \(r\ge0\) and all allowed exponents is
\[
d(w)=\begin{cases}
m & \text{for a good transfer},\\
m-1 & \text{for a bad transfer}.
\end{cases}
\]

## 2. Code

`verify.py` is the byte-for-byte supplied exploratory program, with SHA-256 `696d2447bff70d8e3d05de379f84dab962fdae3ce42d83d10c2aa49f3796e7f8` and size 17,017 bytes. It uses the Python standard library. It works with exact four-coefficient cyclotomic integers and matrices, finite-field residues, and rational arithmetic for the characteristic-polynomial check. Random draws and floating-point thresholds are confined to seeded sample selection. The program reads no external data at runtime. The replay command from the repository root is `python3 probes/P-CONTACT-FIVE-ISOLATED-SEGMENT-1/verify.py`.

The known supplied stdout is 4,004 bytes with SHA-256 `52966f7bff5579a4ff8a04e707294b0620f89107038dc1a95b0a68b9e1ad3c8a`. Successful replay requires exact stdout agreement, exit code zero and empty stderr. For comparable seeded choices and text, use CPython 3.12, as in the two pre-pin replays and the repository jobs. The finite sample memberships and resulting output depend on the frozen code's seeded choices and runtime behavior. The theorem is independent of either.

## 3. Carrier or data

The carrier is the fully linear action on the five labelled slots \(O[1/2]^5\), with exact depth measured in the literal slot basis. The leading matrices use \(k^5\). The proof uses a family of integral initial inputs whose two entries at the first contact agree exactly. The finite computation generates its own words and odd-path Gram matrices. The ancillary W4 check concerns the separate rational parity-frame angle operator for the declared odd slot counts. The guarded contact action and the five-slot linear presentation are outside the asserted result.

## 4. Systematics

- The isolated-segment census considers both starting parities, every legal endpoint half-block type, and all full-block exponent choices for \(0\le r\le4\). For \(r\le3\) each nonzero endpoint exponent ranges over \(1,2,3,4\). At \(r=4\) both nonzero endpoint exponents are fixed to \(1\). The census computes exact depth for every segment selected as bad by the direction test. The frozen finite expectation is 83,640 exact-depth checks with sole loss value \(m-d(w)=1\). Each printed endpoint-type and length row must contain only loss one.
- W1 exhausts both starting parities and all 28,848 alternating block words through three blocks, and checks 4,000 seeded words of lengths 4 through 40. It compares leading matrix, direction procedure and exact denominator. W2 generates 6,000 seeded cyclically alternating words of even lengths 4 through 30. For each of the 4,241 words with at most one bad transfer, it checks the original word when there are none and the prescribed rotation when there is one. The 1,759 other cases are printed descriptively.
- W3 prints all nonzero bad-transfer counts by ordered endpoint type for \(r=0,1,2,3\). It explicitly checks the commuting pair at \(r=0\), the balanced middle at \(r=1\), and the selected endpoint-type equivalences and exclusions at \(r=2\) specified in the source. W4 checks unimodularity and the path characteristic-polynomial recurrence for \(N=3,5,7,9,11,13\) slots. Its rational computation says nothing about exclusion of spectra over a local field.
- A separate 4,000-proposal seeded contextual sample excludes words with an adjacent \(A,D\) or \(D,A\) half-block pair. It classifies accepted words by the number of bad linear transfers and exact loss of the whole word. This reports 620 one-transfer words losing one level, 66 losing two and two losing three. The standalone theorem therefore gives no unit-cost rule for the same transfer embedded in a larger word. The exclusion used in sampling is a literal local filter and does not certify a globally minimal block spelling.
- The source uses one fixed PRNG stream for the three sample stages and fixed exhaustive loops for the censuses. These are known finite controls. The all-length conclusion is deduced below.

## 5. Failure threshold

An exact isolated segment with \(d(w)<m-1\), a good segment with \(d(w)\ne m\), or a bad one with \(d(w)\ne m-1\) falsifies the theorem. The executable replay fails on a fired built-in check, nonzero exit, stderr, or stdout differing from the supplied byte expectation. Its built-in exact loss check applies explicitly to the commuting pair and the balanced diamonds at \(r\le1\). For \(r=2,3,4\) the observed loss rows are emitted as data, so agreement of the complete stdout and inspection of every isolated-segment row are required to audit the 83,640-case result. A printed loss other than one, a missing row, or a changed total fails that finite audit. The contextual sample is a control for scope, with no general rule about lower-level cancellation.

## 6. Action layer

L1, on the declared linear five-slot carrier. The proof concerns a matrix denominator in the dyadic filtration. No cross-layer gate or physical interpretation is asserted.

## Proof

Same-parity roots have disjoint support and squared norm two. Thus twice a block with frame \(U_s\) is
\[
2I+U_s\operatorname{diag}(\rho^a-1,\rho^b-1)U_s^{\mathsf T}.
\]
The mixed Gram matrices in the two orientations are \(-L\) and \(-L^{\mathsf T}\). Reducing the product of the \(m\) block numerators modulo two gives
\[
\overline{2^mP(w)}=\bar U_{s_m}K(w)\bar U_{s_1}^{\mathsf T}.
\]
Each frame modulo two has independent columns by disjoint support. Its transpose is onto \(k^2\). Hence this residue is nonzero exactly when \(K(w)\ne0\). This proves \(d(w)=m\) for a good transfer and \(d(w)\le m-1\) for a bad transfer.

For the matching lower bound, let \(b_e\) be the only active root of \(H_1\). On integral inputs with \(b_e^{\mathsf T}x=0\), the first block \(H_1\) fixes \(x\) exactly. Let \(T\) be the matrix of the remaining \(m-1\) blocks, chronologically \(F_1,\ldots,F_r,H_2\). Its starting frame \(U\) has parity opposite to \(H_1\). Every full diagonal and every mixed Gram matrix is invertible over \(k\). The last half diagonal has rank one. The same formula for the tail gives
\[
\overline{2^{m-1}T}=\bar U_{s_m}K_{\mathrm{tail}}\bar U^{\mathsf T},
\qquad\operatorname{rank}(K_{\mathrm{tail}})=1.
\]
When \(r=0\) the tail is just \(H_2\) and \(K_{\mathrm{tail}}\) is its half diagonal, so the formula and rank remain valid.

The four simple path covectors are independent over \(k\). In a relation among them, elimination starting at either endpoint gives each coefficient zero in turn. In particular \(b_e^{\mathsf T}\) together with the two rows of \(U^{\mathsf T}\) gives three independent rows after reduction. The resulting linear map \(k^5\longrightarrow k^3\) is onto. Restricting its first output to zero shows that \(\bar U^{\mathsf T}\) maps the residue hyperplane \(\ker(\bar b_e^{\mathsf T})\) onto \(k^2\). Every residue vector in that hyperplane lifts to an integral \(x\) with \(b_e^{\mathsf T}x=0\): choose the same integral lift for the equal residue coordinates and lift all other coordinates independently.

Since \(K_{\mathrm{tail}}\) has rank one, choose such an \(x\) with \(K_{\mathrm{tail}}\bar U^{\mathsf T}\bar x\ne0\). The final frame is injective, so \(2^{m-1}T x\) has a nonzero residue. Since \(H_1 x=x\), this is also the residue of \(2^{m-1}P(w)x\). If \(d(w)<m-1\), that vector would belong to \(2O^5\), which is impossible. Thus \(d(w)\ge m-1\). Combining both bounds proves the formula for every isolated segment.
