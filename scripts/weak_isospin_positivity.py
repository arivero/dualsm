#!/usr/bin/env python3
"""Independent forms of the electroweak T integral, in units
d/(8 pi^2 alpha v^2), d = colour multiplicity.
Masses may be given in any one common unit. The output has its square.
"""
from argparse import ArgumentParser
from math import sqrt, log, pi
import numpy as np
from scipy.integrate import quad_vec
from scipy.linalg import block_diag
import sympy as sp


def weak(n):
    j = (n-1)/2.
    t1 = np.zeros((n,n))
    for k in range(1,n):
        t1[k-1,k]=t1[k,k-1]=sqrt(k*(n-k))/2
    return t1,np.diag(j-np.arange(n))


def direct_sum(*dims):
    return tuple(block_diag(*x) for x in zip(*(weak(n) for n in dims)))


def two(n,a,b,c,d):
    """Eq. (64) of Albergaria, Jurciukonis and Lavoura.
    Matrix convention R,L. Vectorlike currents are unchanged by this choice.
    """
    t=direct_sum(n+1,n)
    mass=np.diag([b]*(n+1)+[a]*n).astype(complex)
    for k in range(1,n+1):
        mass[k,n+k]=sqrt(k)*c
        mass[n+k,k]=sqrt(k)*d
    return mass,t


def three(x=.4,r=9.):
    """Hypercharges -1/2,+1/2,0. Two doublets and a Dirac singlet."""
    t=direct_sum(2,2,1)
    mass=np.diag([1.,1.,1.,1.,sqrt(r)])
    mass[0,4],mass[4,3]=x,x
    return mass,t


def delta(X,t):
    # X has definite electric-charge transfer zero. T1 and T2 norms agree.
    return sum(sgn*np.sum(np.abs(j@X-X@j)**2)
               for sgn,j in zip([1.,-1.],t))


def density(M,t,s):
    I=s*np.eye(len(M))
    L=np.linalg.inv(I+M@M.conj().T)
    R=np.linalg.inv(I+M.conj().T@M)
    H=L@M
    g=s*s*(delta(L,t)+delta(R,t))
    h=4*s*delta(H,t)
    return np.array([g+h,g])


def integral(M,t):
    scale=np.linalg.norm(M)/sqrt(len(M))
    values,err=quad_vec(lambda s:density(M/scale,t,s),0.,np.inf,
                        epsabs=2.e-13,epsrel=5.e-10)
    return values*scale**2


def kernels(i,j,div):
    """t, t_hat and theta_+ in Eqs. (7g,h), (10e,f), arXiv:2312.09099,
    and Eq. (24), arXiv:2301.03024. The scale is one in our units.
    """
    if abs(i-j)<1.e-10*(i+j):
        a=(i+j)/2
        return a*(div-log(a))/2,div-log(a),0.
    common=div-(log(i)+log(j))/2
    z=log(i/j)/(i-j)
    return ((i+j)*common/4+(i+j)/8-(i*i+j*j)*z/8,
            common+1-(i+j)*z/2, i+j-2*i*j*z)


def mass_basis(M,t,div=0.):
    """Independent published mass sums. Each generator is Cartesian."""
    l,x,rh=np.linalg.svd(M)
    f,b=0.,0.
    for sign,g in zip([1.,-1.],t):
        L=l.conj().T@g@l
        R=rh@g@rh.conj().T
        for i,m in enumerate(x):
            for j,n in enumerate(x):
                a,c=L[i,j],R[i,j]
                T,H,theta=kernels(m*m,n*n,div)
                w=abs(a)**2+abs(c)**2
                f+=8*sign*(w*T-(a*c.conjugate()).real*m*n*H)
                b+=sign*w*theta
    return np.array([f,b])


def kahler(M,t):
    l,x,rh=np.linalg.svd(M)
    result=0.
    for sign,g in zip([-1.,1.],t):
        L=l.conj().T@g@l
        R=rh@g@rh.conj().T
        for i,m in enumerate(x):
            for j,n in enumerate(x):
                _,hat,_=kernels(m*m,n*n,0.)
                C=1-hat
                result+=4*sign*abs(L[i,j]*n-m*R[i,j])**2*C
    return result


