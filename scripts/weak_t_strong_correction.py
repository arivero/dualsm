"""First strong correction to the weak T parameter of heavy vectorlike matter.

Run: python3 scripts/weak_t_strong_correction.py        (mpmath only, about five seconds)

A doublet (C,N) of mass D=1 and a charged singlet S of mass E=1+e, all in one colour representation with Casimir C_R.
The charged members mix through delta.  T is proportional to F = Pi_11(0)-Pi_33(0) = c delta^4 at leading order.
Method 1: self-energy and exchange diagrams at zero momentum with a gauge parameter xi (fermions).
Method 2: vacuum energy in a constant weak background with explicit flavour matrices (fermions, scalars, and the
complete supersymmetric sum with gluino and quartic coupling in dimensional reduction).
Method 3: effective Kaehler potential, T from Tr f(M^2) with rational arithmetic (complete supersymmetric sum).
All integrals are two-loop tadpoles with one mass, known in closed form in d dimensions.
Results are coefficients r in  T = T_1loop (1 + r C_R alpha_s/pi)  with pole masses as input.
"""
from functools import lru_cache
from itertools import product
from math import comb
from mpmath import mp, mpf, gamma, binomial, log, polylog, nstr

mp.dps = 120
EPS = mpf(10)**-20
d = 4 - 2*EPS
H = d/2


# ------------------------------------------------------------------ integrals and gamma traces
@lru_cache(None)
def I2(a, b, c):
    """int int 1/[(k^2+1)^a (l^2+1)^b ((k-l)^2)^c] in units of pi^d."""
    if a <= 0 or b <= 0:
        return mpf(0)
    return (gamma(a+c-H)*gamma(b+c-H)*gamma(H-c)*gamma(a+b+c-d)
            / (gamma(a)*gamma(b)*gamma(H)*gamma(a+b+2*c-d)))


def I1(a):
    return gamma(a-H)/gamma(a) if a > 0 else mpf(0)


DOT = {("K", "K"): (1, 0, 0), ("L", "L"): (0, 1, 0), ("K", "L"): (0, 0, 1), ("L", "K"): (0, 0, 1)}


@lru_cache(None)
def trace(word, gluon=None):
    """Dirac trace of K=-i kslash, L=-i lslash and contracted indices (lower case); polynomial in k^2, l^2, k.l.
    The index m runs over gluon dimensions: d by default, 4 in dimensional reduction."""
    if not word:
        return {(0, 0, 0): mpf(4)}
    if len(word) % 2:
        return {}
    out, first = {}, word[0]
    for j in range(1, len(word)):
        sign, g, rest = (1 if j % 2 else -1), word[j], word[1:j] + word[j+1:]
        if first.islower() and g == first:
            size = gluon if (gluon and first == "m") else d
            term = {k: size*v for k, v in trace(rest, gluon).items()}
        elif first.islower():
            term = trace(tuple(g if c == first else c for c in rest), gluon)
        elif g.islower():
            term = trace(tuple(first if c == g else c for c in rest), gluon)
        else:
            term = {tuple(p+q for p, q in zip(k, DOT[first, g])): -v for k, v in trace(rest, gluon).items()}
        for k, v in term.items():
            out[k] = out.get(k, 0) + sign*v
    return out


ORDER = 6
POWER = [({0: mpf(1)}, {0: mpf(1)})]        # (1+K)^(n+1) = A_n(k^2) + K B_n(k^2)
for _ in range(ORDER + 2):
    A, B = POWER[-1]
    A2, B2 = {}, {}
    for e, v in A.items():
        A2[e] = A2.get(e, 0) + v
        B2[e] = B2.get(e, 0) + v
    for e, v in B.items():
        A2[e+1] = A2.get(e+1, 0) - v
        B2[e] = B2.get(e, 0) + v
    POWER.append((A2, B2))


def integrate(poly, a, b, c):
    total = mpf(0)
    for (i, j, n), v in poly.items():
        for r1 in range(n+1):
            for r2 in range(n-r1+1):
                r3 = n-r1-r2
                w = v*comb(n, r1)*comb(n-r1, r2)*(-1)**r3/mpf(2)**n
                for s1 in range(i+r1+1):
                    for s2 in range(j+r2+1):
                        total += (w*comb(i+r1, s1)*comb(j+r2, s2)*(-1)**(i+r1-s1+j+r2-s2)
                                  * I2(a-s1, b-s2, c-r3))
    return total


