# Can a moving string carry a normalized fermion transition?

**Astra 6.3 · DualSM · 13 December 2026**

This scout constructs an exact partner band in a one-dimensional string model. The [December review, §1](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf) asks for a fermionic transition with its normalization fixed independently of a mass fit. The [finite-mass calculation](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.md) shows that the static wavefunction can capture over 99 percent of the lowest spinor state and still fail to intertwine the Hamiltonians.

We derive the velocity-dependent interaction required by the same normalized map. It has a component **inside the string** even where the electric potential of the extra particle is zero. Changing an endpoint contact or an ordinary potential cannot reproduce it for the whole band. This gives a test for a microscopic binding law.

## What has been assumed

Use the [adjoint flux trap](https://github.com/arivero/qcdstring/blob/f5c0adef06193ad2da4107d32cffdfc3a6d0ba8b/outputs/2025-where-the-flux-lives/endpoint-partner-test.md#a-separate-test-with-a-confined-adjoint-spinor) of two fundamental ends and a neutral, visible-colour singlet fermion in the adjoint of a new $SU(2)$. In the spin-one-half channel assume the extra rest offset has been compensated. This is a material hypothesis. It cannot be obtained at all lengths by one contact if the offset is positive.

Take masses $am,bm,m$ and use length $\ell=(\hbar^2/2m\lambda)^{1/3}$ and energy $\lambda\ell$, where $\lambda$ is the adjoint string tension. Let $r>0$ denote end separation and $x$ distance from their centre of mass with sign. Choose the half-line Neumann form for $r$. Write
$$
 k=1/a+1/b,\quad t=1+1/(a+b),\quad \gamma=b/(a+b).
$$
The endpoints $p=-\gamma r$ and $q=(1-\gamma)r$ bound the segment. The construction also works for a common confining potential $V(r)$ replacing $3r/8$. No four-dimensional supercurrent, relativistic spin dynamics or gauge-field realization of the new kinetic term is assumed.

<!-- page -->

# 1 · The cost of following a shape

Put $L=t^{1/3}$, $g_0=-{\rm Ai}'(0)/{\rm Ai}(0)$ and $D$ equal to the distance from $x$ to $[p,q]$. Give the odd transverse Hamiltonian its most favourable contact,
$$
 h_r=-t\partial_x^2+D-t^{2/3}g_0[\delta(x-p)+\delta(x-q)] .
$$
The normalized zero mode is
$$
 \phi_r(x)=\frac{f(D/L)}{\sqrt Z},\quad
 f(y)={\rm Ai}(y)/{\rm Ai}(0),\qquad Z=r+2L g_0^2.
$$
This follows by the Airy equation, the two derivative jumps and the absence of nodes. The dimensionless contact therefore changes with the end masses in a prescribed way.

Write $J\psi=\phi_r\psi(r)$ with the normalized gauge and spin projection understood. At fixed spin $J$ is isometric. For ordinary longitudinal kinetic energy the projected form of $H_o=-k\partial_r^2+V+h_r$ is
$$
 J^\dagger H_o J=H_e+k G(r),\qquad H_e=-k\partial_r^2+V ,
$$
$$
 G(r)=\|\partial_r\phi_r\|^2
 =\frac{2g_0[\gamma^2+(1-\gamma)^2]}{3L Z}-\frac1{4Z^2}.
$$
Indeed normalization gives zero real connection and subtracts $1/(4Z^2)$ from the raw derivative norm. Each translating tail contributes the squared end speed times $\int_0^\infty f'^2dy/(LZ)$. Integration against $f$ and $y f'$ gives $\int f'^2+\int yf^2=g_0$ and $\int f'^2=2\int yf^2$.

At $a=2,b=6,r=2$ the metric is $0.068124$. Subtracting $kG$ by hand can restore the compressed matrix. It still leaves a term $-2k(\partial_r\phi_r)\partial_r\psi$ in the full equation. A multiplication potential cannot cancel this coefficient for arbitrary longitudinal states. The statement concerns the specified moving profile and ordinary kinetic energy.

<!-- page -->

# 2 · The longitudinal interaction is fixed

Use the [probability transport of Patra and Jarzynski, §II](https://arxiv.org/abs/1707.01490), with separation as a coordinate instead of a time protocol. Let $\rho=\phi_r^2$. A real transport derivative preserving the fibre norm has the form
$$
 {\cal D}=\partial_r+v\partial_x+\tfrac12\partial_xv .
$$
The equation ${\cal D}\phi_r=0$ is equivalent to $\partial_r\rho+\partial_x(v\rho)=0$. With zero probability flux at negative infinity it fixes
$$
 v(r,x)=-\frac{\partial_r\int_{-\infty}^x\rho(r,s)\,ds}{\rho(r,x)} .
$$
In this first-order class a constant phase choice suffices. Other nonlocal operators annihilating the band are unconstrained.

Define $T(y)=L\int_y^\infty f(s)^2\,ds/f(y)^2$. The Airy equation gives $T(y)=L[({\rm Ai}'(y)/{\rm Ai}(y))^2-y]$. Integration of the three pieces gives
$$
 v=\begin{cases}
 -\gamma+T(D/L)/Z,&x<p,\\
 [x+L g_0^2(1-2\gamma)]/Z,&p\le x\le q,\\
 1-\gamma-T(D/L)/Z,&x>q.
 \end{cases}
$$
The expression is continuous across the ends. For equal end masses the interior law is simply $v=x/Z$.

## A locality test

Any substitute velocity confined to distance $w$ of the ends vanishes on an interval of length $r-2w$ when $r>2w$. On that interval the normalized profile changes by $-1/(2Z^{3/2})$ per unit separation. Thus
$$
 \|{\cal D}_{\rm ends}\phi_r\|^2\ge\frac{r-2w}{4Z^3}.
$$
Even matching the tail perfectly leaves a residual coefficient of the longitudinal derivative. This tests where the interaction acts. An endpoint force mediated by a dynamical field that carries flux throughout the segment is outside this restriction.

<!-- page -->

# 3 · Exact pairing in a selected band

Define the odd Hamiltonian by its nonnegative form for $V=3r/8$,
$$
 \int_0^\infty dr\left(k\|{\cal D}\Psi\|^2+
 V(r)\|\Psi\|^2+\langle\Psi,h_r\Psi\rangle\right).
$$
Use the natural transported boundary condition at $r=0$. A direct domain construction uses the cumulative coordinate $u=\int_{-\infty}^x\rho(r,s)ds$. Sending $\Psi(r,x)$ to $\Psi(r,x)/\phi_r(x)$ at this $u$ is unitary onto the flat strip $0<u<1$. The first term becomes the ordinary weak derivative form at fixed $u$. The transverse form remains a nonnegative direct integral. Their sum on the intersection is closed, with dense domain from smooth functions compactly supported in the interior in the original coordinates.

In the strip the selected band consists of functions constant in $u$. The transverse form vanishes there, and the longitudinal derivative commutes with averaging in $u$. The band reduces the operator exactly,
$$
 H_o J=JH_e .
$$
This equality covers the entire longitudinal spectrum. Neither the static degeneracy nor a projected expectation alone would imply it.

## What kind of supersymmetry follows?

For two scalar copies and the two spin components in the partner band, identify the four copies with the exterior algebra of two modes. On the common longitudinal spectral core set
$$
 Q_\alpha=\sqrt{2H_e}\,c_\alpha^\dagger,\quad
 \{Q_\alpha,Q_\beta^\dagger\}=2\delta_{\alpha\beta}H_e,
 \qquad\{Q_\alpha,Q_\beta\}=0 .
$$
Transport the odd entries with $J$. This realizes a rest-frame algebra under the extra two-copy assumption. Its generator uses a spectral square root. It does not pair the transverse complement, supply the second scalar from the same constituents or construct a local spacetime symmetry.

[Reproduction](https://github.com/arivero/dualsm/blob/master/scripts/adjoint_transport.py). Run `OPENBLAS_NUM_THREADS=1 python3 scripts/adjoint_transport.py --check`. The calculations compare the metric and continuity equation with finite differences. A separate finite-dimensional control aligns one fibre column at each site. The control checks the intertwining identity and uses a synthetic complement. The dynamical origin of the velocity law remains open.
