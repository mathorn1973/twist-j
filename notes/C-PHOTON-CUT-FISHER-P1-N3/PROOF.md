# Single-cut Fisher reduction of the remaining P1 signal

**PUBLIC, NON-CANONICAL. candidate-T written argument pending separate review.**
Owner: issue #1214. Author: A. M. Thorn. Date: 27 September 2026.
Authority: Public Canon v92. No Canon status changes.

## 1. Finite thermal probability space

Use exactly the finite positive transfer and character carrier of the
NON-CANONICAL finite photon construction consumed by #1208.

At one temporal slice, write

[
S_L={rin{0,pm1}^{E_L}:partial r=0pmod5}.
]

Let (T) be the normalized positive transfer on this carrier and

[
Z=operatorname{tr}T^L.
]

For any diagonal function (g(r)), define its thermal expectation by

[
mathbb E[g]
=
Z^{-1}sum_{rin S_L} g(r)(T^L)_{r,r}.
	ag{1}
]

The diagonal weights are nonnegative. The 125 conserved winding sectors
(w=(w_1,w_2,w_3)inmathbb F_5^3) have positive weights

[
p_w=P(W=w).
]

Fix one spatial direction (i). With the same positive-link convention as
#1208, define the integer cut flux and total direction flux

[
F_i(s)=sum_{x:x_i=s}r(x,i),qquad
R_i=sum_x r(x,i)=sum_{s=0}^{L-1}F_i(s).
	ag{2}
]

Slab summation of (partial r=0pmod5) gives

[
F_i(s)equiv w_ipmod5
	ag{3}
]

for every cut.

The candidate sector-Mazur quantity is

[
Gamma_L
=
rac1{L^2}sum_w p_w(mathbb E_wR_i)^2.
	ag{4}
]

This note does not assume that (Gamma_L) is nonzero uniformly.

## 2. Collapse from 125 sectors to one cut

Spatial translation by one step in direction (i) commutes with (T) and
preserves every full winding sector. Therefore each fixed-(w) thermal state
has the same expected flux through every cut:

[
mathbb E_wF_i(s)=mathbb E_wF_i(0).
]

Using (2),

[
oxed{mathbb E_wR_i=L,mathbb E_wF_i(0).}
	ag{5}
]

Now retain only the single winding coordinate

[
A:=W_iinmathbb F_5.
]

Put

[
p_a=P(A=a),qquad
f_a=mathbb E[F_i(0)mid A=a],
]

and

[
H_L:=sum_{ainmathbb F_5}p_af_a^2.
	ag{6}
]

Conditioning on the complete (w) is finer than conditioning on (A).
Apply conditional Jensen to the random variable
(mathbb E[F_i(0)mid W]):

[
sum_w p_wigl(mathbb E_wF_i(0)igr)^2
ge
sum_a p_aigl(mathbb E[F_i(0)mid A=a]igr)^2.
]

Together with (4)-(5),

[
oxed{Gamma_Lge H_L.}
	ag{7}
]

Thus the candidate all-frequency chain of #1213 would give, at its declared
scope, (Delta_L(q)ge H_L) for every allowed nonzero temporal character.

No equality between (Gamma_L) and (H_L) is claimed.

## 3. Exact Fisher-information identity

Write (F=F_i(0)). Introduce only a finite real source at this one cut:

[
p_a(h)
=
rac{mathbb E[e^{hF}{f1}_{A=a}]}
     {mathbb E[e^{hF}]}.
	ag{8}
]

Charge conjugation preserves the unsourced thermal state and sends

[
(F,A)mapsto(-F,-A).
]

Hence

[
mathbb E F=0.
	ag{9}
]

Differentiating the finite sums in (8) at (h=0) gives

[
p_a'(0)
=
mathbb E[F{f1}_{A=a}]
-p_amathbb EF
=
p_af_a.
	ag{10}
]

Every (p_a>0), because all full winding sectors are nonempty and have
positive thermal trace. Therefore

