#!/usr/bin/env python3
"""Checks for papers/TWO-SIDES.md (about twenty seconds).

Eight heavy constituents, two families of Q=(u,d), U, D. The binding force and one universal coupling y to a 4x4 matrix of scalars do not see the
types. One Higgs doublet couples Q to D with the strength yd. S waves of spin zero, colour antitriplet pairs and singlet mesons; masses in units of M.
1. first order in Delta for any type-blind force: 12 | 18 pairs and 24 | 24 mesons, equal spacing and the ratio 3/2;
2. radial two-body problem: Coulomb binding, Yukawa exchange, contact force of the annihilation, electroweak Coulomb terms;
3. the rise of the family singlets by annihilation, first order against the solution;  4. levels, gaps and ranges for given masses, yd = 0;
5. one bare mass and one coupling, yd = y: the self-energies set the masses, and the split follows."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import collections
import numpy as np
from scipy.special import eval_genlaguerre, roots_laguerre

A1, A2 = .0107, .0313                                                      # alpha', alpha_2
HYP = dict(Q=1/6, U=2/3, D=-1/3)


# ---------------------------------------------------------------- 1. group theory
def first_order():
    """eigenvalues of minus the number of D and D-bar on the type multiplets, with their multiplicities"""
    nD = np.diag([0, 0, 0, 1.]); I = np.eye(4); S = []
    for i in range(4):
        for j in range(i, 4): v = np.zeros((4, 4)); v[i, j] += 1; v[j, i] += 1; S.append((v / np.linalg.norm(v)).ravel())
    S = np.array(S).T; pairs = np.linalg.eigvalsh(-S.T @ (np.kron(nD, I) + np.kron(I, nD)) @ S); one = I.ravel() / 2; P = np.eye(16) - np.outer(one, one)
    adj = np.linalg.eigvalsh(P @ -(np.kron(nD, I) + np.kron(I, nD)) @ P - 9 * np.outer(one, one))[1:]; c = lambda e: dict(sorted(collections.Counter(np.round(e, 6) + 0.).items())); return c(pairs), c(adj)


# ---------------------------------------------------------------- 2. radial problem
class Basis:
    """u_n = 2br exp(-br) L_n^(2)(2br), matrix elements by Gauss-Laguerre quadrature"""
    def __init__(self, K=22, b=.30, Q=120):
        x, w = roots_laguerre(Q); r = x / (2 * b); n = np.arange(K); c = np.sqrt(2 * b / ((n + 1) * (n + 2)))[:, None]; L = np.array([eval_genlaguerre(k, 2, x) for k in n]); D = np.array([-eval_genlaguerre(k - 1, 3, x) if k else 0 * x for k in n])
        self.u, self.r, self.w, self.K = c * x * L, r, w / (2 * b), K; du = c * 2 * b * (L + x * D - x / 2 * L); self.T = (du * self.w) @ du.T; self.C = self.me(1 / r); self.D = self.contact(1.); self.memo = {}
    def me(self, f): return (self.u * (self.w * f)) @ self.u.T
    def contact(self, mu): return self.me(mu ** 3 * np.exp(-mu * self.r) / (8 * np.pi))
    def yukawa(self, k):
        k = round(float(k), 3)
        if k not in self.memo: self.memo[k] = self.me(np.exp(-k * self.r) / self.r)
        return self.memo[k]


B = Basis()


def solve(thresholds, coulomb, exchange=(), contact=None, n=2):
    """lowest levels of -d^2/dr^2 + thresholds - coulomb/r - sum strength exp(-kappa r)/r + contact, channels coupled by the exchange"""
    c, K = len(thresholds), B.K; H = np.zeros((c * K, c * K)); s = lambda i: slice(i * K, (i + 1) * K)
    for i in range(c): H[s(i), s(i)] = B.T + thresholds[i] * np.eye(K) - coulomb[i] * B.C + (contact * B.D if contact else 0)
    for i, j, g, k in exchange:
        H[s(i), s(j)] -= g * B.yukawa(k)
        if i != j: H[s(j), s(i)] -= g * B.yukawa(k)
    return np.linalg.eigvalsh(H)[:n]


def masses(yd2, L=3.5):
    """M_Q - M_D and M_U - M_D from equal bare masses: electroweak self-energies and those of the Higgs doublet; L = log(cutoff^2/M^2) + 1/2"""
    s, w = 3 * L / (4 * np.pi), L / (64 * np.pi ** 2); m = dict(Q=s * (A1 / 36 + .75 * A2) - w * yd2, U=s * A1 * 4 / 9, D=s * A1 / 9 - 2 * w * yd2); return m["Q"] - m["D"], m["U"] - m["D"]


def spectrum(y, dQ, dU, yd2=0., kappa=.03, strength=1., N=24, ad=.447, am=.493, ew=1.):
    """levels relative to 2 M_D: {sector: [(energy, states, name, belongs to the 48)]}; dF = M_F - M_D; ' marks radial excitations"""
    lam, lh = y * y / (16 * np.pi), (y * y + yd2) / (16 * np.pi); V, VH = strength * N / 4 * y * y, strength * N / 4 * (y * y + yd2); d = dict(Q=dQ, U=dU, D=0.); P, M = [], []
    el = lambda a, b, t=0.: -ew * (A1 * HYP[a] * HYP[b] + A2 * t)                          # electroweak attraction in a pair, t = T_a.T_b = 1/4, -3/4
    eb = lambda a, b, t=0.: ew * (A1 * HYP[a] * HYP[b] - A2 * t)                             # in a meson: the hypercharge of the anticonstituent is reversed, t = 1/4, -3/4 is its product with T of the antidoublet
    def pair(a, b, t, n1, n0, tag=""):
        l = lh if (a, b) == ("Q", "D") else lam
        for fam, s, n in ((1, l, n1), (0, -l, n0)):
            if n: P.extend((e, n, "%s%s%s_%d%s" % (a, b, tag, fam, k), fam == 1 and "D" in (a, b) and not k) for e, k in zip(solve([d[a] + d[b]], [ad + el(a, b, t)], [(0, 0, s, kappa)]), ("", "'")))
    for z in (("D", "D", 0, 3, 0), ("U", "D", 0, 3, 1), ("Q", "D", 0, 6, 2), ("U", "U", 0, 3, 0), ("Q", "U", 0, 6, 2), ("Q", "Q", .25, 9, 0, "(T=1)"), ("Q", "Q", -.75, 0, 1, "(T=0)")): pair(*z)
    for a, b, n, t, tag in (("U", "D", 2, 0, ""), ("Q", "D", 4, 0, ""), ("Q", "U", 4, 0, ""), ("Q", "Q", 3, .25, "(T=1)")):
        th, c = [d[a] + d[b]], [am + eb(a, b, t)]; M.extend((e, 3 * n, "%s%sbar%s_1%s" % (a, b, tag, k), b == "D" and not k) for e, k in zip(solve(th, c), ("", "'"))); M.append((solve(th, c, (), VH if (a, b) == ("Q", "D") else V)[0], n, "%s%sbar%s_0" % (a, b, tag), False))
    v = (1, 2 ** .5, 1); ex = [(i, j, (lh if (i, j) == (0, 1) else lam) * v[i] * v[j], kappa) for i in range(3) for j in range(i, 3)]; th = [0., 2 * dQ, 2 * dU]; c = [am + eb("D", "D"), am + eb("Q", "Q", -.75), am + eb("U", "U")]
    M.extend((e, 3, "neutral_1 #%d" % (i + 1), i < 2) for i, e in enumerate(solve(th, c, ex, None, 5))); M.extend((e, 1, "neutral_0 #%d" % (i + 1), False) for i, e in enumerate(solve(th, c, ex, V, 5))); return dict(pairs=sorted(P), mesons=sorted(M))


