# Independent exact comparison contract

This format is frozen before either implementation executes. The blind
implementation may read this file and the preregistrations, not the primary
Python files. It supplies `audit()` returning a dictionary from case key to
the descriptor below. Internal representation and algorithms are separate.

Canonical output words use four integer coefficients `(1,j,j^2,j^3)`.
Fields have flat site index `x*ny+y`; rails are `(r0,r2,CLK,CORR)`.
JSON arrays are used for every tuple. A packet is Python standard-library
`json.dumps(value,separators=(',',':'))` encoded as ASCII followed by one
newline, with no floating point. No object-key order enters the digest
packets since each packet is an array.

For each case, stop at the first positive complete return or its ceiling.
The trajectory SHA256 starts with packet `['INITIAL',0,p,initial_field]`.
For every tick t append `['C',t,old_p,post_C_field]` and then
`['B',t,new_p,post_B_field]`. The endpoint SHA256 is the single packet
`[final_field,final_p]`. All complete accounts and exact inverses are
checked independently at every stage. Both implementations derive each
contact current from the changed endpoint accounts.

Descriptor fields:

```
nx, ny, initial_bit, max_ticks
initial_account = [Qm,Qr,Qh,Q]
executed_ticks
return_tick = least positive complete return, or null
trajectory_sha256, endpoint_sha256
branch_counts = [number of B0 site events, B1 events, B2 events]
horizontal_q_cuts = nx entries, grouped by the source x of each CORR contact
vertical_q_cuts = ny entries, grouped by source y of contacts on rails 0,1,2
horizontal_h_cuts, vertical_h_cuts = same sums with Hermitian ring values
admitted_C_pairs = all pair admissions, including pairs fixed by the formula
changed_C_pairs = number of executed pair updates changing either endpoint
```

For a complete return, all parallel cut totals agree within each axis,
separately for the scalar and Hermitian current. Refusals count as no
admission and no change. Zero/equal pairs count as admissions with no change.

## Exact case roster

All initial bits are zero except where named. All unmentioned coordinates
are zero. Rho=j^2, J=1+rho, I=-j-j^2, D=1-rho.

1. `flow_FORWARD`, `flow_REVERSE`, `flow_ZERO`, `flow_DENSITY_ALIAS`,
   `flow_TRACE_BLIND`: 4x2, only row-zero CORR `(a,b,-a,-b)` with `(a,b)`
   respectively `(2,0)`, `(0,2)`, `(1+rho^2,1-rho^2)`, `(J,-D)`, `(J,D)`.
   Ceiling ten.
2. `flow_n_-3`, `flow_n_-2`, `flow_n_-1`, `flow_n_0`, `flow_n_1`,
   `flow_n_2`, `flow_n_3`: same carrier with `(a,b)=(1+n,1-n)`, ceiling ten.
3. `phase_2x2_k0` through `phase_2x2_k4`, and `phase_4x4_k0` through
   `phase_4x4_k4`: the five selectors in PREREG-PHASE, ceiling eighteen.
4. `relative_2x2`, `relative_4x4`: the active relative-phase preparation
   `(1,-1,epsilon J,-epsilon J)` at each site, ceiling ten.
5. `memory_offset0_p0`, `memory_offset0_p1`, `memory_offset1_p0`,
   `memory_offset1_p1`: 4x2, row-zero CORR `(b+1,b-1,b+1,b)`, offset b
   and initial matching bit given in key, ceiling eighteen.
6. `product`: 4x2, row-zero CORR `(2,0,-2,0)` and row-one CORR
   `(2,0,2,1)`, ceiling ninety.
7. `coupled_J_FORWARD`, `coupled_J_REVERSE`, `coupled_INVJ_FORWARD`,
   `coupled_INVJ_REVERSE`: the four coupled preparations in PREREG.md,
   each ceiling 32768.

This gives 33 descriptors. The primary wrapper compares canonical sorted-key
JSON for the whole descriptor dictionary. Separately written mathematical
checks may add more proof audits, but cannot alter these preparations,
ceilings, native laws, equalities or the reported descriptor values.
