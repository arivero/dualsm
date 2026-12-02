"""Takagi reconstruction and interval certificates for a shared SU(5) family profile.

Python 3, NumPy, mpmath. Pass --certify for the global phase and input-box checks.
"""

import argparse
from itertools import product

import numpy as np
from mpmath import iv

from verify_flavour_mediator import DATA


# Antusch et al., Eqs. (2.4)-(2.5) and SM Table 2, PDG-2024-input columns.
# Coordinates are u,c,t,d,s,b, three sines at MZ (angles at 1e16 GeV), CKM phase.
ERRORS = {
    'MZ': (.15e-6, .06e-3, .004, .02e-5, .04e-4, .009e-2,
           .0008, .00041, .00008, .023),
    '1e16 GeV': (.07e-6, .03e-3, .0048, .01e-5, .02e-4, .006e-2,
                 .00082, .00047, .00009, .023),
}
# Explicit witnesses found by a two-angle numerical minimization. The lower
# certificates cover the whole torus independently of that minimization.
WITNESSES = {'MZ': ((3.580269, 5.958695), 503.038, 503.040),
             '1e16 GeV': ((3.626208, 6.030891), 365.493, 365.495)}
# (minimize ||A|| or ||A^{-1}||, witness phases, norm lower and upper).
TWO_PASSES = {
    'MZ': [('direct', (3.171421, 5.571877), 28.6164, 28.6167),
           ('inverse', (4.572150, 5.534709), 16.7492, 16.7494)],
    '1e16 GeV': [('direct', (3.200659, 5.601006), 17.9286, 17.9288),
                 ('inverse', (4.611217, 5.532549), 19.3923, 19.3926)],
}
FREQUENCIES = np.array([[0, 0], [1, 0], [0, 1]])
DIFFERENCES = FREQUENCIES[:, None, :] - FREQUENCIES[None, :, :]
iv.dps = 35


def conj(z):
    return iv.mpc(z.real, -z.imag)


def adjoint(m):
    return iv.matrix([[conj(m[i,j]) for i in range(m.rows)] for j in range(m.cols)])


def scalar(value):
    return iv.mpf(str(value))


def coordinates(label):
    up, down, sines, cp = DATA[label]
    angles = sines if label == 'MZ' else (.22708, .04743, .00419)
    return [*up, *down, *angles, cp]


def ckm_intervals(label, parameters):
    """Standard CKM with real or interval-valued coordinates."""
    sines = parameters[6:9]
    if label != 'MZ':
        sines = [iv.sin(angle) for angle in sines]
    s12, s23, s13 = sines
    c12, c23, c13 = [iv.sqrt(1 - sine**2) for sine in sines]
    z = iv.exp(iv.j * parameters[9])
    return [[c12*c13, s12*c13, s13*conj(z)],
            [-s12*c23-c12*s23*s13*z, c12*c23-s12*s23*s13*z, s23*c13],
            [s12*s23-c12*c23*s13*z, -c12*s23-s12*c23*s13*z, c23*c13]]


def rank_one_terms(label):
    pars = [scalar(x) for x in coordinates(label)]
    up, down = pars[:3], pars[3:6]
    V = ckm_intervals(label, pars)
    k = (iv.fprod(up) / iv.fprod(down)**2)**(iv.mpf(1)/3)
    direct, inverse = [], []
    for a in range(3):
        f = iv.matrix([conj(V[a][j])/down[j] for j in range(3)])
        g = iv.matrix([V[a][j]*down[j] for j in range(3)])
        direct.append(f*f.T * (up[a]/k))
        inverse.append(g*g.T * (k/up[a]))
    return direct, inverse


def mid_matrix(m):
    return np.array([[complex(float(m[i,j].real.mid), float(m[i,j].imag.mid)) for j in range(3)] for i in range(3)])


def phase_matrix(terms, z):
    return sum((terms[i]*z[i] for i in range(3)), iv.zeros(3))


def bound_largest(matrix):
    """Upper bound from interval Sylvester minors of b^2 I - M^dagger M."""
    estimate = np.linalg.norm(mid_matrix(matrix), 2)
    b = scalar(estimate + 1e-8)
    gram = b**2 * iv.eye(3) - adjoint(matrix)*matrix
    a, d, f = [gram[i,i].real for i in range(3)]
    u, v, w = gram[0,1], gram[0,2], gram[1,2]
    second = a*d - abs(u)**2
    third = (a*d*f + 2*(u*w*conj(v)).real - a*abs(w)**2
             - d*abs(v)**2 - f*abs(u)**2)
    assert min(a.a, second.a, third.a) > 0
    return b


