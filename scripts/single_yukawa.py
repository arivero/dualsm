#!/usr/bin/env python3
"""Finite single-Higgs amplitudes with one chiral pair. Astra 6.3, December 2026.
The Higgs-dependent part B is defined by M(h) = C + (1+h/v)B. Units GeV.
"""
from argparse import ArgumentParser
from math import sqrt, pi
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from top_composite_response import VEV, MH, MT, fermion, scalar, susy

SM = fermion(MT)
CAP = VEV*sqrt(pi)  # illustrative ||Y|| <= sqrt(4 pi) with each neutral VEV v/2


def spectrum(c, b):
    left, masses, right = np.linalg.svd(c+b, full_matrices=False)
    k = np.real(np.diag(left.conj().T@b@right.conj().T))/masses
    return masses[::-1], k[::-1]


def response(m, k, shift=0.):
    return sum(s*(fermion(v) + 2*v**2/(v**2+shift**2)*scalar(np.hypot(v, shift)))
               for v, s in zip(m, k, strict=True))


def resolvent(c, b, z):
    """Tr log derivative at u = (1+h/v)^2 = 1, no singular vectors needed."""
    m = c+b
    h = m.conj().T@m-z*np.eye(len(c))
    return np.trace(np.linalg.solve(h, (m.conj().T@b+b.conj().T@m)*.5)).real


def triangle(c, b, shift=0., n=16):
    """Independent triangle integral of the matrix expression."""
    nodes, w = leggauss(n)
    nodes, w = (1+nodes)/2, w/2
    total = 0.
    for u, wu in zip(nodes, w, strict=True):
        for v, wv in zip(nodes, w, strict=True):
            xy = u*v*(1-u)
            z = MH**2*xy
            f = resolvent(c, b, z)
            g = resolvent(c, b, z-shift**2) if shift else f
            total += 4*(1-u)*wu*wv*((1-4*xy)*f+4*xy*g)
    return total


def limits(shift=0.):
    return ((4/3 + 2/(3*(1+(shift/MT)**2)))/SM, susy(MT)/SM)


def matrices(M, mu, t, rev=0., direct=0.):
    c = np.array([[0., 0., mu], [0., 0., M], [mu, M, 0.]])
    return c, np.diag([direct, t, rev])


def one_path(M=1000., mu=1000., rev=0.):
    t = MT + MT*M**2/(mu**2+MT*(rev-MT))
    return matrices(M, mu, t, rev)


def two_paths(t, M=1000., mu=200.):
    direct = MT+mu**2*(t-MT)/((t-MT)**2-M**2)
    return matrices(M, mu, t, t, direct)


def fit():
    t = brentq(lambda p: response(*spectrum(*two_paths(p)))-SM, 380., 435.)
    return two_paths(t)


def local_coefficients(c, b):
    r = np.linalg.det(b)/np.linalg.det(c+b)
    # Extra low-energy threshold relative to the single Dirac top.
    return r, .5+3*r, -.5+3*r-6*r*r


def mass_gap(L, k0=.8, cap=CAP):
    """Feasible points must have gap >= 0 in the regime given in the note."""
    F, Ft = susy(L), susy(MT)
    upper = (SM-k0*(Ft-F)+cap*(F-2)/L)/2
    delta = (1-upper)/2
    assert 0 < upper < k0 and delta > 0
    heaviest = cap**3/(delta*MT*L)
    top = k0*MT**2+(upper-k0)*L**2+cap*(heaviest-L**2/heaviest)
    floor = 3*(delta*MT*L**2)**(2/3)
    return top-floor, upper, heaviest


def symbolic():
    import sympy as sp
    q, d, x, y, a, b, t, z, h = sp.symbols("q d x y a b t z h", real=True)
    m = sp.Matrix([[h*t, 0, x], [0, h*a, q], [y, d, h*b]])
    P = (m.T*m-z*sp.eye(3)).det().expand()
    assert sp.expand(m.det()-h*(h**2*a*b*t-q*d*t-a*x*y)) == 0
    p = P.subs(t, 0)
    den = (q*q+x*x-z)*(d*d+y*y-z)
    assert sp.expand(p.subs(h, 0)+z*den) == 0
    assert sp.expand((h*sp.diff(p, h)/2-p).subs(h, 1)-z*(den-a*a*b*b)) == 0
    r = sp.symbols("r")
    extra = sp.log(h)/2+sp.Rational(3, 2)*sp.log(1+r*(h*h-1))
    assert sp.simplify(sp.diff(extra, h, 2).subs(h, 1)+sp.Rational(1, 2)-3*r+6*r*r) == 0
    assert sp.diff(extra, h, 2).subs({h:1,r:-sp.Rational(1, 6)}) == -sp.Rational(7, 6)