def scalar_example():
    """Dirac and scalar entries can have opposite signs beyond the condition."""
    t=direct_sum(2,2,1)
    M=np.diag([1.]*5)
    M[0,4]=M[4,0]=M[4,3]=.4
    M[3,4]=-.4
    return M,t


def counter_formula(s,x,r):
    a=s*(s+1+x*x)**2
    b=r*(s+1)**2
    return 2*s*x**4*(a-b)/(a+b)**2


def symbolic_counter():
    s,x,c=sp.symbols("s x c",positive=True)
    M=sp.Matrix([[1,0,x],[0,1,0],[0,x,c]])
    g=(s*sp.eye(3)+M*M.T).inv()
    h=(s*sp.eye(3)+M.T*M).inv()
    def diff(X):
        a=X[0,0]-1/(1+s)
        b=X[1,1]-1/(1+s)
        return (a*a+b*b-X[0,1]**2-X[1,0]**2)/2
    # In the two neutral components the two T3 signs are opposite.
    assert sp.factor(2*s*s*(diff(g)+diff(h))+4*s*diff(g*M)-counter_formula(s,x,c*c))==0
    lead=sp.integrate(2*s*(s-9)/((s+1)**2*(s+9)**2),(s,0,sp.oo))
    assert abs(float(lead)-leading(9.))<1.e-11


def leading(r):
    return 2*((3*r+1)*(r-1)-r*(r+3)*log(r))/(r-1)**3


def checks():
    rng=np.random.default_rng(20261212)
    cases=[two(n,1.,1.,.05*np.exp(1.5j),.05) for n in (1,2,5)]
    for n in (1,2,3,5,8):
        for _ in range(3):
            z=rng.uniform(.4,2.,4)*np.exp(1j*rng.uniform(0.,2*pi,4))
            cases.append(two(n,z[0],z[1],z[2]/(2*sqrt(n)),z[3]/(2*sqrt(n))))
    for M,t in cases:
        values=integral(M,t)
        assert np.all(values>0.)
        for s in [.01,.1,1.,10.,100.]:
            assert np.all(density(M,t,s)>-1.e-14)
        assert np.allclose(values,mass_basis(M,t),rtol=1.e-7,atol=2.e-10)
        assert np.allclose(values,mass_basis(M,t,2.4),rtol=1.e-7,atol=2.e-10)
        assert np.isclose(values.sum(),kahler(M,t),atol=3.e-10,rtol=2.e-8)
    M,t=two(4,.9,1.3,0.,0.)
    assert np.allclose(integral(M,t),0.,atol=1.e-14)
    # A degenerate doublet with weak-singlet admixtures, and extra copies.
    D=np.array([[1.,.2j],[.1,1.3]])
    M=block_diag(D,D) # order up1,up2,down1,down2
    M=block_diag(M,1.7,.67).astype(complex)
    M[:2,4:]=np.array([[.25,.04],[.15,-.13j]])
    M[4:,:2]=np.array([[-.2j,.09],[.023,.35]])
    t=tuple(block_diag(np.kron(g,np.eye(2)),0.,0.) for g in weak(2))
    assert np.all(integral(M,t)>0.)
    assert np.allclose(integral(M,t),mass_basis(M,t),rtol=2.e-9,atol=1.e-12)
    M,t=three()
    var=integral(M,t)
    assert var[0]<0. and var.sum()<0.
    assert np.allclose(var,mass_basis(M,t),atol=1.e-11)
    assert np.isclose(var.sum(),kahler(M,t),atol=1.e-11)
    assert np.isclose(integral(*three(.01))[0:2].sum()/1.e-8,leading(9.),atol=1.e-5)
    assert integral(*scalar_example())[1]<0.
    symbolic_counter()
    print("PASS")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    for n in [1,2,5,8]:
        M,t=two(n,1.,1.,.05*np.exp(1.5j),.05)
        value=integral(M,t)
        # One TeV^2 in dimensionful units if M=1 corresponds to 1 TeV.
        print("n",n,"fermion, scalar",value,"sum",value.sum(),"T at 2 TeV",
              value*2000**2*128/(8*pi*pi*246.2196719**2))
    for M,t in [three(),scalar_example()]:
        result=integral(M,t)
        print("outside", result,result.sum(),"mass sum",mass_basis(M,t))
    print("negative coefficient",leading(9.))
    if args.check:
        checks()


if __name__=="__main__":
    main()
