#!/usr/bin/env python3
"""Exact branch, source and pion width checks for GOLDSTINO-RESPONSE.md."""
import sympy as sp

a,b,k,p,u,m,c,mu,h,eta,scale=sp.symbols('a b k p u m c mu h eta scale',positive=True)
# Positive real slice, holomorphic derivative = half radial derivative.
v=2*a*b*u+k**2*(u-p)**2
at=p-a*b/k**2
assert sp.diff(v,u).subs(u,at)==0 or sp.simplify(sp.diff(v,u).subs(u,at))==0
vmin=sp.factor(v.subs(u,at))
assert sp.simplify(vmin-2*a*b*p+(a*b/k)**2)==0
assert sp.simplify(p*sp.diff(vmin,p)/2-a*b*p)==0
# E = m_t Lambda_e6^3, C_5^2=-E/mu^2. Two factors of C_5^2 cancel signs.
E=sp.Symbol('E',positive=True)
P=mu**5/E*c**3*h
assert sp.simplify((c*P/(mu*scale)).subs(c**4,E**2/mu**4)-h*E/scale)==0
for Z,expected in [(1,sp.Rational(1,4)),(E**(-sp.Rational(1,2)),sp.Rational(5,16))]:
    V=2*eta*h*E/(scale*sp.sqrt(Z))
    assert sp.simplify(E*sp.diff(V,E)/(4*V)-expected)==0
print('Top matching, metric slopes and finite multiplier pass')
q=sp.Rational
pi,mu=q('0.13957039'),q('0.1056583755')
gamma=q('6.582119569e-25')/q('26.033e-9')
g2=16*q('3.141593')*gamma/pi/(1-(mu/pi)**2)**2
assert g2<q('2.236e-7')**2
assert (pi*pi-mu*mu)**2>q('192.8')**4*g2
assert q('0.2')**4*g2<q('1.08e-6')**2*(pi*pi-mu*mu)**2
print('Pion total-width bounds pass with pi rounded up')
