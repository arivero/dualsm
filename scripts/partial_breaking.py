"""Ward matrix of N = 2 abelian vector multiplets with electric and magnetic Fayet-Iliopoulos triplets. Checks of papers/PARTIAL-BREAKING.md."""
import numpy as np

sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
rng = np.random.default_rng(8)
dot = lambda v: np.einsum("i,iab->ab", v, sig)


def ward(tau, e, m):
    """W = (1/2) S^I Im(tau)_IJ S^J+ with S = Y.sigma, Y = Im(tau)^-1 (e + conj(tau) m); e, m have shape (n, 3)."""
    Y = np.linalg.solve(tau.imag, e + tau.conj() @ m)
    S = np.einsum("Ix,xab->Iab", Y, sig)
    return np.einsum("Iab,IJ,Jcb->ac", S, tau.imag, S.conj()) / 2


# 1. W = V - C.sigma with C = sum e_I x m^I, for any period matrix
for _ in range(500):
    n = rng.integers(1, 5)
    a, b = rng.normal(size=(n, n)), rng.normal(size=(n, n))
    tau = a + a.T + 1j * (b @ b.T + 0.1 * np.eye(n))
    e, m = rng.normal(size=(n, 3)), rng.normal(size=(n, 3))
    W = ward(tau, e, m)
    C = np.cross(e, m).sum(0)
    V = np.trace(W).real / 2
    assert np.allclose(W, V * np.eye(2) - dot(C)) and V >= np.linalg.norm(C) - 1e-9
    axis = rng.normal(size=3)
    W = ward(tau, np.outer(rng.normal(size=n), axis), np.outer(rng.normal(size=n), axis))      # triplets fixed by a rotation of the supercharges
    assert np.allclose(W, np.trace(W) / 2 * np.eye(2))
print("W = V - (sum e x m).sigma for 500 random period matrices; parallel triplets give W proportional to one")


# 2. stationary vacuum of one multiplet with tau(X) = tau0 + g X
def vacuum(e, m):
    t = -(e @ m) / (m @ m) + 1j * np.linalg.norm(np.cross(e, m)) / (m @ m)
    return t


for _ in range(100):
    e, m = rng.normal(size=3), rng.normal(size=3)
    t, V = vacuum(e, m), lambda t: np.trace(ward(np.array([[t]]), e[None], m[None])).real / 2
    c = np.linalg.norm(np.cross(e, m))
    w = np.linalg.eigvalsh(ward(np.array([[t]]), e[None], m[None]))
    assert abs(V(t) - c) < 1e-9 and np.allclose(w, [0, 2 * c], atol=1e-9)
    h = 1e-4 * abs(t.imag)
    assert abs(V(t + h) - V(t - h)) / h < 1e-3 * (1 + c / abs(t.imag)) and min(V(t + h), V(t - h), V(t + 1j * h), V(t - 1j * h)) >= V(t)
print("one multiplet: minimum V = |e x m|, eigenvalues of W: 0 and 2 |e x m|")

# 3. two blocks whose vectors c_I = e_I x m^I enclose a small angle
for angle in (0.3, 0.1, 0.03):
    c1, c2 = 1.0, 2.5
    e = np.array([[1.0, 0, 0], [1.0, 0, 0]])
    m = np.array([[0.3, c1, 0], [-0.7, c2 * np.cos(angle), c2 * np.sin(angle)]])
    tau = np.diag([vacuum(e[0], m[0]), vacuum(e[1], m[1])])
    w = np.linalg.eigvalsh(ward(tau, e, m))
    law = c1 * c2 * angle ** 2 / (4 * (c1 + c2) ** 2)
    print("angle %.2f: ratio of the two eigenvalues %.3e, small-angle formula %.3e" % (angle, w[0] / w[1], law))
    assert abs(w[0] / w[1] / law - 1) < 0.05
    # the two fermions with a shift are the massless partners of the two photons; their shifts span both supercharges
    Y = np.linalg.solve(tau.imag, e + tau.conj() @ m)
    rank = [np.linalg.matrix_rank(dot(y), tol=1e-9) for y in Y]
    assert rank == [1, 1]

# 3b. two vector multiplets of charge +-1: C along the axis, one supersymmetry unbroken, charge conserved
x, y, z = np.eye(3)
e, m = np.array([x, y]), np.array([y, -x])
w = np.linalg.eigvalsh(ward(1j * np.eye(2), e, m))
low = min(np.trace(ward((a + 1j * b) * np.eye(2), e, m)).real / 2 for a in np.linspace(-1, 1, 41) for b in np.linspace(0.2, 3, 57))
for a in (0.3, 1.1):
    r = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    R = np.eye(3); R[:2, :2] = r
    assert np.allclose(r @ e @ R.T, e) and np.allclose(r @ m @ R.T, m)
