#!/usr/bin/env python3
"""Weak form factors on one chiral orbit. Energies in GeV."""
from argparse import ArgumentParser
from dataclasses import dataclass
from itertools import product
from math import hypot, log, pi, sqrt
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import brentq

# Conigli et al. 2512.19294, FLAG 2411.04268 (36), (73).
FP, R, Q, F = .1305/sqrt(2), 1.1872, 27.42, .9677
P, K = .135**2, .4946**2
with (Path(__file__).parent/"data/charged.tsv").open() as stream:
    CM = {r["name"]: float(r["mass"]) for r in csv.DictReader(stream,delimiter="\t")}
PI2 = CM["pi"]**2


def orbit(p=P,k=K,R=R,q=Q,f=F):
    """Only ratios are needed. Normalize F_pi to 1 in the orbit algebra."""
    P1,P2 = 1.,R*R
    P3 = P1+P2-2*R*f
    s = (q-1)*(k*P2/(q+1)-p/2)/P3
    d = k-p
    assert P3>0 and s>d>0
    w = (p*(q+1)/4-k*P2/(q+1))/2
    g = w-(p*(P3-P2)+k*(P1-P3)+s*(P2-P1))/4
    N = -2*g/R
    assert np.isclose(N,(R-f)*(s-d)+R*(2*k/(q+1)-p),atol=1.e-12)
    CT = f+N/(s-d)
    lam = PI2*N/(s*d*f)
    curv = 2*PI2*lam/s
    return dict(s=s,T=P3,Fs=FP*sqrt(P3),root=sqrt(s),N=N,fminus=N/s,
                slope=lam,curvature=curv,CT=CT,dCT=CT-R,logC=log(CT/f),
                limit=f-N/d)


def metric(R=R,q=Q,f=F,sk=.4032):
    """Graph of the cofactor. w is (lambda a)^2, not a Ward coefficient."""
    D = orbit(R=R,q=q,f=f)
    h = sqrt(D["T"])/R
    r = (1+h)/(1-h)
    Z = ((1+r)/(2*R))**2
    w = max(0.,(Z-1)/(r*r-Z))
    zp,zk = 1+w*r*r,1+w
    a = FP/(2*sqrt(zp))
    assert np.isclose((1+w*r)/sqrt(zp*zk),f)
    p0 = P*zp
    j = K*(1+r)*zk/(q+1)
    ell = (p0-j)/(r-1)
    t = j-ell
    assert np.isclose((q-1)*(t-ell)/(r-1)/zk,D["s"])
    slope = -sk/(1+q)*(1+r)*(t-ell)/(t*r-ell)
    v = np.array([1.,1.,r])
    N = np.array([[0.,r,1.],[r,0.,1.],[1.,1.,0.]])
    G = np.eye(3)+w*N@N
    b = (v+np.linalg.solve(G,v))/2
    tangent = np.array([1.,1.,-2*r])
    m = np.array([b[2]/zp,b[0]/zk,abs(2*b[2]-8*r*b[0])/(tangent@G@tangent)])
    return dict(r=r,w=w,zp=zp,zk=zk,a=a,lam=sqrt(w)/a,t=t,ell=ell,
                sigma_p=slope,naive=r*zk/zp,mass=m,ratio=m[0]/m[1],neutral=m[2]/m[1])


def stiffness(R=R,q=Q,f=F,sk=.4032):
    """Project the constrained compatibility test onto the radial coordinate."""
    import sympy as sp
    point = metric(R,q,f,sk)
    r,w,zp,zk,t,l,sp0 = [point[i] for i in ("r","w","zp","zk","t","ell","sigma_p")]
    # Use the exact rational expression for the inverse normal norm.
    X = sp.Symbol("u",positive=True)
    b = r/X**2
    normal = X**2*(2*X**4*w+X**2*b**2*w+X**2+2*b**2)/(4*X**4*w**2+4*X**2*w+b**2*w+1)
    y0 = float(normal.subs(X,1))
    d1,d2 = [float((1/normal).diff(X,n).subs(X,1)) for n in (1,2)]
    s0 = (t*(1-q*r)+l*(q-r))/(1-r*r)
    s1 = y0*y0*d1/(4*(1-r*r))
    cp,ck = w*r*r/zp,w/zk
    dfp = 1-2*cp
    dfk = (1-2*r)/(1+r)+ck
    ap = -.5-r*l/(t+r*l)+2*cp-dfp
    ak = (l/(t+l)-(1-2*r)/(1+r)-2*ck)/2-dfp
    beta = dfk-dfp
    req = -4*(1+q)*(t*r-l)*(beta-sp0*ap-sk*ak)/sk
    c0 = s0*(2+10*r*r)-6*t*r*q-2*l*(2*r+q)
    c1 = s1*(2+10*r*r)-y0*y0*d2/2
    y = (req-c0)/c1
    return s0,s1,c0,c1,req,y


