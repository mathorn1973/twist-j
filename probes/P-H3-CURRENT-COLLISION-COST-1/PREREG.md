# P-H3-CURRENT-COLLISION-COST-1

[Claim #2401](https://github.com/mathorn1973/twist-j/issues/2401) · L1 · public proof audit.
The bounds and examples below are known before the audit.

## 1. Equation and proposed result

Use the unchanged [integer H3 map and accounts](https://github.com/mathorn1973/twist-j/blob/canon-v122/canon/CANON.md?plain=1#L18580-L18610)
and [C current](https://github.com/mathorn1973/twist-j/blob/canon-v122/canon/CANON.md?plain=1#L19117-L19127).
A current event means a **nonzero scalar head gain** in a single oriented
C contact. A collision event means an active B1 or B2. Price either event
or their conjunction by the total scalar stock Q of the entire initial field.

| Required on one orbit | Proposed minimum |
|---|---:|
| A current event | 8 |
| A collision event | 10 |
| Both events, at arbitrary times | 14 |
| Both in the same tick | 14 |

### Proof to audit

Write $O=\mathbb Z[j]$, $\rho=j^2$, $J=1+\rho$, $I=1/J$,
$\varphi=-(j^2+j^3)$, $T=h(J)=2-\varphi$ and $h(z)=z\bar z$.
Use the full field trace for $\operatorname{Tr}$ and the real subfield
trace for $q(z)=\operatorname{Tr}(h(z))/2$. A nonzero word costs at least
two. Indeed $q$ is a positive integer there, and for $z=\sum_{i=0}^3 z_i j^i$
the registered formula gives
$2q(z)=5\sum z_i^2-(\sum z_i)^2$. Thus $q(z)$ is 0, 2 or 3 modulo five.

The trace of $z$ is $5z_0-\sum_i z_i$. Evaluation at $j=1$ presents
$O/(1-j)O$ as $\mathbb F_5$ because the fifth cyclotomic polynomial
takes value five at one. Thus $5\mid\operatorname{Tr}(z)$ exactly when
$z\in(1-j)O$. An admitted C sends $(m+u,m-u)$ to
$(m+\rho u,m-\rho u)$. Its scalar head gain is the trace of
$m(1-\bar\rho)\bar u$, hence a multiple of five. A refusal fixes both
words. Conversely $(k+1,k-1)$ gives $5k$ for every integer k. This
determines the image on the full carrier with no bound on the stock.

A current event requires both $m$ and $u$ nonzero. Its pair therefore
costs $2(q(m)+q(u))\ge8$, attained by $(2,0)$. At every active B let
$m_c,f_c$ be the two centres, $d,f$ the material and radiation half-gaps.
For B1 set $g=d$, for B2 set $g=f$. The two gap norms are $h(g)$ and
$T h(g)$ in some order. Write $h(g)=a+b\varphi$ with integral a and b.
The sum of the two gap costs is
$$
q(d)+q(f)=\operatorname{Tr}_{\mathbb Q(\sqrt5)/\mathbb Q}
              ((3-\varphi)(a+b\varphi))=5a .
$$
This is positive. The whole cell costs
$2q(m_c)+2q(f_c)+10a$. The single site $(1,-1,J,-J)$ in a blank field
survives C and takes B1 at stock ten. This threshold also follows from
[the earlier stock proof](../P-H3-PHASE-CURRENT-REST-1/STOCK.md).

Suppose B is active somewhere and $Q<14$. At that cut both centres
there vanish, $a=1$, and the nonzero gap costs must be 2 and 3. Thus
each word at this site costs at most three, and all other sites together
cost at most three. This holds on both sides of B. The property that
**each word costs at most three** persists in both time directions.
Every C pair then costs at most six, so its scalar gain is zero by the
bound eight, also for the inverse contact. Inactive B fixes its words
and any active B again has the stated form. Induction excludes current
at every distance in time from the collision. A rotation of opposite
words can still change the words. A direction test, as in
[the separate record study](../../notes/C-H3-SIGN-RETURN-N/MINIMUM.md),
is a different observable.

For equality, take a vertical matched edge with r0 words
$(1-\bar\rho,1+\bar\rho)$, and add CLK $=J$ and CORR $=-J$ at its head.
All other words vanish. The edge costs eight and the two extra words
cost six. C produces $(0,2)$ on the edge with gain $+5$ at the head.
The two extra words refuse their contacts with zero. The head therefore
has $(2,0,J,-J)$ and takes B1 in this same tick. The construction works
for either matching phase and any allowed even dimensions.

## 2. Code

`verify.py` uses only the Python standard library. The verifier computes
in the basis $1,j,j^2,j^3$ by cyclic convolution and elimination of $j^4$.
It compares the coordinate cost to the trace of the product with the
conjugate. It audits all ordered pairs in the box below, computes the
low-cost half-gap census, then applies the actual torus matchings, B and
their inverses to explicit fields. It prints a deterministic summary.
Run from the root as `python3 probes/P-H3-CURRENT-COLLISION-COST-1/verify.py`.

## 3. Carrier and data

The theorem uses every $O$-valued full field on every finite even torus
with each dimension at least two, either matching bit, integer ticks and
no intervention. The context fixes the oriented rail pair and the C cut.
Q counts all four rails on all sites, including the preparation. For the
finite checks use the coefficient box $[-2,2]^4$ for each contact word,
$-500\le k\le500$ for the image example, and every nonzero gap with
$q\le7$ subject to the gap sum at most seven. The last list is exhaustive
in $[-3,3]^4$ since $\sum z_i^2\le2q(z)$. Use tori of sizes
$2\times2$, $2\times4$, $4\times2$, $4\times6$ and both phases. No
external data enter.

## 4. Systematics and limits

The finite checks audit arithmetic and witnesses. The arbitrary-time
exclusion uses the invariant in section 1. The proof does not set a
minimum stock for a changed word, a signed record, a net period current
or the recovery of an unknown input. It allows arbitrary conserved linear
accounts across preparations and compares only Q.

## 5. Frozen falsifiers

Any legal trace counterexample, wrong refusal, failed constructive gain,
current pair below eight, gap sum outside positive multiples of five,
active cell below ten, orbit with both events below fourteen, failed
witness, failed account or failed inverse rejects the corresponding
conclusion. A code error or incomplete execution supplies no positive
evidence. Every integer comparison is exact.

## 6. Action layer

L1 only. Current refers to scalar stock during C. Local exchange refers
to B. No physical charge, speed, matter identification, calibration,
decoder selector or layer lift is inferred. Any Canon action requires a
separate reviewed fold.
