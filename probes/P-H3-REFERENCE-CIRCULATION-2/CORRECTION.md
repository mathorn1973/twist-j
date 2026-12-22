# Frozen successor correction and exposure

NON-CANONICAL. Source correction only; no mathematical threshold change.

The predecessor P-H3-REFERENCE-CIRCULATION-1 is a completed rejected
comparison preserved in draft PR #2351, source pin
`7b094a4911dfdd7dc7ec0487c184336848fa3a1b`, result head
`ec5268ec8bd5a2ebd232c2a022fa82b0a5285d6a`. Its exact output hash is
`97df7ff15e3ad1cbda6463ff961819853d68a01b0556438246913233058c04c0`.
The original source and failed acceptance predicate remain unchanged there.

The sole algorithm-source difference is in `blind_reference.py`:

```diff
-    require(block_cuts == ([5 * orientation] * 4, [0] * 2,
-                           [scale(CURRENT_H, orientation)] * 4, [ZERO] * 2),
+    require(block_cuts == [[5 * orientation] * 4, [0] * 2,
+                           [scale(CURRENT_H, orientation)] * 4, [ZERO] * 2],
```

The helper `accumulate()` returns an outer list. This correction retains
every expected scalar and Hermitian entry. The recovery-cut comparison
uses the tuple returned directly by `edge_transfer()` and is unchanged.
The primary reference.py, core.py and blind_core.py remain byte-identical.
The wrapper only binds the new sources and identifies the new probe.
Documentation adds this provenance, updates the identifier and discloses
exposure. No roster, native law, control, period, winding, state, reading,
resource account or time ceiling changes.

The original primary engine completed its thirty native and sixty control
records. The original independent native run stopped at the first phase
block; its later checks were unverified. Its sixty control records did
agree with the primary. These results were known when this successor was
prepared. The independent author still did not read primary Python, but
this corrected checker is **RESULT-EXPOSED**, not a fresh blind trial.
All subsequent agreement must be earned by executing this new publicly
pinned source. A source change after its new run is not authorized.
