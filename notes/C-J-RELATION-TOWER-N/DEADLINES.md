# Correction deadlines: arbitrary finite delays on actual Collatz prefixes

**NON-CANONICAL / NO AUTHORITY.** Candidate `C-J-RELATION-TOWER-N`.
Owner: A. M. Thorn / Codex-Relation-Tower-20261130.
Claim: <https://github.com/mathorn1973/twist-j/issues/2173>.
Placement: NOT_APPLICABLE, pure arithmetic and observation.

The results below are **candidate-T: written proofs**. The frozen finite
audit is PREREG.md, commit `c48a4efca2b040610a8b26a5134ad0e3eb850de8`.
This document records no completed scientific execution. Its argument uses
integer polynomial arithmetic and finite congruences. The equivalent
2-adic formulation is stated explicitly where used. No mathematical priority,
physical realization or positive Collatz convergence is claimed.

## 1. Maps, observation and the meaning of an omitted correction

For every integer n let b=n mod 2 in {0,1}, and define

    S(n) = (3^b*n+b)/2,
    delta(n) = (n-n^2)/2.

Then, as an exact integer identity,

    S(n) = delta(n)+(n+b)^2/2.                         (1)

Let x_t=S^t(x_0), with x_0 a positive integer. A second trajectory starts
at y_0=x_0. At a declared finite set I of times it uses delta(y_t); at
all other times it uses S(y_t). The omitted correction is evaluated at
the CURRENT modified state. It is not the correction evaluated at x_t.
The modified trajectory may be negative.

The observer reads only the parity of each state. A first difference at
time D means equal parities at every time 0,...,D-1 and different parities
at D. This convention includes the parity of the initial state.

Write e_t=x_t-y_t. As long as the two parities agree, with common value b_t,

    S(x_t)-S(y_t) = 3^b_t*e_t/2.                     (2)

Consequently each ordinary step lowers the 2-adic valuation of a nonzero
even difference by exactly one. This uses the fact that 3 is odd, and is
valid for negative as well as positive states.

For a nonzero correction at time t define

    k_t = v_2(x_t+b_t),
    m_t = (x_t+b_t)/2^k_t,
    d_t = t+2*k_t.                                  (3)

On a positive original trajectory k_t is finite and at least one, and m_t
is odd. On the full integer domain the states 0 and -1 have zero correction;
they do not have a finite deadline under (3).

## 2. One correction and a common deadline

If the first and only omitted correction is at t, then

    e_(t+1) = 2^(2*k_t-1)*m_t^2.

Equation (2) applies until the first parity difference. It follows that this
first difference occurs exactly at t+2*k_t. This proves the deadline in (3).

Now suppose every selected correction has the same deadline d. In particular
every selected t is at most d-2. Define, for 0<=t<=d,

    q_t = e_t/2^(d-t).                               (4)

Induction proves that q_t is an integer and that the two trajectories have
equal parities before d. An ordinary step gives

    q_(t+1) = 3^b_t*q_t.                             (5)

At a selected time, d-t=2*k_t and x_t+b_t=2^k_t*m_t. Thus

    y_t+b_t = 2^k_t*(m_t-2^k_t*q_t),

and the exact update is

    q_(t+1) = 3^b_t*q_t+(m_t-2^k_t*q_t)^2.           (6)

This establishes integrality in (4), rather than assuming it. The newly
added square in (6) is odd. For a nonempty set of selected times q becomes
positive at the first selection and remains positive. In particular q_d>0.

After d there are no further selected times. Applying (2) until the first
parity difference therefore gives the exact observation law

    first difference = d+v_2(q_d).                  (7)

Equations (4)-(6) have been proved for selected corrections with a common
deadline. They are not asserted unchanged for arbitrary unequal deadlines.

## 3. Odd-square form and the first three bits

For a selected time i put

    z_i = m_i-2^k_i*q_i,
    s_i = sum(b_t, t=i+1,...,d-1),
    theta_i = s_i mod 2.

Every z_i is odd. Unrolling the updates gives the exact identity

    q_d = sum(3^s_i*z_i^2, i in I).                 (8)

Absorb each even power of 3 into its corresponding odd coordinate. Then

    q_d = sum(u_i^2, theta_i=0)
            +3*sum(u_i^2, theta_i=1),               (9)

with every u_i an odd integer. If N_0 and N_1 count the two values of theta,

    q_d = N_0+3*N_1 mod 8.                          (10)

