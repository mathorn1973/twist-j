# A stored outcome selects one of two forms of one word

**L1 · candidate T, finite · NON-CANONICAL.** [Claim #2417](https://github.com/mathorn1973/twist-j/issues/2417).
The [preregistered](PREREG.md) finite audit passed on its first run. No
falsifier fired.

**Selection.** On the 48 listed preparations of a $4\times8$ H3 torus with
initial bit 0 and $Q=374$, a first B records the source sign $t$. The sample
word stays unchanged until its own measurement at tick 3 for $t=+$ or 8 for
$t=-$. There the reference is $-2$ or $-2\rho$, and the branch of B gives the sign
of the corresponding integer linear form, with values 16 or $-4$. All four
pairs of signs occur.

**Reading and return.** The second answer is held for nine states and is
readable together with the first from one state. The complete state first
returns after 26 or 60 ticks.

**Dependence.** Replacing the stored CLK word switches the reference. Moving it
away before its transfer prevents any later measurement. Exchanging the reference
at a fixed tick changes the form that is answered.

**Completeness.** For the stated references and right half-gap the four samples
are all words with $q=28$ on which B is active with both references.

The [exact output](EXPECTED.txt) lists the complete orbits, replacements and
enumeration. The
output is byte-identical on x86_64 and aarch64. See the [run record](RUN.md).

**Limits.** This is a finite result for the listed preparations and one choice per
run. With initial bit 1 and $t=+$ the state returns after two ticks without a
second measurement. No physical measurement, observer, incompatibility of
observables, layer gate or change to an open status follows.
