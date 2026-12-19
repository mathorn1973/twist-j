# Detecting a change and ordering the samples

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378)**

[Two signs inside B](SIGNS.md) · [Receiver and launch family](RECEIVER.md) · [First nonzero response](RETURN.md) · [Exact checks](observer.py)

A record can determine which change took place even when its time order is undecidable. In the H3 family considered here two successive CLK words determine the signed answer in either presentation order. **Five** successive CLK words are necessary and sufficient to distinguish a forward record from a reversed one in every case. A simultaneous local reading offers another way to find the answer.

## 1. Two persistent roles

Consider two named signs $(x_i,y_i)\in\{-1,1\}^2$ at cuts $i=0,1$. Keep a common sign convention, the two roles and their matching across the cuts. Define
$$
z_i=q_i+{\rm i}r_i,\quad q_i=(x_i+y_i)/2,\quad r_i=(x_i-y_i)/2,
\quad u=x_1x_0,\quad v=y_1y_0,\quad p=x_0y_0 .
$$
The $q_i$ here are signed readings. Elsewhere $q(w)$ denotes the word cost. Put $C=(u+v)/2$ and $S=(u-v)/2$. Direct multiplication gives
$$
z_1 z_0=pC+{\rm i}S,\qquad z_1\overline{z_0}=C+{\rm i}pS .
$$

| Roles whose endpoint sign differs | $C$ | $S$ |
|---|---:|---:|
| Neither | 1 | 0 |
| First | 0 | −1 |
| Second | 0 | 1 |
| Both | −1 | 0 |

This concerns endpoints. Multiple intervening flips can cancel. When the initial signs are opposite, $S=r_0q_1$ and $C=r_0r_1$. Retaining the one bit $r_0$ suffices. It is necessary to give S for every current ordered input, since $(1,1)$ separates the two possible pasts. With unrestricted initial signs all four past states give different functions of the current input. This follows by evaluating S at $(1,1)$ and $(1,-1)$. The four states therefore require two bits in that encoding task.

A common change of sign at both cuts preserves both readings. An independent sign change at one cut reverses both. A consistent exchange of the roles reverses S. A bare count of one sign on each side has forgotten the reference. Exchanging the cuts preserves C and S, while $\Omega=\operatorname{Im}(z_1\overline{z_0})=pS$ changes sign. In particular $\Omega^2=S^2$. A nonzero $\Omega$ reads the sense of a given ordered turn. It cannot choose which sample to call the past without a convention or constraint.

Write $H_i=(1-x_i y_i)/2$. This is one for opposite signs and zero otherwise. Since $S^2=(1-x_0y_0x_1y_1)/2$,
$$
S\Omega=H_1-H_0 .
$$
This is the only integer-valued reading of two endpoints up to scale that is invariant under common sign reversal and exchange of roles and changes sign under exchange of endpoints. Indeed, with equal H the two states agree or are opposite, so the reversed record is equivalent and the reading vanishes. With H changing from zero to one the two symmetries reduce the record to $(+,+),(-,+)$. Reversal fixes the value in the remaining case. Hence all such readings telescope to zero on every return.

With exactly one sign changing at each step, keeping the sign of $\Omega$ constant is equivalent to alternating the changing role. In that case the state two steps later is the negative of the present one. The [active receiver section](EVENTS.md) realizes this rule on a pair of derived signs. The direction convention still depends on the order of the two roles.

The labels compose by componentwise multiplication of $(u,v)$. In the displayed coordinates this is
$$
(C,S)(C',S')=(CC'+SS',CS'+SC').
$$
They form a group of four elements. Flipping the first and then the second role gives the same endpoints as the opposite order. A memory of which role changed need not be a memory of the order of events. This elementary calculation imposes no evolution law on H3.

The [unrestricted local calculation](LOCAL.md) applies these signs to a source residue, including an exact bit stored in the other pair of rails. The [smallest moving preparations](MINIMUM.md) show when three successive local digits suffice to orient a record even though the sign trajectory alone is reversible as an observation.

## 2. How much of a past does the H3 receiver need?

Use the full [minimum-Q family](RECEIVER.md), with $G=J$ or $I=J^{-1}$. Read the receiving CLK $w$ after B. The answer is the branch and the change $\delta$ of CORR **during B**. Here are three different interfaces.

### A bit obtained on the same cut

Put $s=j+j^{-1}$ and write $h(r0_Y)=m-ds$ for the current first material word. Use $\eta=[d<0]$. This test is invariant under its unknown material phase. When $q(w)\le10$ the answer is idle. Otherwise the following table gives G. Even means membership in $2O$.

| Active CLK | $\eta=0$ | $\eta=1$ |
|---|---|---|
| Even | J | I |
| Odd, cost 15 | I | J |
| Odd, cost 20 | I | I |
| Odd, cost 25 | J | J |

