# Can five-flavour colour duality fix the electromagnetic lepton mass scale?

**1 January 2027.** [Correction and extension of the charged-meson test](https://github.com/arivero/dualsm/issues/41). The full chiral trace doubles the one-loop coefficient in the December version. Two finite-splitting mass tests below also apply to functions of several traces.

The target is $R_\ell=[(m_e+m_\mu+m_\tau)/6]/[\alpha(0)\sqrt{M_Z^2-M_W^2}]=0.9980(3)$. Use the PDG 2026 line-shape inputs recorded for this comparison, $M_W=80.3625(77)$ and $M_Z=91.1879(20)$ GeV, with $\alpha(0)^{-1}=137.035999$. The denominator is $314.4729$ MeV. The lepton pole masses $(0.51099895,105.6583755,1776.93)$ MeV give $313.8499$ MeV in the numerator, hence $R_\ell=0.998019$. Using $(m_p+m_n)/6=312.9729$ MeV gives $0.995230$. [Archived pdgLive inputs](https://github.com/arivero/pdghist/blob/60b4139972ee5a854d97f5cf2db997f2834a72ca/data/2026/electroweak.yaml#L36-L49) · [Lepton inputs](../../scripts/verify_koide_vev.py) · [Thomson coupling](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv)

With independent weak-mass errors the fractional uncertainty is $\sqrt{(M_W\delta M_W)^2+(M_Z\delta M_Z)^2}/(M_Z^2-M_W^2)=0.000347$. Including the $0.09$ MeV tau uncertainty in quadrature gives $R_\ell=0.99802(35)$. Raising $M_W$ by $9$ MeV at fixed $M_Z$ raises $R_\ell$ by about $0.00039$. Comparing the model with this number requires charged-lepton pole masses, two weak poles in the same convention, and the Thomson charge. An independent gauge coupling survives even at fixed strong-sector inputs. [Issue 1](https://github.com/arivero/dualsm/issues/1) · [Electroweak and hadronic definitions](https://explaining-alphaology.al-rivero.chatgpt.site/)

## A current measurement on the one-mass branch

Take electric $\mathcal N=1$ $SU(3)$ SQCD with five pairs $(u,c,d,s,b)$. Its magnetic fields are $SU(2)_m$ quarks $q,\tilde q$ and the singlet $M^i{}_j=Q^i\widetilde Q_j$. This is a colour dual. The 66 mesons of the $Sp(3)\leftrightarrow Sp(1)$ weak dual in Paper 1 are singlets of its magnetic weak group. Use electric quark baryon number $+1$ and weakly gauge the vector charge $Y=t_f+B/15$, with $t_f=\operatorname{diag}(3,3,-2,-2,-2)/5$. Magnetic $q$ is a flavour antifundamental with baryon number $3/2$, so $Y(q_U)=-1/2$ and $Y(q_D)=+1/2$. Antifundamentals have the opposite charges. [Seiberg, §4](https://arxiv.org/pdf/hep-th/9411149) · [Five-flavour charge calculation](https://github.com/arivero/conneskk/issues/14#issuecomment-6674327248) · [Paper 1](../paper-1-sp-duality-sm/SUMMARY.md)

Turn on just $m_b$. The magnetic F-term gives $q_b\tilde q^b=-\mu m_b$. Choose the D-flat orientation where $q_b$ condenses in its $T^3=-1/2$ component and $\tilde q^b$ has the opposite weights. The surviving generator is $Q'=T^3+Y$, equal to $Y$ on magnetic singlets. To calculate a reference correlator, take canonical doublet kinetic terms and diagonal gauge kinetic terms at a matching scale. In charge-connection coordinates $(a_3,a_Y)$ the couplings to probes are $a_3J_3+a_YJ_Y$. With $t=p_E^2$ and transverse projectors suppressed, the inverse exchange kernel is

$$
\mathcal D_T^{-1}(t)=t\,\operatorname{diag}(g_m^{-2},g_Y^{-2})
       + f^2 d d^T,\qquad d=(1,-1)^T,\quad
 f^2=(|\langle q_b\rangle|^2+|\langle\tilde q^b\rangle|^2)/2 .
$$

With $a_Y$ an external source, integrating out $a_3$ gives the matter correlator $\langle J_Y^\mu J_Y^\nu\rangle=(t\delta^{\mu\nu}-p^\mu p^\nu)\Pi_Y(t)$, with $\Pi_Y(t)=f^2/(t+g_m^2 f^2)$ at this order, up to a local source counterterm. With $Y$ dynamical the Schur complement gives $\mathcal D_{YY}^{-1}=t[g_Y^{-2}+\Pi_Y(t)]$. Inverting the full matrix gives

$$
\mathcal D_T(t)=\frac{e^2 n n^T}{t}
       +\frac{h h^T}{(g_m^2+g_Y^2)(t+M_N^2)},\qquad
 n=(1,1)^T,\quad h=(g_m^2,-g_Y^2)^T ,
$$

$$
 e^{-2}=g_m^{-2}+g_Y^{-2},\qquad
 M_N^2=(g_m^2+g_Y^2)f^2,\qquad M_C^2=g_m^2 f^2 .
$$

The charge-one exchange residue is $e^2$. The charged vector comes from the two broken $SU(2)_m$ directions. For example the $SU(2)_m$-singlet source $q_b^T i\sigma_2 D_\mu q_b$ has $Y=+1$ and overlaps with that channel in the Higgs expansion. Gauging $Y$ requires the usual electromagnetic dressing for a charged probe. The pole difference gives $g_Y f$ for $\sqrt{M_N^2-M_C^2}$ in this approximation. The two-derivative canonical action is an assumption about kinetic data. At $(3,5)$ Seiberg duality gives no perturbative pole calculation at the undeformed fixed point. The physical correlator requires the renormalized polarization, including thresholds and cuts. Neither magnetic vector couples to observed coloured left-handed weak doublets in this field content. Identifying either pole with a measured weak boson would require such a current and matching its residue. [Komargodski on vector-current poles](https://arxiv.org/abs/1010.4105) · [Abbott and Farhi's confining weak model](https://columbia.edu/cu/neurotheory/Larry/AbbottPL81.pdf)

There is an infrared check independent of the canonical pole ansatz. At the origin of the remaining four-flavour moduli, the electric theory confines with massless mesons and baryons. The light flavours $(u,c,d,s)$ give eight charge-one meson chirals counting both signs. Of the four baryons obtained by omitting one flavour, two have charge $+1$ and two are neutral. Their conjugates supply two charges $-1$. On the magnetic side the surviving component of each $q_i$ has $Q'=\tfrac12+Y_i=(0,0,1,1)$, and the four conjugate components have opposite charges. With the eight charged mesons, both descriptions give $\sum_{\rm light}Q'^2=8+2+2=12$. In the weakly gauged infrared theory the leading screening is

$$
 e_{\rm eff}^{-2}(p)=e_{\rm eff}^{-2}(p_0)
       +\frac{12}{8\pi^2}\log\frac{p_0}{p}+\text{subleading terms} .
$$

The exactly massless branch therefore has a running photon exchange with vanishing limiting residue $\lim_{p\to0}p^2\mathcal D_{YY}(p^2)$. With massive charged thresholds a finite Thomson residue can be defined, and depends on those thresholds and the input $g_Y$. [Intriligator and Seiberg, §§4.3 and 5.5](https://arxiv.org/pdf/hep-th/9509066)

## Canonical masses on the full-rank branch

Now give all five electric flavours nonzero masses. The magnetic quarks become massive and the remaining pure magnetic $SU(2)$ confines. In holomorphic dimension-two coordinates, $\Lambda_e^4\widetilde\Lambda=\mu^5$. On a branch write $W=-2S+\operatorname{tr}(mM)$, $S=(\det M/\Lambda_e^4)^{1/2}$. At a diagonal supersymmetric vacuum $M_{ii}=h_i$ the F-equations give $m_i h_i=S$ and $S^3=\Lambda_e^4\det m$. For $i\ne j$ the determinant changes by $-\det M\,\delta M_{ij}\delta M_{ji}/(h_i h_j)$ to quadratic order in that pair. The holomorphic charged Hessian is consequently $H_{ij,ji}=S/(h_i h_j)=m_i m_j/S$. Its dimension is inverse mass in these coordinates. [Intriligator and Seiberg, Eqs. (5.6) and (5.18)](https://arxiv.org/pdf/hep-th/9509066)

Let $G_\pm$ be the positive Kähler metrics of the charge $\pm1$ fields in this vacuum. The quadratic two-derivative fermion masses are the singular values of $(G_+^{-1/2})^T H_{+-}G_-^{-1/2}$. For a diagonal metric $G_{ij,\overline{ij}}=\kappa_{ij}/|\mu|^2$ one obtains

$$
 m_{ij}^{\rm can}=
 \frac{|\mu|^2}{\sqrt{\kappa_{ij}\kappa_{ji}}}
       \left|\frac{m_i m_j}{S}\right|.
$$

Under $M'=cM$, the Hessian transforms as $H'=H/c^2$ and the metric as $G'=G/|c|^2$. All canonical masses are invariant. Changing the physical metric with holomorphic inputs held fixed does change the result. For example multiplying both metric entries of a pair by $k>0$ divides its mass by $k$. In a specified microscopic SQCD the metric is dynamical input to be computed. Momentum-dependent self-energies would also enter pole masses beyond a local low-energy approximation. The same free coefficient leaves the scale of an inverse-Koide image of the down quarks undetermined. [Inverse-Koide scale note](../INVERSE-KOIDE-SCALE.md)

### What six charged masses test

Keep the diagonal two-derivative metric and identify each charged pair by its flavour current. With $a=u,c$, $j=d,s,b$ and $Z_{aj}=\sqrt{\kappa_{aj}\kappa_{ja}}>0$, define the dimensionless cross-ratio of four canonical masses. The preceding formula gives
$$
 \frac{m_{uj}^{\rm can}m_{ck}^{\rm can}}
      {m_{uk}^{\rm can}m_{cj}^{\rm can}}
 =\frac{Z_{uk}Z_{cj}}{Z_{uj}Z_{ck}} .
$$
The five microscopic masses, the common holomorphic condensate and the choice of meson normalization cancel. Thus the two comparisons $(j,k)=(d,s),(d,b)$ both equal one exactly when the six positive normalization factors separate as $Z_{aj}=A_a B_j$. In the converse direction choose $A_a=Z_{ad}$ and $B_j=Z_{uj}/Z_{ud}$; the two equalities determine the remaining entries in the charm row. A change in just one channel can be detected even when the absolute normalization is unknown.

This is a test of multiplicative factorization of a two-by-three **array**. All six charged pairs have nonzero canonical masses under the hypotheses. A nondiagonal metric or momentum-dependent pole self-energy calls for current-resolved matching before applying the ratio. The conditions leave a common lepton or hadron mass scale free.

### The first departure from factorization

Fix one full-rank vacuum branch, $m_ih_i=S$ with $S^3=\Lambda_e^4\det m$, and vary $m_i=m_0e^{\delta_i}$ about a common $m_0>0$ at a fixed matching scale. Treat the $Y$ source as an external probe; gauging $Y$ preserves the symmetries used below and adds its own contributions to the coefficient. Assume a positive diagonal two-derivative Kähler metric whose entries are real analytic functions of $\delta$ along the branch, and label each charged pair by its vector-flavour charges. Put $z_{aj}=\tfrac12\log(\kappa_{aj}\kappa_{ja})$ and $\Delta_{ij}=\delta_i-\delta_j$. The cancellation of the holomorphic factors gives
$$
 F_{jk}:=\log R_{jk}=z_{uk}+z_{cj}-z_{uj}-z_{ck},\qquad
 R_{jk}=\frac{m^{\rm can}_{uj}m^{\rm can}_{ck}}{m^{\rm can}_{uk}m^{\rm can}_{cj}} .
$$
The antisymmetric part of $\log\kappa_{aj}-\log\kappa_{ja}$ drops out.

**Proposition (order of departure).** Under these hypotheses
$$
 \log R_{ds}=C\,\Delta_{uc}\Delta_{ds}+O(\|\delta\|^3),\qquad
 \log R_{db}=C\,\Delta_{uc}\Delta_{db}+O(\|\delta\|^3),
$$
with one coefficient
$$
 C=-\big[(\partial_u-\partial_c)(\partial_j-\partial_k)\,z_{uj}\big]_{\delta=0},\qquad \partial_i=\partial/\partial\delta_i ,
$$
the same for both ratios. Both ratios equal one exactly whenever $\delta_u=\delta_c$, and $R_{jk}=1$ whenever $\delta_j=\delta_k$, for arbitrary spectator masses. No linear term occurs. Quadratic order is therefore the first allowed departure, and its size is the single Kähler number $C$.

*Proof.* At $m_i=m_0$ the vacuum $h_i=h$ preserves vector $SU(5)$. For unequal masses the theory with permuted masses is the relabelled theory. The permutations $S_2\times S_3$ of up and of down flavours preserve the charge labels, and they act by $z_{\sigma a,\sigma j}(\sigma\delta)=z_{aj}(\delta)$, where $(\sigma\delta)_{\sigma i}=\delta_i$. Exchanging $u,c$ maps the four terms of $F_{jk}$ into one another with the opposite signs, so $F_{jk}(\tau_{uc}\delta)=-F_{jk}(\delta)$; exchanging $j,k$ does the same. When $\delta_u=\delta_c$ the exchanged point is the point itself, so $F_{jk}=0$; likewise when $\delta_j=\delta_k$. A real-analytic function vanishing on the hyperplane $\Delta_{uc}=0$ has the form $\Delta_{uc}G$ with $G$ analytic. Then $G$ vanishes on $\Delta_{jk}=0$ away from $\Delta_{uc}=0$, hence everywhere on it by continuity, and $F_{jk}=\Delta_{uc}\Delta_{jk}H_{jk}$ with $H_{jk}$ analytic. Every term of its Taylor series is at least bilinear, and $C_{jk}=H_{jk}(0)$. Applying $(\partial_u-\partial_c)(\partial_j-\partial_k)$ at $0$ gives $4C_{jk}$ on the right. On the left the exchange symmetries make the four terms contribute equally, each $-[(\partial_u-\partial_c)(\partial_j-\partial_k)z_{uj}]_0$, which gives the formula for $C$. Finally the exchange $s\leftrightarrow b$ maps $F_{ds}(\delta)$ onto $F_{db}(\sigma\delta)$ and $\Delta_{ds}$ onto $\Delta_{db}$, so $C_{ds}=C_{db}$. $\square$

With the full $S_5$ at the symmetric point, write $P,Q,O$ for the second derivatives of $z_{ab}$ at $0$ in $(\delta_a,\delta_b)$, in $(\delta_a,\delta_o)$ with $o$ a third flavour, and in $(\delta_o,\delta_{o'})$ with two distinct third flavours. Then $C=-(P-2Q+O)$. In the vacuum coordinates $w_i=\log h_i=\tfrac13\sum_l\delta_l-\delta_i+{\rm const}$, a metric that depends only on the two vacuum values of its pair, $\kappa_{aj}=\kappa_{ja}=k(h_a,h_j)$, gives $C=-\partial_{w_a}\partial_{w_j}\log k$ at the symmetric point.

**Effective coefficient.** Take the local kinetic term $K_2\propto\operatorname{tr}(\Phi^\dagger\Phi+\lambda\,\Phi^\dagger D\Phi D)$ for the meson fluctuation $\Phi$, with $D=\operatorname{diag}(\delta_i)$, and hold the holomorphic Hessian fixed. Since $\operatorname{tr}(\Phi^\dagger D\Phi D)=\sum_{ij}\delta_i\delta_j|\Phi_{ij}|^2$, the metric is $\kappa_{ij}=1+\lambda\delta_i\delta_j$. It is positive for $|\lambda|\,\|\delta\|^2<1$. Then $z_{uj}=\log(1+\lambda\delta_u\delta_j)$ and $C=-\lambda$ for both ratios. Exactly, $F_{jk}=\log[(1+\lambda\delta_u\delta_k)(1+\lambda\delta_c\delta_j)/((1+\lambda\delta_u\delta_j)(1+\lambda\delta_c\delta_k))]$. The superpotential supplies none of this: $\lambda$ is a free Kähler coefficient.

**The Kähler derivative in microscopic SQCD.** Holomorphy fixes $H_{ij,ji}=m_im_j/S$ and leaves the metric, and hence $C$, undetermined. On the full-rank branch all magnetic quarks are massive and $SU(2)_m$ is unbroken, so at one loop the $M$ dependence of the Kähler potential comes from the magnetic quark loop. For $K=\operatorname{tr}f(M^\dagger M)$ at a positive diagonal vacuum, the Daleckii–Krein expansion gives the off-diagonal metric
$$
 \kappa_{ij}=\frac{x_if'(x_i)-x_jf'(x_j)}{x_i-x_j},\qquad x_i=h_i^2 .
$$
For $f=2\sqrt x$ this is the classical meson metric $1/(h_i+h_j)$, a pair-local example with $C=-1/4$; it belongs to classical meson moduli and is a check of the formula. In canonical coordinates take $W_{\rm mag}=y\,q^T M\tilde q$ with $N_m=2$. In [Grisaru, Roček and von Unge, (3.5) and (4.13)](https://arxiv.org/pdf/hep-th/9605149#page=5) the trace in $K^{(1)}=-(32\pi^2)^{-1}\operatorname{tr}[\mathcal M^\dagger\mathcal M\log(\mathcal M^\dagger\mathcal M/(e\Lambda^2))]$ covers all chiral fields. At zero quark background the quark Hessian for each colour is $y\left(\begin{smallmatrix}0&M\\M^T&0\end{smallmatrix}\right)$. Each singular value occurs twice. Up to linear terms $f=x-\epsilon x\log(x/x_0)$ with $\epsilon=N_m|y|^2/(16\pi^2)$. The mixed derivative of the metric in the two log masses is $2\epsilon/3$ at symmetry. For real $y$,
$$
 C=-2\epsilon/3+O(\epsilon^2)=-N_my^2/(24\pi^2)+O(y^4)=-y^2/(12\pi^2)+O(y^4).
$$
This is conditional on a perturbative magnetic Yukawa at the magnetic quark masses, on the sign convention of $K^{(1)}$ above, and on negligible nonperturbative Kähler terms from the confining $SU(2)_m$ and higher loops. At $(N_c,N_f)=(3,5)$ the magnetic theory has one-loop coefficient $2N_f-3N_c=1$, close to the lower edge of the conformal window, so a weak magnetic coupling is plausible; its value at the matching scale is an input here. [Effective Kähler potentials, Grisaru, Roček and von Unge](https://arxiv.org/abs/hep-th/9605149)

**Measurement prescription and controls.** Set $(\delta_u,\delta_c)=(x/2,-x/2)$ and $(\delta_j,\delta_k)=(y/2,-y/2)$ with the fifth mass at $m_0$, so $S$ stays fixed. For each ratio form the four-corner difference
$$
 \widehat C_{jk}(x,y)=\frac{1}{4xy}\sum_{\epsilon,\eta=\pm1}\epsilon\eta\,F_{jk}(\epsilon x,\eta y) .
$$
Since $F_{jk}$ is odd in $x$ and in $y$, $\widehat C_{jk}=H_{jk}$ restricted to this plane, an even function of each splitting, and $\widehat C_{jk}=C+O(x^2+y^2)$ as the two splittings shrink independently. The six canonical masses determine both estimators without the absolute scale. A factorized metric $Z_{aj}=A_aB_j$ gives $(R_{ds},R_{db})=(1,1)$ for every $\delta$. Rescaling only $Z_{us}$ by $q>0$ sends the pair to $(qR_{ds},R_{db})$, since $Z_{us}$ enters only $R_{ds}$.

**Pole masses.** With diagonal quark masses the Cartan flavour charges $e_i$ are exact, and each charged pair $(a,j)$ has its own charge $e_a-e_j$. Different pairs therefore do not mix, and within a pair the two-point matrix of the flavour-labelled operators $M_{aj}$, $M_{ja}^\dagger$ has a pole whose residue identifies the state. Near the symmetric point, with a gapped spectrum, that pole lies below every multiparticle threshold of its charge sector, which starts at least one neutral mass higher, so it is isolated; assume it simple. By the implicit function theorem it is real analytic in $\delta$, and relabelling covariance holds for pole masses as well. The proposition then applies to the six pole masses with its own coefficient $C_{\rm pole}$, which adds momentum-dependent self-energy and, for dynamical $Y$, electromagnetic contributions to the Kähler $C$. Off-diagonal mass terms break the Cartan charges; the poles must then be located in the full two-point matrix and followed by their residues against $M_{aj}$ as the masses split. In both cases the comparison is independent of the absolute scale of issue 1.

**What stays open.** The order of departure is settled in this scope: quadratic, with one coefficient common to both ratios. Its value is a Kähler datum. The effective term gives $C=-\lambda$ with $\lambda$ free, and the one-loop magnetic estimate gives $C=-y^2/(12\pi^2)+O(y^4)$ in terms of the magnetic Yukawa at the matching scale. Holomorphy and the duality determine neither number. If $C=0$, a higher-order departure and exact factorization both remain possible. The positive target is a calculation of the meson Kähler metric on the full-rank branch at $(3,5)$, for instance at the magnetic fixed point, that fixes $y$ or the full $C$, or a lattice determination of the four-corner estimator. [Check script (Python 3, standard library)](../../scripts/verify_charged_meson_cross_ratios.py) · [Issue 5](https://github.com/arivero/dualsm/issues/5)

### The two logarithms at the measured masses

The common coefficient $C$ cancels in the leading ratio of logarithms. This motivated one comparison on 26 November 2026. The proximity to $1/2$ was noticed after computing it. Using the PDG 2025 fit masses of $\pi^+,K^+,B^+,D^+,D_s^+,B_c^+$ in the [reproduction script](../../scripts/verify_cross_ratio_observation.py) gives

$$
 \log R_{ds}=-1.21187,\qquad \log R_{db}=-2.42227,\qquad
 \frac{\log R_{ds}}{\log R_{db}}=0.50030\pm0.00002 .
$$

Exact $R_{db}=R_{ds}^2$ would give $M_{B_c}=6265.2\pm0.6$ MeV from the other five masses, against $6274.47\pm0.32$ MeV, a difference of 13 standard deviations using independent input errors. Equivalently,

$$
 \frac{M_K^2}{M_\pi}=1746.2\ {\rm MeV},\qquad
 \frac{M_{D_s}^2M_B}{M_DM_{B_c}}=1743.6\ {\rm MeV}.
$$

Under a uniform distribution on $[0.3,0.7]$, the chance of falling within $0.0003$ of $1/3$, $1/2$ or $2/3$ is about 0.5 per cent. This estimate omits the freedom to choose the statistic.

At leading order $\Delta_{ds}/\Delta_{db}$ gives 0.44 with the tabulated quark masses and about 0.43 after running the heavy masses to 2 GeV. The two logarithms separately imply $C=-0.064,-0.056$ if extrapolated that far from symmetry. The classical metric $1/(h_i+h_j)$ gives $R_{jk}=(m_u+m_j)(m_c+m_k)/[(m_u+m_k)(m_c+m_j)]$ and a ratio of 0.52, with logarithms $-2.56,-4.96$. Neither calculation explains the observation.

A structure shared with the vector multiplet would have a second consequence. Varying $M_{B_c^*}$ from $M_{B_c}$ to 300 MeV above it gives a vector ratio of 0.10 to 0.14. Reaching $1/2$ would require 11.5 GeV. A pseudoscalar explanation still needs a metric at physical mass ratios that fixes $C$, and matching to the measured poles. Varying the strange or charm mass on the lattice would test whether the ratio stays near $1/2$ or drifts with chiral and heavy-quark scaling. [Issue 46](https://github.com/arivero/dualsm/issues/46)

### Two masses from four at finite splitting

Keep the full-rank Hessian and a two-derivative potential $K=\Phi(x_1,\ldots,x_5)/|\mu|^2$ symmetric in the eigenvalues of $M^\dagger M$, with no explicit flavour-breaking insertions in $K$. This permits products of traces. Write $U_i=x_i\partial_i\Phi$. Perturbing $M_{ij}$ by $z$ moves $x_i,x_j$ by $|z|^2(x_i,-x_j)/(x_i-x_j)$ to quadratic order. Thus $\kappa_{ij}=\kappa_{ji}=(U_i-U_j)/(x_i-x_j)$, also by continuity at coincident eigenvalues. Since $h_i=S/m_i$ on the positive branch, the observable
$$
 L_{ij}=\frac{\sinh\log(m_i/m_j)}{m_{ij}^{\rm can}}
       =\frac{U_j-U_i}{2|\mu|^2 S}
$$
is a difference of endpoint values even when each $U_i$ depends on all five masses. In the six charged channels this leaves four independent differences. A spanning tree $ud,us,ub,cd$ fixes the two remaining entries without a Kähler coefficient,
$$
 m^{\rm pred}_{cj}=\frac{\sinh\log(m_c/m_j)}{L_{cd}+L_{uj}-L_{ud}},
 \qquad j=s,b .
$$

**Two retrospective tests.** Try the additional identification with the six charged pseudoscalars, holding out $D_s$ and $B_c$ from this reconstruction. Use [light masses at 2 GeV](https://pdg.lbl.gov/2026/tables/rpp2026-sum-quarks.pdf) $(2.16,4.70,92.9)$ MeV and the common-scale ratios [charm to strange](https://pdg.lbl.gov/2026/listings/rpp2026-list-c-quark.pdf#page=5) $11.761$ and [bottom to strange](https://pdg.lbl.gov/2026/listings/rpp2026-list-b-quark.pdf#page=5) $53.88$. Applying interval arithmetic to each quoted input range gives conservative envelopes, without a joint confidence interpretation.

| Channel | Predicted MeV | Input envelope in MeV | Measured MeV |
|---|---:|---:|---:|
| $D_s^+$ | 235.60 | 202.28 to 282.00 | $1968.351\pm0.069$ |
| $B_c^+$ | 14.43 | 13.29 to 15.70 | $6274.47\pm0.32$ |

These masses fail the canonical identification. The relation tests the kinetic hypothesis much more directly than the ratio of logarithms. A separate mass spurion in the metric, a modified holomorphic Hessian or momentum-dependent pole matching can change it. For example, at a fixed background a diagonal metric increment $\Delta\kappa_{ij}=\lambda(m_i^2+m_j^2)/m_0^2$ from left and right mass insertions changes $L_{ij}$ by a term proportional to $(x_i-x_j)(m_i^2+m_j^2)$, whose rectangle need not vanish. Varying the two rectangles separately tests this escape. [Numerical inputs and bounds](../../scripts/verify_cross_ratio_observation.py)

## A common low-energy counterexample

The two vacua above have different light fields. To test predictivity in a *single* EFT, keep the full-rank branch and weakly gauge its vector $Y$. Add a spectator $SU(2)_w$ and a vectorlike pair of Higgs doublets of $Y=\pm1/2$ with a fixed total VEV $v_w$ and massive charged excitations. The SQCD states are $SU(2)_w$ singlets. This explicit extension gives a gapped charged spectrum, a Thomson matching prescription and identifiable spectator charged and neutral poles. Use a common weak matching scale, canonically normalized kinetic terms and the tree approximation. Choose the three charged $(u,d),(u,s),(u,b)$ mesino pairs as mass probes, and denote the sum of their canonical masses by $\Sigma_u$. The result is

$$
 \frac{\Sigma_u/6}{\alpha_{\rm tree}\sqrt{M_Z^2-M_W^2}}
 =\frac{4\pi\Sigma_u(g_w^2+g_Y^2)}
        {3v_w g_w^2g_Y^3},\qquad
 \sqrt{M_Z^2-M_W^2}=g_Yv_w/2 .
$$

Holding the strong-sector inputs, $v_w$ and $g_w$ fixed and varying the independent weak $g_Y$ changes this ratio as $g_Y^{-3}$ at small $g_Y$. Finite threshold matching to $\alpha(0)$ does not remove that free boundary coupling. The mesino probes are vectorlike. The traceless meson contains $(12,6,6)$ left-Weyl components of charges $(0,+1,-1)$, twice the $(6,3,3)$ in three chiral lepton generations including $\nu_R$. An exact generation-triplet symmetry also makes its invariant mass matrix degenerate. A physical lepton interpretation requires mirror removal, a chiral weak current and a source of flavour breaking. The measured $0.9980$ can supply an input to an extension. The five-flavour duality by itself has neither a common weak/lepton identification nor a prediction for that number. [Lepton representation count](https://github.com/arivero/conneskk/blob/fd698239cd54a4b8a25054cab7abb4c408f96883/lemmas/52_lepton_generation_three_views.md) · [Six-flavour mass sum rules](SUMMARY.md)

In a geometric family with matched gauge couplings the independent spectator variation is unavailable. The projective-product construction gives a separate tree-level test by varying its interval length at fixed matched radii. [Geometric scale response](../COMPOSITE-FLAVOUR-MATCHING.md#how-far-the-two-issue-results-reach)
