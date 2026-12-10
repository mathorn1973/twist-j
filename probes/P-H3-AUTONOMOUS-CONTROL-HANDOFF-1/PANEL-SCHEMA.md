# Frozen independent-panel interface

NON-CANONICAL prospective L1. This is a data contract, not implementation.
Each new panel supplies run() and has no automatic run on import. Canonical
JSON uses sort_keys=True,separators=(',', ':'),ensure_ascii=True. Hashes
are SHA-256 of those ASCII bytes without a trailing newline. All wire
ring words use four integer coefficients (1,j,j^2,j^3). Lists and tuples
have the same JSON meaning; no floats or execution-dependent values.

Return exactly {'native': [...], 'no_b': [...], 'causality': [...],
'alphabet': {...}}. Native and NO_B each contain 50 entries in (b,k,l)
lexicographic order, b=0,1 and k,l=0..4. Full state is [p,field], with
8 cells x-major and 4 rails per cell. Every ring word has length four.

## Common history and current conventions

Each history record is [pre_p,post_C_field,post_B_field,B_tags,contacts].
Contacts are sorted by (rail,source,target) and each is
[rail,source,target,admitted_int,changed_int,dc,dh,dq]. dc/dh/dq are the
named target's gains. Keep native ordered endpoints, including width-two
p=1 horizontal pairs. B_tags has 8 entries; every local B guard, local
account and local inverse is audited. For NO_B, post_B_field and B_tags
are null; omitted scattering is not represented as B0.

Every contact's source losses equal the target gains. Every dh and dq is
zero on these histories, including NO_B. Audit exact forward/inverse C,
pair sums/norms, marked endpoint residues, full accounts/integrality and
native full inverse where present. Every native full and post-C cut must
match the section4 oracle and phase covariance. NO_B has its own closed
form and C-only inverse. Count every contact, even equal or refused.

Current array has 32 entries [dc,dh,dq], rail-major then source site0..7.
Do not combine the two horizontal source bonds. Counts are aggregate
[C_admitted,C_refused,C_changed,B0,B1,B2] for native, first three only
for NO_B. Account is [M,R,H,Q]. Material column sums are zero and full
column H,Q=(4+2Theta,14); column R is allowed to change.

## Native entry

Exactly these keys:

* key: [b,k,l].
* account: complete initial account.
* states: 31 full states, cuts0..30.
* history: 30 records in the convention above.
* history_sha256: digest of that history.
* counts: six aggregate counts over30, required [285,195,75,230,5,5].
* block_counts: ten six-entry counts over consecutive3 blocks, alternating
  [34,14,11,24,0,0] and [23,25,4,22,1,1], beginning with its b value.
* ready_hits: all positive hits through30, records [tick,b,k,l].
* output_key: the read of cut3 from full literal ready membership.
* least_period: 30, checked as the first positive full input return.
* currents: full30 current array. Only dc at rail3 sources1,5 is nonzero,
  equal to -5w at each; all other entries are zero.
* corr_laps: five rows, each [dc_at_source1,dc_at_source5] for a consecutive
  six-tick window, each required [-w,-w].

Native covariance: retain same-b k=l=0 traces and compare all material
words in both rails at every full and C cut after multiplying them by
j^k or j^l per column. All radiation and tags must agree. Check all50
histories explicitly; do not derive their packet entries by transformation.

The reader checks membership in the literal roster first, then reads b=p,
k,l from the actual row1 first material units and verifies the controller
words. Never use a launch label to decide whether an arbitrary state is ready.

## NO_B entry

Exactly key,account,states,history,history_sha256,counts,ready_hits,
first_ready,least_period,currents. states has11 full states and history10
records. The reader is the same literal 50-state roster. first_ready is
one [tick,b,k,l] record: [3,1,k+4,l+4] fromb0, or [7,0,k+1,l+1]
fromb1, phases modulo5. A final ready hit at10 returns the own initial
key. Require first complete period10 and the NO_B cut3 formula in PREREG.
All three full10 current coordinates vanish at every bond. Counts are
computed exactly; no fixed NO_B census is asserted before computation.

## Causal records entirely within the native histories

There are25 entries in k,l order, with exactly these keys:

* phases: [k,l].
* origins: [[[1,k,l],0],[[0,(k-1)%5,(l+1)%5],5]].
* input_difference_slots: [[1,3],[5,3]]. These are the only differing
  words in the two full source cuts; both matching bits are1.
