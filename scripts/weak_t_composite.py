"""The weak T parameter from the divergence of the weak current. Checks of papers/WEAK-T-COMPOSITE.md.

alpha T = (4/v^2) int d mu^2 [rho_1 - rho_3] / mu^4, rho_a the spectral density of d.J_a in the new sector.
All squared masses in units of a common scale, v = 1.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def theta(a, b):
    """int s^2 (1/(s+a) - 1/(s+b))^2 ds, the function of the one-loop literature."""
    return a + b - 2 * a * b * np.log(a / b) / (a - b) if abs(a - b) > 1e-9 * a else (a - b) ** 2 / (3 * a)


def rho2(mu2, a, b):
    """Two-body spectral density of phi_a^* phi_b in four dimensions."""
    lam = (mu2 - a - b) ** 2 - 4 * a * b
    return np.sqrt(np.maximum(lam, 0)) / mu2 / (16 * np.pi ** 2)


def moment(a, b, f=lambda m: m ** -2):
    th = (np.sqrt(a) + np.sqrt(b)) ** 2
    g = lambda t: rho2(th / t, a, b) * f(th / t) * th / t ** 2                 # mu^2 = th / t
    return quad(g, 0, 1, limit=400)[0]


# 1. one complex scalar doublet with split masses: S_1 = (Delta/2)(phi_+^* phi_0 + h.c.), S_3 = 0
for a, b in ((1.0, 1.5), (0.3, 4.0), (2.0, 2.02)):
    spectral = 4 * 0.5 * (a - b) ** 2 * moment(a, b)
    loop = theta(a, b) / (16 * np.pi ** 2)
    assert abs(spectral / loop - 1) < 1e-6
print("one loop: spectral formula equals theta(m+^2, m0^2)/(16 pi^2 v^2)")


# 2. neutral component split into two real fields, m_H^2 - m^2 = (l4 + l5)/2, m_A^2 - m^2 = (l4 - l5)/2 with v = 1
def inert(m2, l4, l5):
    h, a = m2 + (l4 + l5) / 2, m2 + (l4 - l5) / 2
    return (theta(m2, h) + theta(m2, a) - theta(h, a)) / (32 * np.pi ** 2)


for l4, l5 in ((0.3, 0.1), (0.1, 0.3), (0.2, 0.2)):
    value, lead = inert(50.0, l4, l5), (l4 ** 2 - l5 ** 2) / (192 * np.pi ** 2 * 50.0)
    print("lambda4 = %.1f, lambda5 = %.1f: alpha T = %+.3e, leading term %+.3e" % (l4, l5, value, lead))
    assert abs(value - lead) < 0.03 * max(l4, l5) ** 2 / (192 * np.pi ** 2 * 50.0)
# the same number from the spectral formula: rho_3 is the H A cut
m2, h, a = 50.0, 50.2, 49.9
spectral = 4 * (0.25 * ((m2 - h) ** 2 * moment(m2, h) + (m2 - a) ** 2 * moment(m2, a)) - 0.25 * (h - a) ** 2 * moment(h, a))
assert abs(spectral / inert(50.0, 0.1, 0.3) - 1) < 1e-3
print("spectral formula with a neutral cut: agrees, sign negative")


# 3. bubble chain with a bound state of squared mass w below threshold: share of the bound state in alpha T
def share(w, a=1.0, b=1.0):
    pole = moment(a, b, lambda m: 1 / (m * (m - w)))                            # [Pi(-w) - Pi(0)] / w
    return pole ** 2 / (moment(a, b) * moment(a, b, lambda m: (m - w) ** -2))


print("share of the bound state for w/threshold = 0.05, 0.5, 0.9, 0.99:", " ".join("%.3f" % share(4 * x) for x in (0.05, 0.5, 0.9, 0.99)))
assert all(0 < share(4 * x) < 1 for x in (0.05, 0.5, 0.9, 0.99))

# total of pole and cut in the chain: D(q) = delta0^2 Pi/(1 + g Pi); with fixed physical splitting it equals the one-loop value
w = 2.0
A_, B_ = 1.0, 1.0


def Pi(q2):                                                                     # Pi(q^2) - Pi(0)
    return -q2 * moment(A_, B_, lambda m: 1 / (m * (m + q2)))


gR = Pi(-w)                                                                     # 1/g + Pi(0) = -gR fixes the pole at q^2 = -w
D = lambda q2: -gR ** 2 / (Pi(q2) - gR)                                         # up to a constant, in units of Delta^2
eps = 1e-3
slope = -(D(eps) - D(-eps)) / (2 * eps)
assert abs(slope / moment(A_, B_) - 1) < 1e-4
print("chain of bubbles: alpha T at fixed physical masses equals the one-loop value")
print("all assertions hold")
