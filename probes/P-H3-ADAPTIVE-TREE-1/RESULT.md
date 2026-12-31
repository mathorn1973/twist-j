# Outcome-selected measurements at every finite depth

**L1 · candidate T · NON-CANONICAL.** [Claim #2416](https://github.com/mathorn1973/twist-j/issues/2416).
The [preregistered](PREREG.md) proof audit passed on its first run. No
falsifier fired.

**Selection.** For every integer $D\ge0$ there are a finite even torus and a
family of H3 states with initial bit 0 and $2^{D+1}-1$ independent prepared
signs. Active B measures exactly $D+1$ of them along one path of a binary tree.
At an internal node the answer selects which child is measured next.
Unselected nodes do not move.

**Reading and return.** From the last write all $D+1$ answers are present in
exactly nine consecutive states. A local rule reads them from one state: $h=1$
for plus and $h=8+7\varphi$ for minus. The state with the bit first returns
after $10+\sum(8m+2[d=-])$ ticks over the used edges of length $m$.

**Cause.** Immediately after an internal write, replacing only the emitted
word by that of the opposite answer directs the next write to the other
child. Replacing it by zero prevents every later B. These interventions
can change the accounts. Equal initial accounts refer to the unedited
preparations at fixed depth.

**Proof correction.** In the Write paragraph of the frozen proof, the
post-write left half-gap is $V$ for both signs. With $IJ=1$, B2 takes
$(JV,V)$ to $(V,JV)$ and B1 takes $(IV,V)$ to $(V,IV)$. It is the right
half-gap that depends on the sign. Substitution gives the stated
$(R_d,S_d)$ and the same two left parity cycles. This corrects the
intermediate expression only. The pinned verifier, expected bytes,
theorem and rejection conditions are unchanged.

The [exact output](EXPECTED.txt) covers all inputs for $D\le2$, all paths for
$D=3,4$ and the layout for $D\le10$. In its layout lines "sites measured"
counts the prepared nodes, of which one run measures $D+1$. The
output is byte-identical on x86_64 and aarch64. See the [run record](RUN.md).

**Limits.** The general statement rests on the written proof. Each depth needs
its own prepared torus. With initial bit 1 and a positive first answer the state returns
after two ticks and nothing further is measured. The answers select places,
not properties of one sample. No physical measurement, observer, probability,
layer gate or change to an open status follows.
