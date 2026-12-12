"""Exact finite checks for the weak-weight count and inclusive current test.

Run with Python 3 and SymPy. Integers (y,t) mean (6Y_SM, 2T3).
A weight is a label, with no colour multiplicity or Lorentz projection.
"""
from collections import Counter
from itertools import combinations_with_replacement, product
from sympy import I, Matrix, Rational, eye, kronecker_product, sqrt, zeros


def weights(p, u, d):
    return [(1, 1)]*p + [(1, -1)]*(6-d) + [(4, 0)]*u + [(-2, 0)]*d


def negative(w):
    return [(-a, -b) for a, b in w]


def symmetric(w):
    return Counter((a+c, b+e) for (a, b), (c, e)
                   in combinations_with_replacement(w, 2))


def opposite(w):
    return Counter((a-c, b-e) for (a, b), (c, e) in product(w, w))


def chars(h):
    """Peel SU(2) characters independently at each weak hypercharge."""
    h = +h
    counts = Counter()
    while h:
        y, t = max(h, key=lambda a: a[1])
        if t < 0:
            raise ValueError("unmatched negative weight")
        n = h[y, t]
        for j in range(-t, t+1, 2):
            h[y, j] -= n
            if h[y, j] < 0:
                raise ValueError("incomplete weak representation")
        h = +h
        counts[y, t+1] += n
    return counts


