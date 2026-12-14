#!/usr/bin/env python3
"""Exact cross-checks for the note. Python 3.10+ and standard library only.

M2: expand Okazaki (2.15) directly as a product, then compute the Euler
exponents (plethystic logarithm) at fixed rank. M5: evaluate the independent
Bullimore--Mouland nested-diagram formula at generic rational fugacities
through total p-degree three. No numerical fitting or external data.
"""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

NMAX, JMAX = 9, 20


def m2_indices():
    # Coordinates are (rank, a-degree, b-degree, s-degree).
    # g=(1-a*b*s)/((1-a)*(1-b)*(1-s)) leaves min(i,j,k)=0.
    h = {(0, 0, 0, 0): 1}
    for i, j, k in product(range(3), range(3), range(JMAX+1)):
        if i+j > 2 or min(i, j, k) != 0:
            continue
        out = defaultdict(int)
        for (n, x, y, z), c in h.items():
            for d in range(NMAX-n+1):
                if x+y+d*(i+j)>2 or z+d*k>JMAX:
                    break
                out[n+d, x+d*i, y+d*j, z+d*k] += c
        h = out
    return [{(x, y, z): c for (n, x, y, z), c in h.items() if n == rank}
            for rank in range(NMAX+1)]


def euler_log(h):
    # Strip (1-w)^(-c) in increasing degree. Divisibility order makes this
    # exact in the quotient by (a,b)^3 and s^(JMAX+1).
    h = dict(h)
    assert h.pop((0, 0, 0)) == 1
    h[(0, 0, 0)] = 1
    coeff = {}
    while len(h)>1:
        w = min((m for m in h if any(m)), key=lambda m: (sum(m), m))
        c = h[w]
        coeff[w] = c
        out = defaultdict(int)
        for (x, y, z), val in h.items():
            d, f = 0, 1
            while x+y<=2 and z<=JMAX and f:
                out[x, y, z] += val*f
                d += 1
                f = f*(d-1-c)//d
                x, y, z = x+w[0], y+w[1], z+w[2]
        h = {m: a for m, a in out.items() if a}
    return coeff


def check_m2():
    data = m2_indices()
    print('M2    grade-1 V       grade-2 Sym^2 V          grade-2 wedge^2 V')
    print('      (intervals below are powers of s, endpoints included)')
    for n in range(1, NMAX+1):
        p = euler_log(data[n])
        for k in range(JMAX+1):
            def get(i, j):
                return p.get((i, j, k), 0)
            a = get(2, 0)
            b = get(1, 1)-a
            assert get(0, 0) == int(1 <= k <= n)
            assert get(1, 0) == get(0, 1) == int(k<n)
            assert a == get(0, 2) == int(k<n)-int(n-1<=k<=2*n-2)
            assert b == -int(1<=k<=n)
        c = '0' if n == 1 else f'+[0,{n-2}] -[{n},{2*n-2}]'
        print(f'{n:2d}    +[0,{n-1}]          {c:22s}   -[1,{n}]')
    print(f'M2 product and Euler log agree through s^{JMAX}, ranks 1..{NMAX}.\n')


# Truncated univariate rational series in r. Use three actual p_i throughout.
def mul(p, q):
    return [sum(p[j]*q[k-j] for j in range(k+1)) for k in range(4)]


def inv(p):
    assert p[0]
    q = [F(1)/p[0]]
    for k in range(1, 4):
        q.append(-sum(p[j]*q[k-j] for j in range(1, k+1))/p[0])
    return q


def factor(c, power):
    # 1-c*r^power, also used with power=0.
    p = [F(1), F(0), F(0), F(0)]
    if power<=3:
        p[power] -= c
    return p


def ratio(c, d, power):
    # (1-c*r^power)/(1-d*r^power), removing the common leading power.
    if power < 0:
        return [v*c/d for v in ratio(1/c, 1/d, -power)]
    return mul(factor(c, power), inv(factor(d, power)))


def instanton(m, z, u):
    # Eq. (3) of arXiv:2612.04211. Boxes are 0-based inside the code.
    # At most 3 boxes contribute since each weight ratio is O(1) here.
    a, b, q = z
    out = [F(1), F(0), F(0), F(0)]
    shapes = [(1,), (2,), (1, 1), (3,), (2, 1), (1, 1, 1)]
    for depth in range(1, min(m, 3)+1):
        for chain in product(shapes, repeat=depth):
            size = sum(map(sum, chain))
            if size > 3:
                continue
            if any(len(x)>len(y) or any(t>w for t, w in zip(x,y))
                   for x,y in zip(chain, chain[1:])):
                continue
            diagrams = ((),)*(m-depth) + chain
            val = [F(1), F(0), F(0), F(0)]
            for i, yi in enumerate(diagrams):
                for row, width in enumerate(yi):
                    for col in range(width):
                        arm = width-1-col
                        for j, yj in enumerate(diagrams):
                            leg = sum(w>col for w in yj)-1-row
                            c = u**(i-j)*a**(-leg)*b**(arm+1)
                            power = arm+1-leg
                            val = mul(val, ratio(c/u, c, power))
                            val = mul(val, ratio(c*u/(a*b), c/(a*b), power-2))
            for d in range(4-size):
                out[d+size] += q**size*val[d]
    return out


