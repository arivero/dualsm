"""Reproduce the 434 modes, interval bounds and two independent tests.

The spectrum and mass inequalities use integers and fractions. The decay
and curvature tests use NumPy and include the normalization of all states.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import isqrt, sqrt

import numpy as np


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def branch():
    # Cartan weights (constituent number, 3Q, twice family weight, colour).
    c = [(1, 0), (0, 1), (-1, -1)]
    f = [(1, q, h, *w) for q, h in [(2, 1), (2, -1)] + [(-1, 0)]*3 for w in c]
    weights = f + list(map(neg, f))
    chars = Counter(add(u, v) for u, v in combinations(weights, 2))
    chars[(0,)*5] -= 1
    c6 = [add(u, v) for u, v in combinations_with_replacement(c, 2)]
    c8 = [add(u, neg(v)) for u, v in product(c, repeat=2)]
    c8.remove((0, 0))
    # Subtract largest irreps first using their exterior colour weights.
    irreps = {2: [c6, list(map(neg, c))], 0: [c8, [(0, 0)]],
              -2: [list(map(neg, c6)), c]}
    counts = Counter()
    for (number, q) in sorted({w[:2] for w in chars}):
        for rep in irreps[number]:
            extreme = max(rep, key=lambda w: 3*w[0]+w[1])
            assert rep.count(extreme) == 1
            for h in (2, 1, 0):
                mult = chars[number, q, h, *extreme]
                if mult:
                    assert mult > 0
                    counts[number, q, h, len(rep)] += mult*(h+1)
                    for m, w in product(range(-h, h+1, 2), rep):
                        chars[number, q, m, *w] -= mult
    assert not any(chars.values())
    assert sum(dim*mult for (_, _, _, dim), mult in counts.items()) == 434
    return counts


def levels(counts, b, r=F(1, 10), neutral_sector=False):
    casimir = {1: 0, 3: F(4, 3), 6: F(10, 3), 8: 3}
    out = Counter()
    for (_, q, h, dim), n in counts.items():
        if neutral_sector and dim != 1:
            continue
        out[casimir[dim]+r*F(q*q, 9)+b*F(h*(h+2), 4)] += n
    return sorted(out.items())


def root_bounds(x):
    scale = 10**10
    lo = isqrt(x.numerator*scale**2//x.denominator)
    return F(lo, scale), F(lo+1, scale)


def spectrum():
    counts = branch()
    top = levels(counts, F(2, 3))
    top_scaled = [(45*x, n) for x, n in top]
    print("45 x squared offsets and multiplicities, colour suppressed:", top_scaled)
    assert top_scaled[:7] == [(0, 9), (27, 12), (60, 3), (62, 12),
                              (83, 12), (128, 6), (135, 10)]
    # Infer the coupling ratio using colourless levels identified by their
    # multiplicities, even when the charged and neutral levels switch order.
    for r, f, t in product([F(1, 10), F(4, 3)], [F(1, 3), F(2, 3)], [F(3, 4), F(1)]):
        labels = {n: x for x, n in levels(counts, f*t, r, True)}
        a = labels[3]-labels[9]
        c = labels[12]-labels[9]
        assert 4*a/(t*(8*c-3*a)) == f/r
    # Each sorted eigenvalue is monotone in b. Use endpoint enclosures
    # including shifts in either direction and changes of level order.
    parts = 128
    err = F(1, 30)
    margin = 1
    for j in range(parts):
        def all_levels(i):
            return [x for x, n in levels(counts, F(1, 2)+F(i, 6*parts))
                    for _ in range(n)]
        low = [root_bounds(4+x-err)[0] for x in all_levels(j)]
        high = [root_bounds(4+x+err)[1] for x in all_levels(j+1)]
        gap = low[48]-high[47]
        rival = max(high[k+1]-low[k] for k in range(53) if k != 47)
        assert low[54] > high[53] and high[-1] < 3 and 2*low[0] > 3
        margin = min(margin, gap-rival)
    assert margin > F(1, 250)
    print("Certified excess of the mass gap over every rival inside 54 >",
          float(margin)-1e-10)


def pauli():
    return np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])/2


def width():
    # Contract the physical polarizations at rest, including the two-photon
    # symmetry factor and the spin average of the decaying vector.
    t = np.pad(pauli(), ((0, 0), (0, 3), (0, 3)))
    q = np.diag([2, 2, -1, -1, -1])/3
    eta = np.diag([3, 3, -2, -2, -2])/sqrt(60)
    photon = q*sqrt(.1)
    def trace(x, a, b):
        return np.trace(x@(a@b+b@a))
    assert np.allclose([trace(u, q, q) for u in t], 0)
    mixed = np.array([[trace(u, photon, v*sqrt(2/3)) for v in t] for u in t])
    assert np.allclose(mixed, mixed[0, 0]*np.eye(3))
    transverse = np.eye(4)[1:3]
    vector = np.eye(4)[1:]
    def decay(m, p, a, polarizations, divisor):
        parent = np.array([m, 0, 0, 0])
        k = np.array([p, 0, 0, p])
        total = sum(abs(a*np.linalg.det([e, f, parent, k]))**2
                    for e, f in product(transverse, polarizations))
        return p*total/(8*np.pi*m**2*divisor)
    gamma = decay(2, 1, trace(eta, photon, photon), transverse, 2)
    vg = decay(3, (9-16/3)/6, mixed[0, 0], vector, 3)
    assert abs(vg/gamma-25*(11/27)**3) < 1e-13
    print("Anomaly ratio from rest-frame polarizations", vg/gamma)
    # Independent amplitude errors no larger than 5 percent.
    for sign, b in ((1, 2/3), (-1, .5)):
        base = 200/27*(9/(4+sign/30))**1.5*(1-(4+2*b+sign/30)/9)**3
        edge = base*((1-sign*.05)/(1+sign*.05))**2
        print("Conditional width ratio endpoint", edge)


def hermitian(n):
    for i, j in combinations(range(n), 2):
        e = np.zeros((n, n), complex)
        e[i, j] = 1/sqrt(2)
        yield e+e.T
        yield 1j*(e-e.T)
    for j in range(1, n):
        yield np.diag([1]*j+[-j]+[0]*(n-j-1))/sqrt(j*(j+1))


def curvature():
    # Directly build the antisymmetric product of two 24-dimensional spaces.
    h = np.array(list(hermitian(5)))
    f = np.einsum("aij,bjk,cki->abc", h, h, h, optimize=True)
    f = np.real_if_close(-1j*(f-f.swapaxes(0, 1)))
    i, j = np.triu_indices(24, 1)
    bracket = f[i, j, :]
    k = bracket@bracket.T
    assert np.allclose(bracket.T@bracket, 5*np.eye(24))
    def wedge(x):
        a = np.eye(24)
        def outer(u, v):
            return u[i[:, None], i]*v[j[:, None], j]-u[i[:, None], j]*v[j[:, None], i]
        return outer(x, a)+outer(a, x)
    # Independently sum the Casimir on the entire exterior square.
    lifts = [wedge(x) for x in f]
    assert np.allclose(sum(x.T@x for x in lifts), 20*np.eye(len(k))-2*k)
    norm = np.linalg.norm
    def defect(x):
        projection = np.einsum("a,aij->ij", np.einsum("aij,ij->a", f, x)/10, f)
        lifted = wedge(x)
        r = norm(lifted@k-k@lifted)
        assert abs(r-10*norm(x-projection)) < 1e-10
        return r/norm(k)
    assert defect(f[4]) < 1e-12
    rng = np.random.default_rng(24)
    y = rng.normal(size=(24, 24))+1j*rng.normal(size=(24, 24))
    defect(y-y.T)
    # Three doublets and their conjugates in a real meson representation.
    q = np.diag([2, 2, -1, -1, -1])/3
    charge = np.einsum("aij,bji->ab", h, q@h-h@q)
    zero = np.eye(24)[:, np.linalg.norm(charge, axis=0) < 1e-10]
    plus = np.linalg.eigh(charge)[1][:, -6:]
    assert np.allclose(charge@plus, plus)
    for _ in range(4):
        z = zero@np.linalg.qr(rng.normal(size=(12, 6)))[0]
        neutral = (z[:, :3]+1j*z[:, 3:])/sqrt(2)
        p = plus@np.linalg.qr(rng.normal(size=(6, 3))+1j*rng.normal(size=(6, 3)))[0]
        a = p@neutral.conj().T
        x = a-a.T
        assert np.allclose(charge@x-x@charge, x)
        assert np.allclose(x@x, 0) and np.allclose(x@x.conj().T@x, x)
        assert defect(x)**2 >= (9-4*sqrt(2))/15
    print("Curvature Casimir, defect norm and doublet tests passed")
    # Obtain the weak-invariant part without a group quadrature. On four
    # slots the spins can only be 0, 1/2, 1, 3/2 and 2.
    y = x.conj().T
    generators = [wedge(v) for v in ((x+y)/2, (x-y)/(2j), (x@y-y@x)/2)]
    def comm(a, b):
        return a@b-b@a
    def casimir(t):
        return sum(comm(g, comm(g, t)) for g in generators)
    projected = k.copy()
    for j in (2, 1.5, 1, .5):
        projected = projected-casimir(projected)/(j*(j+1))
    assert norm(casimir(projected)) < 1e-9
    assert abs(np.vdot(projected, k-projected)) < 1e-9
    delta = norm(k-projected)/norm(k)
    assert delta >= sqrt((9-4*sqrt(2))/90)
    print("Illustrative invariant projection relative distance", delta)


if __name__ == "__main__":
    spectrum()
    width()
    curvature()
