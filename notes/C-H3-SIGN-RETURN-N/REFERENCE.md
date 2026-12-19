# The sign of the change and the sign of the ordered comparison

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · prior exposure to 271 · [verifier](reference.py)**

[Two sign roles](OBSERVER.md) · [The two launches](ONE-RUN.md) · [The block calculation](ORBIT41.md) · [Receiver preparation](RECEIVER.md)

A receiver can retain the reference for a comparison in the present centre of two words. On the same sixty inputs we can ask **which sign changed** or **in which sense the ordered pair turned**. Each answer takes three values. Their product is the signed change of relative harmony $\Delta H=S\Omega$. Asking for both S and $\Delta H$ is equivalent to asking for both S and $\Omega$, since $S\Delta H=\Omega$. Their joint answer takes five values.

| Required on the code | Change S | $\Delta H$ | Turn $\Omega$ | S and $\Delta H$ | Exact pair |
|---|---:|---:|---:|---:|---:|
| Just the answer | 3 | 3 | 3 | 5 | 60 |
| Translations and common J | 16 | 41 | 41 | 61 | 61 |
| Translations and four centre comparisons | 41 | 41 | 123 | 123 | 123 |
| Translations, J and centre comparison | **41** | **41** | **271** | **271** | **271** |

The last row even holds with just **one** of the four comparisons. They come from a different, independently specified minimum-cost experiment. Equating its accumulated centre with the next centre is a hypothesis. It is essential. None of the answers measures the size of a physical memory installed by H3.

## 1. The earlier value is actually present

Use the one-site minimum launches that hit an initially empty neighbour Y immediately, at scalar account 56. At Y the first eight active events form four consecutive doublets. For the two simultaneous radiation words $w=CLK_Y,\ c=CORR_Y$, put
$$
v=(w+c)/2,\qquad f=(w-c)/2.
$$
Just before the first B of each doublet the pair is $(2v,0)$. Just after it the pair is $((1+G)v,(1-G)v)$, with $G=J$ or $I=J^{-1}$ depending on the launch. The second step restores $(2v,0)$. The intervening C leaves these two words alone. These facts follow from the [field formula](CLOCK.md) and are checked before and after the two B operations for all starts.

Thus the **current** centre is exactly the **initial** difference for this doublet. We compare the current f to that fixed origin at both positions. At the second position the answer is zero, even though the most recent B was active. The question is about the full displacement since entry.

With $\rho=j^2$, $J=1+\rho$, $K=1-\rho$, $L=KJ$ and $\mu=\{\pm j^a\}$, the complete set is
$$
(w,c)=((1+g)v,(1-g)v),\qquad
v\in K\mu\cup L\mu,\quad g\in\{1,J,I\}.
$$
There are twenty possibilities for v and all three choices occur at every v. The initial launch gain is unrecoverable at $g=1$ from these two words alone.

Write $\ell(x)=-\sum i x_i\bmod5$ for the first digit after the constant. Here v and f are divisible by $\pi=1-j$ exactly once. Read either through $z(x)$ mapping $\ell(x)=1,2,4,3$ to $1,\mathrm i,-1,-\mathrm i$. This is a sign reading after removing one common zero digit. The previous reference is $z(v)$, the present value $z(f)$. Let $\chi(1)=\chi(4)=1$, $\chi(2)=\chi(3)=-1$ and $\chi(0)=0$.

$$
\begin{aligned}
\Omega&=\operatorname{Im}\big(z(f)\overline{z(v)}\big)
 =\begin{cases}+1&g=J,\\-1&g=I,\\0&g=1,\end{cases}\\
S&=\operatorname{Im}\big(z(f)z(v)\big)
  =\chi(\ell(v))\,\Omega
  =\boxed{\chi(\ell(c))}.
\end{aligned}
$$

Indeed $[J]=2$, $[I]=3$ at $\pi$. The two nonzero coefficients $1-J=-\rho$ and $1-I=\rho I$ have quadratic characters $+1,-1$. At $g=1$ the current CORR is zero. Equivalently, for the two sign positions $x=q+r,\ y=q-r$ associated to $z=q+\mathrm i r$, S tells which position flipped between the two cuts. Exchanging the cuts preserves S and negates $\Omega$. An ordered turn presupposes an order of the two cuts.

**A known balanced start is an important exception.** If the reference is always imaginary, $S=-\Omega$. If it is always real, $S=\Omega$. The separation in the table requires the **same** code on both types of start. Section 4 gives the exact restricted minimum.

The first formula identifies the turn by the gain. The second shows why **the current CORR alone** suffices for the change. For instance $(K+L,K-L)$ and $(2L,0)$ have the same f and different answers to both questions. A code insensitive to adding the same arbitrary word to both entries cannot solve either problem.

## 2. The required continuation and a single comparison

A code is a total map on $O^2$, $O=\mathbb Z[j]$. Every translation by an element of $O^2$ must act deterministically on codes. Where indicated, multiplication of both inputs by J must do the same. Only the sixty attained inputs require a prescribed answer. We minimize the size of the image over the full domain, allowing any decoder and any names for the labels.

