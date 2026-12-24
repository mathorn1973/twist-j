# Exact independent descriptor contract

The two engines share the mathematical specification and the output
contract only. Fields use site index 2x+y and rails (r0,r2,CLK,CORR).
Every output word has the four integral coefficients in (1,j,j^2,j^3).
Internal arithmetic and update code remain separate.

For label ONE,J2,INVJ2, phase k=0..4 and bit p=0,1, the key is
`ref_<label>_k<k>_p<p>`. These are exactly the thirty preparations in
PREREG-REFERENCE.md, each with max_ticks=64. `audit()` from the blind
module returns all thirty native descriptors. Its `controls()` returns
a dictionary with the same keys, each mapped to two descriptors under
NO_B and NO_C. The primary produces the same two maps independently.

Stop at first positive complete field-and-bit return or 64. Use ASCII
`json.dumps(value,separators=(',',':'))` plus a newline for a packet.
Initialize the trajectory hash with `['INITIAL',0,p,initial_field]`.
Append `['C',tick,old_p,post_C_field]` and
`['B',tick,new_p,post_B_field]` each tick, including in the controls.
The endpoint hash is the single packet `[final_field,final_p]`.
No object keys appear in the hashed packets. Tuples encode as JSON arrays.

For NO_B the C field is the actual transported field and the B field is
identical, with all B0 tags. For NO_C the C field is the initial field of
that tick and the B field is the actual onsite result; no C edges are
executed, admitted or changed and spatial flux is empty. The bit flips
in both controls. Initial-active NO_C fields can change on odd cuts.

Each descriptor has exactly these fields:

```text
nx, ny, initial_bit, max_ticks
initial_account = [Qm,Qr,Qh,Q]
executed_ticks
return_tick = first complete return, or null
trajectory_sha256, endpoint_sha256
branch_counts = [B0 site events,B1 site events,B2 site events]
horizontal_q_cuts = four values grouped by source x of each CORR contact
vertical_q_cuts = two values grouped by source y of each other contact
horizontal_h_cuts, vertical_h_cuts = the corresponding ring-valued sums
admitted_C_pairs = all admissions, including equal/zero pairs
changed_C_pairs = executed pairs changing either endpoint
```

Each implementation checks local contact continuity, complete accounts
at both stages, and native exact inverse. Closed orbits have equal totals
on parallel full cuts. The wrapper compares canonical sorted-key JSON of
the entire native map and entire control map, retaining separate digests.
There are thirty native and sixty control descriptors in total. Additional
mathematical checks cannot change the contracted data or frozen laws.
