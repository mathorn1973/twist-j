# Conditional winding support on the $8^3\times16$ periodic lattice

NON-CANONICAL. Retrospective diagnostic using the four complete long-window streams. Let $A$ mean that the maximum absolute spatial coherent winding is at most $1/4$, and $B$ mean the corresponding temporal maximum is at most $1/4$. In the integer histograms these conditions are respectively spatial numerator ≤32 and temporal numerator ≤16. Both include the threshold value.

For the native measure define $r=P(A^c\cap B)/P(A\cap B)$, $s=P(B\mid A)$, and $t=P(B\mid A^c)$. Provided the conditioning probabilities and divisors are positive, $r=P(A^c)t/[P(A)s]$. The exact odds of the spatial complement are therefore $P(A^c)/P(A)=rs/t$. In principle a magnetic-bias bank restricted to $B$ could estimate $r$, and two separate temporal-bias fits restricted to $A$ and $A^c$ could estimate $s$ and $t$. The normalized native moment would then be $P(A)E[C_d\mid A]+P(A^c)E[C_d\mid A^c]$. Each restricted bank would need its own normalizations and diagnosed mixing across every relevant sign and orientation. A conditional correlator by itself has no established transfer-spectrum interpretation.

Each temporal-bias bank has 20 rungs and 8,192 recorded configurations per rung. The four disjoint columns below count repeated recorded configurations in that bank. The last column counts rungs with observations in both $A^c\cap B$ and $A^c\cap B^c$.

| Start | $A\cap B$ | $A\cap B^c$ | $A^c\cap B$ | $A^c\cap B^c$ | Rungs with both |
|---|---:|---:|---:|---:|---:|
| Cold | 42,006 | 121,834 | 0 | 0 | 0 |
| Hot | 41,997 | 121,843 | 0 | 0 | 0 |
| Positive $xy$ winding | 27,704 | 102,363 | 14,162 | 19,611 | 4 |
| Positive $xt$ winding | 41,977 | 121,863 | 0 | 0 | 0 |

Only the positive $xy$ start samples the conditioning region for $t$. Its temporal bank records all 20 rungs in $A^c$, and its only spatial component reaching the aligned high threshold is $xy+$. None of the four temporal banks records a completed material-walker spatial low–aligned-high–low excursion. On the native rung only the positive $xy$ start visits $A^c$, recording 2,698 visits. All four magnetic-bias banks record $A\cap B$ and $A^c\cap B$. Across independent starts, support for the conditional odds reconstruction is insufficient. Pooling the temporal samples would assign the entire $A^c$ conditional fit to a single initial winding. The counts give no additional qualified spectral estimate.

Run `python3 conditional_support.py PATH_TO_EIGHT/results > result.tsv` and compare with `conditional-support.tsv`. The twelve rows also include native and magnetic-bank counts, compressed raw stream and joint histogram SHA-256 hashes, and the spatial high signs from the temporal-bank record. A pooled count alone cannot distinguish repeated correlated visits from independent support.
