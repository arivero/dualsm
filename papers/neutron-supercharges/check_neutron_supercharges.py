"""Independent checks for the two SUSY-breaking responses in papers/neutron-supercharges/README.md.

Use Python 3 and mpmath. These checks cover colour, Fermi statistics,
threshold integrals and RG derivatives. They do not simulate QCD.
"""

from collections import defaultdict
from itertools import permutations
from math import prod
import mpmath as mp

mp.mp.dps = 55
Q = mp.mpf


def parity(values):
    return prod(-1 if a > b else 1 for i, a in enumerate(values)
                for b in values[i+1:])


def color_check():
    """Contract the two fundamental legs with the full SU(3) completeness tensor."""
    for i, j, k in permutations(range(3)):
        ans = 0
        for a, b, c in permutations(range(3)):
            if c == k:
                ans += parity([a, b, c]) * (3*(a == j)*(b == i) - (a == i)*(b == j))
        assert ans == -4*parity([i, j, k])  # multiply through by six


def baryon(first, second, last):
    """Expand spin-up ε_{abc}(first^a second^b)last^c in an exterior algebra."""
    coeff = defaultdict(int)
    for colors in permutations(range(3)):
        for spin, sign in [((0, 1, 0), 1), ((1, 0, 0), -1)]:
            triple = list(zip([first, second, last], colors, spin))
            if len(set(triple)) == 3:
                coeff[tuple(sorted(triple))] += parity(colors)*sign*parity(triple)
    return {key: value for key, value in coeff.items() if value}


def spin_check():
    assert not baryon('d', 'd', 'u')
    for last in ['d', 'dR']:
        ref = baryon('u', 'd', last)
        swap = baryon('d', 'u', last)
        assert ref and all(swap[k] == -v for k, v in ref.items())
    # Cyclic Schouten cancellation for three undifferentiated LLL pairings.
    total = defaultdict(int)
    for row in [('u','d','s'), ('d','s','u'), ('s','u','d')]:
        for k, v in baryon(*row).items():
            total[k] += v
    assert not any(total.values())


def dressing(r):
    # All masses are quoted in units of the gluino mass.
    I = mp.quad(lambda t: t / ((t+r)**2 * (t+1)), [0, r, 1, mp.inf])
    J = mp.quad(lambda t: t / ((t+r)**3 * (t+1)), [0, r, 1, mp.inf])
    if r == 1:
        assert mp.almosteq(I, Q(1)/2) and mp.almosteq(J, Q(1)/6)
    else:
        F = lambda z: (z-1-mp.log(z))/(z-1)**2
        assert abs(F(r)-I) < Q('1e-45')
        assert abs(-mp.diff(F, r)/2-J) < Q('1e-45')
    return I, J, -r*J/I, 1-I/(r*J)


def log_mu_over_lambda(a, b, b1):
    """Two-loop RG time. A constant choice for each Lambda drops out."""
    return 1/(2*b*a) + Q(b1)/(2*b*b)*mp.log(b*a/(1+b1*a/b))


def log_rgi_over_mass(a, b, b1, gamma):
    return -gamma/(2*b)*mp.log(b*a/(1+b1*a/b))


def thresholds(a0, log_M, log_s):
    # Solve T = 72^(1/4) a(T) |s| after shifting both log inputs.
    # The reference solution has a(T0) = a0, with all constants subtracted.
    H = lambda x: log_mu_over_lambda(x, 3, -14)
    def equation(log_ratio):
        return H(a0*mp.exp(log_ratio)) - H(a0) - log_s - log_ratio + log_M
    logr = mp.findroot(equation, Q(0))
    a = a0*mp.exp(logr)
    logT = log_s + logr
    logL = logT - log_mu_over_lambda(a, 7, 26) + log_mu_over_lambda(a0, 7, 26)
    logm = (log_rgi_over_mass(a, 7, 26, Q(8)) -
            log_rgi_over_mass(a, 3, -14, Q(16)/3))
    return logL, logm

def check_slopes(a, c):
    eps = Q('1e-10')
    def slopes(i, j):
        up = thresholds(a, i*eps, j*eps)
        dn = thresholds(a, -i*eps, -j*eps)
        return tuple((x-y)/(2*eps) for x, y in zip(up, dn))
    def contract(p):
        return c*p[0]+(1-c)*p[1]
    soft, adj, fixed_f = slopes(0, 1), slopes(1, 0), slopes(1, -1)
    assert abs(contract(soft)+contract(adj)-c) < Q('1e-18')
    assert abs(contract(fixed_f)-contract(adj)+contract(soft)) < Q('1e-18')
    nlo_A = Q(4)/7 + Q(8)*a/49
    nlo_B = -Q(40)*a/21
    assert max(abs(soft[0]-nlo_A), abs(soft[1]-nlo_B)) < 100*a*a
    return contract(soft), contract(adj), contract(fixed_f)


def main():
    color_check()
    spin_check()
    print('I, J4, R/U, (R+U)/R')
    for r in [Q(1), Q(8)/9]:
        print(*[mp.nstr(x, 14) for x in dressing(r)])
    c = Q('0.689616')  # conditional neutron response input
    for a in map(Q, ['0.00001','0.0001','0.001','0.007']):
        vals = check_slopes(a, c)
        print('implicit running example', a, *[mp.nstr(x, 10) for x in vals])
    a = Q('0.007')
    sb = c*(Q(4)/7+8*a/49) - (1-c)*40*a/21
    print('truncated to first order in a', *[mp.nstr(x, 10) for x in (sb,c-sb,c-2*sb)])
    assert abs(3*sb-4*(c-sb)-7*a*(8*c/49-40*(1-c)/21)) < Q('1e-45')
    print('all checks passed')


if __name__ == '__main__':
    main()
