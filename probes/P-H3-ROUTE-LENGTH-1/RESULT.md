# Route-length audit of natural and prepared H3 pulses

**Candidate C, finite L1 computation.** The natural experiment found four first-cone contrasts within one horizontal contact. In each case the recorded B2 emission blocked transport that occurred in the comparison arm. No first-cone arrival involved actual nonzero CORR transport. The recipient made a local matter write in all four cases. The matter contrast survived the next contact in all four cases, and the original word pair survived in zero. The fixed-port experiment detected prepared CORR contrasts at all four distances, with no matter hit at first arrival. Moving the preparation neither reduced arrival counts monotonically nor selected a unique signed net phase. [Preregistration](PREREG.md) · [Execution record](RUN.md).

## Natural emissions

The 128-tick window on each of 85 starts gave 170 B2 emissions at A from 17 ranks. There were 153 emissions beyond the first on their respective ranks, with repeats on 16 ranks. There were 76 eastward and 94 westward first matchings. Each row below tests those same 170 exposures at its own first-cone cut.

| Distance | Incoming donor contrast | Recipient CORR contrast (east, west) | Actual CORR movement at arrival | Recipient matter response |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 170 | 0, 4 | 0 | 4 |
| 2 | 4 | 0, 0 | 0 | 0 |
| 3 | 0 | 0, 0 | 0 | 0 |
| 4 | 0 | 0, 0 | 0 | 0 |

The four westward arrivals compare a refused actual edge with an admitted comparison edge. All four gaps were nonzero in both arms. Actual-minus-comparison local contact phase was −2 fifth-turns in all four cases, because the actual gap was fixed and the comparison gap rotated by +2 fifth-turns. This value follows from the contact law and the registered +2 lift whenever the actual edge refuses a nonzero gap and the comparison edge admits one. It restates the refusal in angular units and is not an independent phase measurement. The definition of the sign does not use compass direction; all four arrivals in this sample were westward.

At each of the four recipients the actual B changed the matter pair and produced a contrast relative to the arm with the source B2 undone. Both CORR and matter remained distinct at the recipient after both C and B of the next tick in 4/4 cases. The original signed CORR difference persisted in 0/4, and the literal matter pairs were retained in 0/4. These are responses to suppressed transport at the earliest contact. Later, reflected or off-front natural effects were not counted.

## Prepared pulses at the fixed port

The controls share the Q774 ingress stock. Both pulse signs have Q2054 and the same full Hermitian sum (1231,0,408,408) in the public basis, at every tested distance. Matter sum is (−9,2,−2,−3) in all preparations. Radiation sums are (19,−9,21,19) for plus, (19,23,−11,19) for minus, and (19,7,5,19) for zero.

Each cell below lists plus versus zero, minus versus zero, and plus versus minus in that order. Each comparison has 85 starts. Conversions use the inclusive interval from arrival through four ticks later.

| Distance | First CORR contrasts by 64 C | Earliest first contrast | Direct conversions | Conversions retaining both original R0 words at next C and B |
| ---: | ---: | --- | ---: | ---: |
| 1 | 85 / 85 / 85 | 1 C / 1 C / 1 C | 4 / 4 / 0 | 1 / 1 / 0 |
| 2 | 63 / 62 / 70 | 5 C / 5 C / 5 C | 0 / 1 / 2 | 0 / 0 / 0 |
| 3 | 62 / 62 / 40 | 5 C / 5 C / 5 C | 1 / 1 / 0 | 0 / 0 / 0 |
| 4 | 85 / 74 / 69 | 8 C / 8 C / 16 C | 0 / 0 / 0 | 0 / 0 / 0 |

All 842 arrivals passed the isolation criteria and remained distinct in CORR at both following cuts. None produced a first-arrival upper matter hit. Plus versus zero reached more ranks at distance 4 than at 2 or 3, with a later earliest arrival. The first contrast at A can follow a longer history through the heterogeneous torus than the nominal separation of source and port.

Of the 13 ordered conversion records, 11 were suppressions with an R0 write only in the right arm. The two left-arm writes were at distance 2, plus versus minus, on raw 44 at 53 B and raw 43 at 55 B. Both had tags (2,0), and neither left a contrast at both following cuts. The only conversions that survived both cuts were the two sign-versus-zero records of raw 4 at distance 1. Both pulse signs suppressed the unprobed B2 at 3 B, leaving the ordered upper words (2,2,3,1) and (3,3,4,1) intact at 4 C and 4 B. The two records share one underlying input rank.

## Signed phase

The exact lift of the observed path of z=R0(A)−R0(H) used every C and B cut through tick 64. None of the sampled chord paths hit zero. The table gives the exact sign of the left arm's net angle minus the right arm's net angle, in the order positive, zero, negative.

| Distance | Plus vs zero | Minus vs zero | Plus vs minus |
| ---: | ---: | ---: | ---: |
| 1 | 1, 84, 0 | 1, 84, 0 | 0, 85, 0 |
| 2 | 2, 80, 3 | 2, 79, 4 | 2, 82, 1 |
| 3 | 2, 79, 4 | 2, 79, 4 | 0, 85, 0 |
| 4 | 5, 77, 3 | 4, 78, 3 | 1, 84, 0 |

Two examples use distance 2, plus versus zero, with common initial z=(−2,1,0,−1). For raw 1 the endpoints are (−2,−2,−2,−6) and (7,5,5,4), in sectors 0 and 1. A ray-crossing difference of +1 and a negative endpoint argument difference give a positive angle difference strictly below one turn. The lifted sector-index difference is +4. For raw 42 the endpoints are (−2,1,0,−1) and (−4,2,0,0), in sectors 1 and 2. The ray-crossing difference is −2 and the endpoint argument difference is again negative. The angular difference is between −3 and −2 turns and the sector-index difference is −11.

For each sign, the numbers of ranks completing at least one full signed turn are 9, 7, 7 and 10 at distances 1 through 4. The zero-pulse control has nine such ranks. All nonzero full-turn counts within an individual arm are positive, with a maximum of 12.

Each sector spans one fifth of a turn. The lifted sector index records the sector change, and the exact angle also contains the difference of the fractional positions within the endpoint sectors. In particular, the raw 1 arms separately complete 11 and 10 signed turns by truncation, while their angular difference completes zero. The largest positive difference completes three turns at raw 77, distance 4, for either sign against zero. The largest negative difference completes two turns at raw 42, distances 2 through 4, for either sign against zero.

These are bounds and measurements for the sampled stock, ports and windows with the declared embedding and chord interpolation. The experiment leaves later natural arrivals, recurrent retention and scaling with route length open.
