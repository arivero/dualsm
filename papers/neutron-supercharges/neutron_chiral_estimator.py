"""Euclidean three-time test of Eq. (14) in papers/neutron-supercharges/README.md.

Input CSV columns: t, C_LL, C_RR, Re_C_LR, Im_C_LR. Use the same
time units for t and 1/m_pi. All three rest-frame spin half-traces
must have common source/sink conventions. No fitted pole parameters.
Use on ensemble means or each resampled mean, never average per-field
logarithms. One estimate at nonzero pion mass is not a chiral limit.
"""

import argparse
import csv
import mpmath as mp


def kernel(z, k):
    if not (0 < k < 1 and z >= 0):
        raise ValueError("require 0 < kappa < 1 and z >= 0")
    if z == 0:
        return (1-k)**-2 + (1+k)**-2 - 2
    def integrand(u):
        # exp(-(1-k)u) (1-exp(-ku))^2 = 2 exp(-u) (cosh(ku)-1)
        return (mp.exp(-(1-k)*u) * mp.expm1(-k*u)**2
                * (u*u-z*z)**mp.mpf('1.5')/(u*u))
    return mp.quad(integrand, [z, z+1, mp.inf])


def logs(row):
    ll, rr, lr = row
    if ll <= 0 or rr <= 0 or abs(lr) == 0:
        raise ValueError("positive diagonal and nonzero mixed block required")
    same = mp.log(ll)+mp.log(rr)
    cross = 2*mp.log(abs(lr))
    return same+cross, same-cross


def box_kernels(z, k, aspect):
    """Free Nπ momentum sum in a periodic cube. aspect=L/t, z=m_pi*t.

    This implements only the leading p-regime shape. The zero mode contributes
    to S, not P. The sphere cutoff is at (1-k)*|p|t >= 40.
    """
    import math
    import numpy as np
    z, k, aspect = float(z), float(k), float(aspect)
    if not (0 < k < 1 and aspect > 0 and z > 0):
        raise ValueError("the finite-volume sum requires positive z,L and 0<k<1")
    if z*aspect < 4:
        print("warning: m_pi L below 4; finite-volume chiral effects can be large")
    spacing = 2*math.pi/aspect
    radius = math.ceil(max(40, z+30) / ((1-k)*spacing))
    if radius > 400:
        raise ValueError("large mode count; use the infinite-volume kernel or smaller step")
    # Fold all lattice images of equal |n|² together via two fast convolutions.
    size = 1 << (3*radius**2).bit_length()
    single = np.zeros(size)
    single[np.arange(1, radius+1)**2] = 2
    single[0] = 1
    counts = np.rint(np.fft.irfft(np.fft.rfft(single)**3, n=size))
    if counts.min() < 0 or int(counts.sum()) != (2*radius+1)**3:
        raise ArithmeticError("shell count inconsistent")
    counts = counts[:radius*radius+1]
    p2 = np.arange(len(counts))*spacing**2
    w = np.sqrt(p2+z*z)
    factor = 2*math.pi**2 / aspect**3
    diff = np.exp(-(1-k)*w) * np.expm1(-k*w)**2
    JP = factor*np.sum(counts * p2/(w**3) * diff)
    BS = factor*np.sum(counts * np.exp(-w)/w)
    return mp.mpf(float(JP)), mp.mpf(float(BS))


def shapes(z, k, aspect=None):
    if aspect is None:
        return kernel(z, k), z*mp.besselk(1, z) if z else mp.mpf(1)
    return box_kernels(z, k, aspect)


def positive_parity(values, pion_mass, t, k, length=None):
    """Ordinary parity projection as a separate infrared control."""
    if len(values) != 3 or min(values) <= 0 or t <= 0 or not 0 < k < 1:
        raise ValueError("three positive means and valid times required")
    shape, _ = shapes(t*pion_mass, k, length/t if length is not None else None)
    a, b, c = map(mp.log, values)
    return -mp.pi*t*t*(a-2*b+c)/(2*shape)


def three_times(rows, pion_mass, t, k, length=None):
    z = t*pion_mass
    if t <= 0 or z < 0 or not 0 < k < 1:
        raise ValueError("invalid physical times or mass")
    left, middle, right = [logs(pair) for pair in rows]
    diff = left[0]+right[0]-2*middle[0]
    JP, zK = shapes(z, k, length/t if length is not None else None)
    c3 = -mp.pi*t*t*diff/(8*JP)
    invF2 = 4*mp.pi**2*t*t*middle[1]/(3*zK)
    return c3, invF2


