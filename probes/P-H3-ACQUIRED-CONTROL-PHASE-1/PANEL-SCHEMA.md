# Frozen independent-panel interface

NON-CANONICAL prospective L1. This is a common data contract, not code.
Each new panel supplies run() and has no automatic run on import.
Canonical JSON uses sort_keys=True,separators=(',', ':'),ensure_ascii=True;
SHA-256 uses its ASCII bytes without a trailing newline. All emitted
O words use four integer coefficients (1,j,j^2,j^3). Lists and tuples
have identical JSON meaning; no floats or execution-dependent values.

## Packet

Return exactly {'native': [...], 'no_b': [...], 'causality': [...],
'isolated_control': {...}}. Runs use lexicographic order (b,k,l), with
b=0,1 and k,l=0..4, fifty entries. Full states are [p,field], with8
cells x-major and4 rails in order r0,r2,CLK,CORR, each a four-coefficient word.

### Native run entry

* key: [b,k,l].
* account: [M,R,H,Q] in the common basis.
* states:91 full states, cuts0..90.
* counts: the6 aggregate counts over90, order in PREREG A3.
* history_sha256: digest of90 records. Record format is
  [pre_p,post_C_field,post_B_field,B_tags,contacts]. B_tags is length8.
  Each contact is [rail,source,target,admitted_int,changed_int,dh,dq],
  sorted by(rail,source,target). Retain the native ordered endpoints,
  including p=1 horizontal width2 pairs. dh,dq are the named target's gain.
* ready_hits: all positive hits through90, records [tick,b,k,l].
* output_key: phase labels read from the complete state at90.
* currents:32 [dh,dq] entries, rail-major then source site0..7, keeping
  positive coordinate orientation on the corresponding rail. All must zero.
* post_c1: complete field just after C at tick1, before B.
* post_c3: complete field just after C at tick3, before B.
* first_tags: three lists of8 B tags, ticks1,2,3.
* c3_contacts:16 actual contact records from tick3, same format/order.

At every step audit shape/integrality, full/post-C accounts, local C
inverse and current balance, complete native inverse, B guards, matching
flip and closed form from PREREG. Every C preserves endpoint residues
mod(1-j). Do not demand that B preserves each marked residue.
Per-column sums over both material rails and over CLK+CORR must stay
equal to their launch values. CORR never changes at the C stage.
At n=0..90 check independent material phase covariance against base
native states for the same b,k=l=0, including post-C1/post-C3 and tags.
Check all50 inputs explicitly; covariance does not replace those runs.

### NO_B run entry

Keys: key, account, endpoint, counts, history_sha256, currents.
endpoint is the full90 state, required equal to its own input.
counts contains [C_admitted,C_refused,C_changed] only, computed rather
than presumed. currents has the same32-entry layout, all zero over90.
History records use [pre_p,post_C_field,null,null,contacts] because no
native B call belongs to this altered law. Audit account, all C pairs,
both C inverse directions, p flip and final identity for all50 cases.
Do not silently treat omitted B as an audited native B0.

## Paired causal records

There are25 entries in k,l order, with exactly these keys:

* phases: [k,l].
* post_c1_difference_slots: [[1,2],[5,2]] (site,rail).
* references: two rows indexed b, CLK(row1) in column order,
  [[J,2],[2,J]]. Check all other words of the post-C1 fields equal.
* b1_tags: two rows indexed b, tick1 B tags at row1 in column order,
  [[1,0],[0,1]].
* receivers_before_c3: two complete cells, row0 in each column,
  common to both b histories; check equality from actual full cut2.
* reference_site_account: [0,0,2+2Theta,10]. Check the complete
  row1 site account at full cut2 for each column and each b.
* admitted_c3: two rows indexed b, two columns, on the r0 rail's
  edge between rows0,1: [[1,0],[0,1]]. Check r2 agrees as well.
* receiving_material_after_c3: two rows indexed b, two columns,
  actual r0 words at row0 after C3. For d0=j^k,d1=j^l the rows are
  [-rho^2*d0,-rho*d1] and [-rho*d0,-rho^2*d1].

The receiver's two material words before C3 are(-rho*d,+rho*d)
in either history. The row1 first material partner is rho*d in the
admitted case and J*rho*d in the refused case. Verify those exact words
and local paid radiation values, not only the resulting flags. Post-C1
comparison and the later operand/receiver comparison are distinct cuts.
No paired swap is applied to an executing native field.

## Isolated-J scope control

isolated_control has exactly keys theta,theta_inverse,initial_norms,
exponents,final_norms,total_norm. Values are ring words except exponents.
theta=2-phi; theta_inverse=h(J^-1), check product1.
initial_norms=[Theta,1]; exponents=[-1,1]; final_norms=[1,Theta];
total_norm=1+Theta. Check this by actual norm of initial gaps[J,1]
and final gaps[1,J]. This is deliberately outside the positive rational
common-norm hypothesis and prevents claiming a broader obstruction.

## Relations module

relations.run(packet) derives everything from literal native states.
Require50 distinct ready starts and each sole positive ready hit90.
Get the actual output permutation and compare to (b,k+2b,l+2(1-b)).
Its50 distinct elapsed arrows form ten directed5-cycles. Construct the
50-by50 incidence matrix, track exact unimodular operations U,V,
verify U*boundary*V=D, diagonal40 ones,10 zeros. Emit cycle chains,
zero boundaries, rank40 and homology ranks[10,10,0]. No two-cells.

The4500 half-open block states states[0:90] must all be distinct by
complete tuple equality, not just hash. For each of the ten ready
five-cycles, join its actual five90-blocks at identical full seams,
check450 distinct full states and the last edge back to its start.
Emit lengths, complete-orbit hashes and counts; do not build a
4500-by4500 matrix or label a nonexistent large Smith calculation.
This exact composition and first-ready proof establish least450.

Enumerate the two projected25-state data permutations from the two b
blocks. Check distinct/nonidentity, commutation, their25-element abstract
closure and order5 of the actual50-state ready action. Each ready edge
keeps b; per-column radiation sums keep it across every stored full cut.
No mixed-b path is thereby certified.

## Public output size

Both panels return the full packet above for byte comparison and graph
derivation. verify.py emits its full canonical hash, one compact native
summary per input (omitting states/post_c1/post_c3/first_tags/c3_contacts),
the complete causal and NO_B summaries, and the relations result. Emitted
native summaries include literal initial and final full states. Full
cuts remain exactly reproducible from the pinned code and their ordered
history digests. No source or threshold is changed to fit an output.
