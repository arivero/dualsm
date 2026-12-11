"""Tree-level test with the full up and down states. Python 3, NumPy, SciPy."""
import numpy as np
from scipy.optimize import least_squares

from verify_flavour_mediator import DATA, ckm
from verify_symmetric_mediator import TWO_PASSES, one_split_transfer, positive_root


def adj(x):
    return x.conj().T


def matrix_data(par):
    return ckm(par[6:9], par[9])


def construct(par, phases, coupling, direct=False):
    """Use the exact zero-VEV construction at this parameter point."""
    up, down = par[:3], par[3:6]
    v = matrix_data(par)
    z = v.T@np.diag(np.exp(-.5j*np.r_[0., phases]))
    target = z.conj()@np.diag(up)@adj(z)
    d, inv = np.diag(down), np.diag(1/down)
    k0 = (np.prod(up)/np.prod(down)**2)**(1/3)
    g0 = one_split_transfer(inv@target@inv/k0, down, k0, direct)[0]
    minimum = np.linalg.norm(g0@d@np.diag(1/np.sqrt(1-down**2)), 2)**2
    if coupling <= minimum:
        raise ValueError(f"Nonpositive kinetic complement, need y* > {minimum:.7f}")
    g = g0/np.sqrt(coupling)
    metric = np.eye(3)-d@(np.eye(3)+adj(g)@g)@d
    p = d@np.linalg.inv(positive_root(metric))
    zero = np.zeros((3, 3))
    b = np.block([[p, np.linalg.inv(g), zero], [p, zero, np.eye(3)]])
    light = np.vstack((positive_root(metric), -g@d, -d))
    assert np.linalg.norm(b@light) < 1e-10
    assert np.linalg.norm(coupling*d@g.T@g@d-target) < 1e-9
    # Compute the leading singlet columns two ways. The second uses B explicitly.
    f = np.vstack((inv-adj(g)@g@d, -d))@z
    lower = (f*up).conj()
    y = np.diag([0.]*3+[coupling]*3+[0.]*3)
    alg = (light@z).conj()*up-y@light@z
    assert np.linalg.norm(b.T@lower-alg) < 2e-8
    coeff = 2*np.sum(abs(lower)**2, axis=0)
    return b, y, coeff, minimum


def svd(m):
    U, s, Vh = np.linalg.svd(m)
    return U[:, ::-1], s[::-1], adj(Vh)[:, ::-1]


def blocks(b, y, x, reverse=0.):
    yfull = np.zeros((15, 15))
    yfull[:9, :9] = y
    yfull[9:12, 9:12] = reverse*np.eye(3)
    m = np.block([[np.zeros((9, 9)), b.T], [b, np.zeros((6, 6))]])+x*yfull
    down = np.column_stack((-x*np.eye(9)[:, 6:9], b.T))
    return m, down, yfull


def extract(b, y, x, reverse=0.):
    mu, md, vertex = blocks(b, y, x, reverse)
    u, masses, v = svd(mu)
    a, dmass, c = svd(md)
    left = adj(u[:9])@a
    right = adj(v[9:])@c[3:]
    l = left@adj(left)
    r = right@adj(right)
    h = x*adj(u)@vertex@v
    k = (l-r).diagonal().real
    assert np.allclose(l, adj(u[:9])@u[:9])
    assert np.allclose(r, adj(v[9:])@v[9:])
    # The universal vector coupling tests the transpose relation.
    # Degenerate heavy subspaces can be returned in an arbitrary SVD basis.
    assert np.max(abs((l+r).diagonal().real[:3]-1)) < 1.e-9
    reverse_block = x*reverse*adj(u[9:12])@v[9:12]
    mismatch = h-l*masses+masses[:, None]*r
    assert np.max(abs(mismatch-2*reverse_block)) < 1.e-10
    # Squared small components avoid cancellation in 1-kappa.
    deficit = np.sum(abs(u[9:, :3])**2,axis=0)+np.sum(abs(v[9:, :3])**2,axis=0)
    assert np.allclose(deficit, 1-k[:3], atol=1e-11)
    leak = np.sum(abs(left[:3, 3:])**2, axis=1)
    rowloss = 1-np.sum(abs(left[:3, :3])**2, axis=1)
    assert np.max(abs(rowloss-deficit/2-leak)) < 2e-11
    if not reverse:
        a_c, a_t = abs(np.diag(h)[1:3])
        assert (masses[-1]+masses[1])**2*(1-k[1]**2)+1e-13 >= 4*a_c*max(0.,a_t-a_c)
    lu, _, lv = np.linalg.svd(left[:3, :3])
    light_rate = np.sum(abs(left[:3,:3])**2 + abs(right[:3,:3])**2, axis=1)
    return dict(up=masses[:3]/x, down=dmass[:3]/x, polar=lu@lv, h=h,
                w_charm=light_rate[1]/(light_rate[0]+light_rate[1]),
                loss=rowloss, deficit=deficit, leak=leak, k=k, m=masses,
                mismatch=np.max(abs(mismatch)))


