"""Singlet and octet couplings of a flavour nonet. Checks of papers/NONET-COUPLINGS.md."""
import numpy as np
import sympy as sp

S, w, h1, h2, a, bb, cc, Nc, mu1, mu8 = sp.symbols("S w h1 h2 a b c N mu1 mu8")
H = sp.diag(h1, h2, -h1 - h2)
Y = S / sp.sqrt(3) * sp.eye(3) + H
ww = sp.expand((H * H).trace())
tr = lambda n: sp.expand((Y ** n).trace())
even = lambda e: sp.expand((e + e.subs({h1: -h1, h2: -h2}, simultaneous=True)) / 2)
assert sp.expand(tr(2) - S ** 2 - ww) == 0
assert sp.expand(even(tr(3)) - sp.sqrt(3) * (S ** 3 / 3 + S * ww)) == 0
assert sp.expand(even(tr(4)) - (S ** 4 / 3 + 2 * S ** 2 * ww + ww ** 2 / 2)) == 0

# exchange of a heavy adjoint: quadratic term for U(N) and SU(N), general singlet and octet masses
quad = sp.expand(-(tr(2) - tr(1) ** 2 / Nc) / (2 * mu8) - tr(1) ** 2 / Nc / (2 * mu1))
mS, mH = sp.simplify(sp.diff(quad, S, 2)), sp.simplify(quad.coeff(h1, 2) / ww.coeff(h1, 2) * 2)
ratio = sp.simplify(mS / mH)
print("m_S / m_H =", sp.factor(ratio), " N = 3:", sp.simplify(ratio.subs(Nc, 3)), " single trace mu1 = mu8:", sp.simplify(ratio.subs(mu1, mu8)))
assert sp.simplify(ratio.subs(Nc, 3) - mu8 / mu1) == 0
x = tr(1) / 3                                                                   # SU(3), three flavours: only the traceless part survives
for n in (2, 3):
    assert sp.expand(((Y - x * sp.eye(3)) ** n).trace() - (H ** n).trace()) == 0

# exact integration of V = mu P^2/2 + kap P^3/3 with source M: W' = P(m), series, quartic over cubic
m, mu, kap = sp.symbols("m mu kappa", positive=True)
P = (-mu + sp.sqrt(mu ** 2 - 4 * kap * m)) / (2 * kap)
ser = sp.series(P, m, 0, 4).removeO()
A, B, C = (sp.simplify(ser.coeff(m, n)) for n in (1, 2, 3))                      # W = A m^2/2 + B m^3/3 + C m^4/4
assert sp.simplify(C * A / B ** 2) == 2
print("adjoint exchange: a c / b^2 =", sp.simplify(C * A / B ** 2))

# stationary norm with a quartic: W = a tr Y^2/2 + b tr Y^3/3 + c tr Y^4/4, even part
W = a / 2 * (S ** 2 + w) + bb / sp.sqrt(3) * (S ** 3 / 3 + S * w) + cc / 4 * (S ** 4 / 3 + 2 * S ** 2 * w + w ** 2 / 2)
e, r1, s1 = sp.symbols("e r1 s1")
s0 = -sp.sqrt(3) * a / (2 * bb)
sub = {S: s0 * (1 + e * s1), w: s0 ** 2 * (1 + e * r1) * (1 + e * s1) ** 2, cc: e * cc}
eqs = [sp.diff(W, w).subs(sub, simultaneous=True), sp.diff(W, S).subs(sub, simultaneous=True)]
assert all(sp.simplify(q.subs(e, 0)) == 0 for q in eqs)
sol = sp.solve([sp.simplify(sp.diff(q, e).subs(e, 0)) for q in eqs], [r1, s1], dict=True)[0]
shift = sp.simplify(sol[r1])
assert sp.simplify(shift + cc * s0 ** 2 / (3 * a)) == 0
print("w/S^2 = 1 %s, quotient shift = %s" % (sp.simplify(shift), sp.simplify(shift / 3)))
masses = np.array([0.51099895, 105.6583755, 1776.93]); err = 0.09
Q = lambda x: x.sum() / np.sqrt(x).sum() ** 2
dQ = max(abs(Q(masses + np.array([0, 0, s * err])) - 2 / 3) for s in (-2, 2))
print("charged leptons: Q - 2/3 = %.1e, two-sigma bound %.1e, so |a c / b^2| < %.1e" % (Q(masses) - 2 / 3, dQ, 12 * dQ))

