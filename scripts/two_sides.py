#!/usr/bin/env python3
"""Checks for papers/TWO-SIDES.md (about ten seconds).

Ten labels: two families of Q=(u,d), U, D and two copies of S, which has the charges of D. One mass m, a type-blind binding force.
One scalar for every member F of a family, with the charges of the pair F Sbar and one coupling y: -y Fbar_b Phi_F P_R S_b + h.c.
First-order energies in units of m, relative to 2m minus the blind binding (as in family_pairs.py):
1. the content of the pairs with one S;  2. closed formulas for all levels against the full matrices;  3. the levels below the gap, its size,
the range of y and of the mass of S;  4. weak strengths;  5. the relation for the six;  6. a force that counts S;  7. corrections of second order and
the mass of the scalars."""
import collections
import itertools as it
from fractions import Fraction as Fr
import numpy as np
from family_pairs import SIG, law, symmetric_basis

TY = ["u", "d", "U", "D", "S"]; I2, I10 = np.eye(2), np.eye(10)
unit = lambda a, b: np.kron(np.outer(np.eye(5)[TY.index(a)], np.eye(5)[TY.index(b)]), I2)
Y = np.kron(np.diag([1/6, 1/6, 2/3, -1/3, -1/3]), I2); NS = np.kron(np.diag([0, 0, 0, 0, 1.]), I2)
T = [np.kron(np.pad(t, (0, 3)), I2) for t in SIG]; FAM = [np.kron(np.eye(5), t) for t in SIG]; SB = symmetric_basis(10)
YF = dict(Q=1/6, U=2/3, D=-1/3, S=-1/3); CAS = dict(Q=.75, U=0, D=0, S=0)


def matrices(p, y, dS=0., aS=0.):
    """diquark and meson matrices; p: parameters of family_pairs.law, dS: shift of the mass of S, aS: coupling of a vector field that counts S"""
    J = [y * unit(a, "S") for a in "udUD"]
    M = p["s"] * (p["a1"] * Y @ Y + p["a2"] * sum(t @ t for t in T) + aS * NS) - p["w"] * sum(j @ j.T + j.T @ j for j in J) + dS * NS
    d = np.kron(M, I10) + np.kron(I10, M) + p["r"] * (p["a1"] * np.kron(Y, Y) + p["a2"] * sum(np.kron(t, t) for t in T) + aS * np.kron(NS, NS))
    m = np.kron(M, I10) + np.kron(I10, M.T) - p["r"] * (p["a1"] * np.kron(Y, Y.T) + p["a2"] * sum(np.kron(t, t.T) for t in T) + aS * np.kron(NS, NS))
    for j in J:
        h = j.T; d = d - p["g"] * (np.kron(j, h) + np.kron(h, j)); m = m - p["g"] * (np.kron(j, h.T) + np.kron(h, j.T))
        for o in (j, h): m = m + p["A"] * np.outer(o.ravel(), o.ravel())
    return SB.T @ d @ SB, m


def pair_op(o, kind): return SB.T @ (np.kron(o, I10) + np.kron(I10, o)) @ SB if kind == "d" else np.kron(o, I10) - np.kron(I10, o.T)
QN = {k: [pair_op(NS, k), sum(pair_op(t, k) @ pair_op(t, k) for t in FAM), sum(pair_op(t, k) @ pair_op(t, k) for t in T), pair_op(Y, k)] for k in "dm"}


def levels(H, kind):
    """[(energy, states, number of S, family I(I+1), T(T+1), Y)]"""
    e, v = np.linalg.eigh(H + sum(c * o for c, o in zip((1e-7, 3e-7, 7e-7, 1.3e-6), QN[kind]))); out = collections.Counter()
    for k in range(len(e)):
        w = v[:, k]; out[(round(float(np.real(w.conj() @ H @ w)), 6),) + tuple(round(float(np.real(w.conj() @ o @ w)), 3) + 0. for o in QN[kind])] += 1
    return sorted((k[0], n) + k[1:] for k, n in out.items())


wanted = lambda l: abs(abs(l[2]) - 1) < 1e-3 and abs(l[3] - 2) < 1e-3                                    # one S or one Sbar, family triplet


def gap(kind, p, y, dS=0., aS=0.):
    """(distance from the 48 to the next level, other states below the top of the 48, all levels)"""
    L = levels(matrices(p, y, dS, aS)[kind == "m"], kind); top = max(l[0] for l in L if wanted(l)); rest = [l for l in L if not wanted(l)]
    return min(l[0] for l in rest if l[0] > top + 1e-9) - top, [l for l in rest if l[0] < top + 1e-9], L


