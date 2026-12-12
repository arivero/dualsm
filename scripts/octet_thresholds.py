#!/usr/bin/env python3
"""Mixed-mass electroweak and strong-current tests for the heavy pair sector.
All masses in GeV. Coefficients and normalizations are in OCTET-RESPONSE.md.
"""
import argparse
from math import asin,log,log1p,sqrt,pi
import numpy as np
from scipy.integrate import quad
from scipy.optimize import root
from top_composite_response import (MT,MH,MZ,MW,VEV,SW2,fit,parameter,
                                    scalar,susy,ztriangle,report_point)
ALPHA = 1/128.  # normalization for quoting T, not used in Delta rho
SC = sqrt(SW2*(1-SW2))


def tri(mi,mj,spin="full",s=MH**2,zm=MZ**2):
    """The mass on both sides of the photon is mi. See the trace in section 4."""
    def kernel(x,z):
        lin = mi*(1-z)+mj*z
        part = 2*(mi+mj)*x*z
        val = {"scalars":part,"fermion":lin-part,"full":lin}[spin]
        return 4*val/(mi*mi*(1-z)+mj*mj*z-z*(x*s+(1-x-z)*zm))
    return quad(lambda z:quad(kernel,0.,1-z,args=(z,))[0],0.,1.)[0]


def fermion_pv(mi,mj):
    """Independent Eq. F.3 of arXiv:1308.2676 using B0 differences and C0."""
    s,t = MH**2,MZ**2
    d = s-t
    b0 = quad(lambda z:log1p(-z*(1-z)*d/(mi*mi*(1-z)+mj*mj*z-z*(1-z)*t)),0.,1.)[0]
    def c0(a,b):
        def kernel(z):
            den = (1-z)*a*a+z*b*b-z*(1-z)*t
            return log1p(-z*(1-z)*d/den)/(z*d)
        return quad(kernel,0.,1.,epsabs=1.e-16)[0]
    val = (mi+mj)*(t*b0/d-1)
    for a,b in [(mi,mj),(mj,mi)]:
        val -= a/2*(2*a*(a+b)-d)*c0(a,b)
    return val/(2*d)


def charged(r,ratio,M,s=MH**2,zm=MZ**2):
    """Two charged octets and two scalar top partners, with no neutral mixing."""
    D,E = M*sqrt(ratio),M/sqrt(ratio)
    B = np.array([[0.,r*M],[r*M,0.]])
    mass,U = np.linalg.eigh(np.diag([D,E])+B)
    if mass[0] <= max(s,zm)**.5/2:
        raise ValueError("use real masses above threshold")
    Yuk = U.T@B@U
    weak = U.T@(np.diag([.5,0])-SW2*np.eye(2))@U
    gluon = 6*sum(Yuk[i,i]/mass[i]*susy(mass[i],s) for i in range(2))
    z = 8*sum(Yuk[i,j]*weak[j,i]*tri(mass[i],mass[j],s=s,zm=zm)
              for i in range(2) for j in range(2))/SC
    A = 2*scalar(MT,s)
    Zt = 4/3*(3/8-SW2)*2*parameter(MT,s,zm,"scalar")/SC
    return dict(colour=A+gluon,photon=4/3*(A+gluon),zg=Zt+z,go=gluon,gt=A,
                D=D,E=E,mass=mass,p=U[0]**2,angle=r,ratio=ratio)


def equal_custodial(x,M=1000.,s=MH**2,zm=MZ**2):
    """Copy the octet mass matrix in the neutral sector. Add a custodial
    sextet block with opposite signs in the two off-diagonal entries.
    """
    r,u,ratio=x
    ch = charged(r,ratio,M,s,zm)
    ms = M*sqrt(1+u*u)
    p = u*u/(1+u*u)
    gs = 5*2*p*susy(ms,s)
    zs = 2*6*p*(5/9)*(.45-SW2)*parameter(ms,s,zm,"pair")/SC
    return np.array([ch["colour"]+ch["go"]+2*gs,ch["photon"]+2/3*gs,ch["zg"]+zs])


