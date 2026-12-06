# Relation tower: comparison of the two completed finite audits

**NON-CANONICAL / NO AUTHORITY.** Candidate **C-J-RELATION-TOWER-N**.
Owner: A. M. Thorn / Codex-Relation-Tower-20261130.
Claim: [#2173](https://github.com/mathorn1973/twist-j/issues/2173).
Placement: **NOT_APPLICABLE**, pure arithmetic and observation maps.

## Verdict and evidence boundary

**Finite result: candidate-C.** Both accepted first executions completed all
frozen parts A-E with **zero failures and zero undefined cases**. No frozen
scientific falsifier fired. The intentional nonuniqueness and information-loss
controls gave their specified negative answers.

The programs were separately authored in the same session and executed on
one Linux x86_64 lane with CPython 3.12. This is a comparison of two exact
implementations, not external independent confirmation or a two-architecture
scientific result. The proof scopes in [NORM.md](NORM.md),
[DYNAMICS.md](DYNAMICS.md), [DEADLINES.md](DEADLINES.md) and
[SIZE.md](SIZE.md) remain **candidate-T**; their all-domain statements do not
follow merely from the finite counts below.

The immutable contract is [PREREG.md](PREREG.md), published at
`c48a4efca2b040610a8b26a5134ad0e3eb850de8`. The accepted execution-source pin is
`bdcaeb841101ff5d1d6f5f8d3006885bfbb676ba`. The complete original stdout was
committed at `b3aa6470d26fd59afd9a48e79270cbf0bd325c5f`:

| Output | Bytes | SHA-256 |
|---|---:|---|
| [EXPECTED.txt](EXPECTED.txt), primary | 8910 | `2163f07e3891c2df30e8d86b750cacb15fc12593e5707eaa305069811f2a6b5e` |
| [BREAK.txt](BREAK.txt), opposition | 5023 | `5c6b9b836be5277715c7f5b0d30738ebf43bd357f9f7a01229d09c72dd4f50a1` |

This comparison read and parsed those existing outputs. It did not import,
execute or rerun either scientific program. It also compared the contract and
both source files byte for byte with the accepted source pin: all three were
unchanged. [RUN.md](RUN.md) records the execution custody, public readback,
commands, runtime, exit codes, empty stderr and before/after source integrity.

The output formats and low-level assertion counters deliberately differ.
Agreement here means agreement on mathematical inputs, images, fibres,
witnesses and frozen conditions. Where only one program prints a finer
summary, that attribution is stated explicitly.

## A. Actual norm, trace-norm and reference fibres

Both programs enumerated every input at the specified precisions: **21844**
on the lower quadratic level and **4368** on the upper level. Every one of
the following ten rows agrees between the two outputs.

In the next table, "nonzero fibre" is the number of inputs over each
nonzero norm image. The zero fibre is listed separately.

| Level | n | Inputs | Norm images | Zero fibre | Nonzero fibre | Trace-norm images | Reference images |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lower, q=2 | 1 | 4 | 2 | 1 | 3 | 3 | 4 |
| Lower, q=2 | 2 | 16 | 3 | 4 | 6 | 8 | 16 |
| Lower, q=2 | 3 | 64 | 6 | 4 | 12 | 28 | 64 |
| Lower, q=2 | 4 | 256 | 11 | 16 | 24 | 96 | 256 |
| Lower, q=2 | 5 | 1024 | 22 | 16 | 48 | 368 | 1024 |
| Lower, q=2 | 6 | 4096 | 43 | 64 | 96 | 1408 | 4096 |
| Lower, q=2 | 7 | 16384 | 86 | 64 | 192 | 5568 | 16384 |
| Upper, q=4 | 1 | 16 | 4 | 1 | 5 | 10 | 16 |
| Upper, q=4 | 2 | 256 | 13 | 16 | 20 | 112 | 256 |
| Upper, q=4 | 3 | 4096 | 52 | 16 | 80 | 1696 | 4096 |

**A1:** the actual norm images were exactly zero and all base-ring values of
even valuation below n. The zero-fibre and nonzero-fibre formulas agreed in
every ring. The relative unit kernels were therefore 3,6,12,24,48,96,192
on the lower level and 5,20,80 on the upper level. The upper absolute norm
unit kernels were **15,120,960**, matching `15*8^(n-1)`.

**A2:** actual trace-norm groups agreed with the pointwise formula involving
the valuation of the second quadratic coordinate. The following notation is
`fibre size : number of output fibres`; these complete histograms also agree
between the outputs.

| Level | n | Actual trace-norm fibre histogram |
|---|---:|---|
| Lower | 1 | `1:2, 2:1` |
| Lower | 2 | `2:8` |
| Lower | 3 | `2:24, 4:4` |
| Lower | 4 | `2:64, 4:32` |
| Lower | 5 | `2:256, 4:96, 8:16` |
| Lower | 6 | `2:1024, 4:256, 8:128` |
| Lower | 7 | `2:4096, 4:1024, 8:384, 16:64` |
| Upper | 1 | `1:4, 2:6` |
| Upper | 2 | `2:96, 4:16` |
| Upper | 3 | `2:1536, 4:64, 8:96` |

The integral identity `N(x+c*w)-N(x)=-Delta*c*(c+b)` passed on all
**27 lower triples and 729 upper triples**. These were integral checks,
not just checks after reduction modulo two.

**A3:** every reference reading had a unique input, and the displayed inverse
recovered every input at its original precision. The reference image counts
in the first table equal their full input counts.

**A4:** grouped trace-norm readings at precision M=2n-1 reduced to one
conjugate orbit at target precision n. The group counts were:

| Level | Target n | Input precision M | Checked output groups |
|---|---:|---:|---:|
| Lower | 1 | 1 | 3 |
| Lower | 2 | 3 | 28 |
| Lower | 3 | 5 | 368 |
| Lower | 4 | 7 | 5568 |
| Upper | 1 | 1 | 10 |
| Upper | 2 | 3 | 1696 |

The primary prints the per-precision counts; the opposition prints totals
**5967 lower and 1706 upper**, equal to the respective sums above. Recovery
here is of a conjugate orbit, not an oriented element. All **16 sharpness
witnesses per level** had equal exact traces and equal coarse norms but
different target orbits.

**A5:** all **135 shrinking-precision trace readings per level** retained the
specified collision between zero and the scalar `2^(n-1)`. Both outputs
report those domains and zero violations. This is the intended obstruction
to treating repeated trace-only reading as full recovery.

## B. Integral section, dynamics and nonuniqueness

Both implementations found all **16 distinct binary residues** of the
declared section. The anchors and phase/Galois equivariance conditions
passed. The primary explicitly reports **144 equivariance comparisons**;
the opposition reports no violation of its frozen B scope.

The exact norm fibres agree after translating the opposition's normalized
five-coefficient tuples to the primary four-coefficient notation. The
printed fifth coefficient is zero in each of these norm representatives.

| Exact norm | Section inputs |
|---|---:|
| 0 | 1 |
| 1 | 5 |
| phi^2 | 5 |
| phi^(-2)=2-phi | 5 |

| Frozen scope | Actual domain in each implementation | Result |
|---|---:|---|
| B1 scalar restriction, gamma=-1,0,3 | 387 scalar/gamma cases | Exact shortcut Collatz values |
| B1 integral covariance box | 243 input/gamma cases | Galois and phase covariance passed |
| B1 distinct root-pair formula | 30 pair/gamma cases | Mixed coefficient 3-gamma agreed |
| B2 exact one-level precision drop | 21870 cases | Every drop was exactly one |
| B2 complete branch permutations | 13056 input images | Every declared branch map was bijective |
| B3 ray law | 1275 time/state comparisons | Exact scalar/phase factorization |

For each gamma and each of the 16 branches, the B2 maps had **16 images
at n=1** and **256 images at n=2**. Thus all 96 declared branch/precision/
gamma maps passed. The opposition's grouped image lists match every value
in the primary's sixteen-entry branch lists.

The nonuniqueness control succeeded. The primary records that F_0(J) and
F_3(J) differ. The opposition also prints their normalized four-coordinate
parts as `(0,-2,1,-2)` and `(0,-2,-2,-2)`, respectively. This is a successful
negative control, not a uniqueness claim that survived testing.

The primary records eight delta iterates of J and state/relative-trace/norm
periods **4/2/1** for the four-state tail. The opposition prints the complete
nine-state list, including J, in its own coefficient representation. Its
successive states agree with the declared orbit. The entire four-step norm
cycle agrees with the fixed state -1; the primary prints that comparison
explicitly and both complete their B scope without violations. The
all-time blindness statement belongs to the complete cycle argument in
DYNAMICS.md, not to extrapolation from eight iterates.

## C. Local lifts and typed norm-tower identities

Both programs completed the **16 prescribed lift precisions** and all
**96 norm-three state instances**. The primary prints `input_digits=n+2`
for n=1,...,16, retaining the two input digits required for two delta steps.

The frozen conditions passed: the defining equation for omega, its
conjugation and delta relations, beta squared equal to -3, the two two-cycles
and two fixed states, all six norms equal to three, and their specified
traces. At precision n=1 the primary reports **three distinct residues**;
at every n=2,...,16 it reports **six**. This is consistent with the contract,
which requires six distinct states only for n>=2.

The separate Teichmuller lift of J agreed with `j*omega`, its residue had
order 15, and the modular identity `J*phi*omega=j*omega` passed. The
opposition's C summary records all lift/state domains with zero violations;
it does not print a separate row for each precision.

For C2 both outputs report **81 upper integral inputs** and **9 lower
integral inputs**. The two typed norm/trace/delta identities and the lower
norm-evolution identity all passed. The primary separately reports all nine
norm-evolution cases. No scalar trace, relative trace or norm is identified
with a differently typed operation in this comparison.

## D. Actual correction trajectories and exact delays

### D1. Fixed four-omission family

Both programs completed every h=0,...,4095 in
`x0=4351+65536*h`, with omitted steps `{0,8,12,14}`. The original prefix,
the selected depths, common deadline 16, suffix parities, direct state
difference, nested polynomial and congruence modulo 32 all satisfied the
contract. The two outputs give the same complete delay histogram:

| Additional delay L | Inputs |
|---:|---:|
| 3 | 2048 |
| 4 | 1024 |
| 5 | 512 |
| 6 | 256 |
| 7 | 128 |
| 8 | 64 |
| 9 | 32 |
| 10 | 16 |
| 11 | 8 |
| 12 | 4 |
| 13 | 2 |
| 16 | 2 |

The counts sum to **4096**; no other delay occurred in this frozen family.
The directly observed first different parity was at time `16+L` in every
case. This distribution is an actual finite output, not a fitted law.

The **primary** additionally reports that all **4096 modified trajectories
entered negative states**. The opposition does not separately print a
negative-state count. Its agreement on the deadlines must not be described
as an independently printed count of those negative states. The original
trajectories remained the ordinary positive Collatz trajectories.

### D2. Coefficient conditions and complete finite permutations

The exact symbolic expansion had degree **16**. Every nonconstant
coefficient was divisible by four. Both
`G_r(H)=P(2H+r)/8`, r=0,1, were integral, with odd linear coefficient and
even coefficients in every higher degree.

For **each** r, the actual image counts for k=1,...,12 were

`2,4,8,16,32,64,128,256,512,1024,2048,4096`.

Each equals its complete input count. The 24 finite maps therefore cover
**16380 inputs** without a collision, matching the opposition's total.
The coefficient conditions supply a finite audit of the separately written
all-precision isometry argument; the finite permutations alone do not
establish that argument.

### D3. Prescribed delays through 64

Both programs constructed all **124 witnesses**, one for each ordered pair
`(L,r)` with L=3,...,64 and r=0,1. Deterministic bit lifting selected the
least nonnegative H, and direct trajectory comparison gave the first
different parity at `16+L`.

Both print the same witness digest:

```text
94683f4621f90d9c8ca94fafd6eeceba2ba31fe3debfd2f2f56678b7aab2350d
```

The digest encoding is ASCII decimal `L,r,h,x0` followed by a newline,
without spaces or a header, ordered by outer L=3,...,64 and inner r=0,1.
The complete ordered lists of **124 input bit lengths** in the two stdout
files were also compared directly and are identical. Their minimum is
**13 bits**, their maximum **79 bits**. The primary separately preserves
the corresponding parameter bit lengths. No witness or scientific
trajectory was recomputed for this output comparison.

### D4. Every suffix-parity word in the frozen scope

Both programs report the same per-length domains:

| Omissions N | Suffix words | Actual positive input instances | Words with zero coarse residue and two coefficient isometries |
|---:|---:|---:|---:|
| 1 | 2 | 16 | 0 |
| 2 | 4 | 32 | 0 |
| 3 | 8 | 64 | 0 |
| 4 | 16 | 128 | 6 |
| 5 | 32 | 256 | 0 |
| 6 | 64 | 512 | 12 |
| Total | 126 | 1008 | 18 |

For these **126 words and 1008 direct instances**, the actual Collatz
prefixes, selected depths, common deadlines and suffix parities matched the
constructed words. The direct modified difference, normalized recurrence
and coefficient polynomial agreed. Every final difference was positive,
the congruence `q_d=N0+3*N1 mod8` held, and direct parity comparison gave
the first difference at `d+v_2(q_d)`.

The coefficient conditions were checked for every word: nonconstant
coefficients divisible by four, and derivative valuation two at parameters
zero and one. The **18** words whose coarse residue vanishes gave **36**
integral even/odd branch polynomials satisfying the coefficient isometry
criterion. Both outputs agree on the per-length isometry-word counts above.

The primary also prints these actual per-length delay histograms. The
opposition does not separately print the D4 histograms; it records the same
per-length domains and zero D violations.

| N | Primary's observed additional delay : number of instances |
|---:|---|
| 1 | `0:16` |
| 2 | `1:16, 2:16` |
| 3 | `0:64` |
| 4 | `1:64, 2:16, 3:24, 4:12, 5:5, 6:2, 7:4, 8:1` |
| 5 | `0:256` |
| 6 | `1:256, 2:160, 3:48, 4:24, 5:15, 6:5, 8:1, 9:1, 10:1, 11:1` |

All odd-N cases had zero additional delay; all N=2 cases had one or two.
Every nonzero coarse residue determined its exact valuation. The finite
instances do not exhaust all positive Collatz trajectories, nor do they
prove an all-input descent bound. The unbounded-delay statement rests on
DEADLINES.md's all-precision proof.

## E. Ordinary size and joint finite residues

**E1:** both outputs record **256 initial positive inputs** and **4480
observed states**, including the endpoints, for N=1,...,32 and r=1,...,8.
The actual paths agreed with
`x_t=2^(N-t)*3^t*5^r-1`, were strictly increasing through the first N odd
steps, and had the declared exact two-adic and five-adic valuations. The
minimal-entry-cost statement is the divisibility argument in SIZE.md;
there was no exhaustive search of smaller inputs.

**E2:** all **62 binary words** and **868 distinct word/residue instances**
passed the actual prefix, both congruences, least-positive interval and
endpoint affine identity checks. The outputs group these instances in two
different ways:

| Word length N | Words | Primary's CRT instances |
|---:|---:|---:|
| 1 | 2 | 28 |
| 2 | 4 | 56 |
| 3 | 8 | 112 |
| 4 | 16 | 224 |
| 5 | 32 | 448 |

| Five-adic precision r | Distinct allowed residues per word | Opposition's CRT instances |
|---:|---:|---:|
| 1 | 4 | 248 |
| 2 | 5 | 310 |
| 3 | 5 | 310 |

At r=1, the prescribed entries 4 and `5^r-1` coincide and are counted once.
The two partitions both cover exactly the frozen 868 instances. Every
reported E condition passed; no conclusion about infinite positive descent
is inferred.

## Final disposition

| Program | Completed frozen parts | Failures | Undefined cases | Final verdict |
|---|---|---:|---:|---|
| Primary `verify.py` | A,B,C,D,E | 0 | 0 | PASS |
| Opposition `break.py` | A,B,C,D,E | 0 | 0 | PASS |

The evidence supports the finite claims at **candidate-C** on the actual
single architecture. The accompanying proofs retain their declared
**candidate-T** scopes. Neither agreement nor repository CI promotes these
notes into Canon. Same-session separate authorship is not an external
independence claim.

No threshold, domain, accepted program or contract was changed after the public
execution pin. The result includes successful obstructions to uniqueness and
to complete recovery by a norm or shrinking trace history. It establishes no
native H3 implementation, physical memory, TIL type-order theorem, new
mathematical priority, uniqueness of F_gamma, or global positive Collatz
convergence. The original user's earlier 176918-case and 867-case reports
were not silently imported or described as reproduced by these different
frozen domains.
