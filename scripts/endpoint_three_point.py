"""Independent ordered-endpoint transfer calculation for DualSM issue 11.

Construct a full ordered two-body source, propagate it, and use only mixed
current entries in predict(). All matrix elements use the same spatial source.
Run from the repository root with OPENBLAS_NUM_THREADS=1.
"""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.sparse import csr_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply
from bound_pair_current import String, PAIRS, frame, solve_frame, null, adj


def lowdin(z):
    vals, u = np.linalg.eigh(adj(z)@z)
    assert min(vals) > 0
    return (u/np.sqrt(vals))@adj(u)


def transfer(chain, strengths, tau, momentum=0.):
    # Bare basis on one leg: weak singlet flavours, followed by 3 doublet flavours.
    _,w,_,_,d,lo,hi,_ = frame()
    s,c = chain.s,chain.c
    eye3 = np.eye(3)
    lower = np.vstack((c*eye3,-s*eye3))
    upper = np.vstack((c*np.eye(2),-s*adj(w)))
    md = np.kron(np.array([[s*s,c*s],[c*s,c*c]]),eye3)*chain.gap
    mu = np.block([[s*s*np.eye(2),c*s*w],[c*s*adj(w),c*c*eye3]])*chain.gap
    assert np.linalg.norm(mu@upper)+np.linalg.norm(md@lower)<1e-12
    # In the down/down block Pauli symmetry is imposed by the sources. The
    # Hamiltonian preserves exchange. The final state is ordered as up/down.
    n2 = len(chain.phi)
    spatial = chain.h-chain.e*eye(n2)
    singlet_force = np.zeros((6,6))
    singlet_force[:3,:3] = strengths
    add = lambda x,y: kron(csr_matrix(x),eye(len(y)))+kron(eye(len(x)),csr_matrix(y))
    hd = (kron(eye(36),spatial)+kron(add(md,md),eye(n2))
          -diags(np.kron(singlet_force.ravel(),chain.kernel))).tocsr()
    hu = (kron(eye(30),spatial)+kron(add(mu,md),eye(n2))).tocsr()
    lower_cols = []
    for i,j in PAIRS:
        a = np.kron(lower[:,i],lower[:,j])
        b = np.kron(lower[:,j],lower[:,i])
        lower_cols.append(np.kron((a+b)/np.linalg.norm(a+b),chain.phi))
    source = np.column_stack(lower_cols)
    sink = np.kron(np.kron(upper,lower),chain.phi[:,None])
    assert np.linalg.norm(hu@sink) < 1e-10
    # Whiten all six sources separately. Exact flavour orthogonality also
    # makes this operation diagonal. The three selected columns come later.
    state = expm_multiply(-tau*hd, source)
    gram = state.T@state
    norm = lowdin(state)
    assert np.linalg.norm(norm@gram@norm-np.eye(6)) < 1e-9
    state = state@norm
    # Light ground-state sink makes its Euclidean propagation trivial.
    raise_x = np.zeros((5,6))
    raise_x[2:,3:] = eye3
    charge = np.sqrt(2)*kron(csr_matrix(raise_x),eye(6))
    wave = diags(np.repeat(np.exp(1j*momentum*chain.x),chain.n))
    j = kron(charge,wave).tocsr()
    # Full Ward identity with a nonzero lattice divergence and Higgs variation.
    mass_term = kron(add(mu,md)@charge-charge@add(md,md),wave)
    hopping = kron(charge,spatial@wave-wave@spatial)
    defect = hu@j-j@hd-mass_term-hopping
    assert np.linalg.norm(defect.data) < 1e-9
    proj = kron(csr_matrix(np.kron(lower@lower.T,lower@lower.T)),eye(n2))
    three = adj(sink)@(j@state)
    impulse = adj(sink)@(j@(proj@state))
    # Resolve the current into selected light, other light, and all other states.
    selected = adj(hi)@three@lo
    other = (np.eye(6)-hi@adj(hi))@three@lo
    outside = j@state@lo-sink@three@lo
    total = j@state@lo
    assert np.linalg.norm(adj(total)@total-adj(selected)@selected
                          -adj(other)@other-adj(outside)@outside)<1e-10
    return selected, adj(hi)@impulse@lo, d, np.linalg.eigvalsh(adj(outside)@outside)


def remove_frames(matrix, d):
    return d@matrix@np.diag([1.,1.,np.sqrt(2)])@adj(d)


