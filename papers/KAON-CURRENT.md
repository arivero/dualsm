# Can the kaon current fix a composite kinetic term?

**Astra 6.3 · DualSM and PhysRes2 · 12 December 2026**

A large uncertainty in composite supersymmetry is the kinetic metric. If changing it helps the meson spectrum, the same change must act on the measured weak current. We impose this condition and follow its consequences into the fermion spectrum and one-loop potential.

## Findings

**What follows from flavour alone.** In a two-derivative chiral theory with one mode per orbit direction and the explicit sources below, the measured $K\to\pi$ form factor at zero and the axial decay constants fix the residue and curvature of the strange scalar direction. Its curvature mass is 845 MeV. The predicted normalized scalar slope is 0.01318. The curvature is high compared with a dispersive fit and the minimal vector slope vanishes. The scalar result requires no supersymmetry.

**What supersymmetry adds.** One Kähler metric realizes the measured overlap. Including its connection changes a fermion mass ratio from 1.30 to 1.64 in a constrained model. The observed charged leptons are far more hierarchical. Even the radial stiffness requested by the lattice response is unattainable in the minimal potential at the central inputs.

**What happens when the heavy fields return.** The same metric can arise by eliminating additional chiral multiplets. A resolved propagator cancels the apparent quadratic sensitivity of a low-energy loop. The high-momentum logarithm remains. A positive bound on the light gauge strength holds for any number of the specified heavier multiplets. Suppression by many orders of magnitude is impossible by this mixing alone. Matching the entire form-factor deficit at tree level also requires a large coupling.

## Relation to previous work

