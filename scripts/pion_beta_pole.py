"""Pion beta decay, projected Dirac exchange and regular contacts (DualSM #29).

All masses in GeV. The SM normalization is inclusive. New amplitudes use
tree-level shapes, with an explicit optional common vector normalization.
"""
from math import hypot, pi, sqrt
from numpy.polynomial.legendre import leggauss
import numpy as np

MCH, MNE, ME = .13957039, .1349768, .000510999
GF, VUD = 1.1663787e-5, .97367
HBAR, LIFE = 6.582119569e-25, 2.6033e-8
MASS, BREAKING = .940, .940**2
LAMBDA = (MCH**2-ME**2)*MNE**2/BREAKING**2
SM = 1.0390e-8*(VUD/.97435)**2


class Spectrum:
    def __init__(self, n=96, vud=VUD):
        self.weak = 2*GF*vud
        t,w = leggauss(n)
        a,b = MNE**2,(MCH-ME)**2
        # Map the square-root phase-space endpoint to a smooth node.
        s = b-(b-a)*((t+1)/2)**2
        weights = w*(b-a)*(t+1)/2
        self.s = s
        self.energy = (MCH**2+ME**2-s)/(2*MCH)
        self.L = (s-a)/2
        self.K = (MCH**2-s-ME**2)/2
        self.P = np.sqrt(self.K**2-s*ME**2)
        self.base = weights*self.P*self.L**2/s*self.weak**2/(32*pi**3*MCH**3)
        self.pole = LAMBDA/(self.weak*(MASS**2-s))
        self.rho = (b-a)/(MASS**2-b)
        h = (s-a)/(MASS**2-s)/self.rho
        self.h = h
        measure=self.base*self.P
        measure/=sum(measure)
        # Project out both independent nonderivative vector coefficients.
        # h^2/(1+alpha*h) together with 1,h spans 1,h,1/s. Use that
        # better conditioned basis and normalize in the spin-slope weight.
        alpha=self.rho*MASS**2/a
        basis=np.array([np.ones(n),h,h*h/(1+alpha*h)]).T
        q=h**3/(1+alpha*h)
        for _ in range(2):
            q-=basis@np.linalg.solve(basis.T@(measure[:,None]*basis),basis.T@(measure*q))
        self.q=q/sqrt(measure@(q*q))
        self.born=self.parts(0)[0].sum()
        self.moment=(self.base*self.P)@(h*h*self.q)/(3*self.born)
        self.moment *= (self.rho*LAMBDA/(self.weak*(MASS**2-a)))**2

    def parts(self,w,contact=0.,overlap=1.,other=0.):
        # The pole points along a unit neutrino vector. Both real local
        # amplitudes below point along the weak direction.
        u,v=2+contact,1+other
        pole=w*self.pole
        uu=abs(u)**2+abs(pole)**2+2*np.real(np.conj(u)*overlap*pole)
        uv=np.real((u+overlap*pole)*np.conj(v))
        vv=abs(v)**2
        return (self.base*(self.K*(uu+ME**2/self.s*vv)+2*ME**2*uv),
                self.base*self.P*(uu-ME**2/self.s*vv)/3)

    def report(self,*args):
        d,j=self.parts(*args)
        rate=d.sum()/self.born
        return np.array([rate, d@self.energy/d.sum()*1.e3,
                         (j-self.parts(0)[1])@self.q/self.born])

    def coefficients(self):
        plus,minus=self.report(1)[0],self.report(-1)[0]
        return (plus-minus)/2,(plus+minus)/2-1

    def rate_contacts(self,w):
        def f(c):
            return self.report(w,c)[0]-1
        a,b,c=(f(1)+f(-1))/2-f(0),(f(1)-f(-1))/2,f(0)
        return np.sort(np.roots([a,b,c]))


def main():
    np.set_printoptions(precision=11)
    assert np.allclose(Spectrum(vud=.974).coefficients(),(23.12344,133.67380),rtol=0.,atol=5.e-6)
    q=Spectrum()
    assert np.allclose(q.coefficients(),Spectrum(160).coefficients(),atol=1.e-10,rtol=0)
    print("pole product, Born BR, reference BR",LAMBDA,q.born*LIFE/HBAR,SM)
    print("interference, square",q.coefficients())
    print("rho and moment per unit squared weight",q.rho,q.moment)
    print("w, Cq, overlap | Born ratio, mean Ee (MeV), protected moment")
    for args in ((0,0,1),(.5,0,1),(-.5,0,1),(.5,0,0)):
        rate=q.report(*args)
        print(*args,rate,"inclusive estimate",rate[0]*SM)
    for c in q.rate_contacts(.5):
        rate=q.report(.5,c)
        assert abs(rate[0]-1)<1e-12
        print("rate return",c,rate,"crossed q coefficient at s=0.1",
              c+.5*LAMBDA/q.weak/(MASS**2-.1))
    for w,c,p,b in ((.5,4.,1.,-5.),(1j,3+1j,.4j,0.),(.3,-1.,0.,2.)):
        assert abs(q.report(w,c,p,b)[2]-abs(w)**2*q.moment)<2e-13
    # In the phase-agnostic comparison even exact cancellation of the
    # interference requires the following upper limit on the isolated weight.
    measured,error=1.042e-8,hypot(.004,.010)*1e-8
    ref_error=SM*hypot(.0008/1.039,2*.00032/VUD)
    rmax=(measured+2*error)/(SM-2*ref_error)
    a,b=q.coefficients()
    print("illustrative Rmax, |w|max",rmax,(a+sqrt(a*a+4*b*(rmax-1)))/(2*b))
    print("orthogonal limit",sqrt((rmax-1)/b))


if __name__=="__main__":
    main()
