# PROMO-C-U-NATIVE-CARRY-WRITE-N: native write, proof and first-run record

**NON-CANONICAL / NO AUTHORITY / NO PUBLIC STATUS CHANGE.**

Outcome: the unchanged native U does compute the unit carry a -> floor((a+1)/5) after the specified affine input loading, deposits it in a different checkpoint sector, and protects that bit forever under its subsequent evolution. This uses the initialization transient explicitly excluded from the existing synchronized no-write theorem. It is a one-shot predicate writer, not a supplied recurring physical apparatus.

## 1. First execution: candidate-C

Preregistration: this issue. Complete source frozen in comment 5652485189 and publicly read back before its first scientific execution.

- Source: audit.py, ASCII/UTF-8, LF, one final newline, 7159 bytes.
- Source SHA-256: `9ae734494bda9de4b40f4c096964aa2c65a604516249a5e45979eaed4c3a2886`.
- Environment: Debian GNU/Linux 13 (trixie), x86_64, Python 3.13.5.
- Command: `env PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C.UTF-8 TZ=UTC python3 -I audit.py`.
- Exit: 0. Stderr: 0 bytes.
- Stdout: 574 bytes, SHA-256 `ac8947dd1199196c1eca5b79a5093c33b20edbb3ca41735c6264fa4dc8fbb62d`.
- No failed scientific execution preceded this run. No source, target or threshold changed after freezing.

```text
A NATIVE: 15625 states, five exact maps; 6250 synchronized states, both bits PASS
B WRITE: selected words bbd,cce,dbd,ebd,ace; stored carry 0,0,0,0,1 PASS
C PHASE CLASS: 011,110
D READY CONTROL: zero pointer alone insufficient; (input,wrong output)=[(4, 4)]
E PRODUCT: actual prefix correct at tick 2; arbitrary-tail retention from tick 3
F CONDITIONAL BANK: fixed increments 0..30; complete unit-carry counts through 128 PASS
G RESET BOUNDARY: no W-changing native edge on X14; carry is not affine
RESULT 198909 exact assertions PASS; NON-CANONICAL; one local architecture
```

This is one x86_64 lane, not independent-agent confirmation or a public two-architecture gate. Universal retention rests on the algebraic induction below, not a long finite run. The existing native witness was read, not imported or rerun.

## 2. Basis and scopes

Public Canon v85, main and peeled tag `7243f81016508574bf731b53d48b54303a6ff03d`, content `f7b98cb701f120d1cf807955aea1ee035d8376fe`, declared Canon SHA-256 `c96d06521305c7c6ab046de0be62a3309f05908eb8a82ed1f1f1c86575718a41`, 617994 bytes. STATUS, unchanged POLICY/AGENTS, CORE, relevant FRONTIER/REGISTRY and the actual native-memory proof were read. Publication replay 34748407379 is now successful, including activation and release-asset checks. No new local full Canon replay is claimed.

The exact current generators, U-NATIVE-INVARIANT-AND-NOWRITE and the conditional CSUM loading from KERNEL-WEDGE-COUPLING are inputs. The attached #985 package is a reference only. Scope is L1 exact finite arithmetic. A receiver/source split, finite product carrier, preparation and labels are mathematical interfaces, not adopted physical subsystems. No physical source port, source-preservation law, spatial disconnection, energy law, error correction, realized occurrence, Born measure, SI result or L2-L6 gate is supplied.

## 3. Source, ready and native write: candidate-T

Let x=(p1,p4,p1p,p4p,q,r), z=sum x modulo five, and

    T_t(x)=g_((z+2t) mod5)(x),
    U(n,x)=(n+1,T_(theta_n)(x)), theta_n=s2(n) mod2.

The actual origin prefix is 011. Define

    A(x)=p1+p1p mod5,
    B(x)=p4+p4p mod5,
    W(x)=A(x)^2 mod5,
    E(a)=(0,0,0,0,a+1 mod5,0), a=0,...,4.

The source representative set, affine offset, common ready, pointer and start convention are choices. They are not claimed forced by J. All receivers begin with the SAME four zero pistons and r=0. The source is in q only, while W(E(a))=0 for all five inputs.

For F=T_1 o T_1 o T_0 the complete exact table is:

