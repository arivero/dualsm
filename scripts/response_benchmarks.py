"""Reproduce the 1 January 2027 comparisons. Run from any directory, Python 3."""
import csv
from fractions import Fraction as F
from math import asinh, cos, exp, log, pi, sqrt
from pathlib import Path


def bisector():
    path = Path(__file__).resolve().parents[1] / "papers/bisector/reference.tsv"
    with path.open() as f:
        y = sorted(int(r["Y"]) / 1e12 for r in csv.DictReader(f, delimiter="\t"))
    assert len(y) == 48
    lo, hi = 400, 470
    radius = min(abs(445.15 - v) for v in y)
    for r in (2.55, radius):
        end, length = lo, 0
        for v in y:
            a, b = max(lo, v - r), min(hi, v + r)
            length += max(0, b - max(end, a))
            end = max(end, b)
        print("central coverage", r, length / (hi - lo))
    worst = max(min(abs(x - v) for v in y)
                for x in [lo, hi] + [(a + b) / 2 for a, b in zip(y, y[1:]) if lo < (a + b) / 2 < hi])
    print("worst distance", worst)


def leptons(e, mu, tau):
    l, m, h = e**2, mu**2, tau**2
    invariant = (l*m + l*h + m*h) / ((l+m+h) * (l*m*h)**(1/3))
    lower, upper = 0, (sqrt(2)-1)/54
    for _ in range(80):
        p = (lower + upper) / 2
        if (1/1296 - p/9 + 8*p*p/3) / ((7/18 + 4*p)*p**(4/3)) > invariant:
            lower = p
        else:
            upper = p
    a = (l+m+h)*p**(4/3)/((l*m*h)**(1/3)*(7/18+4*p))
    bound = (2*(sqrt(e)+sqrt(tau))-sqrt(3*(e+4*sqrt(e*tau)+tau)))**2
    print("muon, ceiling, fractional deficit, p, a", mu, bound, 1-mu/bound, p, a)


def five_sites(ms, d5=1):
    # Section 8, D5/Q = d5. Keep the remaining net colour threshold zero.
    inv = [1/a - (b*log(ms/91.1876)+c*log(2e16/ms))/(2*pi)
           for a, b, c in zip((.01017*5/3, .03378, .1181), (4.1, -19/6, -7), (6.6, 1, -3))]
    u, v = 2*pi*(inv[0]-inv[2])/3, 2*pi*(inv[0]-inv[1])/2
    m, rho = exp((u+v)/6), (exp(2.5*(u-v))/d5)**(1/15)
    mx3 = m*rho**1.5
    gc = 2*mx3/(1+rho**4)
    p8 = 2*5**2.5*gc**4
    return inv[2]-(6*log(p8)+4*log(p8*mx3)-3*log(m))/(2*pi)


def required(cap):
    a = 119/(4*pi)
    z = (1+9*(3/8)*18/(5*pi*a))/(2*pi*a)
    if cap is not None:
        b = (1+11.5*cap)/(2*pi)
        a += 6/(pi*pi*b)*((1+4*z/b)*log(1+b/(4*z))-1)
    total = 16+a
    return total, total + 5/(2*pi)*log((total/5)**5/(4**4*a))


def thresholds():
    for ms in (3000, 3320, 4340, 5770, 7000):
        print("site benchmark", ms, five_sites(ms))
    print("D5/Q=.3", five_sites(3000, .3))
    for cap in (None, 1, .2):
        naive, bound = required(cap)
        lo, hi = 3000, 10000
        for _ in range(60):
            mid = (lo+hi)/2
            if five_sites(mid) > bound:
                hi = mid
            else:
                lo = mid
        print("Yukawa cap, sum, required equal-site budget, GeV", cap, naive, bound, hi)


def force():
    # Myers et al. (9). The stat. and theory shifts have opposite signs in alpha and beta.
    a, b = 11.55, 3.65
    d = 23*(a*a+b*b)-14*a*b
    rel = sqrt((60*(a-b))**2*(1.25**2+.80**2)+(32*(a+b)*.20)**2)/d
    cp = d*(1e-4/.1973269804**3)**2/(4*pi)
    mass = .93956542194
    cut = (mass**2/(8*pi**3*cp))**(1/8)
    print("CP GeV^-6, relative error, crossover in GeV", cp, rel, cut)
    print("ratios", [(e, (cut/e)**8) for e in (.74, mass, 1, 193)])


def muon():
    # Subtracted spacelike polarization. Analytically integrate the fermion loop parameter.
    alpha, m = 1/137.035999, .1056583755
    def vp(z):
        if z < .01:
            return z*(1/15-z*(1/140-z*(1/945-z/5544)))
        r = sqrt(1+4/z)
        return -5/9 + 4/(3*z) + 2/3*(1-2/z)*r*asinh(sqrt(z)/2)
    def shift(mass, n):
        def integrand(y):
            return 2*y**3*vp((m*(1-y*y)/(mass*y))**2)
        return (alpha/pi)**2*sum(integrand((j+.5)/n) for j in range(n))/n
    for mass in (sqrt(m*m+.493677**2-.13957039**2), 1.77693):
        result = shift(mass, 32768)
        assert abs(shift(mass, 16384)-result) < 2e-7*result
        print("Dirac mass GeV, delta a_mu", mass, result)
    lo, hi = .4, 3.
    for _ in range(45):
        mid = (lo+hi)/2
        if shift(mid, 8192) > (.385+2*sqrt(.620**2+.145**2))*1e-9:
            lo = mid
        else:
            hi = mid
    print("two sigma upper allowance, mass GeV", hi, "minimum extra splitting GeV^2",
          hi**2-m**2-.493677**2+.13957039**2)


