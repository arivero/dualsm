#!/usr/bin/env python3
"""Complex-source constructions and sharp bounds in the factorized limits."""
from itertools import combinations, permutations
from math import cosh, log, prod, sinh, sqrt

from numpy import array, concatenate, eye
from numpy.linalg import matrix_rank

pairs = tuple(combinations(range(4), 2))


def response(f):
    return {ij: f[ij[0]]+f[ij[1]]-sum(f)/3 for ij in pairs}


def invert(A):
    f = [sum(A[ij] for ij in pairs if i in ij)/2 for i in range(4)]
    for ij, value in response(f).items():
        assert abs(value - A[ij]) < 2e-10*max(map(abs, A.values()))
    return f


def local_four(x):
    root = sqrt(prod(x))
    A = {}
    for i, j in pairs:
        z = log(x[i]*x[j]/root)
        s = sinh(z)
        assert abs(s) <= 1
        A[i, j] = root*complex(1+s*cosh(z), s*sqrt(1-s*s))
        assert abs(abs(A[i, j])-x[i]*x[j]) < 1e-12
    return invert(A)


def sharp_four(x):
    """Solve the complementary triangles with the smallest possible spread."""
    a, b, c, d = sorted(x)
    spread = max(1., c*d/(a*b+a*d+b*c))
    # Each pair of unconstrained lengths in [p,K p] and [q,K q]
    # allows sum length between max(p-K q,q-K p,0) and K(p+q).
    total = spread*(a*d+b*c)
    A = {}
    for ij in pairs:
        if ij in A:
            continue
        kl = tuple(k for k in range(4) if k not in ij)
        p, q = (prod(x[i] for i in key) for key in (ij, kl))
        # Choose a length pair. If p+q is too small scale both. If the
        # lower difference is too large increase only the shorter side.
        if p+q < total:
            u, v = total*p/(p+q), total*q/(p+q)
        else:
            u, v = max(p, q-total), max(q, p-total)
        assert p*(1-1e-11) <= u <= spread*p*(1+1e-11)
        assert q*(1-1e-11) <= v <= spread*q*(1+1e-11)
        assert abs(u-v) <= total*(1+1e-11) and u+v >= total*(1-1e-11)
        re = (total**2+u**2-v**2)/(2*total)
        A[ij] = complex(re, sqrt(max(0., u*u-re*re)))
        A[kl] = total-A[ij]
    f = invert(A)
    ratios = [abs(z)/(x[i]*x[j]) for (i, j), z in response(f).items()]
    assert abs(max(ratios)/min(ratios)/spread-1) < 1e-8
    return spread


def two_rows(up, down):
    a, b = sorted(up)
    low, high = (b-a)*max(down), (a+b)*min(down)
    if low > high:
        return None
    diff = (low+high)/2
    column = []
    for c in down:
        # A second response exceeds the first by the same real vector.
        re = ((b*b-a*a)*c*c - diff*diff)/(2*diff)
        column.append(complex(re, sqrt(max(0., (a*c)**2-re**2))))
    f = [0., diff] + column
    # Undo the subtraction of a third of the sum in the five-flavour model.
    f = [z+sum(f) for z in f]
    for i, u in enumerate((a, b)):
        for j, d in enumerate(down):
            value = f[i]+f[2+j]-sum(f)/3
            assert abs(abs(value)/(u*d)-1) < 1e-10
    return f


def main():
    x = (0.78, 0.98, 1.12, 1.25)
    f = local_four(x)
    for order in permutations(range(4)):
        other = local_four([x[i] for i in order])
        assert all(abs(other[k]-f[i]) < 1e-12 for k, i in enumerate(order))
    # Six real modulus derivatives with respect to the real and imaginary
    # parts of the four complex source components.
    J = array([eye(4)[i]+eye(4)[j]-1/3 for i, j in pairs])
    w = J @ f
    rank = matrix_rank(concatenate([J*w.real[:, None], J*w.imag[:, None]], axis=1))
    assert rank == 6
    print("Permutation-covariant witness, all 24 permutations. Real Jacobian rank", rank)
    for values in (x, (1., 1., 1., 1.), (1., 1., 5., 8.), (1., 3., 4., 7.)):
        print("Sharp spread", values, sharp_four(values))
    e, mu, tau = 0.51099895069, 105.6583755, 1776.969027293
    vals = [e, mu, tau]
    least = sharp_four(vals+[mu])
    assert abs(least - mu*tau/(e*mu+e*tau+mu**2)) < 1e-10
    print("Lepton shape, optimal fourth input, spread %.10f" % least)
    for scale in (0.3, 0.5, 1, 4, 6, 100, 1000, 10000):
        assert sharp_four(vals+[scale]) >= least-1e-8
    bound = (tau+e)/(tau-e)
    assert two_rows((1, 1.0005), vals) is not None
    assert two_rows((1, 1.0006), vals) is None
    print("Two rows, maximum ratio %.12f" % bound)


if __name__ == "__main__":
    main()
