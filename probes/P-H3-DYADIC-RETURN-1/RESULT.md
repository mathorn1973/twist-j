# Exact return times on even H3 rings

**L1 · candidate T · NON-CANONICAL.** [Claim #2410](https://github.com/mathorn1973/twist-j/issues/2410)
and [frozen proofs](PREREG.md). The first exact run passed. No frozen
falsifier fired.

**Return.** On an even ring of H3 words with the other sector empty, take a
field $X+2^Kz$ that passes the stated local test at every matched edge. Its
words return after $t_K=(8\cdot4^K-5)/3$ ticks with reversed bit. If one tested
value is odd, this is the first return. If the same holds for the other bit,
the least period with the bit is $2t_K$.

**Family.** On six sites the fields $2^K(-1,0,\varphi,0,1-\varphi,0)$ have zero
word sum, stock $Q=8\cdot4^K$ and period $(2Q-10)/3$. On a fixed torus containing
such a line the periods are therefore unbounded.

**Lone words.** For $K=2^r-1$, $w\notin2O$ and length at least $2K+2$, the lone word
$2^Kw$ returns first at $t_K$. The lone word $4w$ returns only at 169, not at $t_2=41$.

The [exact output](EXPECTED.txt) covers rings and the family for small $K$, joint
runs and lone words. The output is
byte-identical on x86_64 and aarch64. See the [run record](RUN.md).

**Limits.** The general statements rest on the proofs. The test is sufficient,
and its necessity is open here. Fields with both sectors nonzero can activate B and lie outside
the theorem. The period formula already occurs in Canon v124 for the three-slot
class of RELATIVE-CONTACT-RHYTHM-CLASSIFICATION. No duration, clock mechanism,
layer gate or change to an open status follows.