def numerical_terms(terms):
    return np.array([mid_matrix(m) for m in terms])


def unit_vector(v):
    # Scale the explicit approximate witnesses by an upper bound on their norm.
    v = iv.matrix([iv.mpc(scalar(z.real), scalar(z.imag)) for z in v])
    norm_upper = iv.sqrt(sum(abs(z)**2 for z in v)).b
    return v / norm_upper


def middle_coefficients(terms, phases, interval_terms=None, interval_phases=None):
    mats = terms * phases[:, None, None]
    left, _, right_h = np.linalg.svd(mats.sum(axis=0))
    u, v = left[:, 0], right_h[0].conj()
    if interval_terms is None:
        return np.einsum('i,aij,j->a', u.conj(), mats, v)
    left_witness, right_witness = adjoint(unit_vector(u)), unit_vector(v)
    return [(left_witness*m*right_witness)[0]*z for m, z in zip(interval_terms, interval_phases)]


def cover_phases(terms, target):
    """Each accepted dyadic square has its own rigorous dual-norm witness."""
    approx = [numerical_terms(t) for t in terms]
    modes = DIFFERENCES
    sizes = np.sum(abs(modes), axis=2)**2
    stack = [(0, 0, 0)]
    boxes = 0
    while stack:
        level, ix, iy = stack.pop()
        boxes += 1
        denominator = 2**level
        h = np.pi/denominator
        a, b = (2*ix+1), (2*iy+1)
        z = np.exp(1j*np.array([0, a*h, b*h]))
        p = middle_coefficients(approx[0], z)
        q = middle_coefficients(approx[1], z.conj())
        c = p[:,None]*q[None,:]
        grad = np.einsum('ij,ijk->k', c.imag, modes)
        quick = c.real.sum()-sum(abs(grad))*h - h**2*np.sum(abs(c)*sizes)/2
        if quick > target:
            h_iv = iv.pi/denominator
            z_iv = [iv.mpc(1), iv.exp(iv.j*a*h_iv), iv.exp(iv.j*b*h_iv)]
            p = middle_coefficients(approx[0], z, terms[0], z_iv)
            q = middle_coefficients(approx[1], z.conj(), terms[1], [conj(t) for t in z_iv])
            value, gx, gy, remainder = (iv.mpf(0) for _ in range(4))
            for i, j in product(range(3), repeat=2):
                c = p[i]*q[j]
                value += c.real
                dx, dy = map(int, modes[i,j])
                gx -= c.imag*dx
                gy -= c.imag*dy
                remainder += abs(c)*(abs(dx)+abs(dy))**2
            lower = value - h_iv*(abs(gx)+abs(gy)) - h_iv**2*remainder/2
            if lower.a > scalar(target):
                continue
        assert level < 25, 'requested lower bound was not certified'
        stack.extend((level+1, 2*ix+i, 2*iy+j) for i, j in product(range(2), repeat=2))
    return boxes


def gap_bounds(label, parameters, signed=False):
    """Interval triangle bounds with normalization monomials grouped before evaluation."""
    up, down = parameters[:3], parameters[3:6]
    V = ckm_intervals(label, parameters)
    # Phase-factor modulus is exactly one, also when the phase varies over an interval.
    moduli = [[abs(z)**2 for z in row] for row in V]
    s13 = parameters[8] if label == 'MZ' else iv.sin(parameters[8])
    moduli[0][2] = s13**2
    y_factors = [iv.fprod(up[l]**(iv.mpf(3*int(l==i)-1)/3) for l in range(3)) for i in range(3)]
    d_factors = [iv.fprod(down[l]**(iv.mpf(2-6*int(l==j))/3) for l in range(3)) for j in range(3)]
    aa, bb = [], []
    for i, y in enumerate(y_factors):
        aa.append(sum(y*d_factors[j]*moduli[i][j] for j in range(3)))
        bb.append(sum(moduli[i][j]/(y*d_factors[j]) for j in range(3)))
    xlo, zlo = (aa[1]-aa[0]-aa[2]).a, (bb[0]-bb[1]-bb[2]).a
    if signed:
        return xlo / iv.sqrt(sum(bb).b), zlo / iv.sqrt(sum(aa).b)
    xlo, zlo = max(0, xlo), max(0, zlo)
    return (xlo**2 / sum(bb).b, zlo**2 / sum(aa).b, xlo*zlo)