def invert(M,custodial=False,soft=False):
    s,zm = (0.,0.) if soft else (MH**2,MZ**2)
    if custodial:
        fun = lambda x:equal_custodial(x,M,s,zm)
        start = [.2,.19,.35]
    else:
        def fun(x):
            d = charged(*x,M,s,zm)
            return [d["colour"],d["zg"]]
        start = [.17,.43]
    ans = root(fun,start,tol=1.e-11)
    assert np.linalg.norm(ans.fun)<1.e-10
    return ans.x


def divided(a,b):
    if abs(a-b)<1.e-10:
        return log(a*a)+1.
    return (a*a*log(a*a)-b*b*log(b*b))/(a*a-b*b)


def theta(m,n):
    if abs(m-n)<1.e-9:
        return np.zeros(2)
    a,b=m*m,n*n
    return np.array([a+b-2*a*b*log(a/b)/(a-b),
                     2*m*n*((a+b)*log(a/b)/(a-b)-2.)])


def oblique(r,ratio,M):
    """Exact T for one charged octet block. Return total twice and its
    separate fermion and scalar pieces. No other sector included.
    """
    block=charged(r,ratio,M)
    a,p = block["D"],block["p"]
    m,n=block["mass"]
    diff=divided(m,n)-p[1]*divided(m,a)-p[0]*divided(n,a)
    terms=p[0]*theta(m,a)+p[1]*theta(n,a)-p[0]*p[1]*theta(m,n)
    plus,minus=terms
    return np.array([4*(r*M)**2*diff,4*plus+2*minus,2*(plus+minus),
                     2*plus])*8/(16*pi*pi*VEV**2*ALPHA)


def resolvent(Mc,Mn,n,double=True,dim=8):
    """Physical doublets come first in each square Dirac matrix.
    Compare charge directions after dimensionless momentum rescaling.
    """
    def array(m):
        k=len(m)
        if not double:
            assert np.allclose(m,m.conj().T)
            return m,list(range(n))
        h=np.block([[np.zeros_like(m),m],[m.conj().T,np.zeros_like(m)]])
        return h,list(range(n))+list(range(k,k+n))
    def green(m):
        h,idx=array(m)
        return lambda p:np.linalg.inv(h-1j*p*np.eye(len(h)))[np.ix_(idx,idx)]
    assert np.allclose(Mc[:n,:n],Mn[:n,:n])
    scale=max(np.linalg.norm(Mc),np.linalg.norm(Mn))
    gc,gn=green(Mc/scale),green(Mn/scale)
    def f(t):
        return t*np.linalg.norm(gc(sqrt(t))-gn(sqrt(t)))**2
    value=quad(f,0.,np.inf,epsabs=2.e-13,epsrel=5.e-10)[0]
    return scale**2*value*dim/((8 if double else 4)*pi*pi*VEV**2*ALPHA)


def kahler_reference(Mc,Mn,n,dim=8):
    """Independent evaluation via matrix modes and log divided differences."""
    def modes(m):
        # Singular masses with matrices at the left and right vertices.
        U,x,Vh=np.linalg.svd(m)
        return x,U[:n],Vh.conj().T[:n]
    def derivative(X,Y):
        x,l,r=X
        y,a,b=Y
        L=l.conj().T@a
        R=r.conj().T@b
        K=L*y[None,:]-x[:,None]*R
        return sum(abs(K[i,j])**2*divided(u,v)
                   for i,u in enumerate(x) for j,v in enumerate(y))
    C,N=modes(Mc),modes(Mn)
    return dim*(derivative(C,C)+derivative(N,N)-derivative(C,N)-derivative(N,C))/(
                8*pi*pi*VEV**2*ALPHA)


def low_energy(r,u=None):
    """Extra coefficients of h/v and (h/v)^2/2 at zero external momenta."""
    weights = [(6,r*r/(1-r*r))] if u is None else [
        (12,r*r/(1-r*r)),(10,-u*u/(1+u*u))]
    return np.array([.5-3*sum(c*z for c,z in weights),
                     -.5-3*sum(c*z*(1+2*z) for c,z in weights)])


def bound(L,n=3):
    """Simultaneous on-shell cancellation in the aligned charged octets."""
    t=MH**2/(4*L*L)
    # H=F(m)-m dF(m)/dm, F(m)=2 asin(sqrt(t))^2/t
    H=4*asin(sqrt(t))/sqrt(t*(1-t))-susy(L)
    z=2*scalar(MT)/(12*H)
    return z,L**2*z*z/(pi*pi*VEV**2*ALPHA*n),.5+18*z+36*z*z/n


