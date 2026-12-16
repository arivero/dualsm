# Which gauge source creates the Goldstino?

**Research note · GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](GOLDSTINO-RESPONSE.pdf) · [Checks](../scripts/goldstino_response.py) · [Magnetic proposal](https://github.com/arivero/dualsm/issues/21) · [Weak sources](https://github.com/arivero/dualsm/issues/22)

With four surviving magnetic doublets one can calculate the Goldstino amplitude of a specified **electric gauge-kinetic insertion** by differentiating the vacuum energy. The calculation distinguishes the gauge term from the full anomaly multiplet. It also exposes a missing dimensionful normalization in the earlier estimate. An independent pion decay test strongly limits the possibility that the same breaking at a hadronic scale gives a charged pion and a muon an unsuppressed Goldstino coupling.

## 1. The source and its normalization

Use rigid supersymmetry in a stationary translation-invariant vacuum. Let the breaking order parameter be $F>0$ with energy density $V=F^2$ in rigid-algebra normalization. Take a single normalized Goldstino direction, with phase fixed by its shift $\delta G=\sqrt2 F\epsilon+\cdots$. For a chiral insertion $O=o+\sqrt2\theta\psi_O+\theta^2 F_O$, write $r_O$ for the coefficient of $G$ in its spinor at the pole. Assume the broken-current Ward identity is saturated at zero momentum by that pole, with no extra singular longitudinal contribution. Then

$$
 r_O F=\langle F_O\rangle,\qquad
 r_{O_t}=-\frac{\partial_t V}{F},\qquad
 O_t=\partial_t W-\tfrac14\bar D^2\partial_t K+\cdots .
 \tag{1}
$$

The first equality follows by varying $\psi_O$ in the vacuum. Equivalently contract the current–spinor correlator with the momentum and use the shift to normalize the massless contribution to the contact. With several massless spinors this fixes the projection onto the shift direction. For the second equality promote a dimensionless parameter $t$ to a chiral source. Hold its conjugate and all other independent ultraviolet sources fixed. Differentiate the stationary vacuum functional with action density $-V$. The chiral insertion gives its top component, including the displayed projection of the kinetic terms and any further matched terms. Equation (1) assumes the vacuum energy counterterm and source contacts are fixed by the same supersymmetric prescription. Spectral pole weights use $|r_O|^2$.

For comparison, [Komargodski and Seiberg (2.3), (2.14)–(2.19)](https://arxiv.org/pdf/0907.2441#page=6) fix the magnitude $8F/3$ for the spinor of the full Ferrara–Zumino field $X$ in this component normalization. The superpotential and matter improvements in [Yonekura (20)–(24)](https://arxiv.org/pdf/1004.1296#page=6) matter. Their redistribution by the Konishi equation precludes reading off a separate gauge overlap from the anomaly coefficient.

Fix $t=\log(\Lambda_{e6}^3/\mu_0^3)$, $\Lambda_{e6}^3=\mu_0^3\exp(-8\pi^2/g_h^2)$ including the holomorphic theta angle in $1/g_h^2$. With the Wilsonian term $W^{a\alpha}W^a_\alpha/(4g_h^2)$, as in [Yonekura (65)](https://arxiv.org/pdf/1004.1296#page=19), take $\operatorname{tr}_f T^aT^b=\delta^{ab}/2$. At the microscopic scale with other bare terms held fixed,

$$
 O_t=-\frac{\operatorname{tr}_f W^\alpha W_\alpha}{16\pi^2},
 \qquad
 r_{\operatorname{tr}_f W^2}=16\pi^2\,\frac{\partial_t V}{F}.
 \tag{2}
$$

Changing the definition of the trace changes this number. For example $2\pi i\tau S$ with $S=-\operatorname{Tr}W^2/(32\pi^2)$ as in [Cachazo et al. (5.15)](https://arxiv.org/pdf/hep-th/0211170#page=49) assigns twice that amplitude to their trace in the corresponding source convention. These are holomorphic source insertions. Canonical component fields at another scale require operator matching.

## 2. A metric-dependent prediction with the top integrated out

Use precisely the rank $(2,1)$ deformation of [issue 21](https://github.com/arivero/dualsm/issues/21). The top sets a threshold and is absent as a constituent. The active electric flavors are $u,c,d,s,b$. At fixed magnetic matching parameter $\mu$,

$$
 \Lambda_{e5}^4=m_t\Lambda_{e6}^3,\qquad
 \Lambda_{m5}=\mu^5/\Lambda_{e5}^4,\qquad
 C_5^2=-\Lambda_{e5}^4/\mu^2 .
$$

Indeed the two untilded minors $uds,cbs$ give complementary pairs $cb,ud$, the tilded $uds$ removes the tilded $cb$. This leaves $q_s,\tilde q_u,\tilde q_d,\tilde q_s$. For the underlying duality see [Intriligator and Seiberg (5.6), (5.10)–(5.14)](https://arxiv.org/pdf/hep-th/9509066#page=22). Assume the other singlets and spectator have been eliminated with no further holomorphic threshold, and the quantum constraint description applies. Set $x_j=q_s\cdot\tilde q_j$, $y_j=\epsilon_{jkl}\tilde q_k\cdot\tilde q_l/2$. In the stated orientation

$$
 \begin{aligned}
 \sum_j x_j y_j&=P=\Lambda_{m5}C_5^3 h_1 h_2\tilde h,\\
 W&=\sum_j\left[\mathcal M_{sj}x_j/\mu+
                      \eta_j C_5 Y_j y_j/M_{\ast}\right],\\
 \sum_j W_{\mathcal M_{sj}}W_{Y_j}/\eta_j
    &= C_5 P/(\mu M_{\ast})=h_1h_2\tilde h\,m_t\Lambda_{e6}^3/M_{\ast}=T .
 \end{aligned}
 \tag{3}
$$

Here $\mathcal M=PC$ in the electric notation for a quark bilinear, of dimension **two**, and $Y_j$ has dimension one. In particular $T$ has dimension **three**. This corrects [the earlier normalization](https://github.com/arivero/ym-gap/blob/5741d78e8af8a072347e1ecb2409ac2c23840adc/notes/gluon-cause.md#8-five-flavors-and-the-heavy-top). A dimension-one meson would require a rescaled coupling in (3).

Take constant positive singlet metric entries $Z_{Mj},Z_{Yj}$ with dimensions $-2,0$. Assume the singlet block decouples in the metric, all other auxiliary costs can vanish there and the chosen vacuum is stable. For the constrained leading potential,

$$
 V_{\min}=2\min_j\frac{|\eta_j T|}{\sqrt{Z_{Mj}Z_{Yj}}}.
 \tag{4}
$$

Divide each pair of derivatives by the corresponding square roots. The sum of squared moduli bounds twice the sum of absolute products, then use (3). Equality uses a minimizing pair with equal normalized magnitudes, their phase fixed by the constraint. With a unique minimum only that pair is active. It must be neutral to preserve electromagnetism. The canonical unequal-coupling minimization is known, see [Babu, Schmitz and Yanagida (11)–(13) and footnote 5](https://arxiv.org/pdf/1507.04467#page=6), building on [Intriligator and Thomas (2.1)–(2.4)](https://arxiv.org/pdf/hep-th/9603158#page=3). Equation (4) retains the dimensionful factor in the electric variables.

**Mixing in the singlet metric.** Choose any constant mass $L$ and use dimension-one coordinates $\mathcal M/L,Y$. Collect the six holomorphic derivatives in $f$. Write the singlet cost as $f^\dagger K^{-1}f$ in the derivative convention, and $f^t D f=LT$ with symmetric off-diagonal entries $1/(2\eta_j)$. For otherwise unrestricted derivatives obeying this constraint the exact minimum is

$$
 V_{\min}=\frac{|LT|}{\sigma_{\max}((K^{1/2})^t D K^{1/2})}.
 \tag{5}
$$

Indeed insert $f=K^{1/2}z$. The largest singular value bounds the symmetric form by that value times $z^\dagger z$. A unit Takagi vector with adjusted phase attains it. Equivalently maximize the real part of the symmetric quadratic form on the unit sphere after a phase rotation. Its stationarity equation is $A z=\sigma\bar z$ for symmetric $A$, which gives the singular values by squaring. The arbitrary $L$ cancels when the metric is transformed with the coordinates. Extra constraints, field-dependent metric, other light fields and nonzero gauge auxiliary terms can change the minimum. The inequality still bounds the singlet cost pointwise with the appropriate metric. If other derivatives can adjust, minimize the full positive form over them first.

For a fixed diagonal branch let $Z=Z_{Mj}Z_{Yj}$. With fixed electric sources (1) gives

$$
 r_{O_t}=-\frac F2(1-\partial_t\log Z),\qquad
 r_{\operatorname{tr}_f W^2}=8\pi^2 F(1-\partial_t\log Z).
 \tag{6}
$$

This is a derivative along the matched branch, with $\partial_t\log |T|=1/2$. In particular the constant-metric result has a **nonzero** electric gauge spinor pole. A change in the metric response can even erase this particular pole. For (5) replace $\partial_t\log Z/2$ by the logarithmic derivative of its largest singular value on a differentiable branch. The full anomaly pole remains. For a real top variation with other high inputs fixed,

$$
 \frac{d\log\sqrt F}{d\log |m_t|}=\frac14-\frac18
         \frac{d\log Z}{d\log |m_t|}.
 \tag{7}
$$

For instance $Z_M\propto|\Lambda_{e5}|^{-2}$ with $Z_Y$ fixed gives $5/16$ in place of $1/4$. Holding $\Lambda_{e5}$ fixed removes the explicit top power. A threshold fit alone cannot choose between these experiments.

The electric derivative has $\partial_t\log\Lambda_{m5}=-1$ and $\partial_t\log C_5=1/2$. Thus $\partial_t\log P=1/2$ and the remaining $1/2$ comes from the $Y$ coupling. Carrying over just the sign reversal of the gauge insertion in the undeformed duality (discussion following (5.6)) would miss four source variations. This argument identifies no magnetic vector with an electric gluon.

**Finite multiplier check.** With canonical dimension-one fields take a single pair and $W=a A x+b B y+\kappa U(xy-P')$, where $P'$ has dimension two. Set the singlets and $U$ to zero in minimizing the other auxiliary squares. At fixed $p=xy$ the remaining minimum is $2|abp|+|\kappa|^2|p-P'|^2$. For $|P'|>|ab|/|\kappa|^2$ this gives

$$
 p=P'\left(1-\frac{|ab|}{|\kappa|^2|P'|}\right),\quad
 V=2|abP'|-|ab|^2/|\kappa|^2 .
$$

For $t'=\log(P'/L^2)$ the operator is $-\kappa P'U$ with top expectation $-|abP'|$ even as $F_U\to0$. This independently tests the residue prescription in the constraint limit. Compare [Domcke et al. (13), (23)–(24)](https://arxiv.org/pdf/1410.4641#page=11). It does not derive the glueball kinetic term of the strongly coupled theory.

There is an additional consequence of the proposed selection rule. The exact continuous flavor charge in issue 21 assigns $(5,5,-1)$ to $\mathcal M_{su},\mathcal M_{sd},\mathcal M_{ss}$ and the opposite to their $Y$ partners. The mesons $x_j$ have the opposite charges to $\mathcal M_{sj}$, and $y_j$ the reverse. Either neutral minimizing pair breaks that global symmetry in a selected infinite-volume vacuum. If exact and ungauged it supplies a Goldstone channel too. Explicit flavor breaking or gauging changes this conclusion. A lone Goldstino effective theory cannot simply be presumed.

## 3. A lepton measurement independent of the anomaly

The [two-leg free current](https://github.com/arivero/ym-gap/blob/585c5c3a1d14b89c53845fa6f1e485fb4cf8c577/notes/crossed-threshold.md) shows that the two transitions are compatible with one explicitly broken local charge. In [issue 22](https://github.com/arivero/dualsm/issues/22) the scalar sources $S_i$ are $u_R^c Q_1$, $u_R^c Q_2$ and $(\bar d_L,-\bar u_L)b_R$. With $Q_1=(u_L,d_L)$ and $Q_2=(c_L,s_L)$ these have weak hypercharge $-1/2$. The weak action in the third row is on the antiquark. Let $L_j$ be an independent light lepton doublet. A neutral term in the effective divergence is

$$
 d_\alpha=\sum_{ij}c_{ij} S_i^\dagger L_{j\alpha}+\cdots .
 \tag{8}
$$

With $S$ annihilating the negative meson and $L$ annihilating the lepton, the lowering action uses the adjoint $L^\dagger S$. The charged part of the first row has the pion pole of $\bar u_R d_L$. Its magnitude in the parity-invariant strong theory is $f_\pi^{\rm cc}m_\pi^2/[2(m_u+m_d)]$ by the axial identity and the chiral projector. The quark masses and density must be matched in the same scheme. See [González-Alonso and Martin Camalich (9)–(11)](https://arxiv.org/pdf/1605.07114#page=6) and [the Wilson current normalization audit](https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/docs/mass-current-normalization.md). In the decoupled pole approximation multiply this residue by $c_{1\mu}$ and the lepton wavefunction. For example, with relativistic normalization and a reduced rest form factor $\langle\mu|J^0|\pi\rangle=A u$, (8) alone must give

$$
 |c_{1\mu}|\,\frac{f_\pi^{\rm cc}m_\pi^2}{2(m_u+m_d)}|Z_\mu| =
 |m_\pi-m_\mu|\,|A|.
$$

Here $Z_\mu$ is the matched spinor amplitude in that same projection. An elementary lepton cannot be replaced by a five-quark word with $B=-1$ under exact separate $B,L$. No choice of its orbital labels changes this. With mixing only, for one heavy direction $b$ and one lepton $L$, diagonalize the common-charge mass matrix by an angle $\theta$. A source coupling only to $b$ has light residue fraction $\sin^2\theta$. If only the heavy diagonal mass depends on the matched strong coupling, the light mass response is $\sin^2\theta$ times that derivative. The [local selection rule](https://github.com/arivero/ym-gap/blob/585c5c3a1d14b89c53845fa6f1e485fb4cf8c577/notes/gluon-threshold.md) then requires a gluonic edge at most $2m_\mu$ for any nonzero response. An unchanged two-pion edge and mass transmission by this portal are incompatible. A second varying entry can cancel the response. A portal also needs the independent [crossed proton test](https://github.com/arivero/ym-gap/blob/585c5c3a1d14b89c53845fa6f1e485fb4cf8c577/notes/fourth-color.md#7-a-price-for-a-physical-baryonlepton-amplitude).

For a canonical elementary chiral doublet the charged projector $-c S^\dagger H H^\dagger S$ with $\langle H\rangle=(0,v/\sqrt2)$ and inert Higgs spurion produces the variation of a charged mass shift $cv^2/2$. Here $S$ has dimension one. In (8) it has dimension three, and $c_{ij}$ is dimensionless. Standard charged-current pion decay by itself determines no such odd-current coefficient. The magnetic charge assignment of issue 21 also differs from ordinary $B-L$. For example, three ordinary left quark weak doublets have total hypercharge $1/2$ and cannot form an invariant cubic. An electroweak embedding of those untilded sources would need extra fields or spurions.

### Can a spontaneously broken sector furnish the light endpoint?

There is a direct normalization test. Assume a distinct effectively massless neutral Goldstino, one chiral on-shell coupling $g_\pi\pi^+G\mu+{\rm h.c.}$, and the low-energy relation $|g_\pi|=|A_G|(m_\pi^2-m_\mu^2)/F$. The factor $A_G$ includes the partner projection and any on-shell form factor. This extrapolates the usual Goldberger–Treiman coupling [Lee (2)](https://arxiv.org/pdf/hep-ph/9812451#page=3) to a composite transition. Unit $A_G$ is a hypothesis. The spin sum gives $|g_\pi|^2(m_\pi^2-m_\mu^2)$. Two-body phase space gives

$$
 \Gamma_G=\frac{|g_\pi|^2 m_\pi}{16\pi}
                 (1-m_\mu^2/m_\pi^2)^2\le\hbar/\tau_\pi .
 \tag{9}
$$

Using [the pion mass and lifetime, pp. 1, 3](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf) and [the muon mass](https://pdg.lbl.gov/2026/listings/rpp2026-list-muon.pdf), $139.57039$ and $105.6583755$ MeV and $26.033$ ns, even assigning the entire central width to this mode gives

$$
 |g_\pi|\le 2.236\times10^{-7},\quad
 \sqrt F\ge192.8\sqrt{|A_G|}\ {\rm GeV},\quad
 |A_G|\le1.08\times10^{-6}\quad (\sqrt F=0.2\ {\rm GeV}).
 \tag{10}
$$

This is one necessary inequality using central inputs. No confidence level or subtraction of the ordinary weak channel is assumed. The massless Goldstino of an exact global symmetry cannot be an extra unsuppressed hadronic-scale partner in that decay. If it is identified with a neutrino, amplitudes into the same final state must be combined and matched to the common weak current. Independent light-particle contact amplitudes are discussed in [Li, Ma and Schmidt, (3.16)](https://arxiv.org/pdf/2007.15408#page=11). Closing the channel kinematically requires a mass at least $33.912$ MeV and a deformation of the exact massless theory.

**Decision.** A positive hard gap in the full anomaly channel is impossible on the exact broken branch. For the electric gauge insertion alone the decisive quantity is (6), and it can differ from the anomaly result. The gapless channel need not be visible in ordinary hadronic probes if their overlap vanishes. A sector with unsuppressed pion coupling fails (10) at a hadronic breaking scale. Sequestering, a suppressed form factor or explicit lifting remain possible, with weak and baryonic residues still to be determined. The rank of the translation response on independent probes in [issue 20](https://github.com/arivero/dualsm/issues/20) remains open.
