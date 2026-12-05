# PROMO-C-H3-SIGNED-CURRENT-PHASE-READ-N

NON-CANONICAL. No authority. L1, unchanged H3 transport and collision on the periodic 8 by 4 field. Claim [#2181](https://github.com/mathorn1973/twist-j/issues/2181). Frozen [preregistration](https://github.com/mathorn1973/twist-j/blob/85e7d2fb34b853de972b8ef71be5504f6e84d422/notes/C-H3-SIGNED-CURRENT-PHASE-READ-N/PREREG.md).

## A single outgoing word reads the incoming current and phase [candidate-T]

One fixed receiver receives a material pulse from its vertical neighbour and a radiation pulse from its horizontal neighbour. After one complete tick the scalar account of its CORR rail obeys
\[
Q_{\rm CORR}=20+5I,\qquad I\in\{-1,0,+1\}.
\]
Here \(I\) is the oriented integer intake on its first material rail. This scalar is independent of the five incoming phase codes. The full CORR word also resolves the phase in the specified ring basis. Both incoming observer labels are withheld from the output decoder. All fifteen full preparations have \(Q=383\), with identical complete initial accounts. The receiver starts with the same fixed material reference in every trial.

Write \(R=\mathbb Z[j]\), \(\Phi_5(j)=0\), \(\rho=j^2\), \(J=1+\rho\), \(D=1-\rho\), \(v=1-J^2\) and \(b=-(1+J^2)D\). The [upstream kernel](../../reproduce/h3-referenced-record/verify.py) pairs each rail by parity before applying its onsite involution. At the receiver the initial tuple is \((0,b,0,0)\). The donor material pair is \((2sv,2sv)\); the arriving radiation is supplied by a separate CORR donor carrying \(-4J\rho^k\). The full coordinate placement and reserve permutations are in [PREREG.md](PREREG.md).

The first material rail admits and gains \(sDv\). The second refuses because its receiver word \(b\) is odd modulo 2. Since \(Dv=-1-3j^2-j^3\), the fixed projection \(\ell(a)=a_3-a_1\) of the gain gives \(I=-s\). After transport the receiver has radiation words \((0,-2JD\rho^k)\). Their half-difference \(f=JD\rho^k\) and mean \(-f\) are common to all three current cases at fixed \(k\).

For \(s=+1\) the material half-gap is \(D\). Collision B1 sends \(f\) to \(f/J\). For \(s=-1\) the material half-gap is \(J^2D\). Collision B2 sends \(f\) to \(Jf\). For \(s=0\) the material difference is odd and B0 passes the word unchanged. The outgoing CORR is the radiation mean minus its updated half-gap. Put \(h(a)=a\bar a\) and \(\varphi=-(\rho+\rho^{-1})\).

| Measured \(I\) | Collision | CORR at the receiver | \(h({\rm CORR})\) | \(Q_{\rm CORR}\) |
|---:|:---:|---|---|---:|
| \(-1\) | B1 | \(-(J+1)D\rho^k\) | \(8-\varphi\) | 15 |
| \(0\) | B0 | \(-2JD\rho^k\) | \(12-4\varphi\) | 20 |
| \(+1\) | B2 | \(-J(J+1)D\rho^k\) | \(17-9\varphi\) | 25 |

In particular \(h(D)=2+\varphi\), \(h(J)=2-\varphi\), and \(h(J+1)=5-2\varphi\). Taking the real-subfield trace gives the scalar column. This is an algebraic corollary of the preregistered three output words. Each row has five distinct words because its multiplier is nonzero and \(\rho\) has order five. Given the single output, take its scalar to select the row and compare against its five rotations to recover \(k\). The [full output](EXPECTED.txt) lists the 15 integer tuples.

## What reaches the next cell [candidate-T]

At the next horizontal matching the receiver is coupled to the blank CORR rail at \((7,0)\). Its read immediately after C has six possible values. The zero-current family writes \(-JD^2\rho^k\), five distinct nonzero words. All ten nonzero-current inputs leave the blank neighbour at zero.

This six-value ceiling holds for every common fixed neighbour word \(w\) on this one transfer. In \(R/2R=\mathbb F_{16}\) (the order of 2 modulo 5 is 4), write \(G=\langle\rho\rangle\). The five zero-current words reduce to zero. The two remaining families reduce respectively to the five distinct elements of \(JG\) and \(J^2G\), since \(D=J\) and \(J+1=\rho\) in characteristic two. To see that the cosets are distinct, \(J^5=\rho+\rho^{-1}\) in this field, and \(\rho+\rho^{-1}\) satisfies \(x^2+x+1=0\). Hence \(J\notin G\), and \(J\) generates the three-element quotient \(\mathbb F_{16}^{\times}/G\).

For a word \(c\) in the same residue class as \(w\), the neighbour receives \(w+D(c-w)/2\), an injective function of \(c\). All incompatible inputs leave \(w\) itself. The nonempty residue classes have sizes five or one. Each possible fixed \(w\) therefore gives at most six distinct outputs. The blank case attains the bound. This argument covers exactly the specified one-edge read at the next transport cut.

## Controls and physical scope

**[candidate-C]** Both exact implementations checked the fifteen baselines and forty-five controls. Removing the incoming wave gives zero CORR at the receiver. Removing the receiver's material reference makes both matter rails acquire the same word and erases the current sign from the output. Simultaneously reversing all material inputs and the reference preserves every radiation coordinate and event tag over both ticks. All 60 complete fields rewind. The per-control initial accounts and 16 residue classes appear in the [native run](EXPECTED.txt) and the [blind check](BREAK.txt). [Replay instructions and Git pins](RUN.md).

**[candidate-T, scope]** At fixed current, changing \(k\) rotates all initial radiation, including the reserves, by a common power of \(\rho\). Transport commutes with that rotation and the B tests use Hermitian norms. By induction every matter history and every collision tag is independent of \(k\) at all times. Reading \(k\) from the raw word assumes a fixed ring basis. An internal material record of phase would require a relative phase comparison against a separately fixed reference or another specified phase-sensitive interaction.

The earlier [signed-center obstruction](https://github.com/mathorn1973/twist-j/blob/914e93542b7dc7361bbf40f9ac1cc5e5351cd2a6/probes/P-H3-PHASE-CURRENT-REST-1/DERIVATION.md) keeps outgoing radiation invariant on its symmetry-paired preparations. Here the receiver keeps the same asymmetric material word when the incident current flips. It resolves that local current only in the specified incoming family. \(Q_{\rm CORR}\) is a quadratic integer account on one rail. Assigning the material input to an electron, its sign to electric charge, or the wave to a single photon would require independent source and measurement criteria. No species assignment is proposed for promotion.
