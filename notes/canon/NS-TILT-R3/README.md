# NS-TILT · one test, two possible start dates

**NON-CANONICAL · owner decision R3 pending.** Public Canon v121,
[`fa807cea`](https://github.com/mathorn1973/twist-j/tree/fa807cea2a5ebf4053099dbc54c0878595465a00),
still records `NS-TILT [H]` and the CMB-S4 condition. On 9 July 2025
[DOE and NSF ended support](https://cmb-s4.org/). The shutdown supplies
no measurement. Neither option below has been adopted or run as a formal gate.

| Decision | Single deciding observation | Consequence if adopted |
|---|---|---|
| **A · prospective** | Corrected CMB-SPA with the first DESI DR3 five-year BAO publication, through 31 December 2028 UTC | One opportunity. Close A unresolved if that release cannot supply the test or misses the deadline. |
| **B · retrospective** | Corrected CMB-SPA with DESI DR2 BAO, Table VI below | The lower bound already exceeds the bar. Record F for this conditional reading in a separate reviewed fold. |

**Recommendation.** Use A to make a prospective commitment with a fixed end.
The DR3 data overlap DR2. The required joint summary might never appear.
B is decidable now, but both the combination and the threshold were chosen
after the result was known. Neither option tests an entire primordial cosmology.

## Common contract to insert in section 13

Use base flat six-parameter LambdaCDM, a power-law primordial scalar spectrum
(no running or free tensor ratio), with the published transfer, foreground,
calibration, likelihood cuts and nuisance priors of
[Camphuis et al., arXiv:2506.20707v2](https://arxiv.org/pdf/2506.20707v2),
including the optical-depth prior with mean 0.051 and width 0.006.
Take the constant slope at `k = 0.05 Mpc^-1` (pivot independent here).
Use only their [Table III](https://arxiv.org/pdf/2506.20707v2#page=37)
CMB-SPA definition, combining SPT-3G D1, Planck
and ACT DR6 primary spectra and lensing. Freeze the corrected CMB likelihood
([1 April 2026 correction](https://lambda.gsfc.nasa.gov/product/spt/spt3g_d1_bandp_liklyhood_info.html)).
The decision column must add the named release's complete baseline DESI BAO
combination, with its published covariance, once. No B modes, supernovae,
full-shape extension, substituted optical-depth prior, alternate release or
choice of the largest deviation. The matching CMB-only column is a control.
Never pool these overlapping estimates or let the control override the test.

Use `n_* = 1 - 5/A` for `A = 1/alpha` from `ALPHA-FORM [D]` and the
[`ALPHA-VALUE-DIGITS [C]` enclosure, PASS 06](../../../reproduce/alpha-value/EXPECTED.txt).
Its rounded reciprocal is `137.035999190`. Use the closed numerical enclosure
`137.0359991895 <= A <= 137.0359991905`, without a fitted coefficient,
experimental alpha, theory-error budget or extra correction. Monotonicity gives

```text
264071998379/274071998379 <= n_* <= 264071998381/274071998381.
n_* at rounded A = 13203599919/13703599919 = 0.963513237181804... .
```

For the printed marginalized mean `m` and symmetric 68% halfwidth `s > 0`
of `n_s` in that column, use the printed decimals as rationals. Define
`z = (m - n_*)/s`. Fire when `min |z| >= 322/125 = 2.576` over the enclosure,
including equality on either side. Equivalently, for enclosure endpoints
`L, U`, fire for `m <= L - (322/125)s` or `m >= U + (322/125)s`. A fired
test sends this H reading to F in a reviewed disposition.
If `max |z| < 322/125` the test does
not fire and H gains no promotion. Otherwise STOP. A missing, ambiguous,
asymmetric, withdrawn or incorrectly transcribed input, a model mismatch
or an unidentifiable column is also STOP. No fallback or retest on a more
convenient column. The bar is proposed by analogy with the
[separate constant-w witness](../../../probes/P-DE-W-ARMING-2/RESULT.md).
It is a rule on quoted summaries. It supplies no tail probability, likelihood
refit, full-model rejection or derivation of the measurement from J.

## Alternative replacement text for the registry falsifier

Choose **one** together with the common contract. Preserve the algebraic form.

### A · prospective only

> Under the section 13 base LambdaCDM contract, test only the first official
> DESI DR3 (five-year) BAO cosmological-parameters publication, version 1
> with its simultaneous baseline tables. It must first appear strictly after
> public freeze and before 2029-01-01T00:00:00Z. Use the unique full CMB-SPA
> (Camphuis v2) + DESI DR3 BAO column for n_s. Fire iff
> min |(m - (1 - 5 alpha))/s| >= 322/125. CMB-only and DR2 are diagnostics.
> Close A unresolved at the first ineligible release or at expiry without
> a release. No extension, replacement column or automatic switch to B.

**Why this cutoff.** [Berkeley Lab](https://newscenter.lbl.gov/2026/08/10/scientists-release-biggest-2d-map-of-the-universe/)
expected the first five-year results in 2027. The proposed window allows
one further calendar year. That forecast does not specify this particular
column. As of 22 December 2026 the [DESI publication index](https://data.desi.lbl.gov/doc/papers/)
listed no qualifying result. Recheck at adoption.

1. **At adoption**, record the public freeze commit and UTC time before
   access to the result. Identify the first release by the collaboration's
   publication record, independently of its columns. Never skip a first
   paper to pick a later match. STOP on prior exposure, a tie with the freeze,
   or uncertainty about order. Use the first public availability of the
   official paper, even if the index lists it later.
2. **At first publication**, pin the v1 paper, simultaneous files, UTC
   publication evidence and digests. Select the table and column by the
   contract before scoring. Evaluate once if exactly one qualifies. A missing
   or ambiguous column, model mismatch or numerical STOP closes A unresolved
   immediately. A later revision, new analysis or DR2 data dump cannot rescue it.
3. **At the cutoff**, if no first publication occurred in the window, record
   expiry and close A unresolved. Publication time governs even if the audit
   runs later. Archive the release search or the failed eligibility check.
   Expiry or STOP supplies no evidence for H or F. Retire this test and
   return the unresolved H to the owner for a reviewed disposition before
   another test. Only a fresh prospective contract on unexposed data could
   reopen prospective testing. No clock restarts on this release.

### B · include the exposed combination now

> Fired retrospectively under the section 13 base LambdaCDM contract on
> Camphuis et al., arXiv:2506.20707v2, Table VI, CMB-SPA + DESI DR2 BAO,
> n_s = 0.9726 +/- 0.0028. The minimum absolute distance over the alpha
> enclosure is 12452136221803/3837007977334 > 322/125. Table I is control only.
> This disposes only of the literal conditional scalar-tilt reading.

**Why the choice matters.** Adding BAO raises the reported mean by 0.0047
and narrows the quoted halfwidth from 0.0033 to 0.0028. The authors discuss
[CMB and BAO consistency in section VII C, Fig. 25](https://arxiv.org/pdf/2506.20707v2#page=46).
Their discrepancy concerns the joint matter-density and distance-scale
constraints. Correlations in LambdaCDM can shift the inferred tilt when the
data are combined. The two tilt estimates share CMB data. Their difference
is neither an independent detection nor a direct measurement of a shift in
the primordial spectrum. This caveat does not veto a result after the fact.

For B use this sentence only in an owner-approved H-to-F disposition. Remove
`NS-TILT` from the live scheduler and regenerate the frontier. Reconcile the
`NS-TILT live` references in `COSMOLOGY-REGISTER`, its dependency rationale,
section 13 and the status guards. Retain the dictionary at D. For A update
only the test references and retain the live entry. Under either option keep
the original CMB-S4 history and the independent constant-w result distinct.

## Exposure and reproducibility

| Fixed source and role | Published mean ± halfwidth | Signed z at rounded A | Outward sensitivity bounds on absolute z |
|---|---:|---:|---:|
| [Table I, CMB-SPA](https://arxiv.org/pdf/2506.20707v2#page=7), control | 0.9679 ± 0.0033 | 1.32932 | [1.29455, 1.36516] |
| [Table VI, CMB-SPA + DESI DR2](https://arxiv.org/pdf/2506.20707v2#page=47), B only | 0.9726 ± 0.0028 | 3.24527 | [3.17079, 3.32246] |
| [SPA + BK18, Eq. 1](https://arxiv.org/pdf/2512.10613v2#page=2), historical | 0.9682 ± 0.0032 | 1.46461 | [1.42669, 1.50374] |
| [SPA + BK18 + DESI DR2, Eq. 2](https://arxiv.org/pdf/2512.10613v2#page=4), historical | 0.9728 ± 0.0029 | 3.20233 | [3.13110, 3.27606] |

The last two rows come from the unchanged
[6 October audit](https://github.com/mathorn1973/twist-j/tree/758408bf6da6da0fe503616176e1edbaf6060d52/notes/C-NS-TILT-EMPIRICAL-AUDIT-N)
([#1401](https://github.com/mathorn1973/twist-j/pull/1401)).
They use **LambdaCDM+r**. They do not supply the base-model test.
The upper and lower bounds widen each printed mean and halfwidth by 0.00005
independently to check nearest rounding. The decision uses the printed pair.
Even the wider intervals lie on opposite sides of the same bar.

Run `python3 -B notes/canon/NS-TILT-R3/verify.py` from the repository root.
It checks the six numerical records in
[EXTERNAL_SOURCES.tsv](../../../data/EXTERNAL_SOURCES.tsv), including the
two historical context rows from Planck and P-ACT. For each it prints the
exact signed fraction at rounded A, the absolute bounds using the alpha
enclosure, and the wider bounds. Synthetic cases check the publication
window separately. They do not select a real release or evaluate A.
These checks carry no formal status.
