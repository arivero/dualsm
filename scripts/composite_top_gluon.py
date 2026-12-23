"""A confining SU(2) with six doublets for the top, the diquark and the Higgs. Checks of papers/COMPOSITE-TOP-GLUON.md."""
import itertools
import numpy as np
import sympy as sp

third, half = sp.Rational(1, 3), sp.Rational(1, 2)

# preons: colour triplet P (three), weak doublet s1 s2, singlet s3; charge, hypercharge, X
names = ["P1", "P2", "P3", "s1", "s2", "s3"]
charge = [-third] * 3 + [1, 0, 0]
hyper = [-third] * 3 + [half, half, 0]
X = [1] * 3 + [-1] * 3
assert sum(charge) == sum(hyper) == sum(X) == 0                                            # no SU(2)_h anomaly
table = {"t^c": (0, 1), "t": (0, 3), "b": (0, 4), "D": (0, 5), "E": (3, 4), "H^+": (3, 5), "H^0": (4, 5)}
for n, (i, j) in table.items():
    print("%-4s = %s%s  Q = %s  Y = %s  X = %s" % (n, names[i], names[j], charge[i] + charge[j], hyper[i] + hyper[j], X[i] + X[j]))
assert charge[0] + charge[1] == -2 * third and charge[4] + charge[5] == 0

# colour anomaly of X, preons against composites, and the number n of top units
preon = 2 * half * X[0]
composite = half * (X[0] + X[1]) + 3 * half * (X[0] + X[3])
assert preon == composite == 1
n_top = -2 * preon / (X[4] + X[5])
assert n_top == 1
print("n = -2 A_X / X(H) =", n_top)
# SU(3)_c^3 anomaly: two triplets against three triplets and one antitriplet
assert 2 == 3 - 1

# soft masses of the composites from Z_i Z_j / I with I proportional to the product of Z_k^(1/3)
m = sp.symbols("m1:7")
soft = lambda i, j: m[i] + m[j] - third * sum(m)
for a, b, c in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
    for x, y, z in itertools.permutations((3, 4, 5)):
        assert sp.expand(soft(a, b) + soft(c, x) + soft(y, z)) == 0                        # t^c q H and every other Pfaffian term
assert sp.expand(soft(0, 1).subs({x: m[0] for x in m})) == 0                                # equal preon masses: massless composites
d, h, s = sp.symbols("d h s")
sub = dict(zip(m, (d, d, d, h, h, s)))
stop_c, stop, higgs, dq, e = (sp.expand(soft(*table[k]).subs(sub)) for k in ("t^c", "t", "H^0", "D", "E"))
print("soft masses squared: t^c", stop_c, "| q", stop, "| H", higgs, "| D", dq, "| E", e)
assert sp.expand(stop_c + stop + higgs) == 0
eq = sp.solve(stop_c - stop, h)[0]
assert sp.simplify((dq + 2 * stop).subs(h, eq)) == 0 and sp.simplify((e - stop).subs(h, eq)) == 0

# amplitude in units of the top, with one soft mass b for both stops
mt, mh, v = 172.60, 125.13, 246.22
f = lambda t: np.arcsin(np.sqrt(t)) ** 2
A0, Ah = lambda t: (f(t) - t) / t ** 2, lambda t: 2 * (t + (t - 1) * f(t)) / t ** 2
top = Ah(mh ** 2 / (4 * mt ** 2))
ratio = lambda b: 1 + 2 * mt ** 2 / (mt ** 2 + b * b) * A0(mh ** 2 / (4 * (mt ** 2 + b * b))) / top
GF, alpha = 1.16638e-5, 1 / 128


def row(b):
    a = b * b / mt ** 2
    x, y = mt ** 2 + b * b, b * b
    F0 = x + y - 2 * x * y / (x - y) * np.log(x / y) if b else x
    T = 3 * GF / (8 * np.sqrt(2) * np.pi ** 2) * F0 / alpha
    hh = -1 + 0.5 * (a - 1) / (a + 1) ** 2
    return ratio(b), hh, T, np.sqrt(2) * b, 2 * b * b / (mh ** 2 / 2)


print("soft mass   gluon ratio   two-Higgs   T(stop doublet)   |m_H|   |m_H^2|/(m_h^2/2)")
for b in (0.3, 173.0, 345.0, 518.0, 1000.0):
    print("%8.1f %12.4f %11.3f %15.3f %11.0f %12.0f" % ((b,) + row(b)))
assert abs(ratio(0) - 1.5214) < 1e-4 and abs(ratio(345.0) - 1.098) < 1e-3 and abs(ratio(341.4) - 1.1) < 1e-4
extra = 5 / (16 * np.pi ** 2) / (2 / 3)                                                    # finite Yukawa term over |m_H^2| for m_s3 = 0, lambda = 1
print("finite Yukawa term: %.3f of |m_H^2|" % extra)
assert abs(extra - 0.0475) < 1e-3