@lru_cache(None)
def fermion_loop(word, xi):
    """word: indices and propagators ('K',n) or ('L',n) meaning S^(n+1); the gluon index is 'm'."""
    slots = [w for w in word if isinstance(w, tuple)]
    total = mpf(0)
    for choice in product((0, 1), repeat=len(slots)):
        it, letters, pk, pl, a, b = iter(choice), [], {0: mpf(1)}, {0: mpf(1)}, 0, 0
        for s in word:
            if isinstance(s, str):
                letters.append(s)
                continue
            c, q = next(it), {}
            for i, x in (pk if s[0] == "K" else pl).items():
                for j, y in POWER[s[1]][c].items():
                    q[i+j] = q.get(i+j, 0) + x*y
            if s[0] == "K":
                pk, a = q, a+s[1]+1
            else:
                pl, b = q, b+s[1]+1
            if c:
                letters.append(s[0])
        words = [(tuple(letters), mpf(1), 1)]
        if xi:                                  # gluon propagator delta/q^2 - xi q q/q^4
            pos = [i for i, c in enumerate(letters) if c == "m"]
            for x, y in product((0, 1), repeat=2):
                w = list(letters)
                w[pos[0]], w[pos[1]] = "KL"[x], "KL"[y]
                words.append((tuple(w), xi*(-1)**(x+y), 2))
        for w, f, c in words:
            poly = {}
            for (i, j, n), v in trace(w).items():
                for e1, x in pk.items():
                    for e2, y in pl.items():
                        key = (i+e1, j+e2, n)
                        poly[key] = poly.get(key, 0) + f*v*x*y
            total += integrate(poly, a, b, c)
    return total


@lru_cache(None)
def fermion_bubble(n, m):
    """int Tr[g_a S^(n+1) g_a S^(m+1)] at one loop."""
    total = mpf(0)
    for c1, c2 in product((0, 1), repeat=2):
        for (i, _, _), v in trace(("a",) + ("K",)*c1 + ("a",) + ("K",)*c2).items():
            for e1, x in POWER[n][c1].items():
                for e2, y in POWER[m][c2].items():
                    p = i+e1+e2
                    for r in range(p+1):
                        total += v*x*y*comb(p, r)*(-1)**(p-r)*I1(n+m+2-r)
    return total


POLE_F = gamma(EPS)*(3-2*EPS)/(1-2*EPS)                        # m_pole = m_0 (1 + g^2 C_R POLE_F m^(d-4)/(4 pi)^(d/2))
POLE_S = gamma(EPS)*(4/(1-2*EPS) - 1/(1-EPS))                  # the same for the squared mass of a scalar


# ------------------------------------------------------------------ method 1
def method_one(xi):
    def splits(total, parts):
        if parts == 1:
            yield (total,)
            return
        for i in range(total+1):
            for rest in splits(total-i, parts-1):
                yield (i,)+rest

    @lru_cache(None)
    def two(p, q):
        total = mpf(0)
        for n in splits(p, 3):
            total += fermion_loop(("a", ("K", n[0]), "m", ("L", n[1]), "m", ("K", n[2]), "a", ("K", q)), xi)
        for n in splits(q, 3):
            total += fermion_loop(("a", ("K", p), "a", ("K", n[0]), "m", ("L", n[1]), "m", ("K", n[2])), xi)
        for n in splits(p, 2):
            for r in splits(q, 2):
                total += fermion_loop(("a", ("K", n[0]), "m", ("L", n[1]), "a", ("L", r[0]), "m", ("K", r[1])), xi)
        return (-1)**(p+q)*total

    one = lambda p, q: (-1)**(p+q)*fermion_bubble(p, q)
    # eight times Pi_11 - Pi_33 = 2[W(+,N)+W(-,N)] - W(+,-), masses 1+delta, 1-delta and 1 for N
    F = lambda f, n: 2*f(n, 0)*(1+(-1)**n) - sum(f(p, n-p)*(-1)**(n-p) for p in range(n+1))
    for n in range(4):                          # custodial symmetry below fourth order
        assert abs(F(one, n)) < 1e-60 and abs(F(two, n)) < 1e-40
    for n in range(5):                          # a conserved current has no polarization at zero momentum
        assert abs(sum(two(p, n-p) for p in range(n+1))) < 1e-40
    return (-F(two, 4)/F(one, 4) - POLE_F*(4*(d-3)+(d-6)))/4


