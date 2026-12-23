# The uniform mode and the cyclotomic orbit

**NON-CANONICAL. No authority. [candidate-T] L1 algebraic reading.**

For one localized integer input, repeated application of the five-site
matrix \(C=I+S\) gives a raw state whose Wigner negativity tends to zero.
After removing the uniform component at each tick, its negativity tends to
\(\varphi/5\). The centered vector encodes the cyclotomic quotient class
in integer coordinates. The two limits below concern this operator and seed.

## Two exact readings of the same integer step

Write \(u=(1,1,1,1,1)\), \(S e_r=e_{r-1}\) with indices modulo five, and
\(d(v)=\sum_r v_r\). For the principal fifth root \(j\) define
\(\pi(e_r)=j^{-2r}\) on integer vectors. Then

\[
d(Cv)=2d(v),\qquad \pi(Cv)=(1+j^2)\pi(v)=J\pi(v).
\]

Indeed \(\pi(Se_r)=j^2\pi(e_r)\). The five exponents in \(\pi\)
permute the residue classes. Their only rational linear relation, up to
scaling, is \(1+j+j^2+j^3+j^4=0\), by the minimal polynomial of \(j\).
Thus \(\pi\) is onto \(\mathbb Z[j]\) and its integer kernel is \(\mathbb Z u\).
The pair \((d,\pi)\) determines an integer vector uniquely. The integer
vector \(Bv=5v-d(v)u\) depends only on the quotient class of \(v\), has
zero sum, and satisfies \(\pi(Bv)=5\pi(v)\). Over the rationals,
\(Bv/5\) is the unique zero-sum representative of the original class.
The centering map \(B\) commutes with \(C\).
This does not require an integral direct-sum decomposition.

An integer check using any input \(v\) follows on substituting \(C-I=S\).
With \(f(t)=\Phi_5(t-1)=t^4-3t^3+4t^2-2t+1\),

\[
f(C)v=(I+S+S^2+S^3+S^4)v=d(v)u .
\]

## Negativity along the orbit

Use the phase points \(A(q,p)e_s=j^{2p(q-s)}e_{2q-s}\). For nonzero
\(v\) define \(W_v(q,p)=v^\dagger A(q,p)v/(5v^\dagger v)\) and
\(\mathcal N(v)=\sum_{q,p}\max(0,-W_v(q,p))\). This reading is invariant
under scaling the vector by any nonzero scalar.

Set \(v_n=C^n e_0\) and \(b_n=Bv_n=5v_n-2^n u\).
The Fourier vectors \(\chi_k(r)=j^{kr}\) have equal norm and
\(C\chi_k=\lambda_k\chi_k\), where \(\lambda_k=1+j^k\).
Since \(e_0=\sum_k\chi_k/5\),

\[
v_n=\tfrac15\sum_{k=0}^4\lambda_k^n\chi_k,\qquad
b_n=\sum_{k=1}^4\lambda_k^n\chi_k .
\]

The moduli are \(2,\varphi,\varphi^{-1},\varphi^{-1},\varphi\), in that
order, with \(\varphi=(1+\sqrt5)/2\). Squaring the moduli gives
\(2+j^k+j^{-k}\). For the raw state the uniform mode dominates. Its
normalized direction tends to \(u/\sqrt5\), which has Wigner value \(1/5\)
on \(p=0\) and zero elsewhere. Hence \(\mathcal N(v_n)\to0\).

For the centered state the norm of the smaller Fourier pair relative to
the larger pair is exactly \(\varphi^{-2n}\). The relative phase of the
larger pair is \((\lambda_1/\lambda_4)^n=j^n\). For fixed \(m=n\bmod 5\)
the normalized direction therefore tends, up to an overall phase, to
the direction of \(j^m\chi_1+\chi_4\).

The Fourier transform \(F_{kr}=j^{-kr}/\sqrt5\) takes these two vectors
to multiples of \(e_1,e_4\). From the displayed phase-point action,
\(F A(q,p) F^\dagger=A(p,-q)\), so the transform permutes Wigner entries.
For \(j^m e_1+e_4\) the diagonal terms give \(1/10\) at each momentum in
columns \(q=1,4\). The off-diagonal terms occur at \(q=0\). Their five
values are \((j^t+j^{-t})/10\), with \(t\) ranging over all residues.
Changing \(m\) permutes these values. The two negative entries are
\((j^2+j^{-2})/10=-\varphi/10\). Continuity of the finite sum defining
\(\mathcal N\) now gives the same limit on all five residue classes,

\[
\boxed{\displaystyle \lim_{n\to\infty}\mathcal N(b_n)=\frac{\varphi}{5}.}
\]

## What the cubic phase can see

Extend \(\pi\) linearly over \(K=\mathbb Q(j)\) to \(K^5\). For the specified
diagonal operator \(D e_r=j^{r^3}e_r\),

\[
\pi(u)=0,\qquad \pi(Du)=\sum_r j^{r^3-2r}
  =1+2j+2j^4=\sqrt5 .
\]

The exponents are \(0,4,4,1,1\). Consequently inputs \(0\) and \(u\)
have the same original reading and different readings after \(D\).
No map on this single \(K\)-valued reading implements \(D\) for arbitrary
inputs. The arithmetic exhibits the information lost by that reading.
Native preparation, realization of \(D\), and event frequencies require
additional hypotheses.

## Evidence and scope of the proposal

The argument above proves the limits. The local integer audit checks both
basis identities, the multiset of 25 values in each of the five limiting profiles,
and the cubic sum. Run `python3 audit.py` in this directory. Scientific
targets were exposed before the local pin. The audit ran on one x86_64
machine and a second reader reviewed the algebra. No formal public gate
has run. Proposed disposition is candidate-T for the displayed
algebraic statements at this scope.

The earlier note proves a lower bound for nonzero real sum-zero states and
records a finite minimum on 624 preparations. Issue #1344 describes a
smaller real example outside that census. The present limit is for the
orbit seeded by \(e_0\). Its physical interpretation depends on which
representative an apparatus can prepare and read.

- [Public step and Gram spectrum](https://github.com/mathorn1973/twist-j/blob/e9cc002eeecc4e572ace35a69bf1ade8873c4060/reproduce/force-born-dictionary/EXPECTED.txt)
- [Earlier pentit note and its original scope](https://github.com/mathorn1973/twist-j/blob/e9cc002eeecc4e572ace35a69bf1ade8873c4060/notes/C-NATIVE-FIBRE-PENTIT-WIGNER-N/RESULT.md)
- [Sharp-bound counterexample](https://github.com/mathorn1973/twist-j/issues/1344)
- [Gross, Hudson's theorem for finite-dimensional quantum systems](https://doi.org/10.1063/1.2393152)