| a | initial q | chronological selected word | F(E(a)) | A | W |
|---|---|---|---|---|---|
|0|1|b,b,d|(2,1,3,4,0,1)|0|0|
|1|2|c,c,e|(2,1,3,4,0,1)|0|0|
|2|3|d,b,d|(0,0,0,0,4,2)|0|0|
|3|4|e,b,d|(0,0,0,0,4,2)|0|0|
|4|0|a,c,e|(0,0,1,3,1,1)|1|1|

All endpoints have z=1. Thus

    A(F(E(a)))=W(F(E(a)))=floor((a+1)/5).

The carry is in the piston pointer after the interaction, not recomputed from the original source at each later read. It is not a reversible complete digit adder: 0/1 and 2/3 merge in the full single-cell endpoint. Those mergers are retained.

## 4. Direct quotient proof, not only a finite scan: candidate-T

The actual generators act on the closed quotient (z,A,B) as follows, all modulo five:

|generator|z'|A'|B'|
|---|---|---|---|
|a|z|B|A|
|b|-z|-A|-B|
|c|2-z|4-A|2-B|
|d|2-z|-A|-B|
|e|3-z|-A|-B|

In c the r contributions cancel in B. Starting from (z,0,0), the 011 selector sequence gives (1,1,3) for z=0 and (1,0,0) for every nonzero z. The five selected words in the table prove this by three substitutions each. Therefore the final A is the exact zero indicator of the input trace:

    A_after=1-z^4,
    A_after=1-(a+1)^4=carry(a).

The input map is affine and did not precompute this degree-four predicate. It is the state-dependent native selector during the transient that performs the nonlinear step. In the positive case c actually fires at tick one; it is not externally scheduled as a silent generator on X14.

This is another analytical proof by the same session, not blind independent confirmation.

## 5. Protected retention and loss of source dependence: candidate-T

On X14={z=1 or4}, bit zero selects b or e and bit one selects d or b. The table gives

    z(next)=4 for bit zero and 1 for bit one,
    A(next)=-A(x),
    W(next)=W(x).

Hence X14 is closed and induction gives

    W(x_n)=carry(a) for every n>=3

under ANY subsequent control word, including the fixed native driver. Raw A merely alternates sign. The squared pointer is constant without any saved source, original q or absolute counter in its readout. The whole checkpoint need not become constant.

This is a functional source-independent record channel: its reduced post-write dynamics is A -> -A. It is not a theorem that physically removing or perturbing arbitrary coordinates cannot disturb the device.

The public U-NATIVE-INVARIANT-AND-NOWRITE theorem is not refuted. It excludes a permanent write beginning within the synchronized class. Here the carry-one input has initial z=0 and the change occurs before synchronization, a domain the source theorem explicitly leaves outside its negative claim.

## 6. Phase and ready conditions: candidate-T / finite classification candidate-C

The complete eight-word classification on the frozen prepared inputs gives exactly 011 and 110 as three-bit prefixes with all endpoints in X14 and the right binary table. This does not make the start phase free.

The second surviving prefix is also explained algebraically. For arbitrary initial (z,A,B), substitution in the quotient table gives, for 110,

    z'=4,
    A'=-A-1_[z=0],
    B'=-B-3*1_[z=0].

At A=B=0 this returns minus the carry, with the same square. In native time the theorem applies to a newly supplied prepared receiver at a start N with the specified actual next three bits. It does not provide the mechanism for that preparation.

The negative ready control E_pert(a)=(0,1,0,0,a,0) preserves both initial W=0 and input trace a+1. At a=4, prefix 011 gives W=4 rather than 1. Thus a zero displayed pointer alone does not specify the complete ready state in that phase.

Analytical clarification, not a revised audit target: for general (z,A,B), 011 yields A'=-A for nonzero z and A'=B+1 at z=0. The frozen A=B=0 suffices. The 110 formula needs only A=0 after loading the right trace. None of this selects a physical ready family or guarantees perturbation stability.

## 7. Affine loading is explicit; physical loading is not derived

For source u(a)=(0,0,0,0,a,0) and receiver ready r0=(0,0,0,0,1,0), the registered algebraic CSUM satisfies

    C(u(a),r0)=(u(a),r0+u(a))=(u(a),E(a)).

It preserves the source and is inverted by subtraction. No target truth table is used in the loader. After loading, the receiver uses three actual unchanged native U steps; subsequent W readback requires no source interaction.