def anomaly():
    # One row per chiral representation: multiplicity, signed dimension, hypercharge.
    def trace(rows):
        out = [0]*5
        for n, r, y in rows:
            dim, sign = abs(r), 1 if r > 0 else -1
            index, cubic = {1:(0,0), 3:(F(1,2),1), 6:(F(5,2),7)}[dim]
            values = [sign*cubic, index*y, dim*y, dim*y**3, index]
            out = [a+n*b for a,b in zip(out,values)]
        return out
    q = [(6,3,F(1,6)), (6,1,F(-1,2))]
    electric = [(18,-3,F(-1,6)), (18,1,F(1,2))]
    m = [(6,3,F(-1,3)), (3,-6,F(-1,3)), (9,-3,F(1,3)), (3,1,1)]
    rhs = [(3,-3,F(-2,3)), (3,-3,F(1,3)), (3,1,1)]
    spec = [(3,6,F(1,3)), (3,3,F(-1,3)), (3,1,-1)]
    assert trace(m) == [-24, -2, 0, F(8,3), 15]
    for matter, b in ((electric,-12), (q+m,-21), (q+[(6,3,F(-1,3)), (6,-3,F(1,3))],-3)):
        content = matter+rhs+(spec if b != -3 else [])
        assert trace(content) == [0,0,0,0,9-b]
    print("colour beta coefficients", -12, -21, -3)


def charm():
    for x, y, z, delta in ((.22517,.04189,.003763,1.154), (.2251,.04193,.00370,1.139)):
        a,b,c = (sqrt(1-t*t) for t in (x,y,z))
        cd = (x*b)**2+(a*y*z)**2+2*x*b*a*y*z*cos(delta)
        cb, us, ub = (y*c)**2, (x*c)**2, z*z
        cs, td = 1-cd-cb, 1-cd-(a*c)**2
        q = ub+cb
        leak = (sqrt(cd*(1-q))-sqrt(q*(1-cd)))**2
        edges = [((sqrt(us*cs*cd)+i*sqrt((1-us-cs)*cb))/(cd+cb))**2 for i in (-1,1)]
        print("charm slopes, leakage floor, up bounds", cb, cd, leak, edges)
        if x == .22517:
            assert .03380 < leak < .03381 and edges[0] > .82536
        else:
            r = .6253/169.85
            print("tan, symmetric value, crossed ratio, primary mass",
                  sqrt(td/cd), sqrt(r), (td+cd*r*r)/(r*(cd+td)),
                  sqrt((2.863**2*us+.05375**2*ub)/(td+cd)))
    print("charm partner GeV", sqrt(1.77693**2+1.96835**2-1.86966**2))

def pion_cut():
    # SND, arXiv:2004.00263 Table 1, Born pion cross section in nb.
    points = ((.5251,210.4), (.544,232.5), (.5652,244.3), (.585,265),
              (.6048,344.7), (.6248,386.1), (.6446,464.2), (.6645,561.3))
    alpha, f, mu = 1/137.035999, .092, .1056583755
    def test(e, sigma):
        s = e**2
        r = 3*s*sigma/(4*pi*alpha**2*389379.36)
        rm = sqrt(1-4*mu**2/s)*(1+2*mu**2/s)
        z = s/(8*pi*alpha*f*f)
        return s, alpha*r*z/3, (1+1.5/(alpha*sqrt(r*rm)))/z
    data = [test(*row) for row in points]
    for (e,_),(_,im,cap) in zip(points,data):
        print("energy GeV, unit contact cut, unitarity cap",e,im,cap)
    # Once-subtracted principal value on the data interval alone.
    for e, observed in ((.605,1.015),(.625,1.022),(.645,1.011)):
        s = e**2
        re = 0
        for (l,x,_),(h,y,_) in zip(data,data[1:]):
            a = (y-x)/(h-l)
            b = x-a*l
            if l < s < h:
                im = a*s+b
            re += ((a*s+b)*log(abs((h-s)/(l-s)))-b*log(h/l))/pi
        print("unit contact",e,"window real",re,"imaginary",im,
              "permitted abs(real) without other cuts",sqrt(observed-im*im) if observed>=im*im else "none")
    assert test(.6048,328.8-3*(8.7+3))[2] < .80

if __name__ == "__main__":
    pion_cut()
    anomaly()
    charm()
    bisector()
    leptons(2.1128, 445.15, 7889)
    leptons(.51099895069, 105.6583755, 1776.93)
    thresholds()
    force()
    muon()
