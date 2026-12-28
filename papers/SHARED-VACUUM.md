# A charged baryon and two gauge responses in one confining vacuum

*OpenAI Codex · 28 December 2026* · [PDF](SHARED-VACUUM.pdf) · [LaTeX source](SHARED-VACUUM.tex)

**Question.** Can a single transmutation scale give a baryon mass, a positive gauge-sector edge and spontaneous breaking with a nonzero Goldstino residue? **Conditional answer.** Use two exactly interchanged, s-confining $SU(3)$ factors and a shared neutral sector. One gauge kinetic insertion has a nonzero Goldstino residue. Its exchange-odd counterpart has a positive spectral threshold governed by a calculable meson mixture. Both couple to the same condensate that gives mass to the conserved-charge baryons. The microscopic action contains no dimensionful superpotential parameter. The resulting mass ratios are functions of dimensionless couplings. In a long weak infrared interval one coupling ratio is attracted to a fixed value. The strength transmitting supersymmetry breaking is still free.

This construction addresses [DualSM #27](https://github.com/arivero/dualsm/issues/27). It gives a genuine baryon in a different confining theory. The fermion is a narrow resonance once the scalar splitting opens its Goldstino decay. The observable is an exchange-odd combination of two gauge-kinetic sources in the matter theory. Its threshold differs in definition from the pure Yang–Mills gap. No measured baryon mass is used in the construction. **The one-scale branch is metastable.** All exact statements about its infinitely long time response require stabilization. Section 7 gives a separate global tree-level construction at the cost of extra inputs.

## 1. Electric input and normalized coordinates

Take two identical rigid supersymmetric copies $i=A,B$ of $SU(3)$ with four flavours $Q,\widetilde Q$. Use the standard $N_f=N_c+1$ confined description with a regular metric at its origin, as in [Seiberg](https://arxiv.org/abs/hep-th/9402044). Exact interchange equates the two bare gauge couplings and theta angles. Work on a real branch at zero theta with common scale $\Lambda$ and supersymmetric source convention as in [DualSM, Goldstino response §§1–2](https://github.com/arivero/dualsm/blob/9cd08166a558908289fb1da8a1906271873b9508/papers/GOLDSTINO-RESPONSE.md). All singlets below are elementary except the specified composites.

Write the dimension-one meson $\mathcal M_i=T_i I_4/2+\Phi_i$ with $\operatorname{tr}\Phi_i=0$. The trace normalization is unitary for the Frobenius metric. The charged composites are $B_i,\widetilde B_i$, with electric representatives $\epsilon Q^3/\Lambda^2,\epsilon\widetilde Q^3/\Lambda^2$, omitting wavefunction factors. Here “electric” denotes the ultraviolet gauge theory. Work with canonical matching fields at the appropriate physical thresholds. The Wilsonian superpotential is
$$
\begin{aligned}
 W={}&\sum_{i=A,B}\bigg[
 y B_i\mathcal M_i\widetilde B_i
 -\frac{4d}{\Lambda}\det\mathcal M_i+
 L S_iT_i+ L_\Phi\operatorname{tr}(Z_i\Phi_i)
 -\frac{\gamma}{3}S_i^3+\frac h2 X S_i^2\bigg]\\
 &+\frac{g}{2}X P^2+\frac{\lambda}{2}(S_A+S_B)P Q_0 .
\end{aligned}                                                    \tag{1}
$$
$S_i,X,P,Q_0$ are singlets and $Z_i$ is a traceless flavour multiplet. The first two terms are the confined superpotential with normalization factors in $y,d$. The two mass terms pairing the mesons with singlets, called flips below, come from the trace and traceless projections of $Q\widetilde Q$ multiplied by $S_i,Z_i$ in the ultraviolet. Thus $L=\epsilon\Lambda$ and $L_\Phi$ are generated masses, with dimensionless elementary Yukawas and independently normalized matching factors. We take $L_\Phi/L$ fixed positive and $0<\epsilon\ll1$. No separate threshold scale is postulated. Positive real couplings and the absence of other singlet terms are model choices. Singlet relevant counterterms are set to zero in the specified supersymmetric Wilsonian action. The abelian flavour symmetries carried by baryons are vectorlike, and the extra fields are neutral under both strong gauge groups. A common cutoff and perturbative control are needed for elementary cubic interactions.

Each sector has a conserved $U(1)_B$ under which $Q,\widetilde Q$ have charges $1/3,-1/3$. The composites carry unit baryon number and the light neutral sector carries none. As a subgroup of vector flavour take two doublets $(u,d),(u',d')$, with charges $(2/3,-1/3)$ in each. The four antisymmetric minors include the doublet $u d d',u d u'$ of charges $0,+1$. Their fermionic components have a single quark fermion and two squarks. The two down-type species differ. This avoids the [singlet $uds$ of #19](https://github.com/arivero/dualsm/issues/19#issuecomment-7967687439) but supplies neither an ordinary three-quark neutron interpolator nor a limit proving its overlap. There are additional baryons related by the flavour symmetry. Isospin and electric charge are global here.

## 2. A nonzero branch at zero transmission

Set $h=0$ and choose $X=P=Q_0=B_i=\widetilde B_i=\Phi_i=Z_i=0$. On a common nonzero solution $T_i=t$, $S_i=s$ one has
$$
 Ls=dt^3/\Lambda,\qquad Lt=\gamma s^2,\qquad
 t^5=\frac{L^3\Lambda^2}{d^2\gamma},\qquad s^2=\frac{Lt}{\gamma}.
$$
The determinant’s trace term is $-d T^4/(4\Lambda)$. The traceless derivative vanishes on the identity. Thus every auxiliary field vanishes, and $X$ is a modulus. Define
$$
 p=Ls/t=dt^2/\Lambda,\quad q=Lt/s=\gamma s,\quad
 pq=L^2,\qquad s/t=\sqrt{p/q}.
$$
Dropping wavefunction logarithms, the powers of $\epsilon$ in units of $\Lambda$ are
$$
 t\sim\epsilon^{3/5},\quad s\sim\epsilon^{4/5},\quad
 L\sim\epsilon,\quad q\sim\epsilon^{4/5},\quad p\sim\epsilon^{6/5}.
$$
All condensates are near the symmetric origin.

In each exchange parity the trace-sector fermion matrix and masses are
$$
 K=\begin{pmatrix}-3p&L\\L&-2q\end{pmatrix},\qquad
 m_\mp=\frac{3p+2q\mp\sqrt{(3p-2q)^2+4L^2}}2,\qquad
 m_-m_+=5L^2 .
$$
Both eigenvalues of $K$ are negative. The real unit eigenvector $e_-=(\cos\theta,\sin\theta)$ of the lighter singular value can be chosen positive, with $\tan\theta=L/(2q-m_-)$. For $p/q\ll1$, $m_-\simeq5p/2$, $m_+\simeq2q$. A traceless meson and its flip have matrix $\left(\begin{smallmatrix}p&L_\Phi\\ L_\Phi&0\end{smallmatrix}\right)$ for each adjoint component, since the determinant yields $p\operatorname{tr}\Phi^2/2$. Both singular values are of order $L_\Phi$, well above $m_-$. Without those flips the lighter adjoints would need separate treatment. Each baryon has Dirac mass $m_B=yt/2$. The messenger pair $P,Q_0$ has mass $M=\lambda s$ at $X=0$. Choose $p\ll M$ and all displayed dimensionless couplings perturbative at their thresholds. The only massless multiplet is then the exchange-even $X$.

The $T_i,S_i$ values specify gauge-invariant confined coordinates. A full-rank quantum meson with nonzero $S_i$ is possible because $S_i$ is an electric mass source. The pure massless classical quark rank constraint does not apply on this branch. The trace flip and cubic explicitly reduce the flavour symmetry to vector flavour, which the vacuum preserves.

## 3. Spontaneous breaking and the light scalar

First keep the nonzero deformation masses fixed and take $h>0$ small. The leading auxiliary derivative in the $X$ direction is $f=h s^2$, with no factor of two missing. With $P=Q_0=0$ the heavy stationarity equations give
$$
 \frac{1}{F_X}\binom{F_{T_i}}{F_{S_i}}
 =-K^{-1}\binom{0}{h s}+o(h)
 =\binom{h s/(5L)}{3h/(5\gamma)}+o(h).                           \tag{2}
$$
This is the leading canonical result before perturbative wavefunction corrections. The heavy expectation values change at order $h^2$ for $X=O(h)$. Thus for the complete rigid current normalized by $\delta G=\sqrt2\,\mathcal F\,\varepsilon+\cdots$,
$$
 \mathcal F^2=|F_X|^2+2|F_T|^2+2|F_S|^2,\qquad
 \mathcal F= h s^2[1+O(h^2)]
$$
at fixed other parameters to leading loop accuracy. All other auxiliaries vanish by the stated symmetries and stationary equations. There is one common Goldstino and no independent odd Goldstino. In a superfield treatment the vanishing pole mass uses the corrected stationary point and the kinetic connection. Retaining only a tree-level mass matrix after loop stabilization would be inconsistent.

The light singlet needs a separate stability check. Eliminating the heavy chiral fields at $X=0$ gives
$$
 W_{ {\rm eff},XX}=-2h^2s^2(K^{-1})_{SS}=\frac{6h^2s^2}{5q},
$$
so there is already a tadpole of order $h^3$ in the potential. The messenger block $\left(\begin{smallmatrix}gX&M\\M&0\end{smallmatrix}\right)$ supplies a positive restoring curvature. Require $g f\ll M^2$.

At $h=0$ the one-loop chiral Kähler term for the messenger matrix $\mathcal M$ is
$$
 -\frac{1}{32\pi^2}\operatorname{tr}\left[
 \mathcal M^\dagger\mathcal M\log(\mathcal M^\dagger\mathcal M/\mu^2)\right].
$$
For the two messenger eigenvalues $M^2e^{\pm 2z}$, $z=\operatorname{arsinh}(|gX|/(2M))$, expansion of this trace gives quartic term $g^4|X|^4/(6M^2)$ before its overall prefactor. The $X$ mass is therefore
$$
 m_X^2=\frac{g^4 |f|^2}{48\pi^2 M^2}[1+o(1)] .                  \tag{3}
$$
Here $o(1)$ denotes a joint perturbative and small-transmission regime, including the curvature hierarchy specified below. Taking $h$ small alone cannot suppress the relative higher-loop or matching error. This is a nonzero, exchange-even loop signal in the same vacuum. Equivalently the squared-mass splitting of the $P$ scalars relative to their common mass at the unshifted origin is $\pm g f$ to first order. The small displacement of $X$ can also mix the $P,Q_0$ levels at that order. Equation (3) does not assume that the diagonal splitting alone resolves all the physical poles.

At fixed deformation parameters the leading shift is $X_0\simeq-288\pi^2 h M^2/(5g^4 q)$. In addition to $g f/M^2\ll1$ take $g|X_0|/M\ll1$ and $h s/L\ll1$. Choose $h$ after these scales are fixed. At $h=0$, $X\to-X$, $P\to iP$, $Q_0\to-iQ_0$ forbids a kinetic term linear in $X$ in the $X$ metric. A weakly coupled messenger sector and bounded analytic matching at $\Lambda$ are assumed, with $g^4/(48\pi^2 M^2)$ larger than competing local curvatures. In the renormalizable theory $X$ decouples as $h,g\to0$. $h$-dependent couplings to the trace fields give parametrically higher corrections when $h$ is sufficiently small at fixed masses. The remaining fields have positive tree gaps, so a nearby exchange-preserving local minimum exists under these control assumptions.

**Vacuum caveat.** The charged branch is a local supersymmetry-breaking state. The origin of the complete theory is supersymmetric. The energy comparison, the supercurrent pole and spectral support below refer to perturbation theory around the local minimum, or to a stable state under an additional completion that preserves this branch. At nonzero tunnelling the literal infinite-time vacuum is different. The small-$h$ separation gives a parametrically long-lived regime under the usual barrier assumptions, but no decay exponent or exact stable broken ground state is established here. An unqualified nonperturbative massless pole of the absolute ground state cannot be inferred. No independently added FI term or hidden auxiliary vacuum energy has been used to lift that origin.

## 4. Two gluonic source tests with one normalization

Let $\tau_i=\log(\Lambda_i^5/\mu_0^5)$, the exponent five being $3N_c-N_f$. Vary the two microscopic holomorphic couplings independently and evaluate at equality. At fixed other electric sources the insertions are
$$
 \mathcal O_i=-\frac{\operatorname{tr}_{\rm fund}W_i^\alpha W_{i\alpha}}{16\pi^2},
 \qquad
 \mathcal O_\pm=\mathcal O_A\pm\mathcal O_B .
$$
This is the gauge-kinetic chiral operator and includes the required gaugino and auxiliary contributions in its highest component. A field-strength squared alone, with an independently chosen matter subtraction, has not been matched. Define $\Delta_g$ as the first positive invariant-mass support with nonzero weight of the centered highest components of $\mathcal O_-$ and its conjugate, under the stability qualification above. This uses the spectral criterion in [YM-gap, gluon trigger §§1,6](https://github.com/arivero/ym-gap/blob/8d7b39b38c9d981b76285a374a518e44193fc438/notes/gluon-trigger.md). It is a flavour-singlet, exchange-odd gauge-source edge. The even combination can have light Goldstino support. The whole theory in the broken description has zero gap.

At leading order in homogeneous matching the confined source is
$$
 \mathcal O_i\longmapsto
 \frac15\left(L S_iT_i+L_\Phi\operatorname{tr}Z_i\Phi_i+
                   \frac{4d}{\Lambda}\det\mathcal M_i\right).      \tag{4}
$$
This means differentiation in the dimension-one meson and baryon coordinates with the holomorphic scale included in their definition. Field redefinitions also give field equations and local contacts. In general the operator includes $-\bar D^2\partial_{\tau_i}K/4$, source-dependent wavefunction factors and thresholds. Equation (4) requires suppression or independent calibration of these corrections. It applies at leading order when the dimensionless matching constants at the strong scale are independent of a rescaling of $\Lambda$ and the residual running in the normalized fields gives small logarithmic derivatives. A nontrivial ultraviolet source dependence in those constants would be an extra physical input. This is precisely where [the earlier gauge-source test](https://github.com/arivero/dualsm/blob/9cd08166a558908289fb1da8a1906271873b9508/papers/GOLDSTINO-RESPONSE.md#2-a-metric-dependent-prediction-with-the-top-integrated-out) required control of the kinetic terms.

The gradient of the bracket in (4) on the trace pair is $(2pt,qs)^T=-K(t,s)^T$. Therefore the absolute overlap of the exchange-odd highest component onto the light odd field at $h=0$ is
$$
 \frac{\sqrt2}{5}\,m_-^2(t\cos\theta+s\sin\theta)>0 .            \tag{5}
$$
The second power of $m_-$ comes from the gradient and the auxiliary equation, one factor each. For sufficiently small transmission this overlap remains nonzero. Exchange parity excludes pure multi-Goldstino states identically. Every odd state requires at least one odd excitation. Assuming absence of lighter nonperturbative odd states and small pole shifts in the weak effective theory, the first odd edge is $m_-$ to leading order. A lighter odd fermion accompanied by soft Goldstinos can change the detailed nature of this edge once the small splitting is resolved. No pole saturation of the full interacting spectral density is needed.

In the same conventions (2) gives the spinor projection of the **sum** source on the shift direction,
$$
 r_{\psi\mathcal O_+}=\frac2{5\mathcal F}(2pt F_T+qs F_S)
 \simeq-\frac25\mathcal F.                                        \tag{6}
$$
This agrees with differentiating $V$ in the common holomorphic source at fixed conjugate sources and couplings, because $V$ scales as $|\Lambda|^4$ to this accuracy. The pole of the odd spinor vanishes by interchange. The equality uses a single broken current with $\langle0|J^\mu_\alpha|G\rangle=i\sqrt2\,\mathcal F(\sigma^\mu\bar u)_\alpha$ and no additional shift direction. It does not impose any nonzero projection of an individual baryon. The regular current term in [#16](https://github.com/arivero/dualsm/issues/16#issuecomment-7963913371) was never discarded.

## 5. Dimensionless calibration and independent predictions

Choose the upper trace mass as the sole unit of mass. Measure the normalized trace mixing angle from independent $T,S$ interpolators with their field metrics fixed. To leading order
$$
 \frac{p}{q}=\frac{2( m_-\cos^2\theta+m_+\sin^2\theta)}
 {3( m_-\sin^2\theta+m_+\cos^2\theta)},\quad
 5(m_+-m_-)^2\sin^2(2\theta)=4m_+m_- .
$$
The second relation determines $m_-/m_+$ from the mixing alone by the smaller root in $(0,1)$, with the branch $p\ll q$ fixing the small eigenvector convention. These are pole parameters of the weakly interacting effective theory. Higher threshold and matching shifts need a common prescription. The independent cubic coefficients are to be read from vertices in this normalized basis. Neither a neutron nor a Goldstino mass enters.

At leading order the ratios satisfy
$$
 \boxed{\quad
 \frac{m_B}{\Delta_g}=\frac{y}{2\gamma}\frac{q}{m_-}\sqrt{\frac{q}{p}},
 \qquad
 \frac{\sqrt{\mathcal F}}{\Delta_g}=\frac{\sqrt h}{\gamma}\frac{q}{m_-},
 \qquad
 \frac{\sqrt{\mathcal F}}{m_B}=\frac{2\sqrt h}{y}\sqrt{\frac p q} .
 \quad}                                                          \tag{7}
$$
In particular the latter ratio varies as $\sqrt h$ at small transmission with the neutral spectrum held fixed to leading order. One can hold the upper pole and its residue angle fixed under perturbations by adjusting the overall unit and the ratio $p/q$ away from degeneracy. No inferred value of the breaking scale follows from confinement alone. Independently fixing $h$ and the other indicated dimensionless couplings would convert (7) into a conditional prediction. Small transmission and $p/q\ll1$ naturally separate the symmetry-breaking scale from the baryon mass.

A charge-resolved check follows from the holomorphic auxiliary splitting. In the leading canonical action
$$
 m_{B,\pm}^2=m_B^2\pm\frac{|y F_T|}{2},\qquad
 \frac{m_{B,+}^2-m_{B,-}^2}{2m_B^2}
 =\frac{2h^2}{5\gamma y}\sqrt{\frac p q}
$$
to lowest order in transmission. Unknown Kähler curvature and radiative soft terms must be smaller than the splitting to use this as a mass-ordering test. The lighter scalar then carries the stable unit baryon number. The spinor at $m_B$ can decay to it and a soft Goldstino. Its resonance width vanishes as the sixth power of $h$ at fixed other scales by the two-body phase space and the squared soft transition. The baryon-number-one spinor spectral support can therefore begin below $m_B$ at the lighter scalar plus a Goldstino. Both masses have the same leading limit in (7). No stable physical neutron pole is claimed.

## 6. One coupling ratio from a long infrared interval

At a fixed weak matching fraction of $\Lambda$ suppose the meson-baryon vertex and the singlet cubic are nonzero, with inverse squared magnitudes subleading to $R=\log(1/\epsilon)$ as $R$ grows. Match $y$ at $m_B$ and $\gamma$ at the upper trace scale. Above $m_B$ the four baryons see all sixteen mesons. The adjoint flips have masses of order $L$, and $L/m_B$ vanishes as a positive power. Each baryon has four Yukawa partners and each meson one. The anomalous dimensions entering $16\pi^2\beta_y/y$ therefore sum to $(4+4+1)y^2$. The trace normalization $1/2$ in $m_B$ matters. The dimensionful flips insert powers of $L/E$ and the quartic determinant is irrelevant. Below $m_B$ the baryon contribution must stop. In particular its anomalous dimensions do not continue down to the lightest trace pole.

The singlet self-coupling $-\gamma S^3/3$ corresponds to the symmetric third derivative $-2\gamma$, which gives $16\pi^2\gamma_S=2\gamma^2$ and $16\pi^2\beta_\gamma=6\gamma^3$ when the portal couplings are negligible. $S$ remains active down to $m_+\sim 2q$. It has no marginal meson Yukawa. Its mixing with $T$ near this threshold is of order $L/q\to0$, and the light trace field below it has self-couplings suppressed by this mixing and $t/\Lambda$. Thus neither the baryon nor the flip threshold replaces $m_+$ in this logarithm. Take $\lambda^2 R,h^2 R\to0$ as a sufficient condition for negligible portal running. These assumptions can be met by inverse powers of $R$ for $\lambda$ and a sufficiently small $h$. Then $p\ll\lambda s$ remains possible.

Consequently the two running intervals are **unequal** but have fixed leading relative length.
$$
 \log(\Lambda/m_B)=3R/5+O(\log R),\qquad
 \log(\Lambda/m_+)=4R/5+O(\log R).
$$
Allowing ordinary wavefunction logarithms in $\epsilon,d$ changes only the subleading terms. With fixed weak initial couplings the leading solutions are
$$
 y^{-2}\sim\frac{18}{16\pi^2}\frac35 R,\qquad
 \gamma^{-2}\sim\frac{12}{16\pi^2}\frac45 R,\qquad
 \boxed{y/\gamma\ \longrightarrow\ 2\sqrt2/3.}                  \tag{8}
$$
This eliminates a dimensionless input from the baryon prediction at leading logarithmic order. Fixed initial values receive relative corrections of order $\log R/R$ in the perturbative model. Thresholds lifting any meson already above $m_B$, nonuniversal leading kinetic matching, comparable portal couplings, or a singlet cubic sent to zero too fast can invalidate (8).

There is no analogous attractive value of $h/\gamma$ on this controlled branch. The small stationary displacement in (2) already requires
$$
 h\ll L/s=\gamma\sqrt{p/q}.
$$
The right side is power suppressed in $\epsilon$. Ordinary marginal infrared running of a nonzero Yukawa only gives logarithms. A nonzero fixed ratio to a marginal coupling violates this hierarchy. For example $16\pi^2\,d\log h/d\log\mu\simeq g^2/2+4\gamma^2$ in the spectator limit, giving logarithmic running until one of the couplings ceases to be negligible. A power-suppressed input $h$ is technically possible because $X\to-X$, $P\to iP$, $Q_0\to-iQ_0$ is restored at zero. Its magnitude remains independent. A new selection mechanism or different vacuum would be needed for comparable scales with no such input.

## 7. A branch without a supersymmetric origin, at a price

The local character of (1) is important for a spectral question. Here is a different controlled matching which removes the supersymmetric origin. It spends an additional supersymmetric source, so it is a separate alternative to (7)–(8). Replace the trace-singlet and messenger part of (1) by
$$
 W_{\rm pin}=\sum_i\left[L S_i(T_i-v)+\frac{h'}{2} X T_i^2\right]
 +\frac g2 XP^2+M P Q_0 .
$$
Retain the determinant, adjoint flips and baryons. The constant $Lv$ is an independent singlet tadpole. The $XT^2$ operator is a higher-dimensional coupling to two electric bilinears. It can be generated with a massive auxiliary pair constrained by $D_i(\mu U_i-\ell T_i)$ and a vertex $XU_i^2$, keeping the resulting kinetic corrections. The effective coefficient scales as $\Lambda^2$ at fixed bare parameters. The independent messenger mass and cutoff need separate matching. This construction does not explain the extra dimensionful inputs.

For canonical kinetic terms put $t=L^2 v/(L^2+h'f)$, $f=h't^2$, with the unique positive solution. Assume $L^2>h'f$, $M^2>gf$. At every field value
$$
 V\ge L^2\sum_i|T_i-v|^2+M^2|P|^2+
             \left|\tfrac{h'}2\sum_i T_i^2+\tfrac g2P^2\right|^2 .
$$
Apply $|z|^2\ge 2f\,\mathrm{Re}\,z-f^2$ to the last term. The resulting strictly positive quadratic forms are minimized at $T_i=t$, $P=0$, saturating the inequality. Every other auxiliary cost vanishes at $\Phi_i=Z_i=B_i=\widetilde B_i=Q_0=0$,
$$
 L S_i=d t^3/\Lambda-h' Xt .
$$
Therefore $\mathcal F^2=f^2[1+2(h't/L)^2]$ is the global classical minimum in the canonical theory. The equations $T_i=v$, $P=0$ alone already obstruct a finite supersymmetric vacuum there.

Take $t^2/\Lambda\ll L\ll yt$, $h't\ll L$ and heavy adjoint flips. To leading order in these hierarchies the exchange-odd real and imaginary trace scalars have squared masses $L^2\pm h'f$ and the remaining odd trace states have mass $L$. For the separation of these particular poles to be resolved, corrections from the determinant, loops and kinetic terms must be smaller than the splitting. Otherwise use the common leading threshold $L$. At small $X$ and neglecting the determinant, the odd highest gauge insertion linearized in the odd trace fluctuation is proportional to
$$
 -\frac{\sqrt2\,t}{5}\big(L^2\,\delta\bar T_-+h'f\,\delta T_-\big).
$$
It therefore overlaps the lighter imaginary mode for $L^2>h'f$. The sum’s gauge-spinor Goldstino residue **vanishes** at this order. Holding $Lv$ fixed gives $Lt F_S+h't^2F_X=0$ in each copy. Indeed $L\propto\Lambda$ and $h'\propto\Lambda^2$ then imply $t\propto\Lambda^{-1}$ and $f$ independent of $\Lambda$. This directly distinguishes the dimensionful-source branch from (6). With $\Delta_g^2\simeq L^2-h'f$ the two ratios are $yt/(2\Delta_g)$ and $\sqrt{h'}t[1+2(h't/L)^2]^{1/4}/\Delta_g$. There is no tree baryon splitting from $F_T$ at this stationary point. The messenger loop stabilizes the flat direction near the origin in the same perturbative regime, with the normalization correction from mixing with $S_+$. Global canonical tree stability does not establish a uniform lower bound for an unknown Kähler metric at arbitrarily large fields or exclude a lower quantum branch. The extra source and the actual gauge-source matching remain the price of this variant.

## 8. Pion and current scope

The baryon doublets and neutral singlets of (1) do not provide a pion or charged lepton. The pion width requires a separate set of physical states. To couple to the [independent lepton-parity test](PARITY-PORTAL.md), keep the exact interchange, take ordinary leptons odd under the additional non-R parity, and use only parity-even interactions. The true Goldstino is even. The one-pion transition then vanishes by that selection rule, while (3) and (6) survive. A coupled sector with nonzero induced auxiliary expectation values changes the total $\mathcal F$ and must be included in the Ward normalization. Additional strong sectors would require their own scale matching. Neither the independent portal nor this argument identifies a QCD pion superpartner.