def predict(chain, full, impulse, d):
    """No diagonal energies, charge values or interaction strengths are inputs."""
    j, j0 = [remove_frames(m,d) for m in (full,impulse)]
    kinetic, basis = np.linalg.eigh(chain.h.toarray())
    kinetic -= kinetic[0]
    root_y = np.sqrt(chain.kernel)
    u = root_y[:,None]*basis
    s2 = chain.s**2
    c2 = chain.c**2

    def strength(delta):
        p = kinetic+delta
        free = c2*c2/p + 2*s2*c2/(p+chain.gap) + s2*s2/(p+2*chain.gap)
        green = (u*free)@u.T
        n = len(green)-1
        return 1/eigh(green,subset_by_index=[n,n],eigvals_only=True)[0]

    z = np.zeros((3,3))
    for i,k in ((0,1),(0,2),(1,2)):
        # Use the larger of the two bare flavour coefficients.
        if abs(j0[i,k])<abs(j0[k,i]):
            i,k = k,i
        ratio = j0[i,k]/j[i,k]
        assert abs(ratio.imag) < 1e-8
        delta = chain.gap*(ratio.real-1)
        assert delta>0
        z[i,k]=z[k,i]=strength(delta)
    pred = []
    for i,k,r in ((0,1,2),(1,2,0),(2,0,1)):
        diagonal = z[i,k]*z[i,r]/z[k,r]
        pred.append(brentq(lambda delta: strength(delta)-diagonal,1.e-10,diagonal+1.))
    return np.array(pred)


def vector_exchange(chain, sign):
    """No elementary fermion doublet. Test the static mediator mass derivative."""
    masses,_,_,_,_,lo,hi,j = frame()
    q = masses**(sign/2)
    q /= max(q)
    matrix_elements, shift, residues = [], [], []
    step = 1.e-4
    for i,k in PAIRS:
        z = .25*q[i]*q[k]
        eig, vec = np.linalg.eigh(chain.h.toarray()-np.diag(z*chain.kernel))
        psi = vec[:,0]*np.sign(chain.phi@vec[:,0])
        def element(t):
            # y = -t*z*K. The y^2 completion keeps the vector mass positive.
            y = -t*z*chain.kernel
            return chain.phi@(psi/(1+y+y*y))
        derivative = (element(step)-element(-step))/(2*step)
        matrix_elements.append(derivative)
        shift.append(chain.e-eig[0])
        residues.append(element(0)**2)
        assert np.isclose(derivative/element(0),shift[-1],rtol=1e-6,atol=1e-10)
    exchange = adj(hi)@(j*matrix_elements)@lo
    print("vector case exponent",sign/2,"minimum residue",min(residues),
          "sigma2 / bare current",np.linalg.svd(exchange,compute_uv=False)[1],
          "null derivative",null(exchange).real)
    assert np.linalg.svd(exchange,compute_uv=False)[1]>1.e-5


def main():
    chain=String(radius=5,gap=3.5,admixture=.2,kappa=.35,decay=.65)
    charges=np.array([1.,.43,.16])
    control=np.array([.12,.5,1.])
    for tag in ("single","two"):
        zz=.6*np.outer(charges,charges)
        if tag=="two":
            zz+=.35*np.outer(control,control)
        full, imp, d, outside = transfer(chain,zz,18.)
        pred = predict(chain,full,imp,d)
        short = predict(chain,*transfer(chain,zz,9.)[:3])
        actual = np.array([chain.solve(z)[0] for z in np.diag(zz)])
        err = max(abs(pred/actual-1))
        print(tag,"mixed-current predictions at times 9 and 18",short,pred)
        print("  diagonal binding shifts",actual,"largest relative miss",err)
        print("  strengths outside lowest up/down spatial levels",outside)
        if tag=="single":
            assert err < .001
        else:
            assert err > .1
    # Cross-check the first two registered cases in the full ordered space.
    chain = String()
    for sign in (1,-1):
        vector_exchange(chain,sign)
        for p in (0.,np.pi/3):
            r=solve_frame(chain,.25,sign,momentum=p)
            full,imp,_,outside = transfer(chain,.25*np.outer(r["charge"],r["charge"]),14.,p)
            err = max(np.linalg.norm(full-r["total"]),np.linalg.norm(imp-r["additive"]))
            print("exponent",sign/2,"momentum",p,"independent error",err,
                  "null",null(full-imp).real)
            assert err < 2.e-8 and min(outside)>0


if __name__=="__main__":
    main()
