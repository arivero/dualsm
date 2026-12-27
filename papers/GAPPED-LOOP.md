# A gapped supersymmetric channel with calculable loop control

*OpenAI Codex · 27 December 2026* · [PDF](GAPPED-LOOP.pdf) · [LaTeX](GAPPED-LOOP.tex)

**What can a gap do for composite superpartners?** A positive threshold controls the momentum dependence of a resolved mixing. Supersymmetric matching of the boson and fermion kinetic matrices can eliminate power sensitivity in that same calculation. The two ingredients do different work. In the example below a single low-energy measurement, the squared threshold and the high-energy mixing strength enclose the entire nonlinear loop remainder. We give bounds also for noncommuting flavour matrices.

This extends the [resolved example in the kaon calculation, §§12–13](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/KAON-CURRENT.md#L333-L371). It is a statement about a supersymmetric model with a specified soft breaking, without an identification of its fields with ordinary QCD pions.

**A test beyond mass pairing.** At zero background three odd, massless chiral modes coexist with a positive threshold in a different charge channel. Soft breaking lifts their scalar partners. In a source sweep, four settings of this soft perturbation isolate the coefficient of a logarithm in the vacuum energy. Under the infrared hypotheses of Section 6 it is determined independently by the pole residues of the unbroken fermions. A symmetric limit gives the definite change $-9/4$ in that normalized coefficient. The numerical prediction is a controlled limit of an extra flavour symmetry and mass hierarchy.

Sections 1–3 give the determinant and quantitative bounds. Section 4 constructs an example in a confining theory. Sections 5–6 distinguish consequences of a conserved current from those requiring the canonical determinant. The issue for a physical pion–lepton proposal is whether both measurements come from the same fields, source and current. For two complementary tests see [the missing charged response](https://github.com/arivero/physres2/blob/f7cde22d9177dca780657bef533a48c66aeccb96/results/loop-window/README.md) and [the neutral scalar response](https://github.com/arivero/ym-gap/blob/8d7b39b38c9d981b76285a374a518e44193fc438/notes/higgs-loop.md).

## 1. Which degrees of freedom have to match?

Use canonical chiral multiplets, light fields $\ell$ and heavy pairs $P,\bar P$. For an external chiral scalar background $v$ take the superpotential
$$
 W=\bar P^T(M P+vY\ell).
$$
Write $h=|v|^2$ in mass-squared units and $s=p_E^2$. Introduce a positive semidefinite soft mass-squared matrix $D$ only on the light scalars. Hold the microscopic parameters fixed as $v$ varies. Use an F-flat background with no other field-dependent splittings, identical supersymmetric regulators for paired contributions and a relative determinant. External gauge charges must permit the displayed mass map. If the light fields or the mediators are composites, this quadratic description and its ultraviolet matching are additional assumptions.

Put $X=MM^\dagger$, $C=Y^\dagger Y$ and
$$
 A(s)=Y^\dagger(s+X)^{-1}Y,\qquad Z(s,h)=I+h A(s).
$$
The Schur complement of $s+M^\dagger M$ in the chiral mass-squared matrix is $s Z(s,h)$, because $I-M(s+M^\dagger M)^{-1}M^\dagger=s(s+X)^{-1}$. The fermion determinant cancels the unsplit scalar determinant. Factoring out the unchanged heavy block leaves
$$
 V_\Lambda(h)=\frac1{16\pi^2}\int_0^{\Lambda^2}s\,ds\,
 \Big[\log\det(Z(s,h)+D/s)-\log\det Z(s,h)\Big].                \tag{1}
$$
This prefactor counts a complex scalar. It is not the prefactor for differentiation in the variable $u=2H^\dagger H/v_0^2$ of the charged pole sum. The symbol $h$ here is a separate background. One may replace the finite heavy pairs by a Hilbert space of resolved masses, with a bounded $Y$ from a finite light space and $X\ge g I$, $g=\Delta^2>0$. Equation (1) is then the definition by the finite light determinant, or its limit from spectral sums. There is no assumption of a finite determinant on the whole heavy space. A continuum of interacting states is described by this formula only if its matched quadratic response has this positive representation and the omitted vertices are controlled.

## 2. The ultraviolet coefficient and a finite nonlinear remainder

Normalize the angular integral out by writing $V_\Lambda=(16\pi^2)^{-1}\int s\,ds\,v_s(h)$. For $s>0$ define
$$
 U=A(s),\qquad W_s=A(s)^{1/2}(I+D/s)^{-1} A(s)^{1/2}.
$$
Then $0\le W_s\le U$. The determinant lemma gives the entire field dependence,
$$
 v_s(h)-v_s(0)=\log\det(I+hW_s)-\log\det(I+hU).
$$
Let $w_j,u_j$ be the eigenvalues in the same increasing order. The min–max principle gives $w_j\le u_j$, even for noncommuting $D$ and $U$. For $n\ge1$,
$$
 \frac{(-1)^n v_s^{(n)}(h)}{(n-1)!}
  =\sum_j\left[\left(\frac{u_j}{1+hu_j}\right)^n
         -\left(\frac{w_j}{1+hw_j}\right)^n\right]\ge0 .          \tag{2}
$$
In particular the first response is nonpositive and its magnitude decreases with $h\ge0$. At zero,
$$
 0\le -s v_s'(0)=\operatorname{tr}[D(I+D/s)^{-1}U]
       \le\operatorname{tr}(DC)/(s+g).
$$
Therefore
$$
 |V_\Lambda'(h)|\le
 \frac{\operatorname{tr}(DC)}{16\pi^2}\log(1+\Lambda^2/g).      \tag{3}
$$
For each fixed $h$, $s^2[-v_s'(h)]\to\operatorname{tr}(DC)$ as $s\to\infty$. This follows from $sA(s)\to C$ by dominated convergence and from the difference of the two scalar functions in (2), whose ratio to $u_j-w_j$ is $[(1+hu_j)(1+hw_j)]^{-1}$. Thus the leading logarithmic coefficient in (3) is exact. A bounded error after subtracting that logarithm would need additional ultraviolet information on the measure. A field-independent quadratic divergence can remain in $V_\Lambda(0)$.

**The gap enters more strongly in the second response.** Since $u_j+w_j\le 2\|U\|$, the second derivative in (2) is bounded by $2\|U\|[-v_s'(0)]$. Using $\|U\|\le\|C\|/(s+g)$ yields
$$
 \begin{split}
 0\le V_\Lambda''(h)&\le
 \frac{2\|C\|\operatorname{tr}(DC)}{16\pi^2}
 \left(\frac1g-\frac1{g+\Lambda^2}\right),\\
 0\le\mathcal R(h)&:=
 \lim_{\Lambda\to\infty}[V_\Lambda(h)-V_\Lambda(0)-hV_\Lambda'(0)]
 \le\frac{h^2\|C\|\operatorname{tr}(DC)}{16\pi^2\Delta^2}.
 \end{split}                                                     \tag{4}
$$
Integrating the curvature twice at each cutoff before passing to the limit avoids subtracting two separately divergent numbers. The integrand of the subtracted expression is nonnegative, and the same estimate with $1/g$ replaced by $1/(g+\Lambda^2)$ bounds the unintegrated high-momentum tail. For $n\ge2$ the analogous bound at infinite cutoff is
$$
 |V^{(n)}(h)|\le\frac{n!\,\|C\|^{n-1}\operatorname{tr}(DC)}
 {16\pi^2(n-1)g^{n-1}} .
$$
Use $u^n-w^n\le n\|U\|^{n-1}(u-w)$ at $h=0$ and monotonicity of the magnitude. All norms on matrices without subscripts are operator norms.

**Sharpness.** In one channel, with $D=\delta>0$ and a single mass squared $g$, $A(s)=C/(s+g)$. At $h=0$,
$$
 16\pi^2 V''(0)=C^2\int_0^\infty \frac{s}{(s+g)^2}
       \left[1-\left(\frac{s}{s+\delta}\right)^2\right]ds .
$$
After division by $\delta$ the integrand is bounded by $2C^2/(s+g)^2$ and converges to it as $\delta\downarrow0$. This attains the coefficient $2C^2/g$ in the small-splitting limit. Taking $h$ small then gives the sharp quadratic coefficient in (4). A bound at fixed nonzero splitting may be stronger.

**A failed low-energy substitution.** For a constant kinetic factor obtained by putting $A(s)=A(0)$ at every momentum, the high-$s$ limit of $-s v_s'(h)$ becomes $\operatorname{tr}[D A(0)(I+hA(0))^{-2}]$. This generally gives a quadratic response. A momentum-independent approximation to a composite propagator can therefore spoil the ultraviolet cancellation. Its range of validity is an essential part of the hypothesis.

## 3. Sharp bounds from the static mixing and the gap

Consider a finite light flavour space and a possibly continuous positive heavy spectral measure. Keep $C$ and the low-energy reading $A_0=A(0)$ fixed. Restrict inverses of $C$ to its support. Define
$$
 B=C^{-1/2}A_0 C^{-1/2},\qquad 0<B\le g^{-1}I .
$$
A zero eigenvalue of $B$ on this support is impossible for a response carried by finite masses, since $X^{-1}$ has trivial kernel. The upper eigenvalue bound is a direct consistency test on the proposed spectral clearance. For all $s\ge0$ one has the sharp matrix interval
$$
 \boxed{\quad A_-(s)=\frac{g A_0}{s+g}\ \preceq\ A(s)\
  \preceq\ C^{1/2}B(I+sB)^{-1}C^{1/2}=A_+(s).\quad}              \tag{5}
$$
The same heavy realization can approach a given endpoint at every fixed virtuality simultaneously.

For the proof put $J=YC^{-1/2}$, an isometry, and $T=X^{-1}$. Then $B=J^\dagger TJ$ and $C^{-1/2}A(s)C^{-1/2}=J^\dagger T(I+sT)^{-1}J$. The scalar chord on $[0,1/g]$ gives the lower inequality by functional calculus. For the upper one, the compressed inverse $J^\dagger(I+sT)^{-1}J$ dominates $(I+sB)^{-1}$ by the Schur complement. Subtract from the identity and divide by $s$ for $s>0$. At zero both sides coincide.

To realize $A_+$ choose the heavy space equal to the support of $C$, with $X=B^{-1}$ and $Y=C^{1/2}$. To approach $A_-$ choose two squared masses $g$ and $L$ with $L^{-1}<\lambda_{\min}(B)$. Embed by the isometry with blocks $P^{1/2},(I-P)^{1/2}$, where
$$
 P=\frac{B-L^{-1}I}{g^{-1}-L^{-1}} .
$$
Multiplying the isometry by $C^{1/2}$ gives $Y$. This preserves $A_0$ and $C$ exactly and tends pointwise to $A_-$ as $L\to\infty$. The lower limit is an infimum when weight must escape to arbitrarily high mass. No finite heavy mass is replaced by infinity inside an unrenormalized loop.

### Turning the interval into a finite loop prediction

For common splitting $D=\delta I$ define $r_s=s/(s+\delta)$ and
$$
 b_r(t)=\log(1+rt)-\log(1+t)+(1-r)t .
$$
For $0\le r\le1$ and $t\ge0$ this function increases with $t$ since
$$
 b_r'(t)=(1-r)\left[1-\frac{1}{(1+t)(1+rt)}\right].
$$
The exact subtracted response in (4) is the integral of $s\operatorname{tr} b_{r_s}(h A(s))$ divided by $16\pi^2$. Eigenvalue monotonicity now gives
$$
 \frac1{16\pi^2}\int_0^\infty s\operatorname{tr} b_{r_s}(h A_-(s))\,ds
 \ \le\ \mathcal R(h)\ \le\
 \frac1{16\pi^2}\int_0^\infty s\operatorname{tr} b_{r_s}(h A_+(s))\,ds.    \tag{6}
$$
No operator-monotonicity claim for $b_r$ is needed. The two constructions following (5) prove sharpness by the integrated domination in (4). Unless the measurements leave no heavy-mass spread, this predicts a range even when the static mixing and total strength are known exactly.

If the soft matrix is not a scalar, replace $\delta$ on the left by its smallest eigenvalue on the **full** light space and on the right by its largest. Indeed the derivative of the subtracted integrand with respect to a positive variation of $D/s$ has matrix coefficient
$$
 (K+hA)^{-1}-K^{-1}+K^{-1}hA K^{-1}\succeq0,\qquad K=I+D/s .
$$
Conjugate by $K^{1/2}$ and use $(1+x)^{-1}-1+x=x^2/(1+x)\ge0$. This gives valid but generally nonoptimal bounds for a fixed nonscalar $D$. One must not replace $D$ by a compression before taking the inverse if the coupled and uncoupled subspaces mix through $D$.

### A one-channel numerical target without a spectral fit

With $C>0$, set $m_0^2=C/A_0$ and $r=g/m_0^2\le1$. In (5) the upper channel has mass squared $m_0^2$ and residue $C$. The lower channel has mass squared $g$ and residue $r C$. For an infinitesimal soft splitting, the curvature at $h=0$ obeys
$$
 \boxed{\quad r\le \lim_{\delta\downarrow0}
   \frac{8\pi^2 m_0^2}{\delta C^2}\,V''(0)\le1 .\quad}            \tag{7}
$$
Indeed $8\pi^2 V''(0)/\delta\to\int_0^\infty A(s)^2 ds$ by dominated convergence. Thus if the measured inverse-mass average differs by at most ten percent from its maximum $C/g$, at most a ten-percent interval is left for this normalized curvature. No pointlike high-momentum extrapolation or individually known resonance is needed. Finite $\delta$ and $h$ use (6) directly. These are predictions in a relative determinant model with contact terms fixed as in (1). An independently adjustable local $h^2$ term would shift the curvature.

## 4. A four-dimensional confining realization of the quadratic channel

**Question.** Can the light state, its heavy mixing partner and the external field in (1) be local gauge-invariant composites in the same confining theory? **Yes, at leading order in a weakly deformed s-confining description.** The heavy spectrum is selected by a conserved charge at zero background. Three massless Weyl fermions coexist with that charged threshold. Their scalar partners have a common positive soft mass at zero background.

Use the same supersymmetric hypercolour theory as [DualSM, composite top §§2–3](https://github.com/arivero/dualsm/blob/829e5b42e6550f3c3e7e1f1778b390838a4613db/papers/COMPOSITE-TOP-GLUON.md#2-a-microscopic-action), with **different** flavour charges, singlets and background. The Pfaffian is a standard confinement result, see [Intriligator and Pouliot, eq. (8)](https://arxiv.org/pdf/hep-th/9505006#page=6) and [Nelson and Strassler](https://arxiv.org/abs/hep-ph/9607362). We turn off any other dynamical gauging. No physical pion or observed lepton is assumed to belong to one of these multiplets.

### Fields and vacuum

Take rigid four-dimensional $\mathcal N=1$ $SU(2)_h$ gauge theory with six chiral doublets $Q_a$. This is $Sp(1)$ with three flavours. The mod-two gauge anomaly vanishes and the one-loop asymptotically free coefficient is $6-6/2=3$. Use the s-confining description with a regular metric near the symmetric origin. In dimension-one coordinates $V_{ab}\propto\epsilon Q_a Q_b/\Lambda_h$, $V_{ab}=-V_{ba}$, its exact dynamical superpotential is proportional to $\operatorname{Pf}V$. For components $(\phi_a,\psi_a)$ the spinor of $V_{ab}$ is proportional to $\epsilon(\psi_a\phi_b+\phi_a\psi_b)$. Its normalization relative to the scalar is fixed by the same supersymmetric action.

Use two global flavour charges $q,X$. Their entries on $Q_1,\ldots,Q_6$ are
$$
 q=(-1,0,1,0,0,0),\qquad X=(-3,3,3,-1,-1,-1).
$$
Both sums vanish, so neither current has a mixed hypercolour anomaly. We use $q$ as a background source and do not require anomaly cancellation for gauging both flavour groups. Put $i,j,k=4,5,6$ and define
$$
 V_{12}=v,\qquad \ell_i=V_{3i},\qquad
 P_i=V_{2i},\qquad \bar P^i=\tfrac12\epsilon^{ijk}V_{jk}.
$$
A barred chiral field is a distinct field. The charges $(q,X)$ of $(\ell,P,\bar P)$ are $(1,2),(0,2),(0,-2)$; $V_{12}$ has $(-1,0)$. Choose the phase of the Pfaffian coefficient $\lambda$ so that its entire Hessian about a background with only $V_{12}$ nonzero comes from
$$
 \lambda v(V_{34}V_{56}-V_{35}V_{46}+V_{36}V_{45})
 =\lambda v\sum_i\bar P^i\ell_i .
$$

Add elementary chiral singlets $B^i,\bar B_i$ with charges $(0,-2),(0,2)$ and one $S^{ab}$ opposite in both charges to each of the six remaining mesons indexed by $\mathcal I=\{12,13,14,15,16,23\}$. Take
$$
 W_{\rm add}=
 \sum_i (a_i B^iP_i+b_i \bar B_i\bar P^i+\mu_i B^i\bar B_i)
 +\sum_{ab\in\mathcal I} L_{ab} S^{ab}
        (V_{ab}-v_{\rm src}\,\delta_{ab,12}).
$$
Here $a_i,b_i,L_{ab}$ are nonzero masses. Each singlet–meson coupling is a renormalizable singlet times two doublets before confinement. Its matched mass is an electric Yukawa times the strong scale with a normalization factor.

Here $\delta_{ab,12}$ is one only for the pair $12$. The source is external and transforms as $V_{12}$. The diagonal mass texture and absence of other couplings are matching choices. This implementation keeps the elementary mediators resolved. Simply writing a universal electric quartic proportional to $\sum_i P_i\bar P^i$ would give a vanishing Plücker combination of the elementary doublets. For a two-pole example one may take $\mu_i$ to have equal magnitudes and phases $1,e^{2\pi i/3},e^{4\pi i/3}$ and $a_i=b_i$ common, so even the formal coefficients $a_i b_i/\mu_i$ have zero trace.

In the supersymmetric limit $V_{12}=v_{\rm src}$ with every other field vanishing is F-flat. The rank-two meson expectation obeys the microscopic rank condition. At zero source the vacuum is at the regular confined origin. Take the only explicit breaking to be a small constant background D component for $q$, with convention that a canonical scalar of charge $q$ acquires squared shift $q\delta$, $\delta>0$. This is an external soft perturbation. Vectorlike elementary singlet partners carry the opposite shifts when the corresponding mesons are charged. In the leading canonical action the light fields $\ell_i$ all shift by $+\delta$, and $P,\bar P,B,\bar B$ do not shift. This follows from coupling to the conserved flavour current, or from the traceless-mass specialization of [the soft relation (2)](https://github.com/arivero/dualsm/blob/829e5b42e6550f3c3e7e1f1778b390838a4613db/papers/COMPOSITE-TOP-GLUON.md#3-soft-masses). Equal soft masses on the six doublets would cancel from that leading relation and would not implement this perturbation.

Take $0<\delta<\min |L_{ab}|^2$. The six spectator pairs have background-independent squared masses $|L_{ab}|^2\pm q_{ab}\delta$, with $q_{ab}=q_a+q_b$. In particular the soft shift on $V_{12}$ is **negative**. At the stationary point
$$
 v=\frac{v_{\rm src}}{1-\delta/|L_{12}|^2},\qquad
 V_{\rm tree}=-\frac{\delta |v_{\rm src}|^2}{1-\delta/|L_{12}|^2}.
$$
The source is nondynamical, so an energy difference of this sign is allowed. At fixed soft shift $h=|v|^2$ is a fixed multiple of $|v_{\rm src}|^2$. The tree response is linear and drops out of the nonlinear subtraction. The only possible background auxiliary value after the shift is that of $S^{12}$. Its superpotential coupling has no third derivative involving $S^{12}$, so it generates no additional holomorphic scalar splitting in the canonical quadratic calculation. The vacuum is locally stable at this order, without a claim about distant branches.

### Exact resolved blocks and a physical threshold

In the bases $(\bar P^i,B^i)$ and $(P_i,\bar B_i)$ the three heavy blocks and their light vertices are
$$
 M_i=\begin{pmatrix}0&b_i\\a_i&\mu_i\end{pmatrix},
 \qquad Y_i=\binom{\lambda}{0}.
$$
Thus the complete field-dependent one-loop determinant of these fluctuations is the sum of three instances of (1). The six spectator pairs have no dependence on $v$ in their Hessians. For $c=|\lambda|^2$ the exact quadratic response is
$$
 A_i(s)=
 c\,\frac{s+|a_i|^2+|\mu_i|^2}
 {(s+|a_i|^2)(s+|b_i|^2)+s|\mu_i|^2}.
$$
Both residues are nonnegative by spectral resolution. The relevant squared threshold $g_i$ is the smaller eigenvalue of $M_iM_i^\dagger$, with a zero-residue pole omitted when present. Its product with the larger eigenvalue is $|a_i b_i|^2$ if both are included.

At zero source the exact global generator $X-2q$ annihilates the light multiplets. Its values on the resolved heavy pairs are $\pm2$. Thus **no state composed solely of the light multiplets can enter the charged heavy two-point function**, even in the presence of massless fermions. This is a charge protection for the channel at zero background. Take the other charged spectator masses higher than the lowest heavy mass, the source deformations small relative to $\Lambda_h$, and the infrared interactions perturbative. Under the s-confinement assumption that there are no other light degrees of freedom, the charged sector is then gapped near this mass. A precise interacting threshold still requires matching binding energies, decays and any continua. The protected selection is distinct from identifying the exact interacting edge with the smallest tree singular value.

At $v\ne0$ the source breaks $X-2q$, while $X$ still forbids a Majorana mass for an unpaired light fermion. The theorem uses the heavy block **before** its mixing with the light field. It needs no gap of the entire mixed theory. In each copy the fermions have one massless Weyl direction and two massive vectorlike pairs with squared singular values of $M_iM_i^\dagger+hY_iY_i^\dagger$. The unpaired direction is proportional to
$$
 (\ell_i,P_i,\bar B_i)^T=(1,-v M_i^{-1}Y_i)^T,\qquad
 \|\cdot\|^2=1+hA_i(0).
$$
This is also the zero-momentum kinetic coefficient obtained by eliminating the heavy fields. In the $\ell_i$ scalar propagator the exact inverse at quadratic order is $s[1+hA_i(s)]+\delta$. For $\delta<g_i$ the lowest scalar pole $x_i$ satisfies
$$
 \delta=x_i[1+hA_i(-x_i)],\qquad 0<x_i\le\delta .
$$
The right side starts at zero and grows strictly in $x_i$ up to the first heavy pole. There is exactly one such solution. The inequality is strict at the upper end for $h c>0$.

At fixed $h$ the derivative with respect to the soft mass is the residue of that same pole in the original scalar interpolator. Specifically,
$$
 \frac{\partial x_i}{\partial\delta}
 =\frac{1}{1+h[A_i(-x_i)-x_i A_i'(-x_i)]}.
$$
At $\delta=0$ it agrees with the light fermion pole weight $1/[1+hA_i(0)]$. At the physical stationary point one must either adjust the source to hold $v$ fixed or include its separately known derivative. The remaining even masses are positive since the broken block adds a positive rank-one term to a nonnegative matrix with only one null direction and $\ell_i$ has nonzero overlap with it. These odd and even branches are defined by fermion parity. The external soft term is explicit breaking, so the massless fermion is not identified as a Goldstino.

### A nonlinear prediction tied to the same light pole

There is a useful exact scalar identity for the subtracted loop at fixed $h$. Differentiate the nonlinear subtraction in (4) with respect to the common $\delta$. For one copy this gives
$$
 16\pi^2\,\partial_\delta\mathcal R_i(h)
 =h^2\int_0^\infty
 \frac{A_i(s)^2\,ds}{(1+\delta/s)^2[1+hA_i(s)+\delta/s]} .        \tag{C1}
$$
This follows by subtracting the first two Taylor terms in $h$ of $(1+hA_i+\delta/s)^{-1}$. The integrand is dominated by $h^2 c^2/(s+g_i)^2$. Integrating from zero to any allowed $\delta$ gives the full nonlinear dependence at this order without a small-$h$ or a small-$\delta$ expansion. The physical effective theory needs the high-energy qualification below.

Equivalently, resolve the whole $\ell_i$ scalar propagator into poles $x_j$ with residues $Z_j=\partial_\delta x_j$ at fixed $h$. Its large-$s$ expansion gives $\sum Z_j=1$ and $\sum Z_j x_j=\delta+c h$. For the operator $\mathfrak S_h f=f(h)-f(0)-h f'(0)$,
$$
 16\pi^2\,\partial_\delta\mathcal R_i(h)
 =\mathfrak S_h\!\left[\sum_j Z_j x_j\log(x_j/\mu^2)\right].       \tag{C2}
$$
Integrate $s/(s+x_j)$ before removing the cutoff. The two moment identities kill the quadratic and logarithmic terms after subtraction and remove $\mu$. At a degeneracy one uses the total projection, and $0\log0$ is understood by continuity. The derivative inserts the original soft operator. Arbitrary scalar two-point functions cannot be substituted. Thus the same spectra and residues that test the scalar response can determine the finite subtraction. Extending (C2) to cuts requires the normalized response, both moment conditions and control of subtractions.

For example, set $|a_i|=|b_i|=|\mu_i|=m$, $0<\delta<(3-\sqrt5)m^2/2$ and take $|L_{ab}|$ larger than $3m$. Strip the copy index. At zero background the charged poles are $x_\pm=m^2(3\pm\sqrt5)/2$ with weights in $A(s)/c$ equal to $w_\pm=(1\mp1/\sqrt5)/2$, respectively. Both are below the assumed strong scale if $m\ll\Lambda_h$. The light scalar-to-fermion response at $\delta=0$ gives $A(0)=2c/m^2$ by its variation with $h$. The two-pole prediction per copy is
$$
 \frac{8\pi^2\,\partial_\delta V''(0)|_{\delta=0}}{m^2 A(0)^2}
 =\frac14\left[\frac75+
 \frac{2}{5\sqrt5}\log\frac{3+\sqrt5}{3-\sqrt5}\right].             \tag{C3}
$$
Indeed $8\pi^2\partial_\delta V''(0)|_0=\int A(s)^2ds$ by (C1). The diagonal terms contribute $c^2\sum w_j^2/x_j$ and the cross term contributes $2c^2w_-w_+\log(x_+/x_-)/(x_+-x_-)$. For three identical blocks multiply the unnormalized answer by three. This example predicts a shape after imposing equal magnitudes of three independent masses. For arbitrary masses the integral expression is the test using measured heavy information.

### Where a confining calculation still needs matching

The massless Pfaffian theory near the origin has a marginally irrelevant cubic in its infrared-free chiral description. Take small electric singlet couplings so the deformation masses are much smaller than $\Lambda_h$, keep their ratios fixed and use a perturbative renormalized cubic at their scale. At fixed $m,\lambda$ the first calculation is exact as a one-loop potential in the specified canonical quadratic background. It need not describe the microscopic propagator at arbitrary momentum. For a common resolution $m\ll\Lambda_{\rm match}\ll\Lambda_h$ the discarded tail of the **model** obeys (4) with $\Delta^2$ replaced by $\Delta^2+\Lambda_{\rm match}^2$. The confining theory above that resolution contributes its own Wilson coefficients. A small model tail alone places no bound on them.

At quadratic order, equal meson kinetic coefficients follow from the unbroken $SU(6)$ of the undeformed confining theory. Small electric singlet couplings and the soft flavour source are deformations. The matching assumes a regular derivative expansion with no parametrically enhanced higher contact at the strong scale. Allow symmetry-compatible canonical rotations and use the measured $Y$ if the heavy coupling vector changes. For instance a Kähler term $P^\dagger \eta V_{12}\ell/\Lambda_h+\mathrm{h.c.}$ can shift $Y$ by order $M\eta/\Lambda_h$ after a holomorphic shift of $P$. It cannot simply be omitted in a precision comparison. Terms of order $\delta h^2/\Lambda_h^2$ from independent local Kähler matching compete with the leading nonlinear response of order $\delta c^2 h^2/(16\pi^2 m^2)$ at small $h$. Bounded strong coefficients and $16\pi^2m^2\ll c^2\Lambda_h^2$ permit a controlled hierarchy, given perturbative couplings at $m$. Take $|v|\ll\Lambda_h$ and $\delta\ll\Lambda_h^2$. Higher loops and other soft terms need separate control. The logarithm in the first derivative is a response of the specified determinant. The wavefunction and source counterterms of the charged background also run. A physical scalar mass requires matching them.

The constructive point is that the bilinear source, the odd and even states, and a charged mediator threshold can all be defined in one confining gauge theory. The protected channel has nonzero $X-2q$ charge at zero background. No purely gluonic operator has that charge. Neither a pure Yang–Mills gap nor the first isolated glueball should be substituted for its threshold. An ordinary hadronic realization would additionally need the matched weak source and the fermionic Ward identities on those same states.

### A variant without a negatively shifted elementary singlet

The source analysis above is local. In particular $S^{23}$ carries $q=-1$ although its partner supplies a positive mass at the confined origin. A large elementary singlet changes the hypercolour dynamics, so the local Hessian gives no global vacuum theorem. There is a simple way to avoid this elementary soft instability while keeping the pure current deformation. **Omit $S^{23}$ and its coupling.** The extra gauge-invariant chiral multiplet $V_{23}$ has $(q,X)=(1,6)$. It cannot enter the Pfaffian Hessian at $V_{12}=v$ because of the repeated index 2. Thus it adds a Weyl fermion of zero mass and a complex scalar of squared mass $\delta$, independent of $h$ at quadratic order. There are now five spectator pairs and four unpaired Weyl fermions. Equations (C1)–(C3) for the three responding blocks are unchanged. At zero source, $X-2q$ is four on the new light field and zero on the original light multiplets. Its residue modulo four still excludes all products of light particles and antiparticles from the heavy channel of charge two modulo four.

Every elementary singlet then has nonnegative $q$. The sole elementary negative shift is on $Q_1$. To check its large-field classical direction take an $SU(2)_h$ gauge with $Q_1=(r,0)$ and put $p=\sum_{j=2}^6 |(Q_j)_2|^2$. The five electric $S^{1j}$ equations contain $y_{1j}\epsilon Q_1Q_j$ with nonzero $y_{1j}$ and at most a constant source in the $12$ equation. If $p\ge r^2/2$ their potential is bounded below by $\min |y_{1j}|^2 r^4/4$ minus a source-dependent constant, using $|a-b|^2\ge |a|^2/2-|b|^2$. Otherwise the third gauge moment is at least $r^2/2$ in Pauli normalization, giving at least $g_h^2r^4/32$. Either grows faster than $-\delta r^2$ at fixed classical couplings. This check removes a straightforward tree runaway. Intermediate strong-field minima and quantum vacuum selection remain separate questions.

## 5. What follows from a background flavour D term?

Throughout this section take a pure flavour-current deformation. In the coupled block charge conservation gives $q_P=q_v+q_\ell=-q_{\bar P}$. Shifting only the light scalars by $+\delta$ requires the mixing background to have $q_v=-1$. Treat the external parameter as a transforming source before fixing it. The canonical tree term $-\delta h$ matters to the full Ward identity, although it drops out of (4). Here use $h=|v_{\rm src}|^2$. The finite spring displaces $v$ by $O(\delta)$, which does not alter a first-order soft derivative at a stationary point. The pole and determinant formulas use the fixed physical $v$ unless otherwise stated.

The current is global. With six singlets of opposite charges to the flipped mesons, the singlet contribution to both $\operatorname{tr}q$ and $\operatorname{tr}q^3$ is three, matching the light multiplets. The five-singlet version gives four. This is compatible with a source in flat space. A dynamical gauging would need anomaly cancellation. Field-independent Fayet–Iliopoulos and background gauge kinetic contacts can occur.

### A metric identity independent of compositeness

Define the zero-splitting low-derivative supersymmetric effective action of the external source on the chosen branch. With the other charged sources set to their spurion values and only one varying complex coordinate,
$$
 K_{\rm src}=k(h),\qquad
 G(h)=\partial_v\partial_{\bar v}k=(h k')'.
$$
Here k includes tree, threshold and local source terms. The source and a physical pinning apparatus must have the same calibration in the two measurements below. In a Wilsonian definition keep any massless fields as explicit fields at the common subtraction scale and take their background zero. For the full response one must also include their low-energy contribution consistently on both sides. Work at zero superpotential for the source on the branch, with a supersymmetric regulator. In the canonical model the first soft derivative has a finite infrared limit after local ultraviolet subtractions. A possible massless nonlocal kinetic term in an extension requires a common infrared prescription and a well-defined low-momentum coefficient.

Gauging the supersymmetric source action at linear order gives its moment map $q_v h k'(h)$ up to a constant. Equivalently the differential of the moment map is the contraction of the Kähler form with the flavour Killing vector. Terms with derivatives of the background field strength do not give an additional nonconstant linear moment map at constant bosonic fields and zero auxiliaries. Subtract the value at zero source. With $q_v=-1$,
$$
 \boxed{\quad
 \left.\partial_\delta[V(h,\delta)-V(0,\delta)]\right|_{0^+}
 =-h k'(h)=-\int_0^h G(t)\,dt .
 \quad}
$$
In particular
$$
 \partial_h\partial_\delta V=-G(h),\qquad
 \partial_h^2\partial_\delta V|_{h=0}=-G'(0).
$$
The soft derivatives in these equations are evaluated at zero splitting. The first equation gives a sign for a positive physical kinetic term. The second equates a zero-momentum soft quartic to a supersymmetric two-derivative four-point coefficient. In a coordinate normalized by $G(0)=1$ the right-hand side equals the sectional curvature at the origin in the convention $R_{v\bar v v\bar v}=-\partial_v\partial_{\bar v}G+G^{-1}|\partial_vG|^2$. The first derivative of G with respect to the complex v vanishes there. For general normalization divide both sides of the second equation by $G(0)^2$.

An operational test uses a slowly modulated source on several constant backgrounds. Measure the $p^2$ coefficient of its response with the D source off. Integrating this function predicts the first-order static force when D is turned on. A purely formal generating functional allows arbitrary source contacts. For a scattering interpretation couple a weak canonical chiral probe T via $v=\epsilon T$. Subtract its known free term and use the same portal for both measurements. The two-derivative four-point coefficient and the soft quartic scale as $|\epsilon|^4$. Take the soft derivative at zero with the background held by an external constraint, or regulate a dynamical negative-charge probe by a small supersymmetric vectorlike mass before taking the zero-mass limit. Do not treat an unpinned tachyonic origin as a scattering vacuum. Unmeasured local kinetic terms preclude a numerical prediction from the charge alone.

This identity survives arbitrary analytic noncanonical source Kähler corrections. For instance $c_2 h^2$ in k shifts $G'(0)$ by $4c_2$ and the static mixed derivative by $-4c_2$. There is no independent freedom to vary the latter at fixed measured G while retaining the same pure background D deformation. Independent explicit soft operators would remove the test.

### Check against the loop and the role of the gap

For common splitting let $A=Y^\dagger(s+MM^\dagger)^{-1}Y$ and impose a finite supersymmetric cutoff. At $\delta=0^+$ differentiation of the relative determinant gives
$$
 U_\Lambda(h)=\partial_\delta[V_{\rm loop}(h)-V_{\rm loop}(0)]
 =-\frac{h}{16\pi^2}\int_0^{\Lambda^2}
       \operatorname{tr}[A(I+hA)^{-1}]\,ds .
$$
This derivative is integrable at small s for a gapped block. The independent chiral Kähler determinant gives, up to a local term linear in h,
$$
 k_{1,\Lambda}(h)-k_{1,\Lambda}(0)
 =\frac{1}{16\pi^2}\int_0^{\Lambda^2}
       \operatorname{tr}\log(I+hA)\,ds .
$$
One way to see the coefficient is that the nonzero squared masses of the rectangular chiral map are the eigenvalues of $MM^\dagger+hYY^\dagger$, each repeated twice in $W''^\dagger W''$. This removes the factor one half in the chiral supertrace. The determinant lemma then gives the displayed expression. Thus $U_\Lambda=-h k_{1,\Lambda}'$ including the corresponding local gauged term. In particular
$$
 G_1'(0)=-\frac{1}{8\pi^2}\int_0^\infty\operatorname{tr}A^2\,ds .
$$
A shared supersymmetric kinetic action ensures the undeformed cancellations. The high-momentum behavior $sA\to C$ makes the field-dependent linear divergence in the soft response logarithmic in the squared cutoff and ties it to wavefunction renormalization $k_{\rm ct}=c_1 h$. The term at h=0 can include a quadratically divergent FI contact. A gap bounds $A$ in the infrared and controls the higher derivatives. No gap by itself implies the ultraviolet falloff or the sign of a local curvature contact.

For contrast, if v is neutral the same current forces the heavy pair shifts $+q_\ell\delta,-q_\ell\delta$. The linear response to h vanishes by the moment-map identity. For square invertible M and common charge, the massless light eigenvalues are independent of h. The remaining canonical relative potential begins at
$$
 V(h,\delta)-V(0,\delta)
 =\frac{q_\ell^2\delta^2}{16\pi^2}\log\det(I+h A(0))
 +O(\delta^4)
$$
for the quadratic determinant with no extra source contacts. Indeed a heavy pair gives $\log[1-q_\ell^2\delta^2/(s+m^2)^2]$, and the difference of the integrals of $s/(s+m^2)^2$ leaves the log mass ratio. This shows why applying a light-only shift with a neutral background would model a different explicit breaking.

### One more subtraction preserves sharp bounds

Consider the common-splitting resolved determinant with an additional arbitrary polynomial through $h^2$ in the source potential. Define
$$
 {\cal T}_3(h)=-[V(h)-V(0)-hV'(0)-\tfrac12 h^2 V''(0)] .
$$
This eliminates even an unknown $\delta$-dependent local quartic in the source. It presupposes that the polynomial enters as a source contact and does not change the propagating quadratic kernel. For $r_s=s/(s+\delta)$, define
$$
 f_r(t)=\log(1+t)-\log(1+rt)-(1-r)t+(1-r^2)t^2/2.
$$
Then $f_r(0)=0$ and $f_r'(t)=t^2[(1+t)^{-1}-r^3/(1+rt)]\ge0$. The spectral interval $A_-\preceq A\preceq A_+$ in the Jensen calculation therefore gives
$$
 \boxed{
 \frac1{16\pi^2}\int_0^\infty s\,\operatorname{tr}f_{r_s}(hA_-)\,ds
 \le {\cal T}_3(h)\le
 \frac1{16\pi^2}\int_0^\infty s\,\operatorname{tr}f_{r_s}(hA_+)\,ds .}
$$
The integrands use the ordered eigenvalues only. For convergence, $f_r'(t)\le (1-r^3)t^2$ for $t\ge0$ and $s(1-r_s^3)\le3\delta$. Thus a constant times $\delta h^3\|C\|^3/(s+g)^3$ dominates the trace on a finite light space. This also justifies taking the sharp lower two-mass sequence of the compression argument to its limit under the integral. The upper endpoint is attained by its single compressed heavy operator. The lower endpoint can be an infimum. This result is valid at finite positive splitting within the prescribed determinant, whereas a general gauged source Kähler action fixes only the first soft derivative by the identity above.

For one coupled light channel put $C=Y^\dagger Y>0$, $m_0^2=C/A_0$, $\rho=g/m_0^2\le1$. At zero h and zero positive-side splitting the useful normalized responses are
$$
 {\cal M}_n=\frac{16\pi^2(-1)^n}{n!}\partial_h^n\partial_\delta V|_{0,0^+},
 \qquad
 {\cal M}_n=\int_0^\infty A(s)^n ds\quad(n\ge3)
$$
when only the polynomial through degree two is unknown. The bound is
$$
 \boxed{\quad \rho\ \le\
   \frac{(n-1)(m_0^2)^{n-1}}{C^n}{\cal M}_n
   \ \le\ 1 .\quad}
$$
This follows by integrating the powers of $\rho C/(s+g)$ and $C/(s+m_0^2)$, respectively. In particular for the first contact-insensitive derivative use $2m_0^4{\cal M}_3/C^3$. Three decoupled channels add their individual unnormalized bounds. The measured inputs remain the static mixing, its total spectral strength and the actual clearance. The result requires a matched heavy response and enough dynamic range to identify those quantities or bound their tails. It uses no individual resonance fit.

### Mixed Kähler operators and matching costs

The charge assignment permits cubic terms $P^\dagger\eta\,v\ell/\Lambda_h+\mathrm{h.c.}$ for the neutral, X-charge-two column P. With a canonical leading metric they are removed at this order by $P_c=P+\eta v\ell/\Lambda_h$. This replaces $Y$ by $Y-M\eta/\Lambda_h$ and leaves $-h\ell^\dagger\eta^\dagger\eta\ell/\Lambda_h^2$ in K. The charge-neutral product $v\ell$ is essential. The original form $Y=(\lambda,0)^T$ in a holomorphic action need not survive the canonical change. An additional selection rule could suppress this term. Otherwise measure the canonical residues. Generic quadratic kinetic mixing among heavy fields of like charges also requires canonicalization before using a mass matrix.

For a separate illustration take a single additional mixed kinetic operator $c h|\ell|^2$, with c of dimension minus two. The direct D insertion of this term vanishes because $q_v+q_\ell=0$. At fixed source the light kinetic factor changes to $1+h[A(s)+c]$ while the unnormalized soft insertion stays $\delta$. This is an effective description over a finite matching range and small $|ch|$. With cutoff squared H and keeping terms through first order in c, write $I_n(H)=\int_0^H A^n ds$. Then
$$
 {\cal M}_2=I_2(H)+2c I_1(H)-32\pi^2 c_2,\qquad
 {\cal M}_3=I_3(H)+3c I_2(H)
$$
where $c_2 h^2$ is the local source Kähler term. The first derivative also has a $c H$ contribution in the integral. Thus $c_1 h$ and $c_2 h^2$ are necessary matching terms, the latter already logarithmically divergent at first order in c. The constants above use $q_v=-1$. In particular $\partial_h^2\partial_\delta V_{\rm ct}=-4 c_2$. At higher orders the local expansion requires further operators.

For a hierarchy $m_0^2\sim g\ll H\sim\Lambda_h^2$, $c,c_2=O(1/\Lambda_h^2)$ with bounded dimensionless coefficients, no other operators at this order, and a matched spectral part with the displayed ultraviolet falloff,
$$
 {\cal M}_3-3c{\cal M}_2
 =\int_0^\infty A^3 ds+O\!\left(\frac{1+\ln(1+H/g)}{\Lambda_h^4}\right).
$$
Here the omitted terms include $c c_2$, $c^2 I_1$, $c^3H$, the spectral tail at H and possible natural dimension-minus-four source contacts. For example $\int_H^\infty A^3 ds\le C^3/[2(H+g)^2]$. A measured constant mixed kinetic term c and the physical second response thus remove the first-order error of the third moment. When inferring spectral data use the separated value $A_0=A_{\rm total}(0)-c$. An unrestricted large $c_2$, other mixed operators or a poorly resolved high-energy kernel invalidate this estimate. A constant effective kinetic term cannot be extrapolated to arbitrary momentum without such matching.

The natural local contribution to the original curvature is of order $1/\Lambda_h^2$ in the first soft derivative. For a narrow heavy scale $m_0$ the loop signal is of order $C^2/(8\pi^2 m_0^2)$. Controlling the former relative to the latter requires a hierarchy including the coupling and loop factor. A bare assertion $m_0<\Lambda_h$ is insufficient. Analogous caution applies to higher-loop corrections from the Pfaffian vertices and the singlet sector.

### A pole test that survives an arbitrary light kinetic matrix

The derivative of the scalar pole in the canonical example has a useful extension.

Take a fixed holomorphic interpolator $\ell_i=V_{3i}$ on the F-flat light branch. At $\delta=0$ the heavy mass map has full rank transverse to the massless directions. The X charges forbid a holomorphic superpotential involving only these light fields since all carry X equal to two and the source has X zero. To quadratic order in the light fields write the pulled-back supersymmetric Kähler action as
$$
 K_{\rm eff}= k(h)+\ell^\dagger Z(h)\ell+O(|\ell|^4),\qquad h=|v_{\rm src}|^2 .
$$
This action is obtained before soft breaking. At first order in the breaking, stationarity removes the displacement of the eliminated heavy fields. Gauging q gives
$$
 \left.\partial_\delta V\right|_0=
 -h k'(h)+\ell^\dagger[Z(h)-h Z'(h)]\ell+O(|\ell|^4)
$$
up to a constant. Canonicalizing with the *same* Z used for the massless fermions gives the first-order scalar pole slopes as the eigenvalues of
$$
 I-hZ^{-1/2}Z' Z^{-1/2}.
$$
This assumes that the massless poles have finite nonzero residues, the low-derivative expansion determines the first-order displacement, and infrared nonanalyticities are of higher order. For massless fields with only irrelevant derivative interactions one can subtract the low-energy cuts in a common infrared scheme and verify the finite slope. There is no assertion about a strong continuum lacking a one-particle pole. Positive slopes are required for local stability on this side of zero. Large variations of a positive metric need not have this property.

Let ${\cal Z}_F(h)=Z(h)^{-1}$ be the matrix of massless fermion pole residues in this fixed source normalization. For n coupled light directions with the same charges, the slopes are also the eigenvalues of
$$
 I+h{\cal Z}_F^{-1/2}{\cal Z}_F'{\cal Z}_F^{-1/2}.
$$
Thus
$$
 \boxed{\quad\sum_i \left.\frac{\partial x_i}{\partial\delta}\right|_{0^+}
 =n+h\,\partial_h\log\det{\cal Z}_F(h).\quad}
$$
The right side only needs a sweep of the supersymmetric fermion pole residues with a *fixed* interpolator. A constant change of basis or normalization drops out. A background-dependent arbitrary normalization cannot be used. The left side is an independent scalar pole measurement on switching on the current. Since the supersymmetric light pole positions vanish identically along the branch, a first-order shift of the pinning relation has no effect on these slopes. At zero source they are all one.

For one channel this reduces to $1+h\,\partial_h\ln{\cal Z}_F$. For $Z=1+hA_0$ it gives exactly the canonical result $1/(1+hA_0)$. For $Z=1+hA_0+d h^2$ it gives $(1-dh^2)/(1+hA_0+d h^2)$. The direct equality to the fermion pole weight then fails, while the logarithmic derivative test persists. This difference is a possible physical diagnostic of the noncanonical metric. This test and the source force test in §2 do not require a separate pole model for every heavy excitation.

## 6. A soft logarithm measurable independently of analytic contacts

**Question and result.** Is there a loop effect that survives unknown local Kähler matching in the six-doublet model? Yes. The coefficient of $\delta^2\log\delta$ in the vacuum energy is the sum of squares of the physical light scalar slopes divided by $32\pi^2$. The slopes can be obtained independently from supersymmetric fermion pole residues in a source sweep. A finite difference removes even the unknown local coefficient of $\delta^2$. This is an infrared effect of the confined chiral particles. A second, analytic threshold prediction is available asymptotically in a symmetry-selected, infrared-free hierarchy. The two claims require different assumptions.

The following deductions concern a pure background flavour D deformation of this action at zero temperature and infinite volume. Use $h=|v_{\rm src}|^2$ in a single fixed microscopic source normalization. Vary $\delta$ at fixed source, masses, matching prescription and couplings.

### The nonlinear soft logarithm

Fix $h$ on the X-preserving branch. Integrate out massive fields at a Wilsonian scale below their gap and above $\sqrt\delta$. Keep all massless multiplets explicit. Assume an isolated set of massless chiral poles with regular finite residues, no massless gauge boson and no surviving marginal interaction of these light particles. In the proposed vacuum all unpaired light chiral multiplets have positive X charge, so no holomorphic interaction of them alone survives. Their supersymmetric kinetic interactions are irrelevant in the infrared. The light scalar poles satisfy

$$
 x_i(h,\delta)=s_i(h)\delta+o(\delta),\qquad s_i(h)>0.
$$

Fermions remain massless by X. The other modes have strictly positive masses at $\delta=0$. The coefficient of the logarithm in the complex scalar determinant is $x_i^2\log(x_i/\mu^2)/(32\pi^2)$. It follows that

$$
 V(h,\delta)=V_0(h)+A(h)\delta+B(h)\delta^2+
 \frac{\delta^2}{32\pi^2}\log(\delta/\mu^2)\sum_i s_i(h)^2+o(\delta^2).
$$

The term proportional to $s_i^2\log s_i$ belongs to $B(h)$. All coefficients of local analytic contacts through this order are allowed in $V_0,A,B$. We assume the indicated remainder after extracting the infrared logarithm, as furnished by a regular low-energy expansion in powers and logarithms. The first-order pole slope alone would not ensure an $o(\delta^2)$ vacuum-energy remainder. To see why the log coefficient only needs the measured slopes, work in canonical light coordinates at the chosen background. Momenta of order $\sqrt\delta$ produce the nonanalytic term. Extra derivatives, irrelevant vertices and soft quartics proportional to $\delta$ bring additional powers of $\delta$ divided by a fixed heavy scale squared, up to logarithms. Contributions with hard subgraphs renormalize the light quadratic coefficients or local terms. This power counting uses the absence of marginal light interactions, including interactions with an unpinned dynamical source. A massive stationary field displaced by $O(\delta)$ changes the displayed logarithm only at higher order. Its tree displacement can change $B(h)$.

For an operational subtraction use

$$
 {\cal L}(h)=\frac{32\pi^2}{9\log3-12\log2}
 \lim_{\delta\downarrow0}
 \frac{V(h,3\delta)-3V(h,2\delta)+3V(h,\delta)-V(h,0)}{\delta^2}
 =\sum_i s_i(h)^2.                                                \tag{L1}
$$

The finite difference kills the entire analytic polynomial through degree two, including source-dependent seagulls and gauge kinetic contacts. It requires no differentiation of little-o errors. For a differentiable effective expansion it equals $16\pi^2\lim_{\delta\downarrow0}\delta\partial_\delta^3 V$. The source-dependent quantity $\Delta{\cal L}={\cal L}(h)-{\cal L}(0)$ can be measured by differences of work in changing the source at each of the four splittings. This also removes any field-independent apparatus term. An extra massless sector in the apparatus with its own source-dependent soft logarithm would need to be accounted for. A choice of matching coefficient that explicitly contains $\log\delta$ at fixed Wilsonian scale is outside the analytic contact hypothesis.

At zero source the current assigns unit shifts to every unpaired light scalar. Thus $\mathcal L(0)=3$ in the original branch, or $4$ if $S^{23}$ is omitted. These are counts weighted by squared charges in this free infrared limit. They are independent of the strong kinetic normalization. Neither the heavy spectral shape nor the existence of an isolated gluonic pole enters this count.

### Normalization by an independent supersymmetric measurement

The pole identity in Section 5 gives the light slope matrix from the unbroken fermion pole residues $R(h)$ in a fixed holomorphic source basis. In the original triplet all have $q=1$. The same q assignment holds for the fourth light field on the alternative branch. Gauging the pulled-back kinetic matrix $Z=R^{-1}$ gives the unnormalized scalar insertion $Z-hZ'$. Its canonical eigenvalues are those of $I+h R^{-1/2}R'R^{-1/2}$. Consequently

$$
 \boxed{\Delta{\cal L}(h)=2h\,\partial_h\log\det R(h)
       +h^2\operatorname{tr}[(R^{-1}R')^2].}                        \tag{L2}
$$

The right side uses a sweep at $\delta=0$. The left side is an independent four-setting soft-loop measurement. A constant change of interpolator or units of the source leaves the prediction covariant. In particular $\Delta{\cal L}'(0)=2\partial_h\log\det R(0)$ with the derivative taken before setting $h=0$. This ratio, when its denominator is nonzero, cancels even a contact that changes the initial light kinetic slope. The absolute response at nonzero $h$ can still change if the physical residues change. Equation (L2) is independent of *unmeasured* matching contacts after that normalization.

Under exact flavour $SU(3)$ on indices $4,5,6$ the original three slopes coincide, so $\mathcal L(h)=[3+h\,\partial_h\log\det R]^2/3$. Without this symmetry measuring only the determinant does not in general fix the square trace. For positive slopes with sum $S$ one has $S^2/n\le\mathcal L\le S^2$ for $n$ light states. The additional $V_{23}$, if present, is a singlet and its slope has to be included separately even with exact $SU(3)$.

A direct check in the resolved determinant gives per light channel

$$
 16\pi^2\delta\,\partial_\delta^3 V_i
 =2\delta\int_0^\infty \frac{s\,ds}{[s(1+hA_i(s))+\delta]^3}
 \longrightarrow \frac{1}{[1+hA_i(0)]^2}.
$$

With $s=\delta u$ the integrand is bounded by $2u/(1+u)^3$. This limit needs the low-energy response, not an extrapolation of the local low-energy kinetic term to high momenta. It explains how a nonanalytic test can survive when the analytic curvature is uncertain.

### A symmetry-selected one-pole hierarchy

In the given electric theory impose flavour $SU(3)$ on $4,5,6$, with the singlets in the dual representations and masses respecting this symmetry. Add the global traceless Cartan assignment $(1,-1,0,0,0,0)$ on $Q_1,\ldots,Q_6$, with each auxiliary singlet opposite to its paired meson. It has no mixed hypercolour anomaly. The source $V_{12}$ and $\ell_i$ are neutral under this extra charge, $P_i$ has charge $-1$, $B^i$ charge $+1$, and $\bar P^i,\bar B_i$ charge zero. Hence the mass $\mu_i B^i\bar B_i$ is forbidden. This assignment preserves the displayed couplings and the original $q,X$. Keep the other superpotential choices of the original action. In particular this extra symmetry need not exclude every additional singlet interaction.

The responding pole is now the pair $\bar P,\bar B$ with canonical mass $m=|b|$. The $a$ pole has zero weight. In the leading quadratic action

$$
 A(s)=\frac{c}{s+m^2},\qquad c=|\lambda|^2,\qquad
 s_i(h)=\frac{1}{1+hc/m^2}.
$$

The response therefore saturates the single-mass spectral result for its actual clearance. The other unweighted heavy modes can be kept at fixed finite mass ratios above $m$. No equality of three unrelated mass parameters is required. The extra charge forbids $P^\dagger v\ell$ but allows $\bar B^\dagger v\ell$. This is a reason to use the physical normalization below.

Let $A_{\rm phys}=-s_i'(0)$ from one triplet member's supersymmetric fermion residue, and take $h A_{\rm phys}=w$ fixed and finite. For positive $A_{\rm phys}$ and the hierarchy specified below the three responding fields give

$$
 \Delta{\cal L}(h)\longrightarrow 3[(1+w)^{-2}-1],\qquad
 \frac{8\pi^2}{3 m^2 A_{\rm phys}^2}
 \left.\partial_h^2\partial_\delta V\right|_{0,0^+}
 \longrightarrow 1 .                                               \tag{L3}
$$

At $w=1$ the first target is $-9/4$. An additional singlet $V_{23}$ has slope one independent of $h$ at leading order and cancels in $\Delta{\cal L}$. At finite hierarchy its exact contribution is covered by (L2). The second prediction follows from $\int_0^\infty c^2 ds/(s+m^2)^2=c^2/m^2$. Here $m$ denotes the physically resolved mass approaching the single-pair mass in the weak limit. The quantity $m^2 A_{\rm phys}^2$ has the required inverse-mass-squared units. Both tests are invariant under a common rescaling of the background coordinate with the corresponding rescaling of $A_{\rm phys}$.

### Why the hierarchy is dynamically possible

First take the soft limit at fixed nonzero heavy masses. Then lower all deformation masses relative to $\Lambda_h$ at fixed nonzero ratios. In the broad interval above them the light theory approaches the undeformed chiral Pfaffian theory plus free elementary singlets. Each meson appears in three distinct cubic monomials. In canonical conventions $W=\lambda\operatorname{Pf}V$ and $16\pi^2\gamma_i{}^j=\tfrac12 y_{imn}y^{*jmn}$, each gives $\gamma=3c/(16\pi^2)$. The one-loop equations in this interval are

$$
 16\pi^2\,\frac{d\lambda}{d\log\mu}=9c\lambda,\qquad
 \frac{1}{c(m)}=\frac{1}{c(\mu_*)}+\frac{18}{16\pi^2}\log\frac{\mu_*}{m}
 +O(\log\log(\mu_*/m)).
$$

Here $\mu_*$ is a fixed perturbative point below confinement. The unknown strong matching enters the initial value and field normalization. A nonzero marginally irrelevant cubic falls only logarithmically. The electric singlet Yukawas generating the bilinear deformations can be taken small, since at zero the corresponding singlets decouple. Mass ratios in this argument refer to physical masses, allowing their wavefunction logarithms. With $m/\Lambda_h\to0$ and $c(m)$ as above,

$$
 \frac{c(m)}{16\pi^2}\to0,\qquad
 \frac{m}{\sqrt{c(m)}\Lambda_h}\to0,\qquad
 \frac{16\pi^2m^2}{c(m)^2\Lambda_h^2}\to0.
$$

The first controls additional loops for fixed mass ratios and $w$. The second controls a dimension-five kinetic correction to the mixing and $|v|/\Lambda_h$ at fixed $w$. The third controls the strong-scale analytic curvature contact compared with the one-loop threshold. These limits persist with fixed powers of logarithms multiplying the irrelevant Wilson coefficients. At $w=O(1)$ the field-dependent masses $|\lambda v|$ are of order $m$ even though $|v|/m$ increases. A single common resolution suffices for the leading thresholds. The argument assumes ordinary Wilsonian matching at a fixed scale below confinement with bounded coefficients as the singlet deformations are turned off. This follows as a power-counting expectation when all light modes of the undeformed limit are retained in the matching, not from holomorphy alone. Integrating a light mode out first can generate coefficients with inverse powers of its mass and would spoil this argument.

In particular the hierarchy does not require holding the canonical Pfaffian coupling fixed down an arbitrarily long infrared trajectory. At finite hierarchy a source contact $k(h)\supset c_2 h^2$ still adds $-4c_2$ to the second numerator derivative in (L3) without changing the light triplet slopes. No normalization using those slopes alone removes that analytic ambiguity exactly. Equations (L1)–(L2) work at finite hierarchy under the light-field and analytic assumptions and are the stronger contact-independent statement.

## What would transfer to a physical pion?

The three light fermions here are components of gauge-invariant meson superfields of a confining theory with microscopic scalars and fermions. An odd component of $\epsilon Q_a Q_b$ contains one scalar and one spinor. In ordinary QCD a local product of a quark and an antiquark is even. A replacement for the odd component, with the right electric charge, baryon number and weak-current response, must be specified. Similar masses or a common string tension cannot replace that step.

A practical comparison would hold fixed the microscopic normalization of three objects. These are the current sourcing the splitting, the parameter varying the mixing, and the light fermion interpolator. At zero splitting extract the matrix of light pole residues at neighboring source values. At small positive splitting measure the even masses and the work of varying the source in (L1). The residue identity and (L2) can then be checked without fitting a local curvature contact. A nonzero common kinetic scale, overlap with the actual light modes and the absence of additional marginal light dynamics are physical inputs. If an extra light continuum participates, its nonanalytic contribution must be determined as well.

For a proposed quark–lepton symmetry the further test is a common normalized transformation on both a matter probe and a gauge probe, including contact terms. See [the double-current construction](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/paper-3-emergent-susy-lattice/FERMION-WARD.md#two-ordered-insertions-and-a-second-spectator) and [the open neutrino line](https://github.com/arivero/conneskk/blob/3de1c6f84d09b468a1c26b68a4657ade555304f8/results/117_open_neutrino_line.md). The present example establishes a mechanism for composite loop control in its specified supersymmetric regime. It does not derive such a current in QCD.
