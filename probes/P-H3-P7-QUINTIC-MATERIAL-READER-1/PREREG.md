# Fixed-p=7 quintic material reader

**NON-CANONICAL, L1. Known-result reproduction.** Exploratory work had already identified the receiver, the five contact codes and the beta=8 collision. This public pin fixes the device, every preparation, the causal interventions and the acceptance thresholds before the first formal execution. The test consists of a deterministic local run and byte-identical reproduction on the repository's x86_64 and aarch64 jobs. [Public reservation #2149](https://github.com/mathorn1973/twist-j/issues/2149)

## Equation and carrier

Use the ordered integral basis (1, j, j², j³) with 1+j+j²+j³+j⁴=0. Put ρ=j² and φ=−j²−j³. At full tick 0 set the two material slots r0(0,0), r0(0,1) to (φ−βρⁿ, φ+βρⁿ), in both orders. Take n=0,1,2,3,4 and β=1, 1+7j, 1+7j⁻¹, giving 30 distinct literal fields. The p=7 external mark is the unique jᵉ equal to the 480th power of the source product modulo 7. The verifier scores this mark from the two literal source words. Each H3 step receives only the field and its matching.

The 8 by 6 torus has 192 slots. Index each slot by 4(6x+y)+r with rails r0, r2, CLK, CORR in that order. Fill all slots with zero, apply the 94 nonzero entries [x,y,r,word] in `receiver.json`, then install the two source words. Every preparation starts with the even matching and uses native C transport followed by native B collision at every tick. The matching alternates. This prescription gives every coefficient of every initial field.

| Frozen object | SHA-256 |
|---|---|
| Accepted verifier, `verify.py` | `3e72d9e8a8b832b16cad3d1b2c2d4d137d858911a13fd91b8fd35fcb1379606c` |
| Common receiver, `receiver.json` | `72787e2013eb067a0079d6179917159fa358d00dbb50f10674de68bee254ed50` |
| Shared H3 code, `reproduce/h3-referenced-record/verify.py` | `4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd` |
| All 30 full initial fields in lexicographic order | `adf8745041f7758190d3fcce0e3a5dbbc71d273c829a914e26c623fc9edc4c0b` |

The ensemble digest uses ASCII JSON arrays of signed integers, no whitespace or final newline. The scientific base is Canon v117, public main `6f2e112aafc4f3aca4222bb4bf3dced1d79fe2ed`, Canon content commit `d65e32c4b8e9a14496d3b7aba46fc384f51f81dc`. [Shared H3 implementation at the base](https://github.com/mathorn1973/twist-j/blob/6f2e112aafc4f3aca4222bb4bf3dced1d79fe2ed/reproduce/h3-referenced-record/verify.py)

## Material write and prescribed action

For each n let k be the unique integer in 1..5 with n+k divisible by five. In source column 0 the first B1 must occur at 2k in row 2 or 5 for β=1, and at 2k−1 in row 0 or 1 for the two lifted stocks. The fixed trigger at (7,3) must take B1 at 2k+4. One tick later a common literal quartet must take B1 in the separate receiving cell (6,3), the sole B event in column 6 through full15. The constants TRIGGER and CAPTURE in the verifier prescribe both pre-contact quartets. At every full cut t from capture c through 16, the two material pairs in (6,3) and (6,4) must equal ±[16+8ρ(1+sρ^(⌊t/2⌋−⌊c/2⌋))], with s=+1 and −1 respectively.

Read the material pair (w,−w) at (6,3) after full tick 16. Read the four subsequent native B tags at (tick,x,y) = (17,6,2), (18,6,1), (19,6,0), (20,6,5), in order. The digits 0, 1 and 2 stand for quiet, B1 and B2. All five literal records and all five codes must be distinct.

| n | External exponent e | w | Four tags |
|---:|---:|---|---|
| 0 | 0 | (8,−8,0,−8) | 0200 |
| 1 | 4 | (16,8,8,0) | 0000 |
| 2 | 2 | (16,0,8,8) | 2000 |
| 3 | 3 | (24,0,8,0) | 0010 |
| 4 | 1 | (16,0,16,0) | 0001 |

| Tick | Fixed incoming CLK | Fixed incoming CORR |
|---:|---|---|
| 17 | (1,1,0,0) | (−15,1,8,−8) |
| 18 | (1,0,0,0) | (−9,20,20,−8) |
| 19 | (1,1,0,0) | (−35,−5,−36,−4) |
| 20 | (0,0,1,0) | (−32,−8,−43,−8) |

## Systematics and interventions

Compare complete accounts within each source-budget block. At every C and B cut check both linear sums, the full Hermitian sum, its scalar price Q and all eight material column sums. The full receiver, including the five compensation pairs, costs Q=82523. Source prices 10 and 192 give totals 82533 and 82715 respectively. For the base n=1 and n=4 runs the corresponding input slots must have identical exact Hermitian and absolute norms. Include both source orders and compare each lift's ordered residues with the base. Run every natural trajectory for 20 ticks and reverse every step, including its matching, all 192 words and the reversed event tags.

At full16 take each ordered host/donor pair within its own complete-account block. Copy the donor's two literal material words into the host register. Find the matching physical material pair among the five pairs at (2,0)..(2,4) and put the displaced host pair there. Require the complete original host ledger and every radiation word to survive the funded intervention. All ten compensation slots must lie outside the 106-slot union of the four action ports' backward input cones. Run the same four remaining native ticks for the funded case, a register-only control and a compensation-only control, reversing each trajectory. Compare all four literal pre- and post-B quartets and the tag at every port. The funded and register-only outcomes must follow the donor and the compensation-only outcome must follow the host.

The binary subset n=1,4 comprises 4 primary and 80 order/lift-resolved swaps. The five-class experiment comprises 25 primary and 500 order/lift-resolved swaps, 10² at source Q=10 and 20² at Q=192. Each total includes its diagonal. The subset counts overlap the 500. With the source removed the required control is blank material ±(16,0,0,0), zero B events throughout and code 0000.

## Failure threshold and scope

One mismatch fails the affected finite gate. Require all 30 natural results, all 500 funded swaps, both single-intervention controls for each swap, all inverse checks and the fixed incident radiation. The exact command is `python3 probes/P-H3-P7-QUINTIC-MATERIAL-READER-1/verify.py` from the repository root. The accepted program prints deterministic counts, the table and SHA-256 commitments to the natural, intervention and counterexample observations. Require exit zero, empty stderr and identical stdout bytes on both hosted architectures.

Treat β=8 as a separate, mandatory negative control. For all ten (n,order) choices the original ordered residues and external exponent must persist at source Q=262, total Q=82785, while the same receiver must produce the blank material pair and code 0000. In particular n=1 and n=4 have equal complete ledgers and slotwise exact norms and carry j⁴ and j. This collision falsifies the universal reading of all integral representatives by this receiver at these ports and ticks. The positive claim is confined to the specified finite carrier. The experiment assigns neither a minimum receiver price nor a physical interpretation.
