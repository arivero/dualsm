"""Finite mass gg -> hh for the light-partner examples of DualSM #39.

Use the LoopTools executable and the PDF4LHC21_40 central grid. See
papers/COMPOSITE-TOP-GLUON.md for build, reference inputs and limitations.

The archived arrays in scripts/data are quadrature weights, not event samples.
hh-benchmarks.npz uses --ne 9 --nz 7 and hh-one-factor.npz uses --scan --ne 12 --nz 9.
For np.load(path) as d, axis 0 is d["mhh"] in GeV and axis 1 is d["abs_cos_theta"].
d[name].sum() is the inclusive LO ratio. For a common acceptance array A use
(A * d[name]).sum() / (A * d["top"]).sum() for the fiducial ratio in that model.

"""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import tempfile

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import CubicSpline, RectBivariateSpline
from scipy.optimize import brentq

import octet_thresholds as octet
import single_yukawa as single
from top_composite_response import MT, MH, fit, susy, scalar, fermion

ENERGY = 13000.
EDGES = [2*MH, 345.2, 400., 600., 1000., 2000., 4000., 8000., ENERGY]


def quad(n):
    x, w = leggauss(n)
    return (x+1)/2, w/2


def block(weight, bare, slope):
    # The sign of a real symmetric Dirac eigenvalue enters the mixed boxes.
    m, rotation = np.linalg.eigh(bare+slope)
    y = rotation.T @ slope @ rotation
    return weight, m, y


def doublet(scale, r, rho=1., weight=6.):
    return block(weight, np.diag([scale*np.sqrt(rho), scale/np.sqrt(rho)]),
                 scale*r*np.array([[0., 1.], [1., 0.]]))


def models(scan=False):
    top = block(1., np.zeros((1,1)), np.array([[MT]]))
    # One determinant factor 1-r^2 u^2 in a complete vectorlike fundamental.
    def one(scale, on_shell):
        def match(r):
            return 2*scalar(MT) + sum(sign*r/(1+sign*r)*susy(scale*(1+sign*r))
                                      for sign in (-1, 1))
        r = brentq(match, 0, min(.6, 1-MH/(2*scale)-1e-6)) if on_shell else 1/np.sqrt(7)
        return doublet(scale, r, weight=1.)
    def conjugates(scale):
        # Keep the quartic coefficient 1/13. Only the single-Higgs pole is fitted.
        def solution(cos2):
            c, s = np.sqrt((1+cos2)/2), np.sqrt((1-cos2)/2)
            y = scale*13**(-.25)*np.array([[c,-s],[s,c]])
            zero = np.zeros_like(y)
            return block(1.,scale*np.diag([1.,-1.,1.,-1.]),np.block([[zero,y],[y.T,zero]]))
        def error(cos2):
            _,m,y = solution(cos2)
            return 2*scalar(MT)+sum(y[i,i]/v*susy(abs(v)) for i,v in enumerate(m))
        x = brentq(error, .3, .8)
        row=solution(x)
        print("conjugates cos(2 theta), masses",x,row[1])
        return row
    if scan:
        scales = [80.,90.,110.,130.,150.,175.,200.,220.,250.,280.,300.,360.,400.]
        points = {f"real {m:g}": [top, one(m, True)] for m in scales}
        for name, (_, (_, masses, _)) in points.items():
            print(name, "masses", masses)
        return points
    r, b, rho = octet.invert(1000., True)
    # A constant sign change of the second left field makes the sextet
    # symmetric with opposite signed eigenvalues. Both weak components enter.
    six = block(10., np.diag([1000.,-1000.]),1000*b*np.array([[0.,1.],[1.,0.]]))
    result = {
        "one factor at zero": [top, one(1000., False)],
        "one factor at pole": [top, one(1000., True)],
        "equal octets": [top, doublet(1000.,fit(1000.))],
        "single Yukawa": [block(1., *single.fit())],
        "custodial": [top, doublet(1000.,r,rho,12.),six],
        "conjugates 750": [top, conjugates(750.)],
    }
    for scale in [500., 1500., 2000.]:
        result[f"equal octets {scale:g}"] = [top,doublet(scale,fit(scale))]
    for scale in [500., 1000., 2000.]:
        r, rho = octet.invert(scale)
        result[f"split octets {scale:g}"] = [top,doublet(scale,r,rho)]
    return result


