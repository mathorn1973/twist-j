# Result: exact finite transfer audits agree

NON-CANONICAL / NO AUTHORITY. Candidate C-J-FROBENIUS-TRANSFER-N.
Owner: A. M. Thorn / Codex-Relation-Transfer-20261129.
Claim: <https://github.com/mathorn1973/twist-j/issues/2171>.
Scientific placement: NOT_APPLICABLE, pure arithmetic.

**Finite status: candidate-C.** The separately authored primary and alternate
implementations each completed once at the publicly read-back source pin
`c7361cebed567237ea6dd2d09c960b18230fc3b1`. Both exited zero, wrote empty
stderr, and reported no violated or undefined scientific conditions.
The all-domain written proofs remain **candidate-T**, pending any separate
public fold. No canonical status is changed by these local executions.

The raw evidence is EXPECTED.txt and BREAK.txt; RUN.md contains exact hashes,
byte counts, commands, UTC times, runtime and source-custody checks.
No scientific source, equation, threshold, domain or counterexample was
modified after publication. No scientific rerun was performed.

## 1. A: integral identities and precision transfer

For each l=2,3,7,11 both implementations used all 81 coefficient tuples
from {-1,0,1}^4 and all 6,561 ordered pairs. Both addition and product
identities passed exactly. Frobenius congruence, conjugation compatibility
and every required exact division passed. The alternate prints more
auxiliary Frobenius checks and caches repeated delta evaluations; these
implementation-level counts are not equated with independent inputs.

Each prime has 2,187 precision cases, for 8,748 cases in total. Every case
satisfied both the leading-term congruence and the exact loss of one factor
l. The 81 norm/trace identities, three anchors and 33 integer inputs passed.

Both outputs give the anchors in basis (1,j,j^2,j^3):

| Input | delta_2 value |
|---|---|
| j | (0,0,0,0) |
| J | (0,0,-1,0) |
| phi | (0,0,1,1) |

These are 0, 1-J and -phi respectively.

## 2. B: complete finite precision maps

Both programs produced these complete image counts:

| l | n | Inputs evaluated | Distinct images | Collisions |
|---:|---:|---:|---:|---:|
| 2 | 1 | 16 | 16 | 0 |
| 2 | 2 | 256 | 256 | 0 |
| 2 | 3 | 4,096 | 4,096 | 0 |
| 2 | 4 | 65,536 | 65,536 | 0 |
| 3 | 1 | 81 | 81 | 0 |
| 3 | 2 | 6,561 | 6,561 | 0 |

There are 76,546 evaluated inputs across these six finite maps. Each map
also passed all 144 representative-independence comparisons, 864 in total.
All coordinates of each compared output vector were included.

The finite census audits precisely these six maps. The theorem for every
l!=5 and every n is supported by THEOREM.md's proof, not by extrapolating
the finite counts.

## 3. C: residue carry, norm and reference reading

Both implementations agree on every frozen comparison:

| Item | Observed finite result |
|---|---|
| Frobenius on all16 residues | Order four; conjugation is its square |
| Fixed subfield | Four elements |
| Pairing on all256 ordered pairs | Correct formula, alternating, nondegenerate |
| Teichmuller addition on all256 ordered pairs | Exact equality modulo four |
| Conjugate Teichmuller sum | Ten images: four singleton and six double fibres |
| Integer reference matrix | Determinant 5 |
| Reference reading modulo two | Sixteen inputs and sixteen images, singleton fibres |
| Norm modulo two | Four images, fibre sizes(1,5,5,5) |
| Reference reading modulo five | 625 inputs,125 images, every fibre size5 |
| Kernel witness(1,2,3,-1) | Exact reading((0,0,0,0),(5,0,0,0)) |

The integer matrix, in the declared power basis and output basis (1,t)^2,
is identical in both outputs:

    [[ 2, 0,-1,-1],
     [ 0, 1,-1,-1],
     [ 1, 0, 1,-1],
     [-1, 2,-1, 0]]

Both programs retain the same first encountered coordinate-convention
witness: a=b=j^3, standard Witt correction ab=j, literal second digit
(ab)^8=j^3. Thus the two conventions demonstrably differ. The alternate
also prints element-period counts(1:2,2:2,4:12), consistent with the declared
automorphism-order check. These extra display details do not enlarge the
frozen scientific claim.

## 4. D: all opposition controls survive

| Control | Observed result in both implementations |
|---|---|
| Normalized C2 cocycles | Two cocycles; one distinct coboundary, the zero one |
| Zero carry extension | Sorted element orders(1,2,2,2) |
| Nonzero carry extension | Sorted element orders(1,2,4,4) |
| All extension triples | Associativity comparisons passed |
| Integer split control | All7,225 declared quadruples passed |
| Characteristic-two square versus integral lift | Intrinsic polarization zero; lifted, divided cross term gives bd |
| Boolean carry | All511 binary vectors of lengths0 through8 passed |
| Nested B | All256 quadruples gave2*B(x,y)*B(u,v) |
| Third cross-effect | All64 triples gave zero |
| Nonassociativity witness | (4,0,0,0) differs from(2,0,1,1)=t^2 |
| Failure of residue descent | delta_2(0)=0 while delta_2(2)=-1 |
| Joyal versus ordinary digit | delta_2^2(2)=-1, but the ordinary third bit is zero |
| Stationary input | delta_2(j)=0 |
| Prime-five obstruction | All four j^a-1 are nonzero modulo five |
| Ternary carry | Ordinary carry0; Witt correction1 |
| Prime-order noncommutation | delta_2(delta_3(2))=-3; reverse order0 |

The four exact prime-five obstruction vectors are (-1,1,0,0),
(-1,0,1,0),(-1,0,0,1),(-2,-1,-1,-1). Both outputs retain them and their
coefficientwise residues. No negative control was removed or reinterpreted
as an affirmative physical result.

## 5. Evidence comparison and boundaries

The primary reports failures=0 and undefined_cases=0. The alternate prints
zero violations for each condition and no undefined/error cases. Both final
markers agree with their zero exit code and empty stderr. The streams have
different formats and different auxiliary check counts; the complete frozen
scientific domains, image/fibre data, matrices and witnesses agree.

The root read both complete raw streams and compared them with PREREG.md.
A separate analytical helper checked the same complete streams from commit
19413edf07c02872fbc8bee48d96f6ca06f20ecd against its pre-execution matrix,
including every A/B/C/D block and all named witnesses, and found agreement.
It independently hashed the two Git output blobs and confirmed both byte
counts and SHA-256 values in RUN.md. It did not rerun either program or
recheck the actual runtime environment. This is same-session scrutiny;
no external independent review is asserted.

No frozen mathematical falsifier fired in these executions. The negative
controls instead preserve the explicitly stated failures of stronger
interpretations. The written group-ring counterexample and other all-domain
proofs were not new finite tests in this run.

The codes were separately authored, then cross-reviewed before publication.
Both executions occurred on one x86_64 host. Two successful local programs
do not satisfy a two-architecture scientific gate. The notes-only GitHub
workflow checks repository policy, tooling, Canon, ledger and gate contracts
on two architectures but does not execute these candidate programs.

This package proves no native H3 apparatus, retained material memory cycle,
TIL rank increase, information creation, occurrence law or physical dynamics.
It claims no priority for the classical p-derivation/Witt framework.
