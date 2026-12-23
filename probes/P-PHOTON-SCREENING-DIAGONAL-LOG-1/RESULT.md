# Quantitative correlations under a strict screening margin

Status: proposed conditional theorem, non-canonical. The score and source are at L4; the states, correlations and pressure are at L6, all in the selected Z5 plaquette model. No lift between the layers is claimed. The original carrier is the hypercubic translation-averaged paired free-box state in [#715 §3](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/notes/canon/PHOTON-DEFECT-SCREENING-CRITERION.md). Its actual infrared margin remains open.

If either strict GAP alternative in §7 holds with margin γ and K=7+2⌈log₂(6144/γ)⌉, at every plaquette orientation e the absolute primary correlation sum inside the radius-N lattice cube satisfies

```
liminf (Σ |C_X(ee;z)|)/log₂N ≥ γ/(24K).
```

The corresponding square sum weighted by ||z||∞⁴ grows at least logarithmically. There exists a sequence of increasing distances with ||z||∞⁴|C_X(ee;z)| bounded below, with limsup at least γ/(1536 K ln 2). The signed correlation can vary along that sequence. The contact identity gives the same long-distance bounds for the character field. Rescaling X gives the corresponding normalized score result. The dyadic proof and a sharp positive covariance model for the logarithmic order are in [the preregistration](PREREG.md). Sharpness here concerns the stated covariance hypotheses.

If an original free-box state realizes the strictly positive alternative, its same-orientation covariance must differ by at least that absolute logarithmic amount from every hypercubic periodic cluster state satisfying the direction-order theorem of [#2262](https://github.com/mathorn1973/twist-j/pull/2262). For the separately perturbed pressure p_z(h) with source h times the translation sum of X_e(0)X_e(z), the slopes on the two sides of zero then differ for infinitely many inequivalent z, and their summed widths have the same lower bound. This is a consequence for those physical source perturbations. It supplies no affirmative value of the thermal derivative or of the GAP at the physical coupling.

Both clean independent Linux reproductions passed all preregistered tests. They checked the complete 255-momentum Hodge carrier, the 14,641-character convolution group with three scale changes, the dyadic estimates and the native 3,125-field free cube. The opposite-face pressure derivative there is exactly 1/33. No registered falsifier fired. The limited finite examples complement the analytic proof. No Canon or release change is proposed.