def symbolic():
    import sympy as sp
    x,y,z,a,b,h,l,P1,P2,P3 = sp.symbols("x y z a b h l A B C")
    A = sp.I*sp.Matrix([[0,1,0],[1,0,0],[0,0,0]])/2
    B = sp.I*sp.Matrix([[0,0,0],[0,0,1],[0,1,0]])/2
    C = sp.Matrix([[0,0,-1],[0,0,0],[1,0,0]])/2
    assert A*B-B*A==C/2 and B*C-C*B==A/2 and C*A-A*C==B/2
    left,right = x*A+y*B+z*C,x*A+y*B-z*C
    def coeff(n):
        U = sum((left**i*sp.diag(a,a,b)*right**(n-i)/
                 (sp.factorial(i)*sp.factorial(n-i)) for i in range(n+1)),sp.zeros(3))
        return sp.expand(-2*sp.trace(sp.diag(l,l,h)*U))
    q2 = coeff(2)
    d1,d2,d3 = [sp.factor(q2.diff(t,2)) for t in (x,y,z)]
    w = sp.factor(coeff(3).diff(x,y,z))
    for eq in (d1-4*a*l,d2-(a+b)*(h+l),d3-(b-a)*(h-l),w-(a*h-b*l)/2):
        assert sp.expand(eq)==0
    coords = sp.Matrix([x,y,z])
    dx,dy,dz = sp.symbols("dx dy dz")
    vel = sp.Matrix([dx,dy,dz])
    omega = vel-coords.cross(vel)/4
    kinetic = sp.expand(omega.dot(sp.diag(P1,P2,P3)*omega)/2)
    metric = sp.hessian(kinetic,(dx,dy,dz))
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        F = (P1,P2,P3)
        gamma = (metric[i,k].diff(coords[j])+metric[i,j].diff(coords[k])
                 -metric[j,k].diff(coords[i])).subs({x:0,y:0,z:0})/(2*F[i])
        assert sp.simplify(gamma-(F[k]-F[j])/(4*F[i]))==0
    # In the canonical one-linear-source limit the current divergence
    # couples only to the scalar. f0 must have no constant tail.
    t3 = w-((d1/P1)*(P3-P2)+(d2/P2)*(P1-P3)+(d3/P3)*(P2-P1))/4
    target = d2/(a+b)**2-d1/(4*a*a)
    N = -t3.subs({P1:4*a*a,P2:(a+b)**2,P3:(b-a)**2})/(a*(a+b))
    assert sp.factor(N-target)==0


def report():
    d = orbit()
    print("orbit",d)
    print("canonical",orbit(f=1.))
    print("metric",metric())
    print("inverted f from both slopes",brentq(lambda f:metric(f=f)["sigma_p"]+.0208,.9,1.))
    print("soft intercept, slope and radial intercept, slope, target, inferred y",stiffness())
    v = PI2/.89188**2
    s = PI2*(d["logC"]-.0398)/(K-P)
    print("vector pole slope, curvature",v,2*v*v)
    print("dispersive slope, curvature",s,s*s+.000416)
    corners = [orbit(R=R+u*hypot(.0059,.0084),q=Q+v*.12,f=F+w*.0027)
               for u,v,w in product([-1,1],repeat=3)]
    for key in ["root","slope","curvature","dCT","logC"]:
        vals = [d[key] for d in corners]
        print("input corners",key,min(vals),max(vals))


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    report()
    if args.check:
        symbolic()
        central = orbit()
        assert np.isclose(central["slope"],.01317807777916718,rtol=1.e-11)
        assert np.isclose(central["curvature"],.0007191170075624652,rtol=1.e-11)
        assert np.isclose(metric()["naive"],2*R*F-1)
        assert stiffness()[-1]<0.
        assert np.isclose(metric(f=1.)["ratio"],2*R-1)
        print("PASS")
