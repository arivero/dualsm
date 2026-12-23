"""Vacuum, pseudomodulus and Goldstino residues of the magnetic SU(2) with four doublets. Checks of papers/MAGNETIC-VACUUM.md.

Run OPENBLAS_NUM_THREADS=1 python3 scripts/magnetic_vacuum.py (a few seconds).
Fields: singlets m_j, Y_j coupled to x_j, y_j with sum x_j y_j = P. W = sum a_j m_j x_j + b_j Y_j y_j.
"""
from fractions import Fraction as Fr
from itertools import combinations

import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(21)

# 1. charges of the issue: electric charge of x_j, R charges of the singlets and of the sources
Qel = {"u": Fr(2, 3), "c": Fr(2, 3), "d": Fr(-1, 3), "s": Fr(-1, 3), "b": Fr(-1, 3)}
RP = dict(zip("ucdsb", (1, 1, 1, 4, 1)))
RC = dict(zip("ucdsb", (2, -1, 2, 2, -1)))
q, qt = {f: Fr(1, 6) - Qel[f] for f in Qel}, {f: Qel[f] - Fr(1, 6) for f in Qel}
xcharge = {j: q["s"] + qt[j] for j in "uds"}
assert xcharge == {"u": 1, "d": 0, "s": 0}
Rmeson = {j: Fr(RP["s"] + RC[j], 3) for j in "uds"}
Rtilde = {j: Fr(RC["c"] + RC["b"] + RC[j], 3) for j in "uds"}
RY = {j: 2 - Rtilde[j] for j in "uds"}
sources = {"B_uds": Fr(RP["u"] + RP["d"] + RP["s"], 3), "B_cbs": Fr(RP["c"] + RP["b"] + RP["s"], 3), "Bt_uds": Fr(RC["u"] + RC["d"] + RC["s"], 3)}
assert set(Rmeson.values()) == {2} == set(RY.values()) and set(Rtilde.values()) == {0} and set(sources.values()) == {2}
print("x_j charges:", {k: str(v) for k, v in xcharge.items()}, "| R = 2 for M_sj, Y_j, B_uds, B_cbs, Bt_uds; R = 0 for Bt_cbj")

# neutral baryons with R = 2, their flavour charges, and what the vacuum leaves of the flavour symmetry
FP, FC = dict(zip("ucdsb", (0, 3, -3, 3, -6))), dict(zip("ucdsb", (2, 6, 2, -4, -3)))
quark = {"".join(c): (sum(Qel[i] for i in c), Fr(sum(RP[i] for i in c), 3), sum(FP[i] for i in c)) for c in combinations("ucdsb", 3)}
neutral = {n: v[2] for n, v in quark.items() if v[0] == 0 and v[1] == 2}
assert neutral == {"uds": 0, "usb": -3, "cds": 3, "csb": 0}
antiquark = [c for c in combinations("ucdsb", 3) if sum(Qel[i] for i in c) == 0 and Fr(sum(RC[i] for i in c), 3) == 2]
assert antiquark == [("u", "d", "s")]
step = {j: abs(FP["s"] + FC[j]) for j in "ds"}
assert step == {"d": 5, "s": 1} and all(v % step["d"] for v in neutral.values() if v)
print("neutral baryons with R = 2 and their flavour charges:", neutral, "| charge of the vacuum on the branches:", step)

# 2. minimum of sum |a x|^2/Zm + |b y|^2/Zy on sum x y = P, and stability of the three branches
for _ in range(5):
    a, b, Zm, Zy = rng.uniform(.3, 2, (4, 3))
    P = 1.0
    A, B = a / np.sqrt(Zm), b / np.sqrt(Zy)

    def V(v):
        x, y = v[:3] + 1j * v[3:6], np.zeros(3, complex)
        y[1:] = v[6:8] + 1j * v[8:10]
        y[0] = (P - (x[1:] * y[1:]).sum()) / x[0]
        return (abs(A * x) ** 2 + abs(B * y) ** 2).sum()

    best = min((minimize(V, rng.normal(size=10), method="Nelder-Mead", options=dict(maxiter=20000, maxfev=20000, xatol=1e-9, fatol=1e-12)).fun for _ in range(6)))
    assert abs(best - 2 * min(A * B) * P) < 2e-3 * best and best >= 2 * min(A * B) * P - 1e-9
    j = np.argmin(A * B)
    for i in range(3):                                                                      # quadratic form of x_k, y_k around branch i
        for k in range(3):
            if k != i:
                H = np.array([[A[k] ** 2, -A[i] * B[i]], [-A[i] * B[i], B[k] ** 2]])
                assert (np.linalg.eigvalsh(H).min() > 0) == (A[k] * B[k] > A[i] * B[i])
print("minimum 2 min |a_j b_j| |P| / sqrt(Z_mj Z_Yj); only the branch with the smallest product is stable")

# 3. relation between the vacuum energy and the two residues, r = F^I/F
for _ in range(20):
    a1, b1, Z1, Z2, P = rng.uniform(.3, 2, 5)
    x = np.sqrt(b1 * np.sqrt(Z1) / (a1 * np.sqrt(Z2)) * P)
    y = P / x
    E = (a1 * x) ** 2 / Z1 + (b1 * y) ** 2 / Z2
    rM, rY = a1 * x / Z1 / np.sqrt(E), b1 * y / Z2 / np.sqrt(E)
    assert np.isclose(E, 2 * a1 * b1 * P / np.sqrt(Z1 * Z2)) and np.isclose(E, 4 * a1 * b1 * P * rM * rY) and np.isclose(rM ** 2 * Z1, .5)
