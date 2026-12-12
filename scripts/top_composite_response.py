#!/usr/bin/env python3
"""Colour-triplet scalar responses and a supersymmetric octet comparison.
Masses and widths in GeV. All amplitudes refer to the displayed sector only.
"""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import csv
from math import asin,log,log1p,sqrt,pi
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
import mpmath as mp

# PDG 2026 MC central values and RPP §10.3. Electroweak tree normalization.
MT,MH,MZ,MW = 172.60,125.13,91.1880,80.362
VEV = 1/sqrt(sqrt(2)*1.1663785e-5)
SW2 = 1-(MW/MZ)**2
TRACE = 4*MT**2/VEV
CAP = .330
LEDGER = Path(__file__).parent/"data/chiral_pairs.tsv"
SHA = "92a1e804fb4694f437e395e5c5e3dd253387e37e3a2736958790b5f272c642f2"


def scalar_width(n=6,upper=10.,trace=TRACE):
    beta = sqrt(1-(2*upper/MH)**2)
    return 3*trace**2*beta/(16*pi*MH*n)


def fraction(mu,scale=MT):
    """Fraction of the massive top source integral below Euclidean mu."""
    def f(t):
        if t<1.e-3:
            return sum((-1)**n*t**n/n for n in range(2,12))
        return t-log1p(t)
    return f((mu/MT)**2)/f((scale/MT)**2)


def loop(z):
    if z<=1:
        return asin(sqrt(z))**2
    b = sqrt(1-1/z)
    return -.25*(log((1+b)/(1-b))-1j*pi)**2


def scalar(m,s=MH**2):
    z=s/(4*m*m)
    if z<1.e-4:
        return 1/3+8*z/45+4*z*z/35+128*z**3/1575
    return (loop(z)-z)/(z*z)


def susy(m,s=MH**2):
    z=s/(4*m*m)
    return 2*loop(z)/z if z else 2.


def fermion(m,s=MH**2):
    return susy(m,s)-2*scalar(m,s)


def ztriangle(m,spin):
    """Kernels normalized to the gamma-gamma convention at MZ -> 0."""
    with mp.workdps(40):
        a,b = (mp.mpf(p)**2/(4*mp.mpf(m)**2) for p in (MH,MZ))
        x,y = 1/a,1/b
        f = lambda z:mp.asin(mp.sqrt(z))**2
        g = lambda z:mp.sqrt((1-z)/z)*mp.asin(mp.sqrt(z))
        i1 = (x*y/(2*(x-y)) + x*x*y*y*(f(a)-f(b))/(2*(x-y)**2)
              + x*x*y*(g(a)-g(b))/(x-y)**2)
        i2 = -x*y*(f(a)-f(b))/(2*(x-y))
        return float({"scalar":2*i1,"fermion":4*(i2-i1),"pair":4*i2}[spin])


def parameter(m,s,z,spin):
    """Independent triangle over Feynman parameters, below threshold."""
    def inner(t,x):
        numerator = {"scalar":8*x*t,"fermion":4*(1-4*x*t),"pair":4}[spin]
        return numerator/(1-(s*x*t+z*t*(1-x-t))/m**2)
    return quad(lambda x:quad(inner,0.,1-x,args=(x,))[0],0.,1.)[0]


def signed_bounds(radius=.3,tolerance=.10):
    weight = lambda m:VEV*scalar(m)/(2*m*m*fermion(MT))
    high,low = weight(MT-radius),weight(MT+radius)
    need = max(0.,(TRACE*low-tolerance)/(high-low))
    mcrit = brentq(lambda m:TRACE*weight(m)-tolerance,MT,1000.)
    return TRACE*low,TRACE*high,need,mcrit


def octets(M,r,fn):
    """Two charged Dirac octets with their two scalar copies each.
    Each sign is one vectorlike eigenpair in the adjoint, Dynkin factor six.
    """
    return 6*sum(x/(1+x)*fn(M*(1+x)) for x in (-r,r))


def extra(M,r,s=MH**2):
    return 2*scalar(MT,s)+octets(M,r,lambda m:susy(m,s))


def fit(M):
    return brentq(lambda r:extra(M,r),0.,.5,xtol=1.e-14)


def report_point(M):
    r = fit(M)
    oct_z = octets(M,r,lambda m:ztriangle(m,"pair"))
    ztop = 2*ztriangle(MT,"scalar")
    swcw = sqrt(SW2*(1-SW2))
    Z = 4/3*((3/8-SW2)*ztop+(.25-SW2)*oct_z)/swcw
    z = r*r/(1-r*r)
    return dict(M=M,r=r,y=2*M*r/VEV,light=M*(1-r),heavy=M*(1+r),
                residual=extra(M,r),Z=Z,zero=.5-18*z,two=-.5-18*z*(1+2*z))


def finite(response,u):
    """Extra low-energy log in units of one Dirac fundamental."""
    r=response
    return .5*log1p(u)+9*log((1-r*r*(1+u)**2)/(1-r*r))


