# Sources and authority

Status: NON-CANONICAL source manifest. No third-party proof text or source
code is copied into this note. The proofs and both Python scripts were
written in this session and use only the Python standard library.

## Public TWIST-J basis

Repository: https://github.com/mathorn1973/twist-j
Main at the start of this lane: 08352d069ede39cdada10b856776d501a6478095.
Release: Public Canon v122, tag canon-v122 (tag object
23da1ddd81914f20c4eac7759f3cd4b1fae6b1eb, target
db045e163c58fb73c2e122630992f69c209e6b4b).
Content commit: 64a08203836e8f81d76befd5fa0781ce027f15bd.

STATUS.md, POLICY.md, AGENTS.md, CORE.md and FRONTIER.md were read first.
A full-history checkout confirmed content and tag ancestry, all five
normative SHA-256 values in canon/SHA256SUMS, and passing policy, Canon and
ledger checks. The main workflow had successful architecture-x86_64,
architecture-aarch64 and aggregate check jobs at that commit. Those checks
concern main, not the mathematics of this note.

In-repository references:

- notes/C-J-EUCLIDEAN-COLOR-BOUNDARY-N (issue #1433), PROOF.md Remark 2.3:
  the norm-one witness (2+j)/(2+j^4), identified here as beta_11.
- canon/REGISTRY.tsv row ZETA5-DEDEKIND-RESIDUE: class number one of
  Q(zeta_5), used in PROOF.md section 0.

## External source [R]

N. Alon, T. F. Bloom, W. T. Gowers, D. Litt, W. Sawin, A. Shankar,
J. Tsimerman, V. Wang, M. M. Wood, *Remarks on the disproof of the unit
distance conjecture*, arXiv:2605.20695v1, submitted 20 May 2026,
math.CO. https://arxiv.org/abs/2605.20695

PDF as read: https://arxiv.org/pdf/2605.20695, 668963 bytes, SHA-256
c00042707168d1f208e4830ebb9f80b17fdd1913c6e27a5ba4afd0a9aeaa4053.

Used: Theorem 1.1, Lemmas 2.1 and 2.2, the proof of Theorem 1.1 with the
example T={3,5,7,11,13,17}, S={101, infinity}, the display (2.2), and
section 7 (W. Sawin). [R] presents itself as a human-verified version of
an AI-generated counterexample. Theorem 1.1 is used as an external
theorem. Section 5 of PROOF.md substitutes L_i(j) for L_i(i) in its proof
and inherits the external dependencies listed there.

Not read: the original announcement and the original AI-generated proof
on openai.com and cdn.openai.com. Those hosts are not reachable from this
session. No statement here depends on them.

## Classical references

- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed.,
  Springer GTM 83, chapters 1 and 2: ring of integers, splitting of primes
  and roots of unity in cyclotomic fields.
- J. Neukirch, *Algebraic Number Theory*, Springer, chapters I.8 to I.10:
  decomposition groups, discriminants and tame ramification.
- G. H. Hardy and E. M. Wright, *An Introduction to the Theory of
  Numbers*, Theorem 315: tau(n) = O(n^epsilon).
- H. Koch, *Galois Theory of p-Extensions*, Theorems 11.5 and 11.8, and
  the Golod-Shafarevich theorem, as cited by [R].
- The bound h_K <= |Disc K| for [K:Q]>=4, as cited by [R] (its
  reference [7]). It was not checked against the original here.
