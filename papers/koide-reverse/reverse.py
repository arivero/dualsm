"""Reproduce the fixed-point Koide elimination and the flavour tests.

Python >=3.10, numpy, scipy, sympy, python-flint 0.9.0. No external files.
Run python3 reverse.py > results.txt from this directory. Do not use -O.
Treat rounded entries in arXiv:2612.12480v1 Table 8 as exact decimals
only for the algebraic count. Other fits are numerical diagnostics.
"""
from itertools import combinations, product
from math import sqrt
import flint as fl
from flint import arb
import sympy as sp
import numpy as np
from scipy.optimize import root

if not __debug__:
    raise RuntimeError("The interval checks require assertions")
fl.ctx.prec = 384


def hermitian(diagonal, upper):
    """Upper entries are (12), (13), (23), with their conjugates below."""
    block = np.diag(np.asarray(diagonal, dtype=complex))
    i, j = np.triu_indices(3, 1)
    block[i, j] = upper
    block[j, i] = np.conj(upper)
    return block


def invroot(k):
    vals, vecs = np.linalg.eigh(k)
    if np.min(vals) <= 0:
        raise ValueError("Nonpositive kinetic matrix")
    return (vecs * vals**(-0.5)) @ vecs.conj().T


def spectra(m):
    return np.linalg.svd(m, compute_uv=False)  # largest first


def detabs(m):
    return abs(np.linalg.det(m))


def printed_table():
    # Table 8, D and L are full Hermitian matrices. K_E = K_U.
    kq = np.diag([.35414, .69705, .93231])
    ku = np.diag([.06750, .23938, .20335])
    kd = hermitian([.001607, .01352, .01888],
                   [-.00147-.00033j, .00160-.00093j, .00352-.00333j])
    kl = hermitian([.001424, .008980, .02135],
                   [-.00158-.00094j, .00034+.00001j, -.00019+.00130j])
    # I_d has rows Q3,Q4,Q5. I_e has columns U3,U4,U5.
    idown = np.array([
        [.08131+.09238j, -.03570+.17821j, -.12206+.64078j],
        [-.00153-.00495j, .00451-.01540j, .01193-.01497j],
        [-.01754-.04302j, .06706-.10314j, .07874-.15010j]])
    ilep = np.array([
        [-.06910-.03880j, .16705+.02975j, -.30873+.15163j],
        [-.00268-.00849j, .03492+.00748j, -.09049+.02046j],
        [-.00075-.01128j, .05193+.02783j, -.14265-.02340j]]).T
    return kq, ku, kd, kl, idown, ilep


kq, ku, kd, kl, idown, ilep = printed_table()
A = invroot(kq) @ idown @ invroot(kd).T
B = invroot(kl) @ ilep @ invroot(ku)
KH = np.array([.02702, .005504, .007902])
VD = np.array([.855697, .50991+.08103j, .03457-.00309j])
VU = np.array([.999894, .01411-.00370j, .000068+.000306j])
IH = np.array([[0,44.63120-2.04231j,-7.77065+2.26615j],
               [.04469+.10865j,0,.56606+1.10164j],
               [1.56622+1.74537j,-.56606-1.10164j,0]])
UP = invroot(kq) @ IH @ invroot(ku)
C = .00264831

# Antusch-Hinze-Saad arXiv:2510.01312v2 PDF Table 6, 3 TeV, 2024 inputs.
# Rows contain SM-normalized GUT-scale values (millionths). Ratios below
# only compare fields with a common sin(beta) or cos(beta).
TARGET = {5: [4.9,97,5480,2.0010,421.54,7170,2.79,1410,505800],
          10:[4.9,98,5500,2.0095,423.34,7223,2.76,1390,494700],
          30:[5.2,103,6000,2.1128,445.15,7889,2.76,1390,502000],
          50:[5.9,118,7660,2.4248,511.04,10089,2.79,1410,531200]}


def exact_minors():
    # Shortest decimal round-trip recovers each entry as printed. No
    # square roots: each diagonal factor occurs twice in every minor.
    def rational(m):
        def rat(x):
            return sp.Rational(str(float(x)))
        return sp.Matrix([[rat(z.real)+sp.I*rat(z.imag) for z in row] for row in m])
    q,u,d,l,id_,ie = map(rational, printed_table())
    for g,k in [(id_*d.T.inv()*id_.H,q),(ie.H*l.inv()*ie,u)]:
        g = sp.simplify(g*k.inv())
        minors = [[sp.expand(g.extract(sub,sub).det()) for sub in combinations(range(3),n)]
                  for n in (1,2,3)]
        assert all(m.is_positive for row in minors for m in row)
        yield minors


