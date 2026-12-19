# Can the receiver select what counts as a step?

**NON-CANONICAL · L1 · [#2378](https://github.com/mathorn1973/twist-j/issues/2378) · [exact check](changes.py)**

The [event clock](EVENTS.md) starts with active B as its declared section. Here we start one step earlier. Allow **any binary question about which local words changed over a whole tick**. No branch, activity decision, numerical clock size or preferred rail is given. Which question permits a nonconstant local label to keep updating from just that answer?

For the [minimum-cost receiver family](RECEIVER.md) exactly one question works up to complementation. **Did CORR change?** Its yes answers coincide with active B at this receiver. The finest reversible label counts their parity. The finest label with irreversible overwriting can also tell whether the last tick was active.

## 1. The interface

For successive full local rows x and y at Y let $a(x,y)$ record which words changed. The changes on $r0,r2$ coincide since $r2=-r0$. Use three bits in the order material, CLK, CORR. The only attained patterns are
$$
000,\quad010,\quad011,\quad110,\quad111.
$$

Choose any function Q of this pattern. A label D is a fixed function of the **present local row**. Require arbitrary functions $F_b$ such that
$$
D(y)=F_{Q(a(x,y))}(D(x))
$$
on every observed transition in every launch. Only realized inputs and transitions impose conditions. In the reversible version each $F_b$ must be injective on its realized inputs. Equivalently, each partial update can be extended to a permutation of the finite label set. The reader receives the answer to Q. It need not predict that answer before the transition. On this family the winning answer is also available directly from the arriving CLK by the test $q(CLK)>10$. No separate copy of the old CORR is then needed to deliver it. This equivalence is checked after the question has been selected.

A constant D always works. We ask when two labels are possible, without specifying their meaning. For binary Q fix $Q(000)=0$ to remove the trivial change of names. This leaves sixteen questions including the constant one.

## 2. Even the full pattern has a small limit

Write N for an idle row, O for an active row with odd CLK and E for an active row with even CLK. They are observable on Y alone by the cost and parity tests of the [field formula](CLOCK.md). We first prove that even with the full pattern, D must be constant on each of N, O, E. This is an upper bound on any question of the pattern. It does not assume the answer in advance.

All launch histories pass through the same blank at cut 0. From that blank the first two masks are $111,111$ for both gains and all phases. Thus the labels at cuts 1 and 2 are fixed across launches. For fixed gain the mask sequence does not depend on the two phases. The first nine masks are

| G | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| J | 111 | 111 | 011 | 111 | 111 | 111 | 111 | 111 | 110 |
| I | 111 | 111 | 111 | 111 | 111 | 111 | 111 | 111 | 110 |

At J on cut 3 the first material word stays fixed because $u_2=Ju_1$. All rows follow by substitution of the two active forms. At each fixed gain, rephasing both sectors together makes cuts 1 and 7 agree, as well as 2 and 8, 3 and 5, 4 and 6. These use $u_4=-\rho^{-1}u_1$ and $u_3=-\rho^{-2}u_2$. Equal labels at 4 and 6 have equal successors at 5 and 7, then at 6 and 8. Thus odd active positions share one label and even active positions share one, across both gains.

Cuts 9 and 10 are blank. In each further block of ten the only moving local word is CLK, with four nonzero values repeated twice followed by two zeros. Starting at the blank the pattern $010$ occurs five times, each with a $000$ repetition. Each repetition fixes the current label. The first and fourth nonzero values can be matched by rephasing. Hence the action of $010$ on the blank's orbit identifies positions 1 and 4, and positions 0 and 5. It fixes the entire orbit since $\gcd(3,5)=1$. All idle rows carry the blank's label.

## 3. Which distinctions are forced?

The complete transition table on this upper bound is

| From | Mask | To |
|---|---|---|
| N | 000 or 010 | N |
| N | 111 | O |
| O | 111 | E |
| E | 011 or 111 | O |
| E | 110 | N |

Giving 111 the same answer as 000 or 010 forces $\mathrm N=\mathrm O$ from N. Giving it the same answer as 110 forces the same equality from E. Giving 011 the same answer as 110 also forces it from E. Once $\mathrm N=\mathrm O$, applying 111 forces E to agree as well.

Consequently any useful binary question must give 111 the other answer from all of 000, 010, 110. It must put 011 with 111. The resulting bit is precisely the change of CORR. The table realizes three labels. With yes input the update sends $\mathrm N,\mathrm E$ to O and O to E. With no input every realized source goes to N. No transition out of O carries the answer no.

For an injective update, the common 111 image of N and E forces $\mathrm N=\mathrm E$. The remaining two states are read by $[CORR\ne0]$. CORR changes precisely on active B for this family, alternating between zero and a nonzero value during the train. The unique update of the two labels is a swap on change and a hold otherwise, up to naming and completing the unused transitions.

If Q may have more than two answers and the updates are injective, every useful question must still separate CORR change from no change. The only extra cases are a merge of 011 with 000 or 010, and now their sources E and N coincide. In the unrestricted deterministic model a three-label reading survives either of these two single merges. Thus the binary restriction matters to one version of the result.

## 4. Scope and reproduction

This uses a fixed site, a chosen family of launches, local words as the memory carrier and the support of a change as the permitted question. It does not assume which words bear a clock. An observer receiving arbitrary word values, distinguishing pre-B and post-B cuts or allowed to store a private counter has a different problem. In particular a matching bit is not part of this label. Counting every tick from a single local snapshot would violate the repeated-blank constraint.

Run `python3 -B changes.py` here, or use the following at the repository root.

~~~sh
python3 -B notes/C-H3-SIGN-RETURN-N/changes.py --canon reproduce/h3-referenced-record/verify.py
~~~

The program compares both matchings for all 200 launches and constructs 841 distinct local rows and 1,541 distinct directed transitions. It identifies forced equalities directly on those rows, without initializing any N, O or E classes. It tests all sixteen binary questions, the full change pattern and every single merge across the proposed separation, with and without injectivity. The proof and enumeration use the same H3 law.
