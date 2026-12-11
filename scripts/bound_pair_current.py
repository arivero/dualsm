"""Static colour junction with a scalar exchange acting on the two down endpoints.

Run with Python 3, NumPy and SciPy. All energies in hopping units. The solve is
in the original singlet/doublet fields. The energy prediction is tested only
after forming the current matrix elements. No network or data downloads.
"""
from itertools import combinations_with_replacement
from math import sqrt

import numpy as np
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import eigsh, expm_multiply

from verify_flavour_mediator import DATA, ckm


def adj(x):
    return x.conj().T


def outer(x):
    return np.outer(x, np.conj(x))


def ground(matrix):
    eig, vec = eigsh(matrix, k=1, which="SA", v0=np.ones(matrix.shape[0]), tol=5.e-14)
    v = vec[:, 0]
    assert np.linalg.norm(matrix@v-eig[0]*v) < 1.e-11
    return eig[0], v*np.sign(v[np.argmax(abs(v))])


class String:
    def __init__(self, radius=7, gap=5., admixture=.25, kappa=.5, decay=.5):
        self.x = x = np.arange(-radius, radius+1)
        n = len(x)
        left = x[:, None]
        right = x[None, :]
        diameter = (abs(left)+abs(right)+abs(left-right))/2
        lap = diags([-1., 2., -1.], [-1,0,1], shape=(n,n))
        self.h = (kron(lap, eye(n))+kron(eye(n), lap)
                  +diags((diameter+kappa*abs(left-right)).ravel())).tocsr()
        self.e, self.phi = ground(self.h)
        self.kernel = decay**abs(left-right).ravel()
        self.mean = self.phi@(self.kernel*self.phi)
        self.c, self.s, self.gap = c, s, gap = sqrt(1-admixture), sqrt(admixture), gap
        self.light = light = np.array([c, -s])
        self.ll = np.kron(light,light)
        self.psi0 = np.kron(self.ll,self.phi)
        self.xl = np.kron([0.,1.],light)
        mix = gap*outer([s,c])
        self.mass = np.kron(mix,np.eye(2))+np.kron(np.eye(2),mix)
        self.h0 = (kron(eye(4),self.h)+kron(self.mass,eye(n*n))).tocsr()
        self.force = diags(np.kron([1.,0.,0.,0.],self.kernel)).tocsr()
        self.n = n

    def solve(self, strength, momentum=0., correlator=False):
        h = self.h0-strength*self.force
        energy, state = ground(h)
        if state@self.psi0 < 0:
            state = -state
        delta = self.e-energy
        wave = state.reshape(4,-1)
        n = self.n
        assert np.allclose(wave.reshape(2,2,n,n),wave.reshape(2,2,n,n).transpose(1,0,3,2))
        phase = np.repeat(np.exp(1j*momentum*self.x), n)
        bra = self.phi*phase
        projected = self.ll@wave
        overlap = bra@projected
        # The actual weak conversion acts only on X. The other leg is projected
        # on its light wavefunction. The flavour factor is applied later.
        vertex = -self.s*(bra@(self.xl@wave))
        impulse = self.s**2*overlap
        z = self.phi@projected
        if momentum==0:
            assert abs(vertex/impulse-self.gap/(self.gap+delta)) < 1.e-9
        # Two-body Ward identity on the active weak direction. The X_u direction
        # orthogonal to the two light up rows has bare energy gap c^2 Delta.
        cut = np.kron(np.diag([0.,1.]),np.eye(2))
        tx = cut@wave*phase
        pm = self.mass
        for offset in (0.,1.):
            # For offset=1 only the first X component of the output is present.
            upper = pm.copy()
            if offset:
                upper = (np.kron(np.diag([0.,self.c**2*self.gap]),np.eye(2))
                         +np.kron(np.eye(2),self.gap*outer([self.s,self.c])))
            diff = (self.h@tx.T).T+upper@tx-energy*tx
            spatial = (self.h@tx.T).T-(cut@(self.h@wave.T).T)*phase
            higgs = (upper@cut-cut@pm)@wave*phase
            assert np.linalg.norm(diff-spatial-higgs) < 1.e-10
        xweight = np.sum(abs(cut@wave)**2)
        assert abs(vertex)**2 <= self.s**2*xweight+1e-12
        if correlator:
            # Raw Euclidean two-point ratio and three-point ratio.
            # Shifting out the known eigenvalue only improves conditioning.
            times = (2.,8.,18.)
            defects = []
            for t in times:
                evolved = expm_multiply(-t*(h-energy*eye(h.shape[0])),self.psi0)
                gram = evolved@evolved
                measured = -self.s*(bra@(self.xl@evolved.reshape(4,-1)))/sqrt(gram)
                defects.append(max(abs(gram-z*z),abs(measured-vertex)))
            assert defects[-1] < 1e-9, defects
            print("  Euclidean extraction errors t=2,8,18", np.array(defects))
        return delta,z,overlap.real,vertex.real,impulse.real,xweight


PAIRS = list(combinations_with_replacement(range(3),2))


def frame(label="MZ"):
    _,down,sines,phase = DATA[label]
    v = ckm(sines,phase)
    w,b = v[:2],v[2].conj()
    a = w@(np.square(down)*b)
    a /= np.linalg.norm(a)
    d = np.column_stack((np.linalg.svd(b.conj()[None,:])[2].conj().T[:,1:],b))
    e = np.eye(3)
    sym = np.column_stack([(np.kron(e[i],e[j])+np.kron(e[j],e[i]))/sqrt(2*(1+(i==j)))
                           for i,j in PAIRS])
    lo = adj(sym)@np.column_stack([(np.kron(b,d[:,j])+np.kron(d[:,j],b))/sqrt(2*(1+(j==2)))
                                    for j in range(3)])
    hi = np.kron(a[:,None],d)
    conversion = sqrt(2)*np.kron(w,e)@sym
    assert np.allclose(adj(lo)@lo,np.eye(3))
    assert np.allclose(adj(hi)@hi,np.eye(3))
    return np.array(down), w,b,a,d,lo,hi,conversion


