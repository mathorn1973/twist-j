# Independent all-column recovery on growing cubes

NON-CANONICAL. In the primary four-start grid only L=4 passed mixing. The independent full physical orbit update also passed all four longer time extents at L=4. These revealed outcomes motivate testing larger spatial volumes with new seeds. No recovery trajectories have been inspected. The original grid, cut ladder and 4³ orbit experiments retain their separately named outcomes.

Use exactly the physical Born measure, magnetic operators, full column-conditional orbit and algebraic sampler of PHYSICAL-ORBIT.md. The build checks the source SHA-256 and substitutes only the two input bounds in the geometry guard. All transition and observation code is unchanged. Geometry is bounded by spatial side 12, time 32, and process RSS 1 GiB. Retain all four original preparations in separate physical chains. Seeds are 4705120001+50021L+2099T+31i in the fixed order cold, hot, winding01, winding03. Each chain has 4,096 warm-up sweeps and 64 blocks, each containing 256 readings two sweeps apart (32,768 production sweeps).

Run exactly L,T=(6,12),(6,24),(8,16),(8,32) in that order. Also run (10,20) only if (8,16) passed; then run (12,24) only if (10,20) passed. A failed predecessor records NOT_STARTED_PREDECESSOR and no trajectories for that conditional rung. Independent off-grid one-process cost measurements support this order. Later unsuccessful time extents do not invalidate a separately qualified earlier time. The complete job executes serially.

Reuse the earlier 45 rank- and folded split-Rhat guards at 1.10 and the eight fixed-plane changes per chain and orientation. Add a direct test of escape from the previously observed coherent flux: in every chain, for each of the two originally seeded orientations 01 and 03, require at least two retained blocks with the average squared coherent flux below 1/4. Here the instantaneous coherent flux is the signed mean over all parallel planes, squared prior to the block average. This tests access to the low-flux region for a wound preparation; it cannot certify the equilibrium rarity of a populated sector. Report the minimum count and the corresponding minimum for the originally wound chain/orientation pairs. At all completed times retain the original native and independent held-out two-operator transition estimates and per-start central edges. A STOP row is a diagnostic on those streams and the runs are never pooled with the preceding campaigns. Interpret a PASS row as a finite thermal trace subject to the original empirical stress intervals. Vacuum interpretation requires independent purity and moment evidence at the same spatial size.

Compile using the checked build step and run after the pin. Include the necessary GMP search paths as compiler arguments following `--` when required.

    python3 growing_orbit.py build /tmp/growing-orbit
    /tmp/growing-orbit --selftest
    python3 growing_orbit.py run /path/to/new/blocks /tmp/growing-orbit
    python3 growing_orbit.py analyze /path/to/new/blocks