def coefficients(parts):
    # Returns linear combinations of individual triangle and two spin kernels.
    out = {}
    for w,m,y in parts:
        for i,mi in enumerate(m):
            for j,mj in enumerate(m):
                if abs(y[i,j]) < 1e-8:
                    continue
                key = (round(float(mi),9), round(float(mj),9))
                a,b = out.get(key,(0.,0.))
                out[key] = (a+(w*y[i,i]/mi if i==j else 0.),b+w*y[i,j]**2)
    return out


class Grid:
    """Read x*g(x,Q) and alpha_s from the specified single-subgrid data."""
    def __init__(self, path):
        data = (path/"PDF4LHC21_40_0000.dat").read_bytes()
        meta = (path/"PDF4LHC21_40.info").read_bytes()
        assert hashlib.sha256(data).hexdigest()=="045fef13376a6fa147c0a8c3a785f3e7418e9e6fa15957cf7008799b2a375e55"
        assert hashlib.sha256(meta).hexdigest()=="848a9b5e01c2032bd5d39d52ff9acdd7875fe9c0573af7be185a3defbefc5274"
        lines = data.decode().split("---")[1].strip().splitlines()
        x, q = (np.fromstring(line, sep=" ") for line in lines[:2])
        col = lines[2].split().index("21")
        g = np.loadtxt(lines[3:], usecols=col).reshape(len(x),len(q))
        self.xg = RectBivariateSpline(np.log(x),np.log(q),g)
        def values(tag):
            return np.fromstring(re.search(tag+r": \[([^\]]+)\]",meta.decode())[1],sep=",")
        self.alpha = CubicSpline(np.log(values("AlphaS_Qs")),values("AlphaS_Vals"))

    def weights(self, e, scale=0.5, order=100):
        """Convolution in rapidity, stripping common factors and the angle measure."""
        y,w = quad(order)
        span = np.log(ENERGY/e)
        rapidity = span[:,None]*y
        logq = np.log(e*scale)
        def g(sign):
            return np.maximum(0,self.xg(-span[:,None]+sign*rapidity,logq[:,None],grid=False))
        lum = 2*span*((g(1)*g(-1)) @ w)
        return e*np.sqrt(1-(2*MH/e)**2)*lum*self.alpha(logq)**2


def sample(thresholds, ne, nz):
    boundaries = np.unique(EDGES+[round(x,7) for x in thresholds if 2*MH<x<ENERGY])
    x,w = quad(ne)
    z,v = quad(nz)
    smooth = np.sin(np.pi*x/2)**2
    w *= np.pi/2*np.sin(np.pi*x)
    e = np.concatenate([a+(b-a)*smooth for a,b in zip(boundaries,boundaries[1:])])
    weight = np.concatenate([(b-a)*w for a,b in zip(boundaries,boundaries[1:])])
    return e,weight,z,v


def run_kernel(binary,pairs,e,z):
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"input"
        output=Path(d)/"output"
        with path.open("w") as f:
            print(len(pairs),file=f)
            for i,j in pairs:
                print(i,j,file=f)
            for mass in e:
                for ct in z:
                    print(mass,ct,MH,file=f)
        subprocess.run([binary.resolve(),path,output],check=True)
        a=np.loadtxt(output,ndmin=2)
        assert np.isfinite(a).all() and len(a)==len(z)*len(e)
        return (a[:,::2]+1j*a[:,1::2]).reshape(len(e),len(z),len(pairs)+1,3)


