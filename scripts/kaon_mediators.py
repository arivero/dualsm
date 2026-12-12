#!/usr/bin/env python3
"""Cofactor multiplets, finite poles and one-loop threshold. GeV."""
from argparse import ArgumentParser
from math import acos, atan, cos, sin, sqrt, tan, log, pi
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from kaon_current import orbit, metric, P, K, Q, R, F, FP, PI2


def match(M):
    """Continue the positive-angle solution with 1 < r and M >= 1 GeV."""
    assert M>=1.
    d1,d2 = 1-P/M**2,1-K/M**2
    delta = acos(F)
    def values(theta):
        x = theta+delta
        a1,a2 = tan(x)*d1,tan(theta)*d2
        L1 = cos(x)+a1*sin(x)
        L2 = cos(theta)+a2*sin(theta)
        return a1/a2,a2,L1,L2
    def objective(t):
        r,z,A,B = values(t)
        return (1+r)*B-2*R*A
    t = brentq(objective,.0001,pi/2-delta-.0001,xtol=1.e-14)
    r,z,A,B = values(t)
    return r,z,FP/(2*A)


def scalar_matrix(shift,alpha,M):
    q = M*M
    return np.array([[shift+alpha*alpha*q,-alpha*q],[-alpha*q,q]])


def finite(M):
    r,z,a = match(M)
    X = M*M
    ap,ak = z*r,z
    bp,bk = ap/(1-P/X),ak/(1-K/X)
    np_,nk = sqrt(1+bp*bp),sqrt(1+bk*bk)
    assert np.isclose((1+bp*bk)/(np_*nk),F)
    Ap,Ak = 1+ap*bp,1+ak*bk
    p0,k0 = P*Ap,K*Ak
    j = k0*(1+r)/(Q+1)
    ell = (p0-j)/(r-1)
    t = j-ell
    s0 = (Q-1)*(t-ell)/(r-1)
    # Bare cubic in the linear meson. Real generators have c=1/2.
    bare = orbit(p0,k0,(1+r)/2,Q,1.)
    assert np.isclose(bare["s"],s0)
    Gs = a*(r-1)
    g0 = -bare["N"]/(2*Gs)
    # Cubic terms in M^2 |Z-lambda cof(Phi)|^2.
    C = -X*z/(2*a)
    g = np.array([g0+C*(bp-ap+bk-ak+z),C])/(np_*nk)
    mat = scalar_matrix(s0,-z,M)
    lam,U = np.linalg.eigh(mat)
    residues = -2*(Gs*np.array([1.,-z])@U)*(U.T@g)
    Delta = K-P
    CT = F+np.sum(residues/(lam-Delta))
    sl = PI2*np.sum(residues/lam)/(Delta*F)
    curv = 2*PI2**2*np.sum(residues/lam**2)/(Delta*F)
    heavier = np.array([sqrt(Ap),sqrt(Ak)])*M
    leakage = np.array([(ap-bp)/Ap,(ak-bk)/Ak])
    return dict(M=M,r=r,z=z,a=a,coupling=M*z/a,ell=ell,p0=p0,k0=k0,
                s0=s0,lam=lam,poles=np.sqrt(lam),heavy=heavier,residues=residues,
                CT=CT,slope=sl,curvature=curv,limit=F-np.sum(residues)/Delta,
                strength=1/(1+leakage**2),axial_ratio=leakage)


def bound(M0):
    """Tower bound. The hypotheses here assume r>=1 and M_j>=M0."""
    d = sqrt(1-F*F)
    r0 = (1+d)/(1-d)
    assert (M0**2-K)/(M0**2-P) > 1/r0
    beta = 1-(K/(M0**2-K))**2
    assert 0<beta<=1
    # Lower bound on sum alpha_i^2. The single interior extremum is a maximum.
    A = ((1+r0)**2-4*R*R)/(4*R*R*r0*r0-beta*(1+r0)**2)
    amin = min(A,1/(4*R*R-beta))
    gmin = M0*(1+r0)*sqrt(amin*(1+beta*amin))/(R*FP)
    strength = [1-(t/(2*M0**2-t))**2 for t in (P,K)]
    return dict(r0=r0,A=amin,g=gmin,loop=gmin**2/(4*pi**2),strength=strength)