def invariants(coeff,x,y,inverse):
    a,b,c = coeff
    t = a[0]+a[1]*x+a[2]*y
    u = b[0]*x+b[1]*y+b[2]*x*y
    p = c[0]*x*y
    # Inversion represented by pair products, with the common scale dropped.
    return (u,t*p,p**2) if inverse else (t,u,p)


def elimination(t,u,p):
    return ((t**2-196*u)**4 - p*t*(12811264*t**4+5063188480*t**2*u+172778045440*u**2)
            + 1533126639616*p**2*(t**2-6*u))


def polynomials():
    ctx = fl.fmpz_mpoly_ctx.get(('x','y'))
    x,y = ctx.gens()
    for j,rows in enumerate(exact_minors()):
        scale = sp.ilcm(*(v.q for row in rows for v in row))
        ints = [[int(v*scale**n) for v in row] for n,row in enumerate(rows,1)]
        p = elimination(*invariants(ints,x,y,j==0))
        yield p//p.content()


def project(p,q,index):
    r = p.resultant(q,1-index)
    assert r and r.degrees()[1-index]==0
    s = fl.fmpz_poly([])
    for exps,coef in r.to_dict().items():
        s[exps[index]] = coef
    s = s//s.content()
    roots = s.complex_roots()
    assert len(roots)==s.degree()==128 and all(m==1 for z,m in roots)
    # FLINT provides isolating balls. Non-real roots must be clear of
    # the real axis and all real roots must have an unambiguous sign.
    assert all((z.imag.is_zero() and (z.real>0 or z.real<0)) or
               not z.imag.contains(0) for z,m in roots)
    positive = sorted([z.real for z,m in roots if z.imag.is_zero() and z.real>0],
                      key=float)
    assert len(positive)==12
    assert all(b>a for a,b in zip(positive,positive[1:]))
    print('projection', 'xy'[index], 'degree', s.degree(), 'positive',len(positive))
    return positive


def value(poly,x,y):
    return sum(int(z)*x**i*y**j for (i,j),z in poly.to_dict().items())


def certify(p,q,x,y):
    # Krawczyk inclusion for polynomial pair. Boxes include the entire
    # pair of projected root balls. C below is a point preconditioner.
    f = [p,q]
    def jac(X,Y):
        return np.array([[value(t.derivative(i),X,Y) for i in (0,1)]
                         for t in f],dtype=object)
    m,n=x.mid(),y.mid()
    X,Y = arb(m,abs(m)*arb('1e-30')),arb(n,abs(n)*arb('1e-30'))
    assert X.contains(x) and Y.contains(y)
    (a,b),(c,d)=jac(m,n)
    inv = np.array([[d,-b],[-c,a]],dtype=object)/(a*d-b*c)
    inv = np.array([[t.mid() for t in row] for row in inv],dtype=object)
    assert not (inv[0,0]*inv[1,1]-inv[0,1]*inv[1,0]).contains(0)
    z = np.array([m,n],dtype=object)
    D = np.array([X-m,Y-n],dtype=object)
    J = np.array([[arb(1),arb(0)],[arb(0),arb(1)]],dtype=object)-inv@jac(X,Y)
    K = z - inv@np.array([value(t,m,n) for t in f],dtype=object) + J@D
    assert X.contains_interior(K[0]) and Y.contains_interior(K[1])
    assert all(abs(row[0])+abs(row[1])<1 for row in J)
    return X,Y


def real_coeffs(rows):
    return [[arb(int(v.p))/int(v.q) for v in row] for row in rows]


def classify(coeff,x,y,inverse):
    t,u,p=invariants(coeff,x,y,inverse)
    z=u/t**2
    for sign in (-1,1):
        h=(136+sign*8*(3*(1+572*z)).sqrt())/143
        residual=(8-7*h)**4-1536**2*h*p/t**3
        assert residual.contains(0)==(sign==1)
    assert h>1 and not (8-7*h).contains(0)
    return '+' if 8-7*h>0 else '-'


def enclosed_ratio(coeff,x,y,guess):
    # Three disjoint sign changes for the characteristic polynomial
    # of the unnormalised Gram matrix enclose all three squared masses.
    t,u,p=invariants(coeff,x,y,False)
    def f(v):
        return ((v-t)*v+u)*v-p
    boxes=[]
    for s in guess:
        v=arb(float(s))**2
        ext=v*arb('1e-7')
        assert f(v-ext)*f(v+ext)<0
        boxes.append(arb(v,ext))
    assert boxes[2]>boxes[1]>boxes[0]>0
    return (boxes[1]/boxes[0]).sqrt()


def koide(m,sign='+'):
    s=np.sqrt(m)
    if sign=='-':
        s[np.argmin(m)] *= -1
    return sum(m)/sum(s)**2


