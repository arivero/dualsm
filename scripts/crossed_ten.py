"""Two projection identities for the rank-two test in CHIRAL-VACUUM, issue 47.

Rounded central SM inputs of Antusch, Hinze and Saad (2510.01312), (2.4)-(2.5).
Errors illustrate sensitivity to independent inputs. There is no covariance fit.
"""
from itertools import product
from math import cos, sqrt

import numpy as np

# sin(theta_12), sin(theta_13), sin(theta_23), delta, y_s, y_b, y_mu, y_tau, y_t
BASE = np.array([.2251, .00370, .04193, 1.139, .000306, .01630, .000585042, .0099378, .967])
# Equation (2.4) quotes the tau error as 0.00014 times 10^-2.
ERR = np.array([.0008, .00008, .00041, .023, .000004, .00009, .000000075, .0000014, .004])
YC, DYC = .00356, .00006


def invert(data, high, sign, xi):
    """Use no charm Yukawa. Return first and second lepton factors, R, charm Yukawa."""
    a,b,c,phase,s,d,mu,tau,top=data
    ca,cb,cc=(sqrt(1-x*x) for x in (a,b,c))
    v=ca*cb
    p=b*b/(1-v*v)
    z=(a*c)**2+(ca*cc*b)**2-2*a*c*ca*cc*b*cos(phase)
    # z=|V_td|^2, so sin^2(theta)=z/(1-|V_ud|^2).
    w=z/(1-v*v)
    first=(1-p)*d*d+p*s*s
    second=p*d*d+(1-p)*s*s
    det=tau*mu/(s*d)
    tr=tau*tau+mu*mu
    root=sqrt(tr*tr-4*first*second*det*det)
    l1=sqrt((tr+root)/(2*first)) if high else sqrt(2*second*det*det/(tr+root))
    l2=det/l1
    assert 0<l1<1 and l2>1
    k=2+xi*xi-1/(l2*l2)
    u=sign*v/l2
    r=(u+sqrt(k*(k+u*u-1)))/(k+u*u)
    assert 0<r<1
    # w + (1-w)y^2 = r y, y=y_c/y_t. Retain the hierarchical solution.
    y=2*w/(r+sqrt(r*r-4*w*(1-w)))
    assert 0<y<1 and abs(w+(1-w)*y*y-r*y)<1e-14
    return np.array([l1,l2,r,top*y])


def reconstruct(data, high, sign, xi):
    """Check sufficiency by recovering the real flip and both kinetic projections."""
    l1,l2,r,_=invert(data,high,sign,xi)
    v=sqrt((1-data[0]**2)*(1-data[1]**2))
    basis=np.array([[1.,1/sqrt(2)],[0.,1/sqrt(2)]])
    u=basis[:,1]
    measured=np.array([[.5/l2**2,sign*v*r/(sqrt(2)*l2)],
                       [sign*v*r/(sqrt(2)*l2),r*r]])/(1+xi*xi)
    inv=np.linalg.inv(basis)
    g=inv.T@measured@inv
    # Undo the added ten.  The unnormalized projection is I - z z^T.
    p=np.linalg.inv(np.linalg.inv(g)-xi*xi*np.outer(u,u))
    eig,rot=np.linalg.eigh(p)
    assert 0<eig[0]<1 and abs(eig[1]-1)<1e-10
    x=np.r_[sqrt(1-eig[0])*rot[:,0],sqrt(eig[0])]
    proj=np.eye(3)-np.outer(x,x)
    v2=proj@np.r_[u,0]
    response=proj@np.linalg.solve(np.eye(3)+xi*xi*np.outer(v2,v2),proj)
    assert np.allclose(g,response[:2,:2],atol=2e-13,rtol=0.)
    assert abs(r*r-(v2@v2)*(1+xi*xi)/(1+xi*xi*(v2@v2)))<1e-13
    # The first lepton factor can be obtained with any interior chi_Q=chi_U.
    chi=.5
    assert 0<l1*l1*chi<1
    return x


def finish(data, high, sign, chi):
    # The measured angle fixes C'/A for each *predicted* y. No use of YC.
    a,b,c,phase,s,d,mu,tau,top=data
    ca,cb,cc=(sqrt(1-x*x) for x in (a,b,c))
    w=((a*c)**2+(ca*cc*b)**2-2*a*c*ca*cc*b*cos(phase))/(1-(ca*cb)**2)
    lo,hi=0.,1.
    def residual(xi):
        y=invert(data,high,sign,xi)[3]/top
        return xi/sqrt(1+xi*xi)-sqrt(1-chi)*y/(sqrt(w*(1-w))*(1-y*y))
    assert residual(lo)<0 and residual(hi)>0
    for _ in range(56):
        x=(lo+hi)/2
        if residual(x)>0:
            hi=x
        else:
            lo=x
    l1,l2,r,yc=invert(data,high,sign,x)
    return np.array([x,r,yc])