def cover_errors(label):
    """Split marginal-error boxes until both triangle gaps exceed 1.01 squared."""
    center = [scalar(v) for v in coordinates(label)]
    errors = [scalar(v) for v in ERRORS[label]]

    def estimate(box):
        pars = [x+iv.mpf(pair)*e for x, e, pair in zip(center, errors, box)]
        return gap_bounds(label, pars, signed=True)

    first = [(-3, 3)]*len(center)
    stack = [(first, estimate(first))]
    visited = 0
    while stack:
        box, gaps = stack.pop()
        visited += 1
        if min(g.a for g in gaps) > scalar(1.01):
            continue
        # Choose a split by its two children's weakest margins. The choice only
        # affects cost; the actual acceptance comparison uses interval endpoints.
        best_score = -np.inf
        for i, (low, high) in enumerate(box):
            mid = (low+high)/2
            children = []
            for interval in [(low, mid), (mid, high)]:
                child = box[:i]+[interval]+box[i+1:]
                children.append((child, estimate(child)))
            margins = [min(float(g.a) for g in bounds) for _, bounds in children]
            score = min(margins)+0.1*sum(margins)
            if score > best_score:
                best_score, best_children = score, children
        stack.extend(best_children)
        assert visited < 10000, 'input box budget exceeded'
    return visited


def positive_root(m):
    values, vectors = np.linalg.eigh(m)
    assert values[0] > 0
    return (vectors*np.sqrt(values))@vectors.conj().T


def canonical_example(target_up, down, transfer, higgs):
    """Solve the full tree-level kinetic normalization with two messenger routes."""
    D = np.diag(down)
    metric = np.eye(3) + transfer.conj().T@transfer
    P = D@np.linalg.inv(positive_root(np.eye(3)-D@metric@D))
    insertion = np.linalg.inv(positive_root(np.eye(3)+P.conj().T@metric@P))
    light = np.vstack([np.eye(3), -transfer@P, -P])@insertion
    np.testing.assert_allclose(light.conj().T@light, np.eye(3), atol=1e-11)
    bilinear = np.block([[P, np.linalg.inv(transfer), np.zeros((3,3))],
                         [P, np.zeros((3,3)), np.eye(3)]])
    np.testing.assert_allclose(bilinear@light, 0, atol=1e-11)
    x, z = light[3:6], light[6:9]
    np.testing.assert_allclose(higgs*x.T@x, target_up, atol=1e-11)
    np.testing.assert_allclose(-z.T, D, atol=1e-11)
    _, y_desc, right_h = np.linalg.svd(target_up)
    y = y_desc[::-1]
    right = right_h.conj().T[:, ::-1]
    heavy_row_squares = higgs**2*np.sum(abs(x@right)**2, axis=0)-y**2
    assert np.all(heavy_row_squares >= y*(y[-1]-y)-1e-12)
    return np.linalg.norm(x, 2)**2, heavy_row_squares


def one_split_transfer(target, down, k0, direct):
    """Reconstruct G at unit Higgs coupling for a specified down profile."""
    spectrum = np.linalg.svd(target, compute_uv=False)
    anchor = spectrum[0] if direct else spectrum[-1]
    ab = (spectrum[1:] if direct else spectrum[:2])/anchor
    r = np.sqrt(np.prod(ab))
    cosine = np.ptp(ab) / abs(1-r*r)
    sine = np.sqrt(1-cosine**2)
    reflection = np.array([[1, 0, 0], [0, cosine, sine], [0, sine, -cosine]])
    square_root = ((1+1j)*np.eye(3)+(1-1j)*reflection)/2
    transfer = square_root @ np.diag([1, 1, r])
    base = transfer.T @ transfer

    def takagi_unitary(m):
        left, _, right_h = np.linalg.svd(m)
        # Singular values here are distinct. Fix congruence phases so that
        # m = Q diag(s) Q^T using an SVD m = left diag(s) right_h.
        phases = np.diag(right_h @ left.conj())
        return left * np.sqrt(phases/abs(phases))

    U, Q = takagi_unitary(base), takagi_unitary(target)
    candidates = []
    for signs in product([-1, 1], repeat=2):
        # Fix the global Takagi sign. Choosing the least of the four physical
        # candidates also makes the canonical witness independent of SVD sign conventions.
        W = U.conj()@np.diag([1, *signs])@Q.T
        rotated = transfer@W
        q0 = np.sqrt(k0*anchor)*rotated@np.diag(down)
        candidates.append((np.linalg.norm(q0,2)**2, rotated))
    minimum_higgs, rotated = min(candidates, key=lambda pair: pair[0])
    np.testing.assert_allclose(anchor*rotated.T@rotated, target, atol=2e-10)
    actual_transfer = np.linalg.svd(rotated, compute_uv=False)
    np.testing.assert_allclose(actual_transfer, np.sort([1,1,r])[::-1], atol=2e-11)
    return np.sqrt(k0*anchor)*rotated, minimum_higgs, r, cosine