def directions():
    p,q=polynomials()
    print('total degrees',p.total_degree(),q.total_degree())
    X,Y=[project(p,q,i) for i in (0,1)]
    md,ml=map(real_coeffs,exact_minors())
    solutions=[]
    for x,y in product(X,Y):
        if not (value(p,x,y).contains(0) and value(q,x,y).contains(0)):
            continue
        Xb,Yb=certify(p,q,x,y)
        signs=classify(md,Xb,Yb,True)+classify(ml,Xb,Yb,False)
        w=np.sqrt([1.,float(x),float(y)])
        vd=w*np.sqrt(KH)
        vd/=np.linalg.norm(vd)
        d=spectra(np.diag(w)@A)[::-1]
        l=spectra(B@np.diag(w))[::-1]
        sd=enclosed_ratio(md,Xb,Yb,d)
        me=enclosed_ratio(ml,Xb,Yb,l)
        assert me<145
        if signs=='++':
            assert me<130
        assert max(abs(koide(1/d,signs[0])-2/3),abs(koide(l,signs[1])-2/3)) < 1e-10
        solutions.append((signs,float(x),float(y),vd,float(sd),float(me)))
    assert len(solutions)==12 and sum(s[0]=='++' for s in solutions)==6
    print('Signs: inverse d, lepton (minus = negative smallest root).')
    for s,x,y,v,sd,me in solutions:
        print(s,'x,y %.12g %.12g'% (x,y),'v',v,'s/d %.6f mu/e %.6f'%(sd,me))
    return solutions



def minor_data(h):
    pairs = list(combinations(range(3),2))
    w = np.array([abs(h[i,j])**2 + abs(h[j,i])**2 for i,j in pairs])
    p = np.array([abs(h[i,j])**2 for i,j in pairs])/w
    v = p*(1-p)
    D = detabs(h)**2 / np.prod(w)
    return w,p,v,D


def second(masses):
    e = np.square(masses)
    e /= e.sum()
    return sum(e[i]*e[j] for i,j in combinations(range(3),2))


def up_matrix(v,base=UP):
    a,b,c = C*v/np.linalg.norm(v)/np.sqrt([.554,.30622,.10290])
    return base*np.array([[0,a,b],[a,0,c],[b,c,0]])


def up_checks(solutions):
    w,p,v,D = minor_data(UP)
    coeff = 2*np.sqrt((v[1]-v[0])*(v[2]-v[0])/D)
    floor = np.sqrt((1-p[0])/p[0])
    assert v[0]==v.min() and coeff>1
    print("p, v, D, C and floor",p,v,D,coeff,floor)
    print("printed up",spectra(up_matrix(VU))[::-1])
    rng=np.random.default_rng(20261226)
    for _ in range(500):
        M=up_matrix(rng.normal(size=3)+1j*rng.normal(size=3))
        W,P,_,_=minor_data(M)
        X=W/W.sum()
        correction=(X[0]*X[1]*(P[0]-P[1])**2 +
                    X[0]*X[2]*(1-P[0]-P[2])**2 +
                    X[1]*X[2]*(P[1]-P[2])**2)
        assert abs(second(spectra(M))-v@X-correction)<2e-14
    print("AHS beta, s/d, mu/e, R, c/t, I2, Kinv, Kl")
    for beta, values in TARGET.items():
        d,l,u=np.array(values,dtype=float).reshape(3,3)
        print(beta,d[1]/d[0],l[1]/l[0],np.prod(d/l),u[1]/u[2],
              second(u),koide(1/d),koide(l))
        assert second(u)<v[0]
    # Angle bound for any up fit satisfying the two stated loose ratios.
    k=max((p[0]-p[1])/(v[1]-v[0]), p[0]/(v[2]-v[0]))
    r,s=.004,1e-5
    gap=(1-r*r)/(1+r*r+s*s)
    eta=np.sqrt(k*(r*r+s*s+r*r*s*s-v[0])/gap)
    print("projector bound constants",k,eta)
    for sign,x,y,vd,sd,me in solutions:
        if sign!="++":
            continue
        ud=np.linalg.svd(np.diag(np.sqrt([1,x,y]))@A)[0]
        t=np.linalg.norm(ud[1:,0])
        print("down tilt, allowed CKM norm",t,max(0,t-eta),min(1,t+eta))
    base_ud=np.linalg.svd(np.diag(VD/np.sqrt(KH))@A)[0]
    base_uu=np.linalg.svd(up_matrix(VU))[0]
    print('published direction CKM norm',np.linalg.norm((base_uu.conj().T@base_ud)[1:,0]))


