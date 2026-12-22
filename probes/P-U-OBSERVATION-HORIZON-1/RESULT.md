# Three observations on a synchronized U sheet

**NON-CANONICAL, L1.** For a fixed passive linear reading of U at any known synchronized counter \(n\ge3\), the initial observation and the next two observations determine which checkpoints can ever be told apart by that reader. On each reachable trace sheet this is a sharp worst-case horizon. [Preregistered argument and scope](PREREG.md) · [Exact output](EXPECTED.txt) · [Formal run](RUN.md)

At \(n=6\) on trace 4 and \(n=8\) on trace 1, take the same first-coordinate reader and the registered pair on each sheet. In both cases the histories are \((0,2,2)\) and \((0,2,3)\). The two states first separate after the second transition. When the trace is injected off phase, the controls instead give \((0,2,0,0)\) and \((0,2,0,4)\). Synchronization is essential to the two-transition bound.

The native update maps differences on a synchronized sheet by a signed identity or signed mirror swap. The native clock forces a swap in each window of two transitions. Hence \(N_R=H\cap\ker R\cap\ker(RS)\) describes exactly the differences invisible throughout the future for every admissible counter. This all-counter conclusion uses the clock identity proved in the preregistration.

The verifier compared all 42,176 restricted row spaces against the actual native prefix maps on each of the two delayed phases. Every rank bin matched the analytical count. Of these instantaneous partitions, 41,664 refine as the reader waits and 512 are stable from the outset. Exactly 15,625 eventually distinguish all 3125 checkpoints on their sheet. In total there are 512 distinct limiting partitions per sheet. The per-space census digest is 2349e053b62d498950c1a5f2c823465fb2b81476312bdad0a284500125d6a8db.

As a separate check, the verifier formed 400,000 literal coordinate histories, covering all 64 coordinate readers at all 3125 checkpoints on each delayed phase. Eight of the twenty coordinate triples distinguish every checkpoint on either sheet. The full initial image, the 12,500 single-step sheet comparisons and both off-phase boundary controls also passed. Zero scientific falsifiers fired.

The observation contract supplies the reader and the synchronized clock. Constructing an internal reader with a local material record and a later action is an open apparatus question.