def formulas(p, y, dS, kind):
    """closed formulas: {(name, family I)} -> energy"""
    s = {f: p["s"] * (p["a1"] * YF[f] ** 2 + p["a2"] * CAS[f]) for f in YF}; m = {f: s[f] - p["w"] * y * y for f in "QUD"}; m["S"] = s["S"] - 4 * p["w"] * y * y + dS; r1, r2, g, A = p["r"] * p["a1"], p["r"] * p["a2"], p["g"] * y * y, p["A"] * y * y; E = {}
    if kind == "d":
        E[("SS", 1)] = 2 * m["S"] + r1 / 9
        for f in "QUD":
            for i, x in ((1, -g), (0, g)): E[(f + "S", i)] = m[f] + m["S"] + r1 * YF[f] * YF["S"] + x
        E.update({("UU", 1): 2 * m["U"] + 4 * r1 / 9, ("DD", 1): 2 * m["D"] + r1 / 9, ("QQ1", 1): 2 * m["Q"] + r1 / 36 + r2 / 4, ("QQ0", 0): 2 * m["Q"] + r1 / 36 - 3 * r2 / 4})
    else:
        for f in "QUD":
            for i, x in ((1, 0), (0, 2 * A)): E[(f + "Sbar", i)] = m[f] + m["S"] - r1 * YF[f] * YF["S"] + x
        N = np.diag([2 * m["S"] - r1 / 9, 2 * m["Q"] - r1 / 36 - 3 * r2 / 4, 2 * m["U"] - 4 * r1 / 9, 2 * m["D"] - r1 / 9]); N[0, 1:] = N[1:, 0] = -g * np.array([np.sqrt(2), 1, 1])
        for k, e in enumerate(np.linalg.eigvalsh(N)): E[("neutral %d" % k, 1)] = E[("neutral %d" % k, 0)] = e
    return E


def ground(al, lam, kappa, N=40000, R=160.):
    """ground state of -d^2/dr^2 - (al + lam exp(-kappa r))/r, two constituents of mass 1"""
    from scipy.linalg import eigh_tridiagonal
    r = np.linspace(0, R, N + 2)[1:-1]; h = r[1] - r[0]; return eigh_tridiagonal(2 / h ** 2 - (al + lam * np.exp(-kappa * r)) / r, np.full(N - 1, -1 / h ** 2), select="i", select_range=(0, 0))[0][0]


