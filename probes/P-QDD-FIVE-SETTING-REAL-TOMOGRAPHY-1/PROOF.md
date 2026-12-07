# The observable density of a selected source

## The measured dark effect

Let u_0,...,u_4 be the marked G-unit simplex vectors. They sum to zero, their cross inner products are -1/4, and the sum of their rank-one projectors is (5/4)I. Work in real orthonormal coordinates obtained with G^(1/2) for the calculation. This change of coordinates commutes with complex conjugation. Write P_i for the LOW projection onto u_i, and Q_i=I-P_i for the retained coarse HIGH branch.

Given distinct a and b, put V=span(u_a,u_b) over the complex numbers, D=V^perp, and H_b=V intersect ker P_b. Both instruments preserve V and D. Their HIGH branches act identically on D. On the two-dimensional V each of the four branches is a projection onto a line. To compare the HIGH lines, write u_b=c u_a+sqrt(1-c^2) v_a in an orthonormal basis u_a,v_a of V, where c=-1/4. The perpendicular line can be represented by -sqrt(1-c^2)u_a+c v_a. Its squared overlap with v_a is c^2=1/16. Thus

    Q_b = Pi_D+Pi_Hb,
    Q_b Q_a Q_b = Pi_D+(1/16) Pi_Hb.                              (1)

These identities apply to all inputs, including superpositions across V and D. Trace against rho to obtain the dark population d_ab:

    d_ab = tr(rho Pi_D) = [16 Pr(HH in order b,a)-Pr(first H at b)]/15. (2)

The right side therefore gives the same answer when estimated using the reverse order a,b on identically prepared sources. A single-shot unbiased estimator is (16 1_HH-1_firstH)/15. Individual realizations can yield a negative estimator. Two settings diagnose the same population using separate ensembles. None of these probabilities has been measured here.

For the alternating schedule b,a,b,..., induction on the successive line projections on V gives the entire effect of n HIGH reads, n>=1:

    E_n = Pi_D + 16^(1-n) Pi_Hb.                                    (3)

Each additional line filter multiplies squared norm by 1/16; its product acts as the identity on the common orthogonal sector D. Consequently the excess of the all-HIGH probability above d_ab lies between zero and 16^(1-n), and the upper bound is attained by a pure H_b preparation. When an infinite continued experiment is mathematically defined, continuity of measure from above makes its all-HIGH probability exactly d_ab. A complete physical infinite archive would require supplied resources. Equations (1) to (3) already give finite protocol tests.

## Reconstruction from ten effects

For arbitrary normalized rho, write t_a=<u_a,rho u_a>, C_ab=Re<u_a,rho u_b> and h_ab=(15/16)(1-d_ab). The inverse of the two-vector Gram matrix gives

    Pi_V = (16/15) [P_a+P_b+(u_a u_b^*+u_b u_a^*)/4],
    h_ab = t_a+t_b+C_ab/2.                                           (4)

Here the star is the ordinary dual in orthonormal coordinates and becomes the G-dual in the original coordinates. The frame identities imply sum_a t_a=5/4 and sum_(b!=a) C_ab=-t_a. Consequently

    s_a = sum_(b!=a) h_ab = (5/2)t_a+5/4,
    t_a = (2/5)(s_a-5/4),         C_ab = 2(h_ab-t_a-t_b),
    sum_(a<b) (1-d_ab) = 5,       sum_(a<b) d_ab = 5.                 (5)

The last identity also follows by summing s_a and dividing by two. With trace T instead, replace normalization constants 5/4 by 5T/4 and replace each 1-d_ab by T-d_ab; both sums become 5T. In particular tr(Total Pi_D rho)=5 tr(rho), and the same is true of the complementary projections.