The final endpoint in s_i is d-1, not d. The state at time d has already
been reached when q_d is read.

For an odd number of corrections, (10) is odd and (7) gives no additional
delay. For two corrections the possible residues are 2,4,6 modulo eight,
giving an additional delay of one or two, respectively. If i<j are the two
selected times, direct factoring after the second selection gives

    Q = 3^s*m_i^2+z^2,
    s = sum(b_t, t=i+1,...,j),
    z = m_j-2^k_j*3^(sum(b_t,t=i+1,...,j-1))*m_i^2.

The first difference is exactly d+1+(s mod 2).

For four corrections, N_0=N_1=2 is the only count giving zero modulo eight.
This removes the two-correction bound, but does not yet prove that arbitrary
depth is realizable by actual trajectories. The coordinates in (9) are not
independent inputs: they come from the original trajectory and the preceding
modified steps. Sections 4-6 address that constraint.

## 4. Any requested suffix-parity word has an actual prefix construction

Fix N>=1 and any desired word theta_1,...,theta_N in {0,1}. Define

    k_N = 1,
    k_i = 2*k_(i+1)       if theta_i != theta_(i+1),
    k_i = 2*k_(i+1)+1     if theta_i == theta_(i+1),
    d = 2*k_1,
    t_i = d-2*k_i,
    e_0 = 0,
    e_i = d-k_i.                                   (11)

Choose alternating run parities eta_i, with eta_N=1-theta_N. The complete
binary word b_0,...,b_(d-1) is defined by the following disjoint intervals:

    b_t = eta_i             for e_(i-1) <= t < e_i, i=1,...,N,
    b_(d-1) = 1-eta_N.                              (12)

Because k_N=1, e_N=d-1; thus (12) fills exactly d positions. The intervals
are consecutive constant-parity runs, with a change of parity at every e_i.
The final displayed bit terminates the last selected run.

The first selection is t_1=0. For every i>1,

    t_i-e_(i-1) = k_(i-1)-2*k_i in {0,1}.            (13)

Thus a selection may occur one position inside its run. It is not always
the start of that run. In every case it lies in the declared run and

    e_i-t_i = k_i.                                 (14)

For an even run, v_2(x_t) is its remaining length. For an odd run the exact
identity S(x)+1=3*(x+1)/2 shows that v_2(x_t+1) is its remaining length.
Therefore any trajectory realizing (12) has precisely the depths k_i at
the selected times t_i, and all their deadlines equal d.

It remains to check the suffix word. The suffix after the last selection
contains just the final bit, so its parity is theta_N. Between selected
times t_i and t_(i+1), excluding the first and including the second, there
are k_i-1 bits of parity eta_i and k_i-2*k_(i+1)+1 bits of parity 1-eta_i.
The parity of this interval is

    eta_i*(k_i-1)+(1-eta_i)*(k_i-2*k_(i+1)+1)
       = k_i+1 mod 2.                              (15)

The backward rule (11) makes this theta_i XOR theta_(i+1). Consequently
every selected suffix has exactly its requested parity theta_i.

### Realizing the word by positive integers

For any length-d binary word define

    B = sum(b_t),
    C = sum(b_t*2^t*3^(sum(b_u,u>t))),
    a = -3^(-B)*C mod 2^d,

where a is the least nonnegative residue. The corresponding affine identity is

    2^d*x_d = 3^B*x_0+C.                            (16)

The parity map from Z/2^d Z to length-d binary words is a bijection: a
difference of valuation k<d first changes parity at position k, by (2).
Thus (16) determines the unique realizing class. Every input

    x_0=a+2^d*h, h>=0,                              (17)

realizes the same word. The construction (12) has a parity change, so its
word is not all zero and a is positive. All inputs in (17) are therefore
positive, and their ordinary Collatz iterates remain positive.

## 5. The integer polynomial and the isometry lemma

Fix any actual parity word of length d and a nonempty selection of corrections
with common deadline d. Write the realizing inputs as in (17). Along the
fixed word, each original state is affine in h:

    x_t(h)=x_t(0)+2^(d-t)*3^(sum(b_u,u<t))*h.

At a selected time this gives

    m_i(h)=m_i(0)+2^k_i*u_i*h,                       (18)

where both m_i(0) and u_i are odd integers. Applying (5)-(6) makes every q_t
an integer polynomial in h. In particular

    P(h)=q_d(h) in Z[h].                            (19)

### Coefficient and derivative lemma

