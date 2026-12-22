"""Order of the normalized dipoles of three radiative lepton masses. Checks of papers/DIPOLE-ORDER.md.

Run OPENBLAS_NUM_THREADS=1 python3 scripts/dipole_order.py (a few seconds). Masses in GeV.
"""
import numpy as np

x, wx = np.polynomial.legendre.leggauss(400)
t, wt = (x + 1) / 2, wx / 2                                                                 # nodes on (0, 1)
rng = np.random.default_rng(12)


u = np.arange(-1200, 1201) * 0.05                                                          # log of s: the trapezoidal rule converges exponentially
s_nodes = np.exp(u)


def moments(q, a, b):
    """I_q = int s ds/((s+q)(s+a)(s+b)) and D = q I''/I, the mean of 2q/(s+q)^2 in the same measure."""
    scale = np.sqrt(a * b)
    s = s_nodes * scale
    w = s ** 2 / ((s + q) * (s + a) * (s + b))
    return w.sum() * 0.05, 2 * q * (w / (s + q) ** 2).sum() / w.sum()


D = lambda q, a, b: moments(q, a, b)[1]

# 1. ends of the neutral mass range: logarithmic mean of 1/a, 1/b at q -> 0, identric mean at q -> infinity
a, b = 1.3, 3.1
for q in (1e-2, 1e-3):
    small = (b - a) / np.log(b / a) / (a * b)
    print("small neutral mass, q = %.0e: D %.6f, logarithmic mean of 1/a and 1/b %.6f" % (q, D(q, a, b), small))
assert abs(D(1e-3, a, b) / small - 1) < 2e-2
for q in (1e6, 1e8):
    ell = (a * np.log(a) - b * np.log(b)) / (a - b)
    big = 2 / q * (1 - 1.5 / (np.log(q) - ell))
    print("large neutral mass, q = %.0e: D %.6e, asymptotic form %.6e" % (q, D(q, a, b), big))
    assert abs(D(q, a, b) / big - 1) < 1e-2

# 2. the order for random spectra that satisfy the three inequalities, and its failure outside
tested = 0
while tested < 4000:
    a1, b1, a2, b2 = np.sort(rng.uniform(0.2, 5, 2)).tolist() + np.sort(rng.uniform(0.2, 5, 2)).tolist()
    S1, y1, S2, y2 = a1 + b1, a1 * b1, a2 + b2, a2 * b2
    if S1 <= S2 and y1 <= y2 and S2 * y1 <= S1 * y2:
        q = 10 ** rng.uniform(-3, 3)
        assert D(q, a1, b1) > D(q, a2, b2)
        tested += 1
print("order verified for 4000 random pairs of spectra and neutral masses")
for _ in range(500):                                                                        # logarithmic slopes in a, b lie between -1 and 0; D falls with q
    a, b, q = rng.uniform(0.2, 5), rng.uniform(0.2, 5), 10 ** rng.uniform(-2, 2)
    h = 1e-4
    sa, sb = [(np.log(D(q, a * (1 + h * u), b * (1 + h * v))) - np.log(D(q, a * (1 - h * u), b * (1 - h * v)))) / (2 * h) for u, v in ((1, 0), (0, 1))]
    sq = (np.log(D(q * (1 + h), a, b)) - np.log(D(q * (1 - h), a, b))) / (2 * h)
    assert -1 < sa < 0 and -1 < sb < 0 and abs(sa + sb + sq + 1) < 1e-5 and sq < 0
print("logarithmic slopes in a and b lie between -1 and 0, D decreases with the neutral mass")

# 3. a point of the softly broken model: M = 300 GeV, common masses squared (2, 3) M^2 at the scale 10 M
M, v, alpha = 300.0, 246.0, 1 / 137.036
q, pole = M ** 2, dict(tau=1.77693, mu=0.1056583755, e=0.51099895e-3)
fam = ("tau", "mu", "e")
ml = {k: pole[k] * (1 - 3 * alpha / (2 * np.pi) * np.log(M / pole[k])) for k in fam}          # running masses at M
A, B, log = 2 * q, 3 * q, np.log(10)
kappa = 3 * log / (4 * np.pi ** 2 * v ** 2)                                                   # S_i = A + B - kappa d_i^2


def copy(d2):
    a1, b1 = A - kappa * d2 / 3, B - 2 * kappa * d2 / 3
    r = np.sqrt((a1 - b1) ** 2 + 4 * d2)
    return (a1 + b1 - r) / 2, (a1 + b1 + r) / 2