# ------------------------------------------------------------------ flavour matrices over polynomials in delta and e
TOP = (4, ORDER-4)


def pmul(p, q):
    out = {}
    for (a, b), x in p.items():
        for (c, f), y in q.items():
            if a+c <= TOP[0] and b+f <= TOP[1]:
                out[a+c, b+f] = out.get((a+c, b+f), 0) + x*y
    return out


def padd(p, q, s=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + s*v
    return out


def mat(A, B):
    R = [[{} for _ in range(3)] for _ in range(3)]
    for i, j, k in product(range(3), repeat=3):
        if A[i][k] and B[k][j]:
            R[i][j] = padd(R[i][j], pmul(A[i][k], B[k][j]))
    return R


def chain(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = mat(out, m)
    return out


scale = lambda A, s: [[{k: s*v for k, v in c.items()} for c in r] for r in A]
plus = lambda A, B, s=1: [[padd(A[i][j], B[i][j], s) for j in range(3)] for i in range(3)]
tr3 = lambda A: {k: v for k, v in padd(padd(A[0][0], A[1][1]), A[2][2]).items() if v}
num = lambda x: {(0, 0): mpf(x)} if x else {}
UNIT = [[num(i == j) for j in range(3)] for i in range(3)]
T1 = [[{}, num(.5), {}], [num(.5), {}, {}], [{}, {}, {}]]      # basis C, N, S
T3 = [[num(.5), {}, {}], [{}, num(-.5), {}], [{}, {}, {}]]


def powers(x, sign=-1):
    out = [UNIT]
    for _ in range(ORDER):
        out.append(mat(out[-1], scale(x, sign)))
    return out


def insertions(pw, t, n):
    R = range(ORDER+1)
    if n == 0:
        return [((i,), pw[i]) for i in R]
    if n == 1:
        return [((i, j), chain(pw[i], t, pw[j])) for i in R for j in R if i+j <= ORDER]
    return [((i, j, k), chain(pw[i], t, pw[j], t, pw[k])) for i in R for j in R for k in R if i+j+k <= ORDER]


# ------------------------------------------------------------------ method 2, fermions
def background_fermion():
    X = [[{}, {}, {(1, 0): mpf(1)}], [{}, {}, {}], [{(1, 0): mpf(1)}, {}, {(0, 1): mpf(1)}]]

    def one(x):
        pw, total = powers(x), {}
        for t, s in ((T1, 1), (T3, -1)):
            for n in range(ORDER+1):
                for m in range(ORDER+1-n):
                    T = tr3(chain(t, pw[n], t, pw[m]))
                    if T:
                        total = padd(total, T, -s*fermion_bubble(n, m)/2)
        return total

    def two(x):
        pw, total = powers(x), {}
        word = lambda ns, L: sum((((L, n), "a") for n in ns), ())[:-1]
        for t, s in ((T1, 1), (T3, -1)):
            for nk, nl, f in ((2, 0, 2), (1, 1, 1)):
                for wk, A in insertions(pw, t, nk):
                    if not any(c for r in A for c in r):
                        continue
                    for wl, B in insertions(pw, t, nl):
                        T = tr3(mat(A, B))
                        if T:
                            total = padd(total, T, -s*f*fermion_loop(("m",)+word(wk, "K")+("m",)+word(wl, "L"), 0)/2)
        return total

    first, second = one(X), two(X)
    pos, bare = powers(X, 1), [[{} for _ in range(3)] for _ in range(3)]
    for j in range(1, ORDER+1):
        bare = plus(bare, scale(pos[j], binomial(d-3, j)))
    z, out = mpf(10)**-45, []
    for symmetric in (True, False):
        def shifted(s):
            new = scale(plus(X, bare, -s), 1/(1-s))
            if symmetric:                       # weak symmetry: N has the bare mass of the doublet
                new[1][1] = dict(new[0][0])
            return {k: v*(1-s)**(d-2) for k, v in one(new).items()}
        up, down = shifted(z), shifted(-z)
        c1 = [first.get((4, n), mpf(0)) for n in range(TOP[1]+1)]
        c2 = [-second.get((4, n), 0) + POLE_F*(up.get((4, n), 0)-down.get((4, n), 0))/(2*z) for n in range(TOP[1]+1)]
        q = []
        for n in range(TOP[1]+1):
            q.append((c2[n]-sum(q[j]*c1[n-j] for j in range(n)))/c1[0])
        out.append([v/4 for v in q])
    return out


# ------------------------------------------------------------------ method 2, scalars, gluon exchange only
def background_scalar(c, n, s, mix):
    """Squared masses 1 + delta^2 diag(c,n,s) and mixing mix*delta; all physical masses and the mixing are inputs."""
    entry = lambda x, k: {(k, 0): mpf(x)} if x else {}
    X = [[entry(c, 2), {}, entry(mix, 1)], [{}, entry(n, 2), {}], [entry(mix, 1), {}, entry(s, 2)]]

    def one(x):
        pw, total = powers(x), {}
        for t, sg in ((T1, 1), (T3, -1)):
            for i in range(5):
                total = padd(total, tr3(chain(t, t, pw[i])), sg*I1(i+1))
                for j in range(5-i):
                    total = padd(total, tr3(chain(t, pw[i], t, pw[j])), -sg*2/d*(I1(i+j+1)-I1(i+j+2)))
        return total

    def two(x):
        pw, total, f = powers(x), {}, 1/d
        both = {(1, 0, 0): mpf(1), (0, 1, 0): mpf(1), (0, 0, 1): mpf(2)}                 # (k+l)^2
        for t, sg in ((T1, 1), (T3, -1)):
            g0 = [(i+1, pw[i]) for i in range(5)]
            g1 = [(i+j+2, scale(chain(pw[i], t, pw[j]), -1)) for i in range(5) for j in range(5-i)]
            gw = [(i+j+2, scale(chain(pw[i], t, t, pw[j]), -1)) for i in range(5) for j in range(5-i)]
            gk = [(i+j+k+3, chain(pw[i], t, pw[j], t, pw[k])) for i in range(5) for j in range(5-i) for k in range(5-i-j)]
            jobs = [(2, both, gw, g0, lambda A, B: tr3(mat(B, A))),
                    (2, {(2, 0, 0): 4*f, (1, 1, 0): 4*f, (1, 0, 1): 8*f}, gk, g0, lambda A, B: tr3(mat(B, A))),
                    (1, {(1, 0, 1): 4*f, (0, 1, 1): 4*f, (0, 0, 2): 8*f}, g1, g1, lambda A, B: tr3(mat(B, A))),
                    (2, {(1, 0, 0): 4*f, (0, 0, 1): 4*f}, g1, g0,
                     lambda A, B: padd(tr3(chain(t, B, A)), tr3(chain(B, t, A)))),
                    (1, {(0, 0, 0): mpf(4)}, g0, g0, lambda A, B: tr3(chain(t, B, t, A)))]
            for w, poly, LA, LB, contract in jobs:
                for a, A in LA:
                    for b, B in LB:
                        T = contract(A, B)
                        if T:
                            total = padd(total, T, -sg*w*integrate(poly, a, b, 1)/2)
        return total

    first, second = one(X), two(X)
    p, z = H-1, mpf(10)**-45
    square = mat(X, X)
    bare = plus(scale(X, p), scale(square, p*(p-1)/2))
    shifted = lambda s: one(scale(plus(X, bare, -s), 1/(1-s))).get((4, 0), 0)*(1-s)**p
    return (second[4, 0]/first[4, 0] + POLE_S*(shifted(z)-shifted(-z))/(2*z)/first[4, 0])/4


# ------------------------------------------------------------------ method 2, complete supersymmetric sum
def supersymmetric_sum():
    """Quarks and squarks with common masses 1+x, gluon, massless gluino and quartic coupling, in dimensional reduction.
    Returns the coefficient with charged pole masses as input and the share of the fermions at one loop."""
    five, f = range(5), 1/d
    X = [[{}, {}, {(1, 0): mpf(1)}], [{}, {}, {}], [{(1, 0): mpf(1)}, {}, {}]]
    squared = lambda x: plus(scale(x, 2), mat(x, x))
    times = lambda p, q: {k: v for k, v in _times(p, q).items()}

    def _times(p, q):
        out = {}
        for (a, b, g), x in p.items():
            for (c, e, h), y in q.items():
                out[a+c, b+e, g+h] = out.get((a+c, b+e, g+h), 0) + x*y
        return out

    def quark(pw, t, n):
        if n == 0:
            return [((i,), pw[i]) for i in five]
        if n == 1:
            return [((i, j), chain(pw[i], t, pw[j])) for i in five for j in range(5-i)]
        return [((i, j, k), chain(pw[i], t, pw[j], t, pw[k])) for i in five for j in range(5-i) for k in range(5-i-j)]

    def spinor(word):
        """polynomial and denominators of a Dirac trace; 'Q' stands for K - L (gluino line)."""
        slots, poly, a, b = [w for w in word if isinstance(w, tuple)], {}, 0, 0
        for choice in product((0, 1), repeat=len(slots)):
            it, letters, pk, pl, a, b = iter(choice), [], {0: mpf(1)}, {0: mpf(1)}, 0, 0
            for s in word:
                if isinstance(s, str):
                    letters.append(s)
                    continue
                c, q = next(it), {}
                for i, x in (pk if s[0] == "K" else pl).items():
                    for j, y in POWER[s[1]][c].items():
                        q[i+j] = q.get(i+j, 0) + x*y
                if s[0] == "K":
                    pk, a = q, a+s[1]+1
                else:
                    pl, b = q, b+s[1]+1
                if c:
                    letters.append(s[0])
            choices = [(letters, 1)]
            if "Q" in letters:
                i = letters.index("Q")
                choices = [(letters[:i]+["K"]+letters[i+1:], 1), (letters[:i]+["L"]+letters[i+1:], -1)]
            for w, s in choices:
                for (i, j, n), v in trace(tuple(w), 4).items():
                    for e1, x in pk.items():
                        for e2, y in pl.items():
                            key = (i+e1, j+e2, n)
                            poly[key] = poly.get(key, 0) + s*v*x*y
        return poly, a, b

    def one(x):
        pf, ps, F, S = powers(x), powers(squared(x)), {}, {}
        for t, s in ((T1, 1), (T3, -1)):
            for i in five:
                S = padd(S, tr3(chain(t, t, ps[i])), 2*s*I1(i+1))
                for j in range(5-i):
                    F = padd(F, tr3(chain(t, pf[i], t, pf[j])), -s*f*fermion_bubble(i, j)/2)
                    S = padd(S, tr3(chain(t, ps[i], t, ps[j])), -4*s*f*(I1(i+j+1)-I1(i+j+2)))
        return F.get((4, 0), 0), S.get((4, 0), 0)

    def two(x):
        pf, ps, total = powers(x), powers(squared(x)), {}
        word = lambda ns, L: sum((((L, n), "a") for n in ns), ())[:-1]
        both = {(1, 0, 0): mpf(1), (0, 1, 0): mpf(1), (0, 0, 1): mpf(2)}
        for t, s in ((T1, 1), (T3, -1)):
            def add(T, value):
                nonlocal total
                if T:
                    total = padd(total, T, s*value())
            g0 = [(i+1, ps[i]) for i in five]
            g1 = [(i+j+2, scale(chain(ps[i], t, ps[j]), -1)) for i in five for j in range(5-i)]
            gw = [(i+j+2, scale(chain(ps[i], t, t, ps[j]), -1)) for i in five for j in range(5-i)]
            gk = [(i+j+k+3, chain(ps[i], t, ps[j], t, ps[k])) for i in five for j in range(5-i) for k in range(5-i-j)]
            for nk, nl, w in ((2, 0, 2), (1, 1, 1)):                                  # quark and gluon
                for wk, A in quark(pf, t, nk):
                    for wl, B in quark(pf, t, nl):
                        P = spinor(("m",)+word(wk, "K")+("m",)+word(wl, "L"))
                        add(tr3(mat(A, B)), lambda: w*f*integrate(*P, 1)/2)
            jobs = [(2, both, gw, g0, lambda A, B: tr3(mat(B, A))),                   # squark and gluon
                    (2, {(2, 0, 0): 4*f, (1, 1, 0): 4*f, (1, 0, 1): 8*f}, gk, g0, lambda A, B: tr3(mat(B, A))),
                    (1, {(1, 0, 1): 4*f, (0, 1, 1): 4*f, (0, 0, 2): 8*f}, g1, g1, lambda A, B: tr3(mat(B, A))),
                    (2, {(1, 0, 0): 4*f, (0, 0, 1): 4*f}, g1, g0,
                     lambda A, B: padd(tr3(chain(t, B, A)), tr3(chain(B, t, A)))),
                    (1, {(0, 0, 0): mpf(4)}, g0, g0, lambda A, B: tr3(chain(t, B, t, A)))]
            for w, poly, LA, LB, contract in jobs:
                for a, A in LA:
                    for b, B in LB:
                        add(contract(A, B), lambda: -w*integrate(poly, a, b, 1))
            for poly, LA in (({(0, 0, 0): mpf(1)}, gw), ({(1, 0, 0): 4*f}, gk)):      # quartic coupling
                for a, A in LA:
                    for b, B in g0:
                        add(tr3(mat(A, B)), lambda: 2*integrate(poly, a, b, 0))
            for wk, A in quark(pf, t, 2):                                             # gluino, quark and squark
                P, a, _ = spinor(("Q",)+word(wk, "K"))
                for b, B in g0:
                    add(tr3(mat(A, B)), lambda: -2*f*integrate(P, a, b, 1))
            for wk, A in quark(pf, t, 0):
                P, a, _ = spinor(("Q",)+word(wk, "K"))
                for poly, LB in (({(0, 0, 0): mpf(1)}, gw), ({(0, 1, 0): 4*f}, gk)):
                    for b, B in LB:
                        add(tr3(mat(A, B)), lambda: 2*integrate(times(P, poly), a, b, 1))
            for wk, A in quark(pf, t, 1):
                P, a, _ = spinor(("Q",)+tuple("L" if c == "a" else c for c in word(wk, "K")))
                for b, B in g1:
                    add(tr3(mat(A, B)), lambda: 4*f*integrate(P, a, b, 1))
        return total

    # the vacuum energy without background cancels identically between the four contributions
    vac = {"gluon, quarks": -(4*I2(1, 1, 1)-2*I2(1, 1, 0)), "gluon, squarks": 4*I2(1, 1, 1)+I2(1, 1, 0),
           "quartic": I2(1, 1, 0), "gluino": -4*I2(1, 1, 0)}
    assert abs(sum(vac.values())) < 1e-60*abs(I2(1, 1, 1))
    F, S = one(X)
    pole = 2*gamma(EPS)/(1-2*EPS)                                                     # common pole mass
    pos, bare, z = powers(X, 1), [[{} for _ in range(3)] for _ in range(3)], mpf(10)**-45
    for j in range(1, 5):
        bare = plus(bare, scale(pos[j], binomial(d-3, j)))

    def shifted(s):
        new = scale(plus(X, bare, -s), 1/(1-s))
        new[1][1] = dict(new[0][0])
        return sum(one(new))*(1-s)**(d-2)
    second = two(X)
    assert all(abs(second.get((n, 0), 0)) < 1e-40 for n in range(4))
    return (second[4, 0] + pole*(shifted(z)-shifted(-z))/(2*z))/(F+S)/4, F/(F+S)


# ------------------------------------------------------------------ method 3
def kaehler():
    """T from K = Tr f(M2[V]), M2 = exp(-2vt) M exp(2vt) M: for f = x^n the coefficient of v^2 delta^4 is P(n)."""
    from fractions import Fraction as Q

    def poly_mul(p, q):
        out = {}
        for (a, b), x in p.items():
            for (c, e), y in q.items():
                if a+c <= 2 and b+e <= 4:
                    out[a+c, b+e] = out.get((a+c, b+e), 0) + x*y
        return out

    def mul(A, B):
        R = [[{} for _ in range(3)] for _ in range(3)]
        for i, j, k in product(range(3), repeat=3):
            if A[i][k] and B[k][j]:
                for key, v in poly_mul(A[i][k], B[k][j]).items():
                    R[i][j][key] = R[i][j].get(key, 0) + v
        return R
    unit = [[{(0, 0): Q(1)} if i == j else {} for j in range(3)] for i in range(3)]
    M = [[{(0, 0): Q(1)}, {}, {(0, 1): Q(1)}], [{}, {(0, 0): Q(1)}, {}], [{(0, 1): Q(1)}, {}, {(0, 0): Q(1)}]]

    def coefficient(n):
        total = Q(0)
        for t, s in (([[0, 1, 0], [1, 0, 0], [0, 0, 0]], 1), ([[1, 0, 0], [0, -1, 0], [0, 0, 0]], -1)):
            def exp(sign):                                # exp(2 sign v t/2) to second order, t^2 = 1 on the doublet
                R = [[{} for _ in range(3)] for _ in range(3)]
                for i, j in product(range(3), repeat=2):
                    if i == j:
                        R[i][j] = {(0, 0): Q(1), (2, 0): Q(1, 2) if i < 2 else Q(0)}
                    if t[i][j]:
                        R[i][j][1, 0] = R[i][j].get((1, 0), 0) + sign*Q(t[i][j])
                return R
            X, Y = mul(mul(exp(-1), M), mul(exp(1), M)), unit
            for _ in range(n):
                Y = mul(Y, X)
            total += s*sum(Y[i][i].get((2, 4), 0) for i in range(3))
        return total
    P = lambda n: -Q(n*n*(n-1), 2)
    assert all(coefficient(n) == P(n) for n in range(7))
    first, second = -Q(1, 2), -Q(2)                       # P'(1), P''(1)
    # one loop f = -x(L-1), two loops f = +(C g^2/16 pi^2) x(2 L^2 - 8 L), pole mass m = M(1 + (C g^2/16 pi^2)(4 - 2L))
    a, b, q = 2, -8, 8
    ratio = -(a*second + b*first)/first                   # at mu = M in running masses, units C g^2/(16 pi^2)
    return (ratio + 16 - q)/4


if __name__ == "__main__":
    close = lambda x, a, b: abs(x - mpf(a)/b) < mpf(10)**-14
    values = [method_one(xi) for xi in (0, 1)]
    print("fermions, diagrams, xi = 0 and 1:", [nstr(v, 14) for v in values], "= 25/12")
    assert all(close(v, 25, 12) for v in values)
    charged, all_three = background_fermion()
    print("fermions, background, input charged pole masses:   r(e) =", [nstr(v, 8) for v in charged])
    print("fermions, background, input all three pole masses: r(e) =", [nstr(v, 8) for v in all_three])
    assert close(charged[0], 25, 12) and close(charged[1], 1, 1) and close(all_three[0], 5, 24)
    split, mixing, susy = background_scalar(1, 0, 0, 0), background_scalar(0, 0, 0, 1), background_scalar(1, 0, 1, 2)
    print("scalars, gluon exchange: splitting %s, mixing %s, supersymmetric masses %s" % tuple(nstr(v, 14) for v in (split, mixing, susy)))
    assert close(split, 9, 4) and close(mixing, 5, 2) and close(susy, 35, 12)
    # Djouadi et al., hep-ph/9710438: (2/3)(alpha_s/pi) F1/F0 for colour triplets, that is r = F1/(2 F0)
    x = 1 + mpf(10)**-8
    F0 = x + 1 - 2*x/(x-1)*log(x)
    F1 = x + 1 - 2*x/(x-1)*log(x)*(2+x*log(x)) + (x+1)*x**2/(x-1)**2*log(x)**2 - 2*(x-1)*polylog(2, 1-x)
    print("published squark formula at equal masses:", nstr(F1/F0/2, 10))
    assert abs(F1/F0/2 - split) < 1e-7
    total, share = supersymmetric_sum()
    print("complete supersymmetric sum: r = %s, share of the fermions at one loop %s" % (nstr(total, 14), nstr(share, 10)))
    print("the same from the effective Kaehler potential:", kaehler())
    assert close(total, 2, 1) and close(share, 4, 5) and kaehler() == 2
    a_s = mpf("0.0885")
    print("octets, C_R = 3, alpha_s(1 TeV) = 0.0885: complete correction %+.3f, one-loop bounds 0.190 and 0.063 become %.3f and %.3f"
          % (6*a_s/mp.pi, .1896*(1+6*a_s/mp.pi), .0632*(1+6*a_s/mp.pi)))
    print("all checks passed")
