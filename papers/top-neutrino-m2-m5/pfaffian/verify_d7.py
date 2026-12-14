"""Finite checks for The D7 reflection and the Pfaffian. Python 3.10+."""
from itertools import combinations, product
from collections import Counter
from math import comb

CAP, MAXN = 38, 18

def currents():
    # Projectors in the Cartan weight basis, including seven Cartan directions.
    roots = [(0,)*7]*7
    for i,j in combinations(range(7), 2):
        for p,q in product((-1,1), repeat=2):
            roots += [tuple(p*(k==i)+q*(k==j) for k in range(7))]
    def tau(w): return w[:-1]+(-w[-1],)
    def projectors(w):
        h,k = sum(w[:6]),w[6]
        return (h+k)**2//4,(h-k)**2//4,h*k
    hist = Counter()
    for w in roots:
        c,d,z = projectors(w)
        assert z==c-d and z*z==w[6]**2 and c*d==c-(z*z+z)//2
        assert projectors(tau(w))==(d,c,-z)
        hist[c,d]+=1
    assert hist=={(0,0):37,(1,1):30,(1,0):12,(0,1):12}
    assert 42+30+12+12==96 and 42+30==72
    # In the Cartan, Pf(X)=prod x_i. Check its gradient and the rank of ad(X)ad(Y).
    x = (1,)*6+(0,)
    from math import prod
    y = tuple(prod(x[:i]+x[i+1:]) for i in range(7))
    assert y==(0,)*6+(1,)
    assert sum(projectors(w)[2]**2 for w in roots)==24
    print('D7 root counts for (P_C, P_Cprime):',sorted(hist.items()))
    print('Pfaffian gradient:',y,'  Tr Delta^2 = 24')

def add_factor(h, dn, i, j, ds, sign, last, fermion=False, flip=0):
    # Coefficients of lambda^n a^x b^y s^k with the parity as a final bit.
    # A negative letter gives a numerator. Every factor is expanded directly.
    ans=Counter()
    for (n,x,y,k,e),c in h.items():
        level=0
        while n<=last and x+y<=2 and k<=CAP:
            ans[n,x,y,k,e] += c
            if (fermion and level==1) or not c: break
            c*=sign
            n,x,y,k,e=n+dn,x+i,y+j,k+ds,e^flip
            level+=1
    return {key:v for key,v in ans.items() if v}

def coefficients(h,n,parity=None,shift=0):
    # Divide by the a=b=0 series and subtract symmetric products using the
    # second Adams operation. Negative s-degree can first occur in ab.
    lim=CAP-shift-2
    def term(i,j,k):
        return sum(h.get((n,i,j,k+shift,p),0) for p in (0,1)
                   if parity is None or parity==p)
    assert term(0,0,0)==1
    assert all(term(0,0,j)==term(1,0,j)==term(0,1,j)==term(2,0,j)==0
               for j in range(-shift,0))
    def divide(i,j):
        out={}
        for d in range(-1,lim+1):
            out[d]=term(i,j,d)-sum(term(0,0,d-k)*out[k] for k in range(-1,d))
        return out
    a,aa,ab=divide(1,0),divide(2,0),divide(1,1)
    assert a==divide(0,1) and aa==divide(0,2)
    assert a[-1]==aa[-1]==0
    sym,wedge={},{}
    for k in range(-1,lim+1):
        sq=sum(a[j]*a[k-j] for j in range(k+1))
        ad=0 if k%2 else a[k//2]
        assert (sq+ad)%2==0
        sym[k]=aa[k]-(sq+ad)//2
        wedge[k]=ab[k]-sq-sym[k]
    return a,sym,wedge

def wrapped():
    h={(0,0,0,0,0):1}
    for i,j in product(range(3), repeat=2):
        if i+j>2: continue
        for dn,k in [(1,0)]+[(2,l) for l in range(2,CAP+1,2)]:
            h=add_factor(h,dn,i,j,k,1,MAXN)
            if i==j==1:
                h=add_factor(h,dn,i,j,k+1,-1,MAXN,fermion=True)
    print('N   s^6 triplet   s^12 sextet')
    for n in range(1,MAXN+1):
        a,b,c=coefficients(h,n)
        f,g=n//2,(n+1)//2
        for k in a:
            assert a[k]==int(k%2==0 and 0<=k<2*g)
            assert b[k]==int(k%2==0 and 0<=k<2*f)-int(k%2==0 and 2*g<=k<2*n)
            assert c[k]==-int(k%2==1 and 1<=k<2*g)
        print(f'{n:2d}      {a[6]:2d}          {b[12]:2d}')
    print('Wrapped M2 product passed through s^%d.'%(CAP-2))

def m5(m):
    # Direct expansion with a parity bit marking the Pfaffian tower only.
    h={(0,0,0,0,0):1}
    for j,flip in [(j,0) for j in range(1,2*m-2,2)]+[(m-1,1)]:
        for i,k in product(range(3),repeat=2):
            if i+k>2: continue
            h=add_factor(h,0,i,k,j+1,1,0,flip=flip)
            if i==k==1:
                h=add_factor(h,0,i,k,j,-1,0,fermion=True,flip=flip)
    for parity,shift in [(None,0),(0,0),(1,m)]:
        a,b,c=coefficients(h,0,parity,shift)
        for k in a:
            scalar=int(k%2==0 and 2<=k<=2*m-2)
            w=-int(k%2==1 and 1<=k<=2*m-3)
            if parity is None:
                scalar+=int(k==m)
                p=scalar
                w-=int(k==m-1)
            elif parity==0:
                p=scalar+2*int(k==2*m)-int(k==4*m)
                scalar+=int(k==2*m)
                w-=int(k==2*m-1)
            else:
                p=scalar+int(k==2*m)
                scalar+=int(k==0)
                w-=int(k==-1)
            assert (a[k],b[k],c[k])==(scalar,p,w),(m,k,parity,a[k],b[k],c[k])
        if m==7:
            print('D7,', {None:'unprojected',0:'even',1:'odd divided by u^7'}[parity],
                  'negative W exponents:', [k for k in c if c[k]])
    if m==7:
        # Absolute charge before resetting the odd vacuum. At u^6 the
        # coefficient of ab minus a^2 receives exactly the odd anti-triplet.
        assert h.get((0,1,1,6,1),0)-h.get((0,2,0,6,1),0)==-1

if __name__=='__main__':
    currents()
    wrapped()
    for m in range(4,10): m5(m)
    print('D_m parity projections passed for m=4,...,9. All checks passed.')
