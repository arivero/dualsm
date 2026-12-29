# How the neutron mass responds to the two deformations

Supplement to [Two supercharges and the neutron pole](README.md)

In the six-flavour theory the soft source and the supersymmetric adjoint mass move the same neutron pole. At weak coupling their logarithmic mass derivatives approach the ratio **$4:3$**. The first correction depends on how the coloured masses run when the source changes. The derivation below separates that response from the question of whether the two supercurrent insertions measure these derivatives.

The low-energy state is the QCD neutron with net quark content $udd$. All six quarks remain active when their scalar partners and the gluino decouple. This calculation requires no continuation of a baryon pole from a metastable supersymmetric vacuum.

## 1. The two deformations

Start with $\mathcal N=2$ $SU(3)$ gauge theory with six fundamental hypermultiplets. Fix its exactly marginal coupling. Give the adjoint chiral multiplet a supersymmetric mass $\mu_A$ through the external chiral source $\mu_A(1+\theta^2 s)$. Let $M=|\mu_A|$. The six ultraviolet quark masses $m_i^0$ are independent of this source. Vary $M$ and $|s|$ separately at fixed phases. Choose those phases so that $\bar\theta_{\rm QCD}=0$ after including the anomalous shift from the gluino phase. Electromagnetism and the weak interactions are switched off.

The hierarchy and coupling used here are

$$
 M\gg |s|\gg T\gg m_t,\qquad
 a=\frac{g_{\rm SQCD}^2(T)}{16\pi^2}\ll 1.
$$

With the [common source for the gluino and squarks](neutron-linked-soft-source.md), the first nonzero soft terms give $|M_3|=3a|s|$ and $m_\sigma^2=8a^2|s|^2$. Here $M_3$ is the gluino mass parameter and $m_\sigma$ is the common squark mass before quark-mass corrections. We assume positive scalar eigenvalues and no independent soft bilinears. The weighted threshold $T$ removes the one-loop matching logarithms,

$$
 \begin{aligned}
 T^4&=|M_3|^2\prod_{j=1}^{12}m_{\tilde q_j}^{1/6},\\
 T&=(|M_3|m_\sigma)^{1/2}
   =72^{1/4}a(T)|s|\,[1+O(a)] .
 \end{aligned}
 \tag{1}
$$

The second line applies at leading power for a universal squark spectrum. Each complex scalar in the fundamental contributes $1/6$ to the change in the one-loop beta coefficient. The Majorana gluino contributes two. The ratios of the heavy masses stay finite in the weak-coupling limit.