def rates(binary,grid,ne,nz,scan=False,templates=None):
    points={name:coefficients(part) for name,part in models(scan).items()}
    pairs=sorted(set().union(*(row.keys() for row in points.values())))
    # All crossed invariants are spacelike. The gluon channel cuts a same-mass pair.
    thresholds={2*abs(mi) for mi,mj in pairs}
    e,w,z,v=sample(thresholds,ne,nz)
    print("cells", len(e),len(z),"ordered pairs",len(pairs),flush=True)
    data=run_kernel(binary,pairs,np.r_[400.,e],z)
    def rate(amp,box2):
        return (abs(amp)**2+abs(box2)**2) @ v
    tri=3*MH**2/(np.r_[400.,e]**2-MH**2)[:,None]
    sm=data[:,:,0,:]
    ref=rate(sm[:,:,0]*tri+sm[:,:,1],sm[:,:,2])
    def totals(r):
        return [r[0]/ref[0]]+[np.dot(r[1:],k)/np.dot(ref[1:],k) for k in weights]
    weights=[w*grid.weights(e,scale) for scale in (.5,.25,1.)]
    region=np.searchsorted(EDGES,e)-1
    def bins(r):
        return np.bincount(region,weights=r[1:]*weights[0])
    sm_bin=bins(ref)
    print("gg SM-weight fractions",sm_bin/sum(sm_bin))
    print("name | Fh/SM | soft h,hh | rate at 400 | 13 TeV m/2, m/4, m | bins")
    # Optional event integration tables, normalized to the total LO SM top rate.
    # The 400 GeV diagnostic point is separate from the quadrature.
    tables = {"mhh":e,"abs_cos_theta":z}
    unit = np.outer(weights[0],v)/sm_bin.sum()
    tables["top"] = unit*(abs(sm[1:,:,0]*tri[1:]+sm[1:,:,1])**2+abs(sm[1:,:,2])**2)
    assert abs(tables["top"].sum()-1)<1e-10
    results={}
    for name,row in points.items():
        tr=sum(a*susy(abs(mi)) for (mi,mj),(a,b) in row.items())/fermion(MT)
        if name!="one factor at zero":
            assert abs(tr-1)<1e-8, (name,tr)
        soft=1.5*sum(a for a,b in row.values()),-1.5*sum(b/(i*j) for (i,j),(a,b) in row.items())
        co=np.array([row.get(pair,(0.,0.)) for pair in pairs])
        f,g,h=[data[:,:,1:,i] @ co[:,int(i!=0)] for i in range(3)]
        r=rate(tri*f+g,h)
        ratios=totals(r)
        print(f"{name:21} {tr:.6f}",*(f"{x:.5f}" for x in (*soft,*ratios)),np.round(bins(r)/sm_bin,4))
        # A diagnostic for varying the cubic coupling. No re-fit of the new matter.
        fixed = weights[0]
        a = np.dot(rate(tri*f,0)[1:],fixed)
        b = np.dot((2*((tri*f)*g.conj()).real @ v)[1:],fixed)
        c = np.dot(rate(g,h)[1:],fixed)
        reduction = -.5*b/a
        print("  cubic minimizer, min/SM, fraction of rate below 400",
              *(round(x,5) for x in (reduction,(c-b*b/(4*a))/sum(sm_bin),sum(bins(r)[:2])/sum(bins(r)))))
        results[name]=ratios
        tables[name] = unit*(abs(tri[1:]*f[1:]+g[1:])**2+abs(h[1:])**2)
        assert abs(tables[name].sum()-ratios[1])<1e-9
    if templates is not None:
        np.savez_compressed(templates, **tables)
    return results


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary",type=Path)
    parser.add_argument("grid",type=Path)
    parser.add_argument("--ne",type=int,default=10)
    parser.add_argument("--nz",type=int,default=8)
    parser.add_argument("--scan",action="store_true",help="replace benchmark list by 13 one-factor masses")
    parser.add_argument("--templates",type=Path,help="optional .npz of weighted (mass,angle) templates")
    args=parser.parse_args()
    rates(args.binary,Grid(args.grid),args.ne,args.nz,args.scan,args.templates)
