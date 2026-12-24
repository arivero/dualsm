"""Pairs and mesons of one confining Sp(2k) with three quark-like families of constituents, one down singlet S being light.

Constituents: Q = (3,2;1/6), U = (3,1;2/3), D = (3,1;-1/3), three families each. The third D is called S.
Goldstone bosons of SU(2N) -> Sp(2N), N = 36: mesons a b-bar (colour 1 or 8) and pairs a b (colour 3bar with symmetric labels, 6 with
antisymmetric labels), with their antiparticles. Squared mass, first order in masses and gauge couplings:
    M^2 = (X_a + X_b)/2 + c [C2(colour) + r2 C2(weak) + rY Y^2],   r2 = alpha_2/alpha_s, rY = alpha'/alpha_s.
usage: python3 scripts/one_light_singlet.py
"""
from collections import Counter
from fractions import Fraction as F
import itertools

FIELDS = [('Q%d' % i, 2, F(1, 6)) for i in (1, 2, 3)] + [('U%d' % i, 1, F(2, 3)) for i in (1, 2, 3)] + [('D1', 1, F(-1, 3)), ('D2', 1, F(-1, 3)), ('S', 1, F(-1, 3))]
C_COLOUR = {'1': F(0), '3b': F(4, 3), '8': F(3), '6': F(10, 3)}
C_WEAK = {1: F(0), 2: F(3, 4), 3: F(2)}


def spectrum(x, r2=0, ry=0, c=1):
    """list of (M^2, colour, weak dimension, Y, name, number of real states); x = X/c, or a dictionary for the kinds Q, U, D"""
    x = x if isinstance(x, dict) else dict.fromkeys('QUD', x)
    mass = {n: (0 if n == 'S' else x[n[0]]) for n, _, _ in FIELDS}
    out = []

    def add(name, a, b, colour, weak, y, real):
        dim = {'1': 1, '3b': 3, '8': 8, '6': 6}[colour] * weak
        out.append(((mass[a] + mass[b]) / 2 + c * (C_COLOUR[colour] + r2 * C_WEAK[weak] + ry * y * y), colour, weak, y, name, dim * real))

    for (a, wa, ya), (b, wb, yb) in itertools.combinations_with_replacement(FIELDS, 2):
        weak_all = {(1, 1): [(1, 's')], (1, 2): [(2, '-')], (2, 1): [(2, '-')], (2, 2): [(1, 'a'), (3, 's')]}[wa, wb]
        for w, sym in weak_all:
            # pairs a b with antiparticles: labels = (field, weak index); colour 3bar needs symmetric labels, colour 6 antisymmetric ones
            for colour, need in (('3b', 's'), ('6', 'a')):
                if a == b and sym != need:
                    continue
                add(a + ' ' + b, a, b, colour, w, ya + yb, 2)
            # mesons a b-bar; for a = b they are real. The overall singlet is removed by the anomaly.
            for colour in ('1', '8'):
                add(a + ' anti-' + b, a, b, colour, w, ya - yb, 1 if a == b else 2)
    return out


def light_side(x, r2=0, ry=0):
    wanted = [s for s in spectrum(x, r2, ry) if 'S' in s[4].replace('anti-', '').split() and s[1] in ('1', '3b')]
    other = [s for s in spectrum(x, r2, ry) if s not in wanted]
    return max(s[0] for s in wanted), min(s[0] for s in other), wanted, other


if __name__ == '__main__':
    total = sum(s[5] for s in spectrum(F(3)))
    print('all states %d, expected dim SU(72) - dim Sp(72) + 1 = %d' % (total, (72 ** 2 - 1) - 36 * 73 + 1))
    top, bottom, wanted, other = light_side(F(3))
    print('X = 3c: heaviest state with S in colour 1 or 3bar: %s c, lightest other state: %s c, gap %s c' % (top, bottom, bottom - top))
    lowest = min(s[0] for s in other)
    print('at the lower edge of the other side:', sorted({(s[1], s[2], s[4]) for s in other if s[0] == lowest})[:4], '...')
    count = Counter()
    for m, colour, weak, y, name, n in wanted:
        for t3 in ([F(0)] if weak == 1 else [F(1, 2), F(-1, 2)]):
            count[colour, abs(t3 + y) if colour == '1' else t3 + y] += n // (weak * (3 if colour == '3b' else 1))
    print('below the gap, real states per colour component: ', {'%s charge %s' % (k[0], k[1]): v for k, v in sorted(count.items(), key=str)}, 'sum', sum(count.values()))
    print('weak doublets below the gap:', [(s[4], s[1], str(s[3])) for s in wanted if s[2] == 2])
    window = [F(k, 300) for k in range(0, 1500) if light_side(F(k, 300))[0] < light_side(F(k, 300))[1]]
    best = max(((light_side(F(k, 60))[1] - light_side(F(k, 60))[0]), F(k, 60)) for k in range(120, 240))
    print('without weak force: gap for X/c between %.3f and %.3f, largest gap %s c at X = %s c' % (float(window[0]), float(window[-1]), best[0], best[1]))
    for r2 in (F(1, 10), F(1, 5), F(11, 50), F(9, 40), F(3, 10)):
        g = max(light_side(F(k, 120), r2, r2 / 3)[1] - light_side(F(k, 120), r2, r2 / 3)[0] for k in range(240, 480))
        print('alpha_2/alpha_s = %.3f (hypercharge a third of it): largest gap %.4f c' % (float(r2), float(g)))
    print('\nwith weak force and hypercharge, masses chosen so that all wanted antitriplets lie at T = c (17/6 + rY/9):')
    for r2, ry in ((F(3, 10), F(1, 10)), (F(46, 100), F(15, 100)), (F(8, 9), F(0)), (F(1), F(0))):  # Theorem 2 needs r2 <= 8/9 + 5/27 rY
        t0 = F(17, 6) + ry / 9
        x = {'Q': 2 * (t0 - F(4, 3) - F(3, 4) * r2 - ry / 36), 'U': 2 * (t0 - F(4, 3) - ry / 9), 'D': 2 * (t0 - F(4, 3) - 4 * ry / 9)}
        spec = spectrum(x, r2, ry)
        good = [t for t in spec if 'S' in t[4].replace('anti-', '').split() and t[1] in ('1', '3b')]
        rest = [t for t in spec if t not in good]
        neutral = [t for t in rest if t[1:4] == ('1', 1, 0)]
        first = min(t for t in rest if t not in neutral)
        top = max(t[0] for t in good)
        print('  alpha_2/alpha_s %.2f, alpha_Y/alpha_s %.2f: masses X_Q %.2f, X_U %.2f, X_D %.2f; distance to the next state with a charge %s = 1/6 - rY/9: %s; without charge below: %d real states (%s)' % (
            r2, ry, x['Q'], x['U'], x['D'], first[0] - top, first[0] - top == F(1, 6) - ry / 9, sum(t[5] for t in neutral if t[0] < first[0]),
            ', '.join(sorted({t[4][0] + ' anti-' + t[4].split('-')[1][0] for t in neutral if t[0] < first[0]}))))
