# P-H3-MULTIPLIER-NORM-STOCK-1

[Claim #2407](https://github.com/mathorn1973/twist-j/issues/2407) · L1 · public proof audit. NON-CANONICAL. The statements, the values and the
examples below were known before this pin. See section 4.

## 1. Equation and proposed results

Use the unchanged [integer H3 law and accounts](https://github.com/mathorn1973/twist-j/blob/canon-v123/canon/CANON.md?plain=1#L18574-L18612).
Write $O=\mathbb Z[j]$, $\rho=j^2$, $J=1+\rho$, $I=1/J$,
$\varphi=-(j^2+j^3)$, $h(z)=z\bar z$ and $T=h(J)=2-\varphi$. The words r0, r2
are the matter sector, CLK and CORR the radiation sector. For the complete
initial field let $Q_h=\sum h(w)=a+b\varphi$ and

$$
Q=2a+b,\qquad D=b,\qquad M=Q^2-5D^2=4\,N_{\mathbb Q(\sqrt5)/\mathbb Q}(Q_h).
$$

A **current event** is a nonzero scalar head gain in one oriented C contact.
A **collision event** is an active B1 or B2.

### A. Sector multipliers

For $c,c'\in O$ let $S_{c,c'}$ multiply every matter word by $c$ and every
radiation word by $c'$. For $(c,c')\ne(0,0)$, $S_{c,c'}$ commutes with the
complete tick on all fields **if and only if** $c,c'\notin2O$ and $h(c)=h(c')$.
It then keeps the place, time and branch of every active B, and multiplies
$Q_h$ by $h(c)$ and $M$ by $N_{\mathbb Q(j)/\mathbb Q}(c)$. Units preserve $M$.

