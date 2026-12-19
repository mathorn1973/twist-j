# Two signs of one active B

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · [verification](observer.py)**

Inside a single active [H3 collision](https://github.com/mathorn1973/twist-j/blob/fa807cea2a5ebf4053099dbc54c0878595465a00/canon/CANON.md#L18578-L18613), knowing the square of a change leaves two binary choices in the ordered radiation half-differences. The two choices are realized on the [minimum-cost family](RECEIVER.md). One changes the orientation of the signed word. The other changes the branch at fixed signed word.

## 1. All active transitions with a prescribed change

Write $f=(CLK-CORR)/2$ immediately before B, g for the same quantity immediately after B and $\delta$ for the signed increment of CORR across B. Since B keeps the radiation sum fixed, $\delta=f-g$. Put $\rho=j^2$, $J=1+\rho$, $I=J^{-1}$ and $r=\bar\rho\delta$. Directly
$$
J-1=J/\bar J=\rho .
$$
For each nonzero $\delta$ the following list is exhaustive.

| Branch | Law | Ordered pair $(f,g)$ | $f+g$ |
|---|---|---|---|
| 1 | $g=If$ | $(Jr,r)$ | $(1+J)r$ |
| 2 | $g=Jf$ | $(-r,-Jr)$ | $-(1+J)r$ |

Indeed the first equation gives $\delta=\rho g$ and the second $\delta=-\rho f$. Conversely choose the material half-difference r for the first input and $Jr$ for the second. Both guards hold with zero centres. This is a local existence statement. Neither the common centres nor the material phase follow from the radiation difference.

Negating both f and g reverses the sign of $\delta$ and preserves the branch. Swapping f and g reverses both. Their composition $(f,g)\mapsto(-g,-f)$ changes only the branch. These involutions commute. In the integral domain O the two roots of a nonzero attained $\delta^2$ are exactly $\delta,-\delta$. Its four ordered pairs are distinct since $J\ne\pm1$. **Given the signed increment**, one binary choice remains. It can be resolved by the sign in the last column.

## 2. Which product sees which sign?

The symmetric product and the product with one conjugation are
$$
gf=J\bar\rho^2\delta^2,\qquad
g\bar f=\begin{cases}\bar J h(\delta)&\text{branch 1},\\
J h(\delta)&\text{branch 2}.\end{cases}
$$
The first recovers the square. It is blind to both involutions. The second distinguishes the branch even without a supplied norm, since
$$
\frac{g\bar f}{f\bar g}=
\begin{cases}\bar\rho&\text{branch 1},\\
\rho&\text{branch 2}.\end{cases}
$$
Both products survive a common sign reversal. Even taken together they cannot recover the last sign. A covariant choice of a signed root from these invariant data would have to equal its negative on every active pair.

Also $J+\bar J=h(J)=T$. The two cross terms add to $T h(\delta)$ and $\{h(f),h(g)\}=\{h(\delta),T h(\delta)\}$. In particular $h(\delta)=h(g)$ precisely in branch 1. Equality of the scalar costs $q(\delta)=q(g)$ can also occur in branch 2. For example $q(K)=q(JK)=5$ with $K=1-\rho$. H3 already uses Hermitian tests. These identities do not derive a probability assignment.

The two cuts in this section bracket **one B**. Two successive full-tick samples generally have an intervening transport. The [named-sign detector](OBSERVER.md) and the [time order of CLK histories](RETURN.md) have other observation contracts.

An alternative branch reading uses the [third relative digit](DEPTH.md) of the post-B half-differences. It yields an all-pairs expression on coefficients, with a sharp two-digit obstruction.

## 3. What actually occurs

In the [active table](RECEIVER.md) $u_k=1-\rho^k$ runs through $K,JK$ and their phase multiples for $k=1,\ldots,4$. The odd signed increment is $\beta(1-G)u_k$ and the even one its opposite. Since $1-J=-\rho$ and $1-I=\rho I$, the possible nonzero changes form the three disjoint orbits
$$
\mu_{10} IK,\qquad \mu_{10} K,\qquad \mu_{10} JK .
$$
Their Hermitian values are distinct. Each change occurs with both branches because the even partner reverses the change and the launch family contains the opposite common phase. The counts are therefore

| Observable on active cuts | Values |
|---|---:|
| $h(\delta)$ | 3 |
| $\delta^2$ | 15 |
| $\delta$ | 30 |
| Branch together with $\delta$ | 60 |

The idle answer contributes one more. This gives $61=1+15\cdot2\cdot2$ without a field-size assumption. The scalar equality $q(\delta)=q(J\delta)$ occurs on exactly the ten members of $\mu_{10}K$ in this domain.

### When does the same alphabet bound another experiment?

Suppose the material half-difference of an active B, both before and after that B, has Hermitian value in
$$
\{T^e h(K):-1\le e\le2\}.
$$
Then the two values are $h(\delta),T h(\delta)$ by the swap of the two accounts and the identities above. They occupy successive levels, so $h(\delta)=T^e h(K)$ for $e=-1,0,1$. Conversely each of these lower levels occurs in the launch family.

To get the exact possible words, reduce modulo $(K)$. The quotient is $\mathbb F_5$ with $j=1$ and conjugation acts trivially. Hence $\delta\bar\delta=0$ there implies $K\mid\delta$. The word $\delta/(J^e K)$ is integral and has Hermitian value 1. Its scalar cost is 2, whose entire shell consists of the ten signed phases. Thus the three orbits bound every experiment meeting this hypothesis. Whether it realizes all orientations and both branches requires a separate check.

There is a second occurrence of this alphabet as the [loss on the thirty windows needed to restore time order](RETURN.md).

Run `python3 -B observer.py` in this directory. It recovers each pre-B row by the H3 involution and checks all products, all four partners and the three exact orbits. The [exhaustive command](OBSERVER.md) also checks the public implementation. The count concerns all launches together. No claim about a freely selectable branch follows.