For odd w the tag is 2 for J and 1 for I, and $(1+G)\delta=(1-G)w$. For even w the tags are reversed and $\delta=(G-1)w/2$. These formulas follow by subtracting the two rows of the active [trace table](RECEIVER.md). The odd material entry is $\alpha u_k$, the even entry $\alpha G u_k$. Substitution for the four k gives the table above.

All 91 current words need one or two answers, 30 of them two. Keeping w as well as the correct answer requires at least $91+30=121$ distinct values. The pair $(w,\eta)$ has exactly 121. Substituting the entire scalar cost of r0 for this bit leaves ten ambiguous values.

### A reader starting at launch

With only the CLK stream, initialize a bit to zero. Reset it to zero on cost at most 10. Set it to one on an odd word of cost 20. Otherwise keep it. Read the updated bit as the I-mode flag on active cuts. The I train starts with just that odd word, which never occurs in the J train. There is a reset before each subsequent train. A single-state reader fails on the two histories with equal CLK and opposite changes in [the receiver example](RECEIVER.md).

The flag is also a function of the current local state by the table above. On these orbits that function obeys the stated update. The claim concerns a factor with CLK input. It supplies neither a separately addressable bit nor an autonomous prediction of the next input. Starting in the middle of an unknown train has no prescribed flag.

### A reader receiving just an encoding of the previous word

Now allow any cut, and encode only $x=w_{t-1}$ before seeing $y=w_t$. Two previous words conflict if some common y gives different answers. There are 60 such edges. Three mutually conflicting words, written in the basis $1,j,j^2,j^3$, are
$$
0,\quad (-4,-2,-2,-2),\quad (-2,-2,-4,-2).
$$
Hence at least three symbols are required. Write $e(x)=-\sum i x_i\bmod5$ using residues from 0 through 4. One optimal encoding sends zero to 0, nonzero even x to $1+(e(x)\bmod2)$, and odd x to $1+[q(x)=15]$. The verifier checks every conflict. This task restricts what can be encoded before seeing the present. It explains why the previous two binary solutions can coexist with this lower bound.

## 3. A signed comparison already in the B law

For $s^2=1-s$ the canon gain $T=J\bar J=1-s$ acts by
$$
T(m-ds)=(m+d)-(m+2d)s .
$$
Thus multiplication by T on the real subring is exactly $m'=m+d$, $d'=d+m'$. Its determinant is one, and
$$
m'd'-md=d^2+(m')^2 .
$$
This is strictly positive off zero. Multiplication by $h(I)=T^{-1}$ decreases the same function. In fact, for a nonzero $h(a)=m-ds$, both real embeddings are positive, so $m>0$ and $m+d>0$. Under T the coefficient d alone increases by $m+d$.

When B is known to be active, it exchanges the two Hermitian values of the material and radiation half-differences. For tag 1 the material value is multiplied by T, for tag 2 by its inverse. Hence at a **post-B** cut tag 1 has a larger d in the material value than in the radiation value. Tag 2 has a smaller one. The comparison is conditional on activity. It cannot replace the resonance and parity tests on arbitrary states.

The increasing calculation uses a fixed multiplier on an unbounded lattice. H3 has the inverse branch and transport as well. On a closed trajectory the sum of changes of any single-valued state function is zero. A strict increase all the way around that trajectory is impossible.

## 4. The direction of the observed record

For each n form the set of all cyclic length-n windows across all launches, with no launch or time label. Count members whose reversal also belongs to the set.

| n | Windows | Also possible in reverse |
|---:|---:|---:|
| 1 | 91 | 91 |
| 2 | 271 | 101 |
| 3 | 390 | 80 |
| 4 | 420 | 40 |
| 5 | 450 | 0 |

Among the 101 two-word records there are 41 equal-endpoint windows and 30 distinct two-element reversal pairs. In every pair the two answers agree, including the sign. A four-letter ambiguity already occurs at a block edge with repeated nonzero w followed by two zeros. The reverse occurs at an entry from zero with a suitable common phase. Exhaustion at five rules out all such ambiguities.

The first separating length stays five if each word separately loses its overall sign. It becomes 43 for h and 47 for q. For the branch tags alone the two alternating trains exchange under reversal, up to a cyclic shift. Reversal remains possible indefinitely. These are orientation tests against a specified family of forward histories. They do not make the reversible update irreversible.

## Replay

Run `python3 -B observer.py` here for the twenty radiation histories. At the repository root run the following to compare all 400 launch and matching choices with the pinned H3 pair and collision functions.

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/observer.py --all --canon reproduce/h3-referenced-record/verify.py
~~~

The [return test](RETURN.md) asks what can actually be recovered when the order of a pair, the full material word or the external time label is unavailable.