def main():
    pd, pm = law(.447, .493, 3.5); A = lambda y: 2 * pd["g"] * y * y - (pd["s"] * (.75 * pd["a2"] - pd["a1"] / 12) - pd["r"] * pd["a1"] / 6)
    # 2. formulas against the matrices
    for y, dS in ((1.3, 0.), (2., .02), (2.7, -.03)):
        for kind, p in (("d", pd), ("m", pm)):
            e = np.linalg.eigvalsh(matrices(p, y, dS)[kind == "m"]); assert all(np.abs(e - x).min() < 1e-9 for x in formulas(p, y, dS, kind).values())
    print("closed formulas agree with the full matrices")
    # 3. levels below the gap for one common mass
    for y in (1.5, 2., 2.5):
        d, m = gap("d", pd, y), gap("m", pm, y); print("y=%.1f, one mass: gaps %.4f (pairs) %.4f (mesons); below the 48: pairs %s, mesons %s" % (y, d[0], m[0], [l[1:] for l in d[1]], [l[1:] for l in m[1]]))
        assert [(l[1], l[2], l[5]) for l in d[1]] == [(3, 2.0, -.667)] and sum(l[1] for l in m[1]) == 4 and all(abs(l[2]) + abs(l[4]) + abs(l[5]) < 1e-6 for l in m[1]); assert abs(d[0] - A(y)) < 1e-6
    y0 = np.sqrt((pd["s"] * (.75 * pd["a2"] - pd["a1"] / 12) - pd["r"] * pd["a1"] / 6) / (2 * pd["g"])); print("smallest coupling y = %.2f" % y0)
    for y in (2.,):
        ok = [round(float(x), 3) for x in np.arange(-.3, .1001, .005) if len(gap("d", pd, y, x)[1]) == 1 and sum(l[1] for l in gap("m", pm, y, x)[1]) == 4]; print("y=2: shift of the mass of S from", min(ok), "(end of the scan) to", max(ok))
    L = gap("d", pd, 2.)[2]; print("pairs for y=2:", [(l[0] - L[0][0]).__round__(4) for l in L[:12]], [l[1:] for l in L[:12]])
    # 4. weak strengths on the 48
    for kind, p in (("d", pd), ("m", pm)):
        H = matrices(p, 2.)[kind == "m"]; e, v = np.linalg.eigh(H); F = formulas(p, 2., 0., kind); w = v[:, [k for k in range(len(e)) if min(abs(e[k] - F[(f + ("S" if kind == "d" else "Sbar"), 1)]) for f in "QUD") < 1e-9]]; plus = w.conj().T @ pair_op(T[0] + 1j * T[1], kind) @ w; Q = w.conj().T @ pair_op(T[2] + Y, kind) @ w
        c, u = np.linalg.eigh(Q); part = lambda a: u[:, abs(c - a) < 1e-6]; st = lambda a: float((abs(part(a + 1).conj().T @ plus @ part(a)) ** 2).sum()) if part(a).size and part(a + 1).size else 0.
        print("weak strengths on the 48 (%s):" % kind, {("-2/3 to 1/3" if kind == "d" else "0 to 1"): round(st(-2/3 if kind == "d" else 0), 6), ("1/3 to 4/3" if kind == "d" else "-1 to 0"): round(st(1/3 if kind == "d" else -1), 6)}); assert w.shape[1] == (12 if kind == "d" else 24)
    # conditions of the theorem: (A) pairs, (B) and (C) mesons, against the ordering found by diagonalization
    x = pd["s"] * (.75 * pd["a2"] - pd["a1"] / 12); xm = pm["s"] * (.75 * pm["a2"] - pm["a1"] / 12)
    for y in np.arange(.6, 3.01, .1):
        a, b, c = 2 * pd["g"] * y * y > x - pd["r"] * pd["a1"] / 6, 3 * pm["w"] * y * y > xm + pm["r"] * pm["a1"] / 6, 2 * pm["A"] * y * y > xm + pm["r"] * pm["a1"] / 6
        order = [(l[1], l[2]) for l in gap("d", pd, y)[1]] == [(3, 2.0)] and sum(l[1] for l in gap("m", pm, y)[1]) == 4
        if a and b and c: assert order
        elif not a: assert not order
    print("conditions (A), (B), (C) imply the order; numbers: x = %.4f, 2g = %.4f, 3w = %.4f, 2A = %.4f" % (x, 2 * pd["g"], 3 * pm["w"], 2 * pm["A"]))
    # pairs antisymmetric in the labels (spin one in the antitriplet, or spin zero in the sextet): lowest level without the spin or colour splitting
    AB = np.array([(np.outer(I10[i], I10[j]) - np.outer(I10[j], I10[i])).ravel() / np.sqrt(2) for i in range(10) for j in range(i + 1, 10)]).T; p, y = pd, 2.; J = [y * unit(a, "S") for a in "udUD"]
    M = p["s"] * (p["a1"] * Y @ Y + p["a2"] * sum(t @ t for t in T)) - p["w"] * sum(j @ j.T + j.T @ j for j in J); full = np.kron(M, I10) + np.kron(I10, M) + p["r"] * (p["a1"] * np.kron(Y, Y) + p["a2"] * sum(np.kron(t, t) for t in T)) - p["g"] * sum(np.kron(j, j.T) + np.kron(j.T, j) for j in J)
    e = np.linalg.eigvalsh(AB.T @ full @ AB); F = formulas(pd, y, 0., "d"); print("antisymmetric labels, y=2, relative to the lowest pair of the 48:", [round(float(z - F[("DS", 1)]), 4) for z in e[:6]], "top of the 48:", round(F[("QS", 1)] - F[("DS", 1)], 4))
    # 5. relation for the six
    F = formulas(pd, 2., .013, "d"); assert abs(F[("UU", 1)] + F[("SS", 1)] - F[("US", 1)] - F[("US", 0)] - pd["r"] * pd["a1"]) < 1e-12; print("E(UU)+E(SS) = E(US)_1+E(US)_0 + alpha' rho; E(UU)-E(US)_1 for y=2: %.4f" % (formulas(pd, 2., 0., "d")[("UU", 1)] - formulas(pd, 2., 0., "d")[("US", 1)]))
    # 6. a vector field that counts S
    best = max(((min(gap("d", pd, y, dS, aS)[0], gap("m", pm, y, dS, aS)[0]), y, aS, round(float(dS), 3)) for y in (2., 2.5) for aS in (.1, .2, .3) for dS in np.arange(-.3, .1, .01) if not gap("d", pd, y, dS, aS)[1] and sum(l[1] for l in gap("m", pm, y, dS, aS)[1]) == 4), default=None); print("with a force that counts S: only the 48 and four neutral mesons below the gap, best (gap, y, coupling, mass shift):", best)
    # 7. corrections: distance of triplet and singlet beyond first order, and the gap for scalars that forbid the decay F -> S + scalar
    for y in (2., 2.5):
        lam = y * y / (16 * np.pi)
        for kap in (0., .05, .1):
            d = ground(.447, -lam, kap) - ground(.447, lam, kap); first = .447 * lam / (1 + kap / .447) ** 2; assert abs(d / first - 1) < .01
    for y, MS in ((2., .10), (2.5, .13)):
        F = formulas(pd, y, 0., "d"); m = {f: pd["s"] * (pd["a1"] * YF[f] ** 2 + pd["a2"] * CAS[f]) - pd["w"] * y * y * (4 if f == "S" else 1) for f in YF}; g = pd["g"] * y * y; E = {}
        for f in "QUD":
            assert MS > m[f] - m["S"]; r = (1 + np.sqrt(MS ** 2 - (m[f] - m["S"]) ** 2) / .447) ** -2; base = (F[(f + "S", 1)] + F[(f + "S", 0)]) / 2; E[f, 1], E[f, 0] = base - g * r, base + g * r
        print("y=%.1f, scalars of mass %.2f: gap among the pairs %.4f; m_F-m_S = %s" % (y, MS, min(E[f, 0] for f in "QUD") - max(E[f, 1] for f in "QUD"), {f: round(float(m[f] - m["S"]), 3) for f in "QUD"}))
    print("all assertions hold")


if __name__ == "__main__":
    main()
