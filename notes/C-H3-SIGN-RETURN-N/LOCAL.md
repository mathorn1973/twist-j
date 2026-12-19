# A sign pair already transported by H3

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378)**

[H3 v121](https://github.com/mathorn1973/twist-j/blob/fa807cea2a5ebf4053099dbc54c0878595465a00/canon/CANON.md#L18578-L18613) · [Exact checks](local.py) · [Minimum costs](MINIMUM.md) · [Two products](OBSERVER.md)

Two material outputs can agree exactly while their last balanced orientations are opposite. In the smallest active example the radiation carries precisely the missing distinction and B uses it again. The whole orbit has period two. Even its complete record cannot orient time. [A moving example](MINIMUM.md) separates these questions with one additional nonzero centre.

## 1. Two actual rows

On a $2\times2$ torus occupy two vertical neighbours with the following rows. Leave both other sites empty. Both initial matchings work.

| Before | Local branch | After |
|---|---:|---|
| $(J,-J,1,-1)$ | 2 | $(1,-1,J,-J)$ |
| $(I,-I,1,-1)$ | 1 | $(1,-1,I,-I)$ |

Here $J=1+j^2$ and $I=J^{-1}$. The material contacts are blocked because $J-I$ is odd. Equal CLK words stay equal. Each CORR meets a blank and is odd. B then gives the table. On the next tick the J and I words still cannot mix. Both local maps undo the change. Either occupied row also works alone on any even torus. This costs 10 per occupied site.

Define $d_0$ as the first residue of the material half-difference, namely $(r0-r2)/2$ in $O/(1-j)=\mathbb F_5$. In the table $d_0$ goes from 2 or 3 to 1. Write the four nonzero values $1,2,4,3$ in that order as $1,\mathrm i,-1,-\mathrm i$. The two transitions are
$$
+\mathrm i\longrightarrow 1,\qquad -\mathrm i\longrightarrow 1.
$$
For $z=q+\mathrm i r=(x+y)/2+\mathrm i(x-y)/2$ the past balanced orientations have $r=\pm1$. Both present readings have $q'=1$. Thus $S=rq'$ is respectively $+1,-1$. Looking at the current material row alone loses one bit. The radiation pair has exactly the earlier material words in this example. It supplies that bit and is used by the next resonance test.

For a single occupied site the two alternatives have the same scalar account and different Hermitian accounts. Putting both on one board as above displays them in one history. This is a statement about a projection of existing rails. The signs x and y are functions of a row.

## 2. A normal form valid on every torus

For a word $w=\sum w_k j^k$ put $[w]=\sum w_k\bmod5$. Since $K=1-j^2$ generates the same ideal as $1-j$, C never changes any of the four residues at a site. Write $m,a$ for the two residue centres and $d_0,f_0$ for the two residue half-differences. These are defined even when the integral guard fails, because 2 is invertible modulo five. Both substeps preserve $m,a$. An active B requires $d_0^2+f_0^2=0$ since conjugation is trivial in this quotient and $[J\bar J]=4$. The complete changes are

| Operation | $d_0'$ | $f_0'$ |
|---|---|---|
| C or idle B | $d_0$ | $f_0$ |
| B1 | $2d_0$ | $3f_0$ |
| B2 | $3d_0$ | $2f_0$ |

Consequently $d_0 f_0$ is fixed. At a site with $d_0\ne0$ the residue can never become zero. Its label z obeys
$$
z'=\mathrm i^{\nu}z,\qquad
\nu=[B1]-[B2]\ \text{at this site}.
$$
The residue ring used here is forced if all possible transports must be forgotten, as shown below. Identifying its generator 2 with $+\mathrm i$ fixes a direction convention.

The real signs $x=\operatorname{Re} z+\operatorname{Im}z$ and $y=\operatorname{Re} z-\operatorname{Im}z$ give $p=xy$, the sign represented by $d_0^2=\pm1$ modulo five. For one whole tick,
$$
\boxed{
\Omega=\operatorname{Im}(z'\bar z)=\nu,\qquad
S=\operatorname{Im}(z'z)=p\nu,\qquad
S\Omega=H'-H,\quad H=(1-p)/2.}
$$
During a hit exactly one of these two signs changes. The square $p$ counts the parity of hits relative to its initial value. Both branches reverse it. No transport advances it. Over several ticks the ratio of z values retains the signed branch count modulo four. The post-B row also determines the immediately preceding label without an external history. Apply the B involution to that row and read its residue, since the intervening C left that residue unchanged.

The cost-30 [two-tick test](README.md#2-a-preparation-that-distinguishes-all-the-signs-needed-for-one-test) gives a separate use of the orientation. After the first B, X has material words $(\pm J,\mp J)$, so the two signs give $z_X=\pm\mathrm i$. With the same other inputs the next transport gives at Y a material half-difference L or zero. One case activates B2 there and the other is idle. The first example held a past bit on another pair. This example lets a later contact respond differently to opposite values of the bit.

## 3. Why a local autonomous reading must pass through these residues

Use **all** configurations, without a fixed energy shell, on any fixed even torus. Let a label depend only on the four current words at a site. Give C an arbitrary deterministic update of that label without access to the neighbours. Give B updates according to one of the three choices below. For a step type required only on some rows, require agreement of outputs whenever the same label actually undergoes that type. Predicting which type will occur is a stronger demand. The label need not be additive or polynomial and no rule is initially required to act as the identity.

For any two words x and $x+Ku$ the partner $x+2u$ makes C send the first to the second. Every coordinate of the partner rows can be chosen independently, even if several rails meet the same site. C can also leave x fixed. Hence every row in the residue class is attainable from one input. They must all have the same label. C acts identically on the resulting classes. This argument still works when a changed transport and an unchanged one have separate instructions. Use a common third input in the same residue class, different from both targets in every coordinate. The same argument works on the subspace $r2=-r0$ with the partner's first two entries constrained accordingly.

For fixed centres there are 25 pairs $(d_0,f_0)$. Sixteen do not satisfy the resonance congruence and the zero pair is fixed on reduction. The eight remaining pairs have $d_0\ne0$, $f_0=\pm2d_0$. Each permits **both** branches on suitable integral lifts. Choose a nonzero material difference d of residue $d_0$, and take $f=\pm Jd$ or $f=\pm Id$ with the appropriate sign. Choose integral centres with the desired residues and reconstruct the four words. Every residue row also permits an idle lift by making a difference odd, for example by adding 5 to one entry of an even pair. On the subspace $r2=-r0$ use the radiation pair for this lift.

Let $U(d_0,f_0)=(2d_0,3f_0)$. The other action is $U^{-1}=-U$, and $U^2=-1$. There are two four-cycles on the eight nonzero resonant pairs.

| What the B update is given | Finest partition on those eight | Total per centre pair | Possible labels at one site |
|---|---|---:|---:|
| Idle, B1 or B2 | all eight | 25 | 625 |
| Idle or active | identify each pair with its negative | 21 | 525 |
| Only that B is invoked | each four-cycle collapses | 19 | 475 |

In the middle row both possible active images of the same residue row must agree as labels. These are exactly opposite pairs, and the quotient admits a single active update. In the last row the idle lift forces that update to fix the starting class as well. The remaining 17 fixed pairs and 25 choices of centres give the totals. For $r2=-r0$ only five centre pairs are available, giving 125, 105 and 95. These maxima count local values over all configurations, not lengths of one trajectory.

If a single autonomous map is required only across **whole ticks**, with no B input, the maximum is still 475. Indeed $D(B(w))$ for a local label D must be constant in w on every residue class by freedom of C. Call that value $R([w])$. Autonomy at inputs $B(w)$ gives $R([B(w)])=F(R([w]))$. An idle lift forces F to fix every R value. Thus R identifies each U orbit and $D(B(w))=R([B(w)])$. Since B is onto, D is exactly a coarsening of the last partition. No such whole-tick label advances anywhere on the unrestricted domain.

[The third-digit test](DEPTH.md) makes the two material outputs agree while matching the first two digits of **all four** words. It also shows how the next digit of a known active row recovers the branch.

## 4. Scope

A site initially blank retains four zero residues forever. Its active collisions may be nonzero in O and invisible here. The [four-state receiver cycle](EVENTS.md) uses the next digit on a restricted family and samples at hits. It is not a counterexample to the all-configuration result. A source with nonzero material residue already has a branch-sensitive four-state reading without restricting the orbit. These are different local mechanisms.

Run `python3 -B local.py` here, or use the following command at the repository root.

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/local.py --canon reproduce/h3-referenced-record/verify.py
~~~

The program realizes both integral active lifts at every eligible residue state, constructs idle lifts, checks all three finite partitions and replays the two examples. The all-configuration upper bound uses the explicit partner construction. [Minimum costs and direct enumeration](MINIMUM.md) give the sharp boundaries for a moving record.