Immediately after a selected correction of depth k, all nonconstant
coefficients of q are divisible by 2^(k+1), and

    v_2(q'(h))=k+1 for every h in Z_2.              (20)

For the first correction q is the square of the polynomial in (18), so the
assertion follows directly. At successive selected times the depths strictly
decrease, because t_i+2*k_i=d and t_i strictly increases. Suppose the current
depth is k and the preceding selected depth is k'>k. All nonconstant
coefficients of the incoming q are divisible by 2^(k'+1), hence by 2^(k+2).
For z=m-2^k*q, every nonconstant coefficient is divisible by 2^k and z is
odd at every 2-adic integer h. The update

    q_new=3^b*q+z^2

has all nonconstant coefficients divisible by 2^(k+1), since 2k>=k+1.
Differentiation gives

    q_new'=(3^b-2^(k+1)*z)*q'+2*z*m'.              (21)

The first term has valuation at least k+2 and the second has valuation
exactly k+1. Cancellation at that lowest order is impossible. Ordinary
steps multiply the polynomial and its derivative by an odd integer and
preserve these properties. This proves (20).

### Isometry lemma

Assume the last selected correction has k=1 and

    N_0+3*N_1=0 mod 8.                              (22)

Then every nonconstant coefficient of P is divisible by four,
v_2(P'(h))=2 for every h in Z_2, and P(h)=0 mod8 for every integer h.
For each r in {0,1} define

    G_r(H)=P(2H+r)/8.                               (23)

This is an integer polynomial. Its constant coefficient is integral by
(22). Its linear coefficient is P'(r)/4, which is odd. For degree k>=2,
the coefficient of H^k is divisible by 2^(k-1), and is therefore even:
all positive-degree Taylor coefficients of P at r are divisible by four.

For any H,K in Z_2, factoring G_r(H)-G_r(K) now gives

    G_r(H)-G_r(K)=(H-K)*U(H,K),                     (24)

where U is odd. Thus

    v_2(G_r(H)-G_r(K))=v_2(H-K).                    (25)

In particular G_r induces an injection, hence a bijection, on every finite
ring Z/2^n Z. It is also a bijective isometry of Z_2. This is a proof from
its coefficients, not an inference from a finite list of permutations.

For any desired L>=3 choose the unique least nonnegative solution

    G_r(H)=2^(L-3) mod 2^(L-2).                     (26)

Then h=2H+r is a nonnegative integer and

    v_2(P(h))=L.                                   (27)

The original input (17) is positive. Formula (7) gives exactly the first
parity difference d+L. The construction therefore realizes every finite
additional delay at least three on actual original trajectories.

## 6. Sharp classification by the number of omitted corrections

For N>=1 let D_N be the set of possible finite additional delays, allowing
the positive original input, selected times and common deadline to vary.
Then

    D_N = {0}                 for odd N,
    D_2 = {1,2},
    D_N = {1,2,3,...}          for even N>=4.         (28)

Necessity for odd N and for N=2 follows from (10). For sufficiency, Section4
realizes every desired suffix-parity word and always gives last depth one.

For N=2, choices of N_1=0 and N_1=1 give residues two and four modulo eight,
hence delays one and two. For any even N>=4, an integer N_1 between zero
and N can be chosen so that

    N+2*N_1=0 mod8.

For example choose N_1 congruent to -N/2 modulo four in {0,1,2,3}. This is
admissible for every such N. Sections 4-5 then realize every delay L>=3.
Other choices in {0,1,2,3} produce residues two or six, and four, giving
delays one and two. This proves (28).

The case N=0 is excluded: the two trajectories are then identical. No
finite first-difference time exists.

The conclusion concerns a count of selected corrections, not the length
of a single prescribed parity word. An arbitrary pre-existing fixed word
need not meet the last-depth-one hypothesis in Section5. No assertion that
every free odd-square coordinate tuple is dynamically realizable is used.

## 7. A fixed four-correction family

The complete unbounded-delay result already occurs for one fixed initial
residue class and four fixed selected times:

    x_0=4351+65536*h, h>=0,
    I={0,8,12,14}, d=16.                            (29)

For every h its first sixteen parities are

    1^8 0^4 1^2 0 1.

Define the odd affine polynomials

    m=17+256*h,
    w=6971+104976*h,
    v=1743+26244*h,
    z=7843+118098*h.

The relevant true states satisfy

    x_0+1=256*m,
    x_8=6561*m-1=16*w,
    x_12=w, x_12+1=4*v,
    x_14=9*v-1=2*z,
    x_15=z.

Their selected depths are 8,4,2,1, and all four deadlines are sixteen.
The suffix parities are 0,1,0,1. Every equation above is an integer identity
in h; the oddness of m,w,v,z gives the exact valuations.

The exact normalized difference can be specified without expanding a large
polynomial:

    A=2187*m^2,
    B=A+(w-16*A)^2,
    C=9*B+3*(v-4*B)^2,
    P(h)=3*C+3*(z-2*C)^2.                           (30)

Here A=q_8, B=q_12, C=q_14, and P=q_16=x_16-y_16. Each intervening power of
three counts an ordinary odd step in the declared word. Equations (5)-(6)
therefore prove (30) directly from the modified dynamics.

P has degree sixteen. Its leading coefficient is nonzero, since each of
the four selected updates contributes a highest-degree square with positive
coefficient. Also P(h)>0 for every integer h: m is an odd nonzero integer,
A>0, B>0, C>0 and the final expression is positive.

As a short independent congruence witness, reduction modulo thirty-two gives

    A=11,
    B=4,
    C=7+8*h+16*h^2,
    z-2*C=-11+2*h,
    P(h)=12*h*(7+5*h) mod32.                        (31)

For example h=1 has additional delay four and h=2 has additional delay
three. All larger finite delays follow from the coefficient isometry lemma,
not from extrapolation of these examples.

The derivative valuations can also be checked directly in this family:

    v_2(A')=9,
    v_2((w-16*A)')=4,
    v_2(B')=5,
    v_2((v-4*B)')=2,
    v_2(C')=3,
    v_2((z-2*C)')=1,
    v_2(P')=2.                                    (32)

They hold for all h in Z_2. At each line the lowest-valuation summand is
unique and cannot cancel. These are compatible with the general proof (21).

## 8. Exact residue frequencies, roots and an input-size upper bound

This section is a derived consequence of the isometry lemma for the fixed
family (29). It adds no finite execution domain to the frozen audit.

For L>=3, (26) has exactly one solution H modulo 2^(L-2) for each r=0,1.
Consequently there are exactly two residue classes of h modulo 2^(L-1)
with v_2(P(h))=L: one even and one odd. Their exact finite-residue proportion is

    2/2^(L-1)=2^(2-L).                             (33)

This is a count of classes, not an assumption of random trajectory bits.

Each isometry G_r is bijective on Z_2 and therefore has exactly one zero.
Under h=2H+r these give exactly two zeros of P in Z_2, one in each parity
class. Neither is an ordinary integer, since P(h)>0 for all integers h.
Approximating either zero by integers yields arbitrarily large finite
delays. There is no exact cancellation at an integer input.

Choosing the least representative in (26) gives

    0<=H<2^(L-2),
    0<=h<2^(L-1).

Since h is an integer, the fixed-family initial state obeys

    x_0=4351+65536*h
       <=2^(L+15)-61185
       <2^(L+15).                                 (34)

Thus an input of at most L+15 binary digits suffices for this particular
construction. This is an upper bound on a sufficient input size. It is not
a minimal-input theorem and does not compare all other possible constructions.

## 9. Interpretation and limits

The two-correction law reads one bit of a finite parity word: the parity of
its number of ones. This is the Thue-Morse function evaluated on that encoded
word. It does not imply that the chronological Collatz parity sequence is
the Thue-Morse sequence.

For four corrections, even a fixed sixteen-bit original prefix, fixed
selection times and fixed suffix word 0,1,0,1 permit every extra delay from
three upward. Higher input bits remain effective. The single suffix-parity
bit cannot decide the full depth of cancellation at higher orders.

All comparisons are between a true positive Collatz trajectory and an
explicitly modified trajectory. The latter may be negative. Large 2-adic
valuation of their difference is divisibility, not small ordinary magnitude.
The theorem therefore supplies no bound on the long-term ordinary size of
the true positive trajectory and no proof of Collatz convergence.

The four-correction construction does establish more than isotropy of a
free quadratic form. Sections4-7 provide the actual finite parity prefix,
the selected times, a positive integral input family, the exact modified
recurrence and a proof that its higher input digits realize all stated delays.

The finite audit has separately declared domains for direct trajectories,
coefficient arrays, residue permutations and prescribed witnesses. A passing
finite audit checks those implementations. The claims for every depth and
every number of corrections rest on the proofs above.
