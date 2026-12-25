# With five local donors both source signs give a one-fifth-turn offset at B19 and B29

Status: C. Finite L1 computation on the frozen station and roster.

On the negative-bias active station both receiver cells were ahead of their free reference by one fifth of a turn for source sign −1, and behind by one fifth for sign +1, at both B19 and B29. Turns are the summed signed phase steps of a cell's material gap since launch.

The donor bank is needed only for sign −1. With the bank parked, the two receiver cells stall for sign −1 at 11/5 and 9/5 turns, while for sign +1 the parked-bank arms show the same one-fifth offset at B19 and B29. For sign −1 both cells first have the offset of +1/5 turn at C14, the last step of the repair at C12 to C14; for sign +1 both have the offset of −1/5 turn from B9 and no repair occurs. The free reference gap repeats every ten ticks, which is two turns.

| Source at negative bias | Receiver turns at B19 | Receiver turns at B29 | Reference turns at B19, B29 | Active cases |
|---|---:|---:|---|---:|
| −1 | 21/5 | 31/5 | 20/5, 30/5 | 6/6 |
| +1 | 19/5 | 29/5 | 20/5, 30/5 | 6/6 |

The negative-bias bank occupies distances 1 and 2 on the anchor and 1, 2 and 3 on its partner. The paired donor costs add to **727,870 + 1,164,476 = 1,892,346**. This is the charged material in the active negative-bias donor bank. The emitter, guards, reference, parked bank and other ready-state components are specified in the launch and are not included. Together they are far larger, almost entirely because of the guards: the guards with their compensation words have stock about 1.8×10²⁵ at gain 4090, the largest of the six gains, and about 6.6×10²² at gain 247, the smallest. The parked positive-bias bank has stock 2,821,080. These figures were computed from the launch words in [verify.py](verify.py) after the run. The registered output does not print them.

The two negative-bias active rows account for 12 of the 72 cases. The other 60 are the 24 negative-bias parked-bank or source-off controls and all 36 positive-bias comparisons. Every case satisfied its prescribed path. The verifier reads actual material gaps after C and B, compares each signed increment and full gap against the forecast, and checks conservation and stepwise inversion. Active twins first differed at the partner at C11. All registered checks passed. [Protocol and failure conditions](PREREG.md) · [Exact local output](EXPECTED.txt) · [Run record](RUN.md)

This is one explicit witness whose active donor bank has stock 1,892,346. No minimization problem is defined here and no lower bound is proved, so the stock is not shown to be minimal. The witness and its six gains were known before the pin, so the run is an open replay and not a blind prediction. The registered comparison ends at B29. Later ticks, other stations and any physical interpretation require their own evidence. The public claim record [#2385](https://github.com/mathorn1973/twist-j/issues/2385) was opened in review, after the pin and the run.
