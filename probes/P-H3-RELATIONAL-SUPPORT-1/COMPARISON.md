# Frozen independent comparison contract

NON-CANONICAL prospective contract for P-H3-RELATIONAL-SUPPORT-1. No source has been executed. Both implementations expose `audit()` returning a JSON-serializable dictionary. Compare canonical JSON, with `sort_keys=True,separators=(',',':'),ensure_ascii=True`, then encode ASCII. Tuples and lists represent the same JSON arrays. SHA256 always refers to these bytes without a newline. All ring output is in the four-coefficient basis `(1,j,j^2,j^3)`, even if the internal arithmetic uses five coefficients.

The ordered outer keys are immaterial. The exact keys are `orbits`, `controls`, `local_order`, `no_b_axis_agreement`.

## Orbits

List all d in order `d1,dJ2,dI2`, then k=0..4, then p=0,1. Every item has these keys:

* `case`: `[label,k,p]`.
* `account`: `[matter_sum,radiation_sum,H,Q]`, ring values as four integer arrays.
* `period`: first positive complete-state return, with ceiling 16 ticks.
* `ready`: list `[tick,k,bit]`, including initial zero and the final full return. Only FULL post-B/bit-flip cuts belong here. Compare to the five supplied literal ready fields.
* `c_counts`: `[admitted,refused,changed]`, counting every rail pair; changed means either word differs. Full cycle counts.
* `b_counts`: `[B0,B1,B2]`, counting every site and tick.
* `bond_q`: length 32. The first 16 entries are positive x physical edges, at source site `4*x+y`, with CORR contributions. Last 16 are positive y physical edges with r0+r2+CLK contributions. Refused contacts are zero.
* `bond_h`: same 32 entries, each an exact four-coefficient Hermitian transfer.
* `bond_word`: same 32 entries, sum of target-word increments, using the same rail grouping.
* `active_sites`: sorted set of sites where nonzero B actually changed BOTH CLK and CORR on some native tick.
* `graph`: `{"vertices":16,"edges":32,"components":1,"cycle_rank":17}` after deriving retained edges from nonzero integrated q.
* `ports`: radiation-port graph. Port IDs `2*site`=CLK, `2*site+1`=CORR. Positive x edges connect CORR ports, positive y edges connect CLK ports. Only active_sites add undirected CLK-CORR edges. Dictionary `{"vertices":32,"edges":40,"components":[...]}`; each component item `{"vertices":[sorted port IDs],"edges":20,"cycle_rank":5}`. Components sorted by smallest vertex.
* `trace_sha256`: canonical digest of the sequence whose initial element is `[initial_bit,initial_field]` and each subsequent element is `[before_bit,C_field,after_bit,B_field,tags]`. A field is the ordered 16 by 4 array of ring words. Include every tick through the complete return. No floating values.

## Controls

List the cases `base,H,V` in that order, each for exactly three ticks under native law and separately under NO_B. Each item keys:

* `case`, `account` as above.
* `same_slot_h`, `same_slot_q`, `same_slot_mod2`, `same_slot_lambda`: booleans comparing the launch to base, every marked word. Lambda residue is sum of four coefficients modulo 5.
* `native`, `no_b`: lists of three tick items `{"b_tags":[16 integers],"edges":[vertical,horizontal]}`. NO_B tags are sixteen zeros. The selected vertical contact is source0,target1,rail2; horizontal source0,target4,rail3. If the selected pair is absent in that matching (tick two), use JSON null. Otherwise the edge item is `{"admitted":bool,"dq":integer,"dh":word,"delta":word,"source_before":word,"target_before":word,"source_after":word,"target_after":word}`. Delta is target_after minus target_before. Words use the four-coefficient convention.
* `native_trace_sha256`, `no_b_trace_sha256`: trace scheme identical to the orbit rule, but exactly three ticks.

Top-level `no_b_axis_agreement` is `[true,true]`: for base vs H all three vertical rails agree at initial and all C/B cuts, and every corresponding vertical contact and transfer agrees; base vs V has the analogous CORR equality. Native second C cuts must likewise have equal vertical words in base/H and equal horizontal words in base/V before their B outcomes diverge. These are assertions in both implementations, with the two booleans recording the NO_B result.

## Local order

Use S = base tick-two C field. L acts only by literal B at site1. V acts only by literal C on (source0,target1,rail2); V^-1 uses rho^-1 under the same parity rule. Products act from the right. Compute LV=L(V(S)), VL=V(L(S)), Y=LV, and K(Y)=V(L(V^-1(L(Y)))) because L^-1=L. Compare K(Y)=VL and LV != VL. Verify local and full accounts, literal inverses, and use no inserted chronological control claim.

Dictionary keys: `S`, `LV`, `VL`, `Y`, `commutator` are canonical field SHA256; `source_before`, `source_VL`, `source_LV` are source0 CLK words; `L_tags` equals `[tag(L on S),tag(L on V(S))]`; `V_admitted` equals `[admitted(V on S),admitted(V on L(S))]`; `account` is account(S). All fields and inverses are audited even when only their hashes are output.

The primary runner independently audits the fixed oriented chain matrices through a separate module. The fresh alternate native verifier does not import that module. Its graph components and cycle ranks are independently built. The explicit topological identities and seam obstruction are independently reviewed deductions, not conclusions from just matching matrix ranks.