*Sufficiency.* The order of 2 modulo 5 is 4, so $O/2O=\mathbb F_{16}$ is a
field. Hence $cz\in2O$ exactly when $z\in2O$, and all parity tests keep their
answers. C is linear on an admitted pair and stays inside one rail. For B the
half-gaps become $cd,c'f$. They vanish exactly when $d,f$ do, and both norm
tests are multiplied by the common nonzero $h(c)=h(c')$. Each branch is
linear in each sector. Induction gives all ticks.

*Necessity.* Let $c\in2O$ be nonzero. Take a field with the single word 1 on
r0. C refuses it. The scaled word $c$ is admitted next to zero and becomes
$(c/2)(1\pm\rho)$ on two sites. No B is active since the radiation vanishes.
The two results differ. The same holds for $c'$ and a single CLK word.
In the remaining cases each multiplier is zero or outside $2O$. Take the
single site $(1,-1,J,-J)$. Its words are odd, C refuses them, and B1 acts with
half-gaps $(1,J)\mapsto(J,1)$. If just one multiplier vanishes, no B acts on
the scaled site and the surviving sector differs from the scaled image. If
neither vanishes and $h(c)\ne h(c')$, B1 is refused. Either no B acts, or B2
acts and sends the matter gap to $Ic$. The required image is $Jc$, which is
neither $c$ nor $Ic$ because $J\ne1$ and $J^2\ne1$.

### B. Least invariant stock

On every finite torus with both dimensions even and at least two, under
either matching bit, the least $M$ of a complete field is

| Required somewhere on one orbit | Least M | One attaining (Q,D) |
|---|---:|---|
| A current event | 64 | (8, 0) |
| A collision event | 80 | (10, -2) |
| Both events, at arbitrary times | 176 | (14, -2) |

*Proof.* Let A be an admitted C pair with centre $m$ and half-gap $u$ both
nonzero. A current event requires A. By part A, multiplying the whole field
by $\varphi^k$ keeps every occurrence of A and of an active B, and keeps M.
The scalar gain itself need not stay nonzero, which is why A is used.

A nonzero $Q_h$ is totally positive. Among all multiples by $\varphi^{2k}$,
$k\in\mathbb Z$, choose one of least positive integer $Q$. Its two neighbours
have scalar stock $(3Q\pm5D)/2\ge Q$. Hence $5|D|\le Q$ and $M\ge4Q^2/5$.
Also $D\equiv Q\pmod2$.

- A costs $2(q(m)+q(u))\ge8$. At $Q=8$ parity and $5|D|\le8$ give $D=0$ and
  $M=64$. At $Q\ge9$, $M\ge324/5>64$.
- An active B needs $Q\ge10$ by [H3-JOINT-COLLISION-STOCK](https://github.com/mathorn1973/twist-j/blob/canon-v123/canon/CANON.md?plain=1#L19155-L19204).
  Therefore $M\ge80$.
- A and B together need $Q\ge14$. Below fourteen the proof of that theorem
  gives every word cost at most three throughout the orbit. An admitted pair
  then costs at most six and cannot have $m,u\ne0$. At $Q=14$, $|D|\le2$ gives
  $M\ge196-20=176$. At $Q\ge15$, $M\ge180$.

The bounds are attained by the lone word 2 on r0 at a tail, by the lone site
$(1,-1,J,-J)$, and by the matched r0 edge $(1-\bar\rho,1+\bar\rho)$ with
CLK $=J$, CORR $=-J$ at its head. In the first and third field the first C has
head gain 5. In the second and third the first B is active.

### C. Exchange of the two embeddings

Let $\sigma_e$ replace $j$ by $j^e$ in every word of the prepared field,
while the law keeps $\rho,J,I$. For $e=2,3,4$, $\sigma_e$ does not commute with
the tick. The lone word 2 is fixed by $\sigma_e$, but its first tick contains
$1+\rho$, which is not.

Moreover, $\sigma_2$ preserves neither the occurrence of a current event nor
that of a collision event on a complete orbit. On the $2\times4$ torus with
bit zero and blank second column put, in rows 0 to 3 of the first column:

- on r0 only, $(a,b,-a,-b)$ with $a=1+j^4$, $b=1-j^4$. No current event ever
  occurs, while the image has one in every tick;
- the sites $(2,0,0,0)$, $(0,-1-j,J,-J)$, $(-J,0,0,0)$, blank. No B is ever
  active, while the image has active B.

Each field and its image have equal $Q$, equal $M$ and opposite $D$. In the
first example both also have $(Q,D)=(16,0)$ and zero linear sums. Hence these
accounts do not decide whether the event occurs.
The proof is the complete replay to the first return of field and bit.

## 2. Code

`verify.py` uses only the Python standard library and integers.
Run from the root as `python3 probes/P-H3-MULTIPLIER-NORM-STOCK-1/verify.py`.

## 3. Carrier and data

Parts A and B concern every $O$-valued field on the stated tori. Part C
concerns the displayed fields. The finite checks are:

- all products of nonzero residues of $O/2O$;
- eight admitted multiplier pairs, three with $c'/c$ not a unit, on 96 histories
  of six ticks from a fixed congruential sequence, prepared with both branches
  of B, on three torus sizes and both bits; eight excluded pairs;
- all ordered pairs of words of cost at most three under C and its inverse,
  and all admitted cells made of them;
- the reduction of all totally positive accounts with $Q\le400$;
- the three attaining fields on four torus sizes and both bits;
- the four complete orbits of part C with accounts and inverse at each tick.

No external data enter.

## 4. Systematics and limits

The results were derived before the pin in non-canonical work. A separately
written program had already replayed the part C orbits, the least values on
the attaining fields, and 400 random cases of the common multiplier $c=c'$.
Before this pin the ring and tick primitives of `verify.py` were compared with
that program on test inputs. No gate function of `verify.py` was executed.
This is therefore an audit of a known proof and no prediction.

The all-field statements rest on the written proofs, not on the finite checks.
Only multipliers constant on each sector are classified. Other symmetries,
maps between rails and position-dependent factors are outside the claim.
Known special cases are the [signed odd integer sector factors](https://github.com/mathorn1973/twist-j/blob/canon-v123/canon/CANON.md?plain=1#L19400-L19405)
and the common rotation of radiation by $\rho$. Part B adds M to the scalar
thresholds 8, 10 and 14 already in Canon v123. An independent reading of the
proofs has not yet taken place and is required before any Canon fold.

## 5. Frozen falsifiers

- A: a field on which an admitted pair fails to commute, or an excluded nonzero
  pair that commutes on all fields.
- B: an orbit with the event and smaller M, or failure of an attaining field.
- C: a listed event missing or an excluded event present on a complete orbit,
  or a failed account.

Any failed assertion rejects the corresponding conclusion. A code error or
incomplete execution supplies no positive evidence. All comparisons are exact.

## 6. Action layer

L1 only. M is an integer invariant of the field account. No physical mass,
speed, charge, time direction, decoder selection or layer lift is inferred.
Any Canon action requires a separate reviewed fold.