CSUM timing between physically identified cells, source holding, availability of fresh r0 and synchronization remain unprovided. The combined source-plus-receiver system is not identified with the canonical single-cell Omega. Without a separately retained source copy, the native write has the explicit mergers above. Involutive named generators do not make a state-selected global map injective on this source class.

## 8. Completed zero is not the first excursion of W

On 011, input a=1 has a temporary W=1 after tick one and then the correct W=0. Therefore the first 0-to-1 crossing is NOT a correct carry-event rule. The five data outputs are already right after tick two, but the carry-one state then still has z=2. Its prescribed third bit enters X14. The arbitrary-tail protection starts at tick three.

In an EXPLICIT extra product of two independent cells sharing one driver, take the data cell E(a) and a constant cell E(4). Use the constant cell's W as a chosen protocol-completion flag C. Initially (C,W)=(0,0). At ticks two and three it is (1,carry(a)), and it remains so under the actual continuation, with arbitrary-tail protection after tick three. A transient wrong data one at tick one is masked by C=0.

This distinguishes the chosen NOT-READY label from completed logical zero inside that product protocol. The extra completion cell is preloaded, not a physical incoming-event detector. The product carrier is additional comparison data, not the canonical Omega. A single W=0 does not distinguish physical BLANK from a completed zero-valued arrival.

## 9. Conditional bank and complete carry arithmetic: candidate-T

For fixed h>=0 write h=5t+r, 0<=r<5. Four fresh native zero detectors with input traces q=a+i, i=1,...,4 give stable bits

    w_i=1_[a+i=0 mod5].

Among i=1,...,r, one equality occurs exactly when a+r>=5. Therefore

    floor((a+h)/5)=t+sum_(i=1)^r w_i.

Here h is fixed context or separately retained information. The formula does not recover an unrecorded h.

For a supplied unit-increment sequence a_j=(a0+j) mod5, load a fresh receiver for each carry. Then

    a_(j+1)=a_j+1-5 carry(a_j),
    sum_(j<M) W_j=floor((a0+M)/5).

After writing, the integer sum needs no original digits. One stored wrap does not disappear when the lower residue returns to zero.

The audited finite bank consists of separately prepared copies. Neither new receiver creation nor sequential physical loading is supplied. The lower-digit sequence, source interaction, bank, addresses and timing are extra protocol data. No unbounded register, perpetual supply of writable cells or complete autonomous multi-cell implementation is inferred.

## 10. Reset and affine-class boundaries: candidate-T

Every completed receiver is in X14. Since all native edges there preserve W, no subsequent native control sequence resets a stored one to zero or overwrites a stored zero by one. Waiting is not a reset. This primitive is a one-shot initialization write.

Fresh source-dependent loading can leave X14, but it is an interaction/preparation, not mere time evolution of the same receiver. Supplying that operation while preserving older records is the remaining physical and architectural obligation.

The scalar carry is not affine over F5: an affine f with f(0)=f(1)=0 must be zero, whereas carry(4)=1. Thus fixed affine gates with affine source/ancilla encoding and affine readback cannot implement it. This does not exclude the actual transient U selector, which is state-dependent, or arbitrary nonlinear decoder postprocessing. The new construction pinpoints the native nonlinearity rather than falsely calling U globally affine.

## 11. Disposition

**candidate-T:** a genuine one-shot native carry predicate write on the specified prepared family, all-future protected pointer retention, source-independent functional readback, and the exact conditional loading/bank/reset boundaries.

**candidate-C:** 198909 exact finite assertions, including every native state for generator transcription, every synchronized state and both controls for the retention premise, all prepared inputs and three-bit words, actual-time and continuation regressions, ready/completion tests and finite bank identities.

**Not provided:** an endogenous physical source port, fresh receiver supply, actual loading/scheduling, a reusable native accumulator, material reset, physical occupancy/event semantics, error-corrected stability, energy accounting, measured apparatus identification, Born probabilities or a L1-to-L5/L6 gate. The Gaussian meter of #985 is not thereby physically realized.

No public status, Canon, Registry, Frontier, gate, workflow, release or existing probe is changed. The issue preserves the complete preregistration, source and outcome. A later author-correct file intake or formal promotion needs its own repository procedure.

Author: A. M. Thorn. Original proof and code: Apache-2.0. No third-party code included.