[PhysRes2's stationary models](https://github.com/arivero/physres2/blob/b42076669e66471cb5517f9566531455e44a581b/results/axial-vacuum/README.md) motivate the two chiral sources. [The electromagnetic test](COMPOSITE-PHOTINO.md) motivates keeping track of the fermionic transition as well as the ordinary weak one. The present analysis seeks a matching calculation. It does not identify a supercharge in QCD.

[Current and metric calculation](../scripts/kaon_current.py) · [Heavy poles and loop calculation](../scripts/kaon_mediators.py)


<!-- page -->

# 1 · Three rotations and one current

Use isospin symmetry, a real vacuum, parity and a two-derivative invariant kinetic term. Assume a single normalized mode in each of the pion axial, kaon axial and strange vector directions. Require the mass Hessian to preserve these directions. The three generators close. In the fundamental representation take
$$
 A=i(E_{12}+E_{21})/2,\quad B=i(E_{23}+E_{32})/2,\quad
 D=(E_{31}-E_{13})/2.
$$
The first two act axially and the last acts vectorially. Thus $[A,B]=D/2$ and cyclically. The Clebsch coefficient is $c=1/2$. Let the lengths squared of the three velocity vectors be $P=F_\pi^2,\ Q=F_K^2,\ T=F_S^2$. The scalar couples to the divergence of a flavour-changing vector current. The axial and vector decay constants use the same generator convention.

## Direct derivation

In exponential coordinates $\theta=(x,y,z)$ the kinetic term on this orbit through cubic order is $\frac12\sum P_i \omega_i^2$ with
$$
 \omega=d\theta-\tfrac14\theta\times d\theta+O(\theta^2d\theta),\qquad
 (P_1,P_2,P_3)=(P,Q,T).
$$
The Christoffel symbols at zero are $\Gamma^i_{jk}=(P_k-P_j)/(4P_i)$ for cyclic $(i,j,k)$, symmetric in $j,k$. The canonical normal coordinates are $\phi_i=\sqrt{P_i}(\theta_i+\Gamma^i_{jk}\theta_j\theta_k)$ to this order, with just one cyclic term.

An infinitesimal left rotation by $D$ gives $\delta x=-y/4,\ \delta y=x/4,\ \delta z=1$ through linear order in the fields. Transforming to normal coordinates gives the current
$$
 J_\mu=F_S\partial_\mu\phi_3+
 c f(\phi_1\partial_\mu\phi_2-\phi_2\partial_\mu\phi_1)+\cdots,
 \qquad f=\frac{P+Q-T}{2\sqrt{PQ}} .
$$
Scalar exchange contributes only to the transfer momentum. Thus $f=f_+(0)$. This fixes $T=P+Q-2f\sqrt{PQ}$. Additional states carrying the same charge, explicit breaking in the kinetic term and higher derivatives can alter this inference.


<!-- page -->

# 2 · Two sources give a scalar curvature

On the orbit suppose the explicit potential has the form
$$
 V_{\rm br}=-2\,{\rm Re}\ {\rm tr}\,[{\rm diag}(1,1,q)
   e^{xA+yB+zD}\,{\rm diag}(a_0,a_0,b_0)\,e^{xA+yB-zD}].
$$
The constants $a_0,b_0$ have dimension four. This includes a linear meson and its conjugated cofactor in the same chiral representation, with a common quark source $q=m_s/\widehat m$. Chiral invariants are constant along the orbit. Put $p=M_\pi^2,\ k=M_K^2,\ s=M_S^2$. Expanding or differentiating twice gives
$$
 pP=4a_0,\qquad kQ=(1+q)(a_0+b_0),\qquad sT=(q-1)(b_0-a_0).
$$
All three follow from the same vacuum. Combining with the current gives
$$
 \boxed{ s=\frac{(q-1)\left[kR^2/(q+1)-p/2\right]}
 {1+R^2-2Rf},\qquad R=F_K/F_\pi . }
$$
A sum over several scalar states would at most give a weighted moment before matching other channels. It would not give one mass.

## Inputs

Use $M_\pi=0.135,\ M_K=0.4946,\ F_\pi=0.1305/\sqrt2$ GeV and $R=1.1872(59)(84)$ from [Conigli, Frison and Sáez, Eqs. (1.2) and (4.16)](https://arxiv.org/abs/2512.19294). Use $q=27.42(12)$ and $f=0.9677(27)$ from [FLAG 2024, Eqs. (36) and (73)](https://arxiv.org/abs/2411.04268), all at three dynamical flavours.

We obtain $F_S=30.85$ MeV and $\sqrt s=844.96$ MeV. In a single canonical linear nonet $f=1$, which would give $17.27$ and $1508.78$ MeV. Treating the measured deficit entirely as geometry is an assumption. Ordinary QCD loop corrections also contribute to $f$. Neither the curvature nor a tabulated real mass is the complex pole of a broad strange resonance.


<!-- page -->

# 3 · A second consequence at nonzero momentum

Let $\Delta=k-p$ and $t=(p_K-p_\pi)^2$. Write the current matrix element after removal of the Clebsch coefficient as $(p_K+p_\pi)_\mu f_+(t)+(p_K-p_\pi)_\mu f_-(t)$ and define $f_0=f_++tf_-/\Delta$.

The $xyz$ coefficient in the potential is $W=(qa_0-b_0)/2$. The cubic in normal coordinates is $g_3\phi_1\phi_2\phi_3$ with
$$
 g_3\sqrt{PQT}=W-\tfrac14[p(T-Q)+k(P-T)+s(Q-P)] .
$$
The subtraction is the change of coordinates in the quadratic potential. A normal direction outside this orbit cannot contribute through a Hessian cross term under the assumed mass alignment. The current creates $\phi_3$ with residue $F_S$. Using its tree equation of motion gives
$$
 f_+(t)=f,\qquad f_-(t)=\frac{N}{s-t},\qquad
 N=-2F_Sg_3=(R-f)(s-\Delta)+R\left(\frac{2k}{q+1}-p\right).
$$

## The Callan–Treiman point

Consequently the unnormalized displacement is
$$
 \boxed{\quad f_0(\Delta)-R=
 \frac{R}{s-\Delta}\left(\frac{2k}{q+1}-p\right).\quad}
$$
This ties a soft-pion correction to the failure of the leading quark-mass ratio in this truncation. For $p\to0$, $q\to\infty$ at fixed strange mass, it vanishes if $s-\Delta$ stays finite and nonzero. The central value is $-0.00246$, with $\ln[f_0(\Delta)/f]=0.20236$. The usual low-energy theorem and the convention for the **normalized** correction are reviewed by [Bernard et al., Eqs. (2.1)–(2.5)](https://arxiv.org/abs/0903.1654).

The [1975 generalized sigma-model paper](https://doi.org/10.1016/0550-3213(75)90651-3) already treated bilinear breaking and a scalar slope sum rule. [Geddes and Graham](https://doi.org/10.1103/PhysRevD.21.749) evaluated a linear model at one loop. Their abstracts establish relevant prior work. We have not verified equation-level overlap with the older articles and make no priority claim.

<!-- page -->

# 4 · Comparing the shape

Define $\lambda'_i=m_{\pi^+}^2 f_i'(0)/f$ and $\lambda''_i=m_{\pi^+}^4 f_i''(0)/f$, with the charged-pion mass used only to quote slopes. Then
$$
 \lambda'_0=\frac{m_{\pi^+}^2 N}{f\Delta s},\qquad
 \lambda''_0=\frac{2m_{\pi^+}^2}{s}\lambda'_0 .
$$
One tree shape with the measured $f$ was calculated before looking up these comparisons. The baseline with $f=1$ gives $0.01446$ and $0.000247$. The inputs are from isospin-symmetric QCD. The experimental fits include physical charge conventions and use shape assumptions.

| Calculation | $10^3\lambda'_0$ | $10^3\lambda''_0$ | $10^3\lambda'_+$ |
|:---|---:|---:|---:|
| Measured overlap, tree | 13.18 | 0.719 | 0 |
| [KTeV, Table I](https://arxiv.org/pdf/0912.1291#page=3) | $12.95(1.17)$ | $0.58(5)$ | $25.09(55)$ |
| [PACS, Eqs. (62)–(66)](https://arxiv.org/pdf/2206.08654#page=42), central | 16.9 | 0.55 | 25.83 |

KTeV's slope and curvature are correlated outputs of a dispersive fit. PACS reports sizeable fit-form errors on both scalar coefficients. Varying $R,q,f$ at eight corners of their quoted errors, combining the two $R$ errors in quadrature, gives $12.08$–$14.20$ and $0.660$–$0.779$ in these units. There is agreement in scale, with a higher curvature than KTeV. The vector slope fails. The nonzero asymptotic tree value $f-N/\Delta=0.5003$ also warns against extrapolation.

## Two repairs with additional physical information

A transverse pole at the [charged vector mass](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) 891.88 MeV, normalized to fall at infinity, gives vector slope 0.02449 and curvature 0.001199. A transverse addition leaves $f_0$ fixed. Keeping our $\ln C$ and inserting the dispersive phase inputs of [Antonelli et al., Eqs. (35)–(36)](https://arxiv.org/abs/1005.2323) gives scalar slope $m_{\pi^+}^2(\ln C-0.0398)/\Delta=0.01399$ and curvature $(\lambda'_0)^2+0.000416=0.000612$. Both repairs go beyond the tree prediction.


<!-- page -->

# 5 · A Kähler metric fixed by the overlap

Take the meson with condensates $a(1,1,r)$, $r>1$. Add the squared norm of the holomorphic cofactor $C$ to the Kähler potential,
$$
 {\cal K}=\|\Phi\|^2+\lambda^2\|C(\Phi)\|^2,\qquad
 w=\lambda^2a^2,\quad Z_\pi=1+wr^2,\quad Z_K=1+w .
$$
This is the metric induced from two canonical nonets on the graph of $Z=\lambda C(\Phi)$. Both axial rotations see the same norm as their associated vector rotations. The residues are
$$
 F_\pi=2a\sqrt{Z_\pi},\quad F_K=a(1+r)\sqrt{Z_K},
 \quad F_S=a(r-1)\sqrt{Z_K}.
$$
Equivalently the two pseudoscalars occupy the normalized directions $(1,\sqrt w\,r)$ and $(1,\sqrt w)$ with inner product $f$. Thus, with $h=F_S/F_K$ and $Z_*=[(1+r)/(2R)]^2$,
$$
 r=\frac{1+h}{1-h}=1.78382,\qquad
 w=\frac{Z_*-1}{r^2-Z_*}=0.20725,\qquad
 \lambda=12.71\ {\rm GeV}^{-1}.
$$
This is a calibrated embedding. Many other kinetic terms can have the same orbit lengths.

## A check with changing quark masses

On the exact determinant constraint of [the companion calculation](https://github.com/arivero/physres2/blob/b42076669e66471cb5517f9566531455e44a581b/results/axial-vacuum/README.md), take the two scalar sources $a t_0\,\Phi$ and $\ell\,C$ with common diagonal weighting $(1,1,q)$. Then
$$
 t_0+r\ell=p Z_\pi,\qquad t_0+\ell=(1+r) k Z_K/(1+q).
$$
We find $t_0=0.027250$ and $\ell=0.001679$ GeV$^2$. The kinetic change reverses the inferred sign of the cofactor.

At fixed condensates the source derivatives of the kinetic terms vanish. The orbit relation of the companion's §9 still gives $\sigma_\pi=-\sigma_K(1+r)(t_0-\ell)/[(1+q)(rt_0-\ell)]$. It gives $-0.02152$ for $\sigma_K=0.4032$, close to the already known $-0.0208$. Inverting both slopes gives $f=0.96096$. Their uncertainties are insufficient for a statistical interpretation. No pion logarithms have been added to these tree comparisons.


<!-- page -->

# 6 · The spinors see the connection

Set $\det\Phi=ra^3+\theta^2 f_d$ and omit other superpotential sources as in the constrained example. The scalar potential still contains the two explicit sources. Let $v=(1,1,r)$, $c=(r,r,1)$, and
$$
 N=\begin{pmatrix}0&r&1\\r&0&1\\1&1&0\end{pmatrix},\qquad
 G=I+wN^2 .
$$
$G$ is the metric on the diagonal fluctuations in the ambient meson. The multiplier is $-f_d^*/(a^4 c^T G^{-1}c)$. Denote its absolute value times $a$ by $\mu$. The fermion matrix on the constrained tangent uses the **covariant** Hessian of the determinant. This follows by eliminating the auxiliary fields before restricting the fermions to $d\det\cdot\psi=0$.

For an off-diagonal pair $ij,ji$ the ordinary Hessian gives $-a v_k$. The second derivative of the cofactor is $-e_k$ along this pair and its diagonal derivative is $a N$. The induced connection therefore changes $v_k$ to
$$
 \widehat v_k=v_k-w(NG^{-1}c)_k
 =\tfrac12(v+G^{-1}v)_k
$$
since $Nv=2c$. The diagonal mixed second derivatives give the same replacement with the opposite overall sign. With $n=(1,1,-2r)$ the three tangent masses divided by $\mu$ are
$$
 \frac{\widehat v_3}{Z_\pi},\qquad
 \frac{\widehat v_1}{Z_K},\qquad
 \frac{|2\widehat v_3-8r\widehat v_1|}{n^TGn}.
$$

## A spectrum test without the auxiliary scale

In the isotriplet, strange and neutral octet directions these are $0.87273,0.53171,0.37117$. The charged ratio is **1.64137**. External wave functions alone would have given $r Z_K/Z_\pi=2Rf-1=1.29771$. Neither ratio is close to any ratio of distinct charged-lepton masses. This excludes a direct identification of these two spinors under these hypotheses. There can be mixing with other fermions. A complete test would include their weak and electromagnetic transitions in the same normalization.


<!-- page -->

# 7 · Can the radial response select the mass?

Keep the original soft mass $s_d^2\|\Phi\|^2$. Along the determinant surface let $v=(u,u,r/u^2)$ and $b=r/u^2$. The dimensionless inverse-metric norm of the cofactor is
$$
 D(u)=\frac{u^2(2u^4w+u^2 b^2w+u^2+2b^2)}
 {4u^4w^2+4u^2w+b^2w+1}.
$$
For shifted quark sources $(L,L,S)$ the radial potential divided by $a^2$ is
$$
 -\mu^2\frac{D(1)^2}{D(u)}+s_d^2(2u^2+b^2)
 -2t_0(2Lu+Sb)-2\ell(2Lub+Su^2).
$$
As in the companion, put $E=\frac12\partial_u(V/a^2)$ and $A=E_u$. Stationarity at $u=L=1,S=q$ gives, in GeV units,
$$
 s_d^2=0.578625-0.228810\,\mu^2,\qquad
 A=11.46803-7.52661\,\mu^2.
$$

## Required stiffness

Use the logarithmic coordinates $Y=(\log(M_\pi/F_\pi),\log(M_K/F_\pi))$. Set $\alpha=\partial_uY$, $\beta=\partial_u\log R$. In the shifted configuration take
$$
 \begin{aligned}
 F_\pi &=2au\sqrt{1+wb^2},&\quad F_K&=a(u+b)\sqrt{1+wu^2},\\
 M_\pi^2&=\frac{L(t_0+\ell b)}{u(1+wb^2)},&
 M_K^2&=\frac{(L+S)(t_0+\ell u)}{(u+b)(1+wu^2)} .
 \end{aligned}
$$
With $\sigma_K$ from the lattice interpolation and $\sigma_\pi$ from the model's slope ratio, the remaining derivative requires
$$
 A=-4(1+q)(rt_0-\ell)(\beta-\sigma\cdot\alpha)/\sigma_K=13.25490 .
$$
The inferred $\mu^2$ is negative. The response fails a test independent of the lepton assignment. One can raise $A$ by adding an invariant quadratic in the displaced radial norm. Its coefficient is then new input. A quartic in the scalar fields alone can also spoil loop cancellations. We next resolve the kinetic term with complete multiplets.

<!-- page -->

# 8 · Resolve a heavy nonet

Introduce canonical chiral fields $Y,Z$ with
$$
 W_{\rm add}=\sum_{ij}Y_{ij}\,[M Z_{ij}-g C_{ij}(\Phi)] .
$$
A supersymmetric elimination at zero momentum gives $Z=(g/M) C$, $Y=0$. Now keep the poles. Use the background $Z=(g/M) C$ and let a potential acting only on $\Phi$ provide the curvatures of §2 before mixing. This is a separate tree test of the added fields. The determinant auxiliary source of §6 is switched off. Stabilization of the radial directions is assumed.

Write $\zeta=ga/M$. In each real direction of the pion, kaon or strange scalar the squared-mass matrix is
$$
 {\cal B}(d,\alpha)=
 \begin{pmatrix}d+\alpha^2 M^2&-\alpha M^2\\-\alpha M^2&M^2\end{pmatrix},
 \qquad \alpha=r\zeta,\ \zeta,\ -\zeta .
$$
For an observed light squared eigenvalue $t_i<M^2$ put $b_i=\alpha_i/(1-t_i/M^2)$ and $n_i=\sqrt{1+b_i^2}$. The normalized vector is $(1,b_i)/n_i$. Hence
$$
 d_i=t_i(1+\alpha_i b_i),\quad t_i'=M^2(1+\alpha_i b_i),
 \quad L_i=(1+\alpha_i b_i)/n_i.
$$
The two axial residues are $2aL_\pi,a(1+r)L_K$ and $f=(1+b_\pi b_K)/(n_\pi n_K)$. These three measurements fix $a,r,\zeta$ for a chosen $M$ on the branch with $\arctan b_\pi-\arctan b_K=\arccos f$.

## Restore both scalar poles

Use §2 with the **bare** inputs $d_\pi,d_K,R_b=(1+r)/2,f_b=1$ to get $d_S$. The two physical squared curvatures are the eigenvalues of ${\cal B}(d_S,-\zeta)$. One can follow the same solution to arbitrarily large $M$ at fixed $g/M$. The coupling grows in that limit. The limit is a check on the graph calculation.


<!-- page -->

# 9 · Finite-pole comparison

Use the [tabulated 1.43 GeV strange scalar](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) as an illustrative upper curvature. This choice calibrates the new scale. It does not measure a Lagrangian parameter. We find $M=1.218$ GeV, $r=2.0134$, $\zeta=0.4953$, $g=18.46$. The derived lower curvature is 0.723 GeV. The heavier pseudoscalars are predicted at 1.725 and 1.385 GeV. The pion excitation in this model is higher than the tabulated $\pi(1300)$, whose listed mass is $1.30(10)$ GeV. Identifying the additional nonet with the lowest radial excitations is problematic.

## A check on both residues

Let $g_b$ be the bare cubic of §3, $F_b=a(r-1)$ and $c_b=-M g/2$. In real coordinates let the pion and kaon entries of $\Phi$ be $i x/2,i y/2$ and the scalar entry $-z/2$ with equal transposed entries. The cofactor tracking potential has a cubic from each of
$$
 \frac{M^2}{2}\left[X_{2,i}-\alpha_i X_{1,i}
                 -\frac{g}{2M}X_{1,j}X_{1,k}\right]^2 ,
$$
for cyclic directions and $X_1=(x,y,z)$, $X_2$ the corresponding coordinates of $Z^*$. Project both external legs. The two scalar couplings are
$$
 G=\frac{1}{n_\pi n_K}
 \begin{pmatrix}
 g_b+c_b(b_\pi-\alpha_\pi+b_K-\alpha_K+\zeta)\\ c_b
 \end{pmatrix}.
$$
Thus $f_-=-2F_b(1,-\zeta)[{\cal B}(d_S,-\zeta)-t I]^{-1}G$. The two pole numerators are $0.04375$ and $0.12774$ GeV$^2$. Both are needed. We find $\lambda'_0=0.01301$, $\lambda''_0=0.000662$ and $f_0(\Delta)=1.18594$. The constant tail drops to 0.210. Further states or a continuum would still be needed. The numerical check recovers the slope, curvature and Callan–Treiman value of §4 as $M$ grows.


<!-- page -->

# 10 · A tower cannot dilute the light vertex arbitrarily

Allow any number of copies with $M_j\ge M_0>M_K$. In one flavour channel let $A=(1,\alpha_1,\ldots)$ be the supersymmetric zero-mode direction and $B=(1,b_1,\ldots)$ the light scalar direction. Assume one common gauge charge, finite norms and an unchanged light fermion. Rephase each heavy field so $\alpha_j\ge0$. If only the original scalar receives a squared-mass insertion, $b_j/\alpha_j=(1-t/M_j^2)^{-1}$ for its pole $t$.

Regard these ratios, including the first ratio one, as a variable $X$ with probabilities proportional to $A_j^2$. For $1\le X\le d$,
$$
 \frac{|\langle A,B\rangle|^2}{\|A\|^2\|B\|^2}
 =\frac{(E X)^2}{E X^2}\ge\frac{4d}{(1+d)^2}
 =1-\left(\frac{t}{2M_0^2-t}\right)^2 ,
 \qquad d=\frac{1}{1-t/M_0^2}.
$$
Indeed $(X-1)(X-d)\le0$ bounds the second moment and the minimum over the mean is elementary. For $M_0=1$ GeV the pion retains at least 99.9915% and the kaon 98.0578% of the pointlike gauge strength. In §9 the corresponding values are 99.9962% and 99.4317%.

This comparison concerns the direction of the fermionic zero mode. A mass deformation preserving it has the same projection. It excludes heavy cofactor mixing alone as a source of the tiny vertex needed for an open [photino decay](COMPOSITE-PHOTINO.md). Further fermion mixing or a gauge interaction outside the supersymmetric sector changes the problem.

## The measured angle also costs coupling

Apply the same inequality to the pion and kaon scalar directions. Their component ratios are $1$ and $r(M_j^2-k)/(M_j^2-p)$. For $r\ge1$ the ratio of largest to smallest is at most $\max(r,(M_0^2-p)/(M_0^2-k))$. The measured overlap requires a range ratio at least
$$
 r_*=\frac{1+\sqrt{1-f^2}}{1-\sqrt{1-f^2}}=1.67417 .
$$
For $M_0\ge0.8$ GeV this forces $r\ge r_*$.


<!-- page -->

# 11 · Why adding more weak copies does not help

Write $A=\sum (g_j a/M_j)^2$, $\beta=1-[k/(M_0^2-k)]^2$. For the pion, Cauchy gives $L_\pi^2\le1+r^2A$. For the kaon, $L_K$ is the projection of the unnormalized zero mode on the normalized light scalar. By the least-squares characterization, the lost squared length is at most the squared difference of the two unnormalized vectors,
$$
 1+A-L_K^2\le\sum_j |b_j-\alpha_j|^2\le(1-\beta)A .
$$
Since $2R L_\pi=(1+r)L_K$,
$$
 A\ge\frac{(1+r)^2-4R^2}{4R^2r^2-\beta(1+r)^2}.
$$
The denominator is positive here. Differentiation gives at most one interior maximum on $r\ge r_*$. Use the smaller of the values at $r_*$ and infinity. Now
$$
 \sqrt{\sum g_j^2}\ge\frac{M_0(1+r_*)}{R F_\pi}\sqrt{A(1+\beta A)}.
$$

| $M_0$ in GeV | Lower bound on $\sqrt{\sum g_j^2}$ | $4\sum g_j^2/(16\pi^2)$ at least |
|---:|---:|---:|
| 0.8 | 7.40 | 1.38 |
| 1.0 | 10.47 | 2.77 |
| 1.2 | 12.98 | 4.27 |
| 1.5 | 16.46 | 6.86 |

Each original meson component occurs in four cubic cofactor monomials per copy. The last column is their positive contribution to the usual one-loop chiral anomalous dimension in canonical coordinates, using [Martin, §6.5](https://arxiv.org/abs/hep-ph/9709356). It signals loss of perturbative control. Other interactions may affect the anomalous dimension.

The bound applies if these tree overlaps explain the **whole** observed deficit. A continuum, chiral loops, vector states, a mass term for the additional scalars or a different tensor can share the deficit. The bound motivates obtaining the spectral weight directly.

<!-- page -->

# 12 · Which one-loop cancellation actually survives?

Isolate one complex fluctuation with background invariant $H=v_k^2$ and a fixed soft shift $\delta$ on its original entry. This is a controlled test of the added multiplet, without attributing the entire physical meson potential to one shift. The unresolved massless direction mixes with its massive companions. For Euclidean $s=p_E^2$ its Schur complement has kinetic coefficient
$$
 Z(s)=1+H\sum_j\frac{g_j^2}{s+M_j^2}.
$$
Retain the heavy determinant. In the ratio with and without $\delta$ its explicit factor cancels since the heavy block is unchanged. The unperturbed bosons and fermions cancel by supersymmetry. The remaining one-complex-field determinant is
$$
 \Delta V=\frac{1}{16\pi^2}\int s\,ds\log\left(1+\frac{\delta}{s Z(s)}\right).
$$
At large $s$ the integrand before $ds$ and the overall normalization is
$$
 \delta-\frac{\delta H\sum g_j^2+\delta^2/2}{s}+O(s^{-2}).
$$
The quadratic term drops out of $\partial_H\Delta V$, leaving a logarithm. Equivalently $\mathrm{Str}\,\mathcal M^2=2\delta$ while the fourth trace changes by $4\delta H\sum g_j^2+2\delta^2$. The full kinetic coefficient tends to one. Extending the low-energy constant $Z(0)$ to high momenta would leave an apparent quadratic sensitivity.

## A weakly coupled control

Take one copy with $M=1$ GeV, $g=1$, $v_k=0.2$ GeV, $\delta=(0.092\ {\rm GeV})^2$. The table gives $\partial_H\Delta V$ in MeV$^2$ per momentum interval. This point is independent of the strong fit.

| Momenta in GeV | Resolved | Using $Z(0)$ throughout |
|:---|---:|---:|
| 0–0.3 | $-3.304$ | $-3.456$ |
| 0.3–1 | $-30.097$ | $-44.156$ |
| 1–10 | $-207.845$ | $-4904.111$ |
| 10–100 | $-246.258$ | $-490594.639$ |

These are potential derivatives with a common shell prescription. They are not physical Higgs pole shifts. A source-dependent $\delta$ would require differentiating it as well.


<!-- page -->

# 13 · What would decide the interpretation?

**A hadronic test.** Determine how much scalar spectral weight couples to the strangeness-changing vector divergence. Quote the subtraction convention. Include the $K\pi$ continuum and the same weak-current normalization used for $f_+(0)$. A broad resonance precludes identifying the inferred 845 MeV curvature directly with a particle mass. A dispersive calculation could distinguish the one-pole estimate from a distribution of strength.

**A supersymmetric test.** Measure the fermion created by the corresponding current with a complete basis, including heavy modes. In the determinant construction the charged ratio and the neutral-to-strange ratio are fixed by the same metric. A different fermion embedding requires its absolute transition residues. A successful scalar slope alone would still leave this question open.

**A cancellation test.** The heavy determinant provides a calculable example of what must be kept in matching. For a diquark the response has to be defined in a colour-singlet observable with a specified source, or in a complete high-energy description. Only after matching the source can a missing scalar contribution be attributed to an infrared form factor.

## Reproduction

Run `python3 scripts/kaon_current.py --check` and `python3 scripts/kaon_mediators.py --check` with NumPy, SciPy and SymPy. The first script expands both the potential and the orbit kinetic term, checks the linear-source limit and reconstructs the metric. The second diagonalizes the finite blocks, tests the low-energy limit and the tower inequalities, and compares the Schur-complement integral with the full matrix resolvent.

**Status.** The flavour algebra and the supertrace use established methods. The proposed application to the measured current supplies conditional predictions and excludes the weakly coupled cofactor tower as the sole explanation of the overlap for the stated mass range. Including physical strong dynamics and the missing spinor residues is the open problem.
