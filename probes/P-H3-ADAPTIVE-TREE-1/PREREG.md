# P-H3-ADAPTIVE-TREE-1

[Claim #2416](https://github.com/mathorn1973/twist-j/issues/2416) · L1 · public proof audit. NON-CANONICAL. The
statement, the times and the examples below were known before this pin. See
section 4.

## 1. Equation and proposed results

Use the unchanged [integer H3 law and accounts](https://github.com/mathorn1973/twist-j/blob/canon-v124/canon/CANON.md?plain=1#L18574-L18612).
Write $O=\mathbb Z[j]$, $\rho=j^2$, $J=1+\rho$, $I=J^{-1}$,
$\varphi=-(j^2+j^3)$, $h(x)=x\bar x$. A cell is (r0, r2, CLK, CORR), written
$(a,b,c,w)$. The words $a,b,c$ meet along columns, $w$ along rows. Tick $n$
uses the matching bit $p+n-1$ modulo 2. A word is given by its coefficients of
$1,j,j^2,j^3$, its *parity* by these coefficients modulo two. C changes a
matched pair only if the two parities agree and the words differ. B can act
only if $a,b$ have equal parity and $c,w$ have equal parity.

"Measurement" means an active B at a prepared cell. The orientation of its left
pair, prepared in advance, selects the branch, and the word written records
which one. No laboratory meaning is implied.

### Theorem

For every integer $D\ge0$ there are a finite even torus and a family of
initial H3 states with **initial bit 0**, indexed by $2^{D+1}-1$ independent
signs. The signs are prepared at different cells, the nodes of a binary tree
of depth $D$. In every run:

1. Exactly $D+1$ signs are measured, along one path from the root. The sign
   found at an internal node decides **which of its two children is measured
   next**. No other node moves at all.
2. From the last write on there are exactly nine consecutive states in which
   all $D+1$ answers are present. They can be read from one state, without the
   tick, by one local rule applied to $c$ and $w$ of any cell: $h=1$ means plus
   and $h=8+7\varphi$ means minus. No other cell shows either value.
3. The complete state including the bit first returns after
$$
P=10+\sum_{\text{used edges}}(8m+2[d=-]),
$$
   where $m$ is the length of the edge. There are $2(D+1)$ active B
   per period.
4. The choice is carried by the one word $S_d$ which the measurement sends
   out. If $S_d$ alone is replaced by $S_{-d}$ directly after the write, the
   next measurement takes place at the other child. If it is replaced by zero,
   the state returns after ten ticks and no B acts again.
5. All preparations of one depth have equal accounts and equal $h$ at each
   position.

**The bit is needed.** With initial bit 1 and answer plus at the root, or with
$D=0$, the state returns after two ticks and no second node is measured.

Each depth has its own torus, whose size grows with $D$. The answers are held
for a bounded time and then released.

### The preparation

$$
\begin{aligned}
V&=(0,-2,-1,0),&A&=(J+I)V=(0,-2,1,1),&B_0&=(I-J)V=(-2,0,1,3),\\
L&=(0,-1,-1,1),&O_*&=L-2V=(0,3,1,1),&G&=\bigl((1,1,1,-1),(1,1,0,0)\bigr).
\end{aligned}
$$

Nodes at depth $n$ send along rows on $w$ for even $n$ and along columns on $c$
for odd $n$. The other of the two rails is the input. Write right words as
(input, output) and multiplied by $(-1)^n$. For odd $n$ this replaces $(c,w)$
by $(-w,-c)$: the half-difference is kept and the centre is negated, so B
commutes with the change, and C commutes with a common sign.

A node with sign $d$ holds $a=A$, $b=dB_0$, output $O_*$, and at the root the
input $L$. The cell at relative position $(2,2)$ holds $b=-dB_0$. Let $T$ be the
tick at which the node would be measured. The vertical neighbour matched with
the node at $T+1$ holds $G$ on $(a,b)$, the opposite one holds zero there.

Two paths leave an internal node, the plus path in the direction matched at
$T+1$ and the minus path opposite. The path $d$ has $m$ edges, $m$ odd, and
carries at distances $1,\ldots,m$ alternately $W_d,W'_d$, starting with $W_d$.
The last of these places is the input of the child.

| $d$ | $R_d$ | $S_d$ | $W_d$ | $W'_d$ |
|---|---|---|---|---|
| + | (1,0,0,0) | (−1,2,0,2) | (1,−4,−4,−2) | (−2,7,5,3) |
| − | (−1,0,1,3) | (1,2,−1,−1) | (5,8,7,1) | (−4,−5,−7,−3) |

Put $E(j)=0$ for $j\le0$. For $j>0$ let $m_d(j)$ be the least integer
$\ge E(j-2)+5$ with $m_+\equiv5$, $m_-\equiv1$ modulo 10, and
$E(j)=\max_dm_d(j)+E(j-2)$. A node with $j$ levels below it uses $m_d(j)$.

### Proof

**Write.** With right pair $(L,O_*)$ the half-gaps are $f=V$ and $d_L=JV$ for
plus, $IV$ for minus. Hence B2 acts for plus and B1 for minus, the left
half-gap becomes $IV$ or $JV$, and the right pair becomes $(R_d,S_d)$. The new
state admits the opposite branch, which undoes the write.

**Left pair.** The parities of $A$ and $\pm B_0$ are 0011, those of $G$ are 1111
and 1100. So an unmeasured node does not move on $a,b$. After a write exactly
one of $a,b$ matches $G$: it is $b$ for plus and $a$ for minus. Five contacts
restore both words since $\rho^5=1$. The parity of the moving pair after 0 to 4
contacts is

    +  b   1100 0010 1110 1101 1010
    -  a   1111 0010 1001 1100 0101

and the other left word keeps the first entry. No entry is zero, so the empty
neighbour never takes part. The contacts are at $T+1,T+3,\ldots$. Therefore the
left pair permits a B at the offsets $0,9$ modulo 10 from $T$ and at no other
offset as long as the node is occupied. There it is exactly the pair after the
write.

**Leaf.** Its right words have empty neighbours and do not move. The opposite
branch acts at $U=T+9$ and restores the leaf.

**Paths.** Substitution gives $C(S_d,W_d)_2=-L$ and $C(-L,W'_d)_2=S_d$. The two
words of each of these pairs have equal parity after 0 to 4 contacts:

    +  S,W    1000 0111 0011 0010 1010      -L,W'  0111 1000 1100 1101 0101
    -  S,W    1011 0111 0100 0011 0101      -L,W'  0111 1011 1000 1111 1001

Let $\alpha_d$ be the first entry of the first row and $\beta=0111$. Then
$\alpha_+\ne\alpha_-$, both differ from $\beta$, and $R_d,S_d$ have
parity $\alpha_d$.

*Rest.* At rest the places $0,1,\ldots,m$ of a path have parities
$\beta,\alpha_d,\beta,\ldots,\alpha_d$, place 0 being the output $O_*$. No
neighbours agree, so C moves nothing for either bit. At the waiting child the input has
$\alpha_d$ and the output $\beta$. At all other cells of a path one of $c,w$ is
zero and the other odd. So no B acts.

*Forward.* After the write place 0 holds $S_d$. It meets $\alpha_{-d}$ on the
other path and $\alpha_d$ on path $d$, whose first edge is matched at
$T+1+[d=-]$. The edges $1,\ldots,m$ then move in successive ticks, because
matchings alternate. The word handed on is $-L$ after an odd and $S_d$ after an
even number of edges. Behind the front the second entries of the rows leave
$\beta,\alpha_d,\beta,\ldots$ on places $0,1,\ldots,m-1$, again without equal
neighbours, and place 0 differs from the other path. Since $m$ is odd the child
receives $-L$, which is $L$ in its own sign, at
$$
T'=T+m+[d=-],
$$
and is measured in that tick. Its input then has parity $\alpha_{\pm}\ne\beta$ and is not
moved by the path. At the parent the right parities are now $\alpha_d,\beta$, so
no B acts there although its left pair recurs.

*Back.* Suppose the child is released at $U'$ with $U'-T'\equiv9$ modulo 10. Its
input is $-L$ again. Then edge $k$, counted from the parent, moves exactly
at
$$
T'-m+k\quad\text{and}\quad U'+7(m-k)+i,\qquad i=1,3,5,7.
$$
Indeed the bit is right for edge $m$ at $U'+1$. While edge $k$ passes through
entries 3, 4, 5 of its row, its outer neighbours have parity $\alpha_d$,
$\beta$, zero at the end of the path, or $\alpha_{-d}$ at the parent. None of
these occurs among the entries 3, 4, 5 of the row concerned. The fifth contact
restores the two words from before the first one. Now the word at the parent's
side agrees with its neighbour on edge $k-1$, which is matched in the next
tick. The word at the child's side is at rest. At the child the output has
parity $\beta$, which differs from entries 3, 4, 5 and from $\alpha_d$, so the
child is not measured again. At the parent the input has $\alpha_d$, which
differs from entries 3, 4, 5.

*Release of the parent.* $S_d$ is back at $U'+7m$, at offset
$(U'-T')+8m+[d=-]$ from $T$. For plus $m\equiv5$ and the offset is 9 modulo 10,
so the opposite B acts at once. For minus $m\equiv1$ and the offset is 8 modulo
10. The left pair has different parities, no B acts, and in the next tick the
left pair is restored while $S_-$ faces the plus path and stays. So
$$
U=U'+7m+[d=-],\qquad U-T=(U'-T')+8m+2[d=-]\equiv9\pmod{10}.
$$
This is the induction step. The parent's guard is restored at the same time.

**Period.** With initial bit 0 the root is written at $T=1$. Induction gives
$U_{\text{root}}=P$, all cells are then restored, and $P$ is even. The input of
the root is $R_d\ne L$ at all times $1,\ldots,P-1$, so there is no earlier
return. Each selected node has two active B, all others none.

**Reading.** The words on $c,w$ are, up to a common sign, $0,L,O_*,R_\pm$ and
the words of the four five-cycles. Among them only $R_+$ and $R_-$ have
$h=1$ and $h=8+7\varphi$. An ancestor is released later than its descendants
and $R_d$ does not move before. So all answers are present exactly
from the last write $T$ to $T+8$.

**The sent word.** Directly after a write replace $S_d$ by $S_{-d}$. At the node
the right parities are $\alpha_d,\alpha_{-d}$, then $\alpha_d,\beta$, so no B
acts there. Path $-d$ carries the word as shown above, and the other child is
measured at $T+m_{-d}+[d=+]$. If $S_d$ is replaced by zero, no path moves, the
node has right parities $\alpha_d$ and zero, and its ancestors have
$\alpha,\beta$. Only left pairs move, and ten ticks give five contacts to each.
No B acts, so the state returns after ten ticks.

**Initial bit 1.** The first C moves nothing for either bit, and B
writes at the root in tick 1. For plus, tick 2 now matches $S_+$ with the minus
path and $a,b$ with the empty side. Nothing moves and the opposite B
undoes the write. For $D=0$ there is no path and the same holds for both signs.

**Placement.** Put the root at $(0,0)$ and give each node the parity
$e=T\bmod2$: $e=1$ at the root and $e'=e+[d=+]$ modulo 2 at child $d$, because
$m$ is odd. The direction matched at $T+1$ is positive if the coordinate is
congruent to $e$ and negative if not. This uses names of edges only,
no sign that is measured. So the layout does not depend on the data.

A subtree with $j$ levels reaches, along its output axis, at most $E(j)$ from
its root, and at most $E(j-1)$ across, not counting $G$ and the cells $(2,2)$.
Each child subtree stays at least five places away from the transverse axis
of the parent, since $m_d(j)\ge E(j-2)+5$. The incoming path lies on that
transverse axis. The auxiliary words extend by at most 2 in the positive and 1
in the negative directions. Hence different subtrees do not touch, and between
the auxiliary words of the parent and those of its descendants at least one
place stays empty on rails $a,b$. On these rails the only neighbouring nonzero
words are a node and its $G$. On $c,w$ they are neighbours on one path. Shift
by even amounts and close to an even torus with empty layers at the border.
No word that occurs has parity zero, so empty places stay empty.

**Accounts.** Changing one sign exchanges $B_0$ and $-B_0$ between a node and its
cell $(2,2)$. $\square$

## 2. Code

`verify.py` uses only the Python standard library and integers.
Run from the root as `python3 probes/P-H3-ADAPTIVE-TREE-1/verify.py`.

## 3. Carrier and data

The theorem concerns every $D$. The finite checks are:

- all local identities, parity rows and norms used in the proof, for both
  orientations and both answers;
- the layout for $D=0,\ldots,10$: no overlap, and the number of neighbouring
  nonzero pairs equal to the intended one;
- complete orbits for all 2, 8 and 128 inputs at $D=0,1,2$ and for all 16 and 32
  paths at $D=3,4$ with fixed signs off the path: write times, the reader at
  every cell and tick, rest of all unselected nodes, number of B, accounts and
  first return, and up to $D=3$ the inverse of each tick;
- replacement and removal of $S_d$ after each of the first three writes on all
  16 paths at $D=3$;
- initial bit 1: both inputs at $D=0$ and all inputs with root plus at $D=1,2$.

No external data enter.

## 4. Systematics and limits

The theorem was found with AI assistance and its proof was written before this
pin. A second AI agent read that proof completely, found no error, and asked
for three changes made here: the initial bit is part of the statement, the
answer selects a place and not a property of one sample, and the placement
argument includes the auxiliary words. Its separately written program had
already replayed all finite cases of section 3 and all 64 paths at $D=5$.
Before this pin the primitives and the prepared fields of `verify.py` were
compared with that program. No gate function of `verify.py` was executed. This
is an audit of a known proof and no prediction. No human specialist has
reviewed it.

The general statement rests on the written proof, not on the finite checks. The
signs, paths and guards are prepared exactly; how such a state could arise is
not addressed. No robustness against other changes is claimed, and minimality of the torus or of the stock
is not claimed. The tree selects among separately prepared signs; a choice
between two properties of one word is a different statement, treated for one
choice in P-H3-ONE-WORD-TWO-QUESTIONS-1.

In Canon v124 H3-WORD-BRANCH-CHOICE has a finite H3 trajectory in which an
emitted word selects the branch of a later B, and
RELATIVE-CONTACT-PREPARED-HEIGHT-FINITE-APPARATUS has an induction for every
number of inputs with kept records under a supplied program. New here is the
selection of the next measured place by the previous answer, at every finite
depth, under the unmodified autonomous H3 tick.

## 5. Frozen falsifiers

- A depth or admitted input with initial bit 0 for which another node is
  measured, an unselected node moves, the answers are not present in exactly
  nine consecutive states, the reader errs, or the first return differs from
  $P$.
- A replacement of $S_d$ which does not lead to the other child, or a removal
  followed by another B.
- An overlap or unintended neighbouring pair in the layout, or unequal
  accounts within one depth.
- A state with initial bit 1 and root answer plus which does not return after
  two ticks.

Any failed assertion rejects the corresponding conclusion. A code error or
incomplete execution supplies no positive evidence. All comparisons are exact.

## 6. Action layer

L1 only. Ticks count updates of the law. No physical measurement, observer,
probability, duration, decoder selection or layer lift is inferred. Any Canon
action requires a separate reviewed fold.
