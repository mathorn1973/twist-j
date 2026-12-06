# Analytical and static review record

NON-CANONICAL / NO AUTHORITY. Candidate C-J-FROBENIUS-TRANSFER-N.
This is a source-review record, not a scientific execution receipt.
All reviewers belong to the same assistant session. No external independent
confirmation or two-architecture gate is claimed.

## 1. Frozen contract and independent authorship

The scientific preregistration was committed locally at
26487a13127f599d1b7becd82fb9fceaf7cdb6cc before code authoring.
Its SHA-256 remains
e79334bee09e70acb17e522d8eb2e29d78f3e75d88df225bfeacdd5002ca35c6.
The public-first authoring order was blocked; PREPARATION.md records the
limited local preparation and the prohibition on scientific execution.

The primary four-coefficient program was committed at
5ed30d5 and refined by static review at 74b4e1b. The latter refinement
made its integral matrix use the declared power basis and made named
anchor/counterexample output more explicit. No scientific condition changed.

The alternate five-cyclic-coefficient program and opposition note were
committed at cf349f17ce6f09ca06e967991d459f525db53af5 before its author
first read the primary program. Frozen break.py SHA-256:
99e52b154f4ff6f97608d38745cab057a835226a86060a13cc3f262af9455be7.

Only after that commit did the breaker inspect primary source 74b4e1b.
Neither source was imported or executed. The programs share the declared
scientific contract, not their ring-arithmetic implementation.

## 2. Proof cross-review

The cyclotomic reviewer examined THEOREM.md at
af35daefdb32866f87779dcdc61beb240cc790f1. The review found no mathematical
defect in the unique Frobenius lift, coefficientwise exact divisibility
drop, all-height bijection, coordinate conventions, prime classes,
obstruction at five or group-ring fibre product. The review explicitly
checked the boundary l=2,k=1 and the split-prime case, where the minimum
coefficient valuation need not be multiplicative.

The reviewer requested a scope clarification: existence of delta_5 on the
rank-five group ring does not extend the bijection theorem there.
THEOREM.md now includes the hand-derived witness z=5(u-1), whose first
two iterated-delta residues vanish although z is nonzero modulo25.
This is an added analytical boundary, not a new finite audit or changed
threshold.

The algebra reviewer examined ARITHMETIC.md at
ae3e269f1fb7187866091c8d911d74b48ba57233. Sections1-7 were checked,
including the r^16 Teichmuller lift, the literal square-root carry,
both norm/trace identities, all four rows of the integer reading matrix,
the exact image congruence, index five, the mod-five kernel witness,
and the proof of four singleton and six double lifted-trace fibres.
No mathematical defect was found in that scope. The reviewer did not
re-audit the claim-ownership table or bibliographic numbering.

The root independently read both complete proof notes and their scoped
opposition, and checked the core displayed derivations. Primary author
sources were opened for delta-rings, Witt/Joyal coordinates, cyclotomic
Frobenius and the relation-information comparison. This review does not
assert novelty or physical realization.

## 3. Static program review

The root inspected the complete frozen alternate implementation. Its cyclic
convolution and normalization implement the same integral ring through a
different representation. The reading determinant uses signed permutations
rather than the primary program's minor expansion. The frozen finite
A/B/C/D domains and counterexamples are present. No runtime performance,
output or finite scientific outcome was inferred from this inspection.

After its own source freeze the breaker inspected the primary at74b4e1b.
It found no algebraic mismatch in reduction, automorphisms, delta identities,
precision domains, Teichmuller convention, real coordinates, reference
matrix or opposition controls. It identified two evidence-path problems:

1. A failed exact-division test increased the failure count but returned a
   floor quotient, allowing subsequent expressions to use a fabricated
   replacement. This could not yield a false final PASS, but the affected
   downstream values would not be exact scientific quantities.
2. Failure examples contained generic labels with one global cap. Concrete
   inputs and bounded examples per clause would make any failure auditable;
   the four prime-five obstruction vectors should be explicitly printed.

These findings require a pre-execution source revision. They do not change
any equation, domain, expected value or scientific failure threshold. The
original primary source remains in Git, and the alternate source remains
frozen.

The accepted primary revision was authored in local helper commit
c8016088687deb10430e8b656820fa9200e154d9 and transferred with git show.
Its SHA-256 is
dddc6eeeafdd59c52d9ab9002dde653a16bf6b71999be5019d5803c204ff5f64.
The root read the complete diff against 74b4e1b. The revision preserves
the four-coefficient arithmetic and all scientific domains. Exact division
now raises an explicit undefined-value exception; guarded per-case
evaluation records the undefined dependency and continues later cases.
Output records at most three concrete examples per violated condition,
counts undefined cases separately, prints all four D6 witnesses, and can
only finish with STOP when a prerequisite is undefined. No rounded
substitute is returned. This is a static review conclusion, not an executed
fault-injection test.

The root also added a written additive-order argument to THEOREM.md:
the componentwise residue product has exponent l, whereas 1 modulo l^nO
has order l^n. This makes the non-removability of the entire carry law
explicit for n>1. It adds no finite test.

Final AST parsing and ASCII-source validation passed for both accepted
programs. PREREG.md and break.py matched their frozen SHA-256 values.
Whitespace checks passed. All changed repository paths are confined to
notes/C-J-FROBENIUS-TRANSFER-N. SHA256SUMS records this prepared package;
it is a source-integrity manifest, not a scientific result.

## 4. Execution boundary at the prepared source pin

This section records the boundary before the source pin was published. The
later authorized execution is recorded in RUN.md; it does not retrospectively
turn the preceding static checks into numerical confirmation.

No scientific Python source has been imported or executed. AST parsing,
ASCII checks, checksums, Git operations and whitespace checks are static
preparation only. In particular no control was tested by deliberately
executing a modified scientific program.

Publication requires explicit authorization after the automatic approval
rejection. Both the frozen contract and accepted code must be published
and read back before actual execution. Future stdout/stderr and run
metadata must be preserved according to PREREG.md; they cannot be inferred
from this review. No file in this package asserts a finite runtime PASS.

## 5. Subsequent actual execution and output review

The owner explicitly authorized publication. The original Git history and
complete prepared source pin c7361cebed567237ea6dd2d09c960b18230fc3b1
were published and read back before the first scientific execution.
RUN.md records two completed single-architecture runs with unchanged frozen
sources, zero exits, empty stderr and no failed or undefined conditions.

The root read the complete EXPECTED.txt and BREAK.txt and compared their
scientific results. A separate algebra helper read both streams and RUN.md
from local commit 19413edf07c02872fbc8bee48d96f6ca06f20ecd and compared
all A/B/C/D outcomes against its pre-execution expectation matrix. It found
no missing named witness or scientific discrepancy. It independently
verified each stdout blob's SHA-256 and byte count against RUN.md, without
rerunning science or reading the verifier sources.

RESULT.md gives the complete comparison. The earlier UNRUN statements in
this review and the frozen program headers describe preparation at the
source pin. They are not a claim that the subsequently documented runs did
not occur. No source or mathematical threshold was altered after that pin.