print("V = 4 |a b P| r_M r_Y for every metric; each singlet carries half of the Goldstino")


# 4. pseudomodulus: one-loop mass against the closed form, W = M1 x m + M2 y Y + X x y with the splitting f x y
def cw(X, f, M1, M2):
    """Coleman-Weinberg energy in units 1/(64 pi^2), fields ordered x, y, m, Y"""
    W = np.zeros((4, 4))
    W[0, 2] = W[2, 0] = M1
    W[1, 3] = W[3, 1] = M2
    W[0, 1] = W[1, 0] = X
    F = np.zeros((4, 4))
    F[0, 1] = F[1, 0] = f
    S = np.block([[W @ W, F], [F, W @ W]])
    ev = lambda m: (lambda e: (e ** 2 * np.log(e)).sum())(np.linalg.eigvalsh(m))
    return ev(S) - 2 * ev(W @ W)


def phi(u, v):
    return 1 / (3 * u) if abs(u / v - 1) < 1e-6 else (u * u - v * v - 2 * u * v * np.log(u / v)) / (u - v) ** 3


for M1, M2 in ((1.0, 1.0), (1.0, 1.7), (0.6, 2.0)):
    f, h = 1e-2 * M1 * M2, 2e-2
    num = (cw(h, f, M1, M2) - cw(0, f, M1, M2)) / h ** 2 / (64 * np.pi ** 2)
    form = f ** 2 / (8 * np.pi ** 2) * phi(M1 ** 2, M2 ** 2)
    print("  masses %.1f %.1f: m_X^2/f^2 = %.6f, closed form %.6f" % (M1, M2, num / f ** 2, form / f ** 2))
    assert abs(num / form - 1) < 2e-3
for ratio in (0.3, 0.7, 0.95):
    assert cw(2e-2, ratio, 1.0, 1.0) > cw(0, ratio, 1.0, 1.0)
print("the mass is positive for all splittings below the tachyon limit that were tried")

# full light theory with the solved constraint: psi, delta and x, y, m, Y of the two other pairs
def full(A, B, P, u):
    F, N = np.sqrt(2 * A[0] * B[0] * P), P * (B[0] / A[0] + A[0] / B[0])
    W, D = np.zeros((10, 10)), np.zeros((10, 10))           # fermion masses and the matrix d^3 W / d phi d a d b
    W[0, 1] = W[1, 0] = F / np.sqrt(N)
    D[1, 1] = F / N
    for i, k in enumerate((1, 2)):
        x, y, m, Y = range(2 + 4 * i, 6 + 4 * i)
        W[x, m] = W[m, x] = A[k]
        W[y, Y] = W[Y, y] = B[k]
        D[x, y] = D[y, x] = -F / (2 * P)
    W = W + u * D
    S = np.block([[W @ W, F * D], [F * D, W @ W]])
    ev = lambda M: (lambda e: (e ** 2 * np.log(np.where(np.abs(e) > 1e-13, np.abs(e), 1))).sum())(np.linalg.eigvalsh(M))
    return (ev(S) - 2 * ev(W @ W)) / (64 * np.pi ** 2), np.linalg.eigvalsh(S).min()


print("one-loop mass of the flat direction: full theory, formula (4), share of the active pair")
for A, B in (([.5, 1, 1], [.5, 1, 1]), ([.3, 1, 1.4], [.4, 1.2, .9]), ([.2, 1, 1], [.2, 1, 1]), ([.1, 1, 2], [.3, 1.5, 1])):
    A, B, P, u = np.array(A, float), np.array(B, float), 1.3, 2e-3
    num = (full(A, B, P, u)[0] - full(A, B, P, 0)[0]) / u ** 2
    first = (2 * np.log(2) - 1) * (A[0] * B[0]) ** 5 / (4 * np.pi ** 2 * P * (A[0] ** 2 + B[0] ** 2) ** 3)
    second = A[0] * B[0] / (2 * P) * (A[0] * B[0]) ** 2 / (8 * np.pi ** 2) * sum(phi(A[k] ** 2, B[k] ** 2) for k in (1, 2))
    print("  %.4e  %.4e  %.2f" % (num, first + second, first / (first + second)))
    assert abs(num / (first + second) - 1) < 2e-2 and abs(full(A, B, P, u)[1]) < 1e-6
print("ratio of the two terms for equal couplings: %.3f M^2/a^2" % ((2 * np.log(2) - 1) / 32 * 24))
assert abs((2 * np.log(2) - 1) / 32 * 24 - .29) < .001

# 5. exponents of the breaking scale in the top mass at fixed high scale: V ~ T Lambda_5 with Z_M ~ Lambda_5^-2, Lambda_5^4 = m_t Lambda_6^3
eV = Fr(1) + Fr(1, 4)
print("V ~ m_t^%s, F ~ m_t^%s, sqrt(F) ~ m_t^%s at fixed Lambda_e6 and h_i" % (eV, eV / 2, eV / 4))
assert eV / 4 == Fr(5, 16)
print("all assertions hold")
