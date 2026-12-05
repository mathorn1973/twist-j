# PREREG: C-CONTACT-DENOMINATOR-TWO-N

**Candidate, NON-CANONICAL, no authority. Layer L1. Target line on promotion: public (`mathorn1973/twist-j`), as a known-result formal probe.**

Public base checked at freeze: main `81f7710e484736316fe95bb66cd7be3f86b34b76`, Public Canon v117, content `d65e32c4b8e9a14496d3b7aba46fc384f51f81dc`, `canon/SHA256SUMS` 5 of 5 OK.

**What preceded this registration.** The arguments below and exploratory exact runs for two to five slots preceded it (recon notes of 2026-11-29). Not computed before the freeze: the censuses for six and seven slots, the inclusion census in the form stated here, the two controls, and the whole breaker. The counts for six and seven slots are predictions of the theorem.

## Statement

Let $O=\mathbb Z[j]$ with $\Phi_5(j)=0$, and

$$
\Gamma_N=\{\,g\in \mathrm{GL}_N(O[1/2]) : g^\dagger g=I,\ g\mathbf 1=\mathbf 1,\ g\equiv I \pmod{1-j}\,\}.
$$

For a pair of slots $r\ne s$ and $k\in\{1,2,3,4\}$ let $R_{rs}(j^k)$ act on the two slots by

$$
\frac12\begin{pmatrix}1+j^k&1-j^k\\1-j^k&1+j^k\end{pmatrix}
$$

and fix the others. For a matching $M$ (a set of pairwise disjoint pairs) let $R=\mathbb Z_2[j]$ and

$$
\Lambda_M=\{x\in R^N : x_r\equiv x_s \pmod 2 \text{ for every } \{r,s\}\in M\}.
$$

1. **Classification.** For $g\in\Gamma_N$: $2g\in M_N(O)$ exactly when $g$ is a product of rotations $R_{rs}(j^k)$ on pairwise disjoint pairs. The pairs need not be adjacent; no contact graph enters.
2. **Count.** The number of such $g$ is $c_N=\sum_m \frac{N!}{(N-2m)!\,2^m m!}4^m$, with $c_N=c_{N-1}+4(N-1)c_{N-2}$, $c_0=c_1=1$: 5, 13, 73, 281, 1741, 8485 for $N=2,\dots,7$.
3. **Inclusion and stabilisers.** $\{g\in\Gamma_N: g\Lambda_M\subseteq R^N\}=\mathrm{Stab}_{\Gamma_N}(\Lambda_M)=\prod_{\{r,s\}\in M}\langle R_{rs}(j)\rangle\cong C_5^{|M|}$. No element of $\Gamma_N$ carries $\Lambda_M$ onto $\Lambda_{M'}$ for $M'\ne M$.

All three conditions defining $\Gamma_N$ are used. The statement is global: the local unitary stabiliser of a lattice at 2 is infinite, and the congruence modulo $1-j$ is not a condition at 2.

## Candidate proof

Put $M=2g$. Unitarity gives $M^\dagger M=4I$, so every column satisfies $\sum_r Q(M_{ri})=16$ with $Q(z)=\mathrm{Tr}_{\mathbb Q(j)/\mathbb Q}(z\bar z)$. From $g\mathbf 1=\mathbf 1$ and unitarity, $g^\dagger\mathbf 1=\mathbf 1$, so every column of $M$ has sum exactly 2. For $z=\sum_{r=0}^4a_rj^r$,

$$
Q(z)=5\sum_r a_r^2-\Big(\sum_r a_r\Big)^2 .
$$

A diagonal entry is $\equiv 2$ modulo $1-j$; with $Q\le16$ its trace is 6 or 16, and trace 6 gives exactly the ten elements $j^a+j^b$, $a\ne b$. A nonzero off-diagonal entry is $\equiv0$ and has trace at least 10, with equality exactly for the twenty $j^c-j^d$, $c\ne d$. Hence a column is one of two kinds. Either the diagonal entry uses the whole budget, all other entries vanish, and the column sum forces the entry 2. Or the diagonal entry has trace 6 and exactly one other entry has trace 10; then $j^a+j^b+j^c-j^d=2$ forces $(1+j^k)e_i+(1-j^k)e_r$. Orthogonality joins columns $i$ and $r$ with the same $k$, and two supports meeting in one place are not orthogonal. This gives a matching.

Trace and congruence alone do not give $2j^k$ in the first case: $z=1+j+j^2-j^3$ has $z\equiv2$ and $Q(z)=16$ but $z\bar z\ne4$. The column sum is what decides.

For the inclusion: $2R^N\subseteq\Lambda_M$ and $g\Lambda_M\subseteq R^N$ give $2g$ integral at 2, hence $2g\in M_N(O)$ because $g$ has entries in $O[1/2]$. By the classification $g$ is a product of disjoint rotations; a rotation on a pair outside $M$ sends $e_r$ or $e_r+e_t$ out of $R^N$. The stabiliser and the empty transporters follow.

## The six fields

1. **Equation.** The three statements above.
2. **Code.** `verify_c_contact_denominator_two_n.py`, SHA-256 `c12b1fe5fe0da8f1de48c2a6a3bf8d05d59d1f27ea29f4d99c587dd53f19c782`, 9996 bytes. Python standard library, exact integer arithmetic, no float, run with `LC_ALL=C LANG=C PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 TZ=UTC`. Breaker `break_c_contact_denominator_two_n.py`, SHA-256 `7926751f81888a9ff696e4be6bb5a47de9b4ee3abdb8daebd3187f811cd7dbbe`, 8577 bytes, an independent code path (five-coefficient arithmetic, exact norms in $\mathbb Z[\varphi]$, the congruence and the sum applied after the norm equation). Only compilation was run before this freeze.
3. **Carrier.** $O^N$ for $N=2,\dots,7$ with the standard Hermitian form; matrices $M=2g$ with entries in $O$. No external data.
4. **Systematics.** The verifier enumerates every integral column of exact norm 4 with the residues and the sum, then every orthogonal choice of columns; completeness of the entry list rests on $Q(z)\ge\max_r a_r^2$. Populations: the trace form on 6561 elements; the short elements; columns and matrices for $N=2,\dots,7$; the inclusion test for every listed $g$ and every matching for $N=2,\dots,6$; two controls (a phase on one slot, a transposition). The breaker enumerates all integral $M$ with $M^\dagger M=4$ for $N=2$ with no further condition, applies the two conditions in both orders for $N=3$, repeats the census by the norm equation for $N=4,5,6$, tests the converse membership for $N\le6$ and the inclusion on every 0/1 vector of $\Lambda_M$ for $N\le5$. One architecture in this lane; two architectures are required at the public probe.
5. **Failure threshold.** Zero discrepancies. Any count different from $c_N$, any listed matrix that is not a block of rotations, any failure of the inclusion equivalence, a stabiliser of order other than $5^{|M|}$, a nonempty transporter, or a control behaving otherwise fires. An execution error is recorded as a failed run and is not repaired silently.
6. **Action layer.** L1, state. No lift to another layer is claimed.

## Falsifier

One element $g\in\Gamma_N$ with $2g$ integral that is not a product of rotations on disjoint pairs; or one $g\in\Gamma_N$ and matching $M$ with $g\Lambda_M\subseteq R^N$ and an active pair of $g$ outside $M$; or a count for some $N\le7$ different from 5, 13, 73, 281, 1741, 8485.

## Scope

The candidate says nothing about words longer than one layer of commuting contacts, nothing about the presentation of any contact group, and nothing about five slots. It does not depend on those questions.
