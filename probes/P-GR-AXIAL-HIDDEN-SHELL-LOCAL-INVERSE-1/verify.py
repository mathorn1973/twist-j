"""Dyadic complex disks with outward integer rounding."""
from math import isqrt
P=190
S=1<<P

def ceildiv(a,b):return -((-a)//b)
def upper_root(a):return 0 if not a else isqrt(a-1)+1

class Ball:
    __slots__=('x','y','e')
    def __init__(self,x=0,y=0,e=0):
        self.x=x;self.y=y;self.e=e
    def __neg__(self):return Ball(-self.x,-self.y,self.e)
    def __add__(a,b):
        if isinstance(b,int):return Ball(a.x+b*S,a.y,a.e)
        return Ball(a.x+b.x,a.y+b.y,a.e+b.e)
    __radd__=__add__
    def __sub__(a,b):
        if isinstance(b,int):return Ball(a.x-b*S,a.y,a.e)
        return Ball(a.x-b.x,a.y-b.y,a.e+b.e)
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        if isinstance(b,int):return Ball(a.x*b,a.y*b,a.e*abs(b))
        rr=ceildiv(a.e*b.e + a.center_upper()*b.e + b.center_upper()*a.e,S)
        xn=(a.x*b.x-a.y*b.y);yn=(a.x*b.y+a.y*b.x)
        return Ball(xn//S,yn//S,rr+(xn%S!=0)+(yn%S!=0))
    __rmul__=__mul__
    def __truediv__(a,b):
        if isinstance(b,int):
            if b<0:return (-a)/(-b)
            return Ball(a.x//b,a.y//b,ceildiv(a.e,b)+(a.x%b!=0)+(a.y%b!=0))
        den=b.x*b.x+b.y*b.y
        low=b.lower()
        if low<=0:raise ValueError('zero in denominator disk')
        xn=(a.x*b.x+a.y*b.y)*S;yn=(a.y*b.x-a.x*b.y)*S
        x,y=xn//den,yn//den
        rounding=(xn%den!=0)+(yn%den!=0)
        qabs=upper_root(x*x+y*y)+rounding
        return Ball(x,y,rounding+ceildiv(a.e*S+qabs*b.e,low))
    def __rtruediv__(a,b):return integer(b)/a
    def __pow__(a,n):
        if n<0:return 1/(a**(-n))
        if n==0:return integer(1)
        if n==1:return a
        half=a**(n//2);out=half*half
        return out if not n%2 else out*a
    def center_upper(a):return upper_root(a.x*a.x+a.y*a.y)
    def upper(a):return a.center_upper()+a.e
    def lower(a):return max(0,isqrt(a.x*a.x+a.y*a.y)-a.e)
    def mid(a):return Ball(a.x,a.y)
    def inflate(a,r):return Ball(a.x,a.y,a.e+r)
    def re(a):return Ball(a.x,0,a.e)
    def hi(a):return a.x+a.e
    def lo(a):return a.x-a.e
    def text(a):return (a.x/S,a.y/S,a.e/S)
def integer(x):return Ball(x*S)
def rat(n,d):return integer(n)/d
def upper(x):return Ball(x.upper())
def lower(x):return Ball(x.lower())
def sqrt_real(a):
    assert not a.y and a.lo()>0
    l=isqrt(a.lo()*S);h=upper_root(a.hi()*S)
    c=(l+h)//2;return Ball(c,0,h-c)
I=Ball(0,S)
ONE=integer(1)
ZERO=Ball()
from math import comb

def horizon(R,m,z):
    u=1-2*m/R;c=-4*I*m*z;cut=80;g=rat(5,2)
    assert c.upper()<2*S and (g*u).upper()<S
    t=rat(1,cut)
    assert ((2+2*t+3*t*t+1/g)/(1-t*t)).hi()<g.lo()
    p=ONE;prev=ZERO;y=ONE;dy=ZERO;power=ONE
    for n in range(cut):
        pn=((2*n*n+2*n+3)*p+(4-n*n)*prev)/((n+1)*(n+1+c))
        dy+=(n+1)*pn*power
        power*=u;y+=pn*power;prev,p=p,pn
    bound=Ball(max(p.upper(),(g*prev).upper()))
    v=g*u
    err=bound*upper(power)*v/(1-v)
    de=bound*upper(power)/u*(cut*v/(1-v)+v/(1-v)**2)
    py=y.inflate(err.upper());pdy=dy.inflate(de.upper())
    return -I*z+u*(1-u)**2*pdy/(2*m*py)

def poly(c,k):
    return [comb(k,j)*c**(k-j) for j in range(k+1)]+[ZERO]*(4-k)

def transfer(r,h,z,deg=32):
    d0=Ball(r.lower()-3*h.upper());d2=Ball((r-2).lower()-3*h.upper())
    assert min(d0.x,d2.x)>0
    af=1+2/d2
    ag=6/d0**2+6/d0**3+upper(z)**2*af
    # exp(x) <= 3^ceil(x) for x>=0; integer majorant only.
    ceiling=ceildiv(3*h.upper()*max(af.hi(),ag.hi()),S*S)
    omitted=ceildiv(S*3**ceiling,2*3**deg)
    r4=poly(r,4)
    d=[x-2*y for x,y in zip(r4,poly(r,3))]
    b=[6*(x-3*y+2*v)-z*z*w for x,y,v,w in zip(poly(r,2),poly(r,1),poly(r,0),r4)]
    p=[(ONE,ZERO,ZERO,ONE)]
    total=list(p[0]);power=ONE
    for n in range(deg):
        v=[ZERO,ZERO,ZERO,ZERO]
        for j in range(min(4,n)+1):
            t=p[n-j]
            v[0]+=r4[j]*t[2];v[1]+=r4[j]*t[3]
            v[2]+=b[j]*t[0];v[3]+=b[j]*t[1]
        for j in range(1,min(4,n+1)+1):
            k=n+1-j
            if k:
                for i in range(4):v[i]-=k*d[j]*p[k][i]
        den=(n+1)*d[0]
        nxt=tuple(w/den for w in v)
        p.append(nxt);power*=h
        total=[a+w*power for a,w in zip(total,nxt)]
    return [v.inflate(omitted) for v in total]

def outgoing(R,z):
    Y=32;r=4+I*Y
    ball=rat(1,50);speed=1+rat(2,Y)
    damp=2*(z.re()-2*upper(z)/Y)
    vmax=6*speed*(1+rat(1,Y))/(Y**2)
    assert damp.lo()>0 and (speed*(vmax+ball**2)/damp).hi()<ball.lo()
    assert (2*speed*ball/damp).hi()<S
    c=(I*z).mid();e=(I*z).e+ball.upper()
    for step in ([-I/2]*56+[-I/8]*32+[(R-4)/8]*8):
        A,B,C,D=transfer(r,step,z)
        den=A+B*c
        low=den.lower()-ceildiv(B.upper()*e,S)
        assert low>0
        v=(C+D*c)/den
        e=v.e+ceildiv(e*S*S,den.lower()*low);c=v.mid()
        r+=step
    return c.inflate(e)


# All distances, masses and angular frequencies use calibrated exterior M=1 units.
R0=rat(8,3)
M0=rat(93,100)
Z0=rat(379310858,10**9)-I*rat(83823301,10**9)
ER,EM,EZ=rat(1,4000),rat(1,40000),rat(3,4000000)
C=((rat(-142,10),rat(47,10)),(rat(-28,100),rat(172,100)))
ZOUTER,H=rat(1,1000),rat(1,100000)
FORWARD=rat(3,100000)
cache={}


def imag(z):
    return Ball(z.y,0,z.e)


def project(row,z):
    return row[0]*z.re()+row[1]*imag(z)


def exterior_value(radius,z):
    # A true exterior value on and off the resonance. Only finitely many disks occur.
    key=(z.x,z.y,z.e)
    if key not in cache:
        assert len(cache)<32
        cache[key]=outgoing(R0,z)
    q=cache[key]
    h=radius-R0
    if radius is R0:
        return q
    a,b,c,d=transfer(R0,h,z)
    return (c+d*q)/(a+b*q)


def radial_sums(v,c,derivatives):
    g=rat(5,2)
    cut=100
    assert c.upper()<2*S and (g*upper(v)).hi()<S
    t=rat(1,cut)
    assert ((2+2*t+3*t*t+1/g)/(1-t*t)).hi()<g.lo()
    p,previous=ONE,ZERO
    q,oldq=ZERO,ZERO
    value,radial=ONE,ZERO
    sens,mixed=ZERO,ZERO
    power=ONE
    for n in range(cut):
        denominator=(n+1)*(n+1+c)
        a,b=2*n*n+2*n+3,4-n*n
        nxt=(a*p+b*previous)/denominator
        if derivatives:
            dq=(a*q+b*oldq-(n+1)*nxt)/denominator
            mixed+=(n+1)*dq*power
            oldq,q=q,dq
        radial+=(n+1)*nxt*power
        power*=v
        value+=nxt*power
        if derivatives:
            sens+=q*power
        previous,p=p,nxt
    bound=Ball(max(p.upper(),(g*previous).upper()))
    ratio=g*upper(v)
    tail=bound*upper(v)**cut*ratio/(1-ratio)
    dtail=bound*upper(v)**(cut-1)*(cut*ratio/(1-ratio)+ratio/(1-ratio)**2)
    return value,radial,sens,mixed,upper(tail),upper(dtail)


def mismatch(radius,mass,z):
    b=sqrt_real(1-2/radius)
    a=sqrt_real(1-2*mass/radius)
    scale=b/a
    return exterior_value(radius,z)-scale*horizon(radius,mass,z/scale)-b*(a-b)/radius


def derivatives(radius,mass,z):
    v=1-2*mass/radius
    a=sqrt_real(v)
    b=sqrt_real(1-2/radius)
    g=b*(a-b)/radius
    j=2*b*mass*a/radius**2
    c=-4*I*z*mass*a/b
    y,yp,q,qp,e,de=radial_sums(v,c,True)
    eta=rat(1,50)
    *_,ee,dde=radial_sums(v,c.inflate(eta.upper()),False)
    y=y.inflate(e.upper())
    yp=yp.inflate(de.upper())
    q=q.inflate((ee/eta).upper())
    qp=qp.inflate((dde/eta).upper())
    assert y.lower()>0
    h=yp/y
    hv=(3+3*v-(1+c-4*v+3*v*v)*h)/(v*(1-v)**2)-h*h
    hc=qp/y-h*q/y
    f=b*b
    potential=f*(6/radius**2-6/radius**3)
    out=exterior_value(radius,z)
    out_r=(potential-z*z-out*out)/f
    db=1/(radius**2*b)
    da=mass/(radius**2*a)
    j_r=j*(db/b+da/a-2/radius)
    c_r=c*(da/a-db/b)
    g_r=(db*(a-b)+b*(da-db))/radius-g/radius
    d_r=out_r-j_r*h-j*(hv*2*mass/radius**2+hc*c_r)-g_r
    dq=a-mass/(radius*a)
    d_m=-(2*b*dq/radius**2*h+j*(-2*hv/radius-4*I*z*dq/b*hc)-b/(radius**2*a))
    return d_r,d_m


def taylor_data(radius,mass):
    center=mismatch(radius,mass,Z0)
    outer=upper(mismatch(radius,mass,Z0.inflate(ZOUTER.upper()+2)))
    plus=mismatch(radius,mass,Z0+H)
    minus=mismatch(radius,mass,Z0-H)
    slope=(plus-minus)/(2*H)
    quadratic=(plus+minus-2*center)/(2*H**2)
    first_error=outer*H**2/(ZOUTER**3*(1-(H/ZOUTER)**2))
    second_error=outer*H**2/(ZOUTER**4*(1-(H/ZOUTER)**2))
    return center,slope,quadratic,first_error,second_error,outer


def taylor_remainder(data,t):
    _,_,q,err1,err2,outer=data
    return err1*t+(upper(q)+err2)*t*t+outer*(t/ZOUTER)**3/(1-t/ZOUTER)


def measured_projection(data,row):
    value,slope,*_=data
    t=3*EZ/2
    # Retain the common real/imaginary shift when projecting the linear term.
    linear=EZ*(upper(project(row,slope))+upper(project(row,I*slope)))
    error=sqrt_real(row[0]**2+row[1]**2)*taylor_remainder(data,t)
    return project(row,value).inflate((linear+error).upper())


def subinterval(center,half,k,count):
    return (center+half*rat(2*k+1-count,count)).inflate((half/count).upper())


def certify():
    rb,mb=R0.inflate(ER.upper()),M0.inflate(EM.upper())
    a,b=sqrt_real(1-2*mb/rb),sqrt_real(1-2/rb)
    assert (b/a-mb).hi()<0 and (a*b-rat(1,5)).lo()>0 and rb.lo()>2*S and rb.hi()<3*S
    assert (C[0][0]*C[1][1]-C[0][1]*C[1][0]).hi()<0
    data=taylor_data(R0,M0)
    sizes=(ER,EM)
    # Each separate parameter cell has its own enclosure; their union is the full real prior.
    lips=[[0,0],[0,0]]
    jac=[[0,0],[0,0]]
    area_sign=1
    measure=Z0.inflate((3*EZ/2).upper())
    for kr in range(4):
        for km in range(4):
            dr,dm=derivatives(subinterval(R0,ER,kr,4),subinterval(M0,EM,km,4),measure)
            area_sign=min(area_sign,int((dr.re()*imag(dm)-imag(dr)*dm.re()).hi()<0))
            for i,row in enumerate(C):
                for j,col in enumerate((dr,dm)):
                    pj=project(row,col)
                    jac[i][j]=max(jac[i][j],pj.upper())
                    lips[i][j]=max(lips[i][j],(int(i==j)-pj).upper())
    assert area_sign
    for i,row in enumerate(C):
        norm=sum((Ball(lips[i][j])*sizes[j] for j in range(2)),ZERO)
        assert (norm+upper(measured_projection(data,row))).hi()<sizes[i].lo()
    print('entire calibrated measurement square: real interval Newton strict inclusion PASS')
    # A separate boundary-degree route. Evaluate the physical determinant at all face
    # centres, bound its frequency dependence by an analytic disk, and cover face segments.
    for i,row in enumerate(C):
        for sign in (-1,1):
            for k in range(4):
                offsets=[ZERO,ZERO]
                offsets[i]=sign*sizes[i]
                offsets[1-i]=sizes[1-i]*rat(2*k+1-4,4)
                face=taylor_data(R0+offsets[0],M0+offsets[1])
                projected=measured_projection(face,row)
                face_error=Ball(jac[i][1-i])*sizes[1-i]/4
                assert (sign*projected-face_error).lo()>0
    print('all sixteen face segments and constant interior Jacobian orientation: degree one PASS')
    # Independently solve the forward direction for EVERY geometry in the full prior.
    zforward=Z0.inflate((3*FORWARD/2).upper())
    dr,dm=derivatives(rb,mb,zforward)
    t=3*FORWARD/2
    remainder=upper(data[0])+taylor_remainder(data,t)+upper(dr)*ER+upper(dm)*EM
    assert remainder.hi()<(lower(data[1])*FORWARD).lo()
    print('whole parameter prior: one simple retarded pole in the extended forward square PASS')
    # New off-centre geometric controls. Solve in frequency around an independent local
    # linear estimate; the entire accepted small box must fit in the measured square.
    for ur,um in ((1,-2),(-2,1)):
        r=R0+rat(ur,10**6)
        m=M0+rat(um,10**7)
        f=mismatch(r,m,Z0)
        local_slope=data[1].mid()
        center=(Z0-f.mid()/local_slope).mid()
        width=rat(1,10**7)
        assert max(abs(center.x-Z0.x),abs(center.y-Z0.y))+width.upper()+Z0.e<EZ.lo()
        # z0 Taylor bound valid everywhere on this offset box.
        t=upper(center-Z0)+3*width/2
        alt=taylor_data(r,m)
        residual=upper(alt[0]+alt[1]*(center-Z0))+taylor_remainder(alt,t)
        assert residual.hi()<(lower(alt[1])*width).lo()
    print('two displaced rational geometries: recovered physical-frequency squares PASS')
    print('local two-parameter inverse and forward reconstruction PASS')


if __name__=='__main__':
    certify()