def allowed():
    """Enumerate Yukawas of all heavy coloured representations and flips.
    List one from each conjugate pair by using H_d. The sum of 6Y is 3.
    """
    assert sha256(LEDGER.read_bytes()).hexdigest()==SHA
    reps=Counter()
    with LEDGER.open() as file:
        for d in csv.DictReader(file,delimiter="\t"):
            copies=int(d["full_flips_conjugate"])
            c,w,y,b,l=[int(d[k]) for k in ("colour","weak","6Y","6B","L")]
            if copies and c!=1:
                reps[c,w,y,b,l]+=copies
                reps[c if c==8 else -c,w,-y,-b,-l]+=copies
    out=[]
    for a in sorted(reps):
        c,w,y,b,l=a
        pair=(c if c==8 else -c,w+1,3-y,-b,-l)
        if pair not in reps:
            continue
        assert w==1
        charge=Fraction(y,6)
        ratio=abs(c)*charge**2/{3:1,6:5,8:6}[abs(c)]
        out.append((a,pair,min(reps[a],reps[pair]),ratio))
    return out


def trace_width(S,metric):
    """Minimum of g^* metric g with the linear constraint <S,g>=1."""
    value,U=np.linalg.eigh(metric)
    b=U.conj().T@S
    keep=value>1.e-12
    if np.linalg.norm(b[~keep])>1.e-10:
        return 0.
    return 1/np.sum(np.abs(b[keep])**2/value[keep])


def report():
    for row in allowed():
        print("heavy Yukawa",*row)
    print("v, trace", VEV,TRACE)
    for n in [2,6]:
        w = scalar_width(n)
        print(n,"width, trace fraction",w,sqrt(CAP/w))
    for scale in [.092,.3,1.,10.]:
        print("IR cutoff",scale,"fraction",fraction(scale))
    print("spectral fraction",(.3/(MT-10.))**2)
    print("A0, Ahalf, normalized extra top",scalar(MT),fermion(MT),
          2*scalar(MT)/fermion(MT))
    print("signed bound: min/max positive, negative sum needed, mass reach",signed_bounds())
    print("soft limit cancellation ratio",1/sqrt(37))
    for mass in (500.,1000.,1500.,2000.):
        print(report_point(mass))
    r = fit(1000.)
    print("Z kernels",ztriangle(MT,"scalar"),ztriangle(MT,"fermion"))
    for root in (0.,MH,250.,400.,500.,800.):
        print("sqrt(s), Delta Agg",root,extra(1000.,r,root*root))


def checks():
    assert sorted(x[3] for x in allowed())==[0,0,Fraction(2,15),Fraction(8,15),Fraction(4,3)]
    assert [x[2] for x in allowed() if x[3]==Fraction(4,3)]==[3]
    assert np.isclose(trace_width(np.ones(6),np.eye(6)),1/6)
    assert np.isclose(trace_width(np.ones(2),np.diag([1.,0.])),0.)
    assert np.isclose(trace_width(np.array([1.,0.]),np.diag([2.,0.])),2.)
    assert np.isclose(scalar_width(6),18.38047969)
    for m in (MT,500.,1000.):
        for label,fn in [("fermion",fermion),("scalar",scalar),("pair",susy)]:
            assert np.isclose(parameter(m,MH**2,0.,label),fn(m),atol=2.e-11,rtol=0.)
            assert np.isclose(parameter(m,MH**2,MZ**2,label),ztriangle(m,label),atol=2.e-11,rtol=0.)
    assert abs(extra(1000.,1/sqrt(37),0.))<1.e-12
    for M in (500.,1000.,1500.,2000.):
        v = report_point(M)
        r=v["r"]
        assert abs(v["residual"])<1.e-12
        gam=2*(3*4/9)*scalar(MT)+8*sum(x/(1+x)*susy(M*(1+x)) for x in (-r,r))
        assert abs(gam)<1.e-12
        eps=2.e-4
        assert np.isclose((finite(r,eps)-finite(r,-eps))/(2*eps),v["zero"],atol=1e-7)
        assert np.isclose((finite(r,eps)+finite(r,-eps))/eps**2,v["two"],atol=1e-6)
        for t in (400.,500.,800.):
            tau=t*t/(4*MT**2)
            b=sqrt(1-1/tau)
            assert np.isclose(extra(M,r,t*t).imag,pi/tau**2*log((1+b)/(1-b)))
        assert v["Z"]>0
    # Compare arbitrary on-shell trilinears with the sharp Cauchy minimum.
    rng=np.random.default_rng(20261212)
    for _ in range(40):
        a = rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
        H = a+a.conj().T
        H += (TRACE-H.trace().real)/6*np.eye(6)
        masses = rng.uniform(.1,10.,6)
        beta = np.sqrt(1-(2*masses/MH)**2)
        W = 3/(16*pi*MH)*np.dot(beta,np.abs(np.diag(H))**2)
        assert W>=scalar_width(6)-1e-10
    print("PASS")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--ledger",type=Path,help="path to PhysRes2 chiral-pairs/spectrum.tsv")
    args=parser.parse_args()
    report()
    if args.ledger:
        assert LEDGER.read_bytes()==args.ledger.read_bytes()
        print("matched complete PhysRes2 ledger")
    if args.check:
        checks()
