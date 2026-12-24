#!/usr/bin/env python3
"""Checks for papers/MAGNETIC-SINGLETS.md (about fifteen seconds; 'python3 magnetic_singlets.py 24' extends the table to Z_24, about a minute).

Electric SU(3) with flavours u,c,d,s,b, mesons M_ij=P_i C_j, sources B_uds, B_cbs, Bt_uds.
1. counts: labels, sum rule, R charges two and zero;  2. least number of singlets for every Z_N, with and without the Pfaffian test;
3. tree-level spectrum with all allowed operators: the Z_12 model (tachyon) and the charges of the issue with the weakening pair;
4. one-loop mass of the flat direction with the weakening pair (40 digits);
5. the texture with twelve singlets: uniqueness of the R charges, least number over all flavour charges, tree-level spectrum."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import collections
import itertools as it
import sys
import numpy as np

FL = "ucdsb"
CH = dict(u=2, c=2, d=-1, s=-1, b=-1)                                     # three times the electric charge
MES = [(i, j) for i in FL for j in FL]
QM = {(i, j): (CH[i] - CH[j]) // 3 for i, j in MES}
Q = np.array([QM[m] for m in MES])
LQ = np.array([-1, 0, 0, 1, 0, 0])                                        # charges of M_su, M_sd, M_ss, Y_u, Y_d, Y_s
NEUTRAL_B = [t for t in it.combinations(FL, 3) if sum(CH[x] for x in t) == 0]
P_SOURCES, C_SOURCES = [("u", "d", "s"), ("c", "s", "b")], [("u", "d", "s")]
BLOCK = [k for k, (i, j) in enumerate(MES) if i != "s" and j in "cb"]     # mesons in the Pfaffian of the heavy doublets
ACT = [("s", j) for j in "uds"]


# ------------------------------------------------------------------ least number of singlets
def scan(N, pfaffian=False):
    """least number of singlets for generic masses and the charges that reach it; the electric charge is used to set p_s=0"""
    g = np.arange(N); A = np.array(list(it.product(g, repeat=4)), dtype=np.int16); cu, cd, cc, cb = A.T
    C = dict(u=cu, c=cc, d=cd, s=(2 - cu - cd) % N, b=cb); conj = (2 - g) % N; best, out = 99, []
    for pu, pc in it.product(range(N), repeat=2):
        P = dict(s=0, u=pu, c=pc, d=(2 - pu) % N, b=(2 - pc) % N)
        if any(t not in P_SOURCES and (sum(P[x] for x in t) - 2) % N == 0 for t in NEUTRAL_B): continue
        ok = (sum(P.values()) + sum(C.values()) - 4) % N == 0
        for t in NEUTRAL_B:
            if t not in C_SOURCES: ok &= (sum(C[x] for x in t) - 2) % N != 0
        ix = np.where(ok)[0]
        L = np.stack([C[j][ix] for j in "uds"] + [(2 - cc[ix] - cb[ix] - C[j][ix]) % N for j in "uds"], 1).astype(int); good = np.ones(len(ix), bool)
        for d in (1, 2):                                                   # no linear and no mass term of the light fields
            for z in it.combinations_with_replacement(range(6), d):
                if LQ[list(z)].sum() == 0: good &= (L[:, list(z)].sum(1) - 2) % N != 0
        ix, L = ix[good], L[good]; R = np.stack([(P[i] + C[j][ix]) % N for i, j in MES], 1); good = ~((R[:, Q == 0] == 2 % N).any(1))
        if pfaffian:
            for k in BLOCK:
                for l in range(6):
                    if Q[k] == LQ[l]: good &= R[:, k] != L[:, l]
        ix, L, R = ix[good], L[good], R[good]
        if not len(ix): continue
        m = np.arange(len(ix)); net = np.zeros((len(ix), 3, N), int)
        for k in range(25): net[m, Q[k] + 1, R[:, k]] -= 1
        for k in range(6): net[m, LQ[k] + 1, L[:, k]] += 1
        s = np.abs(net - net[:, ::-1, :][:, :, conj]).sum((1, 2)) // 2
        if s.min() < best: best, out = int(s.min()), []
        if s.min() == best: out += [(dict(P), {k: int(v[ix[z]]) for k, v in C.items()}) for z in np.where(s == best)[0]]
    return best, out


# ------------------------------------------------------------------ operators
def generators(singlets, *charges):
    """charges: pairs (cP, cC) of dictionaries; a singlet is (Q, charge_1, charge_2, ...). Degrees: singlet 1, meson 2, baryon 3"""
    g = [("S%d" % (i + 1), 1) + tuple(s) for i, s in enumerate(singlets)] + [("M" + i + j, 2, QM[(i, j)]) + tuple(p[i] + c[j] for p, c in charges) for i, j in MES]
    for t in it.combinations(FL, 3):
        g.append(("B" + "".join(t), 3, sum(CH[x] for x in t) // 3) + tuple(sum(p[x] for x in t) for p, c in charges))
        g.append(("Bt" + "".join(t), 3, -(sum(CH[x] for x in t) // 3)) + tuple(sum(c[x] for x in t) for p, c in charges))
    return g


def monomials(g, neutral, dmax):
    """all monomials through degree dmax whose charges satisfy the test 'neutral'"""
    out = collections.defaultdict(list); n = len(g[0]) - 2
    def rec(k, deg, tot, names):
        if names and neutral(tot): out[deg].append(" ".join(names))
        for i in range(k, len(g)):
            if deg + g[i][1] <= dmax: rec(i, deg + g[i][1], tuple(a + b for a, b in zip(tot, g[i][2:])), names + [g[i][0]])
    rec(0, 0, (0,) * n, []); return dict(out)


# ------------------------------------------------------------------ tree-level potential
DB = ["q" + f for f in FL] + ["t" + f for f in FL]; LIGHT = ["qs", "tu", "td", "ts"]; HEAVY = [d for d in DB if d not in LIGHT]
def matchings(l):
    if not l: return [[]]
    return [[(l[0], l[i])] + m for i in range(1, len(l)) for m in matchings(l[1:i] + l[i + 1:])]
def sign(m):
    p = [x for e in m for x in e]; return (-1) ** sum(p[i] > p[j] for i in range(6) for j in range(i + 1, 6))
MATCH = [(sign(m), m) for m in matchings(list(range(6)))]


class Model:
    """W with all operators of 'ops' and random coefficients of the size r^(degree-3); the heavy doublets are integrated out exactly,
    the constraint sum x_j y_j = P(fields) is imposed by the field T. Units: strong scale one."""
    def __init__(self, ops, nsing, r, fix, seed=1, g=5.):
        rng = np.random.default_rng(seed); self.f = ["M%s%s" % m for m in MES] + ["S%d" % (i + 1) for i in range(nsing)] + ["x" + j for j in "uds"] + ["y" + j for j in "uds"] + ["T"]
        self.ix = {n: i for i, n in enumerate(self.f)}; self.n = len(self.f); self.g = g; T0, D = [], []
        for d, L in ops.items():
            for t in L:
                w = t.split(); b = [x for x in w if x[0] == "B"]; o = [x for x in w if x[0] != "B"]; c = rng.uniform(.6, 1.4) * np.exp(2j * np.pi * rng.uniform()) * r ** max(0, d - 3)
                if t in fix: c = c / abs(c) * fix[t]
                elif d == 2: c = 0.
                if len(b) == 0: T0.append((c, o))
                elif len(b) == 1:
                    tl = b[0].startswith("Bt"); rest = [x for x in FL if x not in b[0][2 if tl else 1:]]; k = "t" if tl else "q"; D.append((c, o, k + rest[0], k + rest[1]))
        D += [(1., ["M" + i + j], "q" + i, "t" + j) for i, j in MES]; pad = lambda o: [self.ix[x] for x in o] + [self.n] * (5 - len(o))
        self.c0 = np.array([c for c, o in T0]); self.i0 = np.array([pad(o) for c, o in T0]); self.cd = np.array([d[0] for d in D]); self.id = np.array([pad(d[1]) for d in D])
        self.a = [DB.index(d[2]) for d in D]; self.b = [DB.index(d[3]) for d in D]; self.h = [DB.index(x) for x in HEAVY]; self.l = [DB.index(x) for x in LIGHT]
        self.P0 = self.parts(np.zeros((1, self.n), complex))[1][0]
    def coefficient(self, *names):
        k = [i for i, z in enumerate(self.i0) if sorted(z) == sorted([self.ix[x] for x in names] + [self.n] * (5 - len(names)))]; return self.c0[k[0]]
    def parts(self, v):
        w = np.concatenate([v, np.ones((len(v), 1))], 1); z = self.cd * np.prod(w[:, self.id], 2); A = np.zeros((len(v), 10, 10), complex)
        for k in range(len(self.cd)): A[:, self.a[k], self.b[k]] += z[:, k]; A[:, self.b[k], self.a[k]] -= z[:, k]
        H, l = self.h, self.l; Ah = A[:, H][:, :, H]; E = A[:, l][:, :, l] - A[:, l][:, :, H] @ np.linalg.solve(Ah, A[:, H][:, :, l])
        return E, sum(s * Ah[:, m[0][0], m[0][1]] * Ah[:, m[1][0], m[1][1]] * Ah[:, m[2][0], m[2][1]] for s, m in MATCH), (self.c0 * np.prod(w[:, self.i0], 2)).sum(1)
    def W(self, v):
        E, p, w = self.parts(v); X = v[:, [self.ix["x" + j] for j in "uds"]]; Y = v[:, [self.ix["y" + j] for j in "uds"]]
        w = w + (E[:, 0, 1:] * X).sum(1) + E[:, 2, 3] * Y[:, 0] + E[:, 3, 1] * Y[:, 1] + E[:, 1, 2] * Y[:, 2]
        return w + self.g * v[:, self.ix["T"]] * ((X * Y).sum(1) - p / self.P0)
    def grad(self, v, h=2e-3):
        I = np.eye(self.n) * h; f = lambda k: self.W(v + k * I); return (45 * (f(1) - f(-1)) - 9 * (f(2) - f(-2)) + (f(3) - f(-3))) / (60 * h)
    def hess(self, v, h=2e-3):
        i, j = np.triu_indices(self.n); I = np.eye(self.n) * h; H = np.zeros((self.n, self.n), complex)
        w = (self.W(v + I[i] + I[j]) + self.W(v - I[i] - I[j]) - self.W(v + I[i] - I[j]) - self.W(v - I[i] + I[j])) / (4 * h * h); H[i, j] = w; H[j, i] = w; return H
    def full(self, v):
        """W_a, V_a and the scalar mass matrix in the basis (phi, conj phi), for canonical fields"""
        g = self.grad(v); H = self.hess(v); h = 2e-3 / np.abs(g).max(); T = (self.hess(v + h * g.conj()) - self.hess(v - h * g.conj())) / (2 * h); M = H.conj().T @ H
        A = np.block([[M, T.conj()], [T, M.conj()]]); return g, H @ g.conj(), (A + A.conj().T) / 2
    def relax(self, v, steps=8, cut=1e-9):
        """Newton steps to the stationary point next to v"""
        for _ in range(steps):
            g, dV, A = self.full(v); e, U = np.linalg.eigh(A); c = U.conj().T @ np.r_[dV.conj(), dV]; big = np.abs(e) > cut
            st = -(U @ np.where(big, c / np.where(big, np.abs(e), 1), 0))[:self.n]; m = np.abs(st).max(); v = v + st * min(1, .1 / max(m, 1e-30))
            if m < 1e-10: break
        g, dV, A = self.full(v); return v, (np.abs(g) ** 2).sum(), np.linalg.eigvalsh(A), np.abs(dV).max()


    def settle(self, v, zero, two, steps=200):
        """minimum of sum |W_a|^2, a in 'two', over the fields 'zero' (Levenberg-Marquardt); then Newton steps in all fields"""
        lam = 1e-3; f = self.grad(v)[two]
        for _ in range(steps):
            J = self.hess(v)[np.ix_(two, zero)]; g = J.conj().T @ f
            if np.abs(g).max() < 1e-11: break
            w = v.copy(); w[zero] -= np.linalg.solve(J.conj().T @ J + lam * np.eye(len(zero)), g); h = self.grad(w)[two]
            if (np.abs(h) ** 2).sum() < (np.abs(f) ** 2).sum(): v, f, lam = w, h, lam / 5
            else: lam *= 5
        return self.relax(v)


# ------------------------------------------------------------------ one-loop mass with the weakening pair
def loop_ratio(A0, kap, e, b="1", g=12, t="0.02"):
    """one-loop mass squared of the flat direction for B_s = b A_s, divided by the formula without mixing, and c^3.
    W = kap X'M - m' X'Z + A0 M x + B Y y + g U (x y - 1); fields M,Z,Y,x,y,X',U"""
    from mpmath import mp, mpf, matrix, eigsy, log, sqrt, findroot, pi
    mp.dps = 40; A0, kap, e, b, g, t = map(mpf, (A0, kap, e, b, g, t)); m = e * kap / A0; As = A0 * m / sqrt(m ** 2 + kap ** 2); B = b * As
    W1 = lambda M, Z, Y, x, y, X, U: [kap * X + A0 * x, -m * X, B * y, A0 * M + g * U * y, B * Y + g * U * x, kap * M - m * Z, g * (x * y - 1)]
    def sym(entries):
        w = matrix(7, 7)
        for i, j, c in entries: w[i, j] = w[j, i] = c
        return w
    def cw(v):
        M, Z, Y, x, y, X, U = v; F = W1(*v); w = sym(((0, 5, kap), (0, 3, A0), (1, 5, -m), (2, 4, B), (3, 4, g * U), (3, 6, g * y), (4, 6, g * x))); T = sym(((3, 4, g * F[6]), (3, 6, g * F[4]), (4, 6, g * F[3]))); ww = w * w; MB = matrix(14, 14)
        for i in range(7):
            for j in range(7): MB[i, j] = MB[i + 7, j + 7] = ww[i, j]; MB[i, j + 7] = MB[i + 7, j] = T[i, j]
        ev = lambda a: sum(z * z * log(abs(z)) for z in eigsy(a, eigvals_only=True) if abs(z) > mpf(10) ** -30)
        return (ev(MB) - 2 * ev(ww)) / (64 * pi ** 2)
    eq = lambda x, y, X: [2 * (kap * X + A0 * x) * A0 + 2 * g * g * (x * y - 1) * y, 2 * B * B * y + 2 * g * g * (x * y - 1) * x, 2 * (kap * X + A0 * x) * kap + 2 * m * m * X]
    x0, y0, X0 = findroot(eq, (sqrt(B / As), sqrt(As / B), -sqrt(B / As) * A0 / kap)); v0 = [mpf(0)] * 3 + [x0, y0, X0, mpf(0)]; f = W1(*v0); nf = sqrt(sum(a * a for a in f))
    mass = (cw([a + t * b / nf for a, b in zip(v0, f)]) - cw(v0)) / t ** 2; plain = (2 * log(2) - 1) * (As * B) ** 5 / (4 * pi ** 2 * (As ** 2 + B ** 2) ** 3)
    return float(mass / plain), float((kap ** 2 / (kap ** 2 + A0 ** 2 * B ** 2 / (As ** 2 + B ** 2))) ** 3)


# ------------------------------------------------------------------ twelve singlets
def unique_R(K=9):
    """R charges in thirds, all integers up to K, for which every meson has R in {0,1,2} and the M_sj have R=2"""
    out = []
    for pu, pc, cc in it.product(range(-K, K + 1), repeat=3):              # c_u=c_d=c_s=2 and p_s=4 from the source and R(M_sj)=6
        cu, ps = 2, 4; P = dict(u=pu, c=pc, d=6 - ps - pu, s=ps, b=6 - ps - pc); C = dict(u=cu, c=cc, d=cu, s=cu); C["b"] = 12 - sum(P.values()) - sum(C.values())
        if all(P[i] + C[j] in (0, 3, 6) for i, j in MES): out.append((P, C))
    return out


def flavour_search(R, K):
    """least number of singlets over all integer flavour charges; F(P_s)=0 by mixing with the electric charge, the sources and the anomaly leave five integers up to K"""
    a, b, e, f, k = [x.ravel() for x in np.meshgrid(*[np.arange(-K, K + 1)] * 5, indexing="ij")]; o = 0 * a
    p, c = dict(u=a, c=b, d=-a, s=o, b=-b), dict(u=e, d=f, s=-e - f, c=k, b=-k); F = {m: p[m[0]] + c[m[1]] for m in MES}; ok = np.ones(len(a), bool)
    for t in NEUTRAL_B:
        for q, r, src in ((p, R[0], P_SOURCES), (c, R[1], C_SOURCES)):
            if t not in src and sum(r[x] for x in t) == 6: ok &= sum(q[x] for x in t) != 0
    for m in MES:
        if QM[m] == 0 and R[0][m[0]] + R[1][m[1]] == 6: ok &= F[m] != 0
    one = [m for m in MES if R[0][m[0]] + R[1][m[1]] == 3]; zero = [m for m in MES if R[0][m[0]] + R[1][m[1]] == 0]; assert (len(one), len(zero), sum(QM[m] for m in one)) == (14, 8, 1)
    n = int(ok.sum()); row = np.arange(n); s = np.full(n, len(zero) + 3); neutral = np.zeros((n, 4 * K + 1), np.int8); charged = np.zeros((n, 8 * K + 1), np.int8)
    for m in one:
        z = F[m][ok]
        if QM[m] == 0: neutral[row, np.abs(z)] += np.sign(z)
        else: charged[row, QM[m] * z + 4 * K] += QM[m]
    s += np.abs(neutral[:, 1:]).sum(1) + np.abs(charged).sum(1); best = s.min(); return int(best), [tuple(int(x[ok][i]) for x in (a, b, e, f, k)) for i in np.where(s == best)[0]]


def main():
    labels = collections.Counter(-q for m, q in QM.items() if m != ("s", "b")); assert labels == {1: 6, -1: 6, 0: 12}
    print("conjugates of the mesons without M_sb: charges +,-,0:", labels[1], labels[-1], labels[0]); assert 5 * 4 == 20 and 3 * 4 + 19 == 31
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    least = {N: scan(N) for N in range(2, top + 1)}; print("least number of singlets, massless count:", {N: (v[0] if v[0] < 99 else None) for N, v in least.items()})
    test = {N: scan(N, True)[0] for N in ([12, 19] if top < 19 else range(5, top + 1))}; print("with the Pfaffian test:", test); assert least[12][0] == 3 and test[12] == 5 and test[19] == 4

    # the Z_12 model: spectrum of the massless count and the tachyon
    P, C = dict(u=0, c=3, d=2, s=0, b=11), dict(u=10, c=4, d=5, s=11, b=6); S = [(-1, 5), (1, 10), (0, 11)]; assert any(p == {k: P[k] for k in p} and c == C for p, c in least[12][1])
    ops = monomials(generators(S, (P, C)), lambda t: t[0] == 0 and (t[1] - 2) % 12 == 0, 5); r = .05; M = Model(ops, 3, r, {"Mbb Btcsb": r ** 2}); v = np.zeros(M.n, complex); v[M.ix["xs"]] = r; v[M.ix["ys"]] = 1 / r
    e = np.linalg.eigvalsh(M.full(v)[2]); print("Z_12 with three singlets: operators", {d: len(o) for d, o in sorted(ops.items())}, "lowest squared masses", np.round(e[:3], 6)); assert e[0] < -1e-3

    # the charges of the issue
    R = (dict(zip(FL, (1, 1, 1, 4, 1))), dict(zip(FL, (2, -1, 2, 2, -1)))); FF = (dict(zip(FL, (0, 3, -3, 3, -6))), dict(zip(FL, (2, 6, 2, -4, -3))))                       # R in thirds
    cl = {m: (QM[m], R[0][m[0]] + R[1][m[1]], FF[0][m[0]] + FF[1][m[1]]) for m in MES}; Xs = [(-q, 6 - a, -f) for m, (q, a, f) in cl.items() if m not in ACT + [("s", "b")]]; Ys = [(-q, 12 - a, -f) for q, a, f in [cl[m] for m in ACT]]
    assert len(Xs) == 21 and all(cl[m][1] == 6 for m in ACT) and all(y[1] == 6 for y in Ys)
    n2 = sum(cl[m][1] == 6 for m in MES) + sum(x[1] == 6 for x in Xs) + 3 + 1; n0 = sum(cl[m][1] == 0 for m in MES) + sum(x[1] == 0 for x in Xs) + 1 + 5; n1 = 25 + 21 + 3 + 2 + 5 - n2 - n0
    print("fields of R charge 2, 0, 1:", n2, n0, n1); assert (n2, n0, n1) == (15, 14, 27)
    r, eps = .1, .03; ok = lambda t: t[0] == 0 and t[1] == 6 and t[2] == 0
    for act in "sd":
        a = cl[("s", act)]; S = Xs + Ys + [(0, 0, -a[2]), (0, 6, a[2])]; X, Z, Y = "S25", "S26", "S%d" % (22 + "uds".index(act)); ops = monomials(generators(S, R, FF), ok, 5)
        bt = [t for t in ops[4] if t.startswith(Y + " Bt")][0]; pair = [t for t in ops[3] if set(t.split()) == {X, "Ms" + act}][0]; res = []
        for seed in (1, 2, 3):
            M = Model(ops, 26, r, {bt: eps, pair: 1., X + " " + Z: eps}, seed); v = np.zeros(M.n, complex); v[M.ix["x" + act]] = v[M.ix["y" + act]] = 1; v[M.ix[X]] = -1 / M.coefficient(X, "Ms" + act)
            v, V, e, dv = M.relax(v); moved = max(abs(v[i]) for i, f in enumerate(M.f) if f not in ("x" + act, "y" + act, X)); res.append((V / (2 * eps ** 2), e[:4], moved)); assert dv < 1e-12 and np.abs(e[:3]).max() < 1e-10 and e[3] > 1e-4 and moved < 1e-9 and abs(V / (2 * eps ** 2) - 1) < 1e-3
        print("charges of the issue, active pair %s: operators %s; V/2eps^2 = %s; lowest squared masses %s" % (act, {d: len(o) for d, o in sorted(ops.items())}, [round(float(x[0]), 6) for x in res], [["%.1e" % z for z in x[1]] for x in res][0]))

    # one-loop mass of the flat direction
    loops = [loop_ratio(*z) for z in (("1", "1", "0.005"), ("2", "1", "0.02"), ("1", "3", "0.06"), ("1", "1", "0.02", "3"), ("1", "1", "0.02", "0.4"))]; print("one-loop mass with the weakening pair over the formula without mixing, and c^3:", [(round(a, 4), round(b, 4)) for a, b in loops]); assert all(abs(a / b - 1) < .02 for a, b in loops)

    # twelve singlets
    sol = unique_R(); assert len(sol) == 1 and sol[0] == R; K = 7; least, F5 = flavour_search(R, K); first = [z for z in F5 if np.gcd.reduce(z) == 1]; print("R charges with all mesons in 0,1,2: unique; least number of singlets for flavour charges up to %d: %d, solutions up to the unit of F %d" % (K, least, len(first))); assert least == 12 and len(first) == 8 and (2, 1, 0, -1, -3) in F5
    FF = (dict(zip(FL, (2, 1, -2, 0, -1))), dict(zip(FL, (0, -3, -1, 1, 3))))
    for (p, c), two in ((R, 6), (FF, 0)): assert all(sum(p[x] for x in t) == two for t in P_SOURCES) and sum(c[x] for x in "uds") == two and sum(p.values()) + sum(c.values()) == 2 * two
    cl = {m: (QM[m], R[0][m[0]] + R[1][m[1]], FF[0][m[0]] + FF[1][m[1]]) for m in MES}; conj = lambda z: (-z[0], 6 - z[1], -z[2]); pairs = [("uu", "bd"), ("ud", "bu"), ("cu", "ds"), ("cs", "du"), ("us", "sc"), ("sb", "dd"), ("bs", "bs")]
    assert all(cl[tuple(a)] == conj(cl[tuple(b)]) for a, b in pairs); used = {tuple(x) for p in pairs for x in p}; left = [m for m in MES if m not in ACT and m not in used]; S0 = [conj(cl[m]) for m in left] + [(-q, 6, -f) for q, a, f in [cl[m] for m in ACT]]; alls = [cl[m] for m in MES] + S0
    cnt = collections.Counter(alls); light = collections.Counter([cl[m] for m in ACT] + S0[len(left):]); assert {k: v - cnt[conj(k)] for k, v in cnt.items() if conj(k) != k and v > cnt[conj(k)]} == dict(light) and (0, 6, 0) not in alls
    n2, n0, q = sum(z[1] == 6 for z in alls), sum(z[1] == 0 for z in alls) + 5, collections.Counter(z[0] for z in S0); print("twelve singlets: charges +,-,0:", q[1], q[-1], q[0], " fields of R charge 2 and 0:", n2, n0); assert (len(S0), q[1], q[-1], q[0], n2, n0) == (12, 3, 3, 6, 14, 13)
    X, Z, YS = "S13", "S14", ("S10", "S11", "S12"); r = eps = .03
    for act in "ds":
        a = cl[("s", act)]; ops = monomials(generators(S0 + [(0, 0, -a[2]), (0, 6, a[2])], R, FF), ok, 5); Y = YS["uds".index(act)]; pair = [t for t in ops[3] if set(t.split()) == {X, "Ms" + act}][0]
        # small couplings: Y_j to y_j and the mass X' Z; the coupling of X' X' to a partner is 0.1; all others are random, also those among fields of equal charges
        fix = {pair: 1., X + " " + Z: eps, [t for t in ops[4] if t.startswith(Y + " Bt")][0]: eps, [t for t in ops[3] if t.split().count(X) == 2][0]: .1}; res = []
        for seed in (1, 2):
            M = Model(ops, 14, r, fix, seed); ch = {"M%s%s" % m: cl[m][1] for m in MES}; ch.update({"S%d" % (i + 1): z[1] for i, z in enumerate(S0)}); ch.update({X: 0, Z: 6, "T": 6}); ch.update({x + j: 0 for x in "xy" for j in "uds"}); zero, two = [[i for i, f in enumerate(M.f) if ch[f] == w] for w in (0, 6)]; assert len(two) - len(zero) == 1
            v = np.zeros(M.n, complex); v[M.ix["x" + act]] = v[M.ix["y" + act]] = 1; v[M.ix[X]] = -1 / M.coefficient(X, "Ms" + act); v, V, e, dv = M.settle(v, zero, two); res.append((V / (2 * eps ** 2), e[:4])); assert dv < 1e-9 and np.abs(e[:3]).max() < 1e-10 and e[3] > 1e-9, (dv, e[:5])
        print("twelve singlets, active pair %s: operators %s; V/2eps^2 = %s; lowest squared masses %s" % (act, {d: len(o) for d, o in sorted(ops.items())}, [round(float(x[0]), 3) for x in res], [["%.1e" % z for z in x[1]] for x in res]))
    print("all assertions hold")


if __name__ == "__main__":
    main()
