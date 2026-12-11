"""Tree-level source, static exchange and pole tests of the squared-charge model.

The units are arbitrary but common. The input X eigenvalues are synthetic,
not a fit to fermion masses. The full scalar Hessian is obtained from the
potential by finite differences on an orthonormal Hermitian basis.
"""
import mpmath as mp
import numpy as np
from scipy.optimize import root


def hermitian_basis():
    e = np.eye(3)
    basis = [np.outer(x,x) for x in e]
    for i,j in [(0,1),(0,2),(1,2)]:
        m = np.outer(e[i],e[j])/np.sqrt(2)
        basis.extend([m+m.T,1j*(m-m.T)])
    b = np.array(basis)
    assert np.allclose(np.einsum("aij,bji->ab",b,b),np.eye(9))
    return b


def pole_control(x, f, lam, kappa, h, radial):
    # The heaviest mixed pole can be near a zero of the extrapolated line.
    # Recompute the diagonal sector directly from the potential at 55 digits.
    with mp.workdps(55):
        x=[mp.mpf(str(a)) for a in x]
        f,lam,kappa,h,radial=map(lambda a: mp.mpf(str(a)), (f,lam,kappa,h,radial))
        def potential(y):
            r=(y[3]**2-f**2)/2
            return (sum(lam*(y[i]**4/4-x[i]**3*y[i]) for i in range(3))
                    +radial*r**2-h*r*sum(y[i]-x[i] for i in range(3)))
        start=mp.matrix(x+[f])
        def second(i,j):
            ei,ej=mp.eye(4)[:,i],mp.eye(4)[:,j]
            return mp.diff(lambda a,b: potential(start+a*ei+b*ej),(0,0),(1,1))
        matrix=mp.matrix([[second(i,j) for i in range(4)] for j in range(4)])
        _,rot=mp.eigsy(matrix)
        m=[kappa*a*a for a in x]
        err=[]
        for n in range(4):
            g=[2*kappa*x[i]*rot[i,n] for i in range(3)]
            y=[mp.sqrt(m[i])/g[i] for i in (0,1)]
            pred=y[0]+(y[1]-y[0])*(m[2]-m[0])/(m[1]-m[0])
            err.append(abs(mp.sqrt(m[2])/pred/g[2]-1))
        assert max(err)<mp.mpf('1e-40')
        print("High-precision signed pole error",mp.nstr(max(err),5))


def check(x, f, lam, kappa, h, radial, quadratic=0.):
    b = hermitian_basis()
    j = lam*x**3+quadratic*x
    mu = kappa*x*x
    v = np.r_[x, np.zeros(6), f]

    def values(q):
        X = np.einsum("a,aij->ij",q[:9],b)
        x2 = X@X
        r = (q[9]**2-f*f)/2
        pot = (lam*np.trace(x2@x2)/4 + quadratic*np.trace(x2)/2
               - j@np.diag(X) + radial*r*r - h*r*(np.trace(X)-sum(x)))
        return pot.real,kappa*x2

    def masses(r):
        q = root(lambda y: lam*y**3+quadratic*y-j-h*r, x, tol=1e-12)
        assert np.linalg.norm(q.fun)<1e-11
        return kappa*q.x**2

    step = 2.e-4
    first = (masses(step)-masses(-step))/(2*step)
    second = (masses(step)-2*mu+masses(-step))/step**2
    sign_test = mu*second/first**2
    if quadratic:
        print("quadratic control: m m''/m'^2",sign_test)
        assert max(abs(sign_test+.5))>.05
        return

    assert np.allclose(sign_test,-.5,atol=2e-5,rtol=0.)
    assert np.allclose(mu*(f*first)**2,4*kappa**3*(h*f)**2/(9*lam**2),rtol=3e-7)
    axes = np.eye(10)

    def form(p):
        return values(v+p)[0]

    def curvature(a,c,dx):
        return (form(dx*(a+c))-form(dx*(a-c))-form(dx*(c-a))+form(-dx*(a+c)))/(4*dx**2)

    # Richardson subtraction is exact for a polynomial of degree four.
    hess = np.array([[(4*curvature(a,c,.5)-curvature(a,c,1.))/3
                      for a in axes] for c in axes])
    current = np.array([(values(v+.05*a)[1]-values(v-.05*a)[1])/.1 for a in axes])
    ev, rot = np.linalg.eigh(hess)
    assert ev[0]>0
    d = 3*lam*x*x
    stiffness = 2*radial-h*h*sum(1/d)
    assert stiffness>0
    exchange = np.linalg.inv(hess)
    contact = kappa**2/lam
    inverse = 4*kappa**3*h*h/(9*lam**2*stiffness)
    measured = np.empty((3,3))
    excess = np.empty_like(measured)
    for i in range(3):
        for k in range(3):
            direct = current[:,i,i]@exchange@current[:,k,k]
            swap = current[:,i,k]@exchange@current[:,k,i] if i!=k else 0
            assert abs((direct+swap).imag)<1e-9
            measured[i,k]=(direct+swap).real
            angular = (x[i]+x[k])**2/(x[i]**2+x[i]*x[k]+x[k]**2)
            excess[i,k]=measured[i,k]-contact*angular
    assert np.allclose(excess,inverse/np.sqrt(np.outer(mu,mu)),rtol=1.e-7,atol=1.e-10)
    # Hold the last two mixed and final identical channels out of the
    # determination of the two independent coefficients.
    response = np.array([[1/np.sqrt(mu[i]*mu[k]),(x[i]+x[k])**2/(x[i]**2+x[i]*x[k]+x[k]**2)]
                         for i,k in zip(*np.triu_indices(3))])
    obs = measured[np.triu_indices(3)]
    inferred = np.linalg.solve(response[:2],obs[:2])
    error = np.max(abs(response[2:]@inferred/obs[2:]-1))
    assert error<1e-7
    pole = np.einsum("a,aii->i",rot[:,0],current)
    ratios = (mu*abs(pole)**2)/(mu*(f*first)**2)
    assert np.allclose(ratios,rot[-1,0]**2*(d/(d-ev[0]))**2,rtol=1.e-6)
    # Use the first two signed Yukawa residues at each mixed pole to
    # predict the third without fitting a pole or quartic coefficient.
    errors = []
    for level in range(len(ev)):
        if abs(rot[-1,level]) < 1.e-7:
            continue
        residues = np.einsum("a,aii->i",rot[:,level],current)
        r = np.sqrt(mu)/residues
        last = r[0]+(r[1]-r[0])*(mu[2]-mu[0])/(mu[1]-mu[0])
        errors.append(abs(np.sqrt(mu[2])/last/residues[2]-1))
    assert len(errors)==4
    pole_control(x,f,lam,kappa,h,radial)
    print("Largest relative pole prediction error",max(errors))
    print("F", f, "masses",mu,"source ratios",sign_test)
    print("m times squared radial response",mu*(f*first)**2)
    print("static coefficients B, A",inferred,"remaining four max relative error",error)
    print("lightest squared mass",ev[0],"pole/static response squared",ratios)
    return measured


if __name__=="__main__":
    roots=np.array([.65,1.10,1.85])
    pars=dict(lam=1.1,kappa=.7,h=.36,radial=1.)
    a=check(roots,.30,**pars)
    b=check(roots,.60,**pars)
    assert np.allclose(a,b,rtol=1.e-8)
    check(roots,.30,**pars,quadratic=.25)
