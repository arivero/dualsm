#!/usr/bin/env python3
"""Checks for papers/FULL-BAND.md (a few seconds).

Constituents: five Dirac labels u,c (charge 2/3) and d,s,b (charge -1/3), colour triplets, fundamentals of a confining Sp(2k).
1. Goldstone bosons of SU(30)/Sp(30): colour Casimir, charge, number of labels;  2. the gauge potential gives mass^2 = Casimir of the pair;
3. order of the levels, the split 48 + 6 and two mass relations;  4. other confining groups;  5. size of the group;
6. weak isospin of the pairs for every assignment of the five labels, and the rule with one common partner S;  7. strings between branes and their mirror images."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import collections
import itertools as it
from fractions import Fraction as Fr
import numpy as np

QL = [Fr(2, 3)] * 2 + [Fr(-1, 3)] * 3                                     # u c d s b
RNG = np.random.default_rng(24)


def gell_mann():
    L = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        a = np.zeros((3, 3), complex); a[i, j] = a[j, i] = .5; b = np.zeros((3, 3), complex); b[i, j] = -.5j; b[j, i] = .5j; L += [a, b]
    return L + [np.diag([.5, -.5, 0]).astype(complex), np.diag([1, 1, -2]) / np.sqrt(12) + 0j]


def embed(t):
    """a generator on the 15 constituents, on the 30 Weyl fields (psi, conjugate psi)"""
    z = np.zeros((30, 30), complex); z[:15, :15] = t; z[15:, 15:] = -t.T; return z


COL = [embed(np.kron(t, np.eye(5))) for t in gell_mann()]; CHG = embed(np.kron(np.eye(3), np.diag([float(q) for q in QL])))
J = np.zeros((30, 30)); J[:15, 15:] = np.eye(15); J[15:, :15] = -np.eye(15)                                   # condensate


def pairs(sign):
    """basis of the (anti)symmetric square of 30, colour Casimir, charge"""
    I = np.eye(30); B = [(np.outer(I[i], I[j]) + sign * np.outer(I[j], I[i])) / (2 if i == j else np.sqrt(2)) for i in range(30) for j in range(i, 30) if i != j or sign > 0]
    B = np.array([b.ravel() for b in B]); P = lambda t: (np.einsum("ij,ajk->aik", t, B.reshape(-1, 30, 30)) + np.einsum("aij,kj->aik", B.reshape(-1, 30, 30), t)).reshape(len(B), -1)
    C = sum((lambda A: A @ A.conj().T)(P(t)) for t in COL); q = P(CHG) @ B.T; n = P(embed(np.eye(15) + 0j)) @ B.T; return B, C, q, n


def content(sign):
    """{(number of constituents, 3 C2, 3 charge): number of labels}"""
    B, C, q, n = pairs(sign); e, v = np.linalg.eigh(C + 1e-3 * q + 1e-5 * n); dim = {0: 1, 4: 3, 9: 8, 10: 6}; out = collections.Counter()
    for k in range(len(e)):
        w = v[:, k]; c, ch, m = [np.real(w.conj() @ x @ w) for x in (C, q, n)]; out[(round(m), round(3 * c), round(3 * ch))] += 1
        assert abs(3 * c - round(3 * c)) < 1e-6 and abs(3 * ch - round(3 * ch)) < 1e-6
    return {k: v // dim[k[1]] for k, v in out.items()}


def main():
    # 1. Goldstone bosons
    T = content(-1); T[(0, 0, 0)] -= 1; assert sum(v * {0: 1, 4: 3, 9: 8, 10: 6}[k[1]] for k, v in T.items()) == 434
    table = collections.defaultdict(dict)
    for (m, c, q), v in sorted(T.items()): table[Fr(c, 3)][(m, Fr(q, 3))] = v
    for c in sorted(table): print("colour Casimir", c, {("%+d, charge %s" % k): v for k, v in table[c].items()})
    assert table[Fr(0)] == {(0, Fr(-1)): 6, (0, Fr(0)): 12, (0, Fr(1)): 6} and {k[1]: v for k, v in table[Fr(4, 3)].items() if k[0] == 2} == {Fr(4, 3): 3, Fr(1, 3): 6, Fr(-2, 3): 6}
    assert sorted(table) == [0, Fr(4, 3), 3, Fr(10, 3)]
    count = collections.Counter()
    for c in (Fr(0), Fr(4, 3)):
        for (m, q), v in table[c].items(): count[abs(q)] += v
    print("labels of the band by the size of the charge:", {str(k): v for k, v in sorted(count.items())}); assert count == {0: 12, Fr(1, 3): 12, Fr(2, 3): 12, 1: 12, Fr(4, 3): 6}

    # 2. potential Tr(T S T^T S^+) around S = J
    for name, gens, cas in (("charge", [CHG], None), ("colour", COL, None)):
        for _ in range(3):
            h = RNG.normal(size=(30, 30)) + 1j * RNG.normal(size=(30, 30)); h = (h + h.conj().T) / 2; h = (h - J @ h.T @ J) / 2; h -= np.eye(30) * np.trace(h) / 30; h /= np.linalg.norm(h)      # broken: h J = J h^T
            assert np.abs(h @ J - J @ h.T).max() < 1e-12; w, u = np.linalg.eigh(h); V = lambda x: sum(np.trace(t @ (S := (u * np.exp(2j * x * w)) @ u.conj().T @ J) @ t.T @ S.conj().T).real for t in gens)
            second = (V(1e-3) - 2 * V(0) + V(-1e-3)) / 1e-6; total = sum(np.linalg.norm(t @ h - h @ t) ** 2 for t in gens); assert abs(second / (4 * total) - 1) < 1e-5 and total >= 0
    print("the potential of a vector field gives mass^2 proportional to the squared charge (Casimir) of the pair")

    # 3. order and relations
    M2 = lambda i, j, s, a3, a1, m=(0,) * 5: a3 * (Fr(4, 3) if s > 0 else 0) + a1 * (QL[i] + s * QL[j]) ** 2 + m[i] + m[j]
    a3, a1 = Fr(7, 100), Fr(1, 100); six = {M2(i, j, 1, a3, a1) for i in (0, 1) for j in (0, 1)}; rest = {M2(i, j, 1, a3, a1) for i in range(5) for j in range(5) if min(i, j) > 1 or (i < 2) != (j < 2)} | {M2(i, j, -1, a3, a1) for i in range(5) for j in range(5)}
    assert len(six) == 1 and min(six) > max(rest) and max(six) < 3 * a3; print("squared masses in units of c, a3=0.07, a1=0.01: the 48:", [round(float(x), 4) for x in sorted(rest)], "the six:", float(min(six)).__round__(4), "octets from", float(3 * a3))
    for _ in range(50):
        x, y = [Fr(int(z), 7) for z in RNG.integers(1, 50, 2)]; m = [x, x, y, y, y]; f = lambda i, j, s: M2(i, j, s, a3, a1, m); u, d = 0, 2
        A, B = f(u, u, 1) + f(d, d, 1) - 2 * f(u, d, 1), 2 * f(u, d, -1) - f(u, u, -1) - f(d, d, -1); C = f(u, u, 1) - f(u, u, -1) - f(d, d, 1) + f(d, d, -1); assert A == B == 2 * a1 and C == Fr(2, 3) * A
    for _ in range(50):                                                   # masses alone: uu and u ubar move together
        x, y = [Fr(int(z), 7) for z in RNG.integers(1, 50, 2)]; m = [x, x, y, y, y]; f = lambda i, j, s: M2(i, j, s, a3, 0, m); assert f(0, 0, 1) - f(0, 2, 1) == f(0, 0, -1) - f(0, 2, -1)
    for _ in range(50):                                                   # general charges in the second relation; Koide's relation for M_i with a family charge
        x, y = [Fr(int(z), 5) for z in RNG.integers(-9, 10, 2)]
        if x == y: continue
        assert (4 * x * x - 4 * y * y) == 2 * (x + y) / (x - y) * (2 * (x - y) ** 2); z = RNG.normal(size=3); z -= z.mean(); z0 = np.sqrt((z ** 2).mean()); assert abs(((z0 + z) ** 2).sum() / (z0 + z).sum() ** 2 - 2 / 3) < 1e-12
    c = 3 * np.log(2) / (2 * np.pi) * 10 ** 2; mass = lambda C2, q2, a3=.072, a1=.0104: np.sqrt(c * (a3 * C2 + a1 * q2))
    print("example, vector mass 10 TeV, masses in TeV: charged meson %.2f, ud %.3f, dd %.3f, uu %.3f, octet %.2f, sextet %.2f" % (mass(0, 1), mass(4/3, 1/9), mass(4/3, 4/9), mass(4/3, 16/9), mass(3, 0), mass(10/3, 1/9)))

    # 4. other confining groups: SO(N) leaves the symmetric square, SU(N) the mesons only
    S = content(1); print("orthogonal group, colour antitriplets by charge:", {str(Fr(k[2], 3)): v for k, v in S.items() if k[0] == 2 and k[1] == 4}); assert {k[2]: v for k, v in S.items() if k[0] == 2 and k[1] == 4} == {4: 1, 1: 6, -2: 3}

    # 5. ladder estimate for chiral symmetry breaking with 30 Weyl fundamentals of Sp(2k); colour Landau pole
    for k in range(2, 6):
        cr = (2 * k + 1) / 4; b0 = (11 * (k + 1) - 30) / 3; b1 = 34 / 3 * (k + 1) ** 2 - 30 * (cr + 5 / 3 * (k + 1)); star = -4 * np.pi * b0 / b1 if b1 < 0 else np.inf; b = 11 - 2 / 3 * (6 + 10 * k)
        print("Sp(%d): b0=%.2f, fixed point %.2f, critical coupling %.2f, breaks: %s; colour pole at %.0f times the scale" % (2 * k, b0, star, np.pi / 3 / cr, star > np.pi / 3 / cr, np.exp(-2 * np.pi / (b * .072))))

    # 6. weak isospin: assignments of the five labels to doublets (1/6) and singlets
    want = collections.Counter({("2", Fr(-1, 6)): 3, ("1", Fr(1, 3)): 3, ("1", Fr(-2, 3)): 3, ("1", Fr(4, 3)): 3}); wantm = collections.Counter({("2", Fr(1, 2)): 3, ("1", Fr(1)): 3, ("1", Fr(0)): 6})
    for nq in (0, 1, 2):
        F = [("2", Fr(1, 6))] * nq + [("1", Fr(2, 3))] * (2 - nq) + [("1", Fr(-1, 3))] * (3 - nq); D, M = collections.Counter(), collections.Counter()
        for i in range(len(F)):
            for j in range(i, len(F)):
                (a, y), (b, z) = F[i], F[j]
                if a == b == "2": D[("3", y + z)] += 1; D[("1", y + z)] += i != j
                else: D[("2" if "2" in (a, b) else "1", y + z)] += 1
        for i in range(len(F)):
            for j in range(len(F)):
                (a, y), (b, z) = F[i], F[j]; t = y - z
                if a == b == "2": M[("3", t)] += 1; M[("1", t)] += 1
                elif t >= 0 or "2" in (a, b): M[("2" if "2" in (a, b) else "1", abs(t))] += (.5 if "2" in (a, b) else 1)
        assert D[("2", Fr(-1, 6))] == nq * (3 - nq) and D[("3", Fr(1, 3))] == nq * (nq + 1) // 2
        M[("1", Fr(0))] -= 1; D = +D; M = +M; show = lambda c: {"%s_%s" % k: (int(v) if v == int(v) else v) for k, v in sorted(c.items())}
        print("%d weak doublets: diquarks %s; mesons %s" % (nq, show(D), show(M))); print("   of three families present:", show(D & want), show(collections.Counter({k: min(M[k], wantm[k]) for k in wantm if min(M[k], wantm[k]) > 0})))

    fam = [(2, Fr(1, 6)), (1, Fr(2, 3)), (1, Fr(-1, 3))]; sm = collections.Counter(); hits = []
    for col, w, y in (("3", 2, Fr(1, 6)), ("b", 1, Fr(-2, 3)), ("b", 1, Fr(1, 3)), ("1", 2, Fr(-1, 2)), ("1", 1, Fr(1)), ("1", 1, Fr(0))): sm[(col, w, y)] += 3; sm[({"3": "b", "b": "3", "1": "1"}[col], w, -y)] += 3
    for k in range(-60, 61):
        ys = Fr(k, 30); b = collections.Counter()
        for w, y in fam: b[("b", w, y + ys)] += 3; b[("3", w, -y - ys)] += 3; b[("1", w, y - ys)] += 3; b[("1", w, ys - y)] += 3
        if b == sm: hits.append(ys)
    print("three quark-like families paired with one S: squarks and sleptons of three families for the hypercharge", [str(x) for x in hits], "labels", sum(k[1] * v for k, v in sm.items())); assert hits == [Fr(-1, 3)]

    # 7. strings on five branes at x_i and their mirror images at -x_i
    for xu, xd in ((Fr(1), Fr(0)), (Fr(2, 3), Fr(-1, 3))):
        x = [xu] * 2 + [xd] * 3; L = collections.Counter(abs(x[i] + x[j]) for i in range(5) for j in range(i, 5) for _ in (0, 1)); L.update(abs(x[i] - x[j]) for i in range(5) for j in range(5)); L[Fr(0)] -= 1; print("branes at", xu, xd, "lengths:", {str(k): v for k, v in sorted(L.items())}); assert L[2 * xu] == 6 and max(L) == 2 * xu
    print("all assertions hold")


if __name__ == "__main__":
    main()
