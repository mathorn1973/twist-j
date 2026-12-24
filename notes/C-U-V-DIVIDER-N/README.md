# C-U-V-DIVIDER-N | Reading the second bit of a prepared clock

**NON-CANONICAL · L1 · candidate-T (proof) · candidate-C (audit)**

[Claim #2372](https://github.com/mathorn1973/twist-j/issues/2372) ·
Basis Public Canon v120 ([current status](../../STATUS.md)) · [Audit plan](PREREG.md) ·
[Code](audit.py) · [Reproduction](RUN.md)

A single prepared source has the same six registers at ticks 31 and 61.
Two other cells can distinguish the ticks by the **ratio** of their
contrasts. Each round uses one ordinary step per cell, plus two fixed
shifts, one scalar cross-cell addition and two whole-cell subtractions.
The scalar link and the schedule are supplied. Their autonomous admission
is open. This note changes no Canon status.

**Falsifiers.** One allowed transition leaving its domain, one incorrect
bit or one need to prepare a cell again defeats the construction.
The source domain matters. Eighty of the first hundred candidates fail
closure for one of the two inputs.

## 1. One round [candidate-T]

Work in $\mathbb F_5$. For a cell $s=(a,b,c,d,q,r)$ in the original
order $(p_1,p_4,p'_1,p'_4,q,r)$ define

$$
z(s)=a+b+c+d+q+r,\qquad L(s)=a-c-2(b-d).
$$

Let $Q_j$ add $j$ to $q$ alone. Use the
[public step](../../probes/P-U-NATIVE-MEMORY-EVENT-1/verify.py)
$F_t(s)=g_{z(s)+2t}(s)$ with generator indices $0,\ldots,4$.
The common input $t$ is any bit. Write $w=2t-1$.

The source $x$ is in the following **exact 20-state set** $X$:

$$
v=b+d\in\{-1,1\},\quad u=(1+v)/2,\quad
(a,b,c,d)=(1+v,u,v-1,u-1),\quad z(x)\in\{-1,1\}.
$$

Thus $u=b$ is a raw binary piston and $v=V_2$ using the second component
of the public four-vector. There is no order comparison on field elements.
Both $y$ and the reference $h$ start each round in
$Y=\{s:z(s)=0,\ L(s)\ne0\}$. Prepare them only once.

| Stage | Source | Memory | Reference |
|---|---|---|---|
| Entry | $x$ | $y$ | $h$ |
| 1. Shift using old $a_x$ | $x$ | $\tilde y=Q_{a_x-1}y$ | $\tilde h=Q_{-1}h$ |
| 2. One shared input | $x^+=F_t(x)$ | $Y'=F_t(\tilde y)$ | $H'=F_t(\tilde h)$ |
| 3. Subtract the new source | $x^+$ | $y^+=Y'-x^+$ | $h^+=H'-x^+$ |

Both subtractions include **all six coordinates**. The input traces at
stage 2 are $z(x),v,-1$. All three exit traces are $w$.
Stage 3 restores both auxiliary traces to zero.

By the [stable-sheet table](../../canon/CANON.md#u-stable-paired-port-transport-t),
the index is 1 when $z=-w$ and 3 or 4 when $z=w$. Those kernels
respectively preserve and negate $L$. Hence the exact isolated law is

$$
L(F_t s)=-z(s)w L(s)\qquad(z(s)=\pm1).
$$

The shifts preserve $L$. Section 2 gives $x^+\in X$, so $L(x^+)=0$.
Consequently the subtractions also preserve the auxiliary contrasts:

$$
L(y^+)=-vwL(y),\qquad L(h^+)=wL(h).
$$

The second formula uses the prepared trace $-1$ immediately before the
step. An isolated reference running freely on consecutive native sheets
would generally have a different multiplier. The two outputs are again
in $Y$, proving repeatability for **every** input sequence by induction.

## 2. Why exactly twenty source states [candidate-T]

First impose only $z=\pm1,\ v=b+d=\pm1,\ a=1+v,\ L=0$.
For each $v,z,b,r$ the other coordinates are forced. This gives
$2\cdot2\cdot5\cdot5=100$ states. Here $v$ is defined by the sum,
so $b=(1+v)/2$ must still be proved.

All three stable kernels send $v$ to $-v$. For the input selecting
index 1, $a^+=-c$ must equal $1-v$. Thus $c=v-1$. Now $L=0$
forces $b-d=1$ and hence $b=(1+v)/2$. For the other input, indices
3 and 4 give $a^+=2-a=1-v$ even on the larger set. Exactly one
input takes each discarded state outside the hundred. On the remaining
twenty all three letters preserve the displayed form with $v^+=-v$
and $u^+=1-u$. This proves maximality within the stated hundred.

For reachability, $X$ is precisely the fibre
$V=\pm(2,1,0,0)$ of
[U-NATIVE-INVARIANT-AND-NOWRITE](../../canon/CANON.md#2-u-native-invariant-and-nowrite-t).
Its nonzero fibres have 20 states and are strongly connected.
Equivalently, on $X$ the free choice of $w$ sets the next sheet and

$$
(v,z,r)\longmapsto(-v,w,-r+[z=w]).
$$

Four successive choices that stay, switch, stay and switch return
$v,z$ and translate $r$ by $-2$. This generates all five values.
One or two initial inputs can set the desired sign and sheet before
this loop. In particular the closure of $x_0$ below is all of $X$.

## 3. The relative bit [candidate-T]

For all nonzero contrasts the ratio $R=L(y)/L(h)$ satisfies

$$
R^+=-vR=(-1)^uR.
$$

On $R=\pm1$ use $R=(-1)^D$. Then
$(u,D)^+=(1-u,D\oplus u)$ and $2D+u$ advances by one modulo four.
On the original code $L(y),L(h)\in\{1,4\}$ the product equals the
ratio. Nonzero contrasts alone do not imply this equality. For
example $2/2=1$ while $2\cdot2=4$ in the field.

The other ratio pair is $\{2,3\}$. If desired, a fixed convention
$D=[R\in\{3,4\}]$ toggles on negation in either pair. This is an
algebraic extension of the binary reading. An unknown starting pair
still leaves a phase offset. The reference carries a common sign,
which can depend on past inputs. Only the ratio cancels it.

At fixed $x,t$ each auxiliary map is a bijection on $Y$. Add $x^+$
back, apply the same selected involution (its input sheet was known),
then undo the shift. With the old source sheet and $t$ specified, the
source step can also be undone. Forgetting the sheet can merge source
states. A four-step logical return does not imply full microstate return.

## 4. The collision and its control [candidate-C]

Use $t_n=\operatorname{popcount}(n)\bmod2$, with boundary zero before
the first step. Set $x_0=(0,0,3,4,4,0)$ and
$y_0=h_0=(1,0,0,0,4,0)$.

| Boundary | Source | $L(y)$ | $L(h)$ | $D$ | $2D+u$ |
|---|---|---:|---:|---:|---:|
| 31 | (2,1,0,0,1,0) | 4 | 1 | 1 | 3 |
| 61 | (2,1,0,0,1,0) | 4 | 4 | 0 | 1 |

In this example even the contrast of $y$ agrees. It is the comparison
with $h$ that distinguishes the two cuts. Removing just the addition
of $a_x$ leaves identical auxiliary cells and $D=0$ throughout.
Opposite driver bits on the auxiliary cells reverse the expected ratio
and break the common trace restoration.

## 5. What remains to be derived [O]

* **Link.** The shift $Q_{-1}$ is $g_e$ followed by $g_d$. The two
  whole-cell subtractions are inverse CSUMs. The remaining shear
  $q_y\gets q_y+a_x$ takes one piston into another cell's trace.
* **Schedule.** Account for the old-source shift, one simultaneous
  driver step, then the new-source subtractions. Derive this order
  autonomously or count every extra program, phase and clock state.
  Counting a round as one elapsed physical tick has no support here.
* **Preparation and readout.** A known start reads elapsed phase
  modulo four. Acquisition from an unknown start, a physical ratio
  reader and recovery of an arbitrary history are separate obligations.

**Boundary [candidate-T].** The five fixed generators act on a total
trace by $z,-z,2-z,2-z,3-z$. Whole-cell CSUMs act on traces by the
same additions. At a common supplied driver bit even the selector
index depends only on the trace. Therefore every fixed network made
of these operations sends equal joint traces to equal joint traces.
Two sources in $X$ with the same trace and opposite $v$ have different
$a_x$. With the other inputs fixed, the scalar shear alone gives
different traces for $y$. This excludes that exact shear in this
alphabet. It leaves other implementations of a divider open.

The [extended contact controls](../../canon/CANON.md#def-residual-contact-architecture)
are supplied interfaces. The separate
[quadratic memory problem](../../canon/CANON.md#quadratic-memory-native-contact-o)
has its own carrier and target. Neither its closure nor a physical clock
is claimed here.
