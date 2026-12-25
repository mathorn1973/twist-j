# Capture-time reader input: analytical review and exact continuations

**Status: NON-CANONICAL, L1, analytical working note.**

This note reads the attached `C-READER-CAPTURE-TIME-LAW-1` package as an
incubation input. It does not promote that package, replace its falsified
predictions, or claim a new verifier execution. No attached verifier or
breaker was executed or imported in this review. The new arguments below
are direct mathematical derivations, not results of a computational gate.

The public authority is `mathorn1973/twist-j`, main
`892a0b11089d34e241e1eb76d2c03247022d18e6`, Public Canon v105. The root
session verified that authority. The attached v176 and v184 documents are
the July internal series, not public successors of v105. The July strategic
memo explicitly calls itself NON-CANONICAL; its historical cutover state and
stronger aspirations about decoder uniqueness do not override current
public POLICY.

## 1. Input custody and disposition

The following hashes were independently recomputed as file-custody checks;
they match the attached run record and frozen hash manifest:

| File | SHA-256 |
| --- | --- |
| PREREG-C-READER-CAPTURE-TIME-LAW-1.md | `010a5aa2f0f7ac893844b07971364179831055a53ace107bf48579dadda40004` |
| verify_c_reader_capture_time_law_1.py | `9b1a309c13aef20d175a17bca645055afbfaf03b1a3f966005a5e4190a7f38e3` |
| verify_c_reader_capture_time_law_1.stdout | `dc3d33e56ed7c02510e2d9f2a976f782b3575e914920d2dd6a4c74f3d43400c1` |
| break_c_reader_capture_time_law_1.py | `0d75a4058b849c0715c5d01c83ca665f940c0663eb7eca168b1bcf019448e610` |
| break_c_reader_capture_time_law_1.stdout | `d9ea77dd9c47b9240bb350a4b1a1d5cd3f68ee64af216aea714c249e9a1dcac0` |

The supplied record reports **21 PASS, 2 FALSIFIED, exit 1**, on one x86_64
architecture. N4 predicted changing native weight histograms; K2 predicted
four distinct new sites per occupied piston. Both predictions failed and
are explicitly retained. The breaker is result-exposed and a separate code
path, not a blinded public acceptance.

There is a formal contract issue: the frozen preregistration says that any
nonzero exit is **STOP, not a result**, while the verifier deliberately
returns 1 when any prediction is false and the supplied run did so. The
diagnostic and its exact counterevidence remain useful, but this run does
not satisfy its own completed-run condition or the public exit-zero gate.
Matching hashes in a ZIP also do not establish a reachable public commit
that existed before execution. An aarch64 replay producing the same bytes
would reproduce the diagnostic; by itself it would not cure either issue.
The original files and thresholds should remain untouched. A future formal
gate must dispose of this input honestly and use a fresh identifier and
public pin for its corrected contract.

## 2. What the public reader actually accepts

The public `QDD-CONDITIONAL-INCIDENCE-AND-SYMBOLIC-RECORD` theorem captures
and retains a four-coordinate balanced source before tick one. In
`canon/CANON.md`, section 2, row 6, its domain is

\[
v\in\{-2,-1,0,1,2\}^4,\qquad
s=\sum_i v_i,\quad Q=\sum_i v_i^2,
\]

and its supported LOW ratio is

\[
w(v)=\frac{s^2}{4(5Q-s^2)}.
\]

For zero source, the support tag is ZERO_SUPPORT; it is not a numerical
LOW weight. Cauchy-Schwarz gives `s^2 <= 4Q`, so the supported denominator
is positive and `0 <= w <= 1`.

The capture-time input evaluates this same formula on two **different
declared updates**. It does not establish that those updates are conjugate
coordinate charts of one dynamics. The amplitude update acts on `F5^4`;
the native update acts on `F5^6` with the counter/driver. Capturing at a
later tick is an extra operation to be specified, not a consequence of the
original before-tick-one capture assumption.

## 3. Exact amplitude law at every time

Let

\[
R=\mathbb F_5[j]/(1+j+j^2+j^3+j^4),\qquad J=1+j^2.
\]

Multiplication by J is the stated matrix `M_J`. In characteristic five,

\[
J^{5^m}=1+j^{2\cdot5^m}=2\quad(m\ge1),
\]

because `j^5=1`. Therefore

\[
M_J^{5^m}=2I\ (m\ge1),\qquad M_J^{10}=-I,\qquad M_J^{20}=I.
\]

This proves the all-m statement directly; no extension from a finite
`m=1,...,4` census is needed. The order is exactly twenty: its order divides
twenty; `M_J^5=2I` excludes orders 1, 2, 5 and 10, and order 4 would imply
`M_J=M_J^5=2I`, contrary to its action on the first basis vector.

For the balanced lift `ell=(0,1,2,-2,-1)`,
`ell(-p)=-ell(p)` coordinatewise and `w(-v)=w(v)`. Hence for every source
and every `n>=0`,

\[
w_A(n+10;p)=w_A(n;p),\qquad
w_A(5^m;p)=w(\ell(2p))\quad(m\ge1).
\]