def split(o):
    """{sector: (gap above the 48, next level, other states below)} and the height of UU above the twelve"""
    r = {}
    for k, L in o.items(): top = max(l[0] for l in L if l[3]); up = [l for l in L if l[0] > top]; r[k] = (up[0][0] - top, up[0][2], [(l[2], l[1]) for l in L if not l[3] and l[0] <= top])
    top = max(l[0] for l in o["pairs"] if l[3]); return r, min(l[0] for l in o["pairs"] if l[2] == "UU_1") - top


def exact(o):
    """only the 48 and the first neutral singlet below the gap, UU above"""
    r, six = split(o); return not r["pairs"][2] and [x[0] for x in r["mesons"][2]] == ["neutral_0 #1"] and six > 0


def main():
    p, a = first_order(); print("first order in Delta: pairs", p, " adjoint mesons", a); assert p == {-2: 1, -1: 3, 0: 6} and a == {-1.5: 1, -1: 6, 0: 8} and 3 * (1 + 3) == 12 and 3 * (1 + 1 + 6) == 24
    e = solve([0], [.493]); assert abs(e[0] + .493 ** 2 / 4) < 1e-9 and abs(e[1] + .493 ** 2 / 16) < 1e-9
    global B
    print("rise of a family singlet by annihilation: y, first order, solution for a contact force of range 1, 1/2, 1/3")
    for y in (1., 2.):
        row = []
        for mu in (1., 2., 3.): B.D = B.contact(mu); row.append(solve([0], [.493], (), 6 * y * y)[0] - e[0])
        B.D = B.contact(1.); print("   %.0f  %.4f " % (y, 6 * y * y * .493 ** 3 / (8 * np.pi)), ["%.4f" % x for x in row]); assert max(row) < .75 * .493 ** 2 / 4
    o = spectrum(2., .02, .02); r, six = split(o); print("y = 2, Delta = 0.02: gaps %.4f, %.4f; next levels %s, %s; also below: %s; UU above the twelve by %.4f" % (r["pairs"][0], r["mesons"][0], r["pairs"][1], r["mesons"][1], r["pairs"][2] + r["mesons"][2], six)); assert exact(o)
    for k, b in (("pairs", .447), ("mesons", .493)): print("  ", k, [(round(float(l[0]) - 2 * .0 + b * b / 4 - .04, 4), l[1], l[2]) for l in o[k][:12]])
    q = spectrum(2., .02, .02, ew=0.); E = {l[2]: l[0] for k in q for l in q[k]}; assert abs(E["UU_1"] - 2 * E["UD_1"] + E["DD_1"]) < 1e-9 and abs(E["UU_1"] - E["UD_1"] - .02) < 1e-9
    print("without electroweak terms: equal spacing exact; (FFbar - neutral #2)/(FFbar - FDbar) = %.3f, 3/2 to first order" % ((E["QUbar_1"] - E["neutral_1 #2"]) / (E["QUbar_1"] - E["QDbar_1"])))
    for y in (1., 1.5, 2., 2.5, 3.):
        w = [(D, min(split(z)[0][k][0] for k in z)) for D in np.arange(.005, .0451, .005) for z in [spectrum(y, D, D)] if exact(z)]; print("y = %.1f: Delta from %.3f to %.3f, best gap %.4f" % (y, w[0][0], w[-1][0], max(x[1] for x in w))); assert len(w) >= 3
    w = [s for s in np.arange(-.02, .0211, .002) if exact(spectrum(2., .02 + s, .02))]; print("y = 2, M_U-M_D = 0.02: M_Q-M_U from %.3f to %.3f" % (w[0], w[-1])); assert w[0] < -.005 and w[-1] > .015
    print("strength of the annihilation:", {s: (exact(z), [round(float(split(z)[0][k][0]), 4) for k in z], split(z)[0]["mesons"][2]) for s in (0., .5, 2., 5.) for z in [spectrum(2., .02, .02, strength=s)]})
    print("binding couplings:", {(a, b): (exact(z), [round(float(split(z)[0][k][0]), 4) for k in z]) for a, b in ((.35, .39), (.4, .44), (.5, .55), (.6, .66)) for z in [spectrum(2., .02, .02, ad=a, am=b)]}); print("mass of the scalars:", {k: exact(spectrum(2., .02, .02, kappa=k)) for k in (0., .05, .1, .2)})
    # one bare mass, one coupling
    print("one mass and one coupling, yd = y:")
    for L in (2., 2.5, 3., 3.5, 4.):
        r = [(round(float(y), 2), *(round(float(split(o)[0][k][0]), 4) for k in o), split(o)[0]["pairs"][1]) for y in np.arange(.8, 2.41, .05) for o in [spectrum(y, *masses(y * y, L), y * y)] if exact(o)]; b = max(r, key=lambda z: min(z[1:3])); print("   L = %.1f, cutoff %.1f M: y from %.2f to %.2f; best y, gaps, next pair:" % (L, np.exp((L - .5) / 2), r[0][0], r[-1][0]), b); assert len(r) >= 9
    o = spectrum(1.5, *masses(2.25), 2.25); r, six = split(o); assert exact(o); print("   y = 1.5, L = 3.5: M_Q-M_D, M_U-M_D =", [round(float(x), 4) for x in masses(2.25)], "gaps", [round(float(r[k][0]), 4) for k in r], "UU above the twelve by %.4f" % six)
    for k, b in (("pairs", .447), ("mesons", .493)): print("      ", k, [(round(float(l[0]) + b * b / 4, 4), l[1], l[2]) for l in o[k][:13]])
    print("   variations at y = 1.5:", {n: exact(spectrum(1.5, *masses(2.25, kw.pop("L", 3.5)), 2.25, **kw)) for n, kw in (("annihilation x0.7", dict(strength=.7)), ("x1.5", dict(strength=1.5)), ("x2", dict(strength=2.)), ("binding -10%", dict(ad=.402, am=.444)), ("+10%", dict(ad=.492, am=.542)), ("kappa 0", dict(kappa=0.)), ("kappa 0.1", dict(kappa=.1)), ("L 3", dict(L=3.)), ("L 4", dict(L=4.)))})
    # the band of issue 13: equal bare masses, so U and Q lie above D by the electroweak self-energies alone
    for y in (1.75, 2., 2.25, 2.5):
        o = spectrum(y, .0189, .003); w = dict(pairs=("DD_1", "UD_1", "UU_1", "QD_1"), mesons=("QDbar_1", "UDbar_1", "neutral_1 #1", "neutral_1 #2")); r = {}
        for k, L in o.items(): top = max(l[0] for l in L if l[2] in w[k]); r[k] = (round(float(min(l[0] for l in L if l[0] > top) - top), 4), sum(l[1] for l in L if l[2] in w[k]), [l[2] for l in L if l[2] not in w[k] and l[0] <= top])
        print("band of issue 13, y = %.2f: gap, states, others in the band:" % y, r); assert r["pairs"][1:] == (15, []) and r["mesons"][1:] == (24, ["neutral_0 #1", "neutral_1 #3"])
    print("all assertions hold")


if __name__ == "__main__":
    main()