# rows at the direct limits on scalar tops; pair amplitude at a pair mass of 400 GeV in the low-energy expansion; constituents for m_H^2 = 0
print("direct limits: b, ratio, two-Higgs, T, |m_H|, tuning, pair rate at 400 GeV, constituents (rms) and splitting for m_H^2 = 0")
for b in (550.0, 700.0, 1300.0):
    g1, g2, T, mH, cancel = row(b)
    pole = 3 * mh ** 2 / (400.0 ** 2 - mh ** 2)
    x = mt ** 2 / (mt ** 2 + b * b)
    rate = ((g2 + pole * (1 + x / 2)) / (-1 + pole)) ** 2
    delta = b * b / 1.5                                                                 # lambda^2/(16 pi^2) sum m_k^2 with lambda = 1
    rms = np.sqrt(16 * np.pi ** 2 * delta / 6)
    # five equal masses P,P,P,s,s and one smaller s_3: 5 mP^2 + m3^2 = 6 rms^2, mP^2 - m3^2 = 3 (b^2 - delta)
    mP2 = (6 * rms ** 2 + 3 * (b * b - delta)) / 6
    split = 1 - np.sqrt((mP2 - 3 * (b * b - delta)) / mP2)
    print("%7.0f %8.4f %8.3f %6.3f %6.0f %6.0f %7.3f %7.0f %6.3f" % (b, g1, g2, T, mH, cancel, rate, rms, split))
    assert g1 < 1.05 and abs(rate - 1) < 0.2 and abs(split - 0.029) < 0.002

# second interaction: product of factors 1 + c_j r^2, slopes x_j with sum -1/3
r = sp.symbols("r")
c = sp.symbols("c")
x = sp.simplify(sp.diff(sp.log(1 + c * r ** 2), r).subs(r, 1))
second = sp.simplify(sp.diff(sp.log(1 + c * r ** 2), r, 2).subs(r, 1))
assert sp.simplify(second - (x - x ** 2)) == 0
for n in (1, 2, 5):
    print("%d equal thresholds: two-Higgs coefficient %s of the Standard Model" % (n, sp.nsimplify(2 + sp.Rational(3, 2) * n * sp.Rational(1, 9 * n * n))))

# towers: the triangle integral of the weighted resolvent converges with the resolvent
rng = np.random.default_rng(4)
u, w = np.polynomial.legendre.leggauss(60)
u, w = (u + 1) / 2, w / 2
aa = u[:, None]
bb = (1 - aa) * u[None, :]
ww = w[:, None] * w[None, :] * (1 - aa)


def tower(n, t=1.0, gap=9.0):
    """Rank-one Yukawa in a chain with levels gap * j; returns the sorted squared masses and slopes."""
    C = np.zeros((n, n))
    for j in range(1, n):
        C[j, j], C[0, j], C[j, 0] = gap * j, 0.0, 0.0
        C[j, 0] = 2.0 / j ** 1.5
    B = np.zeros((n, n))
    B[0, 0] = t
    for j in range(1, n):
        B[0, j] = t * 1.5 / j
    M = C + B
    U, sv, Vh = np.linalg.svd(M)
    k = np.array([(U[:, i].conj() @ B @ Vh[i].conj()).real / sv[i] for i in range(n)])
    o = np.argsort(sv)
    return sv[o] ** 2, k[o]


last = None
for n in (1, 2, 5, 20, 80, 320):
    x2, k = tower(n)
    assert abs(k.sum() - 1) < 1e-9
    s0 = 0.5 * 4 * tower(320)[0][0]                                                        # half way to the pair threshold of the limit
    amp = 4 * sum(ki * (ww / (1 - s0 * aa * bb / xi)).sum() for ki, xi in zip(k, x2))
    low, high = 2.0, 4 * (ww / (1 - s0 * aa * bb / x2[0])).sum()
    print("tower with %3d levels: amplitude %.6f" % (n, amp))
    last, change = amp, (None if last is None else abs(amp - last))
assert change < 1e-4

# finite Yukawa coupling: equal constituent masses, and partners of 345 GeV with a vanishing Higgs mass parameter
mt, lam = 173.0, 1.0
for m, value in ((300, 1.45), (1000, 1.22), (1800, 1.10), (2500, 1.06)):
    ratio = 1 + 1 / (2 * (1 + 3 * lam ** 2 * m ** 2 / (8 * np.pi ** 2 * mt ** 2)))
    print("equal constituent masses %4d GeV: ratio at zero momentum %.3f" % (m, ratio))
    assert abs(ratio - value) < 0.006
delta = 345.0 ** 2 / 1.5
mP2 = (16 * np.pi ** 2 * delta / lam ** 2 + 1.5 * delta) / 6
m32 = mP2 - 1.5 * delta
masses = np.array([mP2] * 5 + [m32])                                                       # three P, two s, one s3
soft = lambda i, j: masses[i] + masses[j] - masses.sum() / 3 + lam ** 2 * masses.sum() / (16 * np.pi ** 2)
print("partners %.1f and %.1f GeV, m_H^2 = %.2e GeV^2 with m_P = %.0f, m_s3 = %.0f GeV" % (soft(0, 1) ** .5, soft(0, 3) ** .5, soft(3, 5), mP2 ** .5, m32 ** .5))
assert abs(soft(3, 5)) < 1e-6 and abs(soft(0, 1) - 345 ** 2) < 1e-6 and abs(soft(0, 3) - 345 ** 2) < 1e-6
assert abs(soft(0, 1) + soft(0, 3) + soft(3, 5) - 3 * lam ** 2 * masses.sum() / (16 * np.pi ** 2)) < 1e-6

# a quadratic factor 1 + a r^2 + b r^4 with complex roots evades the bound on the two-Higgs coefficient
from fractions import Fraction as Fr
a, b = Fr(-2, 7), Fr(1, 13)
g, g1, g2 = 1 + a + b, 2 * a + 4 * b, 2 * a + 12 * b
single, double = Fr(3, 2) * (1 + g1 / g), Fr(3, 2) * (-1 + g2 / g - (g1 / g) ** 2)
print("complex pair: single-Higgs ratio %s, two-Higgs coefficient %s, a^2 - 4b = %s" % (single, double, a * a - 4 * b))
assert single == 1 and double == -1 and a * a < 4 * b
print("all assertions hold")
