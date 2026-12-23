# Sharp cost of a finite planar current

**Status.** The proof survives the registered L4 scope. The three exact finite premise audits passed on Linux aarch64 and x86_64. This is a candidate theorem under review.

Let $A$ be any finite nonempty set of coordinate squares in one plane of $\mathbb Z^d$, $L$ its full edge perimeter, and $\tau$ the number of bounded complementary components that are trees under edge adjacency. For the prescribed complete signed current $\partial n=q\partial[A]$, $2\le q\le2d-3$, the least possible support of a finite ternary plaquette field is

$$q|A|+(q-1)L-2\tau.$$

Every tree hole saves exactly two faces. A hole with one independent cycle can change the number of minimizing fields at unchanged cost. The proof classifies all minimizers, including the compatibility of transverse directions between components of disconnected sources. The $q=1$ minimum is $|A|$ and has the unique flat filling. For a four-dimensional charge-five rectangle of side lengths $u,v$, the result is $5uv+8(u+v)$.

In the [proof](PREREG.md), horizontal projection and the signs of base faces give a lower certificate. Each component of the negative exterior basal cells contributes twice its internal-edge count minus twice its vertex count plus twice its number of escape edges. The complete construction fills the required tree holes on one transverse cup and compensates them with negative faces at the base.

[RUN.md](RUN.md) records independent clean Linux runs with exit zero, empty stderr and identical 630-byte stdout. G1 exhausted 19,171 pairs of disjoint planar/basal masks. G2 solved eight finite ternary slab problems using a direct layered transfer, including a notch, a tree hole, a cyclic hole and two squares meeting only at a corner. G3 checked full oriented four-dimensional currents and multiple minimizers. No scientific falsifier fired. The theorem concerns minimum support with a **fixed complete planar current**. It does not evaluate the corresponding current-sector partition function, cover periodic windings or imply a physical photon gap. Normative registry updates require a separate fold.
