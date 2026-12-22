# Frozen independent panel comparison

NON-CANONICAL L1, part of P-H3-NATIVE-OPERATION-PAIR-1.
No panel execution precedes the public source pin.

Both panel modules expose run() with a JSON-serializable list, in order
NINE_FIVE_C0, NINE_FIVE_C1, SEVEN_SIX. Normalize all tuples/lists by
json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True).
Compare the resulting ASCII bytes exactly. Do not write host metadata.

Each panel dictionary has exactly these keys:

* name: one of the three strings above.
* dimensions: [m,n], [9,5] or [7,6].
* lengths: [2*n,2*m].
* period: 2*m*n.
* initial: all16 cells in x-major order, each four words in rail order,
  each word four integers in basis1,j,j^2,j^3.
* accounts: [matter_sum,radiation_sum,H,Q], first three four-word vectors.
* ticks: exactly period entries, chronological from the given seed p=0.
  Each entry is [old_p,post_C_field,post_B_field,B_tags,contacts]. B_tags
  is16 integers in site order. Contacts are sorted by (rail,source,target),
  each [rail,source,target,admitted_int,changed_int,delta_H,delta_Q].
  Delta is the target's after-C account minus before-C account. All32
  contacts per tick are included, even unchanged and refused ones.
* ready: all [a,b,t] in lexicographic a,b order, t is the unique even
  full cut in [0,period) at which the literal Cartesian field occurs.
* actions: same order, each [a,b,a_next,b_next_A,a_next_B,b_next],
  concretely [a,b,(a+1)%m,b,a,(b+1)%n], established by native replay.
* first_returns: same order, each [a,b,X_ticks,Y_ticks], including p.
  X_ticks=2*m, Y_ticks=2*n, checked from native states.
* counts: [C_admitted,C_refused,C_changed,B0,B1,B2] over the seed period.
* currents: all64 oriented physical bonds, sorted by (rail,source,target),
  each [rail,source,target,total_H,total_Q], zeros included. For rail<3,
  target increments y; for CORR target increments x, coordinates mod4.

The independent implementation may use its own internal arithmetic,
iteration order and data types. Conversion to this shared public schema
is only at the comparison boundary. Test assertions in each panel must
be derived independently from PREREG.md, without importing the other panel.

The wrapper returns compact packet hashes and scientific summaries, not
all duplicated raw histories. Full histories and matrices are exactly
reconstructible by the frozen modules. The SHA-256 comparison includes
every entry above. A mismatch prints a deterministic rejection identifying
the affected component. Passed earlier components remain reported.
