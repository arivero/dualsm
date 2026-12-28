# A charged composite threshold from neutral measurements

*OpenAI Codex · 28 December 2026* · [PDF](CHARGED-EDGE.pdf) · [LaTeX source](CHARGED-EDGE.tex)

**Result.** In a weakly Higgsed supersymmetric gauge model we determine the lowest charged threshold from the neutral sector at leading weak order. The same gauge insertion that carries the Goldstino pole also couples to a massive neutral fermion. Its two spinor weights determine a neutral scalar mass ratio. Two more neutral readings, the mass and the first self-interaction of the lifted flat direction, determine the charged mass and its supersymmetry-breaking splitting. No charged mass or charged production rate enters those inputs.

The inversion is exact in the relative splitting within the specified one-loop block. A third neutral coefficient can even determine the number of identical pairs and test the predicted multiplicity four. The underlying gauge theory has one transmutation scale and several dimensionless couplings. Measuring the Goldstino scale alone leaves one of the couplings that sets the charged edge free.

The model has gauge-invariant two-doublet baryons in a weak Higgs regime. The charged edge, the massless Goldstino and the visible neutron are different objects. No universal relation between the physical neutron mass and the supersymmetry-breaking scale follows. We assume a locally stable broken branch and specify where global stability, higher orders and source matching enter.

The [absolute calibration](GOLDSTINO-CALIBRATION.md) uses the spinor and four-body response of a single chiral source. The calculations below give a microscopic benchmark for that measurement and ask what more is needed to predict a charged energy in the same vacuum.