Any four of the five simplex vectors are a real basis; for example u_1,...,u_4 are proportional to four coordinate vectors. Thus the recovered diagonal and off-diagonal matrix elements of the real bilinear form fix the real symmetric part of the density. For signed unnormalized real symmetric inputs the same identities hold by linearity (or positive and negative spectral decomposition). If all ten dark-effect measurements vanish, their sum gives zero trace and all matrix elements then vanish by (4) and (5). The real symmetric space has dimension ten, so the ten dark effects are a basis. For a normalized state any nine populations suffice since their sum with the tenth must be five. Eight individual linear statistics cannot inject the open interior of the nine-dimensional affine space of real trace-one density matrices. In particular any nonzero direction in the traceless kernel of eight statistics has two small opposite perturbations of I/4 that remain positive.

## Five full histograms suffice and four cannot suffice

For a fixed ordered pair b then a, put z_ab=Pr(HL). The selected ordered law gives its effect Q_b P_a Q_b. Expand using <u_b,u_a>=-1/4:

    z_ab = t_a+C_ab/2+t_b/16.                                        (6)

The other three entries are LL=t_b/16, LH=15t_b/16 and HH=1-t_b-z_ab. Repeating a single context gives only its first LOW marginal and the perfectly correlated second read. Thus every fixed two-read histogram gives at most two independent linear statistics. Four full histograms have a traceless kernel of dimension at least one on the real sector. As above, small opposite perturbations of I/4 prove non-identifiability among genuine positive normalized states.

Use the five fixed ordered pairs 0→1, 1→2, 2→3, 3→4, 4→0, one two-read experiment per member of a repeated-preparation ensemble. Their first marginals give all t_b. Formula (6) gives C_ab on the five undirected edges of the fixed cycle. The missing edges form the odd cycle (0,2,4,1,3,0). At each vertex the two missing incident quantities have prescribed sum, obtained from -t_a after subtracting known incident edges. The homogeneous equations send an entry to its negative round the cycle; after five steps it equals its own negative, hence vanishes. The five unknowns are uniquely recovered. The resulting ten matrix entries determine the full real part. This gives five as the sharp number of fixed ordered two-read settings when the full histograms are used. It is an identifiability result at exact probability level; it gives no finite-shot recovery guarantee. It sets no lower bound for longer or more general experiments.

## Exact operational equivalence and one control extension

For any finite word w, the branch Kraus product K_w uses only the five real marked P_k,Q_k. Its effect K_w^*K_w is real symmetric. This holds leaf by leaf for prefix-adaptive settings, and transported free waits do not alter the logical state. The trace pairing of this effect with an imaginary antisymmetric matrix is zero. Hence the real part of the density determines every measured law in the frozen protocol class. The five settings above establish the converse. Any independent mixture of the stated policies preserves equality by integration.

The marked real vectors r=(1,-1,1,-1)/2 and s=(1,1,-1,-1)/2 are G-orthonormal because they have zero coordinate sums and are Euclidean orthonormal. The normalized preparations (r+i s)/sqrt(2) and (r-i s)/sqrt(2) are orthogonal, but are complex conjugate and have identical real density parts. The frozen apparatuses assign exactly the same probability to every one of their records.

A separately known unitary pulse in any marked real orthonormal basis can reveal the six missing real parameters. Take U diagonal with u_j=(1+i j)/(1-i j), j=0,1,2,3. Each has modulus one. Its angle is 2 arctan(j) and all four angles are distinct in [0,pi), so all relative sines for distinct entries are nonzero. After U an already measured entry x_ij=Re rho_ij becomes

    Re(U rho U^*)_ij = Re(u_i conjugate(u_j)) x_ij
                         - Im(u_i conjugate(u_j)) Im(rho_ij).

Thus one additional known common control setting followed by the same five real experiments recovers every imaginary part. Its phase factors have rational real and imaginary parts. This is a sufficient controlled extension and a discriminator between control classes. Its action and calibration are unsupplied by the restricted marked-context-only readout.

All implications are mathematical applications of the selected effective theory and its existing ordered law. A complete classification of physical instruments, a preparation mechanism, native generation of occurrence, a calibrated phase control and independently owned terminal records remain separate obligations.
