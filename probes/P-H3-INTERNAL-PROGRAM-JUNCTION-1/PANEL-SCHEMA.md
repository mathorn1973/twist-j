# Frozen panel and packet schema

NON-CANONICAL, L1. This file is the common contract for independently
written primary.py and break.py. No scientific execution precedes the
public source pin.

## Native indexing and exact packet

nx=2, ny=4. Site index is 4*x+y, rails are (r0,r2,CLK,CORR).
Every packet word is the canonical four coefficients in basis
(1,j,j^2,j^3). A full state is [p,field], with all eight sites and four
rails, including zeros. In each tick record

`[old_p, post_C_field, post_B_field, B_tags, contacts]`.

Contacts are sorted lexicographically by (rail,source,target), and each
is `[rail,source,target,admitted,changed,delta_H_target,delta_Q_target]`.
Booleans are encoded as integers 0/1. Source and target are the ordered
matching endpoints, including the p=1 wrap. There are 16 contacts and
8 tags per tick. B0 is encoded 0. Full inverse checks and account checks
are executed at every tick and every stage. Additionally each individual
slot preserves the sum of its four coefficients modulo 5, the residue
at j=1, because B remains idle. The two dimensions have
length 2 in x; p=1 therefore reverses the endpoints of each CORR pair.
Do not double-count the same pair within one matching.

JSON normalization is `json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True)`
encoded as ASCII with no trailing newline. Digest means its SHA-256.
Tuple/list normalization follows JSON. Canonical top-level packet has
keys `write`, `select`, `controls`. Each implementation exports
`run()` returning that packet; it performs assertions itself. Full
two-tick WRITE states are retained in the packet for the independent
relations checker. Long surveys are represented by exact digests plus
the stated summaries.

## WRITE panel

w=1-rho. Reference labels are strings A and B; their words are 2 and
-J. label complement swaps A/B. The prepared field is specified in
PREREG. Launch order: rbit in (0,1), b1 in (A,B), b2 in (A,B), with
r=rbit*w. Output `write` is a list of eight records, each with keys:

- `key`: [rbit,b1,b2].
- `account`: [M,R,H,Q] in canonical form.
- `states`: the three complete states at t=0,1,2.
- `prefix_sha256`: digest of the two native tick records.
- `payload_q`: [q at t=0,1,2] at site0 rail2.
- `decoded`: [recovered_rbit,recovered_b1,recovered_b2], recovered only
  from the complete terminal field using the explicit readback proof.
- `seam_key`: the matched initial-roster key at t=2, else null.
- `survey`: object defined next.

The survey independently starts from the original full launch at p=0,
iterates at most 512 native ticks and stops at first exact full return.
Keys: `horizon`=512, `ticks`=actual executed number,
`first_return`=first return tick or null, `trace_sha256`=digest of all
executed native tick records, `ready_visits`=list of [t,launch_key] at
each positive full-state visit to the eight-state launch roster,
`first_payload_outside`=first t whose payload is not 0 or w, else null,
`event_counts`=[admitted,refused,changed,B0,B1,B2] over the survey.
Every ready visit must have the original launch key: reference residues
2 versus 3 fix the two instruction labels and the first-column sum fixes
r. The survey predicts no particular new period. Verify each inverse and
every-stage account also in this bounded survey.

Expected payload table: A gives w on both input bits; B gives zero on
both. Full companion outputs in rows r=0,w are respectively
(J,-J) and (2,-2rho) in columns A,B. At t=2, site7 CLK is
w-s(b1), site0 CLK is s(b2). First-column linear sum minus (b1+2*b2) yields the original r.
The literal seam keys are only [1,A,A] and [0,B,B], each unchanged.

## SELECT panel

Launch order c in (0,1), k in range(5), l in range(5). All non-CORR
words are zero. Rows y=0,1 encode the X phase k; rows y=2,3 encode
the Y phase l. For phase z define d=2*rho^(2*z). A two-row block
with selector s has the four actual row words (at x=0,x=1):

- s=1: row0 (d,-d), row1 (d+1,-d+1).
- s=0: row0 (d,-d+1), row1 (d+1,-d).

Use s=c in the X block and s=1-c in the Y block. This is a literal
field preparation, not a hidden selector stored outside the field.
All 50 account packets are (M,R,H,Q)=(0,4,36,72).
At two ticks the field must equal the corresponding literal launch
(c,(k+c)%5,(l+1-c)%5), p=0. Each full orbit has least period10.
At every even cut compare the full literal prepare formula.

Each `select` record has keys `key`=[c,k,l], `account`,
`end_key`=[c,(k+c)%5,(l+1-c)%5], `period`=10,
`trace_sha256`=digest of the ten tick records,
`event_counts` in the same six-entry order,
`row_sums`=four initial CORR pair sums (four-coefficient words).
Assert the four row sums at every cut; they prove the retained selector
cannot change under this particular fixture. No extra invocation
counter, physical readout apparatus, or reprogramming path is inferred.

## Controls

`controls` contains:
- `single_word_clock`: [old_linear_sum,new_linear_sum,old_Q,new_Q]
  for four words (2,2,2,1) and (2,2,2,-j), asserted unequal sums and
  Q=26 for both. This is a deliberately supplied non-native control.
- `mirror_contacts`: list for delta=0,1,2,3,4; each entry
  [delta,e,final_pair], starting pair (2,-2), e=(3*delta)%5, after
  exactly e literal admitted C contacts. Assert rho^e=j^delta,
  unchanged sum0 and Q16 at every cut, exact inverse. This certificate
  supplies no native mechanism choosing e.
- `raw_trace_numerator`: [6,0,1,1],
  `raw_trace_denominator`: 4, for tr(rho^-1 L R)=(6-phi)/4 on the
  sum-zero subspace of O^3. Independently derive rational matrices of
  L=C01,R=C12 on basis (1,-1,0),(0,1,-1), their determinant and trace.
  The trace is not in O, excluding root-of-unity eigenvalues and thus
  a nontrivial finite invariant domain where both raw contacts always
  admit. The proof states its scope; it does not exclude nonlinear
  parity-guarded libraries or funded finite programs.

## Independent relations output

relations.py consumes the eight WRITE `states` arrays, not H3 core or
primary source. It independently constructs the literal full-state
trace graph, one directed edge per native tick, with exact deduplication.
It returns vertex, edge, connected-component counts, cycle rank, and
the rank of the oriented incidence matrix over the rationals. A graph
incidence matrix has torsion-free integer homology by its spanning-tree
proof, which is included. Expected V22,E16,c8,rank14,H1_rank2, H2_rank0.
There are no added faces. Test all payload maps on both input bits:
AA and BA have the same final map; AB and BB have the same final map;
AB and BA differ. Full-state terminal equality occurs only for identical
launch keys. Time-1 payload readback distinguishes the first labels.