def ckm_inputs(v):
    return np.abs(v[[0,0,1,2], [1,2,2,0]])


def inputs(obs):
    return np.r_[obs["up"], obs["down"], ckm_inputs(obs["polar"])]


def derivative_check(b, y, x):
    # Differentiate at fixed dimensionless couplings, before any refit.
    ref = extract(b,y,x)
    def spectrum(q):
        return np.linalg.svd(blocks(b,y,q)[0], compute_uv=False)[::-1]
    eps = 2.e-4
    derivative = (spectrum(x*(1+eps))-spectrum(x*(1-eps)))/(2*eps)
    err = np.max(abs((derivative[1:3]-np.diag(ref["h"])[1:3])/ref["m"][1:3]))
    assert err < 5.e-6, err
    control = extract(b, y, x, reverse=1.)
    assert control["mismatch"] > x
    print(f"  derivative relative error {err:.3g}, crossed-block mismatch {control['mismatch']:.3g}")


def refit(par, phases, coupling, x):
    """Refit six masses and four polar CKM moduli, withholding both row lengths."""
    target = np.r_[par[:6], ckm_inputs(matrix_data(par))]
    def model(s):
        curr = par*np.exp(s)
        b, y, coef, _ = construct(curr, phases, coupling)
        return extract(b, y, x), coef
    def loss(s):
        return np.log(inputs(model(s)[0])/target)
    def jac(s):
        d = 2.e-5
        return np.column_stack([(loss(s+e)-loss(s-e))/(2*d) for e in d*np.eye(10)])
    fit = least_squares(loss, np.zeros(10), jac=jac, max_nfev=35, gtol=1.e-10)
    if max(abs(fit.fun)) > 1.e-6:
        raise ArithmeticError((coupling,fit.fun))
    obs, coef = model(fit.x)
    print(f"  x {x:g} y* {coupling:.2f} max relative input error {max(abs(fit.fun)):.2g} "
          f"light deficits {obs['deficit'][1:3]} ratio {obs['deficit'][1]/obs['deficit'][2]:.8f}"
          f" leakage {obs['leak'][1]:.6g} refit leading ratio {coef[1]/coef[2]:.8f}")
    print(f"  massless tree W charm fraction {obs['w_charm']:.10f}")
    return obs


def phase_sample(label, par):
    # A finite sensitivity scan on fixed central quark inputs. No optimization
    # or global claim. Include the better-conditioned kinetic complement test.
    for direct in (True,False):
        accepted = []
        minima = []
        for pc in 2*np.pi*np.arange(20)/20:
            for pt in 2*np.pi*np.arange(20)/20:
                _,_,_,minimum = construct(par,(pc,pt),1000.,direct)
                minima.append(minimum)
                if minimum < 3.5:
                    _,_,c,_ = construct(par,(pc,pt),3.5,direct)
                    accepted.append(c[1]/c[2])
        result = (min(accepted), max(accepted)) if accepted else None
        print(f"  {label} direct={direct} grid: {len(accepted)}/400 admitted at y*=3.5, "
              f"lowest threshold {min(minima):.6f}, sampled ratio range {result}")


def main():
    for label, (up, down, sines, phase) in DATA.items():
        par = np.array([*up,*down,*sines,phase])
        print(label)
        for branch, phases, *_ in TWO_PASSES[label]:
            direct = branch=="direct"
            # y*=60 is only a way to evaluate the threshold of the other branch.
            _,_,_,minimum = construct(par, phases, 60., direct)
            print(f"  {branch}, phases {phases}, minimum coupling {minimum:.7f}")
            if direct:
                assert minimum > np.sqrt(4*np.pi)
                continue
            if label=="MZ":
                b,y,coeff,_=construct(par,phases,4.)
                tests=[]
                for x in [1.e-5,5.e-6]:
                    obs=extract(b,y,x)
                    ratio=2*obs["loss"][1]/obs["deficit"][1]
                    print(f"  x {x:g} row check {ratio:.10f} heavy leakage {obs['leak'][1]:.10g}")
                    assert abs(ratio-1)<.001
                    assert np.max(abs(obs["deficit"][1:]/(x*x*coeff[1:])-1))<.001
                    tests.append(obs["leak"][1])
                print("  leakage ratio", tests[0]/tests[1])
                assert abs(tests[0]/tests[1]/16-1)<.03
                derivative_check(b,y,1.e-4)
            for coupling in ([2.8,3.,3.5] if label=="MZ" else [1.7,2.,3.5]):
                _,_,coeff,_=construct(par,phases,coupling)
                assert coupling**2 < 4*np.pi
                print(f"  y* {coupling:.2f} leading coefficients {coeff[1:]} ratio {coeff[1]/coeff[2]:.8f}")
                if label=="MZ":
                    refit(par,phases,coupling,1.e-4)
        phase_sample(label,par)


if __name__=="__main__":
    main()
