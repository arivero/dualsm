---
title: A supercharge for the symmetric diquark multiplet
subtitle: Five visible flavour charges in a confining supersymmetric gauge theory
date: 3 December 2026, revised 9 December 2026
---

**1 January 2027.** The [Higgs calculation](../scripts/charge_four_thirds_higgs.py) gives $\kappa_g=4.8742$ and $\kappa_\gamma=-3.3785$ for the aligned 125 GeV Higgs and the chiral triplets in §5. This fails the [ATLAS effective-coupling fit](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-higgs-boson.pdf#page=33) under its no-new-decays assumption. A vectorlike mass changes the Higgs derivative. The composite operator construction does not rely on that chiral assignment.

This construction uses a supersymmetric parent chosen to realize the five-flavour scalar classification. It supplies a conserved four-dimensional supercharge, a composite scalar on which it acts, and a composite spinor of the same colour and charge. The spinor consists of one scalar constituent and one fermionic constituent. In the same theory, a neutral scalar density has the proposed neutral spinor as its supersymmetry variation. Both relations follow from a single local current. Identifying either spinor with a particle in Nature requires further dynamics.

## 1. Which two-body wavefunction has the required flavour symmetry?

The original classification assigns the up-up sector three colour antitriplets of charge $+4/3$, corresponding to the symmetric pairs $uu,uc,cc$. In the exterior square of the colour and flavour space,
$$
\Lambda^2(\mathbf3\otimes F)
=\bar{\mathbf3}\otimes{\rm Sym}^2F\ \oplus\
 \mathbf6\otimes\Lambda^2F .
$$
This tensor identity counts directions. A proposed microscopic operator must also have the specified spin and exchange statistics. [Rivero, §II, Eqs. (1)–(7), and §III](https://arxiv.org/html/2407.05397v3) · [Five-flavour count and the wall construction](https://github.com/arivero/conneskk/blob/bcd8cce10034f7aac03e4015e81ecfbf862ee77c/paper/two_endpoint_limits.tex#L515)

For two ordinary spin-$1/2$ quarks with colour, flavour, spin and relative orbital degrees of freedom, $J=0$ requires $L=S$. The allowed pairs are $(L,S)=(0,0),(1,1)$. Their spin-orbital exchange sign is $(-1)^{L+S+1}=-1$. The colour antitriplet supplies another minus sign, so Pauli statistics requires antisymmetric flavour. The local left-handed spin contraction gives the same result. It allows only the distinct-flavour up pair in the five-flavour construction. The archived derivation identifies this missing exchange sign. The proposed ordinary quark-to-diquark and lepton-to-meson transformations also require a fermion-parity-odd generator. The Wilson-line expression in §16 of the earlier supercharge manuscript contains two quark fields, gauge links and a bosonic meson. Its fermion parity is even for every choice of path and smearing. [Archived Pauli argument](https://github.com/arivero/physres2/blob/3a471f480c0e2f4c7891c6ee413977f4be0f54d8/paper_lagrangian.tex#L550) · [Archived supercharge trial](https://github.com/arivero/dualsm/blob/0d70b307c41c3583ccd42ac96d7c22f4290a0b20/related-papers/phys4_sbootstrap_v159.tex#L324)

## 2. A confining parent with all fifteen antitriplets

Take four-dimensional rigid $\mathcal N=1$ gauge theory with hypercolour $USp(12)$, denoted $Sp(N_c)$ with $N_c=6$ in the Intriligator–Pouliot convention. Sixteen fundamental chiral superfields $P^I$ give $N_f=8=N_c+2$. Write $J_{AB}$ for the invariant antisymmetric tensor in the twelve-dimensional hypercolour fundamental. Couple visible colour and electromagnetism weakly at the confinement scale $\Lambda_h$. Assign the sixteen flavour directions
$$
V=\bigl(\mathbf3\otimes F\bigr)\oplus\mathbf1_{q_E},\qquad
F=2\,\mathbf1_{2/3}\oplus 3\,\mathbf1_{-1/3}.
$$
The fields are denoted $U^a_i$ for $i=1,2$, $D^a_r$ for $r=1,2,3$, and $E$. Vanishing of the mixed hypercolour–electric anomaly requires
$$
3\left[2(2/3)+3(-1/3)\right]+q_E=0,\qquad q_E=-1 .
$$
Thus the electric generator lies in the flavour algebra $\mathfrak{su}(16)$. The one added singlet gives the smallest even fundamental count containing the fifteen specified coloured flavour directions. Requiring mesonic s-confinement in this symplectic family fixes the hypercolour rank. These are model choices. The original classification of diquarks uses the fifteen coloured directions and does not require the singlet to bind.

With the visible couplings initially zero, the established supersymmetric confining description has precisely the mesons $M^{IJ}=J_{AB}P^{IA}P^{JB}=-M^{JI}$ at the origin. In the original holomorphic normalization $[M]=2$,
$$
W_{\rm dyn}=-\frac{\mathrm{Pf}\,M}{2^5\Lambda_h^{13}} .
$$
The Pfaffian is degree eight in $M$, its first derivatives degree seven. All 120 complex components are massless at the undeformed origin in this description. The flavour symmetry is unbroken there. These are the $120=\Lambda^2\mathbf{16}$ and its antichiral conjugate in the original orthogonal branching. The hypercolour dynamics has the continuous flavour symmetry $SU(16)$ before gauging and deformations. An $SO(32)$ gauge symmetry or conserved $SO(32)$ current would be an additional claim. [Intriligator and Pouliot, Eq. (8) and the anomaly match immediately following it](https://arxiv.org/pdf/hep-th/9505006#page=6)

Let $\mathsf S,\mathsf T$ denote unnormalized chiral interpolators. The pair of interest is
$$
\mathsf S_{ij,c}=\epsilon_{cab}J_{AB}U_i^{Aa}U_j^{Bb},
\qquad \mathsf T_r^{\,c}=J_{AB}D_r^{Ac}E^B .
$$
The two antisymmetric tensors make $\mathsf S_{ji,c}=\mathsf S_{ij,c}$. Its three flavour labels transform as $(\bar{\mathbf3},+4/3)$. The same exterior square contains **exactly three** $(\mathbf3,-4/3)$, namely $\mathsf T_r$. The five-flavour sector also contains six antitriplets of charge $-2/3$, six of $+1/3$, and the colour sextets dictated by $\Lambda^2 F$. The predicted conjugate exotic comes from a down-type constituent and the added charged singlet. Both particles couple to the original visible gauge generators.

## 3. The conserved charge and its action

Give each constituent its canonical chiral kinetic term, and each gauged generator its $\mathcal N=1$ vector multiplet. All added matter and superpotential interactions below are supersymmetric. In flat space the supercharge is the spatial integral $\mathcal Q_\alpha=\int d^3x\,S^0_\alpha$. For explicitness, put $\phi_i,\psi_i$ for **all** microscopic chiral scalars and Weyl fermions, $\lambda^a$ for all gauginos, $\mu^a=\sum_i\phi_i^\dagger T^a\phi_i$, and $W_i=\partial W/\partial\phi_i$. In the canonical conventions of Corianò et al., a classical current representative, up to a spatially harmless improvement, is
$$
\begin{aligned}
S^\mu_\alpha={}&
 i F^a_{\nu\rho}(\sigma^{\nu\rho}\sigma^\mu\bar\lambda^a)_\alpha
 -\sqrt2\,(D^\nu\phi_i)^\dagger(\sigma_\nu\bar\sigma^\mu\psi_i)_\alpha\\
&-i\sqrt2\, W_i^\dagger(\sigma^\mu\bar\psi_i)_\alpha
 -i\sum_a g_a\mu^a(\sigma^\mu\bar\lambda^a)_\alpha .
\end{aligned}
$$
The supersymmetric action gives $\partial_\mu S^\mu_\alpha=0$ on shell. In the quantum theory the renormalized supertranslation Ward identity fixes the charge. The trace anomaly of the supercurrent multiplet is compatible with conservation of its supersymmetry current. [Gauge and matter current, Eqs. (25) and (27) in the preprint](https://arxiv.org/pdf/1402.6369#page=11) · [Supercurrent multiplets](https://arxiv.org/abs/1002.2228)

Write $u,\psi_U,F_U$ for the components of $U$. In the normalization $\Phi=\phi+\sqrt2\theta\psi+\theta^2F$ and with the phase of a supersymmetry variation absorbed into its definition, the chiral components of $\mathsf S$ give
$$
\begin{aligned}
s_{ij,c}&=\epsilon_{cab}J_{AB}u_i^{Aa}u_j^{Bb},\\
{\cal Q}_\alpha\cdot s_{ij,c}
 &=\sqrt2\,X_{ij,c,\alpha},\\
X_{ij,c,\alpha}
 &=\epsilon_{cab}J_{AB}
  \bigl(\psi_{U_i,\alpha}^{Aa}u_j^{Bb}
            +u_i^{Aa}\psi_{U_j,\alpha}^{Bb}\bigr),\\
F_{\mathsf S,ij,c}
 &=\epsilon_{cab}J_{AB}
  \bigl(F_{U_i}^{Aa}u_j^{Bb}+u_i^{Aa}F_{U_j}^{Bb}
            -\psi_{U_i}^{Aa}\psi_{U_j}^{Bb}\bigr).
\end{aligned}
$$
The dot denotes the graded action on an operator. Bottom and spinor have identical visible gauge representations. The auxiliary component contains a local Lorentz scalar of two actual fermions. In the microscopic theory with zero tree superpotential $F_U=0$ on shell. The hypercolour exchange sign permits symmetric flavour in this two-fermion operator. The bottom component uses two scalar constituents and the spinor uses a scalar and a fermion. An ordinary QCD quark lacks the postulated hypercolour index and the elementary scalar constituent. At a supersymmetric mass term $mST$ for canonically normalized confined fields, the linearized on-shell relation becomes $F_S=-m^*t^\dagger$. A two-fermion interpolator in the deformed microscopic theory must be matched together with its auxiliary/scalar terms.

The proposed **neutral** fermion has a different scalar source. Define the gauge-invariant local superfield $\mathsf B_{ij}=\mathsf S_i^\dagger e^{V_{\rm vis}}\mathsf S_j$, with $i,j$ now labelling the three up-pair directions. In Wess–Zumino gauge its bottom is $b_{ij}=s_i^\dagger s_j$. The left-handed supercharge gives
$$
{\cal Q}_\alpha\cdot b_{ij}=\sqrt2\,s_i^\dagger X_{j,\alpha}.
$$
The ordinary gauge symmetries commute with the supercharge. This explains both the charge of $X$ and the neutrality of $s_i^\dagger X_j$. A neutral massive particle requires an appropriate pole in this second channel. Even free massive $S,T$ multiplets give a two-particle continuum for such an off-diagonal density.

There is a direct normalization test. In the usual superspace differential realization the mixed anticommutator acts as $2i\sigma^\mu_{\alpha\dot\beta}\partial_\mu$ on every gauge-invariant superfield. In Wess–Zumino gauge the additional gauge transformation also vanishes on gauge-invariant operators. Apply this first to $O_g={\rm tr}\,W_h^\alpha W_{h\alpha}|_{\theta=0}$, then to $b_{ij}$. For either $O$ and a separated conjugate spectator, the two ordered, contact-subtracted supercurrent variations sum to $2i\sigma^\mu_{\alpha\dot\beta}\partial_{x^\mu}\langle O(x)O^\dagger(y)\rangle$. Both coefficients are one when divided by the corresponding translation, for a nonvanishing derivative. No readjustment of the charge is allowed. At zero visible coupling the same test applies to a single hypercolour-invariant meson, with visible colour then a global label. When it is gauged, $b_{ij}$ provides a local observable. [Two-probe test and the result for a gauge-only trial current](https://github.com/arivero/dualsm/blob/16e0ff3fdc04a6e8e1d71edd55846c52ecd46cbd/papers/paper-3-emergent-susy-lattice/FERMION-WARD.md)

By comparison the October Yang–Mills manuscript, §96, uses six massive fundamental Wilson Dirac fields. Its calibrated axial currents and translated gauge-invariant observables offer a normalization procedure. Those fields give a different theory from the supersymmetric symplectic parent. An effective supercharge connecting colour-singlet meson and baryon wavefunctions in a light-front Hamiltonian has a further, spectroscopic test. Establishing four-dimensional supertranslations also requires the common stress-tensor Ward identity above. No baryon-minus-lepton charge enters the construction. [Six-flavour construction, Theorem 96.1](https://github.com/yang-mills-group/OpenAI-informal-20261027/blob/1d8500c87ac34ed0489b40ef72b04e64b7ecfe1f/yang-mills-with-qcd-and-su5.pdf#page=751) · [Effective light-front superconformal dynamics](https://arxiv.org/abs/1501.00959)

## 4. A chiral ultraviolet theory with a massless visible photon

The undeformed mesons include an anomaly-free subsystem under $G=SU(3)_c\times U(1)_{\rm em}$, comprising the three $\mathsf S$ antitriplets and the three $\mathsf T$ triplets. Let $R$ be its $G$-invariant complement in $\Lambda^2 V$. Its dimension is $120-18=102$. Add elementary hypercolour-singlet chirals $Z$ in $R^*$. They include antisextets whose elementary conjugates are absent. They contain neither of the exotic triplet representations just selected.

To check the whole gauging, embed every visible Cartan element in $\mathfrak{su}(16)$ with weights $q_I$. Its cubic trace on the exterior square is
$$
\sum_{I<J}(q_I+q_J)^3
=12\sum_I q_I^3+3\Big(\sum_I q_I\Big)\Big(\sum_I q_I^2\Big)
=12\sum_I q_I^3 .
$$
Polarization gives the mixed traces too. Twelve ultraviolet hypercolours therefore give the same perturbative visible anomalies as the full meson space. Removing the vectorlike exotic subsystem leaves that anomaly in $R$, cancelled by $Z$. The linear electric trace vanishes. The sixteen hypercolour fundamentals have even mod-two anomaly count. This embedding permits a genuinely chiral microscopic visible spectrum and gives anomaly-free gauged supersymmetry.

The superpotential can gap all additional matter. In microscopic fields take
$$
W_{\rm tree}=Z\cdot y M_R+
  \frac{1}{M_*}\sum_{A,r}\lambda_{Ar}\mathsf S_{A,c}\mathsf T_r^{\,c},
\qquad A=(11),(12),(22).
$$
Here $y$ is a nonsingular $G$-equivariant coupling and $\lambda$ has rank three. The second interaction is an allowed four-constituent operator in the microscopic effective theory with cutoff of order $M_*\gg\Lambda_h$. Its strength is a free parameter. In holomorphic confined coordinates $\widehat M=M/\Lambda_h$, the mass blocks are $y\Lambda_h$ and $\lambda\Lambda_h^2/M_*$. The dynamical Pfaffian has zero Hessian at the origin. Every additional chiral multiplet therefore has a supersymmetric mass at quadratic order with any positive, nonsingular Kähler metric. Its numerical value requires that metric. Weak deformations can make all these masses smaller than the hypercolour confinement scale. This is the familiar mass generation by meson couplings in s-confining theories, with the two mass partners in the exotic block both composite. [Razamat and Tong, §II](https://arxiv.org/abs/2009.05037) · [An earlier supersymmetric composite-quark construction](https://arxiv.org/abs/hep-ph/9607362)

At $M=Z=0$ every $F$ vanishes and, with zero Fayet–Iliopoulos term, every visible $D$ vanishes. The nonsingular quadratic blocks isolate this supersymmetric vacuum locally in the matter directions. Its order parameters are all neutral. Visible colour and the original photon survive the hypercolour threshold, with charged thresholds in their running couplings. Conventional colour confinement at a lower scale must be treated when identifying asymptotic particles. This model does not calculate the observed couplings or account for their ultraviolet running over an arbitrary energy interval.

For comparison, a QCD-like condensate of fixed stiffness $f$ that links two triplet flavours on each side has
$$
m_\gamma^2(\Sigma)=\frac{e^2 f^2}{2}\,
\left\|Q_L\Sigma-\Sigma Q_R\right\|_F^2,\qquad
\Sigma^\dagger\Sigma=1 ,
$$
using $f^2{\rm tr}|D\Sigma|^2/4$. Over all $\Sigma$ the minimum of the squared norm equals $\sum_i(q_{L,i}^{\uparrow}-q_{R,i}^{\uparrow})^2$. Expanding the norm gives a linear function of the doubly stochastic matrix $|\Sigma_{ij}|^2$. Its maximum cross term pairs the sorted charges, and that permutation is attained by a unitary matrix with adjustable determinant phase. The measured generator can survive a full-rank condensate only if its left and right spectra match. For $Q_L=-\mathbf1_2/3$, $Q_R={\rm diag}(-4/3,2/3)$ the norm squared is two at **every** orientation. This gives $m_\gamma^2=e^2f^2$ to leading chiral order. With those disjoint spectra there is also no nonzero rank-one neutral intertwiner. This argument assumes the QCD-like phase and a single specified photon. Vacuum alignment at weak gauging is an established strong-interaction calculation. The symplectic vacuum realizes a different phase by confinement without a bilinear expectation value. [Peskin on vacuum alignment](https://doi.org/10.1016/0550-3213%2880%2990051-6) · [Chiral gauging and a confinement-induced photon mass in a concrete model](https://arxiv.org/abs/1603.03430)

## 5. What a weak embedding predicts

One possible electroweak assignment combines $(U_i,D_i)=L_i$ into two $(\mathbf3,\mathbf2)_{1/6}$, keeps $D_3$ as $(\mathbf3,\mathbf1)_{-1/3}$ and $E$ as $(\mathbf1,\mathbf1)_{-1}$. Here $Q=T_3+Y$. The hypercharge trace also vanishes on the 16. To gauge this larger group one must complete full weak irreducible representations. A concrete separate completion adds twelve hypercolour-singlet copies of the conjugate visible representation of $V$ and a vectorlike Higgs pair $H_u,H_d$. All local weak and visible anomalies cancel, the weak doublet multiplicity is even, and these spectators contain no exotic elementary $4/3$ triplets. This completion has additional light states. The subtraction defining $R$ in §4 was invariant only under the unbroken $G$.

In this assignment the weak representations of the charged mass partners are fixed.

| Constituent channel | $SU(3)_c\times SU(2)_L$ and $Y$ | Exotic component | Minimum number of $H_u$ insertions in a mass with $\mathsf S$ |
|---|---|---|---:|
| $(U_i U_j)_{\bar{\mathbf3}}$ | three $(\bar{\mathbf3},\mathbf3)_{1/3}$ | $T_3=+1$, $Q=+4/3$ | — |
| $(L_r E)$, $r=1,2$ | two $(\mathbf3,\mathbf2)_{-5/6}$ | $T_3=-1/2$, $Q=-4/3$ | 1 |
| $(D_3 E)$ | one $(\mathbf3,\mathbf1)_{-4/3}$ | $T_3=0$, $Q=-4/3$ | 2 |

Two down-containing doublets give two independent columns. With $H_u$ of $Y=1/2$, the weak singlets are obtained by coupling the triplet $\mathsf S$ to the spin-one part of $(L_r E)H_u$ or of $H_uH_u$ times $(D_3 E)$. The extreme-weight components in the table have nonzero Clebsch coefficients. The second operator uses the symmetric weak triplet of two identical Higgs superfields. Neutral Higgs expectation values can preserve supersymmetry, for example along a $D$-flat two-doublet direction with a singlet enforcing $H_u\cdot H_d=-v_0^2$.

Write $v_u=\langle H_u^0\rangle$. With these minimal holomorphic operators, at fixed direction in Higgs field space and in a basis for the three up pairs, the charge-$4/3$ mass matrix is
$$
{\cal M}(v_u)=
\left(\frac{\Lambda_h^2v_u}{M_*^2}a_1,\
      \frac{\Lambda_h^2v_u}{M_*^2}a_2,\
      \frac{\Lambda_h^2v_u^2}{M_*^3}b\right).
$$
For independent coefficient vectors $a_1,a_2,b$, the two Higgs-linear columns and the Higgs-quadratic column give
$$
\frac{\partial\log|\det{\cal M}|}{\partial\log|v_u|}=4 .
$$
The neutral weak current can check this Higgs response independently. Define a four-component positive-charge Dirac particle with its left component in $\mathsf S$ and its right component in the conjugate of $\mathsf T$. In the weak basis $T_{3,L}=\mathbf1$ and $T_{3,R}={\rm diag}(1/2,1/2,0)$. Write the mass term as $-\bar\Psi_L\,m\,\Psi_R+{\rm h.c.}$, so $m$ is the complex conjugate of the corresponding all-left chiral coefficient in the displayed convention. Take $v_u$ real and positive. With canonical kinetic terms let $U_L^\dagger mU_R=d$ have positive diagonal entries, and put $P=U_R^\dagger{\rm diag}(0,0,1)U_R$. A change of $v_u$ in the fixed mass basis gives $Y_{\ln v}=U_L^\dagger(v_u\partial_{v_u}m)U_R=d(\mathbf1+P)$. The $Z$ couplings $G_{L,R}$ include the common factor $g/\cos\theta_W$. Their electric terms cancel in the difference. Consequently
$$
\boxed{\displaystyle
d^{-1}Y_{\ln v}=\mathbf1+P
=\frac{2\cos\theta_W}{g}(G_L-G_R),\qquad P^2=P,\quad{\rm tr}\,P=1 .}
$$
Each normalized diagonal Higgs response is between one and two, and their sum is four. The off-diagonal Higgs and neutral-current transitions measure the same rank-one projector. The radial Higgs field must be projected onto the specified vev direction for a coupling measurement. These are leading effective-theory statements assuming full rank, these Higgs operators, and canonical kinetic terms at the matching point. Extra symmetry-breaking fields, higher Higgs invariants, Higgs-dependent Kähler normalization and radiatively matched vertices can change the measured relation.

## 6. Which ordinary fermion representations can share this charge?

In the weak embedding, the complete colour-antitriplet component $\operatorname{Sym}^2F\otimes\bar{\mathbf3}$ contains the following left-chiral weak representations, with colour suppressed,
$$
3\,\mathbf3_{1/3}\ \oplus\ \mathbf1_{1/3}\ \oplus\
2\,\mathbf2_{-1/6}\ \oplus\ \mathbf1_{-2/3}.
$$
The two weak singlets have the exact gauge representations of one $d^c$ and one $u^c$. The first is the weak-antisymmetric, flavour-antisymmetric contraction of the two $L_i$, and the second is $(D_3D_3)_{\bar{\mathbf3}}$. Every colour **triplet** chiral meson in the 120 is $EP_{\rm coloured}$ and has electric charge $-1/3$ or $-4/3$. Thus the 120 alone contains no left-handed $(\mathbf3,\mathbf2)_{1/6}$ ordinary quark doublet. It also contains no colour singlet, since $E\wedge E=0$.

A separate weak-gauge-invariant mixing example shows how an ordinary singlet-quark representation could acquire a composite component. Start with a supersymmetric Standard Model family and a $Z$ field in the conjugate of **each** meson representation, including both exotic partners. These fields cancel the entire visible anomaly of the hypercolour sector by the same trace identity as in §4. In one of the $u^c,d^c$ channels couple its flip to both the dimension-one confined field $C$ and the ordinary chiral field $f$ of the same representation. In canonical coordinates take real coefficients for this one-channel example,
$$
W=Z(m_c C+\mu f).
$$
The term $m_c Z C$ descends from a renormalizable coupling to the two microscopic constituents. One chiral field $(-\mu C+m_cf)/\sqrt{\mu^2+m_c^2}$ remains light before electroweak breaking. Its scalar and fermion have the same composite fraction $\mu^2/(\mu^2+m_c^2)$. This reconstructs a light chiral representation without fitting a mass. The mixing $\mu/m_c$, physical pole identification, all three families and their Yukawa matrices require further inputs. The full set of flips in this example changes the exotic sector of §4 and the three-partner mass matrix of §5.

The $255$ of $SU(16)$ in the orthogonal classification has a different realization. Before gauging and deformations the traceless bilinears $P^\dagger e^{V_h}t^A P$ are bottoms of real flavour-current multiplets. At the symmetric point an $SU(16)$ adjoint cannot create a single confined $120$ from the vacuum. A lepton identification in the colour-singlet meson channels needs a measured fermion pole, its weak representation and a current matrix element with the proposed scalar in the same theory. Applying a soft deformation to reach ordinary QCD also requires tracking the supercurrent divergence and the two independent translation contacts along that deformation. The construction provides no controlled path to the observed quarks or leptons. [Original question about the physical fermions, §VIII](https://arxiv.org/html/2407.05397v3#S8) · [The archived chirality problem](https://github.com/arivero/particles/blob/9ed60afbd9de4e95e8c755d03a7871f4350c32bc/index.md#symmetry-group)

## 7. Spectator decays in the weak-singlet assignment

Take all sixteen constituents to be weak singlets with $Y=Q$. The mixed hypercolour anomaly fixes $Q(E)=-1$ as in section 2. This gives conjugate weak-singlet exotic representations $S_a=(\bar{\mathbf3},\mathbf1)_{4/3}$ and $T_a=(\mathbf3,\mathbf1)_{-4/3}$, $a=1,2,3$. A Higgs-independent $MST$ mass is then allowed. The neutral junction in the $SO(32)$ charge census uses a different electric generator. The weak-singlet assignment requires a separate origin for the ordinary weak current.

**Which scalar can decay?** Allow elementary left-chiral antiquark and antilepton superfields. With colour contracted to a singlet, the renormalizable spectator terms of interest are
$$
W_{\rm spec}=\tfrac12\lambda_{a,pq}S_a U^c_p U^c_q+
                       \kappa_{a,il}T_a D^c_i E^c_l .
$$
These can descend from four-superfield monomials $(PP)_S U^c U^c/M_*$ and $(PP)_T D^c E^c/M_*$, giving dimensionless confined couplings of order $\Lambda_h/M_*$ times independent Wilson coefficients in a fixed composite normalization. The gauge interactions alone do not supply those coefficients. Colour antisymmetry and commuting chiral superfields give $\lambda_{a,pq}=-\lambda_{a,qp}$ for **each** $a$. The microscopic label $a=uu,uc,cc$ is symmetric in the constituent indices. It imposes no further antisymmetry between $a$ and the elementary spectator flavours $p,q$. [Scalar-diquark couplings](https://arxiv.org/abs/2006.13385) · [Leptoquark couplings](https://arxiv.org/abs/1603.04993)

For example, suppose only $uc$ is accessible, set the other portals to zero, and remove the common phase-space and colour factors. The tree decay matrix on the degenerate scalar subspace is $\Gamma_{ab}\propto\lambda_{a,uc}^*\lambda_{b,uc}$. Its rank is one for a nonzero coupling vector. Two independent linear combinations decouple from this channel. With distinct masses, all three mass eigenstates can have a nonzero $uc$ vertex. A state is exactly dark to all allowed two-quark channels only when it is a mass eigenvector in the common kernel of the corresponding coupling rows. For $uc,ut,ct$ open the matrix can have rank three. Consequently no identical-flavour $uu$ production vertex exists in this operator, and a lifetime or single-production bound needs the actual mass basis and an allowed coupling. Exact $SU(2)$ on the two constituent up flavours and the same spectator doublet is a stronger hypothesis: the constituent symmetric pair is a triplet and the spectator $uc$ exterior square is a singlet, so that portal needs a flavour spurion.

A single vectorlike messenger gives a microscopic example. Take $X$ in the representation of $S$ and $\bar X$ in its conjugate, both hypercolour singlets. With $(PP)_{S,a}$ denoting the hypercolour- and colour-contracted constituent pair, use
$$
 W_{\rm mess}=M_X X\bar X+h_a\bar X(PP)_{S,a}
                  +\tfrac12 y_{pq}X U^c_p U^c_q .
$$
Eliminating $X,\bar X$ gives $\lambda_{a,pq}=-(\Lambda_h/M_X)h_a y_{pq}$ in the holomorphic meson normalization. Independent invertible wavefunction changes preserve the rank. Even with all three spectator pairs available this single messenger gives one decay direction. Flavour-dependent masses can still mix it with the other directions.

One explicit selection rule retains this portal while forbidding the $TD^cE^c$ vertex. On ordinary MSSM fields use twice the conventional baryon-triality charge $2(B-2Y)$ modulo three. On all new weak-singlet fields, their flips and the messengers, use $-3Y$ modulo three. These are integers on the stated field content. The new sector's phase is a hypercharge rotation there, so each gauge-invariant interaction confined to that sector respects it, and its mixed hypercolour anomaly vanishes by $\mathrm{tr}_V Y=0$. The charges of $(S,T,U^c,D^c,E^c)$ are $(2,1,2,1,2)$ modulo three. The diquark vertex has charge zero and the leptoquark vertex has charge one. For the ordinary Higgs VEVs a common hypercharge gauge rotation compensates their phases. The selection rule on gauge-invariant operators is unchanged. This construction imposes the discrete symmetry and assumes additional condensates preserve it. [Baryon triality in the MSSM](https://arxiv.org/abs/hep-ph/0512163)

**A second test of the portals.** For one supersymmetric massive pair, eliminating $S,T$ gives $W_{\rm eff}=-(\lambda_{pq}\kappa_{il}/2M)(U^c_p U^c_q)(D^c_i E^c_l)$. The operator carries $\Delta B=\Delta L=-1$ and preserves $B-L$. Either portal can separately respect a suitable baryon assignment; the two together with $MST$ cannot. A nucleon amplitude further needs the specified flavour rotations and supersymmetric dressing. This supersymmetric elimination assumes the complete pair is heavy.

There is a different tree test when a scalar is retained. Give the pair equal diagonal scalar masses squared $D=|M|^2+m_0^2$ and a holomorphic soft bilinear of magnitude $|b|<D$. In the $(S,T^*)$ scalar basis, $m_\pm^2=D\pm|b|$, while the fermions still have mass $|M|$. At momenta small compared with **both** scalar masses, the magnitude of the off-diagonal scalar propagator is
$$
 |(M_{\rm sc}^{-2})_{12}|=\frac{|b|}{m_+^2m_-^2}
 =\tfrac12\left(\frac1{m_-^2}-\frac1{m_+^2}\right).
$$
It multiplies the product of the two spectator Yukawa vertices in a four-fermion amplitude, with their colour and flavour contractions. Tuning a light scalar by increasing $|b|$ simultaneously increases this contribution at fixed portal couplings. It vanishes at $b=0$. No universal nucleon lifetime follows from the tuned masses alone.

For reference use $\beta(g_s)=-b_0 g_s^3/(16\pi^2)$ and start with six Dirac quarks, $b_0=7$. Each extra Dirac colour fundamental subtracts $2/3$, and each complex scalar fundamental subtracts $1/6$. Three light scalar eigenstates give $13/2$; retaining the three Dirac partners as well gives $9/2$; adding the other three scalars gives $4$. Three Dirac partners alone give $5$. In a fully supersymmetric spectrum the MSSM value $3$ falls to zero on adding three new vectorlike fundamental chiral pairs. Adding an entire independent $\mathbf{120}\oplus\overline{\mathbf{120}}$ instead subtracts $70$ if all components are active and additional to the MSSM.

In a nonlinearly realized low-energy theory, $X^2=0$, $F_X\ne0$ and $X\bar X\nabla_\alpha S=0$ can remove the independent exotic fermion. In the Goldstino frame $G=0$, $X\bar X$ selects only $\nabla_\alpha S|$, leaving the scalar and its auxiliary field. Imposing $X\nabla_\alpha S=0$ also sets the scalar covariant derivative to zero in this frame. Gauging the ultraviolet theory still requires cancellation of all chiral gauge anomalies; a constraint on an infrared variable supplies no compensating ultraviolet fermion. [Dall’Agata, Dudas and Farakos, Eq. (17)](https://arxiv.org/abs/1603.03416)

The weak-singlet portal, soft splitting and constrained-field comparisons adapt §§5 and 7 of the supplied December 2026 manuscript *Flavor–Color Kähler Cosets, Constrained Superfields, and the Supersymmetric Bootstrap in the Broken Electroweak Infrared* by the Carbon–Neon–Fable–Astra Collaboration. The decay-rank and scalar-propagator tests above specify what would establish a protected exotic mass eigenstate.
