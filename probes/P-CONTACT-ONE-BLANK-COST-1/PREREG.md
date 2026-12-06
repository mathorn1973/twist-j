# Single-blank contact cost

## Equation and action layer

At L1 let O=Z[rho], with rho the physical primitive fifth root used by a single positive native contact. Two slots holding a,b evolve to a+(rho-1)(a-b)/2 and b-(rho-1)(a-b)/2 when a-b belongs to 2O. Otherwise the apparatus leaves them unchanged. Begin with m literal pairs (6,2) and one zero. Stop with 20 and 12 held simultaneously by distinct actual slots. Count accepted individual contacts, including each repetition on the same two slots. Every route in the constructive gate uses labeled whole slots, keeps all byproducts, and needs neither a copied word nor additional storage. Pair supply, the total contact count and the contact count on the unique initially zero slot are distinct resources.

## Hypotheses and falsifiers

1. Three is the sharp minimum number of positive accepted unit contacts on the initially zero word. At equality there is exactly one encounter with a partner of residue 1 and two with partners of residue 2. One unbroken block of contacts on an unchanged pair cannot suffice. Two such blocks suffice.
2. The least pair supply for one blank lies between 61 and 74 inclusive. The witness fixed below uses 149 registers, 243 stamped blocks and 524 accepted elementary steps. Its pair and total-step optimality remain open.
3. At m=61 the listed sum, both conjugate Hermitian norms, slot residues and parity-bin counts admit precisely the endpoint multisets described below. When the three even words are held fixed, each choice of signed edge differences gives one connected class under genuine contacts among the other 120 words, viewed as a multiset. Reachability of any such class from the original source is open.

Any violation of the asserted filtrations or energy bound, any failing stamped contact or mismatched target, any admitted equality endpoint missed by the parametrization, or a failure of the claimed opposite-pair move fires the corresponding falsifier. An infeasible allocation is excluded by a sign or count condition before it is called an endpoint. Quantifiers use a programmable finite contact sequence. Within L1 the result measures the specified interaction resource. No autonomous scheduler or physical measurement process is part of the interface.

## Blank lower bound

Set t=rho-1. Phi5(1+t)=5+10t+10t²+5t³+t⁴, and O/(t²)=F5[t]/(t²). Indeed the constant multiplying 5 is a unit mod t². Division by 2 in the accepted transition can be computed in this quotient. Write the first two coefficients of slot i as r_i+d_i t. The residue r_i never changes. A contact i,j gives

    d_i(new) - d_i(old) = (r_i-r_j)/2 in F5.

Only the blank carries r=0, hence it must hold 20. Both its initial and final rational words have first derivative zero in the quotient. Other slots have residues 1 and 2. If their encounter counts on the blank are N1,N2, then N1+2N2=0 mod 5. With no contact the word stays 0. One or two encounters give an integer sum from 1 to 4. Three force (N1,N2)=(1,2). A sole uninterrupted pair block would have length a multiple of five, on which the pair operation is exactly the identity. The requirement of two distinct partner charges follows at the three-contact minimum. At larger counts, the congruence by itself allows a single partner that changes between visits.

The verifier independently propagates the first four orders after the constant by the chronological graph matrices I+t(e_i-e_j)(e_i-e_j)^T/2. The canonical five coefficients modulo t⁵ carry a multiple of five from the constant to the fourth order via 5=−t⁴. For integer endpoints 0 to 20 and 2 to 12 the four changes are therefore (0,0,0,1) and (0,0,0,3) in F5.

## Pair budget and equality cases

Put v=w−4 and e_i=rho^i for i modulo 5. The two nonzero source charges become +2 and −2. In each residual slot use the unique representation v=sum a_i e_i with sum a_i equal to +2 or −2 as specified by its residue. The five-coefficient presentations differ by a multiple of (1,1,1,1,1). The average of the squared magnitudes at all four embeddings is

    Q(v) = (5 sum a_i² - (sum a_i)²)/4.

The formula follows by orthogonality of the five characters, with the trivial character omitted. A pair step preserves both complex Hermitian norms by rotating its half-difference by a unit of modulus one. It also preserves the ordinary word sum. Minimum residual energy is 3/2, attained at the twenty signed words ±(e_i+e_j), i<j. The initial energy is 8m+16. The two targets use 16²+8²=320. Hence 8m−304 ≥ 3(2m−1)/2, giving m≥61.