All translations include their inverses. Hence equality of labels is equality modulo an additive subgroup. Take the origin label as zero and write M for the resulting finite abelian quotient. Common J makes it an O-module since $j=(J-1)^3$. Write $C(x)$ for the image of $(x,x)$, a pure common-centre input.

The other experiment is the [least one-run preparation with opposite pasts and full local returns](ONE-RUN.md). It has four active blocks of common length m and one singleton. The centre after subtracting the mean of the five distinct centres equals $u_k=\rho^k$ on block k and $u_5=1$ at the singleton. Ask that the accumulated input on a full block can stand in for the first input of the next block, **as a common reference**. In symbols we require
$$
\boxed{ C(m u_k)=C(u_{k+1})\qquad (1\le k\le4). }
$$
The block length comes from the orbit. We do not constrain the difference channel. The common inputs above are arithmetic probes, not claims of extra physical events. We specify the active blocks because the singleton has no active B. Extending the comparison to the singleton is tested below.

By the [block calculation](ORBIT41.md), $m=10$. Under translations alone the four discrepancies generate $(m-\rho)O$ since the four $u_k$ form an integral basis. With common J any one discrepancy generates that same ideal because $u_k$ is a unit. In either case the image of C is a quotient of
$$
O/(m-\rho)\simeq \mathbb Z/(1+m+m^2+m^3+m^4).
$$
The integer is $11\,111=41\cdot271$ with both factors prime. The displayed pair of different answers at a common f proves $C(O)\ne0$. In particular **every code of size below 271 that passes this comparison and solves either task has a centre subgroup of order 41.** On that subgroup $\rho=10$ and $j=10^3=16\bmod41$.

## 3. Why the marked 41 works for S and fails for the turn

Use the evaluation $j=16\bmod41$. A code of size 41 preserving the stated arithmetic acts, up to a renaming, as $a w(16)+b c(16)$. There are 42 projective directions. The single successful direction for S is $c(16)$, with 31 occupied values. To see sufficiency, write $U$ for the group of signed phases in this field. Its size is ten. The three nonzero cosets for c lie in $K U$, $KJU$ and $K I U$. The first has $S=-1$, the other two $S=1$, as follows directly from $\ell(K)=2$ and $\ell(L)=4$. The zero value reads zero. The [enumeration](reference.py) checks uniqueness.

For $\Omega$ we must distinguish the three gains. Set $V=K(U\cup JU)$, of size twenty. The images of the three groups are
$$
\big(a(1+g)+b(1-g)\big)V,\qquad g=1,J,I .
$$
Each nonzero multiplier gives twenty values. Three such sets cannot be disjoint in a field with forty nonzero elements. If one multiplier vanishes the other two still intersect.

* Killing $g=1$ gives $a=0$. The two remaining multipliers have ratio $-I$, and $V$ intersects $-IV$.
* Killing $g=J$ leaves ratio $1+I=16\in U$ between the I and 1 groups.
* Killing $g=I$ leaves ratio $1+J=12\in JU$ between the J and 1 groups.

This proves the obstruction. It depends on the marked root. For example $w(10)+8c(10)\bmod41$ separates the gains when the block comparison is dropped.

**Larger images below 271 cannot repair the failure.** The abelian group M would have size $41s$ for $1\le s\le6$. Its part of order 41 is exactly the image of C. Its other part is an O-module of size s. A nonzero simple factor this small can only be $\mathbb F_5$ with $j=1$. Indeed in characteristic two or three a nontrivial fifth root first occurs in degree four. Thus the only possible extra size is five. All sixty inputs have both coordinates divisible by $\pi$, so such a factor adds no distinction on them.

At the other prime put $j=10^3=187\bmod271$. The explicit form
$$
\boxed{P(w,c)=w(187)+100\,c(187)\pmod{271}}
$$
is the evaluation of $w+\rho^2 c$. It passes the centre comparison and separates **all sixty** inputs. The verifier computes all 272 directions, of which 188 decide $\Omega$ and 186 recover the complete pair. The same form at the 41 factor gives $w(16)+18c(16)$, the code for [all 41 positions of the smaller orbit](ORBIT41.md). That smaller orbit uses only forty active inputs. There is no conflict with the impossibility over the larger family.

Each separate binary question “is the gain this one?” has three successful directions at the marked 41. One shared arithmetic label deciding all three is a stricter demand. No lower bound of 271 applies to one yes/no test.

### Why five joint answers force all sixty inputs apart at the minimum

Put $H(z)=1$ for imaginary z and zero for real z. A direct multiplication gives
$$
\Delta H=H(z(f))-H(z(v))=S\Omega .
$$
Exchanging the two roles changes the signs of both S and $\Omega$, so it preserves $\Delta H$. The pair with common f in section 1 has different $\Delta H$ as well. At the marked 41 exactly two directions suffice for $\Delta H$ alone, namely $w+18c$ and $w+35c$ evaluated at 16. Neither is the direction c forced by S. One of them is also the complete clock of [the 41-cycle](ORBIT41.md).