* initial_controls: two rows [p,CLK_site1,CORR_site1,CLK_site5,CORR_site5].
  They are [1,J,J*rho^4,J,-J*rho^4] and [1,J,J,J,-J].
* receivers_before_second: complete row0 cells at sites0 and4, equal
  across both compared histories after their first native step. They
  are [-d_x,+d_x,0,0] for d0=j^k,d1=j^l.
* first_tags: two full eight-entry B-tag lists, A at tick1, B at tick6.
  Only site5 is active in A (tag1); all B tags are zero in B.
* opposite_cells: column1 row1 cells just before each second C, namely
  [J*d1,-J*d1,1,-1] and [d1,-d1,J,-J*rho]. Check actual full cuts.
* opposite_accounts: their [M,R,H,Q] values, [0,0,2+2Theta,10] and
  [0,J*w,2+2Theta,10]. Check the equality of M,H,Q and difference of R.
* second_material_admitted: two rows indexed A,B, in column order,
  [[1,0],[1,1]], using the actual r0 contact records; r2 must agree.
* after_second_receiver_r0: two rows indexed A,B, columns0,1:
  [-rho*d0,-d1] and [-rho*d0,-rho*d1]. Check actual post-C fields.

Do not run a swapped fixture. A uses its own transitions1,2; B uses its
already executed transitions6,7. No new off-chronology causal input is needed.

## Alphabet and old-encoding boundary packet

alphabet has exactly keys members,residue_codes,census,pairs_sha256,
old_low,old_high,required_gain,feasible.

members is the lexicographically sorted list of all31 distinct four-word
representatives of A in PREREG A8. residue_codes is the corresponding
list sum_i ((coefficient_i mod2)*2^i). Its 16 fibres have one singleton
zero and15 antipodal pairs. Enumerate ordered (a,b) in members order;
audit every contact and inverse, admission iff a=b or a=-b, and zero
H/q current. Nonzero antipodal pairs change. Each digest row is
[a,b,output_a,output_b,admitted_int,changed_int,dc_left,dh_left,dq_left].
census is [61,900,31,30], meaning admitted,refused,equal,nonzero_antipodal.
pairs_sha256 hashes all961 rows in that order. The full rows need not
be emitted; both independent panels must produce the same digest.

old_low=[0,2-rho,11-phi,21] and old_high=[0,3-2rho,13,26] are complete
column accounts of the old Q47 preparation. Check these from literal
four-row words (-d,d,r,0),(d,-d,2,-J),(0,0,0,0),(0,0,1,0), for
r=0,w and every d=j^k. required_gain=[w,2+phi,5] lists R,H,Q gains.
These are account checks, not a rerun or resumption of the earlier probe.

feasible is exactly {'input':[0,2],'output':[w,J],
'left_gain':[w,2+phi,5],'input_membership':[true,false]} in ring-word
wire format except the final integers and booleans. Check it by actual
forward/inverse C and complete pair conservation. No prepared native
reset is claimed for this isolated contact.

## Relations module and compact public output

relations.run(packet) derives literal ready edges from native cut3, checks
all ready hits through30 and first input return30, and labels five cycles
by k+l-3b mod5. It tracks exact elementary integer U,V operations on the
50 by50 incidence and verifies U*boundary*V=D with 45 ones and5 zeros.
Emit primitive cycle chains, zero boundaries, rank45 and H-ranks[5,5,0].

Use native states[0:3] as each ready edge's actual elapsed path. Check all
150 full tuples distinct, all complete seams, five30-cycles, and equality
of each joined cycle to the first30 states of its actual starting run.
Emit lengths and orbit hashes; no 150 by150 Smith reduction is claimed.
Check native closure10, projected commuting closure25, and absence of
the pure (b,k,l)->(1-b,k,l) target from every actual full orbit. The
additive loop on directed site edges(1,5),(5,1), with coefficients-w,
has exactly zero boundary; combining them as one oppositely oriented
unlabelled bond gives zero. This supplies no spatial two-cell.

The root compares the complete canonical packets, including states and
history, and runs relations on both. Public stdout gives their hashes,
all causal/alphabet results, and compact native/NO_B entries omitting only
states/history while adding literal initial,cut3,final states. No scientific
source or threshold is changed to fit an output. All full cuts remain
exactly reproducible from the pinned source.
