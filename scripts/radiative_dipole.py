"""Invert the three-copy neutral-fermion mass loop. Python 3 and mpmath.

Run without arguments for the synthetic reconstruction in RADIATIVE-DIPOLE.md.
All inputs are masses in GeV at a common matching point. The inversion uses
exact model equalities, not a statistical fit to uncertain measurements.
"""
from argparse import ArgumentParser

from mpmath import mp

mp.dps = 65
r = mp.mpf
sqrt = mp.sqrt
ME, MU, TAU = map(r, (".00051099895069", ".1056583755", "1.77693"))


def close(a, b, tol="1e-32"):
    if not mp.almosteq(a, b, rel_eps=r(tol), abs_eps=r(tol)*max(abs(a), abs(b))):
        raise AssertionError((a, b))


def display(label, *values):
    print(label, *(mp.nstr(value, 14) for value in values))


def bisect(func, lo, hi):
    if func(lo) > 0 or func(hi) < 0:
        raise ValueError("unbracketed inversion")
    for _ in range(165):
        mid = (lo+hi)/2
        if func(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def pair(S, y):
    disc = S*S-4*y
    if disc < 0 and abs(disc) <= r('1e-44')*S*S:
        disc = r(0)  # Rounding at an allowed equal-diagonal endpoint.
    if disc < 0:
        raise ValueError("determinant exceeds the fixed-trace maximum")
    high = (S+sqrt(disc))/2
    return y/high, high


def f(x):
    return -1 if x == 1 else x*mp.log(x)/(1-x)


def g(x):
    return r(1)/3 if x == 1 else (1-x*x+2*x*mp.log(x))/(1-x)**3


def kernel(q, S, y):
    a, b = pair(S, y)
    if q == 0:
        return mp.log(b/a)/(b-a)
    return (f(a/q)-f(b/q))/(b-a)


def leading(q, S, y, mass):
    a, b = pair(S, y)
    return mass**2/q*(g(a/q)-g(b/q))/(f(a/q)-f(b/q))


def integrals(q, S, y):
    # Independently integrate in the dimensionless Feynman parameter.
    a, b = pair(S, y)
    def w(t):
        return (1-t)/((1-t+a*t/q)*(1-t+b*t/q))
    z = mp.quad(w, [0, 1])
    j = mp.quad(lambda t: w(t)*t*t, [0, 1])
    return z/q, 2*j/z


def reconstruct(S, ys, masses, neutral_lightest=True, verbose=False):
    """Use ordered determinants and (tau, mu, electron) masses to infer q, p, C."""
    lo, mid, hi = ys
    mt, mm, me = masses
    if not (S > 0 and 0 < lo < mid < hi < S**2/4 and 0 < me < mm < mt):
        raise ValueError("inconsistent scalar or lepton ordering")
    lam = (hi-mid)/(hi-lo)
    needed = (mm**2-me**2)/(mt**2-me**2)
    if lam <= needed:
        raise ValueError("violates the mass-squared chord")
    def endpoint(q):
        return (mt/kernel(q,S,lo))**2, (me/kernel(q,S,hi))**2
    def prediction(q):
        u, v = endpoint(q)
        return kernel(q,S,mid)*sqrt(lam*u+(1-lam)*v)
    def allowed(q):
        u, v = endpoint(q)
        return u/v - (S*S/4-lo)/(S*S/4-hi)

    qmax = pair(S,lo)[0] if neutral_lightest else mp.inf
    if neutral_lightest:
        if allowed(qmax) <= 0:
            raise ValueError("no compatible neutral-lightest interval")
        upper = prediction(qmax)
    else:
        if (mt/me)**2 <= (S*S/4-lo)/(S*S/4-hi):
            raise ValueError("no finite common diagonal masses")
        upper = sqrt(lam*mt**2+(1-lam)*me**2)
    if mm >= upper:
        raise ValueError("muon above attainable interval")
    right = qmax
    if mp.isinf(right):
        right = S
        while allowed(right)<0 or prediction(right)<mm:
            right *= 2
    qmin = bisect(allowed, r(0), right) if allowed(0)<0 else r(0)
    lower = prediction(qmin)
    if mm < lower or (qmin == 0 and mm == lower):
        raise ValueError("muon below attainable interval")
    q = qmin if mm==lower else bisect(lambda u: prediction(u)-mm, qmin, right)
    u, v = endpoint(q)
    C = sqrt((u-v)/(hi-lo))
    p = hi+v/C**2
    if verbose:
        display("chord fraction, strict lower bound", lam, needed)
        display("allowed neutral mass endpoints [GeV]",sqrt(qmin),sqrt(qmax))
        display("allowed muon endpoints [GeV]",lower,upper)
        display("inferred M, diagonal masses [GeV]",sqrt(q),*map(sqrt,pair(S,p)))
        display("absolute Yukawa product",16*mp.pi**2*C/sqrt(q))
    return q,p,C


def demo():
    # Generate independent input using quadrature. Leave the dipoles and
    # zero-momentum Higgs derivatives out of the inverse problem.
    M = r(1000)
    q, S, p = M**2, 5*M**2, 6*M**4
    dt = r("1.2")*q
    masses = (TAU,MU,ME)
    def mass_factor(d):
        return d * integrals(q,S,p-d*d)[0]
    C = TAU/mass_factor(dt)
    ds = [dt]
    for m in masses[1:]:
        # A closed form proposes the mixing. Quadrature verifies the inputs.
        d = bisect(lambda x:C*x*kernel(q,S,p-x*x)-m, r(0), dt)
        close(C*mass_factor(d),m)
        ds.append(d)
    ys = [p-d*d for d in ds]
    for y in ys:
        display("scalar pair [GeV]",*map(sqrt,pair(S,y)))
    for require_lightest in (False,True):
        Q,P,H = reconstruct(S,ys,masses,require_lightest,verbose=require_lightest)
        for actual, expected in zip((Q,P,H),(q,p,C)):
            close(actual,expected)
    for m,y,d in zip(masses,ys,ds):
        k,R = integrals(q,S,y)
        close(kernel(Q,S,y),k)
        pred = leading(Q,S,y,m)
        close(pred,m*m*R/q)
        close(pred,m*m*Q*mp.diff(lambda z:kernel(z,S,y),Q,2)/k)
        kap = 1-2*(P-y)*mp.diff(lambda z:kernel(Q,S,z),y)/k
        close(kap,d*mp.diff(lambda z:z*kernel(q,S,p-z*z),d)/mass_factor(d))
        display("R, leading delta a, kappa",R,pred,kap)
    # The upper endpoint holds the two outer families fixed.
    y0,y1,y2 = ys
    z = pair(S,y0)[0]
    lam=(y2-y1)/(y2-y0)
    cap=kernel(z,S,y1)*sqrt(lam*(TAU/kernel(z,S,y0))**2+
                             (1-lam)*(ME/kernel(z,S,y2))**2)
    bad = (TAU,cap*r('1.00001'),ME)
    try:
        reconstruct(S,ys,bad)
    except ValueError as exc:
        assert str(exc)=="muon above attainable interval"
        display("rejected muon with neutral lightest [GeV]",bad[1])
    else:
        raise AssertionError("an incompatible spectrum passed")
    Q,P,H = reconstruct(S,ys,bad,neutral_lightest=False)
    assert Q>z
    display("neutral mass after relaxing hierarchy [GeV]",sqrt(Q))
    # Check closed-form coincidences of the loop functions at x=1.
    for a,b in [(r(1),r(2)),(r('.8'),r(1)),(r('.5'),r(5))]:
        k,R = integrals(r(1),a+b,a*b)
        close(kernel(r(1),a+b,a*b),k)
        close(leading(r(1),a+b,a*b,r(1)),R)
    print("All checks passed")


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--scalars",type=r,nargs=6,
                        help="three charged mass pairs in tau, muon, electron order")
    parser.add_argument("--leptons",type=r,nargs=3,default=(TAU,MU,ME),
                        help="tau, muon, electron masses")
    parser.add_argument("--allow-lighter-charged",action="store_true")
    args = parser.parse_args()
    if args.scalars is None:
        demo()
    else:
        pairs = list(zip(args.scalars[::2],args.scalars[1::2]))
        traces=[a*a+b*b for a,b in pairs]
        if (not all(x>0 and mp.isfinite(x) for x in args.scalars+list(args.leptons))
                or max(traces)-min(traces)>r("1e-20")*max(traces)):
            parser.error("positive finite masses and equal traces to 1e-20 relative required")
        S=traces[0]
        ys=[(a*b)**2 for a,b in pairs]
        q,p,C=reconstruct(S,ys,args.leptons,not args.allow_lighter_charged,True)
        display("leading dipoles (tau, muon, electron)",
                *(leading(q,S,y,m) for y,m in zip(ys,args.leptons)))
