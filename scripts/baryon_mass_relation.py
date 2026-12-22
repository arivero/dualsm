"""Mass relations for the baryon multiplet of softly broken SQCD with three colours and three flavours. Checks of papers/BARYON-MASS-RELATION.md.

The moduli space is det t - b bt = 1 with Kahler function k. All soft breaking enters through L = int d^4 theta S k,
S = 1 + f th^2 + f* thb^2 + (|f|^2 - m2) th^2 thb^2 in units of the strong scale.
"""
import numpy as np
import sympy as sp

b, c, bB, cB, p, pB = sp.symbols("b c bB cB p pB")                                 # baryon, antibaryon, one octet direction, conjugates
a1, a2, a3, a4, a5, a6 = sp.symbols("a1:7", real=True)
f, m2 = sp.symbols("f m2", positive=True)


def tmat(p, x):
    """t with det t = 1 + x: octet direction diag(p, -p, 0)."""
    s = (1 + x) ** sp.Rational(1, 3)
    return sp.diag(s * sp.exp(p), s * sp.exp(-p), s)


t, tb = tmat(p, b * c), tmat(pB, bB * cB)
P = tb * t
T1, T2, N = P.trace(), (P * P).trace(), b * bB + c * cB
k = a1 * T1 + a2 * N + a3 * T1 ** 2 + a4 * T2 + a5 * T1 * N + a6 * (b * c + bB * cB) * T1
hol, anti = (b, c, p), (bB, cB, pB)
zero = {s: 0 for s in hol + anti}
d = lambda e, *v: sp.simplify(sp.diff(e, *v).subs(zero))

assert all(d(k, s) == 0 for s in hol)                                             # the symmetric point is stationary
g = sp.Matrix(3, 3, lambda i, j: d(k, hol[i], anti[j]))
h = sp.Matrix(3, 3, lambda i, j: d(k, hol[i], hol[j]))
assert g.is_diagonal() and h[0, 0] == 0 == h[1, 1] and h[0, 2] == 0 == h[1, 2] and sp.simplify(g[0, 0] - g[1, 1]) == 0
R, R8 = sp.simplify(h[0, 1] / g[0, 0]), sp.simplify(h[2, 2] / g[2, 2])
print("octet ratio k_pp / k_ppbar =", R8)
print("baryon ratio R =", sp.factor(R))
assert R8 == 1                                                                     # Goldstone theorem, for arbitrary coefficients

# numerical potential V = (m2 - f^2) k + f^2 k^{ij} k_i k_j and its Hessian in canonical real fields
val = {a1: 1.0, a2: 1.7, a3: 0.11, a4: 0.07, a5: 0.05, a6: -0.13}
kn = k.subs(val)
grad = [sp.diff(kn, s) for s in hol]
gradb = [sp.diff(kn, s) for s in anti]
met = [[sp.diff(kn, x, y) for y in anti] for x in hol]
F = sp.lambdify(hol + anti, [kn, grad, gradb, met], "numpy")


def potential(z, f, m2):
    kk, gr, gb, G = F(*z, *np.conj(z))
    G = np.array(G, complex)                                                       # G[i][j] = k_{i jbar}
    return ((m2 - f * f) * kk + f * f * np.array(gr) @ np.linalg.solve(G.T, np.array(gb))).real


g0 = [float(g[i, i].subs(val)) for i in range(3)]


def scalar_masses(f, m2, e=1e-3):
    def V(x):
        z = [(x[2 * i] + 1j * x[2 * i + 1]) / np.sqrt(2 * g0[i]) for i in range(3)]
        return potential(np.array(z), f, m2)
    H, I = np.zeros((6, 6)), np.eye(6) * e
    for i in range(6):
        for j in range(6):
            H[i, j] = (V(I[i] + I[j]) - V(I[i] - I[j]) - V(-I[i] + I[j]) + V(-I[i] - I[j])) / (4 * e * e)
    return np.sort(np.linalg.eigvalsh(H[:4, :4])), np.sort(np.linalg.eigvalsh(H[4:, 4:]))


Rn = float(R.subs(val))
for fv, mv in ((0.0, 1.0), (0.6, 1.0), (1.3, 2.5)):
    bar, octet = scalar_masses(fv, mv)
    lo, hi = mv + fv ** 2 * Rn ** 2 - abs(Rn) * (mv + fv ** 2), mv + fv ** 2 * Rn ** 2 + abs(Rn) * (mv + fv ** 2)
    assert np.allclose(bar, [lo, lo, hi, hi], atol=2e-5) and np.allclose(octet, [0, 2 * (mv + fv ** 2)], atol=2e-5)
    psiB, psi8 = fv * abs(Rn), fv
    print("f = %.1f, m^2 = %.1f: baryon scalars %.4f %.4f, octet scalar %.4f, spinors %.4f %.4f" % (fv, mv, lo, hi, octet[1], psiB, psi8))
    if fv:
        assert abs((bar[3] - bar[0]) / octet[1] - psiB / psi8) < 1e-5               # first relation
    assert abs(bar[3] + bar[0] - 2 * psiB ** 2 - (octet[1] - 2 * psi8 ** 2)) < 1e-4  # second relation
print("both mass relations hold for a generic Kahler function")

# one multiplet with ratio r, supersymmetric mass mu and W proportional to the square of the strong scale: soft term 2 f
r, mu, mb = sp.symbols("r mu mb", positive=True)
x, y, F1, F2 = sp.symbols("x y F1 F2", real=True)
ph, phb, Fc, Fcb = (x + sp.I * y) / sp.sqrt(2), (x - sp.I * y) / sp.sqrt(2), F1 + sp.I * F2, F1 - sp.I * F2
L = Fc * Fcb + f * (ph * Fcb + phb * Fc) + (f ** 2 - mb ** 2) * ph * phb + mu * (ph * Fc + phb * Fcb) + mu * f * (ph ** 2 + phb ** 2)
L += r * f * (ph * Fc + phb * Fcb) + r * (f ** 2 - mb ** 2) * (ph ** 2 + phb ** 2) / 2
Vq = sp.expand(-L.subs(sp.solve([sp.diff(L, F1), sp.diff(L, F2)], [F1, F2], dict=True)[0]))
up, low, spin = sp.diff(Vq, x, 2), sp.diff(Vq, y, 2), mu + r * f
assert sp.simplify(up - low - 2 * r * (mb ** 2 + f ** 2)) == 0 and sp.simplify(up + low - 2 * spin ** 2 - 2 * mb ** 2) == 0
assert sp.simplify((spin ** 2 - low).subs(r, 1) - f ** 2) == 0
print("with a quark mass: splittings 2 r (mb^2 + f^2), supertrace 2 mb^2, m_psi8^2 - m_pi^2 = f^2")
