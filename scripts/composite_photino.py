#!/usr/bin/env python3
"""Photino exchange with the measured charged mesons. All energies in GeV."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
from itertools import permutations, combinations
from math import exp, log, log1p, pi, sinh, sqrt
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

# Source: arivero/physres2 at c912868242428a54e6343d9aaf822bed1741305b
# results/cancellations/charged.tsv, PDG mass_width_2026.txt. Use --compare
# with the other checkout to verify the two copies without network access.
DATA = Path(__file__).parent / "data/charged.tsv"
SHA = "3b37af7eb3f4330d8eae68afc2fc6ca54b64fe95d4e8bc6fe0cd9718d38246b6"
ALPHA = 1/137.035999177
SCH = ALPHA/(2*pi)
assert sha256(DATA.read_bytes()).hexdigest() == SHA
with DATA.open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
name = [r["name"] for r in rows]
assert name == ["e","mu","tau","pi","K","D","Ds","B","Bc"]
masses = [float(r["mass"]) for r in rows]
widths = {r["name"]: float(r["width"]) for r in rows}
e, mu, tau, *poles = masses
S = poles[-1]
# From p_min for (pi,K,D,Ds) in the companion, recomputed from the same data.
x = np.square(poles[:4])
d = np.square([mu,tau])
a,b = d+x.mean()-d.mean()
y,h = 2*b-x[3], 2*(b-a)
PMIN = (y-x[1])*(x[2]-y)/(h*(h+x[1]+x[2]-2*y))


def integrate(f):
    return quad(f, 0., 1., epsabs=1e-24, epsrel=3e-11, limit=200)[0]


def kernels(m, s, M):
    """External and internal flips in the exact on-shell Pauli integral."""
    assert m > 0 and M >= 0 and m <= s
    def D(z):
        return z*(s*s-(1-z)*m*m)+(1-z)*M*M
    A = m*m*integrate(lambda z: z*z*(1-z)/D(z))
    B = m*M*integrate(lambda z: z*(1-z)/D(z)) if M else 0.
    return A,B


def limits(m, M, scalars=poles):
    """Sharp signed range of -Delta a / a_S at fixed M for one flavour."""
    pairs = [kernels(m,s,M) for s in scalars]
    case = [(pairs[i][0]+pairs[i][1]+pairs[j][0]-pairs[j][1], i, j)
            for i,j in permutations(range(len(pairs)),2)]
    return min(case), max(case)


def all_M(m):
    def bound(s):
        delta = s*s-m*m
        return m*m/(6*delta)+pi*m/(16*sqrt(delta))
    return sum(map(bound,poles[:2]))


def above_T(m, T):
    return 2*m*m/(3*T*T)+m/(2*T)


def gauge_budget(mode, lepton, T, fraction=1.):
    """Upper bound on the cumulative neutral weight using only total width."""
    s = masses[name.index(mode)]
    assert 0 <= T < s-lepton
    low = ALPHA*(s*s-(lepton+T)**2)**2/(2*s**3)
    return widths[mode]/(fraction*low)


def width(s, m, M, wp, wn):
    if s <= m+M:
        return 0.
    plus = s*s-(m+M)**2
    minus = s*s-(m-M)**2
    return ALPHA*sqrt(plus*minus)*(plus*wp+minus*wn)/(2*s**3)


def min_rms(m, tolerance, pair):
    def func(M):
        return SCH*sum(kernels(m,s,M)[0] for s in pair)-tolerance
    return brentq(func,0.,100.) if func(0.)>0 else 0.


def form(t):
    """Return exp(t) log(exp(t))/(exp(t)-1) near either hierarchy."""
    if abs(t)<1.e-5:
        return 1+t/2+t*t/12
    if t<0:
        return t*exp(t)/(exp(t)-1)
    return t/(1-exp(-t))


def massf(s,M):
    """Integral of log D(0) relative to a massless scalar."""
    return form(2*log(s/M))


def radmax(pair,M):
    r,t = pair
    return SCH/2*M*(massf(t,M)-massf(r,M))


def radiative_pair(pair, M):
    """Required sin(2 theta), induced positive and total electron anomaly.
    Zero-momentum mass normalization, full on-shell dipole integral.
    """
    r,t = pair
    al,bl = kernels(e,r,M)
    ah,bh = kernels(e,t,M)
    sin2 = e/radmax(pair,M)
    internal = SCH*sin2*(bl-bh)
    return sin2, internal, internal-SCH*(al+ah)


def moment(M):
    def base(z):
        return (1-z)/((1-z)+z*(S/M)**2)**2
    return integrate(lambda z:z*z*base(z))/integrate(base)


def e_bounds():
    top = S*exp(brentq(lambda z:S*SCH*z/(2*sinh(z))-e,1e-6,40))
    intervals = [(4.49,100.), (100.,300.), (300.,364.)]
    eps = (e/poles[0])**2
    return top, [(l,r,moment(l),2*e*e*((1-eps)*moment(l)-SCH/3)/(r*r))
                 for l,r in intervals]


def pair_scan():
    # Exploratory enumeration. The envelope proof does not depend on it.
    for i,j in combinations(range(len(poles)),2):
        pair = (poles[i],poles[j])
        mx = minimize_scalar(lambda M:-radmax(pair,M),bounds=(1e-4,2*S),method="bounded")
        # In a closed pair the heavy row has total electron weight 1.
        Mstart = pair[-1]-e
        best = max(Mstart, mx.x)
        row = [name[3+i],name[3+j],1000*(-mx.fun),mx.x]
        if radmax(pair,best)>=e:
            end = brentq(lambda M:radmax(pair,M)-e,best,1000.)
            row += [end,radiative_pair(pair,end)[2]]
        yield row


def blind(s1, s2, m, M):
    """sin(2 theta) cos(phi) giving a vanishing extra dipole in one pair."""
    a1,b1 = kernels(m,s1,M)
    a2,b2 = kernels(m,s2,M)
    z = -(a1+a2)/(b1-b2)
    return z,z*SCH*M*(massf(s1,M)-massf(s2,M))/2


def report():
    print("lifetime tests")
    for mode,m,f,grid in [("Bc",tau,1.,[0.,1.,4.,4.49]),
                          ("Ds",mu,PMIN,[0.,1.,1.8,1.86]),
                          ("K",mu,1.,[0.,0.3,0.38])]:
        for T in grid:
            cond = gauge_budget(mode,m,T,f)
            print(mode, "at", T, "w <=",cond, "rms >=",T*sqrt(max(0.,1-cond)))
    print("rho_min at T=4, sigma=.3", (sqrt(1-(.3/4)**2)-
          sqrt(gauge_budget("Bc",tau,4)))/(.3/4))
    print("max mass, required s_max in MeV")
    print(SCH*S*500,[2000*m/SCH for m in [e,mu,tau]])
    print("pair scan (pole names, peak MeV, M peak, possible upper M after closure, dipole there)")
    for r in pair_scan():
        print(*r)
    print("electron M ceiling and moment bounds",e_bounds())
    print("pauli")
    for m in [e,mu]:
        print("m",m,"uniform and above T",all_M(m),above_T(m,4.49))
        for M in [0.,.1,.3,.5,1.,4.49,10.]:
            print(M,*limits(m,M))
        for pair in [poles[-2:],poles[:2]]:
            limits_a = (1e-8,2e-9) if m == mu else (2e-12,)
            print("Dirac minimum scale for",pair,"at",limits_a,
                  *(min_rms(m,tol,pair) for tol in limits_a))
    print("blind spots for mu with pi,K (M, angle factor, mass in MeV)")
    for M in [.389,.5,1.,2.,4.5,10.]:
        u,v = blind(*poles[:2],mu,M)
        print(M,u,v*1000)


HBARC = 1.973269804e-14   # GeV cm


def terms(m,pair,M):
    (a1,b1),(a2,b2) = [kernels(m,s,M) for s in pair]
    return SCH*(a1+a2), SCH*(b1-b2)


def edm_interval(l,r):
    # For equal diagonals and |Delta a| <= 2e-9, the remaining imaginary part
    # follows from the unit circle. A(M) and Bdiff(M)/M decrease.
    au = terms(mu,poles[:2],l)[0]+2e-9
    bl = l/r*terms(mu,poles[:2],r)[1]
    assert bl>au
    return HBARC*sqrt(bl**2-au**2)/(2*mu)


def fi_log(pair):
    x,y = np.square(pair)
    return (y*log(y)-x*log(x))/(y-x)


def separated(M):
    p,q = poles[:2],poles[2:4]
    ext,flip = terms(mu,p,M)
    z = -ext/flip
    eps = 2.e-9/flip
    gap = p[1]**2-p[0]**2
    delta = gap*sqrt(1-z*z)
    off = gap*abs(z)/2
    zt = sqrt(1-(delta/(q[1]**2-q[0]**2))**2)
    a0,b0 = terms(tau,q,M)
    tad = sqrt(4*pi*ALPHA)*delta*(fi_log(q)-fi_log(p))/(16*pi**2)
    return z,eps,delta,off,zt,-a0-zt*b0,-a0+zt*b0,tad


def split_report():
    for l,r in [(.38,.5),(.5,.7),(.7,1.)]:
        print("mu EDM lower limit",l,r,edm_interval(l,r))
    for M in [.389,.5,1.]:
        print("FI branch",M,*separated(M))
    print("equal diagonal root above 1",
          brentq(lambda M:blind(*poles[:2],mu,M)[0]+1,1.,30.))
    # Ky Fan maxima at fixed M with opposite endpoint pairings
    for M in [1.,4.5,6.3,10.]:
        diffs = np.array([radmax((l,r),M) for l,r in zip(poles[:3],poles[::-1])])
        print("Ky Fan, MeV",M,1000*np.cumsum(diffs))
    # Folding row for the electron and all six saturated.
    M=6.30
    print("B,Bc, M=6.3, sin2/intern/total",radiative_pair(poles[-2:],M))
    print("B,Bc at 6.3, external and internal",terms(e,poles[-2:],M))


def checks():
    # Normalization at exact SUSY. For arbitrary Haar mixing check separately
    # with chiral columns and with a rotation to scalar/pseudoscalar vertices.
    for m in (mu,e):
        assert np.isclose(2*kernels(m,m,0.)[0],1.,rtol=1.e-13)
    rng = np.random.default_rng(20261212)
    for M in [.0,.1,.5,1.,4.49,10.]:
        c = np.array([kernels(mu,s,M) for s in poles])
        mn,mx = limits(mu,M)
        for _ in range(25):
            U,_ = np.linalg.qr(rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)))
            u,v = U[:,1],U[:,4]
            pp,nn = abs(u+v)**2/2,abs(u-v)**2/2
            val = (pp+nn)@c[:,0]+(pp-nn)@c[:,1]
            alt = (abs(u)**2+abs(v)**2)@c[:,0]+2*(u.conj()*v).real@c[:,1]
            assert np.isclose(alt,val,atol=1e-14,rtol=1e-13)
            assert mn[0]<=val<=mx[0] and abs(val)<=all_M(mu)
            if M>0:
                assert abs(val)<=above_T(mu,M)
                F = np.array([massf(s,M) for s in poles])
                rad = SCH*M*(U[:,:3].conj().T @ (F[:,None]*U[:,3:]))
                sv = np.linalg.svd(rad,compute_uv=False)
                cap = SCH*M*(F[::-1][:3]-F[:3])/2
                assert (sv.cumsum()<=cap.cumsum()+1e-14).all()
                assert sv[0]<SCH*S/2
    # Triangular, radial and logarithmic representations of the same loops.
    for M in (0.5,6.3,20.):
        for r,t in ((poles[0],S),tuple(poles[-2:])):
            q=M*M
            I = (massf(t,M)-massf(r,M))/(t*t-r*r)
            integral = lambda s:s/((s+q)*(s+r*r)*(s+t*t))
            I2 = quad(integral,0.,np.inf,epsabs=1.e-16,epsrel=1.e-10)[0]
            I3 = integrate(lambda z: log1p(z*(t*t-r*r)/(z*r*r+(1-z)*q)))/(t*t-r*r)
            J = integrate(lambda z: z*z*(1-z)/((z*r*r+(1-z)*q)*(z*t*t+(1-z)*q)))
            J2 = quad(lambda s: integral(s)*q/(s+q)**2,0.,np.inf,
                      epsabs=1.e-18,epsrel=1.e-10)[0]
            assert np.allclose([I,I2],[I3,I3],rtol=2.e-9,atol=1.e-16)
            assert np.isclose(J,J2,rtol=2.e-9,atol=1.e-16)
            assert q*J/I>=moment(M)-1e-12
            assert np.isclose(massf(t,M)*M,t*log(t/M)/sinh(log(t/M)),rtol=1e-12)
    assert np.isclose(PMIN,0.04774267575584)
    assert np.isclose(gauge_budget("Bc",tau,1.),8.7209772720911e-11,rtol=1e-10,atol=1e-22)
    assert width(S,tau,1.,1.,0.)>=widths["Bc"]/gauge_budget("Bc",tau,1.)
    assert all(r[-1]>3.06e-12 for r in e_bounds()[1]) and e_bounds()[0]<364.
    # A finite tadpole from the two rows, independently from an infinite shell.
    M = .5
    z,eps,delta,off,zt,lo,hi,tad = separated(M)
    p,q = poles[:2],poles[2:4]
    for pair,delta_j in [(p,delta),(q,-delta)]:
        X,Y = np.square(pair)
        D = sqrt((Y-X)**2-delta_j**2)/2
        H = np.array([[(X+Y+delta_j)/2,D],[D,(X+Y-delta_j)/2]])
        w,U = np.linalg.eigh(H)
        assert np.allclose(w,np.square(pair))
        if pair==p:
            assert np.isclose(off,D)
            assert np.isclose(z,2*U[0,0]*U[1,0])
    def kernel(s):
        return s*(1/((s+p[0]**2)*(s+p[1]**2))-1/((s+q[0]**2)*(s+q[1]**2)))
    direct = quad(kernel,0.,np.inf,epsabs=1e-12)[0]
    assert np.isclose(tad,sqrt(4*pi*ALPHA)*delta*direct/(16*pi*pi),rtol=1e-10)
    assert hi<0 and lo<hi
    assert all(edm_interval(l,r)>8e-19 for l,r in [(.38,.5),(.5,.7),(.7,1.)])
    print("PASS")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--compare", type=Path, help="path to PhysRes2 charged.tsv")
    args = parser.parse_args()
    if args.compare:
        assert DATA.read_bytes()==args.compare.read_bytes()
    report()
    split_report()
    if args.check:
        checks()
