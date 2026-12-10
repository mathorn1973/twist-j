# Correction of an auxiliary event census

NON-CANONICAL exploratory work, already result-exposed from the discovery search.

The first full audit source is preserved in `first-audit/`, with its original
freeze record and an exact account of the actual assertion failure. It completed the ONE family,
then failed at the first negative J2 case on an auxiliary odd-site B tick
census. The fixed source had mistakenly written 26 instead of 52.

There are two direct odd-site pulses in each 24-tick ready cycle and each
has a reciprocal recovery, hence four affected ticks per cycle. Thirteen
cycles occupy 312 ticks, giving 52, not 26. The ONE census remains 48 and
the inactive positive J2/INVJ2 census remains zero.

Only this auxiliary expected count was changed. The preparation, unchanged
H3 rule, 312-tick horizon, 750 inputs, memory action, current assertions,
accounts, primitive inverses and full-state target are unchanged. The next
execution is a corrected, exposed rerun, not a fresh blind experiment.
