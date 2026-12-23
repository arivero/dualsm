"""One supercurrent, a gluon probe and a lepton probe: closed-form odd strengths with soft masses. Checks of papers/ONE-CURRENT-TWO-PROBES.md.

Run OPENBLAS_NUM_THREADS=1 python3 scripts/one_current_two_probes.py (a few seconds).
Every check uses explicit Fock-space matrices for one pair of modes with momenta k and -k.
"""
import numpy as np


def ladder(n):
    return np.diag(np.sqrt(np.arange(1, n)), 1)


def kron(*ms):
    out = np.eye(1)
    for m in ms:
        out = np.kron(out, m)
    return out


f, par, one2 = np.array([[0.0, 1], [0, 0]]), np.diag([1.0, -1]), np.eye(2)


def ground(H):
    e, v = np.linalg.eigh(H)
    return e[0], v[:, 0]


def strengths(Q, H, vac, state):
    """odd strength of a one-particle state, vacuum subtracted: {energy difference: weight}, both operator orders"""
    e, v = np.linalg.eigh(H)
    Ea, E0 = (state.conj() @ H @ state).real, (vac.conj() @ H @ vac).real
    out = {}
    for s, base, sign in ((state, Ea, 1.0), (vac, E0, -1.0)):
        for op in (Q, Q.conj().T):
            amp = np.abs(v.conj().T @ (op @ s)) ** 2
            for x, w in zip(e - base, amp):
                if w > 1e-9:
                    out[round(x, 6)] = out.get(round(x, 6), 0.0) + sign * w
    return {x: w for x, w in out.items() if abs(w) > 1e-7}


# 1. gluon probe: one helicity a(k) of the gluon, gluino modes of momenta k and -k with a Majorana mass m
#    Q = sqrt(2k) a^+ l, with l the massless gluino mode. The mass term pairs l(k) and l(-k).
print("gluon probe: momentum k, gluino mass m")
nb = 6
for k, m in ((1.0, 0.5), (1.0, 2.0), (0.3, 1.0)):
    a = kron(ladder(nb), one2, one2)
    l1, l2 = kron(np.eye(nb), f, one2), kron(np.eye(nb), par, f)
    H = k * (a.T @ a + l1.T @ l1 + l2.T @ l2) + m * (l1.T @ l2.T + l2 @ l1)
    Q = np.sqrt(2 * k) * a.T @ l1
    E0, vac = ground(H + 50 * a.T @ a)
    glu = a.T @ vac
    got = strengths(Q, H, vac, glu)
    E = np.hypot(k, m)
    want = {round(E - k, 6): k * (1 + k / E), round(E + k, 6): k * (1 - k / E)}
    assert set(got) == set(want) and all(abs(got[x] - want[x]) < 1e-9 for x in want)
    total, div = sum(got.values()), sum(x ** 2 * w for x, w in got.items())
    print("  k = %.1f, m = %.1f: gluino channel %.4f, pair channel %.4f, sum %.6f = 2k, divergence %.6f = 2 k m^2" % (k, m, want[round(E - k, 6)], want[round(E + k, 6)], total, div))
    assert abs(total - 2 * k) < 1e-9 and abs(div - 2 * k * m ** 2) < 1e-5

# 2. lepton probe: massless lepton mode l(k), scalar modes A(k) and B(-k) with a soft mass M
#    in terms of the massless scalar modes c, d the charge is sqrt(2k) c^+ l and H = k c^+c + k d^+d + M^2/(2k) (c + d^+)(c^+ + d)
print("lepton probe: momentum k, scalar mass M")
nb = 26
for k, M in ((1.0, 0.5), (1.0, 1.0), (0.5, 0.6)):
    w = np.hypot(k, M)
    x, y = (k + w) / (2 * np.sqrt(k * w)), (k - w) / (2 * np.sqrt(k * w))                     # c = x A + y B^+, d = x B + y A^+
    A, B = np.kron(ladder(nb), np.eye(nb)), np.kron(np.eye(nb), ladder(nb))
    c, dd = x * A + y * B.T, x * B + y * A.T
    keep = np.add.outer(np.arange(nb), np.arange(nb)).ravel() < 12                              # low occupation: the truncation is exact there
    H_direct = k * (c.T @ c + dd.T @ dd) + M ** 2 / (2 * k) * (c + dd.T) @ (c.T + dd)
    H_diag = w * (A.T @ A + B.T @ B)
    diff = (H_direct - H_diag)[np.ix_(keep, keep)]
    assert abs(diff - diff[0, 0] * np.eye(keep.sum())).max() < 1e-9
    H = np.kron(H_diag, one2) + k * np.kron(np.eye(nb ** 2), f.T @ f)
    Q = np.sqrt(2 * k) * np.kron(c.T, f)
    vac = np.zeros(2 * nb ** 2); vac[0] = 1
    lep = np.kron(np.eye(nb ** 2), f.T) @ vac
    got = {}
    for s, base, sign in ((lep, k, 1.0), (vac, 0.0, -1.0)):
        for op in (Q, Q.T):
            amp = (op @ s) ** 2
            for z, u in zip(np.diag(H) - base, amp):
                if u > 1e-12:
                    got[round(z, 6)] = got.get(round(z, 6), 0.0) + sign * u
    want = {round(w - k, 6): (w + k) ** 2 / (2 * w), round(w + k, 6): -(w - k) ** 2 / (2 * w)}
    assert set(got) == set(want) and all(abs(got[z] - want[z]) < 1e-9 for z in want)
    print("  k = %.1f, M = %.1f: partner channel %.4f, blocked pair %.4f, sum %.6f = 2k, divergence %.1e" % (k, M, want[round(w - k, 6)], want[round(w + k, 6)], sum(got.values()), sum(z ** 2 * u for z, u in got.items())))
    assert abs(sum(got.values()) - 2 * k) < 1e-9 and abs(sum(z ** 2 * u for z, u in got.items())) < 1e-5

# sum rule (5): E + k minus the soft-mass derivative of the energy, checked on a massive gluino; glueball and pion numbers
for k, m in ((0.7, 1.9), (1.0, 0.3), (2.0, 5.0)):
    E = np.sqrt(k * k + m * m)
    channel, step = 2 * k * np.cos(0.5 * np.arccos(k / E)) ** 2, 1e-6
    derivative = m * (np.sqrt(k * k + (m + step) ** 2) - np.sqrt(k * k + (m - step) ** 2)) / (2 * step)
    assert abs(channel - (E + k - derivative)) < 1e-8
for N in (2, 3, 5):
    assert abs(1 - (2 * N / 3) / (11 * N / 3) - 9 / 11) < 1e-12              # Lambda_L^(11N/3) ~ m^(2N/3) Lambda^(3N)
G_pi = 0.0922 * 0.13957 ** 2 / 6.9e-3
print("sum rule: massive gluino, glueball 9/11; G_pi = %.3f GeV^2, residue of pi- for y = 1, M = 1 TeV: %.1e" % (G_pi, G_pi ** 2 / 2 / 1e12))
print("all assertions hold")