I = lambda pair_: moments(q, *pair_)[0]
def norm(d2, A_, B_):
    """C_i/C: normalization of the two scalars from the trilinear coupling, light Higgs field, zero momentum"""
    return 1 - d2 / (32 * np.pi ** 2 * v ** 2) * (1 / B_ + 2 / A_)


d = {"tau": 1.2 * q}
C = ml["tau"] / (d["tau"] * norm(d["tau"] ** 2, A, B) * I(copy(d["tau"] ** 2)))
for k in ("mu", "e"):
    x0 = 0.0
    for _ in range(60):
        x0 = ml[k] / C / norm(x0 ** 2, A, B) / I(copy(x0 ** 2))
    d[k] = x0
spec = {k: copy(d[k] ** 2) for k in fam}
S = {k: sum(spec[k]) for k in fam}
yy = {k: spec[k][0] * spec[k][1] for k in fam}
assert min(spec["tau"]) > 0 and S["tau"] < S["mu"] < S["e"] and yy["tau"] < yy["mu"] < yy["e"] and yy["tau"] * S["mu"] < yy["mu"] * S["tau"] and yy["mu"] * S["e"] < yy["e"] * S["mu"]
print("mu_tau = %.0f GeV = %.2f M, |mu_tau|^2/16 pi^2 M^2 = %.3f, S_tau/S_e = %.4f" % (d["tau"] * 2 ** .5 / v, d["tau"] * 2 ** .5 / v / M, 2 * d["tau"] ** 2 / v ** 2 / (16 * np.pi ** 2 * q), S["tau"] / S["e"]))
# the scalar spectrum alone: y_i - 2 S_i^2/9 is linear in S_i
z = {k: yy[k] - 2 * S[k] ** 2 / 9 for k in fam}
line1, line2 = (z["tau"] - z["mu"]) / (S["tau"] - S["mu"]), (z["tau"] - z["e"]) / (S["tau"] - S["e"])
print("line test of the scalar spectrum: slopes %.8f and %.8f M^2" % (line1 / q, line2 / q))
assert abs(line1 / line2 - 1) < 1e-9


c1 = line2
c0 = z["e"] - c1 * S["e"]


def muon(qq, corrected=True):
    """muon mass predicted from the spectra, the tau and electron masses and a trial neutral mass squared"""
    r = {k: 1.0 for k in fam}
    for _ in range(40):
        f = {k: (ml[k] / r[k] / moments(qq, *spec[k])[0]) ** 2 for k in ("tau", "e")}
        R = f["tau"] / f["e"]
        S0 = (R * S["e"] - S["tau"]) / (R - 1)
        if not corrected:
            break
        k0 = c1 + 4 * S0 / 9                                                                 # (2A+B)/3 + 1/kappa
        AB = c0 + S0 * k0 - 2 * S0 ** 2 / 9
        A_ = (S0 - np.sqrt(S0 ** 2 - 4 * AB)) / 2                                             # the branch A < B
        kap = 1 / (k0 - (S0 + A_) / 3)
        r = {k: norm((S0 - S[k]) / kap, A_, S0 - A_) for k in fam}
    return r["mu"] * moments(qq, *spec["mu"])[0] * np.sqrt(f["e"] * (S0 - S["mu"]) / (S0 - S["e"]))


for corrected in (True, False):
    grid = [muon(q * g, corrected) for g in (0.5, 0.8, 1.0, 1.25, 2.0)]
    assert (np.diff(grid) > 0).all()
    lo, hi = 0.3 * q, 4 * q
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if muon(mid, corrected) > ml["mu"] else (mid, hi)
    print("refit %s the scalar normalization: neutral mass %.2f GeV; predicted muon for 0.5 to 2 M^2 relative to the input: %s" % ("with" if corrected else "without", lo ** .5, np.round(np.array(grid) / ml["mu"], 5)))
    assert not corrected or abs(lo ** .5 / M - 1) < 1e-3
Y2 = 2 * 16 * np.pi ** 2 * C / M                                                             # |y_L|^2 + |y_R|^2 for equal couplings
print("Yukawa product %.4f" % (Y2 / 2))


def full(k, qn=None):
    """leading D, external flips for |y_L| = |y_R|, their bound, photon logarithm"""
    qn = qn or q
    aa, bb = spec[k]
    ext = Y2 / 2 / (16 * np.pi ** 2) * sum(wt @ (t ** 2 * (1 - t) / (m * t + qn * (1 - t))) for m in (aa, bb))
    return D(qn, aa, bb), ext, Y2 / (96 * np.pi ** 2 * aa), 4 * alpha / np.pi * np.log(M / pole[k])


