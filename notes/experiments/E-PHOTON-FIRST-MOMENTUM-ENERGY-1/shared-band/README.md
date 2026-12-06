# Do the two interpolators see any of the same low-energy transitions?

NON-CANONICAL retrospective cross-check using the held-out split of the qualified four-cube physical experiment. Write S for the native sine, V for the two-operator combination chosen on two training starts. The two remaining starts supply the covariance matrices at lags 1,2,3. Repeat with the halves exchanged. Use the transfer-difference spectral weight D₁ throughout. Write h₀=H(0), h_c=H(e) in the notation of CUBES.md.

For either operator, the D₁-weight above e is at most its total D₁-weight and at most (h₀D₁−D₂)/(h₀−h_c). By Cauchy–Schwarz, the magnitude of the high-energy part of the cross term is no larger than the square root of the product of those two high-energy auto bounds. Subtract this from the magnitude of the observed cross term to lower-bound the magnitude of the low-energy cross term. Apply adverse three-SE displacements separately to the cross and auto inputs before subtraction, then divide by the corresponding adverse upper square root of the product of total D₁ strengths. Signs of trial vectors can be chosen arbitrarily. No thermal zero line or zero-transfer contact survives in D₁. A positive answer establishes common contributions somewhere in the strictly positive window. It does not resolve individual poles or isolate the vacuum.

The table includes both splits at all four times and both cutoffs; NA means a split could not train a stable vector. Values called raw_D1cross and stressed_D1cross are lower bounds after the high-energy subtraction. From the parent experiment directory reproduce with:

    python3 shared-band/shared_band.py . orbit-blocks 4,16 4,32 4,64 4,128
