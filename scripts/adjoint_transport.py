"""Astra 6.3. Static-profile geometry and an exact finite band check."""
from argparse import ArgumentParser
import numpy as np
from scipy.integrate import quad
from scipy.special import airy
from scipy.linalg import block_diag, null_space

a0, da0 = airy(0.)[:2]
g0 = -da0/a0


def geometry(r, t, gamma):
    L = t**(1/3)
    Z = r+2*L*g0**2
    p, q = -gamma*r, (1-gamma)*r
    # Squared Hilbert norm of the derivative of the positive normalized orbital.
    return (gamma**2+(1-gamma)**2)*2*g0/(3*L*Z)-1/(4*Z**2)


def flow(r, t, gamma, x):
    L = t**(1/3)
    Z = r+2*L*g0**2
    p, q = -gamma*r, (1-gamma)*r
    if p <= x <= q:
        return (x+L*g0**2*(1-2*gamma))/Z
    distance = max(p-x, x-q)/L
    a, d = airy(distance)[:2]
    # Airy tail integral divided by the boundary density.
    tail = L*((d/a)**2-distance)
    return -gamma+tail/Z if x < p else (1-gamma)-tail/Z


def orbital(r, t, gamma, x):
    distance = np.maximum(0., np.maximum(-gamma*r-x, x-(1-gamma)*r))
    L = t**(1/3)
    return airy(distance/L)[0]/a0/np.sqrt(r+2*L*g0**2)


def check_profile(r, t, gamma):
    points = [-gamma*r, (1-gamma)*r]
    phi = lambda R, X:orbital(R, t, gamma, X)
    v = lambda x:flow(r, t, gamma, x)
    h = 1.e-5
    dr = lambda x:(phi(r+h, x)-phi(r-h, x))/(2*h)
    integral = lambda f:quad(f, points[0]-18, points[1]+18, points=points,
                            epsabs=1.e-11)[0]
    assert abs(integral(lambda x:phi(r,x)**2)-1) < 1.e-10
    assert abs(integral(lambda x:dr(x)**2)-geometry(r,t,gamma)) < 2.e-8
    for x in np.linspace(points[0]-3, points[1]+3, 60):
        if min(abs(x-y) for y in points)<2*h:
            continue
        flux = lambda X:v(X)*phi(r,X)**2
        assert abs(2*phi(r,x)*dr(x)+(flux(x+h)-flux(x-h))/(2*h)) < 2.e-9


def grid(t, gamma):
    """Finite control: align one normalized column per slice. The complements
    are arbitrary positive operators here, not a discretization of the string.
    """
    r = np.linspace(.15, 5., 14)
    x = np.linspace(-9., 9., 41)
    n = len(r)
    m = len(x)
    phi = np.array([orbital(s,t,gamma,x) for s in r])
    phi /= np.linalg.norm(phi,axis=1)[:,None]
    J = block_diag(*(p[:,None] for p in phi))
    K = np.diff(np.eye(n),axis=0)
    K = K.T@K/(r[1]-r[0])**2
    He = K+np.diag(.375*r)
    transverse = block_diag(*(np.eye(m)-np.outer(p,p) for p in phi))
    bare = np.kron(He,np.eye(m))+transverse
    U = block_diag(*(np.column_stack((p,null_space(p[None,:]))) for p in phi))
    transported = U@np.kron(He,np.eye(m))@U.T+transverse
    assert np.allclose(J.T@J,np.eye(n))
    defect = lambda H:np.linalg.norm(H@J-J@He)
    assert defect(bare) > .1 and defect(transported)<1.e-11
    # The full set of matrix elements on the band is insensitive to the basis
    # on the spectator complement.
    assert np.allclose(J.T@transported@J,He)
    return defect(bare),defect(transported)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    for a,b in [(2,2),(2,6),(6,6)]:
        t = 1+1/(a+b)
        gamma = b/(a+b)
        print(a,b,'matched contact',t**(2/3)*g0)
        for r in (.5, 2., 4., 8.):
            print(r,'metric',geometry(r,t,gamma))
            if args.check:
                check_profile(r,t,gamma)
        if args.check:
            print("Frobenius defects before and after",grid(t,gamma))
