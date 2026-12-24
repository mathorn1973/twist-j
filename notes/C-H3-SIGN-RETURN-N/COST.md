# How much does an exact cancellation test cost?

**NON-CANONICAL · L1 · companion to [A local sign and a five-state return](README.md)**

## The interface being minimized

On any finite even H3 torus, take two distinct vertically adjacent sites X and Y paired by the second C. Specify the cut immediately before the first B. This is equivalent to giving initial data by reversing the first C, with the same account. The following restrictions define the family.

* Both inputs have the same field except for the sign of a nonzero material half-difference $x\in O$ at X. Its material center is fixed. At Y the material half-difference $w$ belongs to $O$. Other sites and centers may vary across preparations but are common to the two trials.
* The first B is active at X and idle at Y. Its branch at X is common to both signs since the tests see $h(x)$. Other sites may act. In the next C both material rails between X and Y are admitted. Radiation may travel from any allowed partner.
* The negative sign gives zero material half-difference at Y just after this C. The positive sign must make the immediately following B at Y active. We impose no preferred sign, phase, branch, scalar threshold or period beyond these requirements.

This is a two-trial question. It does not minimize over other geometries, longer waiting times, blocked material comparisons, or a supplied readout of arbitrary words.

## 1. The two gains

Write $y=gx$ after the first B at X on the positive trial, with $g=J$ or $I$. The radiation difference at X then has Hermitian value $h(x)$ in half-difference units. At Y the two material outputs in the same units are
$$
d_Y^\pm=(Jw\pm Ky)/2 .
$$
Consequently $w=IKy$ and $d_Y^+=Ky=Jw$. The radiation half-difference $f$ required at this second B has $h(f)=h(rJw)$ with $r=J$ for branch 1 or $I$ for branch 2. The second B on the negative trial is necessarily idle.

Write $q(a)=(5\sum a_i^2-(\sum a_i)^2)/2$ on the four integral coefficients. If $q(a)\le n$, then $\sum a_i^2\le2n$. The total material cost is at least $2(q(y)+q(w))$ after the first B. Radiation is separately conserved by the intervening C. Its cost is at least $2q(x)$ on one side and $2q(rJw)$ on the other. Thus
$$
Q\ \ge\ 2\big(q(y)+q(w)+\max(q(x),q(rJw))\big).
$$

For $Q\le30$ it suffices to consider $q(y)\le15$. The finite enumeration in [check.py](check.py) loops through $[-5,5]^4$ and both gains at each of the two contacts. Exactly these entries survive the bound, each up to the ten signed phases $e=\pm j^m$.

| $g$ | $r$ | $x$ | $y$ | $w$ | bound |
|---|---|---|---|---|---:|
| $J$ | $I$ | $e$ | $Je$ | $Ke$ | 26 |
| $I$ | $I$ | $J^2 e$ | $Je$ | $Ke$ | 30 |

In particular the material cost is at least 16 and the radiation difference at Y requires $h(f)=h(K)$. All words of that Hermitian value are $K$ times a signed phase. One can check this in the ball $q\le5$ since $q$ is the real-field trace of $h$. Its cost-five shell consists of signed phases times either $K$ or $L$, with distinct Hermitian values.

## 2. Paying for the radiation arriving at Y

The following enumeration works backwards through the actual edges and tracks the scalar account at each step. At the cut just before the second B write the radiation words at Y as $z+f,z-f$. They cost $2q(z)+10$. The remaining radiation budget is at most $4-2q(z)$. Only four other radiation words can affect the two sites in the inverse C. They are CLK and CORR at X, and the two horizontal CORR partners of X and Y. These four slots are distinct on every allowed torus, including width two. All remote words have nonnegative cost.

For each $f$ and $q(z)\le2$ enumerate those four words under the remaining budget and reverse the three C edges (one vertical and two horizontal). Require an integral radiation half-difference $f_X$ at X just after the first B with $h(f_X)=h(x)$. No other constraints are needed to get the following necessary list. The horizontal partners are zero after the reverse calculation. Write $v$ for any signed phase.

| Minimum total | radiation at X after first B | radiation at Y after first B | $f$ at second B | choices |
|---:|---|---|---|---:|
| 29 | $(2v,0)$ | $(0,-Kv)$ | $Kv$ | 10 |
| 30 | $(v,-v)$ | $(f,-f)$ | any signed phase times $K$ | 100 |

For a short check of the bound, the individual positive costs below five are 2 and 3. A cost-two word is a signed phase. Neither a phase nor zero has the parity of $K$ times a phase. If $q(z)=2$, all four outside words vanish and both Y words have odd parity, so X could not have supplied a nonzero difference. If $z=0$, changing a Y word requires an outside partner of the same parity, of cost at least three. Without that change X needs at least four units in addition to the ten at Y. When an outside partner costs three there is no budget for any other outside word. A horizontal partner alone cannot supply X. Thus only the vertical transfer from X can lower the cost below 30. The enumerator also checks all inverse outputs and the equality cases.

In both rows $f_X=v$, excluding the $g=I$ line above. The material centers vanish because a nonzero integral center would add at least four. A positive-cost extra word would cost at least two. At 29 the total radiation sum is $(2-K)v=Jv\ne0$. The first B and C preserve that sum. At 30 it vanishes. This also proves that among the stated tests of cost at most 30 the bright output is always $Le$ and the receiving branch is always B2. The condition requiring cancellation was chosen as part of the question.

## 3. Exact witnesses

At 29 take the field just before the first B to be
$$
X=(x,-x,1+J,1-J),\qquad Y=(K,-K,0,-K)
$$
and leave all other sites empty on the $2\times2$ torus. The first C leaves this field unchanged for $x\in\{\pm j^m\}$. At Y the first radiation difference is odd, so B there is idle. X produces $(2,0)$ on the radiation rails. The second C transports the CLK pair $(2,0)$ to $(J,K)$, giving exactly $f=K$ at Y. Its branch 2 occurs precisely for $x=1$. The full return periods are 14 for the selected input and 6 for the other nine.

At 30 use the preparation in [section 2](README.md#2-a-preparation-that-distinguishes-all-the-signs-needed-for-one-test). Global common signed phases in each sector can be removed independently since they commute with H3. The two signs of the relative radiation reference are tested separately. These witnesses establish the minima with no unused allowance. They do not show that a single localized seed produces either initial comparison unaided.
