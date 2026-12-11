"""A weak-current construction on the 24 and the 15. NumPy only."""
import numpy as np
from verify_flavour_mediator import DATA, ckm


def adj(x):
    return x.conj().T


def outer(x, y):
    return np.outer(x, y.conj())


def norm(x):
    return np.linalg.norm(x)


def sym(x, y):
    v = np.kron(x,y)+np.kron(y,x)
    return v/norm(v)


def ket(x,y):
    return outer(x,y).ravel()


def check_ladder(raising, charge, doublets, dim):
    lower = adj(raising)
    third = (raising@lower-lower@raising)/2
    assert norm(third@raising-raising@third-raising) < 1e-10
    assert norm(charge@raising-raising@charge-raising) < 1e-10
    assert norm(raising@raising) < 1e-10
    assert np.linalg.matrix_rank(raising, tol=1e-10) == doublets
    assert np.allclose(np.sort(np.linalg.eigvalsh(third)),
                       [-.5]*doublets+[0.]*(dim-2*doublets)+[.5]*doublets)
    return charge-third


def build(w, b, d2, angle=0.):
    # w maps the three down directions to the two retained up directions.
    assert norm(w@adj(w)-np.eye(2)) < 1e-10 and norm(w@b) < 1e-10
    raw = w@d2@b
    if norm(raw) < 1e-14*norm(d2):
        raise ValueError("No line selected by this spurion")
    a = np.r_[raw/norm(raw),np.zeros(3)]
    p = np.r_[np.zeros(2), b]
    perp = np.linalg.svd(b.conj()[None,:])[2].conj().T[:,1:]
    down = np.vstack((np.zeros((2,3)), np.column_stack((perp,b))))
    eye = np.eye(5)
    qa = np.diag([2/3]*2+[-1/3]*3)
    qd = np.kron(qa,eye)+np.kron(eye,qa)
    qm = np.kron(qa,eye)-np.kron(eye,qa)
    # Symmetric tensors. The generator is zero on the exterior square.
    ds = np.column_stack([sym(p,v) for v in down.T])
    us = np.column_stack([sym(a,v) for v in down.T])
    rd = us@adj(ds)
    basis = np.column_stack([sym(eye[i],eye[j]) for i in range(5) for j in range(i,5)])
    assert norm(basis@adj(basis)@rd-rd)<1e-10
    yd = check_ladder(adj(basis)@rd@basis,adj(basis)@qd@basis,3,15)
    assert np.allclose(np.linalg.eigvalsh(yd),np.repeat([-2/3,-1/6,1/3,4/3],[3,6,3,3]))
    # Traceless mesons and their real structure.
    pa, pb = outer(a,a), outer(p,p)
    pu = np.diag([1.,1.,0.,0.,0.])
    h1 = (pb-pa)/np.sqrt(2)
    h2 = (5*(pa+pb)-2*eye)/np.sqrt(30)
    h3 = (2*(pu-pa)-(eye-pu-pb))/np.sqrt(6)
    special = (h1+1j*(np.cos(angle)*h2+np.sin(angle)*h3))/np.sqrt(2)
    nm = np.column_stack([ket(p,down[:,0]),ket(p,down[:,1]),special.ravel()])
    cm = np.column_stack([ket(a,v) for v in down.T])
    swap = np.eye(25).reshape(5,5,25).swapaxes(0,1).reshape(25,25)
    conj_n, conj_c = swap@nm.conj(), swap@cm.conj()
    rm = cm@adj(nm)-conj_n@adj(conj_c)
    assert norm(swap@rm.conj()@swap+adj(rm))<1e-10
    assert norm(rm@eye.ravel())+norm(adj(rm)@eye.ravel()) < 1e-10
    ym = check_ladder(rm,qm,6,25)
    # Count the spectator trace only here, then subtract it from the neutral count.
    assert np.allclose(np.linalg.eigvalsh(ym),np.repeat([-1,-.5,0,.5,1],[3,6,7,6,3]))
    # Compare with a generator acting on the two ends of the string separately.
    t = np.zeros((5,5),complex)
    t[:2,2:] = w
    rd0 = np.kron(t,eye)+np.kron(eye,t)
    rm0 = np.kron(t,eye)-np.kron(eye,t.T)
    dd = adj(us)@rd0@ds
    mm = adj(cm)@rm0@nm
    for z in [dd,mm]:
        assert norm(z@z)<1.e-10 and abs(np.trace(z))<1.e-10
    assert norm(adj(us)@rd@ds-np.eye(3))<1.e-10
    assert norm(adj(cm)@rm@nm-np.eye(3))<1.e-10
    expected = .25+(5*np.cos(angle)/np.sqrt(60)+np.sin(angle)/np.sqrt(12))**2
    assert np.allclose(np.linalg.svd(dd,compute_uv=False),[1,0,0])
    assert np.allclose(np.linalg.svd(mm,compute_uv=False),[np.sqrt(expected),0,0])
    # Sum all lower-state strengths separately at each of the 2 x 3 charge labels.
    for i in range(2):
        for j in range(2,5):
            assert np.isclose(norm(adj(rm)@ket(eye[i],eye[j]))**2,abs(a[i])**2)
            assert np.isclose(norm(adj(rd)@sym(eye[i],eye[j]))**2,abs(a[i])**2)
    return abs(a[:2])**2, norm(dd)**2, norm(mm)**2


def dressing(t):
    # The common scalar mass drops out. The doublet projector is diag(0,1).
    m = np.array([[t*t,-t],[-t,1.]])
    mass2, u = np.linalg.eigh(m)
    assert np.allclose(mass2,[0.,1+t*t])
    return adj(u)@np.diag([0.,1.])@u


def check_dressing():
    h = 1e-5
    for t in [.1, .5, 1., 2., 10.]:
        current = dressing(t)
        rho = current[0,0]
        slope = (dressing(t*np.exp(h))-dressing(t*np.exp(-h)))[0,0]/(2*h)
        assert np.isclose(rho,t*t/(1+t*t))
        assert np.isclose(abs(current[0,1])**2,slope/2, rtol=1e-8,atol=1e-10)
    print("Five scalar mass and current checks passed")


if __name__=="__main__":
    check_dressing()
    for label,(_,down,sines,phase) in DATA.items():
        v=ckm(sines,phase)
        a2,d,m=build(v[:2],v[2].conj(),np.diag(np.square(down)))
        print(label,"up strengths",a2,"charm/up",a2[1]/a2[0],"additive strengths",d,m)
    rng=np.random.default_rng(20261211)
    for _ in range(50):
        v=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        build(v[:2],v[2].conj(),np.diag([1.,3.,5.]),rng.uniform(0,2*np.pi))
    try:
        build(np.eye(3)[:2],np.eye(3)[2],np.eye(3))
    except ValueError:
        pass
    else:
        raise AssertionError("Degenerate control should not select a line")
    print("50 complex trials and null-spurion control passed")
