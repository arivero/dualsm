"""Tree-level scalar partial widths in units of M/(8 pi). Python 3 and NumPy."""
import numpy as np


def diagonalize(z, h, vertex):
    """H v_i = m_i^2 Z v_i, v_i^* Z v_j = delta_ij. Rows label spectator pairs."""
    assert np.allclose(z, z.conj().T) and np.allclose(h, h.conj().T)
    c = np.linalg.inv(np.linalg.cholesky(z).conj().T)
    m2, u = np.linalg.eigh(c.conj().T @ h @ c)
    v = c @ u
    assert min(m2) > 0
    assert np.allclose(h@v, (z@v)*m2)
    assert np.allclose(v.conj().T@z@v, np.eye(len(m2)))
    rates = abs(vertex@v)**2
    assert np.allclose(rates.sum(axis=1),
                       np.diag(vertex@np.linalg.solve(z, vertex.conj().T)).real)
    return m2, rates


def charged_basis(eps, mixing=1.0):
    # (+2,-2) need not be degenerate for SO(2). Include direct and induced terms.
    d = np.array([4., 9., 16.])
    k = np.array([.2+.1j, -.15j])
    h = np.array([.9-.3j, .7+.4j])*mixing
    a = np.array([.3+.2j, -.25])
    y = np.array([1., .3j, -.5+.2j])
    z = np.eye(3, dtype=complex)
    mass = np.diag(d).astype(complex)
    z[0, 1:], z[1:, 0] = eps*k, eps*k.conj()
    mass[0, 1:], mass[1:, 0] = eps*h, eps*h.conj()
    vertex = np.outer(y, np.r_[1., eps*a])
    m2, rates = diagonalize(z, mass, vertex)
    # Check a second nonunitary field coordinate system.
    c = np.array([[1., .2j, .1], [.2, 1.5, 0.], [0., -.2, .8]])
    vals, alt = diagonalize(c.conj().T@z@c, c.conj().T@mass@c, vertex@c)
    assert np.allclose(vals, m2) and np.allclose(alt, rates, atol=1e-14)
    # With one messenger, phase-space-stripped channel ratios are state independent.
    assert np.linalg.matrix_rank(rates, tol=1e-12) == 1
    assert np.allclose(rates, np.outer(abs(y)**2, rates[0]), atol=1e-14)
    leading = np.linalg.norm(y)**2*abs(a+(h-d[1:]*k)/(d[1:]-d[0]))**2
    return rates.sum(axis=0)[1:]/eps**2, leading


def reflection(eps, extra=0.):
    # Basis trace, even traceless, odd traceless. Dark mass squared 9.
    d = np.diag([4., 9.+extra*eps**2, 9.])
    d[0, 1] = d[1, 0] = 2*eps
    v = np.array([[1., 0., 0.]])
    m2, rates = diagonalize(np.eye(3), d, v)
    low, odd, high = m2
    assert np.isclose(odd, 9.) and rates[0, 1] == 0.
    return rates[0, 0], (odd-low)/(high-low)


if __name__ == "__main__":
    for epsilon in [.1, .01, .001, .0001]:
        actual, expected = charged_basis(epsilon)
        print("eps", epsilon, "rates / eps^2", actual, "limit", expected)
    assert np.all(expected > 0)
    assert np.allclose(actual, expected, rtol=2e-7, atol=1e-12)
    for epsilon in [.01, .2, 1.]:
        actual, predicted = reflection(epsilon)
        assert np.isclose(actual, predicted)
        print("reflection eps", epsilon, "low fraction", actual)
    actual, predicted = reflection(1., extra=1.)
    assert not np.isclose(actual, predicted)
    print("extra even diagonal term", actual, "unmodified formula", predicted)
    # Degenerate bright and charged states can share the amplitude at order one.
    _, rates = diagonalize(np.eye(2), np.array([[4., 1e-5], [1e-5, 4.]]),
                           np.array([[1., 0.]]))
    assert np.allclose(rates, .5)
