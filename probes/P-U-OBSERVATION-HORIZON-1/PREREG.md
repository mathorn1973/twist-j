# P-U-OBSERVATION-HORIZON-1

**NON-CANONICAL, L1. Known-result formal audit for possible consideration in v119.** The bound, the sharp witnesses and the predicted census were obtained in prior exploratory work. This registration fixes the mathematical statement and an exact audit before its first formal execution. [Public reservation](https://github.com/mathorn1973/twist-j/issues/2167)

## Equation and scope

For each known common native counter \(n\ge3\), take the full reachable affine sheet \(X_n\). At one fixed \(n\) there are 3125 allowed checkpoints. Use the same supplied passive linear map \(R\) at every tick. With \(H=\ker \tau\) and \(S\) the simultaneous mirror swap, the predicted all-future equivalence of \(x,y\in X_n\) is \(x-y\in H\cap\ker R\cap\ker(RS)\). Three consecutive observations, including the initial one, decide that equivalence at every such counter. The worst-case bound of two transitions is attained separately on each trace value. The proof below fixes the branch table, witnesses and full census before replay.

## Code and frozen input

Run from a clean Linux checkout at the public pin with CPython 3.10 or newer and the standard library. The hosted architecture jobs use CPython 3.12. For the local run set the C locale, UTC, a zero hash seed and disabled bytecode writes. The command is

~~~sh
python3 probes/P-U-OBSERVATION-HORIZON-1/verify.py
~~~

The scientific input is the native six-coordinate update at public main revision 43831646f7fc4b099a17ddb2897046ac69d4339b under Canon v118. The verifier checks SHA-256 74c767060cd4c908d48cc52cb078f8ac7e42987fd8d3290b63895db26cd980fd before loading its native step. The public pin notice records the hashes of this registration and its companion verifier. [Exact native source](https://github.com/mathorn1973/twist-j/blob/43831646f7fc4b099a17ddb2897046ac69d4339b/probes/P-U-PREPARATION-EVENT-RECORD-1/verify.py)

## Carrier and comparisons

* Enumerate all 15,625 initial six-register heads at the origin of the native clock and compare their image at \(n=3\) with the full trace-1 sheet. For both traces and both driver bits compare the actual native map with the signed difference update at all 3125 points and test the entire next-sheet image.
* Check each nonconstant consecutive three-bit word against the swap criterion and witness its occurrence among centers \(3\le n\le32\). The identity for every odd index in the proof establishes completeness for all native counters.
* Read the first coordinate on the two delayed synchronized phases \((n,z)=(6,4),(8,1)\). Require the exact histories in the proof. Inject the same preparations off phase at \((5,4),(7,1)\) and require the first distinct reading only after three transitions.
* Enumerate each reduced row echelon basis \(W\subseteq H^*\) exactly once. At each of the two delayed synchronized phases derive the first two linear difference maps by applying the native update to an affine origin and five basis displacements. Compare the actual row spaces after one and two transitions with \(W\) and \(W+S^*W\) for every \(W\). Compare every joint rank bin with the quotient-graph count, the six rank totals with the table below, and the set of limiting spaces with the 512 initially stable spaces. Register the sorted rank histogram and a deterministic SHA-256 over the complete enumeration in the output.
* On both delayed phases, for each of the 64 coordinate subsets and every checkpoint, independently form the three actual consecutive readings. Require the same partition as the initial and swapped coordinates by checking both directions of the correspondence. Check every fiber size. Exactly eight of the 20 triples distinguish all checkpoints.

## Systematics, failure threshold and action layer

The affine trace fixes the sixth coordinate when working in five difference coordinates. Quotienting out ambient trace terms and output basis changes counts distinct instantaneous equality partitions. The same 42,176 restricted row spaces index the partitions on either translate. The rank formula uses separate symmetric and antisymmetric projections. Literal-coordinate controls retain order, actual output values and the initial observation. The reader is fixed, the phase is common and the schedule starts at the native origin.

The scientific tolerance is zero. Any failed comparison prints the first counterexample or failed census condition as FALSIFIED and ends that run. Preserve the result. An input digest failure, runtime error or incomplete run is an operational failure. Acceptance requires a completed PASS, exit zero, empty stderr and identical expected bytes on both hosted architectures. The analytical argument supplies the quantifier over unbounded counters. Scope is passive mathematical observation at L1. Realization by a local apparatus, physical costs and tests on a different evolution remain open.

# Passive observation on one synchronized U sheet

**NON-CANONICAL, L1.** Fix a known common counter \(n\ge 3\) in the native origin-zero evolution. All arithmetic on registers and readings is over \(\mathbb F_5\). Write \(x=(a,b,c,d,q,r)\), \(\tau(x)=a+b+c+d+q+r\), and \(\theta_i=\operatorname{popcount}(i)\bmod 2\). The public synchronization result gives the full reachable checkpoint sheet
\[
X_n=\{x:\tau(x)=4-3\theta_{n-1}\}.
\]
It contains \(5^5=3125\) points. At a fixed \(n\), preparations range over this one sheet. A reader is a fixed linear map \(R:\mathbb F_5^6\to\mathbb F_5^m\), with any finite \(m\ge 0\). The ordered observations begin with \(R(x)\) at \(n\) and continue at consecutive ticks. Two histories agree when their output vectors agree at every corresponding tick. The native law and reachability statement come from the [public U update and sheet proof](../P-QDD-U-NATIVE-READBACK-1/PROOF.md).

## Horizon and sharpness

Put \(H=\ker\tau\) and \(S(a,b,c,d,q,r)=(c,d,a,b,q,r)\). The branch index is \((\tau(x)+2\theta_n)\bmod 5\). On \(X_n\) the native branch \(g_1\) acts by \(-S\). The other two branches act by \(x\mapsto v_i-x\), with \(v_3=(2,1,3,4,1,1)\) and \(v_4=(2,1,3,4,2,1)\). Substitution gives the complete transition table.

| \(\theta_{n-1}\) | \(\theta_n\) | initial trace | branch | difference update | next trace |
| ---: | ---: | ---: | :---: | :---: | ---: |
| 0 | 0 | 4 | \(g_4\) | \(-I\) | 4 |
| 0 | 1 | 4 | \(g_1\) | \(-S\) | 1 |
| 1 | 0 | 1 | \(g_1\) | \(-S\) | 4 |
| 1 | 1 | 1 | \(g_3\) | \(-I\) | 1 |

The branch is common to the whole sheet at each tick. The displayed next trace equals \(4-3\theta_n\), so the table applies inductively. Let \(h=x-y\in H\). After \(j\) transitions the difference is \((-1)^jS^{s_j}h\), where \(s_j\) counts changes between successive driver bits in these transitions. Because \(S^2=I\), every output difference is a signed copy of \(Rh\) or \(RSh\).

The initial observation tests \(Rh=0\). At every odd counter \(2i+1\), the identity \(\theta_{2i+1}=1-\theta_{2i}\) gives a change of bit. At least one of \(n,n+1\) is odd. By the first bit change the cumulative swap count is one, so an observation also tests \(RSh=0\). The complete infinite history on \(X_n\) therefore has the same partition as the first three observations. Its classes are the translates within \(X_n\) of
\[
N_R=\{h\in H:Rh=0,\ RSh=0\}.
\]
A later observation can only repeat these two tests on differences. This proves the bound at every admissible counter.

For sharpness take \(R(a,b,c,d,q,r)=a\). At each trace \(z\), compare \(x=(0,0,0,0,0,z)\) with \(y=(0,0,1,0,0,z-1)\).

| start \(n\) | trace \(z\) | first two branches | first three readings for \(x\) | first three readings for \(y\) |
| ---: | ---: | :---: | :---: | :---: |
| 6 | 4 | \(g_4,g_1\) | \(0,2,2\) | \(0,2,3\) |
| 8 | 1 | \(g_3,g_1\) | \(0,2,2\) | \(0,2,3\) |

Both pairs lie on the stated reachable sheets. Each remains indistinguishable after one transition and separates after two. Thus two is the sharp worst-case number of transitions, equivalently three observations including the start. The common native phase is essential. For example, injecting the trace-4 pair at \(n=5\) gives \(g_4,g_4,g_1\), and injecting the trace-1 pair at \(n=7\) gives \(g_3,g_3,g_1\). The first distinction in those off-phase preparations comes one transition later.

## Which partitions the census counts

Every initial observation partition of a fixed affine sheet corresponds to exactly one restricted row space \(W=\operatorname{row}(R|H)\subseteq H^*\), since the differences invisible to \(R\) form its annihilator \(W^\perp\). Conversely each \(W\) is realized by extending a basis of its covectors to the ambient register space. Write \(k=\dim W\). There are \(5^k\) initial equality classes. Changing output basis, adding redundant rows or adding a trace term to a row preserves this partition.

Decompose \(H=H_+\oplus H_-\) into eigenspaces for \(S\). On \(H_+\), \(a=c\), \(b=d\) and \(2a+2b+q+r=0\), giving dimension three. On \(H_-\), \(c=-a,d=-b,q=r=0\), giving dimension two. The projections of \(h\) are \((h+Sh)/2\) and \((h-Sh)/2\). Equal readings for \(h\) and its swap relative to zero therefore require and suffice for independent vanishing on these two components. Let \(P,Q\) be the projections of \(W\) onto \(H_+^*,H_-^*\), with dimensions \(a',b'\). The stable row space is \(W+S^*W=P\oplus Q\). Its partition has \(5^{a'+b'}\) classes of size \(5^{5-a'-b'}\). This description retains the actual subspaces \(P,Q\) when the identities of invisible directions matter.

For fixed \(k,a',b'\), put \(c'=a'+b'-k\). Choose the two projected spaces, then the pure parts \(W\cap P\) and \(W\cap Q\) inside them. Projection kernels give these pure parts codimension \(c'\) in \(P,Q\), respectively. Modulo both pure parts the image of \(W\) projects isomorphically onto either quotient. It is the graph of an isomorphism between the quotients, and the inverse image of that graph recovers \(W\) uniquely. Thus for \(0\le c'\le\min(a',b')\) the count is
\[
{3\brack a'}_5{2\brack b'}_5{a'\brack c'}_5{b'\brack c'}_5
\prod_{i=0}^{c'-1}(5^{c'}-5^i).
\]
Other triples have count zero. Here \({d\brack j}_5\) counts \(j\)-planes in \(\mathbb F_5^d\), obtained by dividing the number of ordered independent \(j\)-tuples by the number of bases of a \(j\)-plane. The empty product equals one. The formula gives the following predictions for an exhaustive enumeration by reduced row echelon form.

| instantaneous rank \(k\) | instantaneous partitions | stable initially | eventually distinguish every point |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 0 |
| 1 | 781 | 37 | 0 |
| 2 | 20306 | 218 | 0 |
| 3 | 20306 | 218 | 14880 |
| 4 | 781 | 37 | 744 |
| 5 | 1 | 1 | 1 |
| **Total** | **42176** | **512** | **15625** |

The stable row spaces are precisely the split spaces \(P\oplus Q\), each realized by taking that split space initially. The 42176 instantaneous partitions consequently have 512 distinct possible limiting partitions on either sheet. Waiting refines 41664 of the initial partitions. The common difference space \(H\) identifies the census on the two affine sheets by translation.

The theorem concerns passive mathematical readings of synchronized checkpoints. The pre-synchronization head, an unknown counter, nonlinear or adaptive sensing, and the construction and cost of a physical reader each require a separate observation contract.
