"""Reproduce the SU(5) quintic tests. Run with Python 3 and SymPy."""
from collections import Counter
from itertools import combinations
from sympy import I, Matrix, Rational as R, eye, expand, sqrt, symbols, zeros

from family_quintic import pfaffian


def multiplicity():
    """Add five vertical two-strips inside the 2 by 5 rectangle."""
    count = Counter({(0,)*5: 1})
    for _ in range(5):
        new = Counter()
        for row, n in count.items():
            for pair in combinations(range(5), 2):
                out = tuple(v+(i in pair) for i, v in enumerate(row))
                if out[0] <= 2 and out == tuple(sorted(out, reverse=True)):
                    new[out] += n
        count = new
    assert count == {(2,)*5: 6}
    assert 120//(5*2*1*2*1) == 6  # hook lengths of (3,1,1)


def vertex(edges):
    """Family coordinates A,B,C on each SU(5) edge of the two-species graph."""
    m = [[0]*10 for _ in range(10)]
    for (i, j), (a, b, c) in edges.items():
        for u, v, t in [(0, 0, a), (0, 5, b), (5, 0, b), (5, 5, c)]:
            m[i+u-1][j+v-1] = t
            m[j+v-1][i+u-1] = -t
    return expand(pfaffian(m, range(10)))


def plus(a, b, c, d):
    return vertex({(1, 4): a, (2, 5): b, (3, 5): c, (2, 3): d})


def minus(a, b, c, d):
    return vertex({(4, 5): a, (2, 3): b, (3, 1): c, (1, 2): d})


def abs2(x):
    return expand(x*x.conjugate())


def check():
    multiplicity()
    a, b, c, d = [Matrix(symbols(k+'1:4')) for k in 'abcd']
    expected = -(a[0]*a[2]-a[1]**2)*Matrix.hstack(b, c, d).det()
    assert expand(plus(a, b, c, d)-expected) == 0
    assert expand(minus(a, b, c, d)-expected) == 0
    print("Six invariant contractions. Both generic polynomial identities passed.")

    # Canonical triplet with det S(x)=x^T x / 2.
    f = Matrix([[1, I, 0], [0, 0, I], [1, -I, 0]])/sqrt(2)
    assert f.H*Matrix.diag(1, 2, 1)*f == eye(3)
    u = Matrix([1, 1, 1])/sqrt(3)
    p = u*u.T
    left = eye(3)+(I-1)*p
    assert (left.H*left).expand() == eye(3) and (left.T*left).expand() == eye(3)-2*p
    # Rational rotations with a complex phase, chosen independently of the vertex.
    v = (Matrix([[R(4,5), R(3,5), 0], [-R(3,5), R(4,5), 0], [0, 0, 1]])
         *Matrix([[R(12,13), 0, 5*I/13], [0, 1, 0], [5*I/13, 0, R(12,13)]])
         *Matrix([[1, 0, 0], [0, R(15,17), R(8,17)], [0, -R(8,17), R(15,17)]]))
    assert (v.H*v).expand() == eye(3)
    down = (left*v).expand()
    for right in [left, eye(3)]:
        measured = zeros(3)
        for i in range(3):
            for l in range(3):
                for k in range(3):
                    x = plus(f*left[:, i], f*down[:, (l+1)%3],
                             f*down[:, (l+2)%3], f*right[:, k])
                    measured[l, k] = abs2(x)/(abs2(f.det())/4)
                    assert measured[l, k] == abs2((down.H*right)[l, k])/9
                    if right == left:
                        assert measured[l, k] == abs2(v[k, l])/9
            assert sum(measured) == R(1,3)
        print("Aligned" if right == left else "Independent right rotation",
              "row for the missing third down flavour", list(measured[2, :]))
    # Rank-one deformation after common normalization.
    h = Matrix.diag(1, 0, 0)
    assert h.H*h != eye(3)*((h.H*h).trace()/3)


if __name__ == '__main__':
    check()
