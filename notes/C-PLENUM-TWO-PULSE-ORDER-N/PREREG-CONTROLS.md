# Removal controls and future separation of the observed local marks

NON-CANONICAL. Same reservation and public basis as PREREG.md. Added after
the frozen Section A returned 11 passive hits and zero qualified ordered
pairs. This supplementary test does not alter any gate or count in A.
All eleven hits were at zero, in the same orientation. None of the control
or closure computations below have been run by this session before this pin.

1. For all 22 passive-hit arms, run the near-only preparation and the
far-only preparation separately, through the same 8192 ticks. Also check
the receiver alone. Compare the original receiver value at every one of
the 1024 final cuts, and record the first boundary of any receiver
difference on deleting the far packet (if it occurs). Input accounts for
these deliberate deletion controls can differ from the two-packet field.
Report a far-packet contribution to the recorded bit only when removing
it alters that bit on the declared reading window. This does not reconstruct
two temporally ordered contacts.

2. For each of these 22 original two-packet fields, test constancy of the
same local value at every tick after the beginning of its original window
through the first certified cut. Try exactly the aligned absolute cuts
16384, 32768, 65536, stopping that arm on success or an actual change of
the target word. At an aligned cut split adjacent defect sites into maximal
contiguous components. A component fixed by both single matchings is treated
as stationary. For each other component form its table of reachable normalized
shapes under both length-8192 clock substitution words of the published
reproduction. Normalize by the even floor of its leftmost defect. Limit a
component to 16 shapes and an intermediate support span of 1024; exhaustion
is unresolved. Each transition records exact displacement and every-tick
support bounds. Every neighbouring pair of components must have certified
separation for every future block and intermediate tick. Use the reachable
synchronous product of the two tables. Edge weight is right displacement
minus left displacement. Reject a reachable negative cycle; otherwise a
shortest-path lower bound on relative anchor separation together with the
individual intermediate bounds must give at least 2 between the defect
supports throughout every transition. An isolated stationary component must
actually contain the declared origin word. Failure of this sufficient test
does not disprove permanence. Preserve the outcomes by arm and report how
many pairs have both arms certified. Only a finite certificate combined
with all-future induction qualifies for the permanence statement.
The actual clock is covered by its aligned block identity. No new
one-line readout or two-write claim is tested by these supplementary gates.
