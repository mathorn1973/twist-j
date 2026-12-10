# Completed result of P-H3-REFERENCE-CIRCULATION-1

Status: NON-CANONICAL; completed REJECTED_COMPONENT_OR_MISMATCH.
Action layer: L1 only. No scientific acceptance or Canon promotion.

The immutable source pin is `7b094a4911dfdd7dc7ec0487c184336848fa3a1b`.
The run exited zero with empty stderr and 114406 bytes of exact stdout,
SHA-256 `97df7ff15e3ad1cbda6463ff961819853d68a01b0556438246913233058c04c0`.
It is a completed rejected-component audit, not an abandoned execution.
The identifier is consumed. Its frozen files must not be changed or resumed.

## Fired falsifier

The primary engine completed its thirty predicted native cases and sixty
altered-law controls. The blind native audit rejected the first phase block
of `ref_ONE_k0_p0` with label "scalar and Hermitian current on every block
cut". Consequently native agreement is UNAVAILABLE. The two sets of sixty
control descriptors did agree, with digest
`10c6c7eb40b68a03c954e0096f9c81e9e5c164600f8cbda9d9f8e1992545abe0`.
The frozen acceptance predicate requires both native and control agreement;
therefore this record is rejected regardless of the primary's success.

## Static diagnosis after the completed run

The blind `accumulate()` helper returns an outer list. Its first block
comparison in `blind_reference.py` uses an expected outer tuple. Python
rejects this list-versus-tuple equality regardless of its entries. The
separate recovery-cut comparison receives a tuple directly from
`edge_transfer()` and has no corresponding defect. This is a comparator
representation bug, not evidence that the underlying current values differ.
It also supplies no evidence that the later native assertions would pass.

No accepted verifier or mathematical threshold is repaired here. A fresh
P-H3-REFERENCE-CIRCULATION-2 may correct that one outer-container literal,
with a separate public source pin and explicit exposure to these results.
It must complete the original same roster, same predicted periods and
currents, same horizon and same controls before any agreement claim.

## Evidence and bounds

The original specifications, proof, separate review and both engines are
preserved. EXPECTED.txt is the original completed output, RUN.md the neutral
local execution record. Public architecture checks reproduce that exact
output; a green replay is evidence of reproducible rejection, not an audit
PASS. No Maxwell interpretation, native preparation, physical energy or
geometric emergence follows from this rejected comparison.