def shell(H,M,g,shift,lo,hi):
    """dV/dH with H = v_k^2, shift fixed. One complex test fluctuation."""
    X = M*M
    def integrand(s):
        dZ = g*g/(s+X)
        Z = 1+H*dZ
        return -s*shift*dZ/(Z*(s*Z+shift))
    return quad(integrand,lo*lo,hi*hi,epsabs=1.e-12)[0]/(16*pi*pi)


def low_local(H,M,g,shift,lo,hi):
    """Replacing Z(s) by Z(0), only reliable for small momenta."""
    Z = 1+H*g*g/M**2
    L,U = lo**2,hi**2
    return -shift*g*g/(M*M*Z*Z)*(U-L-shift/Z*log((U*Z+shift)/(L*Z+shift)))/(16*pi*pi)


def scalar_response(M):
    return finite(M)["poles"][-1]


def pick(mass=1.43):
    return brentq(lambda M:scalar_response(M)-mass,1.,1.60)


def report():
    for M in [1.,pick(),2.,5.]:
        print("finite",finite(M))
    for scale in [.8,1.,1.2,1.5]:
        print("tower",scale,bound(scale))
    for mass in [1.38,1.43,1.48]:
        sample = finite(pick(mass))
        print("heavy mass",mass,"M, pseudoscalars, light scalar",
              sample["M"],sample["heavy"],sample["poles"][0])
    # A weak reference point independent of the strong phenomenological fit.
    for lo,hi in [(0.,.3),(.3,1.),(1.,10.),(10.,100.)]:
        test = (.2**2,1.,1.,.092**2,lo,hi)
        print("weak-shell",lo,hi,*(1e6*fn(*test) for fn in (shell,low_local)))


def check():
    # The low-energy limit must reproduce the nonlinear orbit result.
    low = finite(1000.)
    for key in ["slope","curvature","CT"]:
        assert np.isclose(low[key],orbit()[key],rtol=2.e-6)
    assert np.isclose(low["poles"][0],orbit()["root"],rtol=2.e-6)
    assert np.isclose(low["z"]**2,metric()["w"],rtol=2.e-6)
    for M in [1.,pick(),2.,5.]:
        d = finite(M)
        assert np.all(d["strength"]>=bound(M)["strength"])
        assert d["coupling"]>=bound(M)["g"]
        for i,(shift,alpha,t) in enumerate([(d["p0"],d["r"]*d["z"],P),(d["k0"],d["z"],K)]):
            ew,U = np.linalg.eigh(scalar_matrix(shift,alpha,M))
            assert np.allclose(ew,[t,d["heavy"][i]**2])
            projected = U.T@np.array([1.,alpha])
            assert np.isclose(projected[1]/projected[0],d["axial_ratio"][i]) or np.isclose(
                   -projected[1]/projected[0],d["axial_ratio"][i])
    # Test the determinant sensitivity against independent matrix traces.
    H,g,M,shift = .2**2,1.,1.,.092**2
    dA = np.array([[g*g,-g*M/(2*sqrt(H))],[-g*M/(2*sqrt(H)),0.]])
    free = scalar_matrix(0.,g*sqrt(H)/M,M)
    split = scalar_matrix(shift,g*sqrt(H)/M,M)
    def trace_kernel(s):
        R = np.linalg.inv(s*np.eye(2)+split)-np.linalg.inv(s*np.eye(2)+free)
        return s*np.trace(R@dA)
    for L,U in [(0.,.3),(.3,1.),(1.,10.)]:
        other = quad(trace_kernel,L*L,U*U,epsabs=1.e-12)[0]/(16*pi*pi)
        assert np.isclose(other,shell(H,M,g,shift,L,U),rtol=3.e-9,atol=1.e-15)
    assert np.isclose(np.trace(split-free),shift)
    assert np.isclose(np.trace(split@split-free@free),2*shift*g*g*H+shift**2)
    # Random towers test the positive-overlap inequality without degeneracy.
    rng = np.random.default_rng(42)
    for _ in range(50):
        M = 1+rng.random(7)
        a = rng.normal(size=7)
        for t in [P,K]:
            b = a/(1-t/(M*M))
            overlap = (1+a@b)**2/((1+a@a)*(1+b@b))
            assert overlap>=1-(t/(2-t))**2
    print("PASS")


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    report()
    if args.check:
        check()