def verify_two_pass(label, terms, certify):
    """Construct an explicit transfer matrix whose second insertion yields the target."""
    trivial = [iv.eye(3), iv.zeros(3), iv.zeros(3)]
    for branch, phases, low, high in TWO_PASSES[label]:
        direct = branch == 'direct'
        z = [iv.mpc(1)] + [iv.exp(iv.j*scalar(p)) for p in phases]
        target = mid_matrix(phase_matrix(terms[0], z))
        norm_matrix = terms[0] if direct else terms[1]
        norm_upper = bound_largest(phase_matrix(norm_matrix, z if direct else [conj(t) for t in z]))
        assert norm_upper.b < scalar(high)
        up, down, _, _ = DATA[label]
        k0 = (np.prod(up)/np.prod(down)**2)**(1/3)
        unit_higgs_transfer, minimum_higgs, r, cosine = one_split_transfer(target, down, k0, direct)
        print('  lower Higgs threshold from best witness signs', minimum_higgs)
        higgs = 4. if not direct else (12. if label != 'MZ' else None)
        if higgs is not None:
            G = unit_higgs_transfer / np.sqrt(higgs)
            desired = k0*np.diag(down)@target@np.diag(down)
            overlap, heavy_rows = canonical_example(desired, down, G, higgs)
            charm_floor = np.sqrt(up[1]*(up[-1]-up[1]))
            print('    exact canonical heavy overlap at y* =', higgs, ':', overlap)
            print('    inclusive charm coupling', np.sqrt(heavy_rows[1]), 'universal floor', charm_floor)
        print('  two passes', branch, 'r, cos(theta)', r, cosine, 'mass spread', max(r, 1/r))
        if certify:
            # Conjugating both variable phases is a bijection of the torus.
            count = cover_phases([norm_matrix, trivial], low)
            print('    phase minimum norm in', (low, high), 'boxes', count)


def report(label, certify):
    terms = rank_one_terms(label)
    phases, lower, upper = WITNESSES[label]
    z = [iv.mpc(1)] + [iv.exp(iv.j*scalar(p)) for p in phases]
    A = phase_matrix(terms[0], z)
    inverse = phase_matrix(terms[1], [conj(p) for p in z])
    np.testing.assert_allclose(mid_matrix(A)@mid_matrix(inverse), np.eye(3), atol=1e-10)
    actual_upper = bound_largest(A)*bound_largest(inverse)
    assert actual_upper.b < scalar(upper)
    spectrum = np.linalg.svd(mid_matrix(A), compute_uv=False)
    print(label, 'Takagi singular values', spectrum, 'explicit condition', float(actual_upper.b))
    for width in (0, 1):
        pars = [scalar(v)+iv.mpf([-width, width])*scalar(e)
                for v, e in zip(coordinates(label), ERRORS[label])]
        gaps = [float(b.a) for b in gap_bounds(label, pars)]
        print('  input radius', width, 's1/s2, s2/s3, condition >=', *gaps)
    if certify:
        count = cover_phases(terms, lower)
        print('  global phase minimum in', (lower, upper), 'checked dyadic boxes', count)
        print('  three-error boxes', cover_errors(label), 'both adjacent ratios > 1.0201')
    verify_two_pass(label, terms, certify)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certify', action='store_true', help='check the lower bound on every phase box')
    args = parser.parse_args()
    for scale in DATA:
        report(scale, args.certify)
