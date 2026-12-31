# P-H3-ONE-WORD-TWO-QUESTIONS-1

[Claim #2417](https://github.com/mathorn1973/twist-j/issues/2417) · L1 · public finite audit. NON-CANONICAL. The
statement and all values below were known before this pin. See section 4.

## 1. Equation and proposed results

Use the unchanged [integer H3 law and accounts](https://github.com/mathorn1973/twist-j/blob/canon-v124/canon/CANON.md?plain=1#L18574-L18612).
Write $\rho=j^2$, $J=1+\rho$, $I=J^{-1}$, $\varphi=-(j^2+j^3)$,
$h(x)=x\bar x$, and $q=2\alpha+\beta$ for $h=\alpha+\beta\varphi$. Cells are
(r0, r2, CLK, CORR) $=(a,b,c,w)$. "Measurement" means an active B whose branch
is recorded in the written words. No laboratory meaning is implied.

For a fixed reference $r$ the map
$$
\Pi(b,r)=\tfrac12\bigl(q(b+r)-q(b-r)\bigr)
$$
is an integer linear form in $b$. Use $r_+=-2$ and $r_-=-2\rho$ and the samples

| $(x,y)$ | $b_{xy}$ | $\Pi(b,r_+)$ | $\Pi(b,r_-)$ |
|---|---|---:|---:|
| ++ | (−2,2,−2,0) | 16 | 16 |
| +− | (0,2,2,4) | 16 | −4 |
| −+ | (−2,−2,−4,−4) | −4 | 16 |
| −− | (2,4,2,0) | −4 | −4 |

### Preparation

The torus is $4\times8$, the **initial bit is 0**, sites are (column, row). All
words not listed are zero. The source sign is $t$.

| Site | $a$ | $b$ | $c$ | $w$ |
|---|---|---|---|---|
| (0,0) | 0 | 0 | (0,−1,−1,1) | 0 |
| S (0,1) | (−3,−1,−1,0) | $t$(−1,−1,3,2) | (−2,−2,−2,−1) | (2,2,2,1) |
| P (0,2) | (−1,1,0,0) | (−1,3,0,2) | (1,0,2,3) | (0,0,−1,−1) |
| D (0,3) | (−1,1,2,1) | $b_{xy}$ | (0,−1,−2,0) | (−2,−1,0,0) |
| M (0,4) | (3,0,0,1) | (1,0,−2,−1) | (1,0,2,3) | (0,−1,0,−1) |
| (0,5) | 0 | 0 | 1 | 0 |
| (0,6) | 0 | 0 | (0,−1,−2,0) | 0 |
| (3,1) | 0 | 0 | 0 | (0,−1,−1,−1) |
| (1,3), (3,3) | 0 | 0 | 0 | (0,−1,−1,0) |
| (2,0), (2,2), (2,4) | 0 | the other three samples | 0 | 0 |
| (2,6) | 0 | −$b_S$ | 0 | 0 |
| (2,1), (2,3), (2,5), (2,7) | 0 | 1 | 0 | 0 |

The three other samples may be put in any order. This gives
$2\cdot4\cdot6=48$ preparations.

### A. One stored outcome selects one of two forms of the same word

For all 48 preparations:

1. B at S is active in tick 1, B2 for $t=+$ and B1 for $t=-$. It is the only
   active B of that tick.
2. The cell D, and so the sample, keeps its initial value up to the end of
   tick 2 for $t=+$ and of tick 7 for $t=-$. In the next tick C changes only
   the word $a$ of D, to $r_+$ for $t=+$ and to $r_-$ for $t=-$. B at D then
   acts, B2 if $\Pi(b,r_t)=16$ and B1 if it is $-4$. The answer is therefore
   $x$ for $t=+$ and $y$ for $t=-$.
3. In the nine states 3 to 11, or 8 to 16, $q(w_D)$ is 13 for plus and 3 for
   minus. In every other state it is 8. In all states between the first tick
   and the return $q(a_S)$ is 33 for $t=+$ and 22 for $t=-$; initially it is
   15. So both answers can be read from one state.
4. The complete state with the bit first returns after 26 ticks for $t=+$ and
   60 for $t=-$.
5. All preparations have word sums $\sum(a+b)=(0,10,-3,3)$,
   $\sum(c+w)=(1,-8,-5,4)$, $\sum h=164+46\varphi$ and $\sum q=374$.

All four pairs $(x,y)$ occur. So the two questions are different properties of
one word.

### B. Dependence on the stored word

Take one order of the reserve and all eight $(t,x,y)$.

1. After tick 1 replace one word of S by the word of the board with the opposite $t$.
   For $c$ the other reference arrives at D at the other time. For $a$, $b$ or
   $w$ time, reference and answer stay the same.
2. After tick 1 for $t=+$, and after ticks 1 and 2 for $t=-$, exchange $c_S$ with
   the zero $c$ at (2,7). This keeps all accounts. In all 12 cases no B acts
   during the next ten ticks, after which the state with the bit has returned.
   So no measurement at D follows.
3. The tick alone does not explain the answer. Directly before the measurement
   replace $a$ at P by (3,1,0,1) for $t=+$, or at M by (−1,1,0,1) for $t=-$.
   The other reference then arrives at D **in the same tick**, and the answer is that
   of the other form.

### C. The four samples are complete at $q=28$

Fix the right half-gap $1-\rho$ of the measurement. The words $b$ for which B
is active with both references $r_+$ and $r_-$ are exactly six: the four samples,
and (−4,−4,−4,0) with $q=48$ and (0,−2,0,0) with $q=8$.

*Proof of the finite range.* Put $u=(b-r_+)/2$. It must be integral with
$h(u)=(2-\varphi)^{\pm1}h(1-\rho)$, hence $q(u)\in\{5,10\}$. Cauchy's inequality gives
$2q(u)=5\sum u_i^2-(\sum u_i)^2\ge\sum u_i^2$, so $|u_i|\le4$. The $9^4$
remaining words are enumerated. $\square$

### D. The bit is needed

With initial bit 1 and $t=+$ all 24 preparations return after two ticks, and D
is not measured.

*Proof of A, B, D.* The torus is finite and the law deterministic. The complete
exact computation of the listed preparations is the proof.

## 2. Code

`verify.py` uses only the Python standard library and integers.
Run from the root as
`python3 probes/P-H3-ONE-WORD-TWO-QUESTIONS-1/verify.py`.

## 3. Carrier and data

The 48 preparations are followed to their first return, with the inverse checked
at each tick: $24\cdot26+24\cdot60=2064$ ticks. Added are the enumeration of
C, the 32 word replacements, 12 exchanges and 8 reference changes of B, and the
24 preparations of D. No external data enter.

## 4. Systematics and limits

The preparation was found with AI assistance before this pin. A second AI agent
recomputed A to D with a separately written program, with agreement in every
listed case. Before this pin the primitives of `verify.py` and eight prepared
fields were compared with that program. No gate function of `verify.py` was
executed. This is a public audit of a known finite result and no prediction. No
human specialist has reviewed it.

The result concerns the listed preparations. The parts B.1 and B.3 are new
initial states obtained by replacing a word; they do not keep the accounts in
general, and no return is claimed for them. Only one choice is made in one run,
and nothing is claimed about longer chains of questions to one word. The norm
$h$ of the sample is not the same for all four samples. Minimality of the torus
or the stock is not claimed. Completeness in C depends on the two
references, the fixed right half-gap and activity for both references.

In Canon v124 H3-WORD-BRANCH-CHOICE has a prepared H3 trajectory in which an
emitted word selects the branch of a later B. New here is that a recorded outcome
selects which of two forms of one unchanged word is measured.

## 5. Frozen falsifiers

- A: a preparation with another time, reference, branch, reading, first return
  or account.
- B: a replacement of $c_S$ that does not switch the reference, a replacement of
  $a$, $b$ or $w$ that does, an exchange followed by a B within ten ticks or no
  return, or a reference change with an answer other than that of the other form.
- C: a further word active with both references, or a listed one that is not.
- D: one of the 24 states not returning after two ticks.

Any failed assertion rejects the corresponding conclusion. A code error or
incomplete execution supplies no positive evidence. All comparisons are exact.

## 6. Action layer

L1 only. Ticks count updates of the law. No physical measurement, observer,
probability, incompatibility of observables, decoder selection or layer lift is
inferred. Any Canon action requires a separate reviewed fold.
