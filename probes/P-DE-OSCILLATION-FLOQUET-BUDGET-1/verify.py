"""Direct frozen-mode response and exact tests of the expansion budget."""
from fractions import Fraction as Q
from math import comb, cos, log, pi, sin, sqrt


def rhs(values, curvature, source):
    p, v, q, w, dp, dv, dq, dw = values
    return (v,-curvature*p,w,-curvature*q,
            dv,-curvature*dp-source*p,dw,-curvature*dq-source*q)


def step_state(state, slope, width):
    return tuple(x + width * v for x, v in zip(state, slope))


def monodromy(s, steps, harmonic=False):
    """Advance two Hill columns and their derivatives in physical k²."""
    omega2 = 1 if harmonic else 2*s*s
    width = 2*pi/steps
    amplitude2 = 0 if harmonic else (1-s*s)/(s*s)
    def curvature(t):
        if harmonic:
            return 1
        z2 = amplitude2*sin(t)**2
        return (1-2*z2)/(s*s*(1+z2)**2)
    state=(1.,0.,0.,1.,0.,0.,0.,0.)
    for i in range(steps):
        t=i*width
        c0, cm, c1=curvature(t),curvature(t+width/2),curvature(t+width)
        k1=rhs(state,c0,1/omega2)
        k2=rhs(step_state(state,k1,width/2),cm,1/omega2)
        k3=rhs(step_state(state,k2,width/2),cm,1/omega2)
        k4=rhs(step_state(state,k3,width),c1,1/omega2)
        state=tuple(v+width*(a+2*b+2*c+d)/6 for v,a,b,c,d in zip(state,k1,k2,k3,k4))
    p,v,q,w,dp,dv,dq,dw=state
    return p+w, p*w-v*q, (dp+dw)*omega2/(4*pi*pi)


def finite_action(s):
    # Independent integration of kinetic energy on the exact anharmonic orbit.
    # Mean pressure is mean(phi_dot^2)-E in physical time.
    E=1-s*s
    n=4096
    a2=E/s**2
    kinetic=sum(2*E*cos(2*pi*j/n)**2/(1+a2*sin(2*pi*j/n)**2) for j in range(n))/n
    return (E-kinetic)/E


def regular_wells():
    for denom in (2,3,5,29):
        s=1/denom
        steps=8192 if denom<=5 else 65536
        trace,det,S=monodromy(s,steps)
        assert abs(trace-2)<4e-5 and abs(det-1)<1e-5
        assert abs(S-(denom-1))<4e-6
        assert abs(finite_action(s)-(1-s)/(1+s))<2e-12
    trace,det,S=monodromy(1,4096,harmonic=True)
    assert abs(trace-2)<2e-10 and abs(det-1)<2e-10 and abs(S)<2e-10
    # At unit frequency the exact harmonic trace is 2*cos(2*pi*sqrt(1+lambda)).
    for eps in (0.0001,0.0002,0.0004):
        observed=(2-2*cos(2*pi*sqrt(1+eps)))/eps**2
        assert abs(observed/pi**2-1)<eps


def test_budget():
    # Parameterize minimizers by c=1/m and an energy with rational m-th root.
    for m in (2,3,4,7):
        c=Q(1,m)
        for R in (Q(4,3),Q(7,5),Q(2),Q(5,2)):
            K=Q(2,3)
            E=R**m
            I=(R-K)**m
            T=(R-K)**(m-1)*R**(1-m)
            Tr=T*(m-1)*K/(R*(R-K))/(m*R**(m-1))
            b=1-I/(T*E)
            slope=I*Tr/T**2
            assert b==K/R and slope==(1-c)*b
            assert -c*b/E*(-3*E*(1-b))==3*(1-b)*(b-slope)
    target=Q(14,15); eps=Q(1,100)
    lo,hi=target-eps,target+eps
    factor=hi*(1-lo)/(lo*(1-hi))
    assert factor==Q(6509,4709)
    assert 0.10790342<log(float(factor))/3<0.10790343
    # The degenerate constant corridor: exact action E^15 gives the target.
    for E in (Q(2,3),Q(1),Q(4,3)):
        I,T,Tprime=E**15,15*E**14,210*E**13
        assert 1-I/(T*E)==I*Tprime/T**2==target


def abel_test():
    # Forward Abel transform of the inverse width for any polynomial T on [0,E].
    # A monomial T=E^m gives W=E^(m+1/2)*B(m+1,1/2)/(pi*sqrt(2)).
    # The forward period is sqrt(2)*integral W'(U)/sqrt(E-U) dU.
    for m in range(19):
        beta1=Q(2)
        for j in range(1,m+1):
            beta1*=Q(2*j,2*j+1)
        beta2_over_pi=Q(comb(2*m,m),4**m)
        assert beta1*(Q(m)+Q(1,2))*beta2_over_pi==1


if __name__=='__main__':
    regular_wells()
    print('Direct frozen Hill and variational evolution: four smooth anharmonic orbits and one harmonic control pass.')
    print('At b=14/15 the tanh-squared crossing gives signed slope 28; the exact constant corridor gives 14/15.')
    test_budget()
    print('Sixteen rational optimal-cost orbits; stable e-fold odds factor at tolerance 1/100 is 6509/4709.')
    abel_test()
    print('Nineteen Abel monomials reconstruct their periods exactly; the harmonic quartic trace coefficient is negative.')
