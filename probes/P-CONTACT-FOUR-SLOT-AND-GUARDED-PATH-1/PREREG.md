# Four-slot denominators and total contact groups on finite paths

**NON-CANONICAL, L1. Known-result formal probe.** The two candidate arguments and small exploratory examples preceded this registration. This pin freezes the derivations below, the test populations, code, controls and failure criteria. The public base is `0a5be5cb519bcc11593b89f81e7289c73c845808`, with Public Canon v117 content `d65e32c4b8e9a14496d3b7aba46fc384f51f81dc`. The gate acts on L1 labelled integral slots. [Public reservation #2151](https://github.com/mathorn1973/twist-j/issues/2151) · [Source contact law](https://github.com/mathorn1973/twist-j/blob/0a5be5cb519bcc11593b89f81e7289c73c845808/canon/CANON.md#integral-relative-contact-on-the-declared-cartesian-carrier)

## Equation, carriers and code

The linear question uses the adjacent positive contacts on four slots over the fifth cyclotomic field, restricted to the three-dimensional sum-zero subspace in the ordered basis below. The second question uses separately selectable total contact permutations on the full integral carrier $O^n$ of a finite path. It includes the integral sum-zero corollary for odd $n$. Its only relations are the fifth powers and the commutations of disjoint edges. Faithfulness for the fully linear representation on five adjacent slots is a separate open question in this investigation.

The self-contained standard-library `verify.py` has SHA-256 `930a336f8946678f89a4e714b3a2d829a975a0422473549a870410c7d34ef4d0`. It represents a word in $O$ by its four integer coefficients in $(1,j,j^2,j^3)$. Multiplication is five-term cyclic convolution followed by removing the $j^4$ coefficient with $\Phi_5=0$. It uses exact division, finite residues and integer matrix products. It reads no input files, network data or random samples. Run `python3 probes/P-CONTACT-FOUR-SLOT-AND-GUARDED-PATH-1/verify.py` from the repository root with assertions enabled.

## Frozen populations and systematics

1. **Linear calculation.** Derive all 24 nonidentity end blocks and four nonidentity middle blocks from their action on the four literal slots. Recover their three matrix columns by the orthogonal frame, and check against the independent formulas below. Enumerate both starting factors and all reduced alternating words through four blocks. The four spheres must contain 28, 192, 2,688 and 18,432 words. Each numerator scaled by its predicted dyadic denominator must be integral and nonzero modulo two. Each normalized matrix must be distinct and nonidentity. The denominator histograms are fixed by the two one-block generating polynomials $4+20t$ and $4t$ and alternation. Test all four inverse middle-block cancellations and all four nontrivial equal-phase end blocks. The latter have depth zero in the frame and depth one on literal slots.
2. **Guarded five-slot census.** Exhaust all canonical path words through three powered syllables on four edges. For each bare edge spelling close its orbit under adjacent disjoint swaps, discard an orbit with an exposed adjacent repetition, retain the lexicographically least edge spelling and assign every power from one to four. The spheres must have 16, 144 and 1,152 words. A syllable is one nonzero power of a single edge in this census. It is one nonidentity factor element in the four-slot block census above.
3. **Path sizes and longer words.** Include the four single powers on two slots. On each of 3, 4, 5, 6, 17 and 41 slots take a sweep in increasing even edge indices followed by increasing odd indices, using zero-based indices. Repeat the sweep three times. Use both its original and reflected edge order and all four offsets in the exponent cycle $1,2,3,4$. On 41 slots add the 79-syllable word with edges $0,\ldots,39,38,\ldots,0$ and the same exponent cycle starting at one. There are 1,365 labelled witness cases including the five-slot census. Exactly 1,345 have odd slot count.
4. **Witness and controls.** For every case use the constructive proof below. Use spectator residues $1,j$, initial active residue zero, and at the end change the left endpoint residue by one. Require the exact prescribed acceptance mask, a changed terminal residue, conserved slot sum, and inversion to the complete literal starting field with reversed mask. For odd sizes also verify both directions on the zero-sum witness. Test the same word on alternating $0,1$ slot values with every contact refused. On the 79-syllable path require every contact to admit, and also perturb the first input by $2^{79}$: the terminal residue difference must be the predicted nonzero field coefficient on exactly the last pair. Replay its inverse. Four six-slot stocks fixed in code check 20 fifth powers, 80 direct-versus-repeated power applications, 384 powered disjoint commutations and four nonreduced identities.
5. **Receipt.** For each main path case accumulate compact ASCII JSON of its family, size, chronological word, literal start, literal end and all admission bits, followed by an LF. Publish the SHA-256 of that stream, the actual numbers of admissions and refusals, and the terminal coefficient of the long perturbation. Replay the same verifier and compare every stdout byte on x86_64 and aarch64.

## Failure threshold and scope

The threshold is zero discrepancies in any declared identity, matrix entry, denominator, population, distinctness check, itinerary, literal inverse, displacement, zero-sum test, negative control or perturbation. An assertion failure records its audit section and source line as a failed finite check. An execution error or either architecture failing the repository's exact-byte contract prevents a successful reproduction. Preserve the actual result under the pin. A completed finite gate audits the stated samples. The all-length conclusions rely on the written arguments below. Independently selectable named contacts are the action throughout. No physical interpretation, prescribed torus schedule, unrestricted five-slot linear presentation or Canon promotion is proposed.

## Candidate proofs at L1

Let $O=\mathbb Z[j]$, where $\Phi_5(j)=0$, and put $\rho=j^2$. The order of $2$ modulo $5$ is four, so $\Phi_5$ has irreducible separable reduction modulo $2$. Thus $K=\mathbb Q_2(j)$ is unramified of degree four, $2$ is a uniformizer, and $k=O/2O=\mathbb F_{16}$. The residue $r=\bar\rho$ has order five. Use $v_2(2)=1$ and $v_2(0)=+\infty$. On the pair $e=\{u,v\}$ put $b_e=\mathbf e_u-\mathbf e_v$. The admitted linear contact and its powers are

$$T_e^s=I+\frac{\rho^s-1}{2}b_e b_e^t.$$

They fix the pair sum and rotate the difference by $\rho^s$. The total integral gate $D_e$ applies $T_e$ when $x_u-x_v\in2O$, and fixes the input otherwise. Admission is preserved under powers. Thus $D_e^5=I$ and disjoint gates commute. All compositions below choose named pair contacts.

### Four slots and the exact denominator

The end contacts $T_{12},T_{34}$ generate $C_5\times C_5$, acting independently on their two pair differences. The middle contact $T_{23}$ has order five. On the sum-zero subspace over $K$ take the ordered basis

$$E=(1,1,-1,-1),\quad F=(1,-1,1,-1),\quad G=(1,-1,-1,1).$$

For exponents modulo five put $U_{a,c}=T_{12}^aT_{34}^c$ and $V_b=T_{23}^b$. Applying the pair formula to these basis vectors gives

$$
U_{a,c}=\begin{pmatrix}1&0&0\\0&(\rho^a+\rho^c)/2&(\rho^a-\rho^c)/2\\0&(\rho^a-\rho^c)/2&(\rho^a+\rho^c)/2\end{pmatrix},\qquad
V_b=\begin{pmatrix}(1+\rho^b)/2&(1-\rho^b)/2&0\\(1-\rho^b)/2&(1+\rho^b)/2&0\\0&0&1\end{pmatrix}.
$$

In the free-product normal form, a nonempty word $W$ alternates nonidentity end-factor and middle-factor syllables. Either factor may occur first or last. Let $d$ count all $V_b$ and all $U_{a,c}$ with $a\ne c$. Multiply exactly those syllables by two. With $p=(1,1,0)^t$ and $q=(0,1,1)^t$, their reductions are

$$\overline{2V_b}=(1+r^b)pp^t,\qquad \overline{2U_{a,c}}=(r^a+r^c)qq^t.$$

Both coefficients are nonzero. The remaining syllables are $S_a=U_{a,a}=\operatorname{diag}(1,\rho^a,\rho^a)$ with $a\ne0$. In a product of the reduced factors the internal contractions are $p^tq=q^tp=1$ or $p^t\overline{S_a}p=1+r^a\ne0$. Indeed, every two end-factor syllables are separated by a middle factor, and consecutive middle factors in the list of rank-one matrices are separated in the original word by one $S_a$. A diagonal at an endpoint is invertible. Thus $2^d W$ is integral in this basis and has nonzero reduction. This also holds for a lone diagonal or the empty word. In particular,

$$-\min_{i,j}v_2(W_{ij})=d.$$

Any word containing a middle syllable has $d>0$. A lone nonidentity end syllable acts nontrivially on at least one pair difference. Hence the linear group is $(C_5\times C_5)*C_5$, both over $\mathbb Q(j)$ and over $K$. The denominator formula refers to the stated three-vector basis. For example $U_{1,1}$ is integral in this basis and has an entry $(1-\rho)/2$ in the ordinary slot basis.

### Every finite guarded path

For every finite path of $n\ge2$ slots on the full carrier $O^n$, index edge $\{i,i+1\}$ by $i$. The claimed presentation for its total gates is

$$\langle d_1,\ldots,d_{n-1}\mid d_i^5=1,\ [d_i,d_j]=1\ \text{when }|i-j|>1\rangle.$$

These relations give a homomorphism onto the generated group. To prove injectivity choose a shortest syllable spelling of any nonidentity abstract element and read it chronologically. Each power has exponent in $\{1,2,3,4\}$. Between consecutive occurrences of the same edge there is a different overlapping edge, since otherwise their powers can be commuted together and combined. The construction works for every nonempty spelling with this reduced-word property.

Select its first edge $e$. Repeatedly select the first later syllable whose edge meets the current edge. By reducedness the new edge shares exactly one slot with its predecessor. Every skipped syllable before the next selection, or after the last, is disjoint from the current edge.

Assign two distinct residues in $k$ to the two parts of the path by slot parity. The verifier uses $1,j$. Initially give each slot outside the first edge its assigned residue and give both endpoints of the first edge one common residue. When the next selected edge is $\{b,c\}$ and the current edge is $\{a,b\}$, prescribe the assigned residue of $c$ for both current outputs. All intervening disjoint edges then reject, since their endpoints have opposite assigned residues. The next selected edge admits. The departing slot $a$ retains its assigned residue because $a$ and $c$ have the same parity. This restores the invariant for all slots outside the new edge. At the last selected contact prescribe a common output residue different from the initial residue at one endpoint. Subsequent syllables are disjoint and reject, so that endpoint witnesses a displacement.

These prescriptions can all be met by adjusting just the initial integral input. After $h$ selected syllables let $M_h=T_{e_h}^{s_h}\cdots T_{e_1}^{s_1}$ on the prescribed branch. Each $2T_e^s$ reduces to $(r^s-1)\bar b_e\bar b_e^t$. Consecutive distinct overlapping edges have $\bar b_f^t\bar b_e=1$, so

$$\overline{2^h M_h}=\left(\prod_{i=1}^h(r^{s_i}-1)\right)\bar b_{e_h}\bar b_{e_1}^t.$$

Start with integral lifts of the specified initial residues. At stage $h$ change this input by $2^h z$ with $z\in O^n$. At every earlier cut with $a<h$ admitted syllables the change is in $2^{h-a}O^n$. Induction preserves all earlier residues and guard decisions, including admission at stage $h$. Immediately after that gate the displayed rank-one matrix can change its common residue by any element of $k$, while every other residue stays fixed. Its scalar prefactor is nonzero and $\bar b_{e_1}^t\bar z$ ranges over $k$ by varying one coordinate. This realizes the next prescription. Iteration gives one integral input with the required terminal displacement, proving injectivity.

The full-carrier statement includes even $n$. For odd $n$ it also holds on integral inputs of sum zero. Given a witness $x$ of total $S$, prepare $y_i=nx_i-S$. This has sum zero. Odd scaling and common translation commute with each guarded gate, so the displacement at $y$ is $n$ times the displacement at $x$.

Both arguments quantify over every finite reduced word in their stated carriers. The finite matrix enumeration and literal witness replays specified in this preregistration audit particular instances. The path proof concerns the total parity-guarded maps. A prescribed simultaneous schedule or additional H3 collision law constitutes a different action.
