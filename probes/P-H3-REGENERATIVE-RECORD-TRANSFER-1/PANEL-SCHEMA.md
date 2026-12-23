# Common packet contract

NON-CANONICAL prospective L1 comparison. This file specifies interfaces,
not an implementation. Each new panel defines run() with no automatic run.
Native arithmetic and all assertions are separately written.

All emitted O words use four integer coefficients (1,j,j^2,j^3).
Canonical JSON uses sort_keys=True, separators=(',', ':'), ensure_ascii=True.
SHA-256 refers to those ASCII bytes, without a trailing newline.
Lists and tuples have the same JSON encoding. No floats, times or hostnames.

## Evolution packet

Return a dictionary with exactly keys `runs`, `causality`, `controls`.
`runs` is ordered by b=0,1 then s=0,1. Each entry has these keys:

* `key`: [b,s].
* `account`: [M,R,H,Q], all three ring words in the common basis.
* `states`:19 full states at ticks0..18. Each state is [p,field], with
  eight cells in x-major order, each cell [r0,r2,CLK,CORR].
* `counts`:18 rows [C_admitted,C_refused,C_changed,B0,B1,B2]. Each
  tick counts all16 contacts and all8 B sites. `changed` compares both
  literal endpoint words, not only a scalar projection.
* `history_sha256`: digest of the18 ordered audit records. A record is
  [pre_p,post_C_field,post_B_field,B_tags,contacts]. B_tags is length8.
  A contact is [rail,source_index,target_index,admitted_int,changed_int,dh,dq].
  Sort contacts by (rail,source_index,target_index). Native ordered pairs
  in rails0,1,2 are (4x+p+2k mod row, next row), k=0,1; rail3 pairs
  (4p+y,4(1-p)+y). The dh/dq is the named target's gain. Preserve that
  orientation even when p=1 on the width2 horizontal matching.
* `ready_hits`: ordered [tick,b,s] for every positive ready hit up to18.
  Compare entire states; expected [[9,b,1-s],[18,b,s]].
* `period`: first positive exact initial-state return, expected18.
* `half_currents`:2 lists of8 entries [dh,dq], ordered x=0,1 then
  y=0,1,2,3. They accumulate CLK current on fixed orientation
  (x,y) to (x,y+1 mod4), separately over ticks1..9 and10..18.
* `readbacks`:19 entries, either [b,s] for a literal ready state, or
  null. Infer from current state only; no input label may be passed.

Audit every tick against R1-R4 including all inverse directions. Verify
the exact path for either orientation by reflecting rows0/2 when s=1.
For orientation0, per-column r in {0,w}: cut0=(r,2,0,1);
cut1=(w,J,0,1) if r=0, else(w,2,0,1); cut2=(w,J,r,1);
cuts3,4=(1-rho^2,1+rho^2,r,1), cuts5,6 analogous power3,
cuts7,8 analogous power4; cut9=(0,2,r,1). The next half uses
the same table reflected and starts with the same r. The bit always
follows actual tick parity. All other rails remain literal zero.

## Causal paired histories

`causality` has two entries ordered s=0,1, with keys:

* `side`: s.
* `record_slots`: [1,5], the two row1 cell indices, CLK only.
* `recipient_slots`: [2*(1-s),4+2*(1-s)].
* `references`: [[J,2],[2,J]], one row per b=0,1 at tick1.
* `recipients`: [[0,w],[w,0]], one row per b at tick2.
* `admitted`: [[0,1],[1,0]], native tick2 reference/recipient contact
  flags in column order for each b, independent of edge orientation.
* `recipient_q_gain`: [[0,5],[5,0]], from actual tick1/tick2 words.
* `reference_swap_equals_other_state`: true, checked on the complete
  tick1 states; no edit is used to continue a native trajectory.

Assert the complete difference supports at tick1 and tick2 equal the
stated pairs of CLK slots, with all other words and p literally equal.
Check common recipient0 and common sourcew at tick1, common referenceJ
at tick2 and original r at the recipient. The checks use native states.

## Controls

`controls` has exactly:

* `reference_lambda_residues`: [2,2,3] for [2,J,-J], by coefficient
  sum modulo5.
* `copy_deltas`: four records in run order, each [[b,s],dM,dR,dH,dQ].
  At E(b,s), copy the two source CLK words to the two empty recipient
  slots, without changing any source/reference/guard/other word/p.
  Compute this explicit non-native comparison account minus original.
  Expected [dM,dR,dH,dQ]=[0,w,2+phi,5]. Never evolve this modified state.
* `used_clk_bonds`: [[0,0],[0,1],[1,0],[1,1]], obtained from actually
  changing CLK contacts across all native histories, fixed orientation.

## Separate relations audit

relations.run(packet) derives exact graphs from complete states in `runs`.
Full chronology vertices are distinct literal (p,field), edges distinct
ordered pairs of consecutive full states (duplicate starts deduplicated).
Require V=36,E=36,2 components, incidence rank34, Smith diagonal
[1]*34+[0]*2, H0=Z^2,H1=Z^2,H2=0. Exhibit two disjoint primitive
18-edge kernel vectors and their zero boundaries.

The ready graph has the four actual states and four distinct elapsed
nine-tick edges, V=4,E=4,components2,rank2,Smith[1,1,0,0]. Its two
primitive2-edge cycles subdivide exactly into the preceding18-edge cycles.
The supplied CLK site graph retains all8 marked sites and only actually
changing bonds. Require E=4,components4,rank4,Smith[1,1,1,1],
H0=Z^4,H1=0,H2=0. Compute integer Smith forms by exact unimodular
row/column operations, not a float rank or inferred label.

The ready permutation must have two transpositions; enumerate its closure
from identity, require order2 and abelian. Temporal positive loops are not
identified with empty paths or assigned faces. No actual 2I action follows.
