"""Response of the three-flavour QCD scale and of baryon masses to coloured thresholds. Numbers of papers/THRESHOLD-RESPONSE.md.

Convention: x = alpha_s/(4 pi), dx/dlog mu = -2 x^2 (b0 + b1 x + b2 x^2).
"""
from fractions import Fraction as F

import numpy as np

M = {"c": 1.273, "b": 4.183, "t": 162.5, "Z": 91.1880}                   # GeV; running quark masses m(m), PDG 2026
ALPHA_Z = 0.1180


def qcd(n):
    return 11 - F(2, 3) * n, 102 - F(38, 3) * n, F(2857, 2) - F(5033, 18) * n + F(325, 54) * n * n


SQCD6 = (F(3), F(-14), None)                                             # gluino and six squark flavours, DR-bar, two loops


def beta(coef, x, loops):
    return sum(float(c) * x ** k for k, c in enumerate(coef[:loops]))


def run(x, mu0, mu1, n, loops=3, steps=2000):
    t, h = 0.0, np.log(mu1 / mu0) / steps
    f = lambda y: -2 * y * y * beta(qcd(n), y, loops)
    for _ in range(steps):
        k1 = f(x); k2 = f(x + h * k1 / 2); k3 = f(x + h * k2 / 2); k4 = f(x + h * k3)
        x += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return x


# --------------------------------------------------------------------------------- one loop: exact fractions
share = {"gluino": F(2), "squark flavour": F(1, 3), "adjoint fermion": F(2), "complex adjoint scalar": F(1), "quark flavour": F(2, 3)}
print("one-loop response of Lambda_3:", {k: str(v / 9) for k, v in share.items()})
soft = share["gluino"] / 9 + 6 * share["squark flavour"] / 9
adjoint = (share["adjoint fermion"] + share["complex adjoint scalar"]) / 9
heavy = 3 * share["quark flavour"] / 9
assert soft == F(4, 9) and adjoint == F(1, 3) and soft + adjoint + heavy == 1
# opposite check: formula (1) with one-loop coefficients, step by step through the six-flavour theory
down = (qcd(6)[0] / qcd(5)[0]) * (qcd(5)[0] / qcd(4)[0]) * (qcd(4)[0] / qcd(3)[0])
assert (1 - SQCD6[0] / qcd(6)[0]) * down == soft and SQCD6[0] / qcd(6)[0] * down == adjoint

# --------------------------------------------------------------------------------- two loops
xz = ALPHA_Z / (4 * np.pi)
xb = run(xz, M["Z"], M["b"], 5)
xc = run(xb, M["b"], M["c"], 4)
xt = run(xz, M["Z"], M["t"], 5)
print("alpha_s(m_t), (m_b), (m_c) = %.4f %.4f %.4f" % tuple(4 * np.pi * x for x in (xt, xb, xc)))


def chain(loops, gamma_order=1, matching=False):
    """Fixed RGI mass in the n-flavour theory at each step. Order zero fixes m(m)."""
    result = 1.
    for n, x in ((6, xt), (5, xb), (4, xc)):
        c = 16 * 11 / 72 if matching else 0
        y = x * (1 + c*x*x)
        r = (1 + 3*c*x*x) * (x/y)**2 * beta(qcd(n), x, loops) / beta(qcd(n-1), y, loops)
        gamma = 8*x if (loops >= 2 and gamma_order) else 0.
        if gamma_order >= 2:
            gamma += (404/3 - 40*n/9)*x*x
        step = 1 - (1 - r)/(1 + gamma)
        assert abs(step - (r + gamma*(1-r)/(1+gamma))) < 1e-14
        result *= step
    return result


assert abs(chain(1)-float(down)) < 1e-14
assert chain(2, 0) < chain(2, 1) < chain(2, 2)
for k in (0, 1, 2):
    print("gamma order, two-loop beta ratio, three-loop with matching", k, chain(2,k), chain(3,k,True))
