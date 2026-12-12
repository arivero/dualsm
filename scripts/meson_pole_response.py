#!/usr/bin/env python3
"""Checks for the chiral-source pole response. Run with numpy and sympy.

The complex-matrix calculation varies physical singular values and separately
diagonalizes the complete scalar pencil. All scan points are synthetic.
"""

import numpy as np
import sympy as sp


def multiplet():
    a, d = sp.Matrix([[0, 1], [0, 0]]), sp.diag(1, -1)
    u, v = sp.kronecker_product(a, sp.eye(2)), sp.kronecker_product(d, a)
    I = sp.eye(4)
    for i, j in [(u, u), (v, v), (u, v)]:
        assert i*j.T + j.T*i == (I if i == j else sp.zeros(4))
        assert i*j + j*i == sp.zeros(4)
    parity = sp.kronecker_product(d, d)
    O = sp.Matrix(4, 4, sp.symbols("z:16"))
    constraints = [O*parity-parity*O, O*u.T-u.T*O, O*v.T-v.T*O]
    equations = [e for L in constraints for e in L]
    coeff, _ = sp.linear_eq_to_matrix(equations, list(O))
    assert len(coeff.nullspace()) == 2
    P = u.T*v.T
    assert P*u.T == u.T*P and P*v.T == v.T*P
    assert parity*P == P*parity and P**2 == sp.zeros(4)
    M = sp.symbols("M", positive=True)
    Q1, Q2 = sp.sqrt(2*M)*u, sp.sqrt(2*M)*v
    comm = Q1*P - P*Q1
    assert sp.simplify((Q2*comm+comm*Q2)/2 - M*I) == sp.zeros(4)
    print("Chiral even operator: two independent coefficients; top = M times transition.")


def pole_test():
    rng = np.random.default_rng(20261212)
    residual = 0.0
    for _ in range(10):
        def draw():
            return rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
        A, B = np.diag([1., 2., 4., 7.]) + 0.15*draw(), 0.25*draw()
        f = np.exp(2j*np.pi*rng.random())
        def logs(x):
            return np.log(np.linalg.svd(A+x*B, compute_uv=False)[::-1])
        def slopes(h):
            return np.hypot((logs(h)-logs(-h))/(2*h),
                            (logs(1j*h)-logs(-1j*h))/(2*h))
        def split(h):
            D = np.block([[A.conj().T@A, (h*f*B).conj().T],
                          [h*f*B, A@A.conj().T]])
            msq = np.linalg.eigvalsh(D).reshape(4, 2)
            return (msq[:, 1]-msq[:, 0]) / (2*h*np.exp(logs(0)))
        error = np.max(abs(slopes(1e-5) - split(1e-5)))
        assert error < 1e-8
        residual = max(residual, error)
    print("40 nondegenerate complex singular values, max absolute discrepancy %.3g" % residual)


def fgs():
    # Farrar, Gabadadze and Schwetz, hep-th/9806204, Eqs. (10)-(16).
    a, g, delta, mu, soft = sp.symbols("alpha gamma delta mu soft", positive=True)
    x = a / (288*delta*(a*g)**2)
    for sign in (+1, -1):
        r = sp.sqrt(1 + x)
        m2 = 18*a*mu**2/(256*delta) + 81*(a*g*mu)**2*(1+sign*r)/2
        shifts = [-sp.Rational(3, 4)*a*g*mu*soft*(1+sign*r)*(n+sign/r)
                  for n in (2, 3, 4)]
        assert sp.simplify(shifts[0]+shifts[2]-2*shifts[1]) == 0
        assert sp.simplify((shifts[0]-shifts[2])**2/(4*m2)-soft**2/36) == 0
    print("Both mixed SYM multiplets: normalized gap |m_tilde|/6.")


def response_expansion():
    # Split into a radial coordinate and traceless logarithms. A local
    # expansion of the inverse masses is sufficient for the four-corner test.
    X, Y, t, p, a, b, c, e, k, h = sp.symbols("X Y t p A B C E k h", real=True)
    # a,b,c,e parametrize log M. k,h parametrize the relative chiral source.
    d = (X/2, -X/2, Y/2, -Y/2, 0)
    S = sum(z**2 for z in d)
    def ratio(i, j):
        si, sj = d[i], d[j]
        lin = -a*(si+sj)
        quad = (a*a/2-b)*(si**2+sj**2)+(a*a-c)*si*sj-e*S
        # V=-directional derivative of inverse mass, to quadratic order.
        return (p+(p-k)*lin*t+((p-2*k)*quad
                + h*a*(si**2+sj**2-2*S/len(d)))*t**2)
    contrast = ratio(0, 2)-ratio(0, 3)-ratio(1, 2)+ratio(1, 3)
    assert sp.expand(contrast - (p-2*k)*(a*a-c)*X*Y*t**2) == 0
    assert sp.expand(contrast.subs(k, p)-p*(c-a*a)*X*Y*t**2) == 0
    # Expand the modulus to check the phase contribution.
    # Probes are complex when rho!=0. A common rephasing has set f(0)=1.
    beta, rho = sp.symbols("beta rho", real=True)
    def magnitude(i, j):
        row = ratio(i, j).subs(k, beta)
        return row+rho**2*a**2*(d[i]+d[j])**2*t**2/(2*p)
    mod = magnitude(0, 2)-magnitude(0, 3)-magnitude(1, 2)+magnitude(1, 3)
    assert sp.simplify(mod.subs(beta, p)/(p*X*Y*t**2)
                       - (c-a**2+a**2*(rho/p)**2)) == 0
    print("Real four-corner coefficient C-A^2; phase contribution A^2 (Im beta/p)^2.")


def finite_corner():
    # Direct differentiation of a five-parameter mass function with the
    # expected homogeneity, using finite scalar-source shifts.
    import mpmath as mp
    mp.mp.dps = 50
    p = mp.mpf(5)/9
    A, B, C = map(mp.mpf, ("0.72", "-0.34", "0.113"))
    def test(t, beta):
        d = [t/2, -t/2, t/3, -t/3, mp.mpf(0)]
        def inverse(i, j, s):
            y = [z+s*mp.exp(beta*z) for z in d]
            mean = sum(y)/len(y)
            a, b = y[i]-mean, y[j]-mean
            return mp.exp(-p*mean-A*(a+b)-B*(a*a+b*b)-C*a*b)
        def response(i, j):
            return -mp.diff(lambda z: inverse(i, j, z), 0)
        q = (response(0, 2)-response(1, 2)-response(0, 3)+response(1, 3))
        return q/(p*(d[0]-d[1])*(d[2]-d[3]))
    for k in (p, mp.mpf(1)):
        estimate = test(mp.mpf("1e-9"), k)
        assert abs(estimate-(1-2*k/p)*(A*A-C)) < mp.mpf("1e-16")
    print("Direct numerical derivatives of homogeneous spectra: pass.")


if __name__ == "__main__":
    multiplet()
    pole_test()
    fgs()
    response_expansion()
    finite_corner()