print("charged pair: C = %s, eigenvalues of W %s, smallest V on a grid of tau: %.3f" % (np.cross(e, m).sum(0), np.round(w, 12), low))
assert np.allclose(w, [0, 4]) and abs(low - 2) < 1e-9

# 3c. first-order lifting: exact diagonalization of the 2 x 2 fermion problem against formula (3) and its small-angle limit
c1, c2, th, m1, m2 = 1.0, 2.5, 0.02, 0.7e-3, 0.3e-3
spinor = lambda t: np.array([np.cos(t / 2), np.sin(t / 2)])                                 # unit spinor along a direction at angle t
f = np.array([np.sqrt(2 * c1) * spinor(0.0), np.sqrt(2 * c2) * spinor(th)])                # rows: massless gaugino of each multiplet
W = f.T @ f
lam, u = np.linalg.eigh(W)
root = u @ np.diag(lam ** -0.5) @ u.T
M = root.T @ f.T @ np.diag([m1, m2]) @ f @ root
M22 = u[:, 0] @ M @ u[:, 0]
vals = np.sort(np.abs(np.linalg.eigvalsh((M + M.T) / 2)))
C = np.array([[c1, 0.0], [c2 * np.cos(th), c2 * np.sin(th)]]); tot = C.sum(0)
phi = [np.arccos(np.clip(c @ tot / np.linalg.norm(c) / np.linalg.norm(tot), -1, 1)) for c in C]
res = np.sqrt(2 * np.array([c1, c2])) * np.abs(np.sin(np.array(phi) / 2))
print("lifting: masses %s, residues in the second current %s, closed form %s" % (vals, np.abs(f @ u[:, 0]), res))
assert np.allclose(vals, sorted([m1, m2])) and np.allclose(np.abs(f @ u[:, 0]), res, rtol=1e-6)
print("lifting: M_22 = %.6e, closed form %.6e" % (M22, (c2 * m1 + c1 * m2) / (c1 + c2)))
assert abs(M22 / ((c2 * m1 + c1 * m2) / (c1 + c2)) - 1) < 1e-3

# 4. weights of the bilinear that mixes the two neutral charges
QB, QL = np.array([-1, 0]), np.array([0, 1])
mix = QL - QB
print("Q_B^+ Q_L carries (dB, dL) =", mix, " B - L:", mix[0] - mix[1], " electric charge 0")
assert tuple(mix) == (1, 1)

# 5. R symmetry of the confining parent USp(12) with 16 fundamentals: unknowns r_U, r_D, r_E
from fractions import Fraction as F
from itertools import combinations
anomaly = lambda r: 7 + F(1, 2) * (6 * (r[0] - 1) + 9 * (r[1] - 1) + (r[2] - 1))
coupling = lambda r: 2 * r[0] + r[1] + r[2] - 2
family = lambda s: (-2 * s, s, 2 + 3 * s)
assert all(anomaly(family(F(k, 3))) == coupling(family(F(k, 3))) == 0 for k in range(-3, 4))
assert np.linalg.matrix_rank([[6, 9, 1], [2, 1, 1]]) == 2                   # two conditions, one free parameter
assert [3 * F(-2, 3), 3 * F(1, 3), 3 * F(1)] == [-2, 1, 3]                  # the free direction is -3 times the electric charge
for n in (1, 2, 5):                                                          # gauginos -1, hyperinos 1/2 +- f
    for f in (F(1, 2), F(-1, 2)):
        charges = [F(-1)] * n + [F(1, 2) + f, F(1, 2) - f] * n
        assert sum(charges) == 0 and sum(q ** 3 for q in charges) == 0
assert all((F(1, 2) + f) ** 3 + (F(1, 2) - f) ** 3 == F(1, 4) + 3 * f ** 2 for f in (F(0), F(1, 3), F(3, 2)))
r, spin = dict(zip("UDE", family(0))), {0: F(1, 2), 1: F(-1, 2), 2: F(0), None: F(0)}
fields = [("U", c) for _ in range(2) for c in range(3)] + [("D", c) for _ in range(3) for c in range(3)] + [("E", None)]
constituents = 12 * sum(spin[c] ** 2 * (r[k] - 1) for k, c in fields)
mesons = sum((spin[a[1]] + spin[b[1]]) ** 2 * (r[a[0]] + r[b[0]] - 1) for a, b in combinations(fields, 2))
exotic = 3 * F(1, 2) * (0 - 1) + 3 * F(1, 2) * (2 - 1)                      # the pair S, T has no elementary partner
elementary = -(mesons - exotic)
print("parent: fermion charges of L", {k: v - 1 for k, v in r.items()}, "; colour anomaly constituents %s, mesons %s, elementary %s, gluino 3"
      % (constituents, mesons, elementary))
assert constituents == mesons == -30 and elementary == 30
print("all assertions hold")