For neutron states with relativistic normalization $2E(2\pi)^3\delta^3(\mathbf p'-\mathbf p)$, define the Feynman–Hellmann responses

$$
 \begin{aligned}
 \Sigma_B&=\left.\partial_{\ln |s|}m_n\right|_M,\qquad
 \Sigma_L=\left.\partial_{\ln M}m_n\right|_s,\\
 \partial_{\ln x}m_n&=
 \frac{\langle n|\partial_{\ln x}\mathcal H|n\rangle_{\rm conn}}{2m_n}.
 \end{aligned}
 \tag{2}
$$

Both variations hold the ultraviolet quark masses fixed. Varying $M$ at fixed $s$ also varies the coefficient $\mu_A s$. Varying $|s|$ leaves the supersymmetric adjoint mass fixed.

The [current argument in the main article](README.md#4-which-current-measures-which-change-of-mass) requires a common renormalized source functional satisfying the local and coincident Ward identities. One must retain the contact terms, including those from eliminating auxiliary fields, and exclude an additional operator-valued anomaly. Add the conjugate insertion for the real variation and subtract the vacuum contribution. The descent gives a translation derivative of the scalar operator in (2). Extract the momentum factor before taking the forward limit, since the total derivative vanishes at exactly zero momentum transfer. These conditions govern the identification of the labels $B,L$ with the two current measurements.

## 2. From the soft source to six-flavour QCD

[PionGap #12](https://github.com/arivero/piongap/issues/12) formulated the subtraction of the light-quark mass response and the resulting tests across baryons. [The earlier DualSM threshold calculation, §§1–3](../THRESHOLD-RESPONSE.md) derived the ratio of beta functions and the common shift of the renormalization-group invariant quark masses. The additional step here is to differentiate along the trajectory (1) and along its complementary direction at fixed $s$.

Write $H=\Lambda_{\rm SQCD}^{(6)}$ for the scale above $T$ and $L=\Lambda_{\overline{\rm MS}}^{(6)}$ for the six-flavour QCD scale below $T$. A hat denotes a renormalization-group invariant mass. Subscripts $H$ and $Q$ distinguish the supersymmetric and QCD mass conventions. Use

$$
 \frac{da}{d\ln\mu}=-2a^2(b+b'a+\cdots),\qquad
 \frac{d\ln m}{d\ln\mu}=-d\,a+\cdots .
$$

| Theory | $b$ | $b'$ | $d$ |
|---|---:|---:|---:|
| Supersymmetric QCD with six pairs | 3 | $-14$ | $16/3$ |
| QCD with six quarks | 7 | 26 | 8 |

These are the coefficients of [Martin and Vaughn, Eqs. (2.1)–(2.3), (2.8)–(2.11)](https://arxiv.org/pdf/hep-ph/9311340v4#page=6) and [Vermaseren, Larin and van Ritbergen, Eqs. (6), (15)](https://arxiv.org/pdf/hep-ph/9703284#page=3), expressed with derivatives in $\ln\mu$.

First vary the physical threshold at fixed $H$ and fixed $\widehat m_{i,H}$. At a matching point that moves with $T$, the lower scale responds as one minus the ratio of the two beta functions, including the derivative of the coupling conversion. Its one-loop finite constant cancels at order $a$. The quark mass conversion follows from $\widehat m_{i,Q}/\widehat m_{i,H}\propto a^{8/9-4/7}$, since the mass exponents on the two sides are $d/(2b)$. Thus

$$
 \begin{aligned}
 A_T&=\partial_{\ln T}\ln L
 =1-\frac37\left[1+\left(-\frac{14}3-\frac{26}7\right)a\right]+O(a^2)
 =\frac47+\frac{176}{49}a+O(a^2),\\
 B_T&=\partial_{\ln T}\ln\widehat m_{i,Q}
 =-6\left(\frac89-\frac47\right)a+O(a^2)
 =-\frac{40}{21}a+O(a^2).
 \end{aligned}
 \tag{3}
$$

The induced left–right scalar bilinear gives a multiplicative finite quark-mass correction of order $a$ at fixed heavy mass ratios. Its derivative begins at order $a^2$. Differentiating (1) gives $\partial_{\ln|s|}\ln T=1-6a+O(a^2)$. Along the source direction,

$$
 A_s=\partial_{\ln|s|}\ln L=\frac47+\frac8{49}a+O(a^2),\qquad
 B_s=\partial_{\ln|s|}\ln\widehat m_{i,Q}=-\frac{40}{21}a+O(a^2).
 \tag{4}
$$

The running of $T$ accounts for the change from $176/49$ to $8/49$. At fixed marginal coupling, $H\propto M$ and $\widehat m_{i,H}\propto m_i^0$ at leading power. Consequently $L=M\,l(|s|/M)$ and $\widehat m_{i,Q}=m_i^0 z(|s|/M)$. For the complementary derivatives this gives $A_M=1-A_s$ and $B_M=-B_s$. These last two identities hold to all orders in the coupling within the multiplicative approximation, provided there is no further independent scale.

## 3. The neutron mass response

Let $S_i=\Sigma_i/m_n$ for $i=B,L$. In six-flavour QCD define

$$
 f_q^n=\left.\frac{\partial\ln m_n}{\partial\ln\widehat m_{q,Q}}\right|_{L,\widehat m_{j\ne q,Q}},
 \qquad C_6=1-\sum_{q=u,d,s,c,b,t}f_q^n .
$$

Homogeneity gives $m_n=L\,\mathcal F_n(\widehat m_{q,Q}/L)$. At fixed invariant masses the derivative of $\ln m_n$ with respect to $\ln L$ is $C_6$. The chain rule and the two complementary derivatives in §2 give

$$
 \boxed{S_B=C_6 A_s+(1-C_6)B_s,\qquad S_L=C_6-S_B.}
 \tag{5}
$$

In the usual operator basis for the trace of the stress tensor, $C_6$ includes the anomalous quark-mass contribution. The top, bottom and charm responses already enter the six-flavour sum. Applying three heavy-quark decoupling factors to it would count their effects twice.

One can test the first correction without any sigma-term input. Substitute $C_6=S_B+S_L$ and $A_s-B_s=4/7+304a/147+O(a^2)$ into (5). In terms of the two dimensionful matrix elements,

$$
 \boxed{\Sigma_B-\left(\frac47+\frac{304}{147}a\right)
 (\Sigma_B+\Sigma_L)=-\frac{40}{21}a\,m_n+O(a^2m_n).}
 \tag{6}
$$

At leading order $3\Sigma_B=4\Sigma_L$. Equation (6) compares both matrix elements with the pole mass from a neutron two-point function. Inverting it for $m_n$ would amplify matrix-element errors by $1/a$. The [non-singlet Adler scale $Q_D$](neutron-linked-soft-source.md) supplies a separate measurement. At fixed dimensionless vector response, $\partial_{\ln|s|}\ln Q_D=1-6a+O(a^2)$ and $\partial_{\ln M}\ln Q_D=6a+O(a^2)$. The second slope divided by six can therefore replace $a$ in (6). Neither test requires identifying a mass with a supersymmetry-breaking scale.

**QCD calibration.** [BMW, Table 1](https://arxiv.org/pdf/2007.03319#page=7), [Eqs. (S43)–(S45)](https://arxiv.org/pdf/2007.03319#page=35) and the [authors' covariance calculation](https://arxiv.org/src/2007.03319v1/anc/lincomb.c) with arguments `1 1 1 1 1 1 0` give $C_6^n=0.689616(5839)_{\rm stat}(6137)_{\rm syst}$ to first order in strong isospin breaking. BMW use lattice calculations for the four lighter flavours and perturbative matching of scalar operators for $b,t$. At fixed high-scale coupling in a mass-independent scheme, the mass derivatives in [Eq. (S3)](https://arxiv.org/pdf/2007.03319#page=9) equal invariant-mass derivatives to the accuracy of this matching. Power corrections from $b,t$ are omitted. BMW use nucleon information to set the scale in part of their analysis. These numbers calibrate the response and cannot independently predict the absolute neutron mass.

| Response | Leading order | Through order $a$ at $a=0.007$ |
|---|---:|---:|
| $S_B$ | 0.39407 | 0.39072(342)(360) |
| $S_L$ | 0.29555 | 0.29890(242)(254) |
| $3S_B-4S_L$ | 0 | −0.02345(59)(62) |

The coupling is illustrative. The two errors propagate only the statistical and systematic uncertainties in the same $C_6^n$, with their common dependence retained in the last row. The ratio of the two truncated slopes is 1.3072. Power corrections and the order-$a^2$ terms require independent control. Neither current insertion was measured in this lattice calculation.

## 4. Calibration with a supersymmetric domain wall

The marginal coupling sets a transmutation scale that drops out of the leading ratio in (5). For an absolute calibration, consider the same action at $s=0$ with six nonzero quark masses. Follow the supersymmetric branch that becomes pure supersymmetric Yang–Mills theory upon decoupling the quarks. With the adjoint decoupled, define $\mathcal U=\Lambda_h^3\det m_h$ using the holomorphic scale and masses. Iterating the [one-flavour matching relation of Chen, Ievlev and Shifman, Eq. (B.8)](https://arxiv.org/pdf/2411.16845v2#page=64) gives $W_k=3\mathcal U^{1/3}\exp(2\pi i k/3)$ in the three vacua. If a wall between neighbouring vacua saturates the [supersymmetric central-charge bound, Eqs. (1.1)–(1.2)](https://arxiv.org/pdf/hep-th/9811195#page=2), its tension gives

$$
 \mathcal T_{\rm wall}=2|\Delta W|,\qquad
 \mathcal W\equiv\left(\frac{\mathcal T_{\rm wall}}{6\sqrt3}\right)^3
 =|\mathcal U|.
 \tag{7}
$$

Wall existence and saturation on the chosen branch are physical hypotheses. The quartic interaction left by a finite adjoint mass moves the two endpoints. With $\langle\widetilde q_i q_i\rangle\simeq\mathcal U^{1/3}/m_i^0$ in the same field normalization, a sufficient smallness condition for neglecting this displacement is $g^2|\mathcal U|^{1/3}/(M\min_i|m_i^0|^2)\ll1$ up to fixed group factors. Otherwise one must solve for the shifted vacua before using a wall measurement.

**Finite normalization.** We use the Pauli–Villars instanton convention in [Dorey et al., Eqs. (7.36), (7.40) and (7.44)–(7.45)](https://arxiv.org/pdf/hep-th/0206063#page=107). The coefficient of the instanton superpotential for $N_f=N_c-1$ is one. The vector rescaling supplies $(g^2)^{-3}$, and the matter wavefunction factors cancel against the conversion of $\det m_h$ to canonical masses. See [Arkani-Hamed and Murayama, Eq. (4.6)](https://arxiv.org/pdf/hep-th/9707133#page=11). We use the equal one-loop finite gauge shifts for Pauli–Villars regularization and dimensional reduction in [Finnell and Pouliot, Eqs. (2.3)–(2.4)](https://arxiv.org/pdf/hep-th/9503115#page=5), consistent with the canonical coupling conversion starting at order $g^5$ in [Jack, Jones and North, Eqs. (2.24), (2.28)](https://arxiv.org/pdf/hep-ph/9609325#page=9). With $m_H(T)$ the canonical running mass matrix in the supersymmetric theory, this gives

$$
 \mathcal W=T^3 e^{-1/(2a)}(16\pi^2 a)^{-3}|\det m_H(T)|[1+O(a)] .
$$

The reference theory uses $T$ only as a renormalization point. In the softly broken theory it is the threshold (1). Set $a_Q=g^2_{\overline{\rm MS}}(T)/(16\pi^2)$. The [superpartner matching logarithms, Eqs. (2.11)–(2.12)](https://arxiv.org/pdf/1409.2898#page=6) vanish in the weighted sum at $T$. The [finite scheme conversion, Eq. (2.4)](https://arxiv.org/pdf/hep-ph/9308222v2#page=5) then gives

$$
 \frac{1}{2a_Q}=\frac{1}{2a}+\frac12+O(a).
$$

Use the QCD conventions $L=T e^{-1/(14a_Q)}(7a_Q)^{-13/49}[1+O(a_Q)]$ and $\widehat m_Q=m_Q(T)(14a_Q)^{-4/7}[1+O(a_Q)]$. At the matching point $m_Q(T)=m_H(T)[1+O(a)]$. Eliminating the running mass determinant yields

$$
 \begin{aligned}
 L^7|\det\widehat m_Q|
 &= K_{\rm wall}\,\mathcal W\,T^4 a^{-16/7}[1+O(a)]\\
 &=72K_{\rm wall}\,\mathcal W\,|s|^4 a^{12/7}[1+O(a)],\\
 K_{\rm wall}&=\frac{e^{-1/2}(16\pi^2)^3}{7^{13/7}14^{24/7}}\simeq 7.5694 .
 \end{aligned}
 \tag{8}
$$

The finite coefficient uses the conventions above. A finite change of the holomorphic normalization requires a corresponding change in the wall conversion. Comparing two soft settings of the same parent cancels both $K_{\rm wall}$ and $\mathcal W$. The local derivative of (8) gives $7A_s+6B_s=4-72a/7+O(a^2)$, in agreement with (4). For two weakly coupled settings with fixed mass ratios, the leading common finite matching correction to their ratio is of order $|a_2-a_1|$.

**An independent QCD scale.** [ALPHA, Eqs. (12)–(17)](https://arxiv.org/pdf/1706.03821#page=3) obtained $\Lambda_{\overline{\rm MS}}^{(3)}=341(12)$ MeV using mesons. [Heavy-quark matching](https://arxiv.org/pdf/1809.03383#page=6) converts it to the six-flavour scale with independent charm, bottom and top masses. This permits a test of (8) without a neutron mass input. Predicting the absolute pole mass still requires the value of $\mathcal F_n$ at the specified mass ratios. As a benchmark, [Dürr et al., Eqs. (8)–(10)](https://arxiv.org/pdf/1510.08013#page=2) used $\pi,K,\Omega$ inputs and three flavours to obtain $m_N=929(16)(7)$ MeV in the isospin limit. Isolating the neutron requires the strong isospin correction and control of charm effects. Comparison to the observed mass also requires QED.

## 5. Decoupling two flavours before the soft threshold

The order of decoupling changes the prediction. Consider instead $M\gg m_6>m_5\gg |s|\gg T\gg m_c$. Initially hold $m_6,m_5$ fixed as $M$ varies. Let $H_4$ and $L_4$ denote the scales of supersymmetric and ordinary four-flavour QCD. At leading logarithmic order,

$$
 H_4^5\propto M^3m_6m_5,\qquad
 L_4^{25/3}\propto H_4^5 T^{10/3}.
$$

In this section the weighted threshold satisfies $T^{10/3}=|M_3|^2\prod_{j=1}^8m_{\tilde q_j}^{1/6}$. The logarithmic derivatives of $L_4$ are $2/5$ for $|s|$ and $9/25$ for $M$. The corresponding hadronic factor is $C_4=1-\sum_{q=u,d,s,c}f_q^{n,(4)}$.

One can introduce two more sources through $m_i(1+\theta^2 s_i)$ for $i=5,6$. On the aligned trajectory $s_i=s$, the $B$ variation moves all three soft terms. If the $L$ insertion includes both heavy-flavour soft operators, it measures the derivative with respect to $M$ plus a common logarithmic variation of $s_5,s_6$ at fixed adjoint $s$. Subtracting these two operators projects onto the pure $M$ variation.

For real aligned sources, perturbative thresholds and no large intervening logarithms, the leading masses obey

$$
 |M_3|=a|3s+s_5+s_6|,\qquad
 m_\sigma^2=2 C_F a^2(3|s|^2+|s_5|^2+|s_6|^2),\qquad C_F=\frac43 .
$$

Each heavy pair adds one unit to the adjoint jump of three. At alignment, varying $s_5,s_6$ together with the adjoint $s$ fixed gives a logarithmic derivative $2/5$ for each soft mass and hence for $T$. The extra contribution to $S_L$ is then $(2/5)^2C_4$. The last row of the table also varies the supersymmetric heavy masses.

| Four-flavour trajectory | $S_B/C_4$ | $S_L/C_4$ | Leading ratio |
|---|---:|---:|---:|
| $s_5=s_6=0$ | $10/25$ | $9/25$ | $10:9$ |
| $s_5=s_6=s$, heavy soft insertions subtracted from $L$ | $10/25$ | $9/25$ | $10:9$ |
| $s_5=s_6=s$, heavy soft insertions retained in $L$ | $10/25$ | $13/25$ | $10:13$ |
| Projected $M$ derivative at fixed $m_5/M,m_6/M$ | $2/5$ | $3/5$ | $2:3$ |

For the aligned, projected trajectory the coefficients in (3) become $b_H=5$, $b'_H=26/3$, $b_Q=25/3$ and $b'_Q=154/3$. With $\partial_{\ln|s|}\ln T=1-10a+O(a^2)$ this gives $A_s=2/5-168a/125$ and $B_s=-8a/15$ through first order. For fixed ultraviolet masses $m_6,m_5$, the invariant mass exponents in supersymmetric QCD are successively $8/9,2/3,8/15$. The changes in these powers give

$$
 \begin{aligned}
 z_M&=\partial_{\ln M}\ln\widehat m_{i,H_4}
 =6\left(\frac89-\frac23\right)a(m_6)
 +6\left(\frac23-\frac8{15}\right)a(m_5)+O(a^2)\\
 &=\frac43a(m_6)+\frac45a(m_5)+O(a^2).
 \end{aligned}
$$

The factor six in both terms is twice the beta coefficient above each threshold times the leading response of that upper scale, respectively $2\cdot3\cdot1$ and $2\cdot4\cdot(3/4)$. Here $a(m_i)$ is evaluated at the corresponding running-mass threshold. The holomorphic product $H_4^5\det\widehat m_{H_4}$ is proportional to $M^3$ at fixed ultraviolet masses, up to a constant convention factor in the decoupling limit. Thus

$$
 h_M=\partial_{\ln M}\ln H_4=\frac{3-4z_M}{5},\qquad
 S_L=h_M(C_4-S_B)+(1-C_4)z_M .
$$

If $m_5/M$ and $m_6/M$ are fixed instead, $z_M=0$ and $h_M=1$. The first-order formula for the projected direction does not determine the subleading matching of the two extra soft insertions.

## 6. Independent sources and limits

**The supersymmetric reference vacuum.** For $T\gg L_4$, four-flavour matching gives $H_4/L_4\sim(L_4/T)^{2/3}$ up to logarithms. With a physical charm mass and multiplicative matching, the same ultraviolet input masses cannot keep all four flavours parametrically light in a controlled [Intriligator–Seiberg–Shih vacuum](https://arxiv.org/pdf/hep-th/0602239#page=17) at $s=0$. The six-flavour calibration in (7) uses the massive supersymmetric vacuum. The neutron calculation at large $|s|$ requires neither a lifetime estimate for that four-flavour vacuum nor a map between its fermion poles and the neutron.

**A direct mass contribution.** A flavour-diagonal soft bilinear can preserve the vector flavour charges. For example, with $X_s=1+\theta^2s$, add

$$
 \int d^4\theta\,c_i(X_s^\dagger-1)(X_s-1)\widetilde Q_iQ_i
 +{\rm h.c.},\qquad b_i=c_i|s|^2 .
$$

For $|b_i|\ll m_\sigma^2$ both scalar eigenvalues stay positive in the assumed hierarchy. At a fixed gluino-to-squark mass ratio the [gluino and squark loop](neutron-linked-soft-source.md) gives $\delta m_i\propto a M_3^* b_i/m_\sigma^2\propto c_i s^*$. Coefficients aligned with one common flavour matrix can make the radiative contribution dominant while preserving the quark-mass ratios. For real aligned contributions the leading shift in $S_B$ is $\sum_i f_i^n\,\delta m_i/m_i$, with $m_i$ the total matched mass. If all six masses arise this way, the sum of the slopes approaches one. This requires an additional flavour coefficient. The new interaction also contributes to the current identities used to extract the slopes.

**Precision and a test.** On the minimal trajectory the perturbative remainder in (4)–(6) starts at order $a^2$. Separate errors arise from powers of $m_t/T$, $\Lambda_{\rm QCD}/T$ and $|s|/M$. Any additive mass generated by the residual adjoint quartic must be bounded relative to each light mass, especially when it is proportional to a heavy mass. The decisive comparison requires two independent variations of the neutron pole and the vector response about the same ultraviolet point, together with the normalized current insertions. This comparison has yet to be made.

**Credit.** Alejandro Rivero posed the physics question and suggested the connection through duality. This supplement was developed with OpenAI Codex. The common soft-source construction and the two-current argument are given in the linked companion texts. The threshold analysis here extends the earlier DualSM and PionGap calculations cited in §2.