# the exact single-adjoint superpotential has no octet vacuum in the exchange-symmetric form
phi = lambda y: (-1 + np.sqrt(1 - 4 * y + 0j)) / 2
rng = np.random.default_rng(0)
best = np.inf
from scipy.optimize import least_squares
for _ in range(200):
    def F(v):
        s, x1, x2, nu = v[0] + 1j * v[1], v[2] + 1j * v[3], v[4] + 1j * v[5], v[6] + 1j * v[7]
        hh = np.array([x1, x2, -x1 - x2])
        r = np.append(phi(s + hh) - phi(s - hh) - nu, (phi(s + hh) + phi(s - hh)).sum())
        return np.concatenate([r.real, r.imag])
    r = least_squares(F, rng.normal(size=8), xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if r.cost < 1e-20:
        best = min(best, 0 if np.hypot(*r.x[2:4]) + np.hypot(*r.x[4:6]) > 1e-4 else 1)
print("exact exchange superpotential: nontrivial octet vacuum found:", best == 0)
assert best != 0

# quartic adjoint coupling: W'(P) = mu P + kappa P^2 + lam P^3 = -m, and functions of tr Y^2 leave the norm
mu_, ka_, la_, m_ = sp.symbols("mu kappa lam m")
c1, c2, c3 = sp.symbols("c1:4")
series = c1 * m_ + c2 * m_ ** 2 + c3 * m_ ** 3
eqs = sp.Poly(sp.expand(mu_ * series + ka_ * series ** 2 + la_ * series ** 3 + m_), m_).all_coeffs()[::-1][1:4]
s1 = sp.solve(eqs[0], c1)[0]; s2 = sp.solve(eqs[1].subs(c1, s1), c2)[0]; s3 = sp.solve(eqs[2].subs({c1: s1, c2: s2}), c3)[0]
assert sp.simplify(s1 * s3 / s2 ** 2 - (2 - la_ * mu_ / ka_ ** 2)) == 0
S_, w_, a_, b_, g_ = sp.symbols("S w a b g")
W_ = a_ / 2 * (S_ ** 2 + w_) + b_ / sp.sqrt(3) * (S_ ** 3 / 3 + S_ * w_) + g_ * (S_ ** 2 + w_) ** 2
assert sp.simplify(sp.diff(W_, S_) - 2 * S_ * sp.diff(W_, w_) - b_ / sp.sqrt(3) * (w_ - S_ ** 2)) == 0
print("quartic adjoint coupling: ac/b^2 = 2 - lam mu/kappa^2; functions of tr Y^2 keep w = S^2")

# the determinant, the only dynamical invariant of the light mesons
h1_, h2_ = sp.symbols("h1 h2")
H_ = sp.diag(h1_, h2_, -h1_ - h2_)
norm_ = (H_ * H_).trace()
assert sp.expand((S_ / sp.sqrt(3) * sp.eye(3) + H_).det() - S_ ** 3 / (3 * sp.sqrt(3)) + S_ * norm_ / (2 * sp.sqrt(3)) - H_.det()) == 0
ratio_ = (1 / sp.sqrt(3)) / (-1 / (2 * sp.sqrt(3)))
print("determinant: lambda_S/lambda_H = %s, w/S^2 = %s, quotient %s" % (ratio_, 2 - ratio_, (1 + 2 - ratio_) / 3))
assert ratio_ == -2
# decoupling of two heavy flavours: W = tr(m_h Z) - 2 sqrt(det Y det Z) gives det Y = det m_h in units Lambda_5 = 1
y_, z1_, z2_, m1_, m2_ = sp.symbols("y z1 z2 m1 m2", positive=True)
W5 = m1_ * z1_ + m2_ * z2_ - 2 * sp.sqrt(y_ * z1_ * z2_)
sol = sp.solve([sp.diff(W5, z1_)], [y_], dict=True)[0][y_]
assert sp.simplify(sp.diff(W5, z2_).subs(y_, m1_ * m2_).subs(z2_, m1_ * z1_ / m2_)) == 0 and sp.simplify(sol.subs(z2_, m1_ * z1_ / m2_) - m1_ * m2_) == 0
print("two heavy flavours: det Y = det m_h Lambda_5^4 = Lambda_3^6")
print("all assertions hold")
