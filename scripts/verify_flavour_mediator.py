"""Test a common vectorlike mediator with two down-family factors (NumPy)."""

from math import cos, sin, sqrt

import numpy as np


# Antusch, Hinze and Saad, arXiv:2510.01312v2, eqs. (2.4), (2.5), table 2.
# Dimensionless SM MS-bar Yukawas. The MZ inputs are sines, the high inputs angles.
DATA = {
    'MZ': ([7.04e-6, 3.56e-3, .967], [1.54e-5, 3.06e-4, .01630],
           (.2251, .04193, .00370), 1.139),
    '1e16 GeV': ([2.87e-6, 1.45e-3, .4454], [6.50e-6, 1.29e-4, .00606],
                 tuple(map(sin, (.22708, .04743, .00419))), 1.139),
}


def ckm(sines, phase):
    s12, s23, s13 = sines
    c12, c23, c13 = (sqrt(1 - s*s) for s in sines)
    z = complex(cos(phase), sin(phase))
    return np.array([
        [c12*c13, s12*c13, s13*z.conjugate()],
        [-s12*c23-c12*s23*s13*z, c12*c23-s12*s23*s13*z, s23*c13],
        [s12*s23-c12*c23*s13*z, -c12*s23-s12*c23*s13*z, c23*c13],
    ])


def koide_shape(charges):
    a, b, c = sorted(charges, reverse=True)
    k = (a*a+b*b+c*c)/(a+b+c)**2
    return k, sqrt(3*k-1), np.arctan2(sqrt(3)*(b-c), 2*a-b-c)


def split_witness(down, spectrum, scale, k0):
    """Recover the right singular direction of one exceptional mediator."""
    x, y = down**2, (spectrum/scale)**2
    r = (k0/scale)**3
    weights = np.array([-np.prod(xi-y) / np.prod(xi-np.delete(x, i))
                        for i, xi in enumerate(x)]) / ((r*r-1)*x)
    assert np.min(weights) > -1e-12 and np.isclose(sum(weights), 1)
    v = np.sqrt(np.maximum(weights, 0))
    kernel = np.eye(3) + (r-1)*np.outer(v, v)
    check = scale*np.linalg.svd(kernel @ np.diag(down), compute_uv=False)[::-1]
    np.testing.assert_allclose(check, spectrum, rtol=2e-10)
    return r, weights


def report(label, inputs):
    up, down, sines, phase = inputs
    up, down = np.array(up), np.array(down)
    V = ckm(sines, phase)
    np.testing.assert_allclose(V @ V.conj().T, np.eye(3), atol=1e-14)
    mass = V.conj().T @ np.diag(up)
    B = mass / down[:, None]
    L, p, right_h = np.linalg.svd(B)
    p = p[::-1]
    k0 = (np.prod(up)/np.prod(down)**2)**(1/3)
    b = p/down
    traces = np.sum(p**2)/np.sum((k0*down)**2), np.sum(p**-2)/np.sum((k0*down)**-2)
    td_bound = k0*down[0]*down[-1]/up[-1]
    ub_bound = up[0]/(k0*down[0]*down[-1])
    product_excess = abs(V[2,0]*V[0,2])*up[-1]/up[0]
    row_norm = np.linalg.norm(mass[0]) * np.linalg.norm((V.conj().T / up)[-1])
    # The unrestricted optimum. Embed its unitary factors to reproduce the physical H_u.
    extremizer = L[:, ::-1] @ np.diag(b)
    reconstructed = down[:, None] * extremizer * down[None, :] @ right_h[::-1]
    np.testing.assert_allclose(reconstructed, mass, atol=1e-13)
    pos = (max(p[:-1]/down[1:]), min(b))
    neg = (max(b), min(p[1:]/down[:-1]))
    assert pos[0] < pos[1] and neg[0] < neg[1]
    print(f'\n{label}: k0 = {k0:.6g}, Vtd {abs(V[2,0]):.7f} <= {td_bound:.7f}, '
          f'Vub {abs(V[0,2]):.7f} <= {ub_bound:.7f} (common-mediator predictions)')
    print(f'product excess {product_excess:.5f}; full-row lower bound {row_norm:.5f}; '
          f'traces {traces[0]:.5f}, {traces[1]:.5f}')
    # For equal weights in the down basis, T+ alone leaves two branches.
    for t in sorted(n.real for n in np.roots([1, 0, -3*traces[0], 2])
                    if abs(n.imag) < 1e-12 and n.real > 0):
        print(f'democratic r = {t**1.5:.6f} predicts inverse trace {(t**-2+2*t)/3:.5f}')
    print('p/(k0 d)', p/(k0*down), 'sharp spread', max(b)/min(b))
    for name, powers in [('inverse down', down**(-.5)), ('inverse fourth-root up', up**(-.25))]:
        print(name, 'K, rho, delta', koide_shape(powers))
    for interval, k in [(pos, pos[1]), (neg, neg[0])]:
        r, weights = split_witness(down, p, k, k0)
        print('k/k0 interval', np.array(interval)/k0, 'optimal exceptional ratio', r,
              'right weights', weights)


if __name__ == '__main__':
    # Reverse triangle bound independent of the CP phase, using a three-error input box.
    td_min = (.2251-3*.0008)*(.04193-3*.00041)-(.00370+3*.00008)
    excess_min = td_min*(.00370-3*.00008)*(.967-3*.004)/(7.04e-6+3*.15e-6)
    print(f'MZ input box: product excess >= {excess_min:.5f}')
    for scale_label, data in DATA.items():
        report(scale_label, data)