For a linear code into a field of characteristic other than two or five with j of order five, consider the images of the three gain groups. They are scalar multiples of $K(U\cup JU)$ for the group U of ten signed phases. A decoder of the joint answer must distinguish the gains, since it can recover $\Omega$. Within the J and I groups it must also distinguish the two cosets by S. Hence J is outside U and neither opening multiplier can vanish. The multiplier for gain one cannot vanish either. That would mean using c alone, which makes the two opening groups intersect at $KU$ up to the common scale. All three nonzero multipliers therefore give disjoint sets of size twenty. **Any such field code for the five joint answers is injective on the full sixty-pair input.** At either prime minimum in the table this applies to every minimizing kernel. With translations alone the witness below is injective, while its lower bound already follows from $\Omega$.

## 4. Removing the assumptions

### Restrict the initial reference to one type

Keep the centre comparison, all translations and J. If v ranges only over $K\mu$ (balanced start) or only over $L\mu$ (real start), the least size for **either** sign is **31**. Below 41 the centre must vanish. Every code then factors through $w-c=2f$. At sizes five and sixteen this word vanishes in the respective simple fields. At eleven the signed phases fill the nonzero field, so the gains overlap. At 25 the only possible surviving digit is proportional to $\ell(2f)$. Multiplying v by J or I gives the same set of digits as the sign varies. These are all possible smaller sizes by the simple-factor argument below. At 31 take $j=2$ and evaluate $w-c$. The three sets of signed phases multiplied by $1,J,I$ are disjoint cosets since J has order three modulo the signed phases. All thirty nonzero residues occur. This code forgets **every** common centre. If the centre must additionally retain some nonzero input, the lower bound becomes 41 and the preceding CORR code attains it.

### Drop the block comparison, retain J

The only possible nontrivial module sizes up through 41 are $5,11,16,25,31,41$ by [the simple-factor argument](EVENT-CODES.md). At five all the inputs vanish. At 25 the image of $\pi M$ is zero or a line of order five. Each gain group can then produce only zero or all four nonzero values on that line, so three disjoint supports are impossible.

The finite check covers all directions over the fields of sizes 11, 16, 31 and 41, including every choice of root. At 11 neither sign can be recovered. At 16, CORR modulo two suffices for S. For $\Omega$ nothing succeeds through 31. At 41 the two solutions are $w(10)+8c(10)$ and $w(18)+20c(18)$. Neither root is 16. For $\Delta H$ the index-25 digit test and the smaller fields all fail, while ten directions at 41 work. There is no joint direction at 41. Between 41 and 61 the only additional possible module size is $5\cdot11$, whose factor of order five vanishes on the inputs. At 61 the direction $w(9)+6c(9)$ separates the sixty pairs. Fourteen directions work in total there.

### Drop J, retain all four block comparisons

At size 41 normalize the centre image by a choice of generator. Every additive reading is then
$$
v(16)+a_0 f_0+a_1 f_1+a_2 f_2+a_3 f_3\bmod41
$$
on our pairs, where $f_i$ are **integral power-basis coefficients**. Each pair of inputs with different turns forbids the affine hyperplane on which their labels coincide. The union of these hyperplanes covers all $41^4=2\,825\,761$ choices. The verifier fixes the first two coefficients and unions bit masks on the last two, using the actual sixty inputs.

At size 82 the extra component of order two kills the common centre. Each input has $w\equiv c\bmod2$ so it also vanishes on the sixty pairs. At size $3\cdot41=123$ one can take
$$
\big(v(16)-f_0+f_1-2f_2\bmod41,\quad f_0\bmod3\big).
$$
All sixty labels are distinct. For arbitrary input words define the halves by modular division by two in each component. Both components are additive and the common-centre comparisons hold. This proves the third row of the table.

### Extend the comparison to the singleton

The extra discrepancy $1-\rho$ has norm five, coprime to $11\,111$. Its multiples in O would force the entire centre subgroup to vanish. Both signs then fail by the common-f example in section 1. This control concerns the O-module version.

### Keep only the raw answer

Without arithmetic constraints there are three answers for either sign and five for both together. The number 271 also counts [ordered two-time windows of CLK](RECEIVER.md) in a different question. The same formula $w+\rho^2c$ applied to those windows gives only 131 different residues modulo 271, with 40 residues carrying incompatible answers. The two occurrences of 271 do not furnish an encoding of one by the other.

A [further selection experiment](SELECTION.md) permits two counts to be chosen from equality of local rows and finds separate return quotients. The marked 31 used there suffices for S on the full family under its eight-count comparison. In section 4 the example of size 31 uses only one initial type and forgets the whole centre. These are different codes and different questions.

## Replay

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/reference.py --all --canon reproduce/h3-referenced-record/verify.py
~~~

The proof specifies the role of the reference, the preparation family, the allowed updates and the extra comparison. It does not derive the comparison from equality of the measured words. The smaller orbit and the larger receiver have different costs and boundary conditions. A physical reason for using the same arithmetic reference on both is an open question.
