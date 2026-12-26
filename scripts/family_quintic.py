"""Exact elementary checks for FAMILY-QUINTIC.md. Python standard library only."""
from fractions import Fraction
from itertools import product


def pfaffian(m, indices):
    if not indices:
        return 1
    i, *others = indices
    return sum((-1)**k*m[i][j]*pfaffian(m, others[:k]+others[k+1:])
               for k, j in enumerate(others) if m[i][j])


def baryon():
    m = [[0]*10 for _ in range(10)]
    # A and C entries, followed by both entries of skew B across the two blocks.
    for i, j, x in [(1, 4, 1), (2, 5, 1), (6, 10, 1), (8, 9, 1),
                    (3, 7, 1), (2, 8, -1)]:
        m[i-1][j-1] = x
        m[j-1][i-1] = -x
    return pfaffian(m, range(10))


def anomaly(data):
    # Each tuple is (dimension, visible index, hypercolour index, family index, q).
    return tuple(sum(r[i]*r[4] for r in data) for i in [2, 1, 3, 0]) + (
        sum(r[0]*r[4]**3 for r in data),)


def check():
    # p and f live in tenths and fifteenths, respectively.
    actual = {(2*p % 1, f) for i, j in product(range(10), range(15))
              for p, f in [(Fraction(i, 10), Fraction(j, 15))]
              if (3*f-2*p) % 1 == 0}
    expected = {(Fraction(i, 5), (Fraction(2*i, 5)+Fraction(j, 3)) % 1)
                for i, j in product(range(5), range(3))}
    assert actual == expected and len(actual) == 15
    f = (15, 3, 0, 20, 2)
    n = (3, 0, 0, 4, -2)
    p = (60, 12, 10, 30, 3)
    x = (15, 7, 0, 0, -1)
    t = (30, 9, 0, 40, 1)
    electric = anomaly([p, x, f, n])
    confined = anomaly([t, f, n])
    assert electric == (30, 35, 122, 189, 1701)
    assert confined == (0, 15, 72, 54, 126)
    assert all((a-b) % 5 == 0 for a, b in zip(electric, confined))
    assert all(v % 5 == 0 for v in anomaly([t, f, n, (3, 0, 0, 4, 2)]))
    assert abs(baryon()) == 1
    print("Phase pairs", len(actual))
    print("Electric, confined", electric, confined)
    print("Baryon coefficient in Pfaffian", baryon())


if __name__ == "__main__":
    check()