For m=61 the residual energy 184 exceeds 121·3/2 by just 5/2. The integer sum of squares a_i² moves in steps of two for fixed sum ±2. Thus 120 residual words are minimal and one has Q=4. A contact starts with two equal parities in O/2O and leaves two equal parities since their difference is rho times the old difference. The count in each parity bin is invariant modulo two. All original words and both targets are even. The ten unordered pairs of axes give ten distinct nonzero bins since the sole relation of the five axes over F2 is their full sum. A Q=4 word has either one coefficient ±2 or four coefficients of absolute value one. The latter has nonzero parity. The exceptional word is uniquely of the form 2s e_h, s=±1. Indeed the odd occupancy required in the zero bin cannot be supplied by any of the 120 minimal words.

Let P_ij,N_ij count the two signs of the minimal pair ij. Each P+N is even. The adjacent edges (i,i+1) and diagonals (i,i+2) have different squared magnitudes 2+2cos(2pi/5) and 2+2cos(4pi/5), interchanged at the other embedding. All other contributions agree at the two embeddings, so 60 words of each kind occur. For the residual words the total is −28e_0 and the sum of all representative coefficients equals 2, since the residual charges are 61 positives and 60 negatives. Their aggregate coefficient vector is consequently (−22,6,6,6,6).

Set t_ij=(P_ij−N_ij)/2. Its signed degrees are H=(−11,3,3,3,3)−s e_h, now using the ordinary coordinate vector at index h. Choose adjacent differences a_i=t_(i,i+1) with sum |a_i|≤30 and put r_i=H_i−a_i−a_(i−1). The diagonal differences b_i=t_(i,i+2) are uniquely fixed by

    2b_i = r_i - r_(i-2) + r_(i-4) - r_(i-6) + r_(i-8).

This inverts b_i+b_(i−2)=r_i. Each is integral because the sum of the r_i is even. Require sum |b_i|≤30. In each of the two edge kinds distribute 30−sum |t_ij| opposite-sign pairs arbitrarily. With q such pairs on an edge set P=2max(t,0)+q and N=2max(−t,0)+q. These conditions reconstruct the charges, parity bins, sum, 60/60 split and both complete norms. For the converse check, the adjacent and diagonal squared magnitudes add to three, giving 180 for the minimal words and four for the exception. Preserving the sum permits the shift back to w. The signed degree sum fixes the charge difference after the exception, while the known total fixes both counts. Slot labels of each defined nonzero charge may be assigned arbitrarily. With the three even words held fixed, each opposite-sign pair on ij can be rotated together on a genuine contact to (i+1,j+1); same-sign words from that parity bin are identical. Every redistribution with fixed edge differences is thereby connected, and all these restricted moves preserve the signed differences.

## Code, carrier, systematics and fixed gates

The earlier public scope covers arbitrary finite supply, including a 105-pair one-blank witness. The 95-, 82-, 79- and 74-pair scouting schedules, the filtration and the equality derivation were known before this registration. The concrete 74-pair plan is a disclosed positive fixture, separate from the fresh formal audit. A shorter unit count on another schedule would be compatible with all three hypotheses. [Earlier claim](https://github.com/mathorn1973/twist-j/issues/2252) · [Public 105-pair witness](https://github.com/mathorn1973/twist-j/pull/2257) · [New reservation](https://github.com/mathorn1973/twist-j/issues/2300)

The exact verifier uses standard-library Python. The literal schedule is schedule.json, SHA-256 d4a05ba80fb492d151049003cd5bec570d8350767ad32d79ddca19035483023f. It uses a cyclic five-trace carrier and a chronological filtered-graph calculation. The scout used four power-basis coefficients and a separate earlier trace interpreter. G01 replays each positive native unit. G02 repeats all four Galois-conjugate programs after a nontrivial permutation of raw pairs. Each conjugate changes the powers to their positive residues in {1,2,3,4}. G03 compares graph jets at every touched slot, checks the optimal multiplicities, and perturbs the last block to require loss of the target. G04 enumerates all signed five-coordinate shells with absolute coefficient at most two through sum of squares four. G05 constructs both signs and all five exception positions with adjacent values (−3+u,1,0,2,−3−u) for −2≤u≤2, with two separate placements of cancelling pairs. It checks each feasible fixture against the original source ledger and checks all ten actual opposite-pair motions. The general classification rests on the inversion proof, independently of sample coverage.

All five checks must pass and stdout must be byte-identical on both designated Linux architectures. Formal gate execution starts only after a public commit and readback of all three inputs. The pair bound and blank minimum apply only to the given source, conserved remainders and native contact law. The fourth-order graph check does not by itself characterize full reachability.
