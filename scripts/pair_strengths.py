"""Weak strength of bound quark pairs with parity-invariant binding. Checks of papers/CHARGE-FOUR-THIRDS-STRENGTH.md.

Run OPENBLAS_NUM_THREADS=1 python3 scripts/pair_strengths.py (a few seconds).
Unit: a left-handed up quark has the lowering strength one. Flavours u c t d s b, chiralities L R.
"""
import itertools

import numpy as np

rng = np.random.default_rng(13)


def unitary(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / abs(np.diag(r)))


V = unitary(3)
one = lambda n: np.eye(n)

# 1. a random parity-invariant binding law: two quarks, each with flavour, chirality and two orbital modes of opposite parity
nf, nr = 6, 2
n = nf * 2 * nr
lab = list(itertools.product(range(nf), range(2), range(nr)))                               # flavour, chirality, orbital
down = np.zeros((nf, nf), complex)
down[3:, :3] = V.conj().T                                                                  # u_i -> sum_j V_ij^* d_j
t = np.kron(np.kron(down, np.diag([1, 0])), one(nr))                                        # acts on left-handed quarks
par = np.kron(np.kron(one(nf), np.array([[0, 1], [1, 0]])), np.diag([1, -1]))
pairs = [(a, b) for a in range(n) for b in range(a, n)]
E = np.zeros((n * n, len(pairs)))
for c, (a, b) in enumerate(pairs):
    if a == b:
        E[a * n + a, c] = 1
    else:
        E[a * n + b, c] = E[b * n + a, c] = 2 ** -0.5
lift = lambda x: E.T @ (np.kron(x, one(n)) + np.kron(one(n), x)) @ E
Tm, Par = lift(t), E.T @ np.kron(par, par) @ E
Tp = Tm.conj().T
content = np.array([sorted((lab[a][0], lab[b][0])) for a, b in pairs])
G = rng.normal(size=(len(pairs),) * 2) + 1j * rng.normal(size=(len(pairs),) * 2)
G = G + G.conj().T
G = (G + Par @ G @ Par) / 2
same = (content[:, None, :] == content[None, :, :]).all(2)                                  # strong forces conserve every flavour
H = np.where(same, G, 0)
assert np.allclose(H @ Par, Par @ H)
num = lambda fl: ((content == fl[0]).any(1) if fl[0] != fl[1] else (content == fl[0]).all(1)) & ((content == fl[1]).any(1))
for name, fl, sign in (("uu", (0, 0), 1), ("uc", (0, 1), 1), ("cc", (1, 1), 1), ("dd", (3, 3), -1), ("ds", (3, 4), -1), ("bb", (5, 5), -1), ("ud", (0, 3), 0)):
    idx = np.where(num(fl))[0]
    e, v = np.linalg.eigh(H[np.ix_(idx, idx)])
    psi = np.zeros((len(pairs), len(idx)), complex)
    psi[idx] = v
    p = np.einsum("ij,ij->j", psi.conj(), Par @ psi).real
    assert np.allclose(abs(p), 1)
    lo, up = Tm @ psi, Tp @ psi
    even = lambda x: (abs((x + (Par @ x) * p) / 2) ** 2).sum(0)
    odd = lambda x: (abs((x - (Par @ x) * p) / 2) ** 2).sum(0)
    diff = (abs(lo) ** 2).sum(0) - (abs(up) ** 2).sum(0)
    assert np.allclose(diff, sign) and np.allclose(even(lo) - even(up), sign / 2) and np.allclose(odd(lo) - odd(up), sign / 2)
    if sign == 1:
        assert np.allclose(even(lo), 0.5) and np.allclose(odd(lo), 0.5) and np.allclose(up, 0)
        t3 = psi.conj().T @ (Tp @ Tm - Tm @ Tp) @ psi / 2
        assert np.allclose(np.diag(t3), 0.5)
print("random parity-invariant binding: every charge 4/3 level has lowering strength 1, half to each parity; charge -2/3 has raising strength 1; ud has zero difference")

# 2. sector sums for flavour-independent wave functions, with and without the top
L = [0, 1, 2, 3, 4, 5]


def sym(labels):
    out = []
    for i, a in enumerate(labels):
        for b in labels[i:]:
            x = np.zeros((6, 6), complex)
            x[a, b] += 1
            x[b, a] += 1
            out.append(x / np.linalg.norm(x))
    return out


act = lambda d, x: d @ x + x @ d.T
norm = lambda x: (abs(x) ** 2).sum()
raise_ = down.conj().T
keep = lambda x, top: x if top else np.where(np.add.outer(np.arange(6) == 2, np.arange(6) == 2), 0, x)
dd = [sum(norm(keep(act(raise_, x), top)) for x in sym([3, 4, 5])) / 2 for top in (True, False)]
uu = [sum(norm(keep(act(down, x), top)) for x in sym([0, 1])) / 2 for top in (True, False)]
mes = []
for top in (True, False):
    tot = 0
    for i in (0, 1):
        for j in (3, 4, 5):
            x = np.zeros((6, 6), complex)
            x[i, j] = 1                                                                    # u_i dbar_j
            tot += norm(keep(down @ x - x @ down, top)) / 2
    mes.append(tot)
print("strengths dd, uu, charged mesons: with top %.3f %.3f %.3f, without top %.3f %.3f %.3f" % (dd[0], uu[0], mes[0], dd[1], uu[1], mes[1]))
assert np.allclose([dd[0], uu[0], mes[0]], [6, 3, 6]) and np.allclose([dd[1], uu[1], mes[1]], [4, 3, 5])

# 3. complete weak pairs of X_2 = 2 doublets + 2 up singlets + 4 down singlets: copies under the flavour group U(2) x U(2) x U(4)
p_, u_, d_ = 2, 2, 4
copies = {"3_2": [p_ * (p_ + 1) // 2], "1_2": [p_ * (p_ - 1) // 2, u_ * d_], "2_5": [p_ * u_], "2_-1": [p_ * d_], "1_8": [u_ * (u_ + 1) // 2], "1_-4": [d_ * (d_ + 1) // 2]}
chosen = {"3_2": 0, "1_2": 3, "2_5": 0, "2_-1": 3, "1_8": 3, "1_-4": 3}
ok = {k: chosen[k] in {sum(s) for r in range(len(c) + 1) for s in itertools.combinations(c, r)} for k, c in copies.items()}
print("irreducible flavour copies", copies, "selected", chosen, "possible with full flavour symmetry:", ok)
assert not ok["2_-1"] and not ok["1_-4"] and not ok["1_2"] and ok["1_8"]
print("all assertions hold")
