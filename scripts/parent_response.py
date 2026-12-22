"""One against two supersymmetries above colour breaking. Checks of papers/PARENT-RESPONSE.md.

SU(3) with three flavours, constraint det M - B Bt = L6, one-sided source h Bt, lepton singlets, and the quartic
-(kap/2)[tr M^2 - (tr M)^2/3] left by an adjoint of mass 2/kap.
"""
import numpy as np
import sympy as sp

# ------------------------------------------------------------------ vacua and the chiral product, generic masses
def vacua(m, kap, L6, starts=20000):
    """Diagonal solutions of M_i [m_i - kap (M_i - tr M/3)] = S for all i, det M = L6, by Newton iteration from random points."""
    rng = np.random.default_rng(2)
    size = np.exp(rng.uniform(np.log(0.1), np.log(6 * max(m) / kap), (starts, 3)))
    z = size * np.exp(2j * np.pi * rng.uniform(size=(starts, 3)))
    delta = np.eye(3)
    for _ in range(60):
        mh = m - kap * (z - z.sum(1, keepdims=True) / 3)
        g = z * mh
        dg = mh[:, :, None] * delta - kap * z[:, :, None] * (delta - 1 / 3)       # d g_i / d z_j
        F = np.stack([g[:, 0] - g[:, 1], g[:, 1] - g[:, 2], z.prod(1) - L6], 1)
        J = np.stack([dg[:, 0] - dg[:, 1], dg[:, 1] - dg[:, 2], z.prod(1)[:, None] / z], 1)
        with np.errstate(all="ignore"):
            good = np.isfinite(J).all((1, 2)) & (abs(np.linalg.det(np.where(np.isfinite(J), J, 0))) > 1e-14)
            z, F = z[good], F[good]
            z = z - np.linalg.solve(J[good], F[:, :, None])[:, :, 0]
    z = z[abs(F).max(1) < 1e-10]
    found = []
    for x in z:
        if all(abs(x - w).max() > 1e-6 for w in found):
            found.append(x)
    return found


m, L6, h, y, mu = np.array([1.0, 1.2, 1.5]), 1.0, 0.3, 0.2, 0.7
for kap in (1 / 7, 2 / 3):
    sols = vacua(m, kap, L6)
    for M in sols:
        mh = m - kap * (M - M.sum() / 3)
        S = M[0] * mh[0]
        product = (-h * L6 / S) * (-y * M[2] / mu)                         # <B><N_u>, third entry strange
        assert abs(product * mu * mh[2] / (h * y * L6) - 1) < 1e-8
    print("kappa = %.3f: %d vacua, chiral product = Lambda^6 m_s / m_s(eff) on each" % (kap, len(sols)))
    assert len(sols) == 12
print("count for generic masses: sum (3 - r) C(3, r) =", sum((3 - r) * int(sp.binomial(3, r)) for r in range(3)))

# equal masses: the three symmetric vacua do not feel the quartic, W = 3 S
M0, w = 1.0, np.exp(2j * np.pi / 3)
assert abs(abs(3 * (1 - w)) - 3 * np.sqrt(3)) < 1e-12
print("wall: 2 |W_k - W_l| = 6 sqrt(3) |S| = %.4f |S|" % (6 * np.sqrt(3)))

# ------------------------------------------------------------------ holomorphic matching, exponents of (v, mu_A, L_uv)
v, A_, Luv = sp.symbols("v mu_A Lambda", positive=True)
one = Luv ** 8 / v ** 2
two_first = A_ ** 3 * Luv ** 3                                             # Higgsing above the adjoint mass
two_last = (v ** 2 / A_) * (A_ ** 4 * Luv ** 3) / v ** 2                   # adjoint first, extra flavour of mass v^2/mu_A
slope = lambda e: sp.simplify(v * sp.diff(sp.log(e), v))
assert slope(one) == -2 and slope(two_first) == 0 and sp.simplify(two_last - two_first) == 0
print("slope of Lambda_3^6: one supersymmetry %s, two supersymmetries %s for either order of the thresholds" % (slope(one), slope(two_first)))
print("factor when v doubles: wall %.3f, light masses %.3f" % (2 ** (-2 / 3), 2 ** (-1 / 3)))


# ------------------------------------------------------------------ physical masses at two loops
def susy(N, Nf):
    CF = sp.Rational(N * N - 1, 2 * N)
    return 3 * N - Nf, 6 * N * N - 2 * N * Nf - 4 * Nf * CF


(bh, bh2), (bl, bl2) = susy(4, 4), susy(3, 3)
assert (bh, bl) == (8, 6)
corr = (bh2 / sp.Integer(bh) - bl2 / sp.Integer(bl)) / 4                   # coefficient of alpha/pi
print("a = 1 - (%s)(1 + %s alpha/pi) = %.3f %+.3f alpha/pi" % (sp.Rational(bh, bl), corr, 1 - bh / bl, -bh / bl * corr))
assert corr == sp.Rational(11, 48)

# ------------------------------------------------------------------ states
hyper = lambda N, Nf: N * Nf
eaten = hyper(4, 5) - (hyper(3, 3) + 4)
broken = 15 - 8
assert eaten == broken == 7
print("broken generators %d: %d states with one supersymmetry, %d with two" % (broken, 8 * broken, 16 * broken))
assert 3 + 5 == 4 * 2 == 8                                                 # long multiplet: one vector, five scalars, four Weyl spinors

# ------------------------------------------------------------------ crossed reaction
C2, beta = 2.47e-31, 0.01269                                               # GeV^-2 (bound, YM-Gap fourth-color.md eq. 16), GeV^3
print("neutral mixing below %.1e GeV" % (C2 * beta))
print("all assertions hold")