Invertibility also proves that ZERO_SUPPORT occurs exactly for `p=0` at
every time. Twenty is the common source-return period, not necessarily the
minimal period of each source; ten is a common reader period, not
necessarily the minimal reader period of each source.

The common reader period ten is sharp. For balanced source
`v=(2,2,-1,-1)` (residue `p=(2,2,4,4)`), direct exact substitution gives

\[
w_A(0)=1/46,\quad w_A(1)=1/16,\quad
w_A(2)=9/224,\quad w_A(5)=9/14.
\]

Thus this sequence has none of the proper divisor periods 1, 2 or 5.
Its minimal period is ten. This is an explicit analytical witness, not a
new count of the 624 supported sources.

### The weight alone is not a closed state

Consider the balanced sources

\[
v=(2,2,-1,-1),\qquad u=(2,-2,1,1).
\]

Both have `s=2,Q=10`, and hence `w(v)=w(u)=1/46`. Balanced reduction after
doubling gives

\[
\ell(2v)=(-1,-1,-2,-2),\qquad
\ell(2u)=(-1,1,2,2),
\]

so

\[
w(\ell(2v))=9/14,\qquad w(\ell(2u))=2/17.
\]

Consequently no function of the current weight alone supplies the weight
five amplitude ticks later on the whole preparation class. The source or a
sufficient refined record must remain available. This is not a failure of
ordinary scale invariance `w(2v)=w(v)`: balanced modular wrapping is not
ordinary integer scaling.

## 4. Native all-time uniform-piston theorem

The result's statement that the native chart has “no per-source law at
all” is too broad. The full native state and counter have an exact
deterministic law. The recorded N1/N2 tests exclude the specified
source-only, ready-independent scalar law at the three tested times. They
do not exclude other source/ready-dependent or time-dependent laws.

There is, however, a complete analytical replacement for the finite N4
histogram observation. The supplied explanation that every generator acts
affinely and bijectively on pistons at a fixed ready is insufficient by
itself: the selector depends on the current source. The following argument
accounts for that dependence explicitly.

Let

\[
H_z=\{(p_0,p_1,p_2,p_3,q,r)\in\mathbb F_5^6:
\textstyle\sum_i p_i+q+r=z\}.
\]

Every H_z has `5^5` points. Each of the five native affine generators is a
bijection of the full six-coordinate carrier and restricts to a bijection

\[
g:H_z\longrightarrow H_{f_g(z)},
\]

where

| Generator | f_g(z) |
| --- | --- |
| a | z |
| b | -z |
| c | 2-z |
| d | 2-z |
| e | 3-z |

These trace laws are already public in
`U-NATIVE-APPARATUS-HISTORY-FACTOR`, section 2, row 5. For a fixed driver
bit b the selected index `(z+2b) mod 5` is constant on H_z. Therefore the
selected step takes the uniform law on each H_z to the uniform law on one
new trace sheet. Inductively, every exogenously fixed finite or infinite
binary driver word preserves the class of mixtures of uniform trace-sheet
laws, even though different sheets can merge and the selected map is not a
bijection of the whole carrier.

Every uniform H_z has the same uniform piston marginal: for any prescribed
`p in F5^4`, exactly five receiver pairs solve
`q+r=z-sum(p)`. Its piston marginal is therefore `1/625` at every p.
Every mixture of such sheet laws has that same marginal.

**Conclusion.** Starting with the uniform full initial ensemble, at every
native tick and for every exogenous driver word/onset, each four-piston
value occurs exactly 25 times among the 15625 initial heads. Consequently
the histogram of **any** piston-only function, including the tagged
balanced QDD weight, is identical at every tick.

This is stronger than the finite observation, but it does not rescue the
opposite N4 prediction in the original frozen package. It is a separate
analytical consequence. It concerns an explicitly chosen uniform initial
ensemble; it neither supplies that ensemble physically nor proves temporal
independence or an occurrence law for a single native run.

The amplitude update also preserves a uniform piston ensemble, since M_J
is a permutation of `F5^4`. Ensemble stationarity is therefore not an
exclusive distinction of the native update.

## 5. Exact kernel support at one step and all powers

Use the zero-based columns frozen in the attached code:

\[
b_0=(1,0,1,0),\ b_1=(0,1,0,1),\
b_2=(-1,-1,0,-1),\ b_3=(1,0,0,1).
\]

They form M_J, whose integer determinant is one. The operator K on the
`Z^4` group algebra is multiplication by `sum_i X^(b_i)`.

### One-step boundary

Among the sixteen points `e_i+b_j`, precisely two pairs coincide:

\[
e_0+b_1=e_1+b_3=(1,1,0,1),\qquad
e_2+b_3=e_3+b_0=(1,0,1,1).
\]

The other twelve points are all distinct. Each piston contributes three
unique sites and one member of a shared pair. Thus for any balanced source
v, with `k=# {i:v_i != 0}`,

\[
\left|\operatorname{supp}K\sum_i v_i\delta_{e_i}\right|
=3k+1_{v_0+v_1\ne0}+1_{v_2+v_3\ne0}.
\]