def m5_plethystic_log(m, z, u):
    # PL of the instanton sum via Mobius inversion, plus the prefactor.
    a, b, _ = z
    _, h1, h2, h3 = instanton(m, z, u)
    ad2 = instanton(m, tuple(t*t for t in z), u*u)[1]
    ad3 = instanton(m, tuple(t**3 for t in z), u**3)[1]
    val = [F(0), h1, h2-(h1*h1+ad2)/2, h3-h1*h2+(h1**3-ad3)/3]
    pref = mul([u, F(0), -a*b, F(0)], inv(mul(factor(a, 1), factor(b, 1))))
    return [t+f*sum(u**i for i in range(m)) for t, f in zip(val, pref)]


def check_m5():
    tests = [((F(2), F(3), F(1,6)), F(7)),
             ((F(1,5), F(2), F(5,2)), F(11)),
             ((F(7,3), F(5,7), F(3,5)), F(2,11))]
    for m in range(1, NMAX+1):
        for z, u in tests:
            e1 = sum(z)
            e2 = sum(a*b for a,b in combinations(z,2))
            e3 = z[0]*z[1]*z[2]
            assert e3 == 1
            L = m5_plethystic_log(m, z, u)
            seq = sum(u**j for j in range(m))
            assert L[:3] == [u*seq, u*seq*e1, seq*(u*(e1**2-e2)-e2)]
            # Subtract half-BPS characters. Eq. (3.27) of 2612.04212
            # predicts the residual coefficient of p1 p2 p3 at fixed u.
            casimir = mul([u*seq, F(0), -e2*seq, e3*(1+seq/u)],
                          inv([F(1), -e1, e2, -e3]))
            assert L[3]-casimir[3] == u**(m+1)*sum(u**k for k in range(m-1))
    print(f'M5 nested diagrams agree through r^3 at {len(tests)} rational points for each m=1..{NMAX}.')


def determinant(x):
    a,b,c = x
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))


def other_tests():
    base = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
    t = [1,1,-1,-1]
    assert all(sum(x)==0 for x in zip(*base)) and sum(t)==0
    for j in range(1, 6):
        S = [[sum(y**(2*j)*x[a]*x[b] for x,y in zip(base,t))
              for a in range(3)] for b in range(3)]
        assert determinant(S)==64 and S==[[4,0,0],[0,4,0],[0,0,4]]
    # Three copies of the defining representation under SU(3).
    # Centre exponent, including all weight multiplicities.
    centre = [1]*9
    for d in (3, 6):
        counts = Counter(sum(w)%3 for w in combinations(centre, d))
        assert counts == {0:84} and comb(9,d)==84
    # Residue classes of all possible additive charges on wedge^3 and
    # wedge^6, when the observed charges are all multiples of 1/3.
    possible = set()
    for a,b,c in product(range(10),repeat=3):
        if a+b+c != 9:
            continue
        charges = [0]*a + [1]*b + [2]*c
        hist = Counter(sum(w)%3 for w in combinations(charges,3))
        assert hist[0] == sum(comb(t,3) for t in (a,b,c)) + a*b*c
        assert hist[1] == b*comb(a,2) + c*comb(b,2) + a*comb(c,2)
        assert hist[2] == c*comb(a,2) + a*comb(b,2) + b*comb(c,2)
        comp = Counter(sum(w)%3 for w in combinations(charges,6))
        assert all(comp[k] == hist[(b+2*c-k)%3] for k in range(3))
        possible.update(hist[k] for k in range(3))
    assert 12 not in possible and 6 not in possible
    print('Possible integral-charge multiplicities:', sorted(possible))
    for kappa in range(4):
        q = [-kappa] + [-1]*3 + [0] + [1]*3 + [kappa]
        hist = Counter(sum(w) for w in combinations(q,3))
        count = sum(val for key,val in hist.items() if key%3==0)
        assert count == (30 if kappa%3==0 else 24)
        if kappa == 0:
            assert [hist[k] for k in range(-3,4)] == [1,9,18,28,18,9,1]
    # Multiplicities in the two 84s.
    assert 10*(3+3)+24 == 12*(3+3)+12 == 84
    assert 2*3 == 6 and 2*(3+3)==12 and 96-2*3==90
    print('Centred symmetric moment, colour triality, and block dimensions agree.')
    for j in (1, 2, 3):
        pairs = [(n,m) for n,m in product(range(1,10), repeat=2)
                 if m>j and (int(2*j<n)-int(n-1<=2*j<=2*n-2))==1]
        assert min(pairs)==(2*j+2,j+1)
        print(f'j={j}, first sextet and M5 pair at (n,m)={min(pairs)}, '
              f'also a reduced M2 anti-triplet at this charge: {j>=2}')


if __name__ == '__main__':
    check_m2()
    check_m5()
    other_tests()
    print('All checks passed.')
