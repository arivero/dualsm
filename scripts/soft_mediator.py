"""Light scalar pole tests in the symmetric two-insertion mediator.

Python 3 with mpmath. All masses in MeV. The input fermion triple is
held fixed, without a running-to-pole conversion. Run with --help.
"""
import argparse
from mpmath import mp

mp.dps = 60
r = mp.mpf
sqrt = mp.sqrt


def koide(masses, inverse=False):
    a = [1/m if inverse else m for m in masses]
    return sum(a)/sum(map(sqrt, a))**2


def report(label, values):
    print(label, *(mp.nstr(value, 12) for value in values))


def family(m, M, eps, F):
    H = M + m
    x = sqrt(m*H)
    block = mp.matrix([[0, x], [x, M]])
    P = mp.diag([0, 1])
    wd = m/(M+2*m)
    gap = H**2 - m**2

    def eigen(b):
        return mp.eigsy(block**2+b, eigvals_only=True)

    def close(a, b):
        if not mp.almosteq(a, b, rel_eps=r('1e-32'), abs_eps=r('1e-34')):
            raise AssertionError((a,b))

    soft = []
    for sign in (-1,1):
        scaled = eigen(sign*eps*block**2)
        close(scaled[0], (1+sign*eps)*m*m)
        close(scaled[1], (1+sign*eps)*H*H)
        shifted = eigen(sign*F*P)
        if shifted[0] <= 0:
            raise ValueError("the mediator-only source reaches a nonpositive eigenvalue")
        d = shifted[0]-m*m
        # Both scalar poles must reconstruct the same source.
        close(sign*d*(gap-d)/(m*M-d), F)
        close(shifted[0]*shifted[1], x*x*(x*x+sign*F))
        soft.append(shifted[0])
    close(mp.det(block**2-x*x*P), 0)
    # Check the slope and the pole-trace loss independently by finite shifts.
    step = x*x*r('1e-10')
    a, b = [eigen(s*step*P)[0] for s in (-1,1)]
    if not mp.almosteq((b-a)/(2*step), wd, rel_eps=r('1e-16')):
        raise AssertionError("incorrect projector slope")
    loss = (m*m-(a+b)/2)*gap/((b-a)/2)**2
    if not mp.almosteq(loss, H/m, rel_eps=r('1e-16')):
        raise AssertionError("incorrect leakage coefficient")
    return [sqrt(soft[0]), sqrt(soft[1]), wd/m**2, H/m,
            (soft[1]-soft[0])/sum(soft), m*m-sum(soft)/2]


def rigidity(masses, M):
    # The commutator conditions reduce the coefficient space to three
    # directions I, x^2 I and A. Compare the three light responses.
    rows = mp.matrix([[M*M, m*(M+m), -M*m] for m in masses])
    fit = mp.lu_solve(rows, mp.matrix([m*m for m in masses]))
    if mp.norm(fit-mp.matrix([0,1,1])) > r('1e-35'):
        raise AssertionError("common fractional branch reconstruction failed")


def run(masses, M, radius, source_fraction):
    if (not all(mp.isfinite(z) for z in [*masses,M,radius,source_fraction])
            or not 0<masses[0]<masses[1]<masses[2] or M<=0
            or not 0<radius<masses[2] or not 0<source_fraction<1):
        raise ValueError("require 0<m1<m2<m3, M>0, 0<radius<m3, 0<source fraction<1")
    rigidity(masses, M)
    eps = 1-(1-radius/masses[-1])**2
    F = source_fraction*masses[0]*(M+masses[0])
    report("light fermions", masses)
    report("aligned fractional split and maximum light shift",
           [eps,(1-sqrt(1-eps))*masses[-1]])
    for inverse in (False,True):
        k = koide(masses,inverse)
        for t in (1-eps,1+eps):
            assert mp.almosteq(koide([sqrt(t)*m for m in masses],inverse),k)
    rows = [family(m, M, eps, F) for m in masses]
    minus,plus,slopes,leakage,asymmetry,trace_loss = zip(*rows)
    assert slopes[0]>slopes[1]>slopes[2]>0 and min(trace_loss)>0
    report("mediator-only F and upper threshold [MeV^2]",[F,F/source_fraction])
    report("fractional slopes [MeV^-2]",slopes)
    report("dimensionless trace-loss coefficients",leakage)
    report("fractional asymmetries",asymmetry)
    report("squared mean losses [MeV^2]",trace_loss)
    report("maximum light shift [MeV]",[max(abs(v-m) for branch in [plus,minus]
                                            for m,v in zip(masses,branch))])
    for inverse in (False,True):
        report("inverse K (-,F,+)" if inverse else "direct K (-,F,+)",
               [koide(branch,inverse) for branch in (minus,masses,plus)])


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--masses", nargs=3, type=r, help="three increasing light masses")
    parser.add_argument("--mediator", type=r, default=r(10000), help="common mass M")
    parser.add_argument("--radius", type=r, default=r(100), help="absolute light mass budget")
    parser.add_argument("--source-fraction", type=r, default=r(".5"),
                        help="fraction of the first mediator-only instability")
    args = parser.parse_args()
    e, mu = r(".51099895069"),r("105.6583755")
    tau = (2*(sqrt(e)+sqrt(mu))+sqrt(3*(e+mu+4*sqrt(e*mu))))**2
    run(args.masses or [e,mu,tau],args.mediator,args.radius,args.source_fraction)