The formula holds over both Z and F5 for this first step: the sums lie
between -4 and 4, so reduction modulo five introduces no additional zero.
It proves the maximum fourteen and a lower bound six whenever at least
two pistons are occupied. The corrected reader-carrier obstruction is
therefore rigorous, without a census. Under these zero-based columns, the
sample collision written in RESULT (`b_3+e_0=b_2+e_3`) is not correct; the
two equalities above are the actual collisions.

The whole reported site-count table also follows by elementary counting.
One two-piston block contributes site count `0,4,6,7` with multiplicities
`1,8,4,12`: respectively zero, exactly one nonzero coordinate, two opposite
nonzero coordinates, or two nonopposite nonzero coordinates. Convolving
these two four-term lists and discarding the all-zero source gives

| Sites | 4 | 6 | 7 | 8 | 10 | 11 | 12 | 13 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sources | 16 | 8 | 24 | 64 | 64 | 192 | 16 | 96 | 144 |

This derivation does not alter the original false assertion `4k`.

### Every power

Since the four b_i are linearly independent, different nonnegative
quadruples `(k_0,...,k_3)` produce different exponent vectors
`sum_i k_i b_i`. Over Z every multinomial coefficient is positive. Hence

\[
|\operatorname{supp}K^t\delta_0|=\binom{t+3}{3}\qquad(t\ge0).
\]

Over F5, write `t=sum_j d_j 5^j` with digits `0<=d_j<=4`. Frobenius gives

\[
K^t=\prod_j\left(\sum_i X^{5^j b_i}\right)^{d_j}.
\]

Every multinomial coefficient within a digit factor is nonzero modulo
five. Allocating a digit d_j among the four directions has
`binom(d_j+3,3)` choices. The resulting coordinate digits are at most four,
so their base-five representation is unique; independence of the b_i
then prevents collisions between choices. Therefore

\[
|\operatorname{supp}_{\mathbb F_5}K^t\delta_0|
=\prod_j\binom{d_j+3}{3}.
\]

In particular every power `t=5^m` has exactly four sites over F5. This
proves and extends the fixed K1 counts. The argument is wholly algebraic.

## 6. No automatic bridge to the current spatial/capture models

Three interfaces must remain distinct:

1. The attached K acts on `Z^4`, using four linearly independent M_J
   columns. Its characteristic-zero support count is cubic in t.
2. PR #1739 defines `B=4 Adj` on the two-dimensional configuration lattice
   `Z_R x Z_r`, with opposite axial directions. Its lattice directions
   satisfy relations absent from K. Agreement of four-point Frobenius
   profiles does not identify the operators, carriers or readers.
3. v105 `HOMOGENEOUS-CAPTURE-CURRENT-RECORD` uses a Hilbert occupation
   carrier containing an object pair, token/pulse, 26 receiver labels and
   arbitrary old-memory/reference correlations. Its joint outgoing effect
   includes the relative bound-branch factor, positive pulse-velocity band,
   spectral window and receiver `d_1`; it accepts every old-memory output
   label. Reading `d_1` alone is explicitly not a binding herald.

The four-coordinate weight from #866 supplies neither a reader for a
general finite-support field nor a substitute for this joint effect. A
global sum or a new choice of four sites would be a newly declared
dictionary. It must specify carrier, context, normalization, ZERO_SUPPORT,
equality, and relation to the complete current and memory data.

Likewise, in #1739 the reduction of raw coefficients to native labels and
the balanced lift of a four-coordinate source have different purposes.
Both residue places collapse the primitive fifth-root phase to one. A
native label or a weight reconstructed only from it cannot silently be
treated as the complete coherent amplitude/reference state.

The most useful next capture-cycle work should therefore use the **whole
v105 source and joint event** and prove finite preparation, controlled
finite-time detection and retention with explicit resource assumptions.
The input's exact clock and uniform-ensemble results can delimit possible
reader reductions. They do not by themselves supply those missing physical
operations or close any existing O owner.

## Primary public source locations

- `canon/CANON.md`, section 2: U-NATIVE-CHART-AND-QDD-READBACK,
  U-NATIVE-APPARATUS-HISTORY-FACTOR,
  QDD-CONDITIONAL-INCIDENCE-AND-SYMBOLIC-RECORD. At pinned main, relevant
  starts are lines 1037, 1323 and 1396 respectively.
- `probes/P-U-PREPARATION-EVENT-RECORD-1/PREREG.md`, fields I and II:
  complete native generators and the conditional retained-source reader.
- `canon/CANON.md`, HOMOGENEOUS-CAPTURE-CURRENT-RECORD, lines 27411 onward;
  joint event H5 around 27853 and remaining interpretation boundary around
  28177.
- PR #1739, head `5ce14091995dfdc0e57fe7b256b72aed6f16ac3e`,
  `notes/canon/C-SOURCE-PHASE-NATIVE-1/PROPOSAL.md`, local factor and
  native-Frobenius sections. This is a reviewed NON-CANONICAL proposal,
  not an activated Canon addition.