def counts():
    # Order of the rows of the handwritten combinations table, post 94.
    w = [(1, 1), (-1, -1), (1, -1), (-1, 1),
         (2, 0), (-2, 0), (4, 0), (-4, 0)]
    n = [2, 2, 3, 3, 3, 3, 2, 2]
    triangle = Counter()
    for i, j in combinations_with_replacement(range(len(w)), 2):
        triangle[w[i][0]+w[j][0], w[i][1]+w[j][1]] += (
            n[i]*n[j] if i != j else n[i]*(n[i]+1)//2)
    raw = weights(2, 2, 3)
    assert triangle == symmetric(raw+negative(raw))
    assert triangle == symmetric(raw)+symmetric(negative(raw))+opposite(raw)
    assert triangle == Counter({
        (0, 0): 26, (0, 2): 6, (0, -2): 6,
        (1, 1): 9, (-1, -1): 9, (1, -1): 6, (-1, 1): 6,
        (2, 0): 12, (-2, 0): 12, (2, 2): 3, (-2, -2): 3,
        (2, -2): 6, (-2, 2): 6, (3, 1): 12, (-3, -1): 12,
        (3, -1): 13, (-3, 1): 13, (4, 0): 6, (-4, 0): 6,
        (5, 1): 4, (-5, -1): 4, (5, -1): 6, (-5, 1): 6,
        (6, 0): 6, (-6, 0): 6, (8, 0): 3, (-8, 0): 3})
    electric = [+1]*3+[-1]*3+[+2]*2+[-2]*2   # 3Q in post 98
    simple = Counter(a+b for a, b in combinations_with_replacement(electric, 2))
    projected = Counter()
    for (y, t), k in triangle.items():
        assert (y+3*t) % 2 == 0
        projected[(y+3*t)//2] += k
    assert sum(triangle.values()) == 210 and sum(simple.values()) == 55
    assert projected == Counter(a+b for a, b in combinations_with_replacement(2*electric, 2))
    assert Counter({q: 4*k-projected[q] for q, k in simple.items()}) == Counter(2*a for a in electric)
    for tensor in (triangle, symmetric(raw), opposite(raw)):
        try:
            chars(tensor)
        except ValueError:
            continue
        raise AssertionError("the truncated weights unexpectedly form a character")
    print("Hand count: 36 cells, 210 unordered pairs, multiplicity 12 at (+/-2,0)")
    for p in range(5):
        u, d = 4-p, 6-p
        w = weights(p, u, d)
        assert len(w) == 10 and Counter(y+3*t for y, t in w) == Counter({4: 4, -2: 6})
        c = chars(symmetric(w))
        assert c == Counter({(2, 3): p*(p+1)//2, (2, 1): p*(p-1)//2+u*d,
                             (5, 2): p*u, (-1, 2): p*d,
                             (8, 1): u*(u+1)//2, (-4, 1): d*(d+1)//2})
        m = chars(opposite(w))
        assert m == Counter({(0, 3): p*p, (0, 1): p*p+u*u+d*d,
                             (3, 2): p*(u+d), (-3, 2): p*(u+d),
                             (6, 1): u*d, (-6, 1): u*d})
        print("p =", p, "charge 4/3 by weak dimension:", c[8, 1], c[5, 2], c[2, 3])


def matrix_unit(size, i, j):
    m = zeros(size)
    m[i, j] = 1
    return m


def symlift(n, pairs):
    """Isometry into the ordered tensor product."""
    v = zeros(n*n, len(pairs))
    for k, (i, j) in enumerate(pairs):
        if i == j:
            v[n*i+j, k] = 1
        else:
            v[n*i+j, k] = v[n*j+i, k] = sqrt(2)/2
    return v


def mesonlift(n, pairs):
    v = zeros(n*n, len(pairs))
    for k, (i, j) in enumerate(pairs):
        v[n*i+j, k] = 1
    return v


def operators(j):
    u = eye(j.rows)
    left = kronecker_product(j, u)
    return left+kronecker_product(u, j), left-kronecker_product(u, j.T)


def closed_subspaces():
    # Two doublets (0,2), (1,3), two up singlets and four down singlets.
    j = matrix_unit(10, 0, 2)+matrix_unit(10, 1, 3)
    ds = [6, 7, 8]
    d_pairs = ([(a, i) for a in [0, 2] for i in ds]
               + list(combinations_with_replacement([4, 5], 2))
               + list(combinations_with_replacement([6, 7], 2))
               + [(4, i) for i in ds])
    m_pairs = [(a, i) for a in [0, 2, 4] for i in ds]
    m_pairs += [(y, x) for x, y in m_pairs]
    m_pairs += [(i, k) for i, k in product(ds, ds) if i != k]
    w = weights(2, 2, 4)
    for pairs, lift, current, sign, dim, rank in [
        (d_pairs, symlift, operators(j)[0], 1, 15, 3),
        (m_pairs, mesonlift, operators(j)[1], -1, 24, 6)
    ]:
        v = lift(10, pairs)
        assert v.T*v == eye(dim)
        r = v.T*current*v
        assert current*v == v*r and current.T*v == v*r.T
        assert r.rank() == rank and r*r == zeros(dim)
        assert r*r.T*r == r
        assert r*r.T-r.T*r == Matrix.diag(*[w[i][1]+sign*w[k][1] for i, k in pairs])
        assert all(i != k for i, k in pairs) or sign == 1
    print("Pair-level 15 and 24: invariant under both ladders, ranks 3 and 6")


def blocks(w):
    j = zeros(5)
    j[:2, 2:] = w
    d, m = operators(j)
    u, v = range(2), range(2, 5)
    dd = symlift(5, list(combinations_with_replacement(v, 2)))
    ud = symlift(5, list(product(u, v)))
    uu = symlift(5, list(combinations_with_replacement(u, 2)))
    neutral = mesonlift(5, list(product(u, u))+list(product(v, v)))
    positive = mesonlift(5, list(product(u, v)))
    # The commutator kills the identity, so including the trace costs zero.
    return ud.T*d*dd, uu.T*d*ud, positive.T*m*neutral


def strength():
    gram = [Matrix.hstack(*(blocks(matrix_unit_23(i, j))[k].reshape(
        {0: 36, 1: 18, 2: 78}[k], 1) for i in range(2) for j in range(3)))
            for k in range(3)]
    for g, n in zip(gram, (4, 3, 5)):
        assert g.H*g == n*eye(6)
    a, b, m = blocks(Matrix([[1, 2+I, 3], [4, I, -1]]))
    assert [(x.H*x).trace().expand() for x in (a, b, m)] == [132, 99, 165]
    a, b, _ = blocks(matrix_unit_23(0, 0))
    assert (a.H*a).eigenvals() == {2: 1, 1: 2, 0: 3}
    target = a*(a.T*a).applyfunc(lambda x: 1/sqrt(x) if x else 0)
    assert target.rank() == 3 and target*target.T*target == target
    c = (2+sqrt(2))/7
    residual = ((target-c*a).T*(target-c*a)).trace()+c*c*(b.T*b).trace()
    assert (residual-(15-4*sqrt(2))/7).expand() == 0
    print("Exact Gram matrices 4I, 3I, 5I; sharp residual (15 - 4 sqrt(2))/7")


def matrix_unit_23(i, j):
    m = zeros(2, 3)
    m[i, j] = 1
    return m


if __name__ == "__main__":
    counts()
    closed_subspaces()
    strength()
