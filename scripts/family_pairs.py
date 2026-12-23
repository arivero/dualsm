#!/usr/bin/env python3
"""Checks for papers/THREE-PAIR-FAMILIES.md (about two seconds).

Constituents Q=(u,d), U, D in n families with one common mass m, bound in pairs by a type-blind force.
First-order energies in units of m: electroweak self-energies and exchange, exchange of scalars that
change the type, annihilation of a constituent and an anticonstituent into these scalars."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

HYP = np.array([1/6, 1/6, 2/3, -1/3])                                   # types u, d, U, D
SIG = [np.array([[0, 1], [1, 0]]) / 2, np.array([[0, -1j], [1j, 0]]) / 2, np.array([[1, 0], [0, -1]]) / 2]
RNG = np.random.default_rng(23)


# ---------------------------------------------------------------- family channels of one exchange
def exchange_form(Y):
    """psi_ij -> (Y psi^T Y*)_ij, the family factor of the attraction in the pair Q_i D_j"""
    n = len(Y)
    return np.array([(Y @ np.eye(n * n)[k].reshape(n, n).T @ Y.conj()).ravel() for k in range(n * n)]).T


def two_static_sites(g=.05, omega=1., k=.7):
    """Exact energies of a pair QD on two sites coupled to one complex boson with momenta +-k"""
    base = [a + b for a in "QD" for b in "QD"]
    st = [(b, None) for b in base] + [(b, (s, q)) for b in base for s in "ab" for q in (k, -k)]
    ix = {s: i for i, s in enumerate(st)}
    H = np.diag([omega if s[1] else 0. for s in st]).astype(complex)
    for b in base:
        for x in (0, 1):
            for q in (k, -k):
                t = list(b); t[x] = "D" if b[x] == "Q" else "Q"
                j, i = ix[("".join(t), ("a" if b[x] == "Q" else "b", q))], ix[(b, None)]
                H[j, i] += g * np.exp(-1j * q * x); H[i, j] += g * np.exp(1j * q * x)
    e, v = np.linalg.eigh(H); out = []
    for s in (1, -1):
        w = np.zeros(len(st)); w[ix[("QD", None)]] = 1; w[ix[("DQ", None)]] = s
        out.append(e[np.argmax(abs(v.conj().T @ w))])
    return out


# ---------------------------------------------------------------- pairs of all types
def one_body(YD, YU):
    """hypercharge, weak isospin and the operators that multiply the doublets H_d (D -> Q) and H_u (U -> Q).
    The shapes of YD (n x number of D) and YU (n x number of U) fix the labels, ordered u, d, U, D."""
    n, nD = YD.shape; nU = YU.shape[1]; N = 2 * n + nU + nD; T = []; J = []
    for t0 in SIG:
        t = np.zeros((N, N), complex); t[:2 * n, :2 * n] = np.kron(t0, np.eye(n)); T.append(t)
    for a, Y in ((2 * n + nU, YD), (2 * n, YU)):
        for b in (0, 1):
            A = np.zeros((N, N), complex); A[b * n:(b + 1) * n, a:a + Y.shape[1]] = Y; J.append(A)
    return np.diag([1/6] * (2 * n) + [2/3] * nU + [-1/3] * nD).astype(complex), T, J


def symmetric_basis(N):
    B = []
    for i in range(N):
        for j in range(i, N):
            v = np.zeros((N, N)); v[i, j] += 1; v[j, i] += 1; B.append((v / np.linalg.norm(v)).ravel())
    return np.array(B).T


def hamiltonians(p, YD, YU, extra=None):
    """Diquark and meson energies relative to 2m minus the blind binding.
    p: a1, a2 couplings; s gauge self-energy; w scalar self-energy; r mean 1/r; g exchange; A annihilation.
    extra: one-body mass term from electroweak breaking."""
    Y, T, J = one_body(YD, YU); I = np.eye(len(Y))
    M = p["s"] * (p["a1"] * Y @ Y + p["a2"] * sum(t @ t for t in T)) - p["w"] * sum(j @ j.conj().T + j.conj().T @ j for j in J)
    if extra is not None: M = M + extra
    d = np.kron(M, I) + np.kron(I, M) + p["r"] * (p["a1"] * np.kron(Y, Y) + p["a2"] * sum(np.kron(t, t) for t in T))
    m = np.kron(M, I) + np.kron(I, M.T) - p["r"] * (p["a1"] * np.kron(Y, Y.T) + p["a2"] * sum(np.kron(t, t.T) for t in T))
    for j in J:
        h = j.conj().T
        d = d - p["g"] * (np.kron(j, h) + np.kron(h, j)); m = m - p["g"] * (np.kron(j, h.T) + np.kron(h, j.T))
        for o in (j, h): m = m + p["A"] * np.outer(o.ravel(), o.ravel().conj())
    S = symmetric_basis(len(Y))
    return S.T @ d @ S, m, S


def charges(S, YD, YU):
    """(Q, T+, T^2, T3) on diquarks and on mesons"""
    Y, T, _ = one_body(YD, YU); I = np.eye(len(Y))
    P = lambda o: S.T @ (np.kron(o, I) + np.kron(I, o)) @ S
    B = lambda o: np.kron(o, I) - np.kron(I, o.T)
    return [(f(T[2] + Y), f(T[0] + 1j * T[1]), sum(f(t) @ f(t) for t in T), f(T[2])) for f in (P, B)]


def weak_levels(H, C2, tol=1e-9):
    """levels with weak charge: energy, number of states, T(T+1), states"""
    e, v = np.linalg.eigh(H); out = []; i = 0
    while i < len(e):
        k = i
        while k < len(e) and e[k] - e[i] < tol: k += 1
        w, u = np.linalg.eigh(v[:, i:k].conj().T @ C2 @ v[:, i:k])
        for c in sorted(set(np.round(w, 6))):
            if c > 1e-6: sel = abs(w - c) < 1e-6; out.append((e[i], int(sel.sum()), c, v[:, i:k] @ u[:, sel]))
        i = k
    return out


def strength(v, w, Tp, Q, q):
    """summed squared raising amplitudes from charge q in the span of v to charge q+1 in the span of w"""
    def part(x, c):
        e, u = np.linalg.eigh(x.conj().T @ Q @ x); return x @ u[:, abs(e - c) < 1e-6]
    a, b = part(v, q), part(w, q + 1)
    return (abs(b.conj().T @ Tp @ a) ** 2).sum() if a.size and b.size else 0.


def three_strengths(vd, vm, cd, cm):
    return [strength(vd, vd, cd[1], cd[0], -2/3), strength(vd, vd, cd[1], cd[0], 1/3), strength(vm, vm, cm[1], cm[0], 0)]


def law(ad, am, L, a1=.0107, a2=.0313, N=24):
    """Parameters for unit chiral couplings (scalar part 1/2, pseudoscalar part 1/2) and Coulomb pairs.
    ad, am: effective couplings of the blind force in diquarks and mesons, L = log(Lambda^2/m^2)+1/2."""
    c = dict(a1=a1, a2=a2, s=3 / (4 * np.pi) * L, w=L / (64 * np.pi ** 2)); g = lambda al: al / 2 / (16 * np.pi)
    return dict(c, r=ad / 2, g=g(ad), A=0.), dict(c, r=am / 2, g=g(am), A=N / 8 * am ** 3 / (8 * np.pi))


def gaps(n, p, q, yd, yu):
    """closed formulas (3), (4): distance from the lowest to the next level with weak charge"""
    a1, a2 = p["a1"], p["a2"]; s, w = p["s"], p["w"]; D = yd ** 2 - yu ** 2
    x = lambda P, sg: a1 * (s / 3 + sg * P["r"] / 6) + 2 * w * D
    z = lambda P, sg: (.75 * a2 - a1 / 12) * s + w * D + sg * a1 * P["r"] / 12 + a2 * P["r"] / 4
    return (min(2 * p["g"] * yd ** 2, x(p, 1) + p["g"] * D, z(p, 1) + p["g"] * yd ** 2),
            min(n * q["A"] * yd ** 2, x(q, -1), z(q, -1)))


def complete_band(p, q, y, n=2):
    """One scalar matrix connects every pair of types with one coupling. Numbers of pairs up to the first weak level."""
    zero = np.zeros((n, n)); P, R = dict(p, w=0.), dict(q, w=0.); N = 4 * n
    Hd, _, S = hamiltonians(P, zero, zero); _, Hm, _ = hamiltonians(R, zero, zero); D = np.zeros((N * N, N * N)); M = D.copy()
    for a in range(4):
        for b in range(4):
            e = np.zeros((4, 4)); e[a, b] = 1; j = np.kron(e, np.eye(n)); v = j.ravel()
            D -= P["g"] * y ** 2 * np.kron(j, j.T); M += -R["g"] * y ** 2 * np.kron(j, j) + R["A"] * y ** 2 * np.outer(v, v)
    cd, cm = charges(S, zero, zero); out = []; bands = []
    for H, C in ((Hd + S.T @ D @ S, cd[2]), (Hm + M, cm[2])):
        lv = weak_levels(H, C); e, v = np.linalg.eigh(H); k = int((e < lv[0][0] + 1e-9).sum()); out.append(k); bands.append(v[:, :k])
    return out, three_strengths(*bands, cd, cm)


def third_doublet(pd, pm, yd=1., y3=.5, M3=.05, mu=1e-5, show=True):
    """Ten labels and the doublet Q_3 with the top: bare mass m+M3, coupling y3 of Qbar_3 H_d D_4; D_3 has no coupling.
    The weak current acts on all three doublets."""
    YD = np.zeros((3, 4)); YD[0, 0] = YD[1, 1] = yd; YD[2, 3] = y3; YU = np.zeros((3, 2)); N = 12
    lab = [t + str(i) for t in "ud" for i in (1, 2, 3)] + ["U1", "U2"] + ["D%d" % a for a in (1, 2, 3, 4)]; ix = {l: i for i, l in enumerate(lab)}
    X = np.zeros((N, N)); X[ix["u3"], ix["u3"]] = X[ix["d3"], ix["d3"]] = M3
    Hd, _, S = hamiltonians(pd, YD, YU, X); Hm = hamiltonians(pm, YD, YU, X)[1]; cd, cm = charges(S, YD, YU)
    wd, wm = weak_levels(Hd, cd[2]), weak_levels(Hm, cm[2]); r = three_strengths(wd[0][3], wm[0][3], cd, cm)
    third = np.diag([1. * (l in ("u3", "d3", "D4")) for l in lab]); I = np.eye(N)
    n3 = S.T @ (np.kron(third, I) + np.kron(I, third)) @ S; assert abs(wd[0][3].conj().T @ n3 @ wd[0][3]).max() < 1e-12     # light pairs carry no third-family number
    def level(P, sign, extra):                                                       # formulas (5): Q_i D_4 mixes with Q_3 D_i among the diquarks
        w, g = P["w"], P["g"] if sign > 0 else 0.
        a, b = 2 * w * (yd ** 2 - y3 ** 2) + g * yd ** 2, M3 + w * (yd ** 2 - y3 ** 2) + g * yd ** 2; q = np.sqrt((b - a) ** 2 / 4 + (g * yd * y3) ** 2)
        return dict(QD4=(a + b) / 2 - q, Q3D=(a + b) / 2 + q, Q3D4=M3 + (3 * w + g) * (yd ** 2 - y3 ** 2), Q3D3=M3 + w * (yd ** 2 - y3 ** 2) + (2 * w + g) * yd ** 2)
    out = []
    for wl, P, sg in ((wd, pd, 1), (wm, pm, -1)):
        have = np.array([x[0] - wl[0][0] for x in wl]); f = level(P, sg, None)
        for k, v in f.items():
            if k == "Q3D4" and sg < 0: continue                                       # annihilation mixes Q_3 D_4 with the raised channel
            assert abs(have - v).min() < 1e-9, (k, v, have)
        out.append(f)
    # Higgs value: d_3 mixes with D_4, so the pairs D_a D_4 reach pairs with the top
    Z = X.copy(); Z[ix["d3"], ix["D4"]] = Z[ix["D4"], ix["d3"]] = mu; H2 = hamiltonians(pd, YD, YU, Z)[0]
    def state(a, b):
        v = np.zeros((N, N)); v[ix[a], ix[b]] += 1; v[ix[b], ix[a]] += 1; return S.T @ (v / np.linalg.norm(v)).ravel()
    e, v = np.linalg.eigh(H2); k = np.argmax(abs(v.conj().T @ state("D3", "D4"))); up = cd[1] @ v[:, k]
    top = sum(abs(state("u3", "D" + str(a)).conj() @ up) ** 2 for a in (1, 2, 3, 4)); P = pd
    d3 = M3 + P["s"] * (.75 * P["a2"] - P["a1"] / 12) + P["w"] * y3 ** 2 - P["a1"] * P["r"] / 6; eps = mu / d3
    assert np.isclose(top, eps ** 2, rtol=1e-3)
    return wd[0][1], wm[0][1], r, out, d3


def main():
    for n in (2, 3, 4):
        for _ in range(60):
            Y = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)); K = exchange_form(Y); s = np.linalg.svd(Y)[1]
            want = sorted([s[i] * s[j] for i in range(n) for j in range(i, n)] + [-s[i] * s[j] for i in range(n) for j in range(i + 1, n)])
            assert np.allclose(K, K.conj().T) and np.allclose(np.linalg.eigvalsh(K), want)
    print("exchange form: n(n+1)/2 attractive and n(n-1)/2 repulsive channels, eigenvalues s_i s_j and -s_i s_j")
    lo, hi = two_static_sites(); assert lo < hi
    print("two static sites and one boson: symmetric in type %.5f, antisymmetric %.5f" % (lo, hi))

    n = 2; E = np.eye(n); ex = (.447, .493, 3.5)
    for yu in (0., 1.):
        pd, pm = law(*ex); Hd, _, S = hamiltonians(pd, E, yu * E); Hm = hamiltonians(pm, E, yu * E)[1]; cd, cm = charges(S, E, E)
        for H, c in ((Hd, cd), (Hm, cm)): assert abs(H @ c[1] - c[1] @ H).max() < 1e-12
        wd, wm = weak_levels(Hd, cd[2]), weak_levels(Hm, cm[2]); f = gaps(n, pd, pm, 1., yu)
        assert np.allclose([wd[1][0] - wd[0][0], wm[1][0] - wm[0][0]], f) and (wd[0][1], wm[0][1]) == (6, 12)
        vd, vm = wd[0][3], wm[0][3]; full = np.eye(len(Hd)); r = three_strengths(vd, vm, cd, cm); assert np.allclose(r, [3, 0, 3])
        q, u = np.linalg.eigh(cd[0]); c = u[:, abs(q - 4/3) < 1e-6]; e, w = np.linalg.eigh(c.conj().T @ Hd @ c); c = c @ w
        t = np.real(np.diag(c.conj().T @ cd[3] @ c)); k = int((e < e[0] + 1e-9).sum()); P = pd; X = 1 - yu ** 2
        h = P["s"] * (.75 * P["a2"] - 5 * P["a1"] / 12) - P["w"] * X - P["a1"] * P["r"] / 3 - P["g"] * yu ** 2
        assert k == 3 and abs(t[:3]).max() < 1e-12 and t[3] > .499 and np.isclose(e[3] - e[0], h)
        print("y_d=1 y_u=%g: distance to the next weak level %.4f m (diquarks), %.4f m (mesons); strengths of the lowest weak level %s" % (yu, *f, np.round(r, 9)))
        print("   charge 4/3: the lowest level has %d weak singlets, the next one T3=1/2 at distance %.4f m; strength from charge 1/3 to 4/3 in all pairs %.1f"
              % (k, h, strength(full, full, cd[1], cd[0], 1/3)))
        for nm, lv in (("diquarks", wd), ("mesons", wm)): print("   weak levels of the %s: %s" % (nm, ", ".join("%.4f (%d states, T(T+1)=%.2f)" % (a - lv[0][0], b, c) for a, b, c, _ in lv)))

    ok = tot = 0
    while tot < 60:
        n = int(RNG.integers(2, 4)); yd = RNG.uniform(.2, 1.5); yu = RNG.uniform(0, 1) * yd; a1, a2 = RNG.uniform(.003, .03), RNG.uniform(.01, .1)
        if a1 > 3 * a2: continue
        pd, pm = law(*RNG.uniform(.1, .8, 2), RNG.uniform(1., 6.), a1, a2, RNG.uniform(6, 24)); E = np.eye(n)
        Hd, _, S = hamiltonians(pd, yd * E, yu * E); Hm = hamiltonians(pm, yd * E, yu * E)[1]; cd, cm = charges(S, E, E)
        wd, wm = weak_levels(Hd, cd[2]), weak_levels(Hm, cm[2]); tot += 1
        assert np.allclose([wd[1][0] - wd[0][0], wm[1][0] - wm[0][0]], gaps(n, pd, pm, yd, yu))
        ok += np.allclose(three_strengths(wd[0][3], wm[0][3], cd, cm), [n * (n + 1) / 2, 0, n * n - 1])
    print("random couplings with y_u <= y_d, n = 2 or 3: the lowest weak level has strengths n(n+1)/2 : 0 : n^2-1 in %d of %d" % (ok, tot)); assert ok == tot

    pd, pm = law(*ex); P = pd; need = (.75 * P["a2"] - 5 * P["a1"] / 12) * P["s"] + P["a1"] * P["r"] / 6
    lo_y, good = np.sqrt(need / 2 / P["g"]), lambda y: complete_band(pd, pm, y)[0] == [15, 24]
    assert not good(lo_y * .99) and good(lo_y * 1.01); a, b = lo_y * 1.01, 8.; assert not good(b)
    while b - a > 1e-3: a, b = (a, (a + b) / 2) if not good((a + b) / 2) else ((a + b) / 2, b)
    for y in (lo_y * .95, lo_y * 1.05, 2.5, a, b + .05):
        out, r = complete_band(pd, pm, y); assert np.allclose(r, [3, 0, 3])
        print("one scalar matrix, y=%.2f: %d diquarks and %d mesons up to the first weak level, strengths %s" % (y, *out, np.round(r, 9)))
    print("   15 and 24 for %.2f < y < %.2f" % (lo_y, a))

    # ten labels: four singlets D, coupled by a random 2 x 4 matrix with two equal singular values
    n = 2; E = np.eye(n); V = np.linalg.qr(RNG.normal(size=(4, 4)) + 1j * RNG.normal(size=(4, 4)))[0]; Y = V[:2]; pd, pm = law(*ex)
    Hd, _, S = hamiltonians(pd, Y, 0 * E); Hm = hamiltonians(pm, Y, 0 * E)[1]; cd, cm = charges(S, Y, E); wd, wm = weak_levels(Hd, cd[2]), weak_levels(Hm, cm[2])
    r = three_strengths(wd[0][3], wm[0][3], cd, cm); fd, fm = [[x[0] - w[0][0] for x in w[1:3]] for w in (wd, wm)]
    print("ten labels, no mass for the two further D: lowest weak level %d and %d states, strengths %s; next levels %s and %s" % (wd[0][1], wm[0][1], np.round(r, 9), np.round(fd, 4), np.round(fm, 4)))
    assert np.allclose(r, [3, 0, 3]) and np.isclose(fd[0], 2 * pd["g"]) and np.isclose(fd[1], 2 * pd["w"] + pd["g"]) and np.isclose(fm[0], 2 * pm["w"])

    nd, nm, r, lev, d3 = third_doublet(pd, pm); f = lambda x: ", ".join("%s %.4f" % kv for kv in x.items())
    print("with Q_3 (bare mass +0.05 m, coupling 0.5): lowest weak level %d and %d states, strengths of the full current %s" % (nd, nm, np.round(r, 9)))
    print("   diquarks: %s; mesons: %s" % (f(lev[0]), f({k: v for k, v in lev[1].items() if k != "Q3D4"})))
    print("   from D_3 D_4 to pairs with the top: distance %.4f m, strength eps_3^2 with eps_3 = (mixing mass)/distance" % d3)
    assert (nd, nm) == (6, 12) and np.allclose(r, [3, 0, 3])
    YD, YU = np.eye(3, 4), np.zeros((3, 2)); Hd, _, S = hamiltonians(pd, YD, YU); Hm = hamiltonians(pm, YD, YU)[1]; cd, cm = charges(S, YD, YU)
    r = three_strengths(weak_levels(Hd, cd[2])[0][3], weak_levels(Hm, cm[2])[0][3], cd, cm); assert np.allclose(r, [6, 0, 8])
    print("   with the mass and the coupling of the other doublets it would be", np.round(r, 9))

    # unequal singular values: three channels below the fourth while (s2/s1)^2 > 2w^2/(2w^2+3wg+g^2)
    w, g = pd["w"], pd["g"]; crit = np.sqrt(2 * w ** 2 / (2 * w ** 2 + 3 * w * g + g ** 2))
    for s2 in (crit * .97, crit * 1.03):
        Yd = np.diag([1., s2]); Hd, _, S = hamiltonians(pd, Yd, 0 * E); c = charges(S, Yd, E)[0]
        q, u = np.linalg.eigh(c[0]); z = u[:, abs(q + 2/3) < 1e-6]        # charge -2/3
        t2 = z.conj().T @ c[2] @ z; q2, u2 = np.linalg.eigh(t2); d = z @ u2[:, abs(q2 - .75) < 1e-6]; e = np.linalg.eigvalsh(d.conj().T @ Hd @ d)[:4]
        third = -(3 * w + g) * s2 ** 2; fourth = -1.5 * w * (1 + s2 ** 2) + np.sqrt((w * (1 - s2 ** 2) / 2) ** 2 + (g * s2) ** 2)
        assert np.isclose(e[3] - e[2], abs(fourth - third)) and (third < fourth) == (s2 > crit)
    print("unequal couplings: the attractive channels stay below the fourth for s2/s1 > %.3f" % crit)

    mu = 1e-4; X = np.zeros((8, 8)); X[:n, 2 * n:3 * n] = mu * E
    Hd, _, S = hamiltonians(pd, E, 0 * E, X + X.T); cd, _ = charges(S, E, E); e, v = np.linalg.eigh(Hd)
    q, u = np.linalg.eigh(v.conj().T @ cd[0] @ v); c = v @ u[:, abs(q - 4/3) < 1e-6]; low = c @ np.linalg.eigh(c.conj().T @ Hd @ c)[1][:, :3]
    EUU = P["a1"] * 4 / 9 * (2 * P["s"] + P["r"]); EQU = P["s"] * (P["a1"] * 17 / 36 + .75 * P["a2"]) - P["w"] + P["a1"] * P["r"] / 9
    eps = mu / (EQU - EUU); S1 = (abs(cd[1].conj().T @ low) ** 2).sum()
    print("u_L mixed into U with the small angle %.4f: strength of the three pairs UU to the level QU %.4e, rule 6 eps^2 = %.4e" % (eps, S1, 6 * eps ** 2))
    assert np.isclose(S1, 6 * eps ** 2, rtol=1e-3)
    print("all assertions hold")


if __name__ == "__main__":
    main()