def rank_one():
    # A specific effective lepton kinetic deformation. Direction normal to
    # the first two columns of B. A fitted hypothesis, not geometric data.
    n=np.linalg.inv(B).conj().T[:,2]
    n/=np.linalg.norm(n)
    def get(z):
        w=np.exp(np.r_[0.,z[:2]])
        w/=np.linalg.norm(w*np.sqrt(KH))
        X=C*np.diag(w)
        E=np.eye(3)+np.expm1(z[2])*np.outer(n,n.conj())
        return spectra(X@A)[::-1],spectra(E@B@X)[::-1],w*np.sqrt(KH)
    def residual(z):
        d,l,_=get(z)
        return np.log([1.5*koide(1/d),1.5*koide(l),l[1]/l[0]*TARGET[30][3]/TARGET[30][4]])
    sol=root(residual,[-.058,-2.655,-.48],tol=1e-11)
    assert np.max(abs(sol.fun))<1e-10
    d,l,vd=get(sol.x)
    print("rank-one lepton example: v, eigenmultiplier, kinetic eigenvalue",
          vd,np.exp(sol.x[2]),np.exp(-2*sol.x[2]))
    print("s/d, mu/e, d/e, s/mu, b/tau",d[1]/d[0],l[1]/l[0],d/l)


def target():
    # Use seven masses and four CKM inputs. No d or tau in the fit.
    m=np.array(TARGET[30])*1e-6
    m[:6]*=np.hypot(1,30)
    m[6:]*=np.hypot(1,30)/30
    return np.r_[m,.22702,.03823,.00337,1.139]


def unit(x):
    return x/np.linalg.norm(x)


def effective(z):
    # Multiplications in the original canonical bases.
    q=np.exp([z[0],z[1],0.])
    d=np.diag(np.exp([z[2],0.,z[3]]))
    d[2,0]=d[2,2]*z[7]
    l=np.exp(z[4:7])
    vd=unit(VD*np.exp([0,z[8]+1j*z[12],z[9]]))
    vu=unit(VU*np.exp([0,z[10],z[11]]))
    w=C*vd/np.sqrt(KH)
    yu=q[:,None]*up_matrix(vu)
    yd=((w*q)[:,None]*A)@d
    ye=l[:,None]*B*w
    Ud,sd,_=np.linalg.svd(yd)
    Uu,su,_=np.linalg.svd(yu)
    se=spectra(ye)[::-1]
    V=Uu[:,::-1].conj().T@Ud[:,::-1]
    a=abs(V)
    t12,t23,t13=np.arctan2(a[0,1],a[0,0]),np.arctan2(a[1,2],a[2,2]),np.arcsin(a[0,2])
    delta=-np.angle(-V[1,0]*V[1,2].conjugate()/(V[0,0]*V[0,2].conjugate())-np.sin(t23)**2)
    return np.r_[sd[::-1],se,su[::-1],t12,t23,t13,delta], V, vd, vu


def residual(z):
    a=effective(z)[0]
    err=np.log(a/target())
    err[0]=np.log(1.5*koide(1/a[:3]))
    err[5]=np.log(1.5*koide(a[3:6]))
    return err


def refit():
    # This sparse support was selected after exploring alternatives.
    # Start near the fitted branch. Confirm the solution and local rank.
    seed=[-.083,-.421,.489,.475,-.370,-.439,.610,.477,.358,.142,-.123,.165,.089]
    ans=root(residual,seed,tol=1.e-10)
    z=ans.x
    assert np.max(abs(ans.fun))<1e-8
    a,V,vd,vu=effective(z)
    print("deformed logarithms, shear and phase",z)
    print("Higgs magnitudes",abs(vd),abs(vu))
    print("new GUT Yukawas and CKM",a)
    print("ratios to AHS",a/target())
    print("maximum absolute log residual, 11 inputs + 2 Koides",np.max(abs(ans.fun)))
    J=(V[0,1]*V[1,2]*np.conj(V[0,2]*V[1,1])).imag
    t12,t23,t13,delta=a[9:]
    np.testing.assert_allclose(J,np.cos(t12)*np.sin(t12)*np.cos(t23)*np.sin(t23)*
                               np.cos(t13)**2*np.sin(t13)*np.sin(delta),atol=1e-13)
    print("J and CKM moduli",J,abs(V))
    for h in [1.e-4,1.e-5]:
        jac=np.stack([(residual(z+h*e)-residual(z-h*e))/(2*h) for e in np.eye(13)],axis=1)
        print("Jacobian at step",h,"least singular value",min(spectra(jac)))
        print("Higgs log-magnitude block determinant",np.linalg.det(jac[[0,5],8:10]))
    # Rank-two Higgs mass matrix obstruction coefficient.
    print("mass-matrix bound coefficient (new)",abs(vu[2])*np.linalg.norm(vd[1:]))
    print("mass-matrix bound coefficient (printed)",abs(unit(VU)[2])*np.linalg.norm(unit(VD)[1:]))


if __name__=='__main__':
    np.set_printoptions(precision=9)
    solutions=directions()
    up_checks(solutions)
    rank_one()
    refit()