def null(m):
    return m[2,2]-(m[0,0]+m[1,1])/sqrt(2)


def solve_frame(chain,strength,sign,label="MZ",momentum=0.,test_time=False):
    y,w,b,a,d,lo,hi,j = frame(label)
    charge = y**(sign/2)
    charge /= charge.max()
    table = np.array([chain.solve(strength*charge[i]*charge[k],momentum,
                                  test_time and p==0) for p,(i,k) in enumerate(PAIRS)])
    binding,z,overlap,vertex,impulse,prob = table.T
    assert np.all(z>0)
    # Whiten the full six labelled sources before any three-state compression.
    g = np.diag(z**2)
    raw = j@np.diag(vertex*z)
    normed = raw@np.diag(1/np.sqrt(np.diag(g)))
    assert np.allclose(normed,j*vertex)
    total = adj(hi)@normed@lo
    additive = adj(hi)@(j*impulse)@lo
    resid = total-additive
    # Inclusive light and complementary strengths in the full current.
    inclusive = 2*prob
    active = np.sum(abs(normed)**2,axis=0)
    assert np.all(inclusive-active >= -1.e-11)
    if strength==0:
        assert np.linalg.norm(resid)<1.e-12
        assert np.linalg.svd(total,compute_uv=False)[1]<1.e-12
        return
    t = adj(a)@w@np.diag(charge)
    xi = t@b
    qmat = adj(d)@np.diag(charge)@d
    linear = (xi*qmat+np.outer(qmat[:,2],t@d))@np.diag([1.,1.,1/sqrt(2)])
    expected_det = sqrt(2)*xi**3*np.prod(charge)
    assert np.isclose(np.linalg.det(linear),expected_det,rtol=1.e-9,atol=1.e-18)
    coeff = -strength*chain.s**2*chain.c**4*chain.mean/chain.gap
    if momentum==0:
        energy_reconstruction = adj(hi)@(j*(impulse*chain.gap/(chain.gap+binding)))@lo
        assert np.linalg.norm(total-energy_reconstruction)<1.e-11
    recovered = (d@resid[:,2])/b
    ratio = (null(resid)/resid[2,2]).real
    amplitude = (recovered[0]/recovered[2]).real
    shape = np.sum(abs(recovered)**2)/np.sum(abs(recovered))**2
    assert abs((recovered[0]/recovered[2]).imag) < 1.e-7
    assert abs((null(resid)/resid[2,2]).imag) < 1.e-7
    roots = np.sqrt(binding[[0,3,5]])
    if sign != 0:
        assert (roots@roots)/sum(roots)**2 > (charge@charge)/sum(charge)**2
    return dict(binding=binding, z=z, wave=overlap, total=total, additive=additive,
                res=resid, shape=shape, ratio=ratio, amplitude=amplitude,
                linear=coeff*linear, predicted=(null(linear)/linear[2,2]).real,
                binding_shape=(roots@roots)/(sum(roots)**2),
                mincomplement=min(inclusive-active), charge=charge,
                target_shape=(charge@charge)/sum(charge)**2)


def main():
    chain=String()
    print("spatial ground and shared kernel",chain.e,chain.mean)
    solve_frame(chain,0.,1)
    for sign, target in [(1,[.84831,.0307374]),(-1,[-24.47117,32.5337])]:
        print("charge exponent",sign/2)
        rows=[solve_frame(chain,x,sign,test_time=(x==.25)) for x in [.25,.02,.01]]
        for x,r in zip([.25,.02,.01],rows):
            print("  strength",x,"null/B33, d/b, current K, binding K",
                  r["ratio"],r["amplitude"],r["shape"],r["binding_shape"])
        ext = np.array([2*rows[2][k]-rows[1][k] for k in ("ratio","amplitude")])
        assert max(abs(ext/target-1))<.005
        print("  extrapolated null/B33 and d/b",ext,"charge K",r["target_shape"])
        r=rows[0]
        assert np.linalg.svd(r["res"],compute_uv=False)[2] > 1e-8
        assert np.linalg.svd(r["total"],compute_uv=False)[2] > 1e-8
        assert np.linalg.norm(r["res"]-r["linear"])/np.linalg.norm(r["linear"]) < .02
        print("  six shifts",r["binding"],"six two-point residues",r["z"]**2)
        print("  singular values (full, exact impulse, connected)")
        for key in ("total","additive","res"):
            print(" ",key,np.linalg.svd(r[key],compute_uv=False))
        print("  null (full, impulse, connected)",*[null(r[k]) for k in ("total","additive","res")])
        print("  smallest strength outside light spatial ground",r["mincomplement"])
        f=solve_frame(chain,.25,sign,momentum=np.pi/3)
        print("  pi/3 impulse and residual null",null(f["additive"]),null(f["res"]))
        rr=solve_frame(String(radius=9),.25,sign)
        print("  radius 9 residual null",null(rr["res"]))
        for gap in (5.,10.,20.,40.):
            rg=solve_frame(String(gap=gap),.25,sign)
            print("  gap, gap times sigma2 of residual",gap,gap*np.linalg.svd(rg["res"],compute_uv=False)[1])


if __name__=="__main__":
    main()
