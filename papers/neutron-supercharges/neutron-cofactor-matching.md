# From two squarks and a quark to a neutron pole

[Two supercharges and the neutron pole](README.md) · Supplement on cofactor matching

In the [two-charge model, §§2–3](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/two-weight-chain/README.md#L20-L89), both charges act on states of a fully Higgsed gauge theory. Here we study the same field content with unbroken colour and heavy superpartners. We match two variations of one scalar operator onto the two chiral neutron sources of ordinary QCD. Majorana gluino exchange converts both scalar legs into quarks.

A flavour perturbation of a chiral baryon tests that matching. When gluino exchange dominates, the two chiralities give the same ratio of residues. This ratio determines a combination of heavy masses. A common-mass assumption then relates it to the response of the nucleon mass to that threshold. The absolute mass still requires QCD dynamics.

## 1. Fields and charges

Write $\phi_i,\psi_i$ for the scalar and left-handed spinor of $Q_i$ and $\widetilde\phi_i,\widetilde\psi_i$ for those of $\widetilde Q_i$. A Dirac quark has components $q_{iL}=\psi_i$ and $q_{iR}=\bar{\widetilde\psi}_i$. Choose the first three columns as

$$
 (1,2,3)=(s,u,d),\qquad Q_{\rm em}(Q_i)=(-1,2,-1)/3,\qquad
 Q_{\rm em}(\widetilde Q_i)=-Q_{\rm em}(Q_i).
$$

This gives charges $0,-1$ for $\widetilde Q_1 Q_3,\widetilde Q_2 Q_3$. The flavour generator has opposite signs on the columns of $q$ and the rows of $\widetilde q$. The first meson carries strangeness. Identifying this triplet with QCD quarks and the parent gauge group with colour is an additional physical hypothesis. The doublet of the original model is vectorlike. Matching the measured chiral weak current remains open.

The vector number $B_v=N/3$ assigns $+1/3,-1/3$ to $Q,\widetilde Q$. The QCD vacuum preserves it. The original Higgs branch breaks it through $\langle\det\phi_{123}\rangle=v_H^3$. The original $B=(r+t)/2$ is a distinct R charge. The masses $\widetilde Q m Q$ break that $B$, and the adjoint mass breaks $L=(t-r)/2$. No continuity of the poles, vacuum or two conserved currents has been established.

Take $\epsilon_{123}=+1$ and fix the phases by

$$
 [Q_B,\phi]=\sqrt2\psi,\quad [Q_B,\widetilde\phi]=\sqrt2\widetilde\psi,
 \quad [Q_L,\phi^\dagger]=\sqrt2\widetilde\psi,\quad
 [Q_L,\widetilde\phi^\dagger]=-\sqrt2\psi .
$$

Hermitian conjugation of the commutator changes the sign, giving $[\bar Q_B,\widetilde\phi^\dagger]=-\sqrt2\bar{\widetilde\psi}$ and $[\bar Q_L,\phi]=-\sqrt2\bar{\widetilde\psi}$. The left-handed charges annihilate the other scalar orientations. Consider the nonchiral scalar

$$
 H=\epsilon_{abc}\phi_u^a\phi_d^b\widetilde\phi_d^{\dagger c},\qquad
 A_L=-[Q_L,H]/\sqrt2,\qquad A_R=-[\bar Q_B,H]/\sqrt2,
 \qquad A_Y=\epsilon_{abc}\phi_u^a\phi_d^b q_{dY}^c. \tag{1}
$$

The $(B,L)$ weights of $H,A_L,A_R$ are $(-1,-1),(-1,0),(0,-1)$, respectively. All carry $B_v=+1$. The source $A_L$ is entry $13$ of $\mathcal B^c$ before normalization by the Higgs expectation value. Positive **original** $B$ in the Higgsed theory requires conjugating the transposed entry. Its underlying flavours are $ssu$ in the new assignment. Conjugation and redefining baryon number thus give distinct operators.

Use the local variations of the undeformed parent as sources, with the unit coefficients in (1) fixed at matching. Soft masses break the symmetries. Inserting a parent current in the deformed theory requires the divergence from each breaking term and the contacts at the other insertions. Equation (1) alone cannot normalize the current.

## 2. Adjoint fermion exchange

Work at the colour-symmetric origin with $m_{\widetilde q},|M_3|,|m_\chi|\gg\Lambda_{\rm QCD}$, weak coupling at the thresholds, positive flavour-diagonal scalar masses and initially no left–right mixing. Drop external momenta, light masses and isospin breaking in the leading coefficient. Switch off electroweak couplings and take any additional coloured matter to be heavy. We include the gluino $\lambda$ and, for finite chiral adjoint mass, its fermion $\chi$. Exclude a Dirac mass between the two. For canonical components the interaction is

$$
 \begin{split}
 {\cal L}&\supset-\tfrac12 M_3\lambda^A\lambda^A
             -\sqrt2g_s\phi_i^\dagger T^A\psi_i\lambda^A+\mathrm{h.c.},\\
 W&\supset \tfrac12 m_\chi\Phi^A\Phi^A+
       \sqrt2 y\,\widetilde Q_i T^A Q_i\Phi^A,\qquad
 \operatorname{tr}T^A T^B=\tfrac12\delta^{AB}.
 \end{split} \tag{2}
$$

The parent fixes $y=g_s$ where $\mathcal N=2$ is imposed. With $\Phi=\Phi^A T^A$ and the superpotential mass written as $\mu_A\operatorname{tr}\Phi^2/2$, the canonical coefficient in (2) is $m_\chi=\mu_A/2$. Integrating out the adjoint gives $-y^2[\operatorname{tr}\widehat M^2-(\operatorname{tr}\widehat M)^2/3]/(2m_\chi)$, where $\widehat M=\widetilde Q Q$. Widely separated thresholds also require running this operator.

The gluino dressing follows the calculation of [Babu and Barr, Eq. (14)](https://arxiv.org/pdf/hep-ph/9506261#page=10). [Harnik et al., Appendix A](https://arxiv.org/pdf/hep-ph/0404260#page=9) explain the cancellation among three pairings of a complete interaction. Here the insertion is one specified source. The interaction preserves $B_v$.

In the Weyl basis let $C=i\gamma^2\gamma^0=\mathrm{diag}(e,-e)$ with $e=i\sigma^2$ and define

$$
 O_{XY}=\epsilon_{abc}(u^{aT}C P_X d^b)P_Y d^c,\qquad X,Y=L,R.
$$

The colour factor is

$$
 \epsilon_{abc}\sum_A(T^A)^a{}_{i}(T^A)^b{}_{j}
 =\tfrac12(\epsilon_{jic}-\epsilon_{ijc}/3)
 =-\tfrac23\epsilon_{ijc}.
$$

To check the relative sign, use $\psi\lambda=-\psi^T e\lambda$ and $\bar\psi\bar\lambda=\bar\psi^T e\bar\lambda$. Completing the square in the gluino mass gives $+g_s^2(\phi^\dagger T^A\psi)^2/M_3$ in Weyl contractions. For $\bar\chi$ the conjugate interaction gives $+y^{*2}(\phi^\dagger T^A\bar{\widetilde\psi})^2/m_\chi^*$ with the colour contraction of the conjugate Yukawa. Both products acquire the same minus sign on passing to $C P_L,C P_R$. The cross term in $ud$ supplies a factor of two. At loop momentum $t=k_E^2$ replace $1/M_3,1/m_\chi^*$ by $M_3^*/(t+|M_3|^2),m_\chi/(t+|m_\chi|^2)$. A common source phase changes both coefficients together.

Let $a=m_{\widetilde u_L}^2$, $b=m_{\widetilde d_L}^2$. Separating the angular factor from $I$ gives the one-loop result

$$
 \begin{split}
 I(a,b,c)&=\int_0^\infty\frac{t\,dt}{(t+a)(t+b)(t+c)}
 =\sum_{\rm cyc}\frac{a\ln(a/\nu^2)}{(a-b)(a-c)},\\
 C_g(a,b)&=\frac{4g_s^2}{3(16\pi^2)}M_3^* I(a,b,|M_3|^2),\\
 C_\chi(a,b)&=\frac{4y^{*2}}{3(16\pi^2)}m_\chi I(a,b,|m_\chi|^2),\\
 A_Y&\longrightarrow C_g\,O_{LY}+ C_\chi\,O_{RY}.
 \end{split} \tag{3}
$$

The coefficients $C_g,C_\chi$ have dimension $-1$. The second diagram uses two conjugate vertices $\phi^\dagger\bar{\widetilde\psi}\bar\chi$. Equation (2) has no mixed $\lambda\bar\chi$ propagator. The spectator retains its colour and spin. The degenerate limits are

$$
 I(a,a,c)=\frac{a-c+c\ln(c/a)}{(a-c)^2},\qquad
 I(a,a,a)=\frac{1}{2a}.
$$

Use $T_g=|M_3|$ for the gluino mass. The weighted threshold $T$ of the main article obeys $T^4=r T_g^4$ for a common squark mass squared $rT_g^2$. For $a=b=T_g^2$ one obtains $|C_g|=\alpha_s/(6\pi T_g)$. For $|m_\chi|^2\gg a=b$ the adjoint coefficient behaves as $C_\chi\propto [\ln(|m_\chi|^2/a)-1]/m_\chi^*$. A pure Dirac mass with vanishing Majorana masses removes the same-chirality contractions in (3). A light gluino at $M_3=0$ must remain in the effective theory.

**Identical down quarks.** The contraction of two spinors of equal chirality is symmetric under exchange of the Grassmann fields together with their colour indices. Hence $\epsilon_{abc}(d^{bT}C P_Xd^c)=0$. In $O_{LL}$ the colour projection leaves the $d$ pair symmetric in spin. Coupling it to $u$ allows total spin $1/2$. Both external contractions of the identical quarks are already in the local operator. There is no further factor of two. In the variation of $\epsilon Q_u Q_d Q_d$ the two nonzero terms cancel at the source, as the chiral product vanishes identically. In (1) the third scalar is $\widetilde\phi_d^\dagger$ and the specified variation leaves only one term. Equal scalar masses alone cannot cancel (3).

**R charges.** For $R(\phi)=0$, $R(\widetilde\phi)=2$, $R(\lambda)=1$, $R(\chi)=-1$, both $A_Y$ have weight $-1$. Each physical quark chirality has weight $-1$, giving $R(O_{XY})=-3$. The sources $M_3^*$ and $m_\chi$ carry precisely the missing $+2$. With four active flavours, removing the adjoint and the Majorana mass would leave a discrete $\mathbb Z_6^R$ forbidding this conversion. The choice $R=B_v-L_{\rm lep}$ on quarks, with scalar weights $4/3,2/3$, shifts both sides of (3) by the same vector charge and preserves the difference of two. The Majorana mass breaks that R symmetry and preserves $B_v$.

## 3. The flavour probe of the chiral baryon

Start from $\mathcal B=\epsilon\phi_u\phi_d\phi_s$. Fix the operators at $D=0$ and perturb the potential by

$$
 \delta V=D J_{sd}+D^*J_{sd}^\dagger,\qquad
 J_{sd}=\phi_s^\dagger\phi_d-\widetilde\phi_d^\dagger\widetilde\phi_s .
$$

Differentiate with respect to the dimension-two parameter $D$ at fixed $D^*$. A real variation adds the opposite orientation, which does not contribute to $udd$ in the diagonal basis. The normalized descendants are $\Upsilon_L=[Q_B,\mathcal B]/\sqrt2$ and $\Upsilon_R=-[\bar Q_L,\mathcal B]/\sqrt2$, or

$$
 \Upsilon_Y=\epsilon_{abc}
 \left(q_{uY}^a\phi_d^b\phi_s^c+
       \phi_u^a q_{dY}^b\phi_s^c+
       \phi_u^a\phi_d^b q_{sY}^c\right).
$$

Write $s_m=m_{\widetilde s_L}^2$. The $sd$ entry of the inverse propagator changes by $+D$, so the derivative of the propagator is $-1/[(t+s_m)(t+b)]$. In the first summand two $d$ fields of equal chirality contract with $\epsilon$, giving zero. In the second, exchanging indices $b,c$ to restore the spectator to position $c$ gives another minus sign. The third term has no strange scalar leg. For each exchanged fermion of squared mass $c$, the coefficient at zero transfer is

$$
 \begin{split}
 J(a,b,s_m,c)&=\int_0^\infty\frac{t\,dt}{(t+a)(t+b)(t+s_m)(t+c)}
     =\frac{I(a,b,c)-I(a,s_m,c)}{s_m-b},\\
 R_c&=\frac{J(a,b,s_m,c)}{I(a,b,c)},\\
 \left.\partial_D\Upsilon_Y\right|_{udd}
 &\rightsquigarrow C_g R_{|M_3|^2} O_{LY}+ C_\chi R_{|m_\chi|^2} O_{RY}.
 \end{split} \tag{4}
$$

The last line denotes the derivative of an amplitude at fixed source. The Euclidean action insertion is $-\int d^4x\,J_{sd}(x)$. The coefficient $R_c$ is a positive average of $1/(t+s_m)$, so $0<R_c<1/s_m$. At $s_m=b$ use $J=-\partial_b I$ holding the other masses fixed. At $a=b=s_m=c=T_g^2$,

$$
 J=\frac1{6T_g^4},\qquad R_c=\frac1{3T_g^2}. \tag{5}
$$

**Which derivative is measured?** Varying the full product $\mathcal B J_{sd}$ by supersymmetry adds $\mathcal B\,\delta J_{sd}$. For both normalized variations defining $\Upsilon_Y$, $\delta J_{sd}$ contains $\phi_s^\dagger q_{dY}$ with coefficient $+1$. Its other term contains $\widetilde\phi_d^\dagger$ and has no contraction with a scalar of $\mathcal B$ in the diagonal model. Contracting $\phi_s$ with $\phi_s^\dagger$ leaves $A_Y$. At zero transfer and leading order in soft momenta this gives $-C_X/s_m$ for each structure in (3), with the same Euclidean insertion sign. The full variation therefore gives $R_c-1/s_m$, or $-2/(3T_g^2)$ in (5). This short-range contraction is local at leading order in the momentum expansion. The full Ward identity also varies the masses and external operators. The fixed-source measurement in (4) omits this second term.

**Mixing and local terms.** The minimal theory has no elementary colour singlet with $B_v=1$. The lowest engineering dimension of an invariant spinor is $7/2$, for two scalars and a fermion. For a scalar it is three. The integrated product $\int J_{sd}\Upsilon_Y$ has dimension $3/2$. There is no ultraviolet spinor of that dimension and charge, so no power subtraction into a lepton or gluino is needed. A magnetic description can have dimension-$3/2$ baryon singlets. Their overlap with electric sources requires matching. In QCD the minimum dimension is $9/2$ for the three-quark spinor. Operators of the same dimension and charges require a fixed renormalized basis. A deliberately $D$-dependent source such as $\Upsilon_Y+\xi D A_Y/T_g^2$ would shift the ratio freely. The prescription varies the action while keeping the ultraviolet insertions fixed.

Converting $\psi_s\to\psi_d$ in the third summand by a self-energy with a $D$ insertion costs one loop in addition to the dressing of $\phi_u\phi_d$. Kinetic mixing is of order $g_s^2D/(16\pi^2 T_g^2)$ for comparable masses. It does not compete at the order of (4) for nondegenerate external flavours and diagonal direct quark masses. Degenerate external states require a correlator matrix.

## 4. Matching the QCD pole

With exact isospin and zero strong angle, the rotation $u\mapsto d,\ d\mapsto-u$ leaves the colour and spin contraction invariant and replaces the last $u$ of the proton by $d$. Choose the neutron phase by this rotation. For $\langle0|O_{XY}|n\rangle=f_{XY}P_Y u_n$,

$$
 \begin{pmatrix}f_{LL}&f_{LR}\\ f_{RL}&f_{RR}\end{pmatrix}
 =\begin{pmatrix}\beta&-\alpha\\\alpha&-\beta\end{pmatrix}.
$$

The second column follows from $\gamma^{0T}C=-C\gamma^0$ and positive nucleon parity. See the parity combinations in [Yoo et al., Eqs. (16)–(18)](https://arxiv.org/pdf/2111.01608#page=5). A right-handed spectator requires $P_R$. [Table IX and the accompanying text](https://arxiv.org/pdf/2111.01608#page=25) give, in $\overline{\rm MS}$ at $2$ GeV with four active flavours in the conversion,

$$
 \alpha=-0.01257(111)(151)\ {\rm GeV}^3,\qquad
 \beta=+0.01269(107)(152)\ {\rm GeV}^3 .
$$

The first errors are statistical. The second use the authors’ prescription, the difference between the continuum and finer-lattice results. We make no assumption of independence between the two channels. These are vacuum overlaps from QCD with $2+1$ dynamical flavours and no QED. The transition form factors $W_0,W_1$ to a meson require a separate measurement.

Let $U_s,U_m$ evolve the Wilson coefficients of equal or mixed chiralities from a common matching scale $T_g$ to the lattice renormalization scale. At leading order both equal

$$
 U_s=U_m=U_{\rm LL}
 =\prod_{\rm intervals}
 \left[\frac{\alpha_s(\mu_{\rm low})}{\alpha_s(\mu_{\rm high})}\right]^{2/\beta_0},
 \qquad \beta_0=11-2n_f/3 .
$$

The operator runs inversely. In the NDR scalar basis, with $a_s=\alpha_s/(4\pi)$ and $\mu\,d\ln C/d\mu=\gamma_C$, the two-loop results are $\gamma_s=-4a_s-(14/3+4n_f/9)a_s^2$ and $\gamma_m-\gamma_s=-40a_s^2/3$. In each interval $\ln(U_m/U_s)=20(a_{\rm low}-a_{\rm high})/(3\beta_0)+O(a_s^2)$. See [Aoki et al., Eqs. (47)–(49)](https://arxiv.org/pdf/0806.1031#page=12), [the Wilson evolution, Eq. (76)](https://arxiv.org/pdf/1502.06929#page=36) and [Naterop and Stoffer, §6.3 and Appendix A.2](https://arxiv.org/html/2505.03871v2#S6.SS3). A complete higher-order result still requires finite threshold matching, the evanescent-operator convention and source evolution above $T_g$.

With $C_g,C_\chi$ defined at the same scale, the amplitudes of (1) are

$$
 \begin{split}
 \langle0|A_Y|n\rangle&=\lambda_Y P_Yu_n,\\
 \lambda_L&=\beta U_s C_g+\alpha U_m C_\chi,\\
 \lambda_R&=-\alpha U_m C_g-\beta U_s C_\chi.
 \end{split} \tag{6}
$$

For $|m_\chi|\gg T_g$ use (3) for $C_\chi$ only at leading fixed order. Put $R_g=R_{|M_3|^2}$ and $R_\chi=R_{|m_\chi|^2}$. The derivative of the $\Upsilon_Y$ amplitude at the pole follows from (6) by replacing $C_X\mapsto C_X R_X$ for $X=g,\chi$. Cancelling one residue requires a complex relation between the two coefficients. For $C_g=C_\chi$ and $U_s=U_m$ the residues are proportional to $\pm(\alpha+\beta)$, allowing a large cancellation within the lattice uncertainties. Opposite coefficients enhance the $\beta-\alpha$ channel. Equal scalar masses alone do not select the phases. Under gluino dominance $\lambda_R/\lambda_L=-\alpha U_m/(\beta U_s)$, with leading-log central value $0.991$. The data do not determine three significant figures.

For a stable neutron in the strong theory the propagator matrix contains

$$
 \Pi_{YY'}(p)\supset
 \frac{i\lambda_Y\lambda_{Y'}^* P_Y(\not p+m_N)P_{\bar Y'}}
      {p^2-m_N^2+i0}.
 \tag{7}
$$

Here $\bar Y'$ reverses chirality. The diagonal terms contain $\not p$ and the crossed term contains $m_N$. The amplitude matrix for one state factorizes. QCD supplies the mass in (7). The overlap falls as the heavy partners decouple while the nucleon mass can stay finite at fixed QCD scale. With $B_v$ exact the neutral total supercurrent cannot create this state from the vacuum.

As a units check take $T_g=1$ TeV, $\alpha_s(T_g)=0.09$ and the mass ratio of §5. Omitting $\chi$ gives $|C_g|=5.16\times10^{-6}\ {\rm GeV}^{-1}$, $|\lambda_L|=6.55\times10^{-8}U_s\ {\rm GeV}^2$ and $|\lambda_R|=6.49\times10^{-8}U_m\ {\rm GeV}^2$ for the sources of (1). Normalizing by $v_H^2$ as on the Higgs branch changes their dimensions. None of these quantities sets the breaking parameter $\mathcal F$.

## 5. A joint source and threshold test

Use the [adjoint source model](neutron-linked-soft-source.md). Only the adjoint mass has the insertion $M(1+\theta_B^2 s)$ with $M\gg |s|\gg T_g=|M_3|\gg m_t$. Here $M$ is the physical adjoint threshold, with the factor of two discussed after (2). All six flavours are active at the soft threshold. At leading order $a=b=s_m=rT_g^2$ with $r=8/9$. This uses the ratio at matching without large unresummed logarithms. If evolution changes $r$, use the evolved value.

Differentiating $I$ in one of two equal arguments gives half its derivative along the diagonal. With $F(r)=(r-1-\ln r)/(r-1)^2$,

$$
 I=\frac{F(r)}{T_g^2},\qquad
 T_g^2R_g=-\frac{F'(r)}{2F(r)}
 =\frac{1}{r-1}-\frac{r-1}{2r(r-1-\ln r)} .
$$

At $r=8/9$, $F=0.5404258882$ and

$$
 T_g^2 R_g=-9+\frac1{16[\ln(9/8)-1/9]}=0.3676119350,\qquad
 T_g^2(R_g-1/s_m)=-0.7573880650 . \tag{8}
$$

The digits describe the loop function. The physical accuracy depends on running and matching. To eliminate the normalization of $H$, use the integrated sources $\mathcal R,\mathcal U$ of the [dual construction, Eqs. (5)–(8)](neutron-dual-source.md). The first is (4) at fixed source, the second the contribution from $\mathcal B\delta J_{sd}$. For either chirality, under gluino dominance and with the stated Euclidean sign,

$$
 \frac{\lambda^{\mathcal R}_Y}{\lambda^{\mathcal U}_Y}
 =-s_m R_g=-0.3267661645,\qquad
 \frac{\lambda^{\mathcal R}_Y+\lambda^{\mathcal U}_Y}{\lambda^{\mathcal R}_Y}
 =1-\frac1{s_m R_g}=-2.0602923702 . \tag{9}
$$

The first ratio lies in $(-1,0)$ in this approximation. If the two parts use distinct components of the flavour source, their relative normalization must be calibrated. Equation (9) assumes a common convention for the descendants of $\mathcal B$ and the source pair $J_{sd},\delta J_{sd}$. Intensities alone lose the relative sign.

Another test uses cross-correlators with the same neutron sink. Divide out the relative normalizations of the two variations of each operator, calibrated with the parent currents. Set $P=\beta U_s$, $Q=\alpha U_m$, $z=C_\chi/C_g$, $\rho=R_\chi/R_g$. The double ratio is

$$
 \mathcal D=
 \frac{\lambda^{\mathcal R}_L\lambda_R}{\lambda^{\mathcal R}_R\lambda_L}
 =\frac{(P+Q z\rho)(Q+P z)}{(Q+P z\rho)(P+Q z)}
 =1+z(1-\rho)(P/Q-Q/P)+O(z^2). \tag{10}
$$

The overall normalizations of $H,\mathcal B,D$ cancel. The value one survives $U_s\ne U_m$ under gluino dominance. An adjoint fermion with the same exchange mass also gives one. The proximity of $P$ to $-Q$ weakens the discrimination. Cross-multiply if a denominator vanishes. For large $M$, evolve $C_\chi$ when using the first correction in (10). Independent chiral matching factors above $T_g$ still need calibration.

## 6. Chirality changes from squark mixing

Use the sign of the **potential** $V\supset b_i\widetilde\phi_i\phi_i+\mathrm{h.c.}$, with $b_i=m_i B_i$ and real quark masses. Reverse the sign of $B_i$ if the coefficient is defined with a plus sign in the Lagrangian. In the convention of (2) with real negative vertex, the adjoint model gives $M_3=3a_s s$, $B_i=-4C_F a_s s$ with $C_F=4/3$ at the threshold. Thus $B_i/M_3=-16/9$ before running to $T_g$. Require $|b_i|\ll m_{\widetilde q}^2$.

In the $(\phi_i,\widetilde\phi_i^\dagger)$ basis take equal diagonal entries $m_{\widetilde q}^2$ and set $P_t=t+m_{\widetilde q}^2$. Then

$$
 G_i(t)=\frac{1}{P_t^2-|b_i|^2}
 \begin{pmatrix}P_t&-b_i^*\\-b_i&P_t\end{pmatrix},\qquad
 \partial_D G_{sd}=-G_s\operatorname{diag}(1,-1)G_d .
$$

This gives $\partial_D G_{sd,LR}=(b_d^*-b_s^*)/P_t^3$ through first order and $\partial_D G_{sd,LL}=-1/P_t^2-(|b_s|^2+|b_d|^2-b_s^*b_d)/P_t^4$ through second order. The opposite signs of the probe in the two representations matter.

A single insertion changes one vertex from $\lambda$ to $\bar\lambda$. The propagator numerator $\not k$ is odd at zero external momentum. For the leading term use scalar momenta $k+p_u$ and $k-p_d$ with Feynman parameters $x,y$. The shift of loop momentum leaves $-x\not p_u+y\not p_d$. An insertion on the $d$ leg gives

$$
 u^T C P_L(-x\not p_u+y\not p_d)P_R d
 =x m_u u^T C P_Rd+y m_d u^T C P_Ld .
$$

Exchange L and R for an insertion on $u$. This equality uses the QCD equations of motion with covariant derivatives. The first relative change scales as $b_i m_{u,d}/(M_3 T_g^2)$. A term linear in $b_i/T_g^2$ requires the second chiral factor. In the first summand of $\Upsilon$ the reduction still leaves a same-chirality $dd$ pair that vanishes against $\epsilon$.

Define the parameter integrals by

$$
 I_{pq}[G]=\frac{\Gamma(p+q-1)}{\Gamma(p)\Gamma(q)}
 \int_{x,y\ge0,\ x+y\le1}
 \frac{x^{p-1}y^{q-1}G(x,y)\,dx\,dy}
 {[(x+y)m_{\widetilde q}^2+(1-x-y)T_g^2]^{p+q-1}},
 \qquad I_{pq}=I_{pq}[1].
$$

In particular $I_{11}=I$ and $I_{12}=J$ for equal scalar masses. Write $K=4g_s^2/[3(16\pi^2)]$ and denote by $(C_L^A,C_R^A)$ the gluino coefficients of $O_{LY},O_{RY}$. The minus sign of the antifundamental generator compensates the sign of the LR propagator. Retaining the mixing terms through second order in light masses at $B_i=O(T_g)$ gives

$$
 \begin{split}
 C_L^A/K={}& M_3^* I_{11}+b_u^*m_u I_{21}[x]+b_d^*m_d I_{12}[y]
       +M_3^*(|b_u|^2 I_{31}+|b_d|^2 I_{13}),\\
 C_R^A/K={}& b_u^*m_d I_{21}[y]+b_d^*m_u I_{12}[x]+M_3 b_u^* b_d^* I_{22}.
 \end{split} \tag{11}
$$

For $C_X^{\mathcal R}$ increase the second index of **every** integral by one. Independently replace $b_d^*\to b_d^*-b_s^*$ and $|b_d|^2\to |b_s|^2+|b_d|^2-b_s^*b_d$. For $\mathcal U$ the short-range strange propagator gives $-G_{s,LL}(0)$ in place of $-1/s_m$ at this order and zero momentum. With all denominators equal, $I_{21}[x]=I_{12}[y]=1/(12T_g^4)$ and $I_{21}[y]=I_{12}[x]=1/(24T_g^4)$. The opposite chirality enters at order $m_u m_d/T_g^2$ in (11) and can reach $m_u m_s/T_g^2$ in (4).

This estimate isolates LR mixing. It omits the diagonal $m_i^2$ and the momentum and gluon-field corrections of order $\Lambda_{\rm QCD}^2/T_g^2$. A rotation of external quarks by self-energies with a $D$ insertion can outweigh the light-mass corrections even at an extra loop order. For equal scalar masses the gluino contribution to $\Upsilon_L$ at zero $D$ is a cyclic sum of three equal-weight Weyl products, which vanishes by Schouten. For $\Upsilon_R$ the three chiralities differ. Under an external rotation $s\to d$, the second and third terms enter with opposite signs, giving the difference of the right and left rotations. One must specify whether the probe follows mass eigenvectors or fixed flavour sources.

## 7. Testing the mass response

Compare the scale of the loop function with the mass in (7). With the sources calibrated as in (1) and (4), define $\mathscr R_Y=\lambda_Y^{\mathcal R}/\lambda_Y$. Gluino dominance gives $\mathscr R_L=\mathscr R_R=R_g$. Equation (10) checks this equality. Determining the common dimensionful value requires absolute calibration of $H$ relative to $\mathcal B$ and of $D$, or an independent measurement of one heavy mass. The [main article, §§3.1–3.3](README.md) instead determines thresholds from the shapes at separated points.

At fixed six-flavour parent coupling and perturbative thresholds, [the threshold response, §§1–3](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/THRESHOLD-RESPONSE.md#L16-L76) assigns two units of the one-loop beta coefficient to the gluino, one third per squark pair and three to the adjoint chiral multiplet. Thus at fixed $r$ and $T_g\gg m_t$,

$$
 \Lambda_{\rm QCD,3}^{\,9}
 \simeq K_h M^3\, r T_g^4(m_t m_b m_c)^{2/3}
 =K_h M^3\,r\left(\frac{0.3676119350}{\mathscr R_Y}\right)^2
 (m_t m_b m_c)^{2/3}\quad(r=8/9). \tag{12}
$$

$K_h$ contains the ultraviolet coupling through the leading factor $\exp[-8\pi^2/g_h^2]$ and the scale convention. The two real adjoint scalar masses lie near $M$. Their mean logarithm differs from $\ln M$ by order $|s/M|^2$. The formula omits finite threshold corrections and higher-order running. The fermion thresholds $m_t,m_b,m_c$ each carry weight $2/3$. Hold the invariant light masses fixed.

To eliminate $K_h$, vary the common superpartner scale at fixed $M$. Write $m_N=\Lambda_{\rm QCD,3}\,f_N(\widehat m_q/\Lambda_{\rm QCD,3})$ and $\sigma_{qN}=\widehat m_q\partial_{\widehat m_q}m_N$. Then

$$
 \boxed{\quad
 \frac{d\log m_N}{d\log\mathscr R_Y}
 =-\frac29\left(1-\frac{\sum_{q=u,d,s}\sigma_{qN}}{m_N}\right)
 \quad} \tag{13}
$$

at the order of (12), with corrections from running, matching and inverse powers of the heavy masses. This derivative changes the adjoint soft source $s$, keeping the other specified inputs fixed. The direct derivative $\partial_D m_N|_{D=0}$ vanishes by flavour for a nondegenerate state. If flavours 5 and 6 decouple as complete multiplets above the soft threshold, only four squark pairs remain. The exponent of $T_g$ in (12) then becomes $10/3$ and the factor $2/9$ in (13) becomes $5/27$. These are distinct trajectories.

**Scope.** For $T_g\gg\Lambda_{\rm QCD}$ one can calculate which sources see the neutron and how a threshold moves its mass. The [rank-condition mechanism](https://arxiv.org/abs/hep-th/0602239) in a magnetic description uses small breaking relative to the supersymmetric strong scale. Common sources and holomorphic baryon matching do not establish pole continuity between these regimes. Following a pole requires the correlator matrix of (1), (4), the three-quark operators of both chiralities and the current divergences through the intermediate regime. The absolute scale of $s$ and a prediction of $m_n/\sqrt{\mathcal F}$ remain open.

## 8. Following the mass eigenstate

One higher-order effect deserves separate treatment. The spectator $q_s$ in $\Upsilon_R$ enters with the opposite colour sign to the term with $\phi_s$ after the flavour change. Mixing on external quark lines distinguishes the chiralities even at equal scalar masses. Here we compute the reducible contribution from quark field redefinitions fixed by the two-point functions. Its separation from local matching is scheme dependent.

Take real masses, $b_i=m_iB$ with $B/M_3$ real. Use the mass term $-\bar q_R m q_L+\mathrm{h.c.}$ and the kinetic perturbation $+\bar q_Y\delta Z_Y i\not D q_Y$. At equal squark masses the variation of the $RL$ entry of the $sd$ propagator is $(b_s-b_d)/P_t^3$. The loop giving the fractional diagonal shift $-2C_F a_s M_3^* B I$ yields

$$
 \frac{\partial\,\delta m_{sd}}{\partial D}
 =-\frac{\partial\,\delta m_{ds}^*}{\partial D}
 =(m_s-m_d) k_m,\qquad
 k_m=2 C_F a_s M_3^* B\,J(a,a,a,T_g^2). \tag{14}
$$

For the kinetic part, the loop numerator $\not k$ leaves $x\not p$ if $x$ is the Feynman parameter multiplying the scalar mass squared. Differentiating $-\ln[xa+(1-x)T_g^2]$ adds $-x/[xa+(1-x)T_g^2]$. Thus

$$
 \partial_D(\delta Z_L)_{sd}=-z,\qquad
 \partial_D(\delta Z_R)_{sd}=+z,\qquad
 z=2C_F a_s\int_0^1\frac{x^2\,dx}{xa+(1-x)T_g^2}.
$$

After normalizing $q_Y=(1-\delta Z_Y/2)q_{Y,\rm can}$ replace $k_m\to k_m+z/2$ in the off-diagonal entry (14). The two unitary rotations diagonalizing that matrix are opposite and proportional to $(m_s-m_d)/(m_s+m_d)$. Including normalization, let $\Theta_Y$ be the coefficient of $D q_{dY,\rm mass}$ in the original field $q_{sY}$. For nondegenerate masses,

$$
 \Theta_R-\Theta_L
 =-z+2(k_m+z/2)\frac{m_s-m_d}{m_s+m_d}
 =\frac{2[(m_s-m_d)k_m-m_d z]}{m_s+m_d}. \tag{15}
$$

For gluino exchange, the second term of $\Upsilon_R$ contributes $-\Theta_L$ and the third $+\Theta_R$, both multiplying $C_g O_{LR}$. In $\Upsilon_L$ the two rotations are equal and cancel. For $m_d/m_s\to0$, Eq. (15) gives $2k_m$. In the example of (8), using $B/M_3=-16/9$ without running and $\alpha_s=0.09$ gives $T_g^4J=0.1986670$ and $2k_m/R_g=-0.0367$. This can exceed the corrections in (11) because diagonalizing the mass matrix involves division by a light mass. Irreducible diagrams, source counterterms and running between thresholds still enter at this order. A precision test must specify the transport of flavour sources and the change in renormalized masses when switching on $D$.

## 9. What the pion tests

QCD after decoupling provides a symmetry test of (6) independent of any single-pole fit. Let $O_Y$ be the isodoublet with left-handed diquark contraction and last quark of chirality $Y$. Its neutron components are $O_{LL},O_{LR}$. The colour tensor makes the same-chirality pair antisymmetric in flavour, hence an $SU(2)_L$ singlet. A right-handed diquark is also a singlet of both chiral $SU(2)$ factors. The argument applies to the two combinations of (3) with $z_Y=\lambda_Y$, or to the pure operators with $z_L=\beta,\ z_R=-\alpha$. Use a common matching convention and nonzero overlaps when normalizing by $z_Y$.

Take $t^a=\tau^a/2$, $\eta_L=+1,\ \eta_R=-1$, $Q_5^a=\int q^\dagger\gamma_5t^a q\,d^3x$. Then $[Q_5^a,O_Y]=\eta_Y t^a O_Y$. The left centre $(-{\bf1},{\bf1})$ reverses $O_L$ and preserves $O_R$. This is an action of the light chiral group after decoupling and removal of the $u,d$ masses. Its identification with a sign of the original $B$ or $L$ would require a separate argument. In a vacuum invariant under this centre the mixed correlator vanishes, including the sum of its residues at each mass. That excludes one isolated nondegenerate massive state with both overlaps in (7). Degenerate states can cancel, or the two sources can see disjoint spectra. Baryon masses need not vanish. Restoring only the centre does not imply restoration of the whole chiral group.

There is a test without spectral decomposition. In Euclidean QCD put $\widehat m=m_u=m_d$, $P^a=\bar q\gamma_5t^a q$ without a factor of $i$, and $S_{YZ}(x)=\langle O_Y(x)\bar O_Z(0)\rangle$. The variation $q\mapsto q+\epsilon\gamma_5t^a q,\ \bar q\mapsto\bar q+\epsilon\bar q\gamma_5t^a$ gives

$$
 2\widehat m\int d^4y\,\langle P^a(y)O_Y(x)\bar O_Z(0)\rangle
 =-\eta_Y t^a S_{YZ}(x)+\eta_Z S_{YZ}(x)t^a .
 \tag{16}
$$

Use $x\ne0$, renormalized insertions, the Ward contacts and no axial flux across the boundary. For a neutron and $a=3$, the right side is $+S_{LR}$, $-S_{RL}$ or zero on the two diagonal blocks. The integrated insertion can use the same sources as the two-point function. Equation (16) needs no saturation by a single pion. Its soft-pion interpretation below assumes the Goldstone phase.

## 10. Soft momentum, the Born term and lattice data

Use signature $+---$ and strip a common pion phase so that the proton contact term for $\pi^0$ and $O_{LL}$ is $+\beta/(2F_0)$. Write $p$ for the nucleon momentum, $m=m_N$, $k$ for the pion momentum, $q=p-k$, $s_q=q^2$ and $g_0,F_0$ for the chiral limits of $g_A,F_\pi$ in the $F_\pi\simeq92$ MeV convention. The axial commutator controls the amplitude **after subtracting emission from the external nucleon**. A covariant expression at leading soft order is

$$
 \begin{split}
 \langle\pi^a(k)|O_{Y,i}|N_j(p)\rangle
 &=\frac{z_Y (t^a)_{ij}}{F_0}
 \left[\eta_Y P_Y+
 g_0 P_Y\frac{\not q+m}{m^2-s_q}\not k\gamma_5\right]u(p)+o(1).
 \end{split} \tag{17}
$$

The second term retains the nearly on-shell propagator. See [Pobylitsa, Eqs. (5.1)–(5.5)](https://arxiv.org/pdf/hep-ph/0501159#page=20) for the S and P waves and [Aoki et al., Eqs. (86)–(87)](https://arxiv.org/pdf/hep-lat/9911026#page=15) for the tree form factors. The identity controls the combined amplitude as $k,m_\pi\to0$, at fixed colour number and without other degenerate states supplying external terms. Continuing the Born term away from that limit can shift regular contributions.

In the basis $P_Y[W_0+\not q W_1/m]u$ put $K_Y^a=\eta_Y z_Y(t^a)_{ij}/F_0$. The contact and Born terms of (17) give

$$
 W_0^{(0)}=K_Y^a\left[1+g_0\frac{m^2+s_q}{m^2-s_q}\right],\qquad
 W_1^{(0)}=-K_Y^a\frac{2g_0m^2}{m^2-s_q}.
 \tag{18}
$$

At common rest $q^0=m-m_\pi$. With $r_\pi=q^0/m$, the combination is $W_0^{(0)}+r_\pi W_1^{(0)}=K_Y^a[1+g_0(1-r_\pi)/(1+r_\pi)]$. Taking $r_\pi\to1$ after combining gives $K_Y^a$. Setting only the multiplier of $W_1$ to one first shifts the result by $-g_0K_Y^a$. [Aoki, Izubuchi, Shintani and Soni, Appendix B and Fig. 14](https://arxiv.org/pdf/1705.01338#page=26) extrapolated the rest projection to the chiral limit and found agreement within one standard deviation. They did not separate the two form factors at rest.

In [Yoo et al., Eqs. (10)–(11)](https://arxiv.org/pdf/2111.01608#page=4), $-i\not q_E$ continues to $+\not q$ in this convention. [Table VIII](https://arxiv.org/pdf/2111.01608#page=21) gives the following proton to $\pi^+$ results at $s_q=0$, in $\mathrm{GeV}^2$.

| Source | $W_0$ | $W_1$ |
|---|---:|---:|
| $O_{LL}$ | $+0.151(14)(8)(26)$ | $-0.134(18)(2)(2)$ |
| $O_{LR}$ | $-0.159(15)(20)(25)$ | $+0.169(14)(18)(29)$ |

Divide by $\sqrt2$ for the proton and $\pi^0$, and also reverse the sign for the neutron and $\pi^0$. Parity gives equal pion form factors for LR and RL despite opposite signs in the vacuum overlaps. In the charged channel $K_L=\beta/(\sqrt2F_0)$ and $K_R=\alpha/(\sqrt2F_0)$. At $s_q=0$ the pion has energy $k^0=(m^2+m_\pi^2)/(2m)$ in the nucleon rest frame. The soft limit instead has $s_q\to m^2$. The [two-current calculation](https://github.com/arivero/piongap/blob/187f483bf446d00005f8df71a064ec71d02ecfd0/papers/charged-supercurrents/two-currents.md#L234) places $\gamma_5$ on the right and reverses the relative sign of $W_1$ when studying the regular part at the first point. With that sign change the pole residue agrees with (18). The table does not measure the crossed $N\pi$ continuum discussed below.

## 11. Both parities in the neutron continuum

Cross the pion in (17) and set total spatial momentum to zero. Write $\mathbf p_N=-\mathbf k$, $k=|\mathbf k|$, $\omega=\sqrt{k^2+m_\pi^2}$, $E_N=\sqrt{k^2+m^2}$, $W=E_N+\omega$ and $E=W-m$ for excitation energy. A measured continuum energy gives $\omega=(W^2-m^2+m_\pi^2)/(2W)$ and $v=k/\omega$. Identify the spin indices of both Weyl components with the same rest Pauli spinor $\xi_\sigma$. The crossed amplitude at this order is, up to a common phase,

$$
 \langle0|O_{Y,i}|N_j(-\mathbf k,\sigma)\pi^a(\mathbf k)\rangle
 =\sqrt{\frac{E_N+m}{2}}\,\frac{z_Y(t^a)_{ij}}{F_0}
 \left[\eta_Y S + P\,\boldsymbol\sigma\cdot\hat{\mathbf k}\right]\xi_\sigma ,
$$

$$
 x_r=\frac{W-m}{W+m},\qquad y_r=\frac{k}{E_N+m},\qquad
 S=1-g_0x_r,\qquad P=y_r(1-g_0/x_r). \tag{19}
$$

Crossing adds the momenta, so $\not q=W\gamma^0$. The coefficients without and with the spin operator are $W_0+(W/m)W_1$ and $\eta_Y y_r[W_0-(W/m)W_1]$. We retained the covariant tree kinematics. Reversing the momentum axis flips the P wave. The relative S-wave sign of the rows is independent of that choice.

Define $C_{YZ}$ as half the spin trace of the spatially integrated two-component correlator $O_Y O_Z^\dagger$, with no $\gamma^0$ on the two-component spinors. Each state contributes $\mathcal M_Y\mathcal M_Z^\dagger$. Using $\sum_\sigma\xi_\sigma\xi_\sigma^\dagger=1$ and the vanishing trace of $\boldsymbol\sigma\cdot\hat{\mathbf k}$ leaves the factor $P^2+\eta_Y\eta_Z S^2$ for the real amplitudes of (19). To compare the signs, divide each row by $z_Y$ before forming the sum and difference. In Dirac notation the negative parity term has a minus sign in the scalar trace even though its spectral weight is positive.

Let $\rho^{N\pi}_{YZ}$ be the density per unit $E$ excluding the nucleon pole. Removing its reference phase gives

$$
 \mathcal C(v)=
 \frac{\operatorname{Re}\big[e^{-i\arg(z_L z_R^*)}\rho^{N\pi}_{LR}\big]}
 {\sqrt{\rho^{N\pi}_{LL}\rho^{N\pi}_{RR}}}
 \ \longrightarrow\
 \frac{g_0^2 v^2-1}{g_0^2 v^2+1}.
 \tag{20}
$$

Take $m_\pi,\omega\to0$ at fixed $v$, so $S\to1,\ P\to-g_0 v$. For $v=0$ take the ratio from above threshold. Taking the massless limit first gives $v=1$. The pole has equal signs in the normalized rows, the S-wave continuum has opposite signs and the P wave again has equal signs. [Bär, Eqs. (3.15)–(3.16), (3.20) and (3.23)](https://arxiv.org/pdf/1503.03649#page=12) gives precisely the parity weights

$$
 h_+=\frac{E_N+m}{2E_N}P^2,\qquad
 h_-=\frac{E_N+m}{2E_N}S^2.
$$

Equation (20) uses $(h_+-h_-)/(h_++h_-)$ at equal energies. Its ingredients are established chiral results. Matching the two cofactors supplies their particular interpretation here.

For $g_0>1$ there is a zero at $v_*=1/g_0$, or $\omega/m_\pi=g_0/\sqrt{g_0^2-1}$. At leading order this is below the $N\pi\pi$ threshold if $g_0>2/\sqrt3$. Taking $1.27$ for illustration gives $1.62$ for the energy ratio. This does not fix the chiral-limit value of $g_A$ precisely. The tree expression with recoil has a zero where $g_0=(1+y_r)/(x_r+y_r/x_r)$ on the branch $S=-P$. With $m=0.939$, $m_\pi=0.139$ GeV and $g_0=1.27$, the signs differ at $\omega/m_\pi=1.4$ and $1.5$. Derivative operators in the sources bring independent constants at the same relative order as recoil. Scattering phases and further channels matter at finite energy. A physical zero at those masses remains unestablished. In finite volume the two parities interact differently. Convert weights to densities at equal energy or take the large-volume limit first.

## 12. A mass test in Euclidean time

With relativistic normalization, $Z_{YZ}=z_Yz_Z^*/2$ is the pole coefficient in $C_{YZ}$. The sum of the two normalized rows divided by two has $Z_N=1/2$. The two-body measure at zero total spatial momentum is $k^2dk/(8\pi^2\omega E_N)$. The half-trace supplies $(E_N+m)/2$ and $\sum_{a,j}|(t^a)_{nj}|^2=3/4$ counts $n\pi^0$ and $p\pi^-$ with weights $1:2$. With $dE/dk=kW/(\omega E_N)$,

$$
 \frac{\rho^{N\pi}_{YZ}}{Z_{YZ}}
 =\frac{3}{16\pi^2 F_0^2}\,k\,\frac{E_N}{W}
  (h_++\eta_Y\eta_Z h_-)
 +o(\omega).
 \tag{21}
$$

Only $h_+$ remains for the coherent sum. At fixed $v>0$ its density divided by $Z_N$ is $A\,\omega v^3+o(\omega)$ with $A=3g_0^2/(16\pi^2F_0^2)$. In $m_N=m_0-4c_1m_\pi^2+c_3m_\pi^3+\cdots$, the [nonanalytic QCD coefficient, Eq. (2)](https://arxiv.org/pdf/hep-lat/0312030#page=3) is $c_3=-3g_0^2/(32\pi F_0^2)$. Eliminating the same axial constant gives

$$
 c_3=-\frac{\pi}{2} A .
 \tag{22}
$$

This prediction concerns the first nonanalytic curvature. The inputs $m_0$ and the analytic slope remain independent. Equation (22) requires no lower bound on $g_0$.

There are two equivalent extractions at three times. The separate chiral blocks below and the four-block product in the [main article, §8](README.md) were derived independently in this study. Both use the same chiral expansion. For $t>\tau>0$ define

$$
 K_{YZ}(t,\tau)=
 \frac{C_{YZ}(t-\tau)C_{YZ}(t+\tau)}{C_{YZ}(t)^2}-1 .
$$

A single pole cancels exactly, including its phase. In infinite volume as $m_\pi\to0$, keep $x=m_\pi t>d=m_\pi\tau>0$ fixed. Then

$$
 \begin{split}
 I_j(x,d)&=2\int_1^\infty du\,
 \sqrt{u^2-1}(1-u^{-2})^{j/2} e^{-xu} [\cosh(du)-1],\\
 K_{YZ}&=\frac{3m_\pi^2}{16\pi^2 F_0^2}
 [g_0^2 I_2+\eta_Y\eta_Z I_0]+o(m_\pi^2),\\
 c_3&=-\frac{\pi}{4}\lim
 \frac{K_{LL}+\operatorname{Re}K_{LR}}{m_\pi^2 I_2}.
 \end{split} \tag{23}
$$

The integral follows from (21) with $u=\omega/m_\pi$, $E=\omega+O(k^2/m)$, expanding the correlator ratio only in the relative continuum contribution. At leading order the field normalizations, exact pole energy and Wilson factors cancel separately in each block. Two or more soft pions with bounded emission amplitudes contribute at least four powers of $m_\pi$ from phase space. Excitations with a finite gap are exponentially suppressed. Assume QED is absent, with no further degeneracies or surviving finite-volume and thermal effects.

The ratio $\operatorname{Re}K_{LR}/K_{LL}$ tends to $(g_0^2 I_2-I_0)/(g_0^2 I_2+I_0)$. At fixed $d$, differentiating $I_2/I_0$ with respect to $x$ gives $-\operatorname{Cov}(u,1-u^{-2})<0$ under the positive measure of $I_0$. As $x$ runs from $d^+$ to infinity the mean falls from one to zero. For $g_0>1$ the limiting function changes sign **exactly once**. This test avoids reconstructing a spectral density from Euclidean data. It requires a family of masses and times. A zero at any one simulated mass remains to be tested.

Alternatively set $\Pi=C_{LL}C_{RR}|C_{LR}|^2$, $\kappa=\tau/t$, $J(x,\kappa)=x^2 I_2(x,\kappa x)$. Then

$$
 \log\frac{\Pi(t-\tau)\Pi(t+\tau)}{\Pi(t)^2}
 =\frac{4A}{t^2}J(x,\kappa)+o(t^{-2}).
 \tag{24}
$$

Taking the chiral limit before the large-time limit gives $J(0,\kappa)=(1-\kappa)^{-2}+(1+\kappa)^{-2}-2$. The leading positive-parity continuum then falls as $t^{-2}$ after division by the pole. Testing (22)–(24) requires volume and mass extrapolations, the same spin orientation for all four correlators and an independent nucleon mass curvature. Agreement would test the axial coupling of the matched sources. Other sources with the same chiral transformations have the same limit, so this test alone cannot count the parent supercurrents.

**Choosing the three times.** The sign change also holds for a fixed fraction $0<\kappa<1$ in (24). For $w=\kappa xu/2$, the logarithmic derivative of the weight of $I_0(x,\kappa x)$ with respect to $x$ is $-u+\kappa u\coth w$. Its derivative in $u$ is $-1+\kappa(\coth w-w/\sinh^2w)<0$. The bracket rises from zero to one since its derivative in $w$ is $2(w\coth w-1)/\sinh^2w$. The covariance of the logarithmic derivative with $1-u^{-2}$ is strictly negative. Thus $I_2/I_0$ decreases from one to zero along this trajectory as $x$ increases from zero to infinity.