def estimate_csv(filename, pion_mass, t, step, length=None, positive=False):
    table = {}
    with open(filename, encoding='utf-8', newline='') as f:
        for record in csv.DictReader(f):
            time = mp.mpf(record['t'])
            if time in table:
                raise ValueError("one ensemble mean per time is required")
            if positive:
                table[time] = mp.mpf(record['C_plus'])
            else:
                table[time] = (mp.mpf(record['C_LL']), mp.mpf(record['C_RR']),
                               mp.mpc(record['Re_C_LR'], record['Im_C_LR']))
    chosen = []
    for requested in [t-step, t, t+step]:
        matches = [row for key, row in table.items()
                   if mp.almosteq(key, requested, rel_eps=mp.mpf('1e-14'))]
        if len(matches) != 1:
            raise ValueError(f"missing or ambiguous time {requested}")
        chosen.append(matches[0])
    if positive:
        c3 = positive_parity(chosen, pion_mass, t, step/t, length)
        print("single positive-parity control only; finite-mass c3 in squared time units",
              mp.nstr(c3, 10))
        return
    c3, invF2 = three_times(chosen, pion_mass, t, step/t, length)
    print("finite-mass diagnostic only")
    print("z, kappa", mp.nstr(t*pion_mass), mp.nstr(step/t))
    print("estimated c3, inverse F^2 in squared time units",
          mp.nstr(c3, 10), mp.nstr(invF2, 10))
    if invF2 <= 0:
        print("warning: nonpositive inverse F^2, inspect statistics and source matching")


def self_test():
    # Integrate the momentum-space soft N-pion phase space directly.
    # This is an algebra/quadrature check, not a lattice ensemble.
    m0, g, F = map(mp.mpf, ('0.91', '1.2', '0.087'))
    c3 = -3*g*g/(32*mp.pi*F*F)
    z, k = mp.mpf('1.5'), mp.mpf('0.4')
    amplitudes = [mp.mpc('0.35','0.49'), mp.mpc('-1.1','0.07')]
    traces = []
    for r in (1-k, mp.mpf(1), 1+k):
        def density(p, sign):
            w = mp.sqrt(p*p+z*z)
            return p*p/w*mp.exp(-r*w)*(sign+g*g*p*p/(w*w))
        traces.append([3*mp.quad(lambda p: density(p, sign), [0,1,mp.inf])
                       /(16*mp.pi**2*F*F) for sign in (1,-1)])
    errors = []
    for t in map(mp.mpf, ('25','100','400','1600')):
        m = m0 + mp.mpf('1.4')*(z/t)**2 + c3*(z/t)**3
        rows = []
        for r, (same, mixed) in zip((1-k, 1, 1+k), traces):
            base = mp.exp(-m*r*t)
            x, y = amplitudes
            rows.append((abs(x)**2*base*(1+same/t**2),
                         abs(y)**2*base*(1+same/t**2),
                         x*y.conjugate()*base*(1+mixed/t**2)))
        result = three_times(rows, z/t, t, k)
        error = max(abs(result[0]/c3-1), abs(result[1]*F*F-1))
        errors.append(error)
        print("analytic control t, c3, inverse F^2, max relative deviation",
              *[mp.nstr(value, 10) for value in (t, *result, error)])
        scaled = [(4*ll, 9*rr, 6j*lr) for ll, rr, lr in rows]
        repeat = three_times(scaled, z/t, t, k)
        assert max(abs(u-v) for u, v in zip(repeat,result)) < mp.mpf('1e-22')
    assert all(hi < lo/10 for hi, lo in zip(errors[1:],errors))
    assert errors[-1] < mp.mpf('1e-5')
    assert abs(kernel(mp.mpf(0),mp.mpf('.5'))-mp.mpf(22)/9) < mp.mpf('1e-25')
    # Compare independent finite-volume mode counting at large L/t.
    finite = shapes(z, k, 24)
    infinite = shapes(z, k)
    assert max(abs(p/q-1) for p,q in zip(finite, infinite)) < mp.mpf('1e-10')
    pvalues = [mp.exp(-m*r*t)*(1+(s+p)/(2*t*t))
               for r, (s,p) in zip((1-k, 1, 1+k), traces)]
    assert abs(positive_parity(pvalues, z/t, t, k)/c3 - 1) < mp.mpf('1e-5')
    print("soft limit and source rephasing checks passed")


if __name__ == '__main__':
    mp.mp.dps = 42
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv')
    parser.add_argument('--pion-mass', type=mp.mpf)
    parser.add_argument('--time', type=mp.mpf)
    parser.add_argument('--step', type=mp.mpf)
    parser.add_argument('--length', type=mp.mpf, help='periodic spatial length in time units')
    parser.add_argument('--positive', action='store_true', help='use t,C_plus instead of chiral data')
    args = parser.parse_args()
    if args.csv:
        if None in (args.pion_mass, args.time, args.step):
            parser.error("--csv requires --pion-mass, --time, --step")
        estimate_csv(args.csv, args.pion_mass, args.time, args.step, args.length, args.positive)
    else:
        self_test()
