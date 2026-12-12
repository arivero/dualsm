#!/usr/bin/env python3
"""Flat open-string masses, two soft sources and the common-shift determinant.
All masses in GeV. Inputs are PDG 2026 MC central values.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations,product,combinations
from math import sqrt,pi,exp
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import zeta

CHARGED=Path(__file__).parent/"data/charged.tsv"
assert sha256(CHARGED.read_bytes()).hexdigest()=="3b37af7eb3f4330d8eae68afc2fc6ca54b64fe95d4e8bc6fe0cd9718d38246b6"
with CHARGED.open() as stream:
    weights={int(d["id"]):Q(d["mass"]) for d in csv.DictReader(stream,delimiter="\t")}
weights.update({311:Q(".497611"),421:Q("1.86484"),511:Q("5.27972"),531:Q("5.36693")})
LABELS="udscb"
PAIRS={"ud":211,"us":321,"uc":421,"ub":521,"ds":311,
       "dc":411,"db":511,"sc":431,"sb":531,"cb":541}
LEPTONS=[weights[i] for i in [11,13,15]]
CHARGES=[[211,321,521],[411,431,541]]


def gram():
    m=np.zeros((5,5))
    for (i,j),pid in PAIRS.items():
        a,b=LABELS.index(i),LABELS.index(j)
        m[a,b]=m[b,a]=float(weights[pid])
    g=(m[0,1:,None]**2+m[None,0,1:]**2-m[1:,1:]**2)/2
    pts=np.vstack([np.zeros((1,4)),np.linalg.cholesky(g)])
    assert np.allclose(m,np.linalg.norm(pts[:,None]-pts[None,:],axis=2))
    return m,g,pts


def observed(n):
    return [weights[i] for row in CHARGES for i in row[:n]]


def assignments(n):
    return sorted(set(permutations(list(range(3-n,3))*2)))


def interval(n,case):
    pairs=list(zip(observed(n),[LEPTONS[i] for i in case]))
    lower=max(abs(x-y) for x,y in pairs)
    square=max(abs(x*x-y*y) for x,y in pairs)
    upper=min(x+y for x,y in pairs)
    return float(lower),sqrt(square),float(upper)


def endpoints(n,case,opposite=True,offset=False):
    """Minimax error in squared masses, eliminating both endpoint rows.
    Each sign array is identified with its overall reversal.
    """
    g=[x*x-LEPTONS[i]**2 for x,i in zip(observed(n),case)]
    best=None
    for tail in product([1,-1],repeat=2*n-1):
        a=(1,)+tail
        if opposite and any(sum(e for e,i in zip(a,case) if i==l) for l in set(case)):
            continue
        k=[g[i]*a[i]-g[i+n]*a[i+n] for i in range(n)]
        j=[a[i]-a[i+n] for i in range(n)]
        choices={Q(0)}
        if offset:
            for i,l in combinations(range(n),2):
                if j[i]!=j[l]:
                    choices.add(max(Q(0),(k[i]-k[l])/(j[i]-j[l])))
        for s in choices:
            vals=[x-s*z for x,z in zip(k,j)]
            rec=((max(vals)-min(vals))/4,s,a)
            if best is None or rec<best:
                best=rec
    return best


def test_spectra(n):
    rows=assignments(n)
    fold=(1,1,2,2) if n==2 else (1,1,0,2,2,0)
    print("n",n,"assignments",len(rows),"fold interval",interval(n,fold))
    for k in (0,1):
        best=min((interval(n,c)[k]-interval(n,c)[2],c) for c in rows)
        print("best gap (lower minus upper)",k,best,interval(n,best[1]))
    for op,shift in product([False,True],repeat=2):
        data=[endpoints(n,c,op,shift) for c in rows]
        m,s,a=min(data)
        mf,sf,af=data[rows.index(fold)]
        print("opposite,offset",op,shift,"best",float(m),float(s),a,"fold",float(mf),float(sf),af)
        if not shift or n==3:
            assert m>0
        else:
            assert mf==0
    assert all(interval(n,c)[1]>interval(n,c)[2] for c in rows)
    return fold


def paired(case):
    g=np.array([float(x*x-LEPTONS[i]**2) for x,i in zip(observed(2),case)]).reshape((2,2))
    b=g.mean()
    eps=g-b
    d=eps*np.array([[1,-1],[-1,1]])
    assert np.isclose(d[1,0]-d[0,0],d[1,1]-d[0,1])
    delta_ds=d[0,1]-d[0,0]
    delta_cu=d[1,0]-d[0,0]
    print("b, sqrt b",b,sqrt(b),"FI shifts",eps)
    print("neutral K^2 test",b+delta_ds,b-delta_ds,"D^2 test",b+delta_cu,b-delta_cu)
    print("unweighted, Yukawa-weighted remainder",eps.sum(),
          (eps*np.asarray([float(x)**2 for x in LEPTONS[1:]])[:,None]).sum())
    return b,eps


def half_shift(m,R):
    """One real degree. Scalar antiperiodic, fermion periodic."""
    if m==0:
        return -7*zeta(3,1)/(128*pi**4*R**2)
    a=2*pi*m*R
    return -sum((1+i*a)*exp(-i*a)/i**3 for i in range(1,1000,2))/(16*pi**4*R**2)


def solve_heat(m,R):
    """Integrate the direct and image sums in their respective convergence domains."""
    def direct(t):
        return exp(-m*m*t)*sum(exp(-(i+.5)**2*t/R**2)-exp(-i*i*t/R**2)
                              for i in range(-18,19))
    def images(t):
        return -4*sqrt(pi/t)*R*exp(-m*m*t)*sum(exp(-(pi*i*R)**2/t) for i in range(1,24,2))
    T=pi*R*R
    assert abs(direct(T)-images(T))<1.e-13
    lo=quad(lambda u:images(u)/u**2,0.,T,epsabs=2.e-15)[0]
    hi=quad(lambda u:direct(u)/u**2,T,np.inf,epsabs=2.e-15)[0]
    return (lo+hi)/(32*pi**2)


def sheet_check():
    """Test a local shift with a signed, exactly vanishing unweighted trace."""
    b,eps=paired((1,1,2,2))
    d=np.array([[float(LEPTONS[1])**2]*2,[float(LEPTONS[2])**2]*2])
    assert np.allclose(d+b+eps,np.array(observed(2),float).reshape(2,2)**2)
    t=1.e-6
    terms=np.exp(-t*d)*np.expm1(-t*eps)
    assert abs(terms.sum()/t)<2.e-6
    assert np.isclose(-(d*terms).sum()/t,(d*eps).sum(),rtol=4.e-6)
    return b


def check_pdg(file):
    for line in file.read_text().splitlines():
        if line.startswith("*") or not line[:32].strip().isdigit():
            continue
        idx=int(line[:32])
        if idx in weights:
            assert Q(line[33:51].strip())==weights[idx]
    for idx in weights:
        assert any(z[:32].strip()==str(idx) for z in file.read_text().splitlines())


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--pdg",type=Path,help="optional PDG mass_width_2026.txt")
    args=parser.parse_args()
    if args.pdg:
        check_pdg(args.pdg)
    m,g,pts=gram()
    print("Gram",np.linalg.eigvalsh(g),"det",np.linalg.det(g),"positions",pts)
    print("down-pair diameter bound",2*m[np.ix_([1,2,4],[1,2,4])].max())
    fold=test_spectra(2)
    test_spectra(3)
    b,eps=paired(fold)
    mu=float(LEPTONS[1])
    delta=sqrt(float(weights[211]**2-LEPTONS[1]**2))
    R=1/(2*delta)
    print("mu-pi shift, radius, next fermion",delta,R,sqrt(mu*mu+4*delta*delta))
    print("dV/dm0^2, MeV^2",1.e6*half_shift(mu,R),1.e6*half_shift(0.,R))
    if args.check:
        assert np.isclose(sheet_check(),b)
        x=pts+np.array([.22,.15,.55,-.12])
        plus=np.linalg.norm(x[:,None]+x[None,:],axis=2)
        assert np.allclose(plus**2+m**2,2*(np.sum(x*x,axis=1)[:,None]+np.sum(x*x,axis=1)[None,:]))
        # Shortest representatives need not share one lift. Check the
        # triangle bound on image and ordinary strings after winding.
        L=np.array([.5,.9,1.3,1.6])
        norm=lambda x:np.linalg.norm(x-L*np.rint(x/L),axis=-1)
        ordinary=norm(x[:,None]-x[None,:])
        images=norm(x[:,None]+x[None,:])
        for i,j,k,l in product(range(5),repeat=4):
            assert abs(images[i,j]-images[k,l])<=ordinary[i,k]+ordinary[j,l]+1e-13
        for n in product([0,.5],repeat=4):
            h=np.array(n)*L
            a,b0=norm(x),norm(x+h)
            assert np.all(abs(a*a-b0*b0)<=norm(h)**2+1.e-13)
        for y in (0.,mu,.25):
            assert np.isclose(half_shift(y,R),solve_heat(y,R),atol=1.e-15,rtol=3.e-10)
        print("PASS")


if __name__=="__main__":
    main()