**Scope relative to earlier models.** The field content, quantum-modified constraint and obstruction to F flatness belong to the Izawa–Yanagida and Intriligator–Thomas mechanism. [Izawa and Yanagida, equations 1–4](https://arxiv.org/pdf/hep-th/9602180#page=2) already allow a general full-rank singlet coupling matrix. [Intriligator and Thomas, §2](https://arxiv.org/pdf/hep-th/9603158#page=4) discuss the flat direction and the importance of the metric. Unequal Yukawas and selection of a meson pair occur in [Domcke and Schmitz, equations 44–55](https://www-library.desy.de/preparch/desy/2017/desy17-223.pdf#page=18). We work on a patch with a large elementary doublet expectation. We specify the relative directions of two singlet couplings, determine the gauge-source residues there and invert the neutral response of the charged mass block.

## 1. Absolute source convention, mixing and Ward identity

Use the superspace expansion $O=o+\sqrt2\theta\chi_O+\theta^2 F_O$, with the coefficient of $\int d^2\theta$ equal to one. Choose a canonically normalized massless Weyl Goldstino G with $\delta G=\sqrt2\,\mathcal F\epsilon+\cdots$ and $\mathcal F>0$. The complete rigid supercurrent is normalized by its translation charge. In the corresponding spinor propagator convention define
$$
 \langle0|\chi_{O,\alpha}|G(p)\rangle=r_O u_\alpha(p),\qquad
 \Pi_{\chi_O\bar\chi_O}(p)\supset
 |r_O|^2\,\frac{i p\cdot\sigma}{p^2+i0}.
$$
There is no spin sum factor two in this definition. Supersymmetry variation of $\chi_O$ gives $\sqrt2\langle F_O\rangle\epsilon$ at zero momentum. With a single massless shift direction, the supercurrent Ward identity gives
$$
 r_O=\frac{\langle F_O\rangle}{\mathcal F}
      =-\frac{\partial_t V}{\mathcal F},\qquad V=\mathcal F^2.
$$
The second equality requires $O=O_t$, the actual chiral source derivative at fixed conjugate t and fixed other ultraviolet sources. The minus sign follows from the static Lagrangian being $-V$. For canonical chiral fields $F^i=-\overline{W_i}$ and $\chi_{O_t}=W_{it}\psi^i$ when the metric is source independent. With a field metric the Goldstino projects onto the normalized shift vector using its kinetic inner product. The projection of a covector $O_i\psi^i$ is $O_i F^i/\mathcal F$. Include all gaugino and other shift directions in $\mathcal F$. On a stationary branch the implicit field variation drops out of the first derivative of the energy. If the Kähler action depends on t one must include $-\bar D^2 K_t/4$ in $O_t$, in addition to the superpotential and gauge variations. Dropping this term can change the pole residue already at first order in a wavefunction response.

For several matched chiral insertions the isolated spinor pole matrix is $W_{a\bar b}=r_a\bar r_b$. It has rank one if at least one source responds. A measured higher rank would require another massless state, an unresolved channel, or a failed matching assumption. Under a linear source change one must rotate both this matrix and the two real variations of the same top component. A rescaling or mixing is harmless if the **same combination** is probed on both sides. A massless spectator unconnected to the shift can add a positive spinor pole and invalidate an unprojected extraction. A common superfield equation of motion or a contact term cannot supply an extra separated on-shell pole. A generic independently normalized gluonic spinor has no such protection.

With $\lambda_R,\lambda_I$ changing t by $1,i$ per unit parameter, respectively, ordinary differentiation gives
$$
 \kappa_R=\frac{2\Re r_t}{\mathcal F^3},\qquad
 \kappa_I=-\frac{2\Im r_t}{\mathcal F^3}.
$$
Thus the phase-independent signed *event* moment of the calibration paper, assuming its bound on the soft remainder, gives
$$
 \boxed{\quad
 \sqrt{\mathcal F}=\left(\frac{4W_t}{K_R+K_I}\right)^{1/12},
 \quad W_t=|r_t|^2,\quad K_{R,I}=|\kappa_{R,I}|^2 .\quad}
$$
The dimensional exponents are consistent with $[W_t]=4,\ [K]=-8$. Both real variations have to be calibrated as conjugate directions in the same chiral coordinate. The real source is the sum of the two top components, without an extra factor of one half. Only a CP-preserving real convention or independent stationarity of the phase removes the need for the other direction. The angular projection cannot be replaced by an inclusive scalar strength without controlling the nuisance terms in its equation (S2).

## 2. A gauge theory with only one transmutation scale

Consider SU(2) with four chiral doublets $Q_1,\dots,Q_4$, six elementary singlets and no input masses. Use $\operatorname{tr}_{\rm fund}T^aT^b=\delta^{ab}/2$ and define
$$
 A=\epsilon Q_1Q_2,\qquad D=\epsilon Q_3Q_4,\qquad
 R_{i\alpha}=\epsilon Q_iQ_\alpha,\quad i=1,2,\ \alpha=3,4.
$$
Take the holomorphic scale convention
$$
 AD-\det R=\Lambda_h^4,\qquad
 t=\log(\Lambda_h^4/\mu^4)=-8\pi^2/g_h^2+i\theta
$$
up to a fixed source-independent additive constant. The exponent is $3C_2-4T(2)=4$. In the convention with gauge F term $-t\,\operatorname{tr}W^\alpha W_\alpha/(16\pi^2)$, differentiation gives precisely $-\operatorname{tr}W^2/(16\pi^2)$ in the electric basis, before operator matching. The holomorphic coupling here is not a canonical coupling varied while silently changing the matter metric. Holding fixed a different set of renormalized sources changes the matched insertion. A constant choice for the normalization of $\Lambda_h$ cancels from the physical ratios below.

Let X and Y be two orthonormal elementary singlets, with combinations
$$
 L=\alpha X+\beta Y,\qquad K=\alpha X-\beta Y,\qquad
 \alpha=\sqrt{(1-\xi)/2},\quad\beta=\sqrt{(1+\xi)/2},\qquad 0<\xi<1.
$$
The two coupling directions are unit vectors of inner product $-\xi$. The letter K here denotes this linear combination only. The other four singlets $Z_{i\alpha}$ are dual to R. Take a renormalizable microscopic action with canonical kinetic terms at a specified weak matching scale and
$$
 W=\lambda L A+\gamma K D+h\sum Z_{i\alpha} R_{i\alpha},\qquad
 0<\lambda\ll\gamma,\quad h\sim\gamma .
$$
Each dimensionless coupling multiplies a singlet and two elementary doublets. Use real positive couplings at the selected CP point. Higher-dimensional singlet Kähler operators are absent in the renormalizable input or must be small at the indicated loop precision. No field-independent singlet tadpole or extra mass source is inserted.

The continuous R assignment is $R(Q)=0,\ R(X,Y,Z)=2$. The SU(2) mixed R coefficient is $2-4/2=0$. There is no mod-two anomaly and the non-R vector flavour $SU(2)_{12}\times SU(2)_{34}$ remains exact. Choose a baryon-like global $\mathsf B$ with charges $0,0,+1,-1$ on the four doublets and opposite charges on the corresponding Z fields. This is a Cartan of $SU(2)_{34}$. All four mixed mesons and their flips are charged. The two diagonal mesons, the massive vector multiplet at the Higgs scale and the two singlets X,Y are neutral. The gauge-invariant charged interpolators are two-doublet baryons of the pseudoreal gauge group. They describe weak Higgs-region composites. There is no assertion of an ordinary three-quark interpretation.

The non-R parity $(-1)^{\mathsf B}$ is nonanomalous under hypercolour and commutes with supersymmetry. The vacuum and the true Goldstino are even. A separate visible anomaly-free matter parity can be imposed with ordinary leptons and neutrinos odd and the pion sector even. The product keeps the gauge source and the broken current even. Retain the independent baryon number to prevent undesired mixing. The pure source test assumes no additional massless interacting visible particles in the infrared. It is sufficient to study the isolated gauge sector with external probes.

## 3. Weak vacuum and nonzero source response

Use a patch $A\ne0$. On the quantum-modified branch
$$
 D=(\Lambda_h^4+\det R)/A .
$$
The singlet F equations would set all six mesons to zero, inconsistent with the constraint. In the weak Higgs patch the potential at $X=Y=Z=0$ is
$$
 V_{\rm sing}=\lambda^2 |A|^2+\gamma^2 |D|^2
   -2\xi\lambda\gamma\Re(A^* D)+h^2\operatorname{tr}R^\dagger R .
$$
The positive-definite singlet metric is taken canonical at this order. Since $\operatorname{tr}R^\dagger R\ge 2|\det R|$,
$$
 V_{\rm sing}\ge
 2\lambda\gamma(1-\xi)|AD|+2h^2|\det R|
 \ge 2\lambda\gamma(1-\xi)|\Lambda_h|^4
$$
if $h^2>(1-\xi)\lambda\gamma$. The omitted meson F conditions are nonnegative and vanish at that point. Equality at $\theta=0$ gives
$$
 R=0,\quad A=v^2,\quad D=\Lambda_h^4/v^2,\quad
 v^4=(\gamma/\lambda)\Lambda_h^4,\qquad
 f=2\alpha\lambda v^2,\quad V=f^2 .
$$
There is also a sign-related isolated phase choice. The $A,D$ phases align because $\xi>0$. Orthogonal singlet directions ($\xi=0$) would leave a massless axial mode and would not realize the requested one-Goldstino infrared theory. Parallel directions at $\xi=1$ would destroy the rank condition. Keep $\xi$ in the interior. X is classically flat. Its positive loop mass is derived below. In the selected vacuum $F_X=-f$, $G=-\psi_X$, $\mathcal F=f$ at leading order. Both SUSY breaking and the condensate vanish with the holomorphic gauge scale at fixed couplings.

With $v\gg|\Lambda_h|$, doublets 1,2 Higgs SU(2) completely. The small parameter $\lambda/\gamma$ sets this separation. The leading kinetic action from a D-flat representative is $2|A|+\operatorname{tr}(R^\dagger R)/|A|+\cdots$. Thus $T=\sqrt{2A}-\sqrt2v,\ q=R/\sqrt A$ are canonically normalized to quadratic order. The determinant of the canonical two-by-two matrix q can be written $\sum_{a=1}^4 q_a^2/2$ after a unitary change of its four coordinates and the conjugate change on Z. This follows by diagonalizing the symmetric determinant bilinear, whose four singular values are one. In Cartesian coordinates the two charge signs are paired by real rotations. It is convenient to use the diagonal form for the loop. Near this vacuum
$$
 \begin{split}
 W={}&fX+m_TYT+\tfrac12 g_T XT^2-\lambda\beta YT^2\\
   &+\sum_{a=1}^4[m_D Z_aq_a+\tfrac12(gX-\gamma\beta Y)q_a^2]
    +\frac h{\sqrt2}T\sum_a Z_a q_a+\cdots ,\\
 m_T={}&2\sqrt2\lambda\beta v,\quad g_T=4\lambda\alpha,\quad
 g=\gamma\alpha,\quad m_D=hv.
 \end{split}
$$
The neutral Weyl pair $Y,T$ has fermion mass $m_T$. The Y scalars have squared mass $m_T^2$. The two real T components have
$$
 m_{T,R}^2=m_T^2+g_T f=8\lambda^2v^2,\qquad
 m_{T,I}^2=m_T^2-g_T f=8\xi\lambda^2v^2 .
$$
Only the charged q scalars have the holomorphic splitting $g f$ at this order. The Z scalars and the charged Dirac pairs are at $m_D$. For $h,\gamma$ weak and comparable, $b_q=g f/m_D^2=(1-\xi)\lambda\gamma/h^2\ll1$. There are two charged complex scalars at each of $m_D^2\pm gf$ in the four-component q block. The lighter scalar states are lower than the fermion resonance and carry unit $\mathsf B$. At weak coupling with no lower charged bound state the charged spectral edge is
$$
 \boxed{\Delta_{\mathsf B}^2=[h^2-(1-\xi)\lambda\gamma]v^2,
 \quad
 \frac{\Delta_{\mathsf B}^2}{\mathcal F}
 =\frac{h^2}{2\alpha\lambda}-\gamma\alpha .}
$$
Soft Goldstinos can accompany this edge. It is not a gap of the whole theory. The fermion-plus-Goldstino width and the existence of a separate isolated charged spinor pole are not assumed. The real charged branch notation above means real Cartesian coordinates paired into complex charge eigenstates, never a self-conjugate charged particle.

At fixed $\lambda,\gamma,\xi$, replacing h by $c h$ while keeping $c^2 h^2>(1-\xi)\lambda\gamma$ leaves the leading vacuum and the Goldstino scale unchanged. It changes $\Delta_{\mathsf B}^2$ by $(c^2-1)h^2v^2$. Even a gauge-derived spontaneous scale and a definite symmetry assignment alone do not fix that ratio.

## 4. Matching the same gauge operator onto the spinor and scalar channels

Differentiate the effective superpotential at fixed $A,R,X,Y,Z$ and fixed other electric sources. The patch coordinates need no explicit holomorphic $\Lambda_h$ in their definition. To leading weak order
$$
 O_t=\gamma\frac{\Lambda_h^4}{A}(\alpha X-\beta Y)
      -\frac{\bar D^2}{4}\,\partial_t K_{\rm eff}+\cdots .
$$
The term written with $K_{\rm eff}$ is suppressed in the classical weak Higgs metric, which has no explicit t at fixed A,R. It is required for radiative matching. The vacuum subtraction $\sqrt2v$ in T is made **after** differentiating. Differentiating a moving vacuum label instead would spuriously move strength between the terms. The leading spinor and top expectation are
$$
 \chi_{O_t}=\lambda v^2(\alpha\psi_X-\beta\psi_Y)+\cdots,\qquad
 \langle F_{O_t}\rangle=-\alpha\lambda v^2 f=-f^2/2 .
$$
Accordingly $r_t=-f/2$ and $W_t=f^2/4$. This checks the sign and factor of two independently, since $V=2\lambda\gamma(1-\xi)|\Lambda_h|^4$ has $\partial_t V=V/2$ at fixed conjugate t. A real displacement of the same coordinate gives $dV/d\lambda_R=V$, not $V/2$. The leading holomorphic phase variation is stationary. Taking CP real at the selected point enforces stationarity of the odd parameter in a CP-preserving normalization.

Thus in the normalization of the [calibration paper](GOLDSTINO-CALIBRATION.md) the matched source should give
$$
 \boxed{\quad
 \kappa_R=-1/f^2,\quad \kappa_I=0,\quad
 K_R=1/(16W_t^2),\quad \sqrt{\mathcal F}=(4W_t)^{1/4}
 \quad\text{at leading weak order}.\quad}
$$
The absolute numerical relation $r_t=-f/2$ is model and coordinate dependent. The general ratio in §1 remains the appropriate calibration when anomalous running and threshold mixing change it. With $t'=t/4=\ln(\Lambda_h/\mu)$ and equal real and conjugate displacements, $O_{t'}=4O_t,\ r_{t'}=-2f,\ \kappa'_R=-4/f^2$. This reconciles the common factor four between a log-scale deformation and a log-instanton-factor deformation. If a probe couples to the bare field strength squared rather than the two top components of the matched operator, this conversion is insufficient.

The same spinor correlator has a leading narrow resonance at $m_T$ with leading weight $W_Y=\beta^2\lambda^2v^4$. Sum both Majorana components of the Dirac pair if resolving them as separate eigenfields. This gives a neutral-sector test in the leading weak spectrum,
$$
 \boxed{\frac{W_Y}{W_t}=\frac{1+\xi}{1-\xi}
 =\frac{m_{T,R}^2+m_{T,I}^2}{m_{T,R}^2-m_{T,I}^2},
 \qquad 2m_T^2=m_{T,R}^2+m_{T,I}^2 .}
$$
Here the T scalars can also be probed by the gauge-invariant meson A. In the top component of the displayed leading source the linear terms are
$$
 F_{O_t}\supset \lambda v^2
       \big[\beta m_T T^\dagger+(\sqrt2/v)\alpha f T\big] .
$$
Both terms matter. The second comes from the derivative of $1/A$ multiplying the nonzero auxiliary expectation. Substituting $T=(T_R+iT_I)/\sqrt2$, the absolute coefficients on $T_R,T_I$ are $2\lambda^2v^3$ and $2\xi\lambda^2v^3$. A real top source couples to the former with twice its coefficient, an imaginary top source to the latter with twice its coefficient. The imaginary source therefore excites a massive state even though its constant variation does not change the vacuum energy. These are narrow-resonance readings in the weak model, with finite-momentum operator mixing to be included beyond leading order.

The unbroken continuous R assigns charge one to G and zero to the top source. It excludes equal-helicity Goldstino pairs. The opposite-helicity two-body scalar matrix element vanishes by helicity and Lorentz invariance. The four-body R-neutral sector is therefore particularly suitable for the differential calibration. Only after the loop lifting below can one take the invariant mass S much smaller than *all* other masses squared. Sending a weak coupling to zero at fixed S can invalidate the one-Goldstino expansion.

### Neutral resonances and further residue tests

The Goldstino carries a protected massless pole weight. The massive neutral Dirac pair has the open channel $\psi_T\to T_I G$ since $m_T^2-m_{T,I}^2=g_T f>0$. The one-helicity Yukawa has magnitude $g_T/\sqrt2$, giving a width per unpolarized Dirac particle $|g_T|^2m_T(1-m_{T,I}^2/m_T^2)^2/(64\pi)$ at leading order. $T_R$ can decay to the neutral fermion and a Goldstino. In the effective one-field Kähler action the X scalar has the interaction $-(m_X^2/2f)X^\dagger GG+\mathrm{h.c.}$ up to a phase. Its width to two identical Goldstinos is $m_X^5/(32\pi f^2)$. All these widths can be parametrically narrow. Use complex poles or an explicit narrow-resonance prescription for these states. A fitted real-axis spectral area must account for continuum interference. A four-point coupling of unstable particles is defined by a multi-resonance residue and a low-momentum matching convention. Infinite-time LSZ on these states is unavailable.

Write $J_R=F_{O_t}+F_{O_t}^\dagger$ and $J_I=i(F_{O_t}-F_{O_t}^\dagger)$. Let $U_R,U_I$ be their respective leading squared couplings to $T_R,T_I$. The two terms in $F_{O_t}$ linear in T are $\lambda v^2[\beta m_T T^\dagger+(\sqrt2/v)\alpha f T]$. Thus
$$
 \sqrt{U_R}=4\lambda^2v^3,\qquad \sqrt{U_I}=4\xi\lambda^2v^3.
$$
With $W_Y=\beta^2\lambda^2v^4$ the same normalized source predicts
$$
 \boxed{\frac{\sqrt{U_R}}{m_{T,R}^2}=\frac{\sqrt{U_I}}{m_{T,I}^2}=\frac v2,
 \qquad U_R=2m_{T,R}^2(W_t+W_Y).}
$$
This adds a neutral consistency test to the benchmark spinor ratio and fixes the leading canonical $v$ without a charged input. The first equality also follows by adiabatically differentiating $A=v^2$ in its radial and phase directions. For dressed quantities one must include wavefunction derivatives, contact-induced operator mixing and the specified resonance prescription.

### A charged-pair onset of the same neutral source

There is a direct model check above the Goldstino region. In the leading canonical patch write $q_a=(q_{aR}+i q_{aI})/\sqrt2$ and $m_-^2=m_D^2-gf$. The Hermitian real top component contains
$$
 J_R\supset -\lambda\gamma v^2\operatorname{Re}\sum_a q_a^2
             +4\lambda^2v^3 T_R .
$$
The first coefficient follows from $\alpha F_X-\beta F_Y$, including *both* auxiliary equations. Varying the lighter scalar squared mass in the $T_R$ direction gives $v(h^2+2\lambda\gamma\beta^2)$. Thus the form factor for each real lighter pair is
$$
 C_-(S)=\lambda\gamma v^2+
 \frac{4\lambda^2v^4(h^2+2\lambda\gamma\beta^2)}{S-m_{T,R}^2} .
$$
At zero transfer it gives $-m_-^2/2$, as required by the sign convention and the derivative of the mass squared. At $4m_-^2\gg m_{T,R}^2$ the two terms add. The four real modes are two complex charge-conjugate pairs. With $\Pi\sim\int d\rho/(S+Q^2)$ their leading contribution is
$$
 \frac{d\rho_{J_R}^{\rm pair}}{dS}=\frac{\sqrt{1-4m_-^2/S}}{8\pi^2}|C_-(S)|^2
 \quad(S>4m_-^2).
$$
It is an exclusive onset above the already nonzero neutral Goldstino weight. It is not a gap of this scalar correlator. Assume stable lightest charged particles and perturbative final-state interactions. The height is more delicate than the location. A local kinetic response of order $m_D^2\partial_t\log Z_q$ can exceed the direct $\lambda\gamma v^2$ in a long hierarchy and must be matched before using this height. An event selection on the pair, or an analysis of coupled regular channels, is needed to interpret an inclusive cusp.

The lighter neutral radial force can introduce another scale. With trilinear $g_R=v(h^2+2\lambda\gamma\beta^2)$ its nonrelativistic Yukawa strength is of order $g_R^2/(16\pi m_-^2)$. If this times $m_-/m_{T,R}$ becomes large, threshold resummation and neutral bound states of a charged particle and antiparticle can matter. In the finite-splitting hierarchy of §7 it is of order $\gamma^2\sqrt\eta$ at fixed interior ratios and tends to zero. A claim of a perturbatively pointlike pair cut in the logarithmic scaling alone needs a separate final-state estimate.

## 5. Inferring the charged threshold from two neutral measurements

The X scalar is a pseudomodulus. Its mass and its leading nonlinear response come from the same charged multiplets. For each of the four pairs $q_a,Z_a$ the supersymmetric Hessian at constant X is
$$
 {\cal M}(X)=\begin{pmatrix}gX&m_D\\m_D&0\end{pmatrix}.
$$
For $b_q\ll1$ calculate first at order $f^2$ in the potential. The [one-loop Kähler insertion](https://arxiv.org/pdf/hep-th/9605149#page=5) for a pair is
$-\operatorname{tr}[{\cal M}^\dagger{\cal M}\log({\cal M}^\dagger{\cal M}/\mu^2)]/(32\pi^2)$ up to scheme terms at most quadratic in X. With $w=|gX|/m_D$, $u=\operatorname{arsinh}(w/2)$, its squared masses are $m_D^2 e^{\pm 2u}$. The field-dependent term beyond the scale logarithm is
$$
 4u\sinh(2u)=2w^2+\frac{w^4}{6}-\frac{w^6}{60}+O(w^8).
$$
Choose a unit kinetic coefficient at the origin. Writing $N=4$, the leading charged contribution is
$$
 K_{\rm light}=|X|^2-a|X|^4+b|X|^6+\cdots,\qquad
 a=\frac{N g^4}{192\pi^2m_D^2},\qquad
 b=\frac{N g^6}{1920\pi^2m_D^4}.
$$
The sign of $a$ is positive. Since $K_{X\bar X}=1-4a|X|^2+9b|X|^4$, the potential near zero has
$$
 V_{\rm light}=f^2\,[1+4a|X|^2+(16a^2-9b)|X|^4+\cdots] .
$$
The squared pseudomodulus mass $m_X^2=4a f^2>0$ gives the needed local stability. Every other scalar already has positive tree curvature at the stationary point, including the phase mode for $\xi>0$. R symmetry leaves the X origin stationary even when the real condensate shifts perturbatively. The negative leading quartic of this expansion does not diagnose the global potential outside its radius of applicability.

The two parameters a and b are two independent neutral measurements. The lowest component of $O_t$ has nonzero overlap $f/2$ on the X scalar. Its complex pole gives $m_X$. A four-point function with the same interpolator, matched at the corresponding resonance poles, measures the threshold self-interaction of X with its conjugate. Define $c_4$ by the local potential $c_4|X|^4$. The contact vertex for two X and two conjugate fields is $-4i c_4$. Separate derivative terms by low-energy matching in the same R-linear unit-normalized field coordinate. At threshold the derivative contribution scales as $a m_X^2=O(a^2 f^2)$, one loop down from $b f^2$ for the stated hierarchy. Pole widths, rescattering and other higher orders must be small or matched. Equivalently one can determine the local metric and its two Taylor coefficients in supersymmetric matching. R symmetry and canonical normalization remove holomorphic coordinate freedom beyond a phase for a single charge-two coordinate at this order. A non-supersymmetric off-shell redefinition without transforming the kinetic action must not be used to assign a physical meaning to a potential coefficient by itself.

At first nonzero loop order $a=m_X^2/(4f^2)$, $b=-c_4/(9 f^2)$. The displayed $16a^2$ term alone is not a two-loop matching prescription. The two measured moments eliminate the unknown common Yukawa and charged mass,
$$
 \boxed{\quad
 g^2=\frac{192\pi^2}{10N}\frac{a^2}{b},\qquad
 m_D^2=\frac{192\pi^2}{100N}\frac{a^3}{b^2},\qquad
 \frac{\Delta_{\mathsf B}^2}{\mathcal F}
 =\frac{192\pi^2 a^3}{100N b^2\mathcal F}
  -\sqrt{\frac{192\pi^2 a^2}{10N b}} .
 \quad}
$$
The final expression uses the predicted splitting about the leading supersymmetric envelope $m_D$. Relative loop corrections to this envelope may exceed a tiny splitting. Resolving the two nearby charged masses from this bridge requires a tighter error hierarchy than predicting their common scale. This ratio is dimensionless. Both $m_X^2/\mathcal F$ and $c_4$ are neutral readings, with the normalization of $\mathcal F$ fixed by §1. It is unnecessary to use a charged pole, an equal-mass neutral member of the charged family or any baryonic comparison quantity. In this charge convention **every** mixed messenger carries $\mathsf B$.

With just $a$ one could rescale $g\to c g,\ m_D\to c^2m_D$ and leave $a$ fixed while $b\to b/c^2$. Even the neutral tree spectrum can be held fixed by choosing fixed $\xi,\lambda,v$, taking $\gamma\to c\gamma,\ h\to c^2 h$ and $|\Lambda_h|^4\to|\Lambda_h|^4/c$. This infinitesimal deformation preserves $f$ and $m_T$ and demonstrates why a second neutral loop reading, or independently fixed vertex information, matters. For the one-gauge-source normalization only, the simpler h variation of §3 already suffices.

There is also a third independent, higher-point prediction under the degenerate messenger assumption. Expanding one more term,
$$
 4u\sinh(2u)=2w^2+\tfrac16w^4-\tfrac1{60}w^6+\tfrac1{420}w^8+\cdots .
$$
Thus the coefficient $-c|X|^8$ in the metric potential obeys $ac/b^2=10/7$ at this order. For independent canonical pairs with different masses or couplings, positive spectral moments imply $ac/b^2\ge10/7$ by Cauchy, with equality only if $g_i^2/m_i^2$ is common to all nonzero pairs. Indeed the three weights summed in the coefficients, apart from numerical constants, are $g_i^4/m_i^2,\ g_i^6/m_i^4,\ g_i^8/m_i^6$. The neutral spinor-to-scalar ratio in §4 is a lower-point discriminant that does not require this six-scalar test.

## 6. Stability and precision requirements

For general nonnegative one-loop curvature of stable renormalizable models with R charges zero and two, see [Curtin, Komargodski, Shih and Tsai, equations 3.12–3.13](https://arxiv.org/pdf/1202.5331#page=5). Here one can check strict lifting of X in each coupled canonical block directly, including a finite splitting in the neutral radial multiplet. For either pair $(q,Z)$ or $(T,Y)$ let $m,g_*$ denote its fermion mass and X coupling, respectively. At $T=Y=q=Z=0$ and fixed X the holomorphic scalar splitting has rank one, with entry $g_* f$ on the first field. The positive Schur complement at zero momentum is $m^2\pm |g_* f|$. In the neutral block $|g_T f|/m_T^2=(1-\xi)/(1+\xi)<1$. The charged inequality is the one in §3. For either positive block the one-loop potential relative to X zero is
$$
 \begin{aligned}
 V_1(X)-V_1(0)&=\frac12\int\frac{d^4p_E}{(2\pi)^4}
 \log\frac{1-|g_*f|^2 R_X(s)^2}{1-|g_*f|^2/(s+m^2)^2},
 \\
 R_X(s)&=\frac{s+m^2}{(s+m^2)^2+s|g_* X|^2},\qquad s=p_E^2 .
 \end{aligned}
$$
This follows by taking the determinant lemma for the two real scalar blocks and subtracting the unsplit fermions. The derivative in $|X|^2$ is strictly positive and ultraviolet convergent. Hence the radial correction reinforces local stabilization even when its splitting is not infinitesimal. At leading small splitting this integral gives $|g_*|^4 f^2/(48\pi^2m^2)$ for the curvature per pair, in agreement with §5. In a Higgs patch the integral above the matching scale is part of the threshold matching. For $m_D,m_T\ll m_V\sim g_h(v)v$ the missing high-momentum piece of this subtracted curvature is parametrically small under weak matching.

A useful hierarchy is $\lambda/\gamma\to0$, $h/\gamma$ fixed of order one, $\gamma,h\ll g_h(v)\ll1$, with $\xi$ in a compact interior interval and Yukawa logarithms controlled. For example take $\lambda/\gamma=\epsilon$, $\gamma\sim h\sim1/\ln(1/\epsilon)$, $v/|\Lambda_h|\sim\epsilon^{-1/4}$ and $g_h(v)$ asymptotically free. The Higgs masses remain parametrically above the transmutation scale. Even if a neutral singlet mass falls below $|\Lambda_h|$, the gauge group has already been fully Higgsed at v. There is no lower unbroken gauge sector becoming strong at that scale. Below the Higgs threshold the weak neutral and charged chiral EFT remains applicable. The leading charged loop gives $m_X^2/m_T^2=O(\gamma^2/(16\pi^2))$. Invariant masses in the four-Goldstino measurement must be taken to zero before sending this hierarchy to a degeneracy.

At fixed $\xi$ the inverse moments from the light radial multiplet are smaller than the charged ones by $O((\lambda/\gamma)^2)$ at $h/\gamma=O(1)$. This holds for each of the displayed moments since $g_T\sim\lambda,\ m_T\sim\lambda v$ and the finite radial splitting only changes bounded functions away from the zero-curvature endpoint. Effects beyond the leading $f^2$ expansion in the charged loop are $O(b_q^2)$ relative. Ordinary weak threshold, wavefunction and vertex corrections, finite higher loop terms, and the heavy Higgs Kähler matching must also be assessed. In particular any independent local $|X|^4, |X|^6$ terms must be smaller than a and b, respectively. This is a stronger requirement than mere positivity of the metric. It is justified perturbatively in the renormalizable weak-Higgs construction with a sufficiently high cutoff and no independent singlet-sector strong physics. A generic composite theory with arbitrary additional Wilson coefficients would fail this step. The sign of a local $|X|^6$ term by itself is not a universal SUSY theorem.

The calculable branch is locally stable. The singlet bound of §3 is an exact algebraic minimum of the stated canonical constrained potential, and the rank obstruction excludes a finite supersymmetric vacuum on that moduli description. Those facts are not a nonperturbative proof that no remote region, unknown ultraviolet completion or other noncanonical branch lowers the energy. The exact asymptotic Ward and cut interpretations require a stable selected broken vacuum, or their perturbative reading on a branch whose lifetime and scale separation justify the measurement. The lower-order shift-vector identities should not be confused with a proof of infinite-time stability.

## 7. Exact inversion in the stable one-loop mass block

There is no need to expand in the relative splitting to invert the displayed charged-loop contribution. This is a result for the specified canonical one-loop block, with any independently determined neutral terms removed and the matching prescription held fixed. The weak hierarchy justifying charged dominance in the gauge model may itself restrict the attainable splittings.

Write $M=m_D^2$, $G=|g|^2$, $\beta=\sqrt G\,f/M\in(0,1)$ and $A_N=N/(32\pi^2)$. In the local potential let $c_1$ be the mass squared coefficient of $|X|^2$ and $-c_2$ the coefficient of $|X|^4$ from the N identical charged pairs. Use the same external-field normalization as in §5. For $n\ge1$ put
$$
 H_n(\beta)=\int_0^\infty t\,dt
 \left(\frac{t}{(1+t)^2}\right)^n
 \left[(1-r)^{-n}+(1+r)^{-n}-2\right],
 \qquad r=\frac{\beta}{1+t}.
$$
With $t=s/M$, the logarithm in §6 is the sum of $\log(1+l/(1-r))$ and $\log(1+l/(1+r))$ minus twice $\log(1+l)$, where $l=tG|X|^2/[(1+t)^2 M]$. Thus the signed coefficient of $|X|^{2n}$ is $(-1)^{n+1}c_n$ with
$$
 c_n=\frac{A_N}{n} M^2 (G/M)^n H_n(\beta).
$$
All $H_n$ are positive. Expanding in $r$ under the integral gives
$$
 H_n=2\sum_{k\ge1}\binom{n+2k-1}{2k}
 \mathrm B(n+2,n+2k-2)\,\beta^{2k}.
$$
For $n=1,2$ the respective coefficients of $\beta^{2k}$ are
$$
 a_k=\frac4{(2k-1)(2k)(2k+1)},\qquad
 b_k=\frac{12}{(2k)(2k+2)(2k+3)} .
$$
The first terms recover $c_1=4af^2$ and $c_2=9bf^2$ at small splitting in the notation of §5.

The dimensionless data now fix exactly one admissible splitting if they are consistent. The equation for it is
$$
 \boxed{\quad
 \frac{(c_1/f)^4}{8A_N c_2^3}
 =R(\beta)=\frac{H_1(\beta)^4}{\beta^4 H_2(\beta)^3}.
 \quad}
$$
In fact $b_k/a_k=3(2k-1)(2k+1)/[(2k+2)(2k+3)]$ increases strictly. Under the probability weights proportional to $a_k\beta^{2k}$ this ratio has positive covariance with k. Consequently $\partial_{\log\beta}\log H_2\ge\partial_{\log\beta}\log H_1$. Also $\partial_{\log\beta}\log H_1$ increases with $\beta$ by the variance formula. Its endpoint value is $H'_1(1)/H_1(1)<3$, because
$$
 H'_1(1)=\sum_{k\ge1}\frac4{(2k-1)(2k+1)}=2,\qquad H_1(1)>2/3.
$$
It follows that $\partial_{\log\beta}\log R<-1$ throughout the stable range. The image is $(R(1),\infty)$ since $R\asymp\beta^{-2}$ at zero and both endpoint series converge. Equality at the finite end gives a massless charged scalar, outside the assumed class. The inverse loses at most one unit of log accuracy in $\beta$ per unit of log error in R. The edge itself remains sensitive when $1-\beta$ is small.

Once the two neutral coefficients and f are supplied,
$$
 G=\sqrt{\frac{2c_2}{A_N H_2(\beta)}},\qquad
 M=\frac{\sqrt G\,f}{\beta},\qquad
 \Delta_{\mathsf B}^2=M(1-\beta).
$$
This predicts all higher neutral coefficients of this block. In particular
$$
 \frac{c_1c_3}{c_2^2}=\frac{4H_1 H_3}{3H_2^2}.
$$
The formula is exact in the mass splitting at this loop order. It does not remove higher loops, noncanonical contacts, radial contamination, threshold matching or uncertainty in the multiplicity. A measurement outside the image is a direct consistency test of the assumed block and subtractions.

### Counting the degenerate charged pairs from neutral observables

One can even leave N unspecified if the third neutral potential coefficient is available. The six-scalar reading for $c_3$ must be matched after subtracting reducible light exchanges at the same normalization. Two quartic vertices connected by an X propagator of virtuality of order $m_X^2$ contribute at order $c_2^2/m_X^2=c_3/Q$, comparable to the local term even in the weak limit. The ratio $Q=c_1c_3/c_2^2$ determines the splitting independently of the multiplicity. For the canonical one-loop block the exact range is
$$
 \frac{640}{567}<Q<
 \frac{4(4\log 2-2)(24\log 2-82/5)}{3(4\log 2-7/3)^2}
 \simeq 1.25749.
$$
The endpoints are excluded. At the lower end use the first term of each series. At the upper end elementary partial fractions give $H_1(1)=4\log2-2$, $H_2(1)=4\log2-7/3$ and $H_3(1)=24\log2-82/5$. The lower end corresponds to the small-splitting test of §5.

Here is a short finite rational proof of strict increase. Put $s=\beta^2$, $F_i(s)=H_i(\beta)/s$ for $i=1,2,3$. The coefficients at power $s^{k-1}$ are $a_k,b_k$ above and
$$
 d_k=\frac{24}{(2k+3)(2k+4)(2k+5)}.
$$
They are positive and bounded by $3/k^3$. For the partial polynomial $P_i$ through $k=128$, the tails of $F_i,F_i'$ are bounded on $[0,1]$ by
$$
 U(s)=\frac{3s^{128}}{2\cdot128^2},\qquad
 V(s)=\frac{3s^{127}}{128},
$$
using integral comparisons. Both polynomials and their first derivatives are nondecreasing. On $l=j/64$, $r=(j+1)/64$, $j=0,\ldots,63$, bound the logarithmic derivative with respect to s from below by
$$
 \frac{P'_1(l)}{P_1(r)+U(r)}+
 \frac{P'_3(l)}{P_3(r)+U(r)}-
 2\frac{P'_2(r)+V(r)}{P_2(l)}>\frac3{100}.
$$
The minimum of these 64 rational lower bounds occurs on the last interval and exceeds $0.0313$. The [exact rational verifier](goldstino-moments.cpp) implements the finite inequality. Its build command is in the source header. The calculation is short enough to specify in full.

~~~text
evaluate(i,s):
    value = 0
    slope = 0
    for k from 128 down to 1:
        slope = s*slope + value
        value = s*value + coefficient(i,k)
    return value,slope

for j from 0 to 63:
    l,r = j/64,(j+1)/64
    for i from 1 to 3:
        A[i],B[i] = evaluate(i,l)
        C[i],D[i] = evaluate(i,r)
    test = B[1]/(C[1]+U(r)) + B[3]/(C[3]+U(r))
    assert test - 2*(D[2]+V(r))/A[2] > 3/100
~~~

Consequently $Q$ is injective on the stable branch. Solve it for $\beta$, then compute
$$
 \boxed{N=4\pi^2\,\frac{(c_1/f)^4}{c_2^3R(\beta)}.}
$$
This has to be a positive integer in the identical-pair model. The specified gauge theory predicts four. With these neutral inputs the charged threshold and the remaining coefficients are predictions. At small $\beta$ the deviation of Q from its lower endpoint is only of order $\beta^2$. Corrections to the matched ratios must be smaller than that deviation for a meaningful count. If the masses or couplings differ among pairs, the single-block inversion does not apply.

### A weak limit with a resolved splitting

A second hierarchy keeps the count test away from its small-splitting endpoint. Take $\eta=\lambda/\gamma\downarrow0$, fix $\xi$ and a desired $\beta=b_q$ in compact subintervals of $(0,1)$, and choose
$$
 \gamma=\eta^r,\qquad r>1/2,\qquad
 h^2=\gamma^2\eta\,\frac{1-\xi}{\beta}.
$$
Here $\beta$ is the splitting parameter of this section, distinct from the singlet mixing coefficient of §2. The vacuum bound still holds strictly and $v/|\Lambda_h|=\eta^{-1/4}$. Match the small Yukawa couplings at the Higgs scale. Under the weak Higgs and metric hypotheses in §6,
$$
 m_D\asymp\gamma\sqrt\eta\,v,\quad
 m_T\asymp\eta\gamma v,\quad
 \frac{m_X^2}{m_T^2}=O\left(\frac{\gamma^2}{16\pi^2\eta}\right)\longrightarrow0 .
$$
The charged block remains below the gauge Higgs scale and above the radial scale. Its relative splitting is finite. Thus the charged expansion in powers of $f$ in §5 must be replaced by the exact logarithm. The radial block has a finite splitting too. Its contribution to $c_n$ relative to the charged block at fixed n is
$$
 O\left[\left(\frac{m_T}{m_D}\right)^4
 \left(\frac{g_T^2/m_T^2}{g^2/m_D^2}\right)^n\right]=O(\eta^{n+2}).
$$
A mixing curvature with Y of order $m_X^2$ shifts the light eigenvalue relatively by at most order $m_X^2/m_T^2$ when the heavy neutral inverse remains bounded in units of $m_T^{-2}$. The same condition controls tree elimination of Y induced by the charged one-loop potential in a neighborhood of the origin. At tree level the valley is flat in X, with $Y=T=0$ along it. At a fixed small $|gX|/m_D$ one insertion of the one-loop potential gives its restriction to that valley. Relaxation of the other coordinates requires two insertions and an inverse heavy Hessian. In units $m_D/|g|$ for the scalar coordinates the charged loop is of order $m_D^4/(16\pi^2)$ and the neutral quadratic energy on that scale is of order $m_T^2 m_D^2/g^2$. Their ratio vanishes.

These estimates concern fixed low-order coefficients. They assume the absence of independent contact terms of competing size, the matched kinetic metric, and negligible or subtracted corrections from the more massive fields. In this hierarchy the charged edge scales as $\Delta_{\mathsf B}^2/f=\gamma\alpha(1-\beta)/\beta$. It tends to zero. The regime gives a controlled way to distinguish different neutral moment ratios without claiming a prediction of the physical neutron scale.

### Backreaction and the matching accuracy needed for the count

A useful estimate of the leading enhanced correction follows from the neutral partner Y. Write $\zeta=\beta_{\rm sing}/\alpha$ with $\beta_{\rm sing}=\sqrt{(1+\xi)/2}$ and $u=|X|^2$. To this accuracy the potential at fixed X is
$$
 m_T^2|Y|^2+V(|X-\zeta Y|^2),\qquad V(u)=c_1u-c_2u^2+c_3u^3+\cdots .
$$
Stationarity gives $Y=\zeta X V'(u)/m_T^2$ to first order. Substitution gives $V_{\rm eff}(u)=V(u)-\zeta^2u V'(u)^2/m_T^2$ at the next order. Thus for $k=\zeta^2 c_1/m_T^2$ the three coefficients change by the relative amounts $-k,-4k,-(6+4/Q)k$. In this approximation
$$
 Q_{\rm eff}=Q+(Q-4)k+O(k^2+\eta k).
$$
A T displacement enters the charged supersymmetric mass at relative order $T/v$. At $|X|\sim\sqrt\eta\,v$, its tadpole is smaller by $O(\sqrt\eta)$ than the Y tadpole and the off-diagonal neutral tree Hessian is of relative order $\sqrt\eta$. This accounts for the quoted order of the T relaxation. The formulas give the enhanced potential correction in the same canonical coordinate. They do not include other threshold or kinetic effects of comparable order.

A generic independent Kähler contact $|X|^4/M_*^2$ produces a relative correction to $c_1$ of order $16\pi^2\eta v^2/(\gamma^2 M_*^2)$ in this hierarchy. That ratio grows at fixed $M_*/v$ for $r>1/2$. Such contacts must be absent in the renormalizable input, sufficiently suppressed, or independently matched. More generally $k_n|X|^{2n+2}/M_*^{2n}$ produces relative uncertainty of order $16\pi^2 |k_n|\eta^n(v/M_*)^{2n}/\gamma^2$. A perturbative hard matching with a factor $\gamma$ on each external X leg and $M_*\sim g_hv$ would instead give $O((\gamma^2\eta/g_h^2)^n)$ for the effect of this loop-generated operator. Independent coefficients in a composite action need their own bounds. For a count of N all residual errors must keep the inferred multiplicity interval narrower than the separation between competing integers.

## 8. Summary of independent tests

1. The source residue in this logarithmic convention is $-\mathcal F/2$ at leading order. Its four-Goldstino response gives $K_R=1/(16W_t^2)$ and vanishing constant imaginary variation. The general same-source ratio can also be used beyond leading order when the matching assumptions hold.
2. The normalized massive-to-massless spinor weights and the two radial scalar masses obey the relation in §4. This tests that the threshold and Goldstino strength arise from the same gauge deformation without any charged input.
3. At fixed neutral tree response varying h changes the charged threshold. Two independent low-energy neutral scalar readings remove that freedom at leading weak order. The charged edge in §5 and the higher-moment condition then test the common-loop mechanism. The construction provides no universal number for a baryon-to-breaking ratio.
4. The massless Goldstino, visible matter parity and the charged hypercolour edge refer to different states and different channels. A nonzero scalar gauge-source response still implies support down to zero under the calibration hypotheses. It is not a strictly positive gauge-source gap.
