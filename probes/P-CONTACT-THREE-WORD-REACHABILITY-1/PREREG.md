# Exact native output words from two source values and from a counted blank

Public reservation [#2252](https://github.com/mathorn1973/twist-j/issues/2252). The L1 carrier is the accepted/refused pair contact of Public Canon v119 on O=Z[ρ], ρ=j² a primitive fifth root of unity. A program begins with finitely many literal registers at specified source values. It may mark any pair and retain either or both results. Every register and every byproduct stays in the closed array. Source counts may depend on the requested target. Reachability of a word means that an actual register equals it. A circuit using one source twice has to supply two physical preparations, including both preparation trees. The main library theorem has no extra catalysts. A separate impossibility result below permits arbitrarily prepared catalysts returned exactly. The original source pair and this question were explored before registration; the displayed translation and known-input circuit certificates are disclosed constructive witnesses. Formal checks on their complete physical realizations follow public pin and readback.

## Equation, input and observable

If x−y∉2O, the marked pair stays put. Otherwise its centre c=(x+y)/2 stays fixed and its half difference d=(x−y)/2 becomes ρd. We write π=1−ρ. A permitted contact changes each slot by a multiple of π, even on refusal. On a given admitted pair any residue k=1,2,3,4 of the rotation exponent can be reached with exactly k successive contacts. Their intermediate pairs are admitted because their differences are 2ρˡd. Reordering the available slots has no effect on a reachable finite tuple.

For two distinct sources a,b write b−a=2ᴰu, u∉2O. The target set of individual outputs from arbitrarily many copies of these two sources is exactly

| Input | Actual individual outputs |
|---|---|
| D=0 | a,b |
| D=1 | a+u(1±ρᵏ), k=0,1,2,3,4 |
| D≥2 | a+u[πO ∪ (2ᴰ+πO)] |

Equal sources can only reproduce their common word. Every finite tuple from the specified set is simultaneously available with a sufficiently large finite initial supply: run disjoint copies of the preparation trees. When a and b are supplied in whole pairs, unused mates remain in the array.

The quotient O/2O is the field of sixteen elements since Φ₅ is irreducible modulo two (the order of two modulo five is four). Thus scaling all differences by u preserves acceptance in both directions. Translation and scaling commute with the accepted formula. This proves an exact correspondence with the normalized sources 0,2ᴰ for every possible schedule, including refusals. The class boundary in the last line is in these normalized coordinates, even if u itself is divisible by π.

For D=0, unlike normalized inputs refuse, equal ones are fixed. For D=1, mark any slots of 1±ρᵏ. Different phases refuse because their residues modulo 2 differ. Equal signs at the same phase give identical words. Opposite signs of the same phase advance together to the next phase. Any listed word is obtained with one plus/minus pair. More precisely, for a labelled array initially consisting of positives 2 and negatives 0, at each nonzero phase the positive and negative populations coincide, and any assignment with this property and the initial sign counts can be reached. Pair the opposite labels of each desired nonzero phase and rotate these disjoint pairs, leaving unmatched labels at phase zero. This also supplies a finite-exhaustion control on the native trajectory.

## Generating all allowed values

On normalized seeds 0,4 use the four explicit finite source trees in verify.py, tabulated as TRANSLATIONS with endpoints ENDS. Their respective four outputs are −π, 4−π, π, 4+π. An interior tree record (i,j,k,sign) marks the recursively supplied i,j outputs, performs k contacts, and retains its first or second slot according to the sign. Public checks replay the original native equations. Acting on these certificates by each automorphism ρ↦ρˡ fixes the integer seeds and merely changes every contact run k to k·l modulo 5. We thus have both translates of *both* seeds by every 1−ρˡ (1≤l≤4). From trees for 0+t and 4+t one may prepare both seeds translated by t+g for any one certified generator g: substitute independent translated source trees at all leaves. Translation covariance guarantees every step, and every finite integer combination terminates in a finite tree. These four generators span πO: they belong to it, their determinant in the basis 1,ρ,ρ²,ρ³ has absolute value five, and the quotient by π is F₅. Conversely every output keeps a source's residue. This proves the exact library for D=2.

For D>2 put h=2^(D−2). Scaling each successful tree by h proves that hπO is available. If every hπz is available and h is even, native C(0,hπz) produces the word (h/2)π(1+ρ)z. The factor 1+ρ is an integral unit with inverse −ρ−ρ³. Halving h therefore gives the entire (h/2)πO, terminating at πO. The affine map x↦2ᴰ−x exchanges the two normalized sources and commutes with the marked-pair formula including refusal. It supplies the complete second coset. The residue restriction is the matching upper bound.

## How many blanks the concrete preparation consumes

Copies of the physical pair (6,2) alone produce every word of either residue 1 or 2 modulo π. Supply k additional zeros. The reachable *designated output tuples* are precisely all finite tuples whose residues belong to {0,1,2} and contain at most k residue-zero entries, given sufficiently many original pairs. The residue histogram proves necessity. For a requested w∈πO reserve one blank. If w=0 keep it. Otherwise start at t=0 when w∉π²O. If w∈π²O first use a fresh 2 in C(0,2) to put π into the reserved slot, setting t=π. In either case w−t∈πO outside π²O. After h contacts with partner

    y=t+2(w−t)/(1−ρʰ)

the first slot is w. The ratio (1−ρʰ)/π is an integral unit (the quotient of two associates, each of norm five), reducing to h modulo π. Thus h=1,…,4 gives all four nonzero partner residues, and one may take residue 1 or 2. Such a partner can be made from original pairs alone. Each requested zero-class output uses a distinct supplied zero; prepare the others independently.

For the particular outputs (20,12), the schedule embedded literally in the verifier starts with one zero and 105 pairs (6,2), and returns both outputs on indicated slots after 663 accepted individual contacts. The other slots stay in the array. One zero is necessary. A separate lower bound applies to the number of literal pairs. With m pairs and z blanks let Q(w) average |σ(w)|² over the four embeddings. Native contacts preserve this energy in every embedding, as well as the sum; therefore all shifted accounts ΣQ(w−t) for integer t are conserved. For w=Σᵢaᵢρⁱ in a five-coefficient presentation,

    Q(w)=(5Σaᵢ²−(Σaᵢ)²)/4.

The minimum in residue class r=0,…,4 is r(5−r)/4. Indeed add the same integer to all coefficients until their sum is r, and minimize their squares by taking r ones. After retaining 20 and 12 the counts in residual classes 0,1,2 are z−1,m,m−1. Subtract the class minima of Q(w−t) from the remaining account. Twice the three nonnegative differences at t=1,2,4 are 50m−960, 5(6m+z−169), 5(2m+6z−127). Hence at z=1 at least 61 pairs are necessary; the exact optimal pair count with one blank is open.

## A multiplier required on all nonnegative integer preparations

Consider (x,y)↦(px+qy,qx+py) with p,q nonnegative integers. On a doubled preparation x=y=2, all data copies and blanks are words 2 or 0. Even with any additional catalysts exactly restored, their counts, squared norms and sums cancel in the final balances. The data slots must all have residues 0 or 2. Initially Q(w−1)=1 for each. The minimum in either shifted residue class (−1 or 1) is one. Every final data slot must attain that minimum. Its integer value, if integer, can therefore only be 0 or 2. An output of 2(p+q) forces p+q≤1. Conversely zero output, identity and swap are physically available with blanks and slot routing. Thus only these three rules work on *every* doubled preparation, although the specific known-input result above produces (20,12) exactly.

## Code, controls and thresholds

The sole accepted verifier is verify.py, SHA-256 78a4e0f0005e3c6f0f0723a8c2b59767f6943b09927c1a9a473d1ffcfcce6a06. It must certify the four translation trees in all four embeddings and the determinant, the native even-factor descent, the complete labelled small orbit including refusals, every intermediate microcontact of the 211-slot known-input program in independent four-coefficient and five-trace arithmetic, the final exact sums, all Hermitian energies and residue counts, and the three lower bounds. A single inadmissible marked step, incorrectly claimed word, broken conservation law, missing ring hypothesis or failed exact replay invalidates the associated gate. We seek no infinite-time autonomous clock, primitive copying operation or L4–L6 physical lift. Literature about a different physical apparatus does not enter this L1 assertion.
