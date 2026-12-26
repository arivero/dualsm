"""Count the real modes by characters and test the SU(5) exchange inequalities.
Exact part uses standard library. Generator test needs NumPy. Units are the common mass-squared coefficient.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import log, factorial

zero = (0, 0, 0, 0, 0)
units = [tuple(int(i == k) for k in range(5)) for i in range(5)]


def add(a, b):
    return tuple(i+j for i, j in zip(a, b))


def conj(a):
    return tuple(-i for i in a)


def pairs(seq, symmetric):
    return [add(a, b) for i, a in enumerate(seq) for b in seq[i+int(not symmetric):]]


def y6(w):
    return -2*sum(w[:3])+3*sum(w[3:])


def select(char, charge):
    return [w for w in char if y6(w) == charge]


five = units
ten = pairs(units, False)
fifteen = pairs(units, True)
adjoint = [add(a, conj(b)) for a in units for b in units]
adjoint.remove(zero)

# name, SU(5) dimension, multiplicity, doubled for conjugates,
# SU(3) dimension, SU(2) dimension, 6Y, character of one component
rows = [
    ('D', 5, 3, True, 3, 1, -2, select(five, -2)),
    ('L', 5, 3, True, 1, 2, 3, select(five, 3)),
    ('Q', 10, 3, True, 3, 2, 1, select(ten, 1)),
    ('U', 10, 3, True, 3, 1, -4, select(ten, -4)),
    ('E', 10, 3, True, 1, 1, 6, select(ten, 6)),
    ('S6', 15, 6, True, 6, 1, -4, select(fifteen, -4)),
    ('Q15', 15, 6, True, 3, 2, 1, select(fifteen, 1)),
    ('T15', 15, 6, True, 1, 3, 6, select(fifteen, 6)),
    ('O', 24, 9, False, 8, 1, 0, [w for w in adjoint if any(w[:3]) and not any(w[3:])]+[zero]*2),
    ('T', 24, 9, False, 1, 3, 0, [w for w in adjoint if any(w[3:]) and not any(w[:3])]+[zero]),
    ('B', 24, 9, True, 3, 2, 5, select(adjoint, 5)),
    ('N', 24, 9, False, 1, 1, 0, [zero]),
    ('true', 1, 9, False, 1, 1, 0, [zero]),
]
c5 = {1:F(0), 5:F(12,5), 10:F(18,5), 15:F(28,5), 24:F(5)}
c3 = {1:F(0), 3:F(4,3), 6:F(10,3), 8:F(3)}
modes = {}
v = {}
check = Counter()
for name, dim, n, flip, d3, d2, y, char in rows:
    assert len(char) == d3*d2 and all(y6(w)==y for w in char)
    both = char + ([conj(w) for w in char] if flip else [])
    check.update(n*both)
    modes[name] = n*len(both)
    sm = (c3[d3], F(d2*d2-1,4), F(y*y,60))
    v[name] = (*sm, c5[dim]-sum(sm))
    print('%5s %3d' % (name, modes[name]), *(str(c) for c in v[name]))

fund = (five+[conj(w) for w in five])*3+[zero]
raw = Counter(add(a, b) for a,b in combinations_with_replacement(fund,2))
raw[zero] -= 1
assert raw == check and sum(raw.values()) == 495
assert sum(F(modes[n],8)*v[n][0] for n in v) == 99

targets = ('D','L','Q','U','E')
others = tuple(i for i in v if i not in (*targets,'true'))


def masses(weights):
    return {i: sum(a*b for a,b in zip(w, weights)) for i,w in v.items()}


def margin(weights, charged=False):
    m = masses(weights)
    return min((m[j]-m[i], j, i) for j in others if j!='N' or not charged for i in targets)


def common(t):
    return (1,1,1,t)


# Linear functions agreeing or ordered at both ends stay so throughout.
for t in (0,1):
    m = masses(common(t))
    assert m['Q'] == max(m[i] for i in targets)
    assert margin(common(t), True)[0] == F(3,2)*t-F(1,10)
    assert margin(common(t))[0] == F(7,2)*t-F(21,10)
for t, charged, names in [(F(1,15),True,{'T'}),(F(3,5),False,{'N'})]:
    m = masses(common(t))
    assert margin(common(t),charged)[0] == 0
    assert {i for i in others if m[i]==m['Q']} == names
    print('touch at', t, sum(modes[n] for n in names), 'versus', modes['Q'])

# Two predictions and one null deformation, identically in all four weights.
for j in range(4):
    m = masses([int(i==j) for i in range(4)])
    assert m['U'] == 2*m['D']+m['L']-m['Q']
    assert m['E'] == 3*(m['D']+m['L']-m['Q'])
    assert 2*m['N'] == 5*(m['Q15']-m['Q'])
assert all(masses((F(-1,2),-1,-5,1))[i]==0 for i in targets)
for h in [F(-1,20), F(1,20)]:
    w = (1-h/2,1-h,1-5*h,F(3,5)+h)
    assert all(masses(w)[i]==masses(common(F(3,5)))[i] for i in targets)
    assert margin(w)[0] == 5*h
    print('unchanged targets', w, 'margin', margin(w))

# M_X^2 <= width^2/10 gives t >= 1-log(11)/10 > 19/25.
# exp(12/5)>11 from its positive Taylor series through order eight.
assert sum(F(12,5)**k/factorial(k) for k in range(9)) > 11
lo, hi = F(19,20), F(21,20)
worst = min((margin(w),w) for w in product((lo,hi),(lo,hi),(lo,hi),(lo*F(19,25),hi)))
print('all corners, exact worst case', worst)
assert worst[0][0] > F(1,5)
print('at u=.1 lower bound',1-log(11)/10,'after norm .1',worst[0][0]-F(1,5))
print('SU(5) b0 new fermions only at Nc=10', F(55,3)-20)



# Independent finite generator test. Construct exchange directly on 31 x 31
# symmetric matrices, with a vector and a conjugate for each family.
def direct_exchange():
    import numpy as np
    # Unequal test coefficients chosen before computing D,L,Q and predicting U,E.
    weights = (1.02, .97, .99, .82)
    generators = []
    for i in range(5):
        for j in range(i):
            e = np.zeros((5, 5))
            e[i, j] = 1
            q = weights[0 if i < 3 else 1 if j >= 3 else 3]
            generators.extend([(q, (e+e.T)/2), (q, 1j*(e-e.T)/2)])
    for traceless, q in [([1,-1,0,0,0],weights[0]), ([1,1,-2,0,0],weights[0]),
                          ([0,0,0,1,-1],weights[1]), ([-2,-2,-2,3,3],weights[2])]:
        generators.append((q, np.diag(traceless)/np.sqrt(2*np.dot(traceless,traceless))))
    assert len(generators) == 24
    mats = []
    for q,g in generators:
        big = np.zeros((31,31),complex)
        big[:15,:15] = np.kron(np.eye(3),g)
        big[15:30,15:30] = -big[:15,:15].conj()
        mats.append((q,big))

    def mass(*pairs):
        phi = np.zeros((31,31), complex)
        for i,j,c in pairs:
            phi[i,j] += c
            phi[j,i] += c
        return sum(q*np.linalg.norm(g@phi+phi@g.T)**2 for q,g in mats)/np.linalg.norm(phi)**2

    def anti(i,j):
        return mass((i,5+j,1),(j,5+i,-1))
    d,l,q = mass((0,30,1)), mass((3,30,1)), anti(0,3)
    predicted = [2*d+l-q, 3*(d+l-q)]
    measured = [anti(0,1), anti(3,4)]
    assert np.allclose(predicted, measured, atol=1e-12, rtol=0)
    # The adjoint singlet N is the traceless diagonal inside 5 times 5bar.
    n = mass(*[(i,i+15,y) for i,y in enumerate([-2,-2,-2,3,3])])
    q15 = mass((0,8,1),(3,5,1))
    assert abs(2*n-5*(q15-q)) < 1e-12
    print('direct generator test D,L,Q:', d,l,q, 'predicted and observed U,E:', predicted,measured)
    print('direct N,Q15:',n,q15)


if __name__ == '__main__':
    direct_exchange()