def sm_z():
    t=MH**2/(4*MW**2)
    i1,i2=ztriangle(MW,"scalar")/2,ztriangle(MW,"pair")/4
    tan2=SW2/(1-SW2)
    aw=4*(3-tan2)*i2+((1+2*t)*tan2-5-2*t)*i1
    return -aw/sqrt(tan2)+4/3*(3/8-SW2)*ztriangle(MT,"fermion")/SC
def report():
    print("SM W and top reference", sm_z())
    for M in [500.,1000.,1500.,2000.]:
        u=report_point(M)
        print("equal",M,"Zgamma ratio",(1+u["Z"]/sm_z())**2,
              "oblique",oblique(fit(M),1.,M))
        for custodial in (False,True):
            x=invert(M,custodial)
            r,d=x[0],x[-1]
            c=charged(r,d,M)
            print("paired",M,"custodial",custodial,"parameters",x,
                  "doublet",c["D"],"singlet",c["E"],"poles",c["mass"],
                  "T",0 if custodial else oblique(r,d,M)[0],
                  "one,two",low_energy(r,x[1] if custodial else None))
    print("soft custodial solution",invert(1000.,True,True))
    for L in [500.,1000.,1500.,2000.]:
        print("floor",L,"one block",bound(L,1),"three blocks",bound(L,3))


def checks():
    # The independent PV expression for unequal masses includes both orderings.
    for a,b in [(MT,MT),(250.,500.),(500.,1500.),(680.,1800.)]:
        ff=(tri(a,b,"fermion")+tri(b,a,"fermion"))/2
        assert np.isclose(ff,-8*fermion_pv(a,b),rtol=1.e-9,atol=1.e-14)
        assert np.isclose(tri(a,b,"fermion")+tri(a,b,"scalars"),tri(a,b))
        if a==b:
            assert np.isclose(a*tri(a,b),ztriangle(a,"pair"))
    for d in [.43,1.,2.]:
        r,M=.17,1000.
        c=charged(r,d,M)
        D,E=c["D"],c["E"]
        mat=np.array([[D,r*M],[r*M,E]])
        neutral=np.array([[D]])
        o=oblique(r,d,M)
        assert np.allclose([o[1],sum(o[2:]),resolvent(mat,neutral,1),
                            resolvent(mat,neutral,1,False),kahler_reference(mat,neutral,1)],
                           o[0],rtol=1.e-8,atol=1.e-11)
        assert resolvent(mat,mat,1)==0.
    # Multiple doublets with noncommuting blocks, including complex Dirac masses.
    rng=np.random.default_rng(42)
    for _ in range(10):
        D=np.diag(rng.uniform(550.,1300.,3))
        make=lambda n: rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        C=np.diag(rng.uniform(550.,1300.,5))+45*make(5)
        N=np.diag(rng.uniform(550.,1300.,4))+45*make(4)
        C[:3,:3]=N[:3,:3]=D
        assert np.isclose(kahler_reference(C,N,3),resolvent(C,N,3),
                          rtol=2.e-8,atol=2.e-10)
    r,u,d=invert(1000.,True,True)
    assert np.allclose([r,u],[.2,1/sqrt(29)],rtol=1.e-10)
    assert np.allclose(low_energy(r,u),[0.,-143/120])
    for mass in (500.,1000.,2000.):
        x=invert(mass)
        m=charged(*x,mass)
        assert max(abs(m[key]) for key in ["colour","photon","zg"])<1.e-9
        floor=m["mass"][0]
        z,cap,hh=bound(floor,1)
        assert oblique(*x,mass)[0]>cap
        assert x[0]**2/(1-x[0]**2)>z and -low_energy(x[0])[1]>hh
        sol=invert(mass,True)
        assert np.linalg.norm(equal_custodial(sol,mass))<1.e-9
        u=sol[1]
        skew=np.array([[1.,u],[-u,1.]])
        assert np.allclose(skew.T@skew,(1+u*u)*np.eye(2))
    print("PASS")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    report()
    if args.check:
        checks()