def random_chain(nl, nr, rng):
    """Vectorlike masses, one extra left doublet and one extra right singlet."""
    def complex_matrix(rows, cols):
        return rng.normal(size=(rows, cols))+1j*rng.normal(size=(rows, cols))
    def vector(size):
        v = complex_matrix(size, 1).flatten()
        v[0] += 2.
        return v/np.linalg.norm(v)
    n = nl+nr+1
    c = np.zeros((n, n), dtype=complex)
    b = np.zeros_like(c)
    c[1:nl+1, 1:nl+1] = np.diag(rng.uniform(1., 3., nl))
    c[nl+1:, nl+1:] = np.diag(rng.uniform(1., 3., nr))
    rows = np.arange(nl+1)
    cols = np.r_[0, np.arange(nl+1, n)]
    b[np.ix_(rows, cols)] = 1.4*np.outer(vector(nl+1), vector(nr+1).conj())
    scale = MT/spectrum(c, b)[0][0]
    return c*scale, b*scale


def checks():
    symbolic()
    rng = np.random.default_rng(1287)
    count = 0
    for nl, nr in [(0, 0), (1, 0), (0, 1), (1, 1), (2, 4), (5, 5)]:
        for i in range(10):
            c, b = random_chain(nl, nr, rng)
            m, k = spectrum(c, b)
            assert np.isclose(m[0], MT) and abs(sum(k)-1) < 1.e-10
            assert np.linalg.matrix_rank(b) == 1
            for v in [-20., -.2, 0., .1, .6, .99]:
                z = m[0]**2*v
                actual = resolvent(c, b, z)
                lo, hi = sorted((1., 1/(1-v)))
                assert lo-1.e-8 <= actual <= hi+1.e-8
                assert np.isclose(actual, sum(k/(1-z/m**2)), rtol=2.e-10)
            for shift in (0., .3, 100.):
                value = response(m, k, shift)
                lo, hi = limits(shift)
                assert lo-1.e-10 <= value/SM <= hi+1.e-10
                if i == 0:
                    assert abs(value-triangle(c, b, shift)) < 2.e-10
            count += 1
    print(count, "complex examples")
    for rev in (-300., 0., 150., 300.):
        c, b = one_path(rev=rev)
        m, k = spectrum(c, b)
        ratio = response(m, k)/SM
        assert np.isclose(m[0], MT) and abs(sum(k)-1) < 1.e-10
        assert abs(triangle(c, b)-ratio*SM) < 2.e-10
        if rev == 300.:
            assert k[0] > 1 and ratio > limits()[1]
        else:
            assert 0 < k[0] < 1 and limits()[0] < ratio < limits()[1]
    c, b = fit()
    m, k = spectrum(c, b)
    r, x1, x2 = local_coefficients(c, b)
    assert np.isclose(m[0], MT) and np.linalg.norm(b, ord=2) < CAP
    assert abs(response(m, k)-SM) < 1.e-10
    assert abs(triangle(c, b)-SM) < 2.e-10
    assert np.isclose(sum(k), 1+2*r)
    assert np.isclose(m**2@k, np.sum(b*b))
    assert x1 < -.035 and x2 < -1.21
    assert mass_gap(1274.)[0] > 0 > mass_gap(1275.)[0]
    # The signed finite solution is exactly paired in the supersymmetric limit.
    f = np.linalg.eigvalsh((c+b).T@(c+b))
    g = np.linalg.eigvalsh((c+b)@(c+b).T)
    assert np.allclose(f, g)
    print("PASS")


def report():
    print("reference fermion", SM, "complete", susy(MT))
    print("bounds exact and b=300 MeV", limits(), limits(.3))
    for k0 in (.8, .9, 1.):
        edge = brentq(lambda L:mass_gap(L, k0)[0], 900., 1600.)
        print("top slope floor, necessary heavy ceiling", k0, edge)
    print("Yukawa mass cap", CAP, "gap at 1275", mass_gap(1275.))
    for c, b in [one_path(), one_path(rev=300.), fit()]:
        m, k = spectrum(c, b)
        print("Higgs entries", b.diagonal(), "Yukawas", 2*b.diagonal()/VEV)
        print("masses", m, "slopes", k, "amplitude ratio", response(m, k)/SM)
        print("delta and local coefficients", local_coefficients(c, b))
        print("paired vector probabilities", np.abs(np.linalg.svd(c+b)[0][0, -1])**2)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    report()
    if args.check:
        checks()
