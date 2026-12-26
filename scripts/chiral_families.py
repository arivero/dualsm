"""Exact character, spectator and Pfaffian tests for CHIRAL-FAMILIES.md."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def pairs(weights, symmetric=False):
    pair = combinations_with_replacement if symmetric else combinations
    return [tuple(x+y for x, y in zip(a, b)) for a, b in pair(weights, 2)]


def charges(weights):
    # Cubic and quadratic indices relative to a fundamental.
    h = (1, 1, 1, 1, -4)
    values = [sum(x*y for x, y in zip(h, w)) for w in weights]
    out = []
    for k in (3, 2):
        x, y = sum(t**k for t in values), sum(t**k for t in h)
        assert x % y == 0
        out.append(x//y)
    return tuple(out)


def dimension(dynkin):
    # SU(5) Weyl dimension formula.
    x = y = 1
    for i, j in combinations(range(5), 2):
        x *= sum(dynkin[i:j]) + j-i
        y *= j-i
    assert x % y == 0
    return x//y


def indices():
    # Increasing any Dynkin coordinate increases dimension, and a label 4
    # alone already has dimension at least 70.
    for i in range(4):
        assert dimension([4*int(j == i) for j in range(4)]) >= 70
    small = sorted(dimension(a) for a in product(range(4), repeat=4)
                   if 1 < dimension(a) < 40)
    assert small == [5, 5, 10, 10, 15, 15, 24, 35, 35]
    five = [tuple(int(i == j) for j in range(5)) for i in range(5)]
    ten, fifteen = pairs(five), pairs(five, True)
    assert Counter(pairs(five*2)) == Counter(ten*3+fifteen)
    assert [charges(r) for r in (five, ten, fifteen, pairs(ten))] == [
        (1, 1), (1, 3), (9, 7), (6, 24)]
    cube = [tuple(sum(col) for col in zip(*triple))
            for triple in combinations_with_replacement(five, 3)]
    assert charges(cube)[1] == 28
    assert (30 - 6*3 - 24)//2 == -6
    # One anti-15 is compulsory. Enumerate anomaly-cancelling extra
    # fundamentals and antisymmetrics with a positive gauge coefficient.
    options = []
    for f, fb, t, tb in product(range(8), repeat=4):
        if 12-9 + f-fb + t-tb:
            continue
        cost2 = f+fb + 3*(t+tb)
        if 12 + 7 + cost2 >= 30:
            continue
        assert 3 + t-tb == fb-f
        options.append((cost2, (f, fb, t, tb), 3+t-tb))
    assert [o for o in options if o[0] <= 3] == [(3, (0, 3, 0, 0), 3)]
    assert {o[2] for o in options} == set(range(5))
    print("A, 2T and spectator checks passed. Minimal (cost x2, fields, families):",
          min(options))


def pf(m):
    if not m:
        return 1
    total = 0
    for j in range(1, len(m)):
        if m[0][j]:
            keep = [k for k in range(1, len(m)) if k != j]
            total += (-1)**(j+1)*m[0][j]*pf([[m[k][l] for l in keep] for k in keep])
    return total


def form(*entries):
    a = [[0]*5 for _ in range(5)]
    for i, j, x in entries:
        a[i-1][j-1] = x
        a[j-1][i-1] = -x
    return a


def restricted(a, b, c):
    return pf([u+v for u, v in zip(a, b)]+[v+w for v, w in zip(b, c)])


def vertex():
    a, b, c = form((1,2,1), (3,4,1)), form((5,4,1)), form((1,3,1), (2,5,1))
    assert abs(restricted(a, b, c)) == 1
    u = form(*[(i, j, i*j+1) for i, j in combinations(range(1, 6), 2)])
    v = form(*[(i, j, i**2-j) for i, j in combinations(range(1, 6), 2)])
    def mix(x, y):
        return [[x*r+y*s for r, s in zip(p, q)] for p, q in zip(u, v)]
    for x, y in product(range(-2, 3), repeat=2):
        assert restricted(u, mix(x, y), v) == 0
    assert restricted(u, v, mix(0, 0)) == 0  # singular family pencil
    print("Three directions give a unit Pfaffian. Two-direction probes vanish.")


if __name__ == "__main__":
    indices()
    vertex()