D = {"N": (0.9376, 0.8434), "Lambda": (1.1149, 0.9179), "Sigma": (1.1783, 0.9252)}      # GeV, arXiv:2411.18402, Table III
rows = []
for m_s in (1e3, 3e3, 1e4):
    x = run(xt, M["t"], m_s, 6)
    low = beta(qcd(6), x, 2)
    ratio = beta(SQCD6, x, 2) / low
    a_soft, a_adj = (1 - ratio) * chain(2), ratio * chain(2)
    a_quark = 1 - chain(2)
    assert abs(a_soft + a_adj + a_quark - 1) < 1e-12
    rows.append((m_s, 4 * np.pi * x, a_soft, a_adj, a_soft * D["N"][1] / D["N"][0], a_adj * D["N"][1] / D["N"][0]))
    print("M_S = %5.0f GeV: alpha_s = %.4f, soft %.4f, adjoint %.4f, common %.4f; nucleon: soft %.3f, adjoint %.3f" % (*rows[-1][:4], chain(2), *rows[-1][4:]))
# Dirac gluino without the Yukawa coupling of two supersymmetries: six flavours and an adjoint, two-loop coefficient 68
index, casimirs = 6 + 3, 6 * F(4, 3) + 3 * 3
two_loop = -6 * 9 + 2 * 3 * index + 4 * casimirs
assert index - 9 == 0 and two_loop == 68
for m_s in (1e3, 1e4):
    x = run(xt, M["t"], m_s, 6)
    print("Dirac threshold at %5.0f GeV without Yukawa coupling: %.3f" % (m_s, (1 + 68 * x / beta(qcd(6), x, 2)) * chain(2)))
print("one loop:                        soft %.4f, adjoint %.4f, common %.4f; nucleon: soft %.3f, adjoint %.3f" % (float(soft), float(adjoint), float(soft + adjoint), float(soft) * D["N"][1] / D["N"][0], float(adjoint) * D["N"][1] / D["N"][0]))
print("common nucleon response", chain(2)*D["N"][1]/D["N"][0])
assert all(abs(r[2] - float(soft)) < 0.05 and abs(r[3] - float(adjoint)) < 0.05 for r in rows)

# --------------------------------------------------------------------------------- ratios of masses
print("X_Lambda/X_N = %.4f, X_Sigma/X_N = %.4f" % (D["Lambda"][1] / D["N"][1], D["Sigma"][1] / D["N"][1]))
for b in ("Lambda", "Sigma"):
    print("d log(M_%s/M_N) / d log Lambda_3 = %+.4f" % (b, D[b][1] / D[b][0] - D["N"][1] / D["N"][0]))
print("d log(M_pi^2/M_N^2) / d log Lambda_3 = %+.3f" % (1 - 2 * D["N"][1] / D["N"][0]))

# fixed ultraviolet masses: the light masses rescale with z, gamma = d log m / d log mu = -8 x in QCD, -16 x / 3 in supersymmetric QCD
def ratios(z_over_a):
    full = {k: v[1] + z_over_a * (v[0] - v[1]) for k, v in D.items()}
    return full["Lambda"] / full["N"], full["Sigma"] / full["N"]


x_s = run(xt, M["t"], 1e3, 6)
a_6 = 1 - beta(SQCD6, x_s, 1) / beta(qcd(6), x_s, 1)
z_s = -16 * x_s / 3 + 8 * x_s * (1 - a_6)
for name, q in (("charm", -8 * xc), ("bottom", -8 * xb), ("superpartners at 1 TeV", z_s / rows[0][2])):
    print("fixed ultraviolet masses, %s: z/a = %+.3f, ratios %.3f %.3f" % (name, q, *ratios(q)))
assert np.allclose(ratios(-8 * xc), (1.060, 1.053), atol=1e-3) and np.allclose(ratios(z_s / rows[0][2]), (1.085, 1.092), atol=1e-3)
print("all assertions hold")