phys = lambda o: o[0] * (1 - o[3]) - o[1]
out = {k: full(k) for k in fam}
for k in fam:
    lead, ext, bound, qed = out[k]
    assert 0 < ext < bound
    print("%-3s: masses %.1f %.1f, leading D M^2 = %.6f, external %.2e of it (bound %.2e), photon factor %.4f" % (k, spec[k][0] ** .5, spec[k][1] ** .5, lead * q, ext / lead, bound / lead, 1 - qed))
for a_, b_ in (("tau", "mu"), ("mu", "e")):
    L, tot = np.log(out[a_][0] / out[b_][0]), np.log(phys(out[a_]) / phys(out[b_]))
    print("ln D_%s/D_%s: leading %.6f, with photon and external corrections %.4f, allowed error of each mass %.2f percent" % (a_, b_, L, tot, 100 * tot / 8))
    assert L > 0 and tot > 0
# the point of RADIATIVE-DIPOLE.md, M = 1 TeV, cannot have common masses at 10 M
q1 = 1e6
u = 3 * log / (4 * np.pi ** 2 * v ** 2) * (1.2 * q1) ** 2
print("M = 1 TeV, d_tau = 1.2 M^2, common (2,3) M^2 at 10 M: y_tau = %.2f M^4" % ((2 - u / 3 / q1) * (3 - 2 * u / 3 / q1) - 1.44))
assert (2 - u / 3 / q1) * (3 - 2 * u / 3 / q1) - 1.44 < 0

# 4. exact scalar propagators: D is a functional of the off-diagonal propagator Delta(s), D = q I''/I with I = int s Delta(s) ds/(s+q)
logs = np.arange(-500, 501) * 0.06
snode = np.exp(logs) * q


def functional(delta):
    w = snode ** 2 * delta / (snode + q)
    return 2 * q * (w / (snode + q) ** 2).sum() / w.sum()


assert abs(functional(1 / ((snode + 2 * q) * (snode + 3 * q))) / D(q, 2 * q, 3 * q) - 1) < 1e-6


def bubble(m1, m2, cut):
    return (wt[:, None] * np.log(cut / (t[:, None] * (1 - t[:, None]) * snode + t[:, None] * m1 + (1 - t[:, None]) * m2))).sum(0)


cut, A0, B0 = 100 * q, 5.0 * q, 7.0 * q
last, free = None, None
print("softly broken S3: common masses squared %.0f and %.0f M^2 at the cutoff 10 M, trilinear couplings mu_i" % (A0 / q, B0 / q))
for mu in (0.0, 2.0, 4.0, 6.0):
    g = (mu * M) ** 2 / (16 * np.pi ** 2)
    Aeff, Beff = A0 - g * bubble(125.0 ** 2, B0, cut), B0 - 2 * g * bubble(125.0 ** 2, A0, cut)
    F = (snode + Aeff) * (snode + Beff) - (mu * M * v) ** 2 / 2
    assert F.min() > 0
    val, tree = functional(1 / F), functional(1 / ((snode + A0) * (snode + B0) - (mu * M * v) ** 2 / 2))
    if last is not None:
        low = (snode > 1e-3 * q) & (snode < cut)
        assert (np.diff((F_last / F)[low]) < 0).all() and val > last                        # Delta_heavier / Delta_lighter falls with s below the cutoff
    print("  mu = %.0f M: D M^2 = %.6f with self-energies, %.6f with mixing alone" % (mu, val * q, tree * q))
    last, F_last = val, F

# 5. a reversal: a tau copy with its own neutral mass, same charged spectra
for name, value in (("leading order", lambda k, r: D(q * r, *spec[k])), ("with photon and external corrections", lambda k, r: phys(full(k, q * r)))):
    lo, hi = 1.0, 9.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value("tau", mid) > value("mu", 1.0) else (lo, mid)
    print("reversal of tau and muon, %s: neutral mass of the tau copy above %.1f GeV (%.1f percent heavier)" % (name, M * lo ** .5, 100 * (lo ** .5 - 1)))
need = (out["tau"][0] - out["mu"][0]) / ((out["tau"][1] - out["mu"][1]) / Y2)
print("external flips alone reverse it for |y_L|^2 + |y_R|^2 above %.0f" % need)
print("all assertions hold")