[
oxed{
H_L
=
sum_arac{(p_a'(0))^2}{p_a}.
}
	ag{11}
]

The right side is the classical Fisher information at zero source of the
five probabilities (p_a(h)).

This is a mathematical finite-state identity. It does not assert a physical
meter, sampling law or information-theoretic ontology.

## 4. Two discrete twist derivatives are enough

Let (zeta=e^{2pi i/5}). Because of (3),

[
zeta^{kA}=zeta^{kF}
qquad(kinmathbb Z).
	ag{12}
]

Define

[
m_a:=mathbb E[F{f1}_{A=a}]=p_af_a
	ag{13}
]

and the two nontrivial cut-character derivatives

[
C_k
:=
mathbb E[Fzeta^{kA}]
=
mathbb E[Fzeta^{kF}],
qquad k=1,2.
	ag{14}
]

Charge conjugation gives

[
p_a=p_{-a},qquad
m_{-a}=-m_a,qquad
m_0=0.
	ag{15}
]

Five-point Parseval applied to (m_a) gives

[
sum_{k=0}^4
left|sum_a m_azeta^{ka}ight|^2
=
5sum_a m_a^2.
]

The zero mode is (mathbb EF=0), and the (k=4,3) terms are complex
conjugates of (k=1,2). Hence

[
oxed{
|C_1|^2+|C_2|^2
=
5(m_1^2+m_2^2).
}
	ag{16}
]

Also (2p_1+2p_2+p_0=1), so (p_1,p_2le1/2). Therefore

[
egin{aligned}
H_L
&=
2rac{m_1^2}{p_1}
+
2rac{m_2^2}{p_2}\
&ge4(m_1^2+m_2^2)\
&=
oxed{rac45(|C_1|^2+|C_2|^2)}.
end{aligned}
	ag{17}
]

There is also a useful one-mode inequality which does not use (15).
Since conditional expectation is the orthogonal (L^2) projection,

[
C_k
=
mathbb E[
  mathbb E(Fmid A)zeta^{kA}
].
]

Cauchy and (|zeta^{kA}|=1) give

[
oxed{H_Lge |C_k|^2,qquad k=1,2.}
	ag{18}
]

Thus one uniformly nonzero cut-character derivative is sufficient.

## 5. Normalized finite twist source

Define

[
Phi_k(h)
=
rac{mathbb E[e^{hF}zeta^{kF}]}
     {mathbb E[e^{hF}]}.
	ag{19}
]

This is a normalized finite source insertion. From (9),

[
oxed{Phi_k'(0)=C_k.}
	ag{20}
]

On the character carrier the factor (zeta^{kF}=zeta^{kW_i}) is the
conserved one-form winding character. Therefore (19) is legitimately a
finite cut-twist source trace in that representation.

No identification with a conventional helicity modulus is made here.
A primal gauge-field seam formula is also not used, so no unproved seam sign
or boundary-twist normalization enters the theorem.

Combining (7), (17) and the candidate #1213 chain gives the explicit
sufficient route

[
oxed{
Delta_L(q)
ge
Gamma_L
ge
H_L
ge
rac45
left(
|Phi_1'(0)|^2+|Phi_2'(0)|^2
ight)
}
	ag{21}
]

for every allowed nonzero (q), at the combined candidate scope.

Consequently, if for all sufficiently large even (L)

[
|Phi_1'(0)|^2+|Phi_2'(0)|^2
ge rac54delta-o(1)
	ag{22}
]

with (delta>0), then the same one-sided ordered-limit argument of #1213
gives a joint infrared coefficient at least (delta).

This is a sufficient condition, not a proved property of the fixed model.

## 6. Exact reconstruction from five twists

Put

[
phi_k:=Phi_k(0)=mathbb E[zeta^{kA}].
]

Finite Fourier inversion gives

[
oxed{
p_a
=
rac15sum_{k=0}^4zeta^{-ka}phi_k,
qquad
m_a
=
rac15sum_{k=0}^4zeta^{-ka}C_k.
}
	ag{23}
]

Therefore the complete single-cut statistic (H_L) is determined by five
twist partition ratios and their first cut-source derivatives. The 125
sector means are not individually required for this sufficient P1 route.

## 7. Falsification boundary

There is no purely topological positive lower bound on (H_L).

For example, a residue-one distribution may mix (F=1) and (F=-4) in
the ratio (4:1), producing zero conditional mean; residue two can similarly
mix (F=2) and (F=-3) in the ratio (3:2). Pair these distributions by
charge conjugation and add any symmetric residue-zero part. Then

[
H_L=0
]

while (F) has positive variance and all congruence conditions are respected.

Thus (7)-(23) genuinely isolate a phase-dependent quantity. The remaining
fixed-model theorem is to prove a nondegenerating cut-twist derivative, not
to derive positivity from the winding congruence alone.

Full Xi, R3, P2, S7, the massless-phase row and the physical photon remain
open. The external rigorous literature checked for this continuation does
not supply an exact theorem for this selected (N=5) action at this point.
