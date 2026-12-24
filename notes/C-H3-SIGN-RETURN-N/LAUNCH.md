# From the first active B to the first change of centre

**NON-CANONICAL · L1 · exploratory, with prior result exposure · [calculation](launch.py) · [direction](ARROWS.md) · [one-site return](ORBIT41.md)**

A single launch and a single site suffice for a conditional minimization. Use the same finite arithmetic for two purposes. At launch it must say whether the first B at the occupied site fires, allowing every CLK word of the same scalar price. When the centre first changes, require some split of the observed contrast record into consecutive unequal lengths with equal sums in this arithmetic. The smallest image has 271 elements. It selects the full first hold against one observation of the next phase. None of the candidate split positions receives priority.

We chose the two requirements with prior knowledge of 271. We use the resulting minimum only to compare the specified tests. In particular, determining the time direction does not imply the second requirement. Even at fixed price, requiring the transfer decision as well as the B decision gives a different answer.

## 1. Start, stop and alternative inputs

Use $O=\mathbb Z[j]$ with $\Phi_5(j)=0$, $\rho=j^2$ and $J=1+\rho$. Start with only $(1,-1,4,0)$ at X on a $2\times4$ torus with pairing bit zero. The scalar account is 36. The first transport leaves the material pair in place and sends $2J$ to CLK at X. The two half-differences are $1,J$. B1 fires. Starting immediately after this B, observe

$$
u=(\mathrm{CLK}+\mathrm{CORR})/2-1.
$$

The subtracted unit is one quarter of the launch CLK and the mean of the five distinct centres. The [41-cycle](ORBIT41.md) begins with $m$ copies of $\rho$ followed by $\rho^2$. Local alternation and the five outside rotations give $m=2\cdot5$. End the record at the first different centre. This is also the shortest endpoint lag for determining direction from the two centres at arbitrary phase. The shortest lag for whole rows is one less.

On separate copies replace only the launch CLK with $w$ satisfying $q(w)=q(4)=32$. The radiation sum may change. If $w$ is odd, it stays opposite the empty neighbour and its radiation half-difference with zero is nonintegral. If even, it gives $Jw/4$ after transport. Integrality requires $4\mid w$ since $J$ is a unit. Then $q(w/4)=2$, so $w/4=\pm j^i$ and B1 fires. Thus

$$
 A(w)=[\text{active B at X on tick one}]=[w\in\{\,\pm 4j^i\,\}].
$$

In the four-coefficient basis append a fifth zero. Twice the price is the sum of the ten squared pairwise differences. This gives the coefficient bound $\sqrt{2q}$ and shows directly that at price two, one slot differs by one from the other four equal slots. At price 32 there are 210 words, ten active.

## 2. All cuts and all finite images

Let a finite arithmetic label C on $O$ respect all common translations and multiplication by $J$. The zero class is an additive subgroup stable under $\rho=J-1$ and $j=\rho^3$, hence an ideal. Name labels by their quotient classes. Let $a$ run over every cut of the complete record into two nonempty parts of unequal lengths. Here $1\le a\le m$. Equal sums mean

$$
 C(a\rho)=C((m-a)\rho+\rho^2)
 \quad\Longleftrightarrow\quad C(\rho)=C(2a-m).
$$

Cancellation uses a unit. Write $r=2a-m$. Every class is now an integer multiple of the class of 1. Thus the entire code has the form $C(v)=v(r^3)\bmod n$ for a divisor $n>1$ of $\Phi_5(r)$. Conversely every such divisor supports the cut. Test each one by separating the ten active labels from the 200 silent inputs.

| Left length | $r$ | $\Phi_5(r)$ | All passing sizes |
|---:|---:|---:|---|
| 1 | −8 | 3641 | 3641 |
| 2 | −6 | 1111 | 1111 |
| 3 | −4 | 205 | none |
| 4 | −2 | 11 | none |
| 5 | 0 | 1 | none |
| 6 | 2 | 31 | none |
| 7 | 4 | 341 | 341 |
| 8 | 6 | 1555 | 1555 |
| 9 | 8 | 4681 | 4681 |
| 10 | 10 | 11111 | **271**, 11111 |

For example, at $r=10$ the smaller factor 41 reads $j=16$. The silent $4j+3j^2+2j^3$ has the label of 4. In fact every failing divisor has an odd word of price 32 sharing that label. Merely protecting the launch value 4 against words that stay opposite the empty neighbour yields the same minimum. Evaluation at $j=187\bmod271$ succeeds on the full bit. It separates 4 from every other word of price 32.

## 3. Controls

The [program](launch.py) also enumerates all translation- and $J$-compatible kernels by triangular lattice bases in order of increasing index. This second search uses the actual sums at each split, without substituting $r$. It covers 89 nontrivial kernels through the first successful index. Larger values below use the complete divisor test for the fixed end.

| Required observation | Minimum size |
|---|---:|
| Only the first B decision | 121 |
| First B and direction at the shortest centre lag | 121 |
| First B and some cut at the same length, with a free phase of origin | 121 |
| First B and some cut starting at the first hit, allowing an earlier end | 256 |
| Same, also distinguish a launch with CLK zero from the active launches | 271 |
| First B and a cut at the first change, fixed start | 271 |
| Also decide the first CLK transfer on every equal-price input | 1111 |
| First B and fixed cut window, replacing the price equality by $q(w)\le32$ | 4681 |

For the earlier end, reduction modulo four matches one copy with five identical copies and identifies 4 with zero. For the transfer test, $(-4,-4,-2,-4)$ and $(2,2,-1,-2)$ each cost 32 and both read 149 modulo 271. Both leave B idle. Only the first moves. The minimum for both decisions splits the record into lengths 2 and 9 and separates all 210 words. With an upper bound on price, $(2,3,1,1)$ costs 13 and reads 4 modulo 271 but gives no B. The new split has lengths 9 and 2. Only the launch alternatives vary in these controls. The time record still comes from the actual launch.

## 4. Why the sums cannot replace one another as physical inputs

At every cut the difference is $\Delta=(2a-m)\rho-\rho^2$. Modulo two this is nonzero. In particular, the winning sums $10\rho$ and $\rho^2$ behave differently opposite zero. Applying the same translation to both sums gives $4+\Delta$ and $4$. Only the second activates B. The first may fall outside the price shell. No cut here gives substitutability under arbitrary physical continuations.

H3 provides the initial activation and the next change of centre. Requiring the label sums to agree somewhere in the intervening record remains an observation rule. The comparison was explored with the target known. No autonomous act of selecting a modulus is inferred.

## Replay

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/launch.py --canon reproduce/h3-referenced-record/verify.py
~~~

The calculation uses Python 3.10+ with the standard library. It reconstructs the orbit, checks transport and collision against the reference implementation, and varies all 1811 CLK words of price at most 32.