def check(data, high, sign, chi):
    # Rebuild the mass matrix, check its column eigenvector and the lepton spectrum.
    x,r,yc=finish(data,high,sign,chi)
    v=reconstruct(data,high,sign,x)
    l1,l2,*_=invert(data,high,sign,x)
    n=1-.5*(v[0]+v[1])**2
    b0=sqrt(n/(1+x*x*n))
    c0=1/sqrt(1+x*x)
    y0=sqrt(1-chi)
    h=np.array([[y0,x*b0],[x*c0,0.]])
    ev,q=np.linalg.eigh(h.T@h)
    a,b,c,delta,s,d,mu,tau,top=data
    assert abs(top*sqrt(ev[0]/ev[1])-yc)<1e-14
    ca,cb,cc=(sqrt(1-z*z) for z in (a,b,c))
    sd=1-(ca*cb)**2
    td2=(a*c)**2+(ca*cc*b)**2-2*a*c*ca*cc*b*cos(delta)
    assert abs(q[1,1]**2*sd-td2)<1e-14
    # Rephase the measured first column. The common plane fixes this
    # column already, while the two columns of the down source are free.
    phase=np.exp(1j*delta)
    ckm=np.array([[ca*cb,a*cb,b/phase],
                  [-a*cc-ca*c*b*phase,ca*cc-a*c*b*phase,c*cb],
                  [a*c-ca*cc*b*phase,-ca*c-a*cc*b*phase,cc*cb]])
    # Coordinates are (primary, second up, null up).
    up=np.eye(3)[:,[2,0,1]]
    up[:2,1:]=q
    first=np.array([1.,0.,0.])
    second=np.array([0.,sign*ca*cb,sqrt(sd)])
    light=np.array([0.,-sign*sqrt(sd),ca*cb])
    down_basis=np.stack([first,second],axis=1)
    target=ckm*((up.T@light)/ckm[:,0])[:,None]
    assert np.allclose(target.conj().T@target,np.eye(3),atol=2e-13,rtol=0.)
    # This reconstructs the common rank-two source, not a new up vertex.
    factors=np.diag([sqrt(chi),1/(sqrt(2)*l2*sqrt(1+x*x))])
    columns=down_basis.T@up@target@np.diag([0.,s,d])
    source=np.linalg.solve(factors,columns)
    recovered=down_basis@factors@source
    assert np.allclose(up.T@recovered,target@np.diag([0.,s,d]),atol=1.e-14,rtol=0.)
    lepton=np.diag([l1,l2])@factors@source
    assert np.allclose(np.linalg.svd(lepton,compute_uv=False),[tau,mu],rtol=1e-10,atol=0.)
    return v


def main():
    np.set_printoptions(precision=8)
    for high,sign in product((False,True),(-1,1)):
        nominal=invert(BASE,high,sign,0.)
        print("large first",high,"sign",sign, "l1 l2 R(0) yc(0)",nominal)
        print("  xi, R, yc at lower endpoint",finish(BASE,high,sign,0.))
        val=finish(BASE,high,sign,.5)
        slopes=np.array([(finish(BASE+dx,high,sign,.5)-finish(BASE-dx,high,sign,.5))/2
                         for dx in np.diag(ERR)])
        sigma=np.linalg.norm(slopes,axis=0)
        print("  at chi=.5",val,"input sensitivities",sigma, "flip",check(BASE,high,sign,.5))
        print("  difference in combined input errors",(val[2]-YC)/np.hypot(sigma[-1],DYC))
        assert val[2] < nominal[3] and val[2] > finish(BASE,high,sign,0.)[2]
    # Invert the relation on the near branch as a diagnostic only.
    a,b,c,phase,_,_,_,_,top=BASE
    ca,cb,cc=(sqrt(1-x*x) for x in (a,b,c))
    v=ca*cb
    w=((a*c)**2+(ca*cc*b)**2-2*a*c*ca*cc*b*cos(phase))/(1-v*v)
    r=w*top/YC+(1-w)*YC/top
    l=invert(BASE,True,-1,0.)[1]
    print("required R, inferred xi^2",r,(1+v*r/l)**2/(1-r*r)-2+1/l**2)


if __name__=="__main__":
    main()
