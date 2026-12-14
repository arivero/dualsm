"""Direct integer checks in the 91-dimensional adjoint of SO(14).
The Hessian is built by differentiating the Pfaffian matching expansion.
Python 3.10+ and standard library only.
"""
from functools import lru_cache
from itertools import combinations

basis=list(combinations(range(14),2))
pairs={(2*i,2*i+1) for i in range(7)}
X={k:1 for k in pairs if k[0]<12}
Y={(12,13):1}

def add(a,b,m=1):
    c=dict(a)
    for k,v in b.items():
        c[k]=c.get(k,0)+m*v
    return {k:v for k,v in c.items() if v}

def bracket(a,b):
    # [Eij,Ekl]=djk Eil-djl Eik-dik Ejl+dil Ejk, Eij=-Eji
    z={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            for ii,jj,s in ((i,j,1),(j,i,-1)):
                for kk,ll,t in ((k,l,1),(l,k,-1)):
                    if jj==kk and ii!=ll:
                        key=(min(ii,ll),max(ii,ll))
                        z[key]=z.get(key,0)+s*t*v*w*(1 if ii<ll else -1)
    return {k:v for k,v in z.items() if v}

@lru_cache(None)
def pf(ids):
    if not ids: return 1
    return sum((-1)**(j+1)*pf(ids[1:j]+ids[j+1:]) for j in range(1,len(ids))
               if (ids[0],ids[j]) in X)

def derivative(*coords):
    # Fix differentiated pairs in the matching, then take the remaining minor.
    ids=list(range(14))
    value=1
    for i,j in coords:
        if i not in ids or j not in ids: return 0
        value*=(-1)**(ids.index(i)+ids.index(j)-1)
        ids.remove(i)
        ids.remove(j)
    return value*pf(tuple(ids))

def delta(z):
    return bracket(X,bracket(Y,z))

def D2(z,s):
    # Twice D_s to stay integral.
    return bracket(add(X,Y,s),bracket(Y,z))

def tau(z):
    return {k:v*(-1 if 13 in k else 1) for k,v in z.items()}

assert {k:derivative(k) for k in basis if derivative(k)}==Y
trace=[0,0]
for k in basis:
    z={k:1}
    h={l:derivative(k,l) for l in basis if derivative(k,l)}
    # Full Hess Pf = Delta + X tensor Y + Y tensor X.
    assert h==add(add({},delta(z),-1),add({k1:X.get(k,0) for k1 in Y},
                                         {k1:Y.get(k,0) for k1 in X}))
    for i,s in enumerate((-1,1)):
        d=D2(z,s)
        assert D2(d,s)==add({},d,-2*s)
        assert D2(d,-s)=={}
        assert tau(d)==add({},D2(tau(z),-s),-1)
        trace[i]+=-s*d.get(k,0)
assert trace==[24,24]  # twice the rank
print('Pfaffian gradient and all 91 x 91 Hessian entries agree.')
print('The two projectors are orthogonal, of ranks 12 and 12, and exchanged by reflection.')
