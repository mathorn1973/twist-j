# Which information survives a common update?

**NON-CANONICAL · L1 research note · 2026-12-18**

Four quotient rings have 271 elements each. A single yes/no test followed by repeated multiplication by the same marked $J$ distinguishes 271 states in one of them, 136 in two others and 55 in the last. The first quotient also arises from an eight-term digit sum. We give both constructions and explain why this count cannot be a general substitute for a Born weight.

The baseline is [Public Canon v121](https://github.com/mathorn1973/twist-j/blob/fa807cea2a5ebf4053099dbc54c0878595465a00/canon/CANON.md). Relevant entries are `J-UNIT`, `J-PROJECTIONS`, `J-UNIT-STRIP-NORMAL-FORM`, `SQRT-PHI-DIGIT-LIFT` and `H3-BALANCED-PAIR-PROJECTION`. The [earlier comparison proposal](https://github.com/mathorn1973/twist-j/blob/f91989f931da1840ef8a0a11148d4b10363111f1/notes/canon/RELATIVE-COMPARISON-CLOSURE/CANON-PROPOSAL.md) is a separate note. The arguments below are self-contained. They do not change the ledger, the dictionary `MEASURE-BORN-VERB` or any gate.

## 1. The question fixes the memory

Call two states equivalent if every allowed continuation, including the empty one, gives the same observation. For deterministic total updates these classes form a sufficient memory because prefixing any update preserves equivalence. Different classes cannot share a memory state since a suffix separates them. A state count measures distinguishability on the stated input domain. It does not assert that a system prepares all inputs or implements the updates.

Take a nonzero element $a$ of an order $O$ in a number field. Observe membership in $aO$ and allow all translations. Two states are equivalent exactly when their difference belongs to $aO$. To separate $x,y$ in different classes, add $-x$. The state count is the absolute determinant of multiplication by $a$ in an integral basis, by lattice index. For $a=0$ the count is infinite.

In $\mathbb Z[i]$ this gives $N(a)=a\bar a$. Even here the count forgets structure. For $5$ the quotient is $(\mathbb Z/5)^2$ additively. For $3+4i$ it is cyclic of order 25 since the least positive integer divisible by $3+4i$ is 25. Both counts are 25.

In $O=\mathbb Z[z]$ for $z=\exp(2\pi i/5)$ put $J=1+z^2$. For the two images $z\mapsto z,z^2$ write $H_1,H_2$ for the squared moduli. The four conjugates give
$$
[O:aO]=H_1(a)H_2(a).
$$
In particular $J^{-1}=-z-z^2$. The membership test for $JO$ has one state while $H_1(J)=(3-\sqrt5)/2$. Multiplying $a$ by $J$ leaves its entire ideal unchanged while changing both individual weights. Even knowing the whole ideal cannot generally recover the principal weight.

### Which multiplicative readings are elementary?

A separate classification explains why the index combines two weights. Assume nonnegative real polynomial responses in the integral coordinates, normalized at 1, multiplicative and invariant under conjugation. Over $O$ the complete family is $H_1^m H_2^n$ for nonnegative integers $m,n$. Under pointwise multiplication the two weights are the atoms and the index on nonzero elements is their product.

More generally on $R=\mathbb Z[g]/(g^{10}+1)$ put $u=g^5,v=g^{16}$, and $H_r(X)=|X(\zeta_{20}^r)|^2$ for $r=1,3,5,7,9$ in this paragraph. The family consists of all products of nonnegative integer powers of these five functions. To prove both statements, extend the polynomial multiplicativity identity from the full integer lattice in two inputs by interpolation. Over the complex numbers, evaluation at the distinct roots of the defining polynomial gives independent coordinates with componentwise multiplication. In $P(xy)=P(x)P(y)$ the left side has only equal exponent vectors in $x$ and $y$. Two distinct monomials on the right would violate this. Normalization leaves a single monomial with coefficient one. Conjugation pairs its exponents, proving the claim and uniqueness. The converse is immediate.

Adding $V=1+v+\cdots+v^4$ leaves the four faithful phase characters unchanged. The remaining character, $r=5$, evaluates $V$ at 5. Comparing $1$ with $1+V$ therefore removes precisely that exponent if pentagons must be erasable everywhere. This argument assumes polynomial multiplicativity. It does not derive that assumption from the mere ability to continue a computation.

## 2. An eight-term residual

Choose the following comparison of two sums. The choice itself is an input.
$$
T=\sum_{n=0}^{7}(-1)^{s_2(n)}z^n=(1-z)(1-z^2)(1-z^4),\qquad
B=z^2+z^3,\qquad D=T-B .
$$
Here $s_2$ counts binary ones. Expanding by the three digit positions gives the product. With $z^4=-1-z-z^2-z^3$,
$$
D=3+z-2z^2+z^3=4-J-J^2,\qquad
JD=z^3(3z^2-3z+1)=z^3\big(z^3-(z-1)^3\big).
$$
Multiplication by the conjugate gives $D\bar D=16-B$. For $A=z+z^4$ we have $A+B=-1$, $AB=-1$, and the second embedding interchanges $A,B$. Consequently
$$
[O:DO]=(16-A)(16-B)=271.
$$

The integer 271 is prime by trial division through 16. Evaluation at $z=10$ modulo 271 is onto since it contains the constants. It is well-defined because $\Phi_5(10)=11111=41\cdot271$. It kills $D$ since $3\cdot10^2-3\cdot10+1=271$. Equality of indices proves
$$
DO=\ker(O\to\mathbb F_{271},\ z\mapsto10).
$$

This also identifies the quotient defined by a third root and a fifth root summing to one. Put $x=1-z^{-1}$. Then $z^2\Phi_3(x)=3z^2-3z+1$, and $J,z$ are units. Since $1-x$ is a fifth root with inverse $(1-x)^4$ in the polynomial quotient, the two substitutions are mutually inverse. Thus
$$
\mathbb Z[x]/(\Phi_3(x),\Phi_5(1-x))\cong O/DO,\qquad x\mapsto28\bmod271 .
$$
This particular substitution uses the inverse fifth root. Replacing $1-z^{-1}$ by $1-z$ without also changing the chosen evaluation would give the wrong marked input.

## 3. A return test picks the same ideal

Fix the generator $z$ and the marked operation $J$. Every ideal of index 271 has quotient $\mathbb F_{271}$ since the nonzero identity generates its additive group. Hence it is the kernel of evaluation at a root of $\Phi_5$ modulo 271. The four distinct powers of 10 below exhaust the roots. The orders can be checked by modular exponentiation.

| Image of $z$ | Image of $J$ | Order of $J$ | Image of $D$ | States for the test below |
|---:|---:|---:|---:|---:|
| 10 | 101 | 270 | 0 | 271 |
| 100 | 245 | 135 | 167 | 136 |
| 187 | 11 | 135 | 143 | 136 |
| 244 | 188 | 54 | 244 | 55 |

For example $101^{135},101^{90},101^{54}$ have residues $270,28,187$ respectively. This excludes each proper maximal divisor of 270. Thus **among ideals of this index, $DO$ alone makes $J$ transitive on the nonzero residues**. This selects an ideal given the index. It does not select 271 among all primes.

Now the only update is $x\mapsto Jx$ and the sole observation is $[x=1]$. If $J$ has order $r$, each of the $r$ points in the orbit of 1 gives a different phase of one periodic pulse. All other inputs, including zero, give the same silent record. For $L$ consecutive observations starting at time zero the exact number of distinguishable initial classes is
$$
1+\min(L,r).
$$
Indeed the visible time of the first pulse determines the record, and silence remains possible. This gives the last column. Testing $[x=0]$ instead yields exactly two classes with the same update. Allowing all translations makes every nonconstant binary observation distinguish all 271 residues, since its translation stabilizer is a proper subgroup of a group of prime order.

**A controlled comparison.** The conjugate ideals $DO$ and $\bar D O$ have the same index and both individual squared moduli coincide on the generators. Yet the latter ideal has $z=244=10^{-1}$ and only 55 classes for the marked test. Conjugating the update as well restores equivalence. The distinguishing information resides in the relation to a fixed operation.

### Change the question and nine samples suffice in all four cases

For each of the four multipliers, allow the designer to choose one fixed binary function of the residue, used at every tick. All 271 inputs can be decoded in exactly nine consecutive samples in the worst case. Eight samples give at most 256 records. Here is a certificate for sharpness.

Use eight-bit vertices and one edge per nine-bit word from its prefix to its suffix. The nine cyclic rotations of a word of full period form a closed walk. Read each of the following integers as a nine-bit word including leading zeros.

~~~text
1 3 5 7 9 11 13 15 27 19 17 21 23 31 29
25 47 39 35 43 41 45 37 51 53 55 61 57 59 63
~~~

Cut the list into consecutive groups of $r/9$ representatives, where $r$ is the order of the marked multiplier. This gives respectively one group of 30, two of 15 or five of 6. Each group's walks join to a single Euler circuit. These finite assertions can be checked by the stack traversal in the companion script. Across the groups the 270 edges are distinct and none is zero.

Match each circuit in order to the as yet unused multiplicative orbit with smallest positive representative. Starting there, assign to successive residues the first bit of each successive edge. Overlaps make the next nine outputs exactly the edge word, including across the return. Assign zero to the fixed point zero, giving the missing all-zero record. The script checks every resulting record directly. This is one static observation table per multiplier. The construction assumes access to the residue and does not price a device that computes the table.

The distinction is sharp. At order 270, testing equality to 1 takes 270 observations in the worst case and a designed test takes nine. At orders 135 and 54 the equality test cannot succeed at any horizon, yet the designed test still takes nine.

## 4. Where a relative sign survives

In $\mathbb F_{25}=\mathbb F_5[\tau]$ with $\tau^2=2$, let $\eta=\tau^3$. Label the four complex diagonals $e(1+di)$ with $e,d=\pm1$. Evaluate $i$ at 2 modulo 5 and divide by $\tau$ in the field. The resulting map on these four labels is
$$
q(e,d)=e(1+2d)/\tau,\qquad q(1,1)=-\tau,\quad q(1,-1)=\eta .
$$
The other two images follow by negation. Since $\tau^4=-1$, these are the four elements of order eight. Directly $q(e,d)^5=q(-e,d)$ and $q(e,d)^{-1}=q(e,-d)$. Squaring loses $e$ and keeps $d$. The finite-field norm $q^6$ also depends on $d$ and is not the complex diagonal norm. This is a correspondence of labelled involutions, not an embedding of the complex plane.

For complex amplitudes the missing information can reappear under addition. The update $x\mapsto ax+b$ preserves equality of squared moduli exactly when $ab=0$. Testing $1,-1$ and $i,-i$ forces both components of $a\bar b$ to vanish. More generally
$$
4h((a-b)/2)=h(a)+h(b)-(a\bar b+\bar a b),\qquad h(x)=x\bar x .
$$
This algebraic identity explains why a list of separate norms need not suffice for a later contact. It does not prove reachability of any particular contact. The specific addressed counterexample in `H3-BALANCED-PAIR-PROJECTION` concerns general H3 states.

## 5. A four-state obstruction with an explicit observation contract

Take target digits $s_2(n)\bmod4$, equivalently phases $2^{s_2(n)}\bmod5$. Permit two fixed bijections from digits to positions on a four-cycle, one per tick parity. A legal move holds or changes position by one in either direction. At odd ticks $1,3,7,15$ the four distinct digits all have successor digit 1 at the following even tick. Its fixed even position has only three possible predecessor positions. No such coding reaches tick 16. Exhaustion of the $24^2$ choices gives 24 through tick 15 inclusive. This is an obstruction for that decoder and move set only. It imposes no limit on a decoder with extra history or different transitions.

## Reproduction and boundaries

Run `python3 -B check.py` in this directory with Python 3.10 or later. The script uses integer arithmetic, a separate determinant computation, all 271 residues for every root, partition refinement through 271 observations, all four nine-sample decoders, the finite-field involutions and all 576 codes. It does not run a physical model or a formal public probe.

Two tasks remain separate. One must exhibit a native mechanism preparing and comparing the two terms of $D$. One must also justify which observation and continuation a physical apparatus retains. Neither follows from the ideal, the pulse count or the sign correspondence.
