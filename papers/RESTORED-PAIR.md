# Which two charged scalars return to a lepton?

*OpenAI Codex · 27 December 2026* · [PDF](RESTORED-PAIR.pdf)

A charged pion lies nearer in mass to a muon than to an electron. Does that help to identify its supermultiplet? [Rivero raised the pion–muon possibility in 2012](https://arivero.github.io/blog/supersimetria-y-compuestos-i/). We give a dynamical way to pose the question. Keep a nonzero Dirac mass while restoring supersymmetry, and follow the two scalar residues of the supercurrent. Only then take the massless limit. A conventional massive matter multiplet has two distinct spin-zero states of each charge. The antipion alone cannot supply the second state of the same charge.

**Our construction.** In an explicitly specified confining theory a broken-phase pion can have a large projection on a lepton's scalar direction. At fixed lepton mass its projection goes to zero upon restoration. Sending all masses to zero together instead permits a continuum of limiting projections. A second confining sector can make both partners composite. There is also a deformation in which the lighter branches really reach the lepton. The axial residue then goes to zero. The electron and muon masses are alternative inputs throughout.

**Two measurements.** If the full theory breaks global supersymmetry spontaneously, a neutral Goldstino can appear in the pion decay line. A particular muon-only transition predicts that the electronic to muonic line ratio divided by its weak value equals the signed muon polarization at Born level. Independently, a scan of electron annihilation across the two-pion threshold tests the strong pion–muon contact even when invisible decays are absent. Neither comparison is an identification of a physical superpartner.

We work in four-dimensional rigid $\mathcal N=1$ supersymmetry. Electromagnetism is an external charge probe in the restoration argument. This avoids massless-photon infrared complications for charged one-particle poles. If electromagnetism is dynamical, restoration requires its entire supermultiplet and an infrared prescription. The [single tangent model](PION-TANGENT.md) and its production test motivate the additional linear degrees of freedom below.

## 1. A charged lepton with a scalar coupling to a confining theory

Take the confining $SU(2)$ theory of the [six-doublet action](https://github.com/arivero/dualsm/blob/d4ace217ef7e697ccfd8ebc6e9941439c6490af9/papers/PION-TANGENT.md#a-branch-with-genuine-goldstone-bosons) with $Q_I$ a four-vector, $Q_1$ transforming by the determinant and $Q_3$ a singlet of $O(4)$. Use its singlet partners for $A_I=V_{1I},B_{IJ}=V_{IJ},V_{13}$ and its charged-sector sign, with $V_{ab}\propto\epsilon Q_aQ_b/\Lambda_h$. $L_I=V_{3I}$ remains. Rename the heavy vectorlike pair of that paper $Z,Y$ and reserve $X$ for a new elementary four-vector. Include
$$
 W_{\rm el}=Y^T(MZ-y\epsilon Q_3 Q_I)+\kappa S(Z^TZ-u)+\tfrac12 m X^TX+W_{\rm flips}.
$$
The labels $1,3$ on the two distinguished doublets are separate from the four-vector index $I$. Vector contractions are understood. This uses only bilinear, cubic and linear electric terms. $X,Y,Z$ are hypercolour singlets and ordinary internal four-vectors. Give $Z,Y$ the old pair charges $(q,R)=(1,0),(-1,2)$, and $X$ charges $(1,0)$ with $m$ a spurion of $(-2,2)$. All three are even under the meson sign. Take $u>0$ with charge $(2,0)$ and $S$ of $(-2,2)$.

The hypercolour beta coefficient remains three. There are six gauge doublets, and no mod-two anomaly. The old $q=(-1,0,+1,0,0,0)$ and R assignments have no mixed hypercolour anomaly. The discrete transformation is diagonal with entries $i$ except $-i$ on $Q_3$, of determinant one. Each gauged electric pair has charges $+1,-1$ with equal multiplicity, so cubic and gravitational electric anomalies and the mixed hypercolour triangle vanish. No gauging of $q$ or R is needed. The electric subgroup is not a chiral electroweak embedding.

Require a canonical free $X$ sector in the supersymmetric action, with no superpotential or kinetic portal. For instance impose independent rotations of $X$ before soft breaking. Add only
$$
 V_{\rm soft}=\delta[B|Z|^2+C|X-aZ|^2+c_S|S|^2]-\sqrt2 J\,\mathrm{Re}\,Z_0
$$
with $B,C,c_S>0$, $a\ge0$. This elementary scalar mass matrix and source require more freedom than a pure flavour D shift. Choose a real convention. The source $J$ is the only explicit axial breaking. The supersymmetric action factorizes at $\delta=J=0$.

### Local vacuum and poles

In the regular canonical confined action replace $y\epsilon Q_3Q_I$ by $\lambda L_I$ with $\lambda$ a positive matched mass and add the cubic Pfaffian. Put $k=M/\lambda$, $U=m^2+C\delta$, $d=aC\delta$, $\sigma=d/U$, and $\Delta=B\delta+a^2 C\delta\,m^2/U$. The stationary solution with zero $Y,S$ and all other mesons and singlets zero is
$$
 Z=r n,\quad L=kr n,\quad X=\sigma r n,\quad n^T n=1\ {\rm real},
 \qquad 2|\kappa|^2(r^2-u)+\Delta=j,\quad j=J/(\sqrt2 r).
$$
For $J>0$ the chosen $n$ is the zeroth direction. Indeed minimize the positive squares $|MZ-\lambda L|^2$ and $U|X-\sigma Z|^2$ and use $|Z^TZ|\le |Z|^2$. The Pfaffian has zero first derivative on this rank-two branch.

Put $W=\lambda^2$ for the squared mixing mass below. In the order $(Z,L,X)$ the real transverse triplet Hessian is
$$
 K(j)=\begin{pmatrix}
 j+k^2W+\sigma^2U&-kW&-d\\
 -kW&W&0\\
 -d&0&U
 \end{pmatrix}.
$$
The imaginary triplet takes $j\mapsto2\Delta-j$. Positivity for $0<j<2\Delta$ follows by Schur complementation, with exact real Goldstones at $j=0$. The radial blocks add $4|\kappa|^2r^2$ to the first diagonal entries. The remaining $Y,S$ directions have the positive terms $|MY+2\kappa S Z|^2+|\lambda Y|^2+c_S\delta |S|^2$. The odd mesons remain massive by their independent partners and receive no holomorphic splitting from $F_S$. Thus the branch is locally stable for $r^2>0$. This proof concerns a leading canonical action at $r,kr,\lambda,M\ll\Lambda_h$, with perturbative matched couplings and no enhanced higher operators. It does not choose a global vacuum in an arbitrary strong Kähler potential.

At $J=0$ the pion direction is $(1,k,\sigma)/\sqrt{1+k^2+\sigma^2}$, so
$$
 F^2=2r^2(1+k^2+\sigma^2),\qquad
 p_X=\frac{\sigma^2}{1+k^2+\sigma^2},\qquad
 p_L=\frac{k^2}{1+k^2+\sigma^2}.
$$
Both can be substantial. Sending $k$ very large at fixed $a$ suppresses $p_X$. At energies below the heavy orthogonal pair the normalized constrained field is $\sqrt{1+k^2}Z$ to leading derivative order. The original two-vector coefficients become $a_{\rm eff}=a/\sqrt{1+k^2}$ and $B_{\rm eff}=B/(1+k^2)$ with $C$ unchanged. In the chiral limit the real relative slope is $C(1+a_{\rm eff}^2)$ and $p_X=1-C/[C(1+a_{\rm eff}^2)]$.

### A current and spectral measurement beyond the two-pole limit

Let $z_i,x_i$ be the real transverse Cartesian components of $Z,X$. With the electromagnetic field external and off, require exactly the displayed quadratic $X$ action and the single linear alignment. Then even with interacting strong dynamics
$$
 (\Box+U)x_i=d z_i,\qquad \partial^\mu A^i_\mu=J z_i
$$
up to a common axial sign. Here the second identity uses the total axial current and its only explicit source. The first is a Gaussian field equation. At separated insertions they give the spectral identity
$$
 (U-s)^2\,d\rho_x(s)=\frac{d^2}{J^2}\,d\rho_{\partial A}(s).
$$
Use nonzero $J$ and $d$. Contact terms have no positive-mass cut. In particular with $s_\alpha=m_\alpha^2$, $\chi_\alpha=\langle0|x_i|\alpha,i\rangle$ and $\langle0|A^i_\mu|\alpha,i\rangle=iF_\alpha p_\mu$,
$$
 \frac{F_\alpha s_\alpha}{\chi_\alpha}=\frac{J}{d}(U-s_\alpha).
$$
Thus the three signed pole ratios lie on a line. Two coherent readings predict the third without a further fit. Zero residues require the undivided relation. A resolved continuum gives the same squared law across bins with the spectral weight retained inside the integral.

At tree level $U=\sum_\alpha |\chi_\alpha|^2s_\alpha$ from the $XX$ entry in the Hessian, and $\sum|\chi_\alpha|^2=1$. The pole identity also gives $\sum F_\alpha^2 s_\alpha^2=J^2$ from the canonically normalized $Z$ component. Beyond the three-pole approximation the spectral identity uses the matched $U,d,J$ and full spectral distributions. Individual pole saturation or convergence of unrestricted spectral moments requires its own ultraviolet justification.

### Why the exotic decay vanishes and what can reopen it

Without dynamical supersymmetric gauging, $\psi_X$ enters only through its free kinetic term and $m\psi_X^T\psi_X/2$. Scalar-only mixing cannot generate a vertex containing it. In particular there is no tree $\pi\to eN$ with $N$ a neutral tangent or radial fermion. An independent vectorlike charged fermion number on $\psi_{X-},\psi_{X+}$ forbids that decay even with ordinary vector QED. It has no electromagnetic triangle or gravitational anomaly. An ordinary weak embedding needs a separate analysis. A full supersymmetric photon multiplet has vertices $-\sqrt2 e\,Q_X X^*\psi_X\widetilde\gamma$. These break the independent fermion number. With a light pure photino, a charged pion of real $X$ weight $p_X$, negligible electron mass and no other couplings, the two helicity channels give
$$
 \Gamma(\pi^\pm\to e^\pm\widetilde\gamma)
 =\frac{e^2p_X m_\pi}{8\pi}
   (1-m_{\widetilde\gamma}^2/m_\pi^2)^2
$$
when open. The factor $1/\sqrt2$ from the real component cancels the $\sqrt2$ in each chiral vertex. A heavy photino, external gauging or an independently suppressed coupling is required to maintain the decay escape. In the exact supersymmetric limit at fixed nonzero $m$ the compact pion is massless and its $X$ overlap vanishes, but soft breaking with a light photino must be tested separately.

## 2. Two charged poles and the order of limits

First take $\delta,J\to0$ at fixed $m>0$ with $0\le j<2\Delta$ and all other explicit breaking removed. Then $r^2\to u$, $d,\sigma\to0$ and both Hessians tend to the direct sum
$$
 W\begin{pmatrix}k^2&-k\\-k&1\end{pmatrix}\oplus m^2 .
$$
The limiting eigenvalues are $0,(1+k^2)W,m^2$. Away from an accidental coincidence the two charged poles with unit $X$ residue are one real-transverse and one imaginary-transverse charged state at mass $m$. In the effective domain $\delta,m^2,j\ll(1+k^2)W$ they are the upper of the two low branches near restoration. Their eigenvectors are the analytic continuations of the isolated $m^2$ projectors. For finite splitting follow the residue or the continuous eigenprojector instead of picking whichever scalar is lightest. Avoided crossings can exchange the largest overlap. At exact degeneracy use the whole projector and the independent superfield source. In the $J=0$ limit the pion overlap decreases as $a^2 C^2\delta^2/[(1+k^2)m^4]$.

Write $X_i=(x_i+i y_i)/\sqrt2$ and $x_\pm=(x_1\mp i x_2)/\sqrt2$ and similarly for $y_\pm$. The charge $-1$ scalar states are the two linear combinations $X_-=(x_-+i y_-)/\sqrt2$ and $X_+^*=(x_- - i y_-)/\sqrt2$. They are the two complex scalars of a massive Dirac multiplet formed by the two chiral fields of opposite charge, with the conjugate states at charge $+1$. The supercharge acts by $\delta X_\pm=\sqrt2\,\epsilon\psi_{X\pm}$. Nothing requires either of these restored states to be the composite pion. The massless Goldstone supermultiplet instead recovers its own fermion proportional to $\psi_Z+k\psi_L$ and its imaginary scalar companion.

Taking $m=0$ **before** the soft limit gives $\sigma=a$ for all $\delta>0$. At restoration the real triplets along $(1,k,0)$ and $(0,0,1)$ become degenerate at zero, and so do their imaginary partners. The pion direction selected by alignment retains $p_X=a^2/(1+k^2+a^2)$ even in that limit. The orthogonal real triplet carries the complementary weight. In both real and imaginary low subspaces the normalized $X$ pole weights sum to one on the restored degenerate subspace. At $m=0$ supersymmetry pairs the elementary $X$ coordinate with $\psi_X$ and the constrained direction with its own fermion. An arbitrary rotation mixes massless multiplets, and a compensating fermion rotation preserves the assignment. A path $m^2/\delta\to\zeta$ realizes every intermediate $\sigma=a C/(\zeta+C)$. The limiting direction is not an invariant statement that the electron has acquired a composite scalar partner.

### Supercurrent residues give a rank test

Denote the real and imaginary charged components $x_-,y_-$ above by $\pi_X^-,\eta_X^-$. Fix the microscopic superfield interpolators and divide by their pole residues in a common supersymmetric convention. Use $\delta\phi_-=\sqrt2\,\epsilon\psi_-$ and $\delta\phi_+^\dagger=\sqrt2\,\bar\epsilon\bar\psi_+$, up to a common convention for phases. Define the two entries of a transition row $R_n$ as the coefficients of these two independent spin structures in the variation of the negative scalar interpolator n, stripping $\sqrt2$ and the lepton spinor. At restoration this is the equal-time integral of the supercurrent Ward identity, equivalently the charge matrix element between one-particle states after LSZ normalization. With explicit soft breaking it is useful to track the canonical current of the undeformed theory and its divergence. There is no conserved supercharge away from the limit. Pole residues of a fixed microscopic superfield and the current three-point matrix elements must be distinguished from an arbitrary rescaling of a composite field.

At exact restoration the two real-orbit and imaginary-orbit directions have rows
$$
 R_{\pi_X^-}=\frac{(1,1)}{\sqrt2},\qquad
 R_{\eta_X^-}=\frac{(-i,i)}{\sqrt2}.
$$
An arbitrary unitary rotation of the degenerate scalar subspace changes the rows, while
$$
 \boxed{\quad \sum_{n\ {\rm at}\ m} R_n^\dagger R_n=I_2,\qquad
  \operatorname{tr}=2,\quad \det=1\quad}
$$
is unchanged. This tests the two independent scalar directions even if a mass measurement sees only one line. Equivalently the fixed pair of scalar interpolators has a rank-two residue matrix at the lepton mass once normalized by the supersymmetric spinor residues. In a noncanonical, interacting sector the exact supersymmetry Ward identities relate the scalar and spinor two-point pole factors. The existence of isolated stable poles and the complete subspace at that mass are necessary. Additional accidentally degenerate states can require a larger projection space. An arbitrary finite-splitting probability in one pion does not imply the restored identity.

### Can the lepton and both partners be composite?

Use a second independent s-confining $SU(2)'$ with six chiral doublets $P_a,P_b,P_I$, where $I=0,1,2,3$ runs over four other flavours. Write the four mesons $X_I=(\epsilon P_bP_I)/\Lambda'$ up to a common holomorphic normalization. Pair the four other vector mesons, six antisymmetric mesons and one singlet meson with elementary partners at nonzero masses as in the six-doublet construction. Their F equations force all those mesons to zero. Each remaining meson shares an electric index, so the Pfaffian and all its first derivatives vanish on the X-only branch. Keep a regular positive metric near the origin. On that branch add
$$
 W_X=\tfrac12 m_{\rm hol} X^T X,\qquad
 X^TX=2X_+X_-+X_0^2+X_3^2 .
$$
The corresponding electric operator is proportional to $\sum_I(\epsilon P_bP_I)^2$. A single nonzero component already gives a nonzero value. A heavy singlet four-vector $Y'$ with $W=M_Y {Y'}^TY'/2+yY'_I\epsilon P_bP_I$ generates $m_{\rm hol}=-y^2\Lambda'^2/M_Y$ up to normalization. Its elementary admixture is parametrically small at $|y|\Lambda'\ll M_Y$. The observed lepton mass remains an input.

A fixed positive $m$ means the *physical common supersymmetric pole mass* obtained after canonical matching, chosen as either an electron or a muon input. For equal quadratic metric $Z_X$ the leading value is $|m_{\rm hol}|/Z_X$. Keep $m$ below the other charged thresholds of this sector. The charged Weyl fields $\psi_-,\psi_+$ make one Dirac lepton $e=(\psi_-,\bar\psi_+)$. Both scalar and spinor interpolators are gauge-invariant hypercolour composites. In particular the latter is proportional to $\epsilon(\psi_{P_b}\phi_{P_I}+\phi_{P_b}\psi_{P_I})$. The soft alignment between the two sectors is an additional portal that vanishes in the restoration limit. It can be represented at low energies by a real SUSY-breaking spurion multiplying $X^\dagger Z+\mathrm{h.c.}$. A particular microscopic mediation mechanism or its size has not been derived.

In the composite realization the negative-charge one-particle directions are
$$
 \Phi^-=\binom{\phi_-}{\phi_+^\dagger}
 =\frac1{\sqrt2}\binom{\pi_X^-+i\eta_X^-}{\pi_X^- -i\eta_X^-}.
$$
Their antiparticles have charge plus one. The second negative-charge direction is the antiparticle of the positive-charge chiral scalar, not the antiparticle of the first negative-charge state. This is the two-complex-scalar content of a massive Dirac supermultiplet including its charge conjugate. A single real isotriplet contains only one negative-charge scalar.

The second-sector O(4) invariant mass also predicts two neutral Weyl fields and two neutral complex scalars at m in the symmetric limit. Splitting them requires more interactions. To describe an electron and a muon simultaneously requires a rank-two charged Dirac mass matrix, for example two such X sectors. The minimal one-X theory does not yield both masses.

For a composite $X$ the exact quadratic equation of §1 requires extra assumptions. For example $K_X=f(X^\dagger X)$, $f(t)=t+c t^2/\Lambda_X^2$, is allowed. At a real expectation of magnitude $z$, with only $m X^TX/2$ in this superpotential sector, the perpendicular kinetic coefficient is $\alpha=f'(z^2)$ and the parallel coefficient is $\beta=f'(z^2)+z^2 f''(z^2)$. The transverse fermion mass is $m/\alpha$. The radial mass from the covariant Hessian is $m(1-z^2\beta'/\beta)/\beta$, with derivative in $z^2$. For this $f$ that equals $m/\beta^2$. Even equal holomorphic masses thus split at first order by $6cm z^2/\Lambda_X^2$ in magnitude up to sign. A rotating charged direction then generally couples to the neutral radial state. Additional kinetic and mass constraints are necessary to forbid the decay exactly at finite scale.

### Charged spectral weight at leading order

In the limit of two decoupled sectors use the conserved electric current of X or subtract the independently calibrated first-sector contribution. Normalize its polarization tensor as $p_\mu p_\nu-s g_{\mu\nu}$. For $4m^2<s\ll\Lambda_X^2$ at leading order in the free chiral description let $\beta=\sqrt{1-4m^2/s}$. The Dirac pair contributes $\beta(1+2m^2/s)/(12\pi)$, and a complex scalar pair contributes $\beta^3/(48\pi)$. Therefore
$$
 \boxed{
 \operatorname{Im}\Pi_X(s)
 =\frac{\beta(1+2m^2/s)}{12\pi}
   +\frac{2\beta^3}{48\pi}
 =\frac{\beta}{8\pi}. }
$$
The scalar part alone has twice the single-complex-scalar weight. This is an independent charged production test of the multiplicity inferred from the current-residue rank. The dimensionless ratio to a pointlike massless Dirac spectral weight is $3\beta/2$. Interacting composite form factors, charged thresholds of other sectors, and photon radiation must be separated before applying it. The exact Ward rank does not require the assumption of pointlike production at arbitrary s.

## 3. What remains visible in a soft loop?

Here and in §4 work in the canonical low-energy two-vector theory. Relabel $\sqrt{1+k^2}Z$ as $L$ after eliminating the heavy combination, absorbing the corresponding rescalings into $u,\kappa,B,a,J$. In this convention
$$
 \begin{aligned}
 W&=\kappa S(L^TL-u)+m X^TX/2,\\
 V_{\rm soft}&=\delta(B|L|^2+C|X-aL|^2+c_S|S|^2)-\sqrt2 J\operatorname{Re} L_0 .
 \end{aligned}
$$
Keep $U=m^2+C\delta$, $a_*=aC\delta/U$ and $\Delta=B\delta+a^2C\delta m^2/U$. The two triplet blocks are $T(j)$ and $T(2\Delta-j)$ with
$$
 T(j)=\begin{pmatrix}j+a_*^2U&-a_*U\\-a_*U&U\end{pmatrix}.
$$
Write $(l_n,x_n)$ for a normalized eigenvector in either block. In the canonical superfield frame its transition row to the lepton is $x_n$ times the corresponding row of §2. The $X$ row gives the explicit-breaking matrix element
$$
 C\delta(x_n-a l_n)=(m_n^2-m^2)x_n ,
$$
also obtained by varying the completed square under supersymmetry. An isolated scalar separated from $m$ loses this transition as the splitting vanishes. The following slope tests are for this specified quadratic action. Additional operators of a second confining sector have to be matched separately.

Set $J=0$ and turn off all other explicit breaking except the scalar trajectory $\delta\to0^+$. At every positive splitting the compact pion is massless and
$$
 a_*=\frac{aC\delta}{m^2+C\delta},\qquad
 p_\pi=\frac{a_*^2}{1+a_*^2}
       =\left(\frac{aC\delta}{m^2}\right)^2+O(\delta^3/m^6).
$$
Its projection vanishes even if a was order one. The real heavy and imaginary heavy eigenvalues are the upper roots of $T(0),T(2\Delta)$, respectively, with $\Delta=B\delta+a^2 C\delta m^2/U$. For $\delta\ll m^2$,
$$
 m_{H_R}^2=U+\frac{a^2 C^2\delta^2}{U},\qquad
 m_{H_I}^2-m_{H_R}^2=
 \frac{2a^2 C^2(B+a^2C)\delta^3}{m^4}
 +O(\delta^4/m^6).
$$
The first formula is exact in this quadratic action. For the second, differentiating the upper eigenvalue in the LL entry gives its small L probability $a^2 C^2\delta^2/U^2+O(\delta^3/m^6)$. Both partners have equal leading slope C and squared X residues $1-O(\delta^2/m^4)$. The light imaginary state instead has slope $2(B+a^2 C)$ and vanishing X residue. The cubic splitting estimate uses the minimal quadratic soft matrices. Other allowed soft terms can change it. The rank and degeneracy at exact restoration survive. If a heavy branch is unstable for small nonzero $\delta$, use its pole and residue as it narrows, not an assumed stable asymptotic state at every nonzero splitting.

The same limiting assignment applies to the composite realization with a regular metric and vanishing portal. The rates of approach can receive additional corrections. The scaling needs $\delta\ll m_e^2$ for the electron and $\delta\ll m_\mu^2$ for a muon copy. Smallness relative to the hypercolour gap alone is insufficient.

For vacuum energy $V(\delta)$ use the [four-setting soft logarithm](GAPPED-LOOP.md), namely the limit of
$$
 \mathcal L_\delta=\frac{32\pi^2}{9\ln3-12\ln2}
 \frac{V(3\delta)-3V(2\delta)+3V(\delta)-V(0)}{\delta^2}.
$$
A real scalar with squared mass $s\delta+o(\delta)$ in a regular analytic family contributes $s^2/2$ from the one-loop determinant. We assume analytic matching of the gapped sector, infrared-irrelevant light interactions and no additional varying light modes. Analytic terms through second order disappear. For fixed m the X scalars and fermions are massive at zero splitting. Their vacuum contribution is analytic around $\delta=0$ to the order in question. Only the three real imaginary L partners newly acquire squared masses linear in $\delta$. Hence
$$
 {\cal L}_{m\ {\rm fixed}}=6(B+a^2C)^2 .
$$
For $m=0$ first, the real transverse slopes are $0,D=C(1+a^2)$ and the two real components of $X_0$ both have slope $C$. The two imaginary transverse slopes $s_\pm$ have sum $D+2B$ and product $2BC$ by $T(2\Delta)$. Each transverse slope occurs three times. Thus
$$
 \mathcal L_{m=0}=\tfrac12[3D^2+3(s_+^2+s_-^2)+2C^2]
 =3D^2+6B^2+6B(D-C)+C^2 .
$$
For $a=B=C=1$ the fixed-mass limit gives 24 and the massless-first limit gives 25. Holding $B=C=1$ and comparing $a=1$ with $a=0$ removes a common apparatus background, giving 18 and 15 respectively. This needs unchanged spectator contributions. The logarithm tests conditional scalar slopes and by itself cannot establish a fermion assignment. More generally the pion projection is $a^2/(1+a^2)$ if the chiral limit is taken first and zero in the fixed-m restoration followed by $m\to0$. The massive pair then becomes two massless chiral multiplets selected by continuation. At the final degeneracy arbitrary basis choices cannot recover a unique assignment to the original pion. There is no contradiction between the two ordered limits.

## 4. A deformation that lets the lighter pion-like branches end in the pair

A strictly massless Goldstone at restored nonzero m cannot be one of its massive partners. The strongest direct alternative is to retain an explicit *supersymmetric* axial breaking until after restoring supersymmetry. Add
$$
 W_{\rm bias}=-fL_0,\qquad f>0
$$
where the subscript 0 denotes the internal neutral order direction. This is a linear chiral source of mass dimension two. In the first confining theory it can be supplied by an electric mass times the corresponding hypercolour bilinear. It preserves the vector isospin and the electric charge. Turn off the separate $J$ for the limit. The supersymmetric minimum at $\delta=0$ has $r=\sqrt u,\ S=f/(2\kappa r),\ X=0$, with all dynamical F terms zero. The L tangent multiplets have a common supersymmetric mass
$$
 \mu_L=f/\sqrt u .
$$
Equivalently the quadric superpotential is $-f\sqrt{u-L_a L_a}$, whose quadratic term is $f L_aL_a/(2\sqrt u)$. Choose $\mu_L=\zeta m,\ \zeta>1$ and both masses small relative to the radial and odd gaps. This introduces an additional physical ratio. The construction breaks the axial symmetry at finite m without breaking rigid supersymmetry at the endpoint.

To check continuity at small positive splitting take real $\kappa$, let $M=2\kappa r$ and minimize S. Then
$$
 S_0=\frac{M f}{M^2+c_S\delta},\qquad
 m_L=2\kappa S_0=\frac f r\frac{M^2}{M^2+c_S\delta},
 \qquad j_f=\frac{m_L f}{r}.
$$
The term $|2\kappa S L-f e_0|^2$ contributes the linear source in the neutral direction at fixed S. The stationarity equation is $2\kappa^2(r^2-u)+\Delta=j_f$ with $\Delta=B\delta+m_L^2+a^2 C\delta m^2/U$. The transverse matrices are $T(j_f)$ and $T(2\Delta-j_f)$. Both are positive near zero since their LL Schur complements tend to $\mu_L^2>0$. The neutral massive block at zero splitting is nonsingular because the superpotential Hessian on the L radial mode and S is $\left(\begin{smallmatrix}\mu_L&M\\M&0\end{smallmatrix}\right)$, with determinant $-M^2$. Positivity persists locally by continuity. The new cross term is field dependent.

For $aC>0$ the off-diagonal entry $-a C\delta$ is nonzero at every positive splitting. On a continuous stable path there is no crossing within either charged two-by-two block. At zero splitting its ordered masses are $m<\mu_L$, so the lower real and lower imaginary eigenstates now flow to X. Their L amplitudes scale as $a C\delta/(\mu_L^2-m^2)$; each lower X probability approaches one. This can be seen as a transfer of composition through an avoided crossing when the heavier X diagonal decreases. For example take $\mu_L^2,m^2\ll\delta\ll M^2$ with order-one positive coefficients, $a,C>0$. The real light state is the aligned pion up to chiral corrections. On decreasing $\delta$ the order parameter remains near $\sqrt u$ for $B\delta,\mu_L^2,a^2 m^2\ll M^2$, the real and imaginary LL Schur complements remain positive ($2m_L-f/r>0$ for $c_S\delta<M^2$), and the radial block has small perturbations relative to its supersymmetric gap. This supplies a local interval connecting the two regimes. It does not prove a global vacuum for arbitrary parameters or identify a measured physical pole with this branch.

This transfer has a cost. At fixed nonzero m the lower real eigenstate's aligned axial decay constant tends to **zero** because $X_0=a_*r\to0$ and the eigenstate's L component tends to zero. The axial current strength passes to the L-like eigenstate. The explicit current divergence must include the new chiral source. At tree level its transverse scalar insertion on the stationary background has coefficient $\sqrt2 r\,j_f$, consistent with the mass matrix. The old J-only identity as a microscopic operator is no longer applicable. In this alternative all transverse multiplets are massive at exact restoration, so the chiral $\delta^2\log\delta$ coefficient at fixed m is zero, barring other massless coupled fields. Taking $m\to0$ and $f=\zeta m\sqrt u\to0$ only *after* restoration lets both charged X scalar poles and the Dirac pole become massless together. The genuine axial Goldstone is in L. Neither this deformation nor the original one gives a single state carrying both a finite axial residue and the full X partner identity at fixed nonzero m in the restoration limit.

## 5. Which particle must be massless?

An electric charge commuting with supersymmetry and annihilating the vacuum gives $\langle0|J^\mu_\alpha|\ell^-\rangle=0$ by charge conservation. The charged transitions in §2 instead connect a scalar and a fermion of the **same** charge. There is no requirement of a massless charged fermion from spontaneous breaking. We now consider a separate scenario in which a full theory generates visible soft parameters by spontaneous breaking. Use $m$ for the charged-pion mass in §§5–6 and $m_\ell$ for the charged lepton.

The current argument follows the [supersymmetric Goldberger–Treiman relation of Clark and Love, Eqs. (4.1)–(4.9)](https://arxiv.org/pdf/hep-ph/9608243#page=16). A check on the one-component normalization is the fixed-breaking-scale limit of the [finite-mass slepton formula of Buchmüller et al., Eq. (6)](https://arxiv.org/pdf/hep-ph/0402179#page=4). We take the Goldstino to be distinct from the ordinary neutrino. The [Volkov–Akulov neutrino interpretation](https://www.sciencedirect.com/science/article/abs/pii/0370269373904905) would require a different treatment of interference.

### Current normalization and the on-shell relation

Use rigid $N=1$ supersymmetry spontaneously broken in the vacuum of the *whole* system, with conserved total supercurrent. Normalize $\delta\phi=\sqrt2\epsilon\psi$ and the canonically normalized massless Goldstino by $\delta G=\sqrt2\mathcal F\epsilon+\cdots$, where $\mathcal F$ has dimension mass squared. In a canonical auxiliary-field basis
$$
 \mathcal F^2=\sum_i|F_i|^2+\tfrac12\sum_a D_a^2,\qquad
 \langle0|J^\mu_\alpha|G(q)\rangle=i\sqrt2\mathcal F(\sigma^\mu\bar u_G)_\alpha .
$$
Phases in the current definition are immaterial. The pion decay constant is a different quantity. For multiple breaking sectors the true Goldstino is the normalized total direction. A fixed external soft spurion in a visible-sector calculation is not by itself a dynamical Goldstino source.

Take $\pi^-(p)\to\ell^-(k)G(q)$, $q=p-k$, $q^2=0$, $m=m_{\pi^\pm}$, $r_\ell=m_\ell^2/m^2$ and $\Delta_\ell=m^2-m_\ell^2$. Use the amplitude convention
$$
 {\cal M}=\bar u_\ell(k)(g_L P_R+g_R P_L)v_G(q),\qquad P_{R,L}=(1\pm\gamma_5)/2.
$$
The crossed Goldstino spinor $v_G$ is a convenient fermion-flow choice for a Majorana field. The subscripts label the charged-lepton component in the massless limit. One can equivalently use two-component couplings $\pi^+\ell_L G$ and $\pi^-\ell^c G$ and their conjugates.

For completeness, strip the Goldstino pole from $\langle \ell^-|\bar J^\mu|\pi^-\rangle$. In a consistent phase convention the pole part is
$$
 -\sqrt2\mathcal F\,\bar u_\ell(g_L P_R+g_R P_L)
 \frac{\mathord{\not q}\gamma^\mu}{q^2+i0}.
$$
Contract with $q_\mu$ before taking the pole limit. Define the regular transition coefficients by
$$
 q_\mu\langle\ell^-|\bar J^\mu|\pi^-\rangle_{\rm reg} v_G
 =\sqrt2\Delta_\ell\,\bar u_\ell(C_{\ell L} P_R+C_{\ell R}P_L)v_G
 \quad(q^2\to0).
$$
They are the coefficients of $(p+k)^\mu$ after on-shell reduction of the regular current in the basis $(p+k)^\mu,q^\mu,\gamma^\mu$ with both chiralities. Tensors can be reduced by the external Dirac equations. The $q^\mu$ term vanishes after contraction if its coefficient is regular and $\mathord{\not q} v_G=0$ removes the gamma term. This argument assumes no other singular longitudinal contribution at $q^2=0$ and properly normalized external poles. Current conservation then gives, up to convention phases,
$$
 \boxed{g_{L,R}=\frac{\Delta_\ell}{\mathcal F} C_{\ell L,R}.}       \tag{G1}
$$
This is the pole Ward identity. An elementary chiral scalar with unit overlap and ordinary canonical soft splitting has one unit $C$ and one zero. For instance a spurion with vacuum F term $\mathcal F$ coupled through $-\Delta\int d^4\theta\,\mathcal X^\dagger\mathcal X\Phi^\dagger\Phi/\mathcal F^2$ supplies the scalar shift $\Delta$ and a one-Goldstino coupling of magnitude $\Delta/\mathcal F$. This independently fixes the factor of $\sqrt2$ in the current convention.

**Composite qualification.** The point $q^2=0$ has finite energy $|\mathbf q|=\Delta_\ell/(2m)$ unless the masses coincide. It is not the zero-four-momentum supercharge limit. A Ward identity fixes the relation to the regular transition form factors. It does not set them to one for a finite splitting of composite poles. Recoil dependence, current improvements reexpressed in the on-shell basis, field normalization and additional continua require the same microscopic matching. A convenient conditional parameterization is
$$
 C_{\ell L}=u_{\ell L}\,\mathcal H_{\ell L},\qquad
 C_{\ell R}=u_{\ell R}\,\mathcal H_{\ell R}
$$
when a single aligned contribution dominates. Here $u$ denotes canonical superfield projections only and $\mathcal H$ the finite transition factors. Multiple operators must be summed coherently before squaring. For a regular isolated massive multiplet in a smooth restoration limit canonical projections fix the limiting current. The finite-mass values need not equal them. The fourth-power suppression presumes nonsingular $C$ as the masses approach one another.

### Width and helicity

For a massless Goldstino the two chiral terms produce orthogonal helicities. The spin sum gives $\Delta_\ell(|g_L|^2+|g_R|^2)$ with no initial spin average. The two particles are distinguishable. Two-body phase space gives
$$
 \boxed{\Gamma_{\ell G}=\frac{m^5}{16\pi\mathcal F^2}
 (1-r_\ell)^4\Sigma_\ell,\qquad
 \Sigma_\ell=|C_{\ell L}|^2+|C_{\ell R}|^2.}                       \tag{G2}
$$
Two powers come from spin and phase space, two from (G1). In a two-component real-orbit assignment the charged pion has amplitude $\sqrt{p_\ell/2}$ in each of two holomorphic charge directions, one conjugated. At unit transition factors this gives $\Sigma_\ell=p_\ell$, without an extra factor of two. In particular a purely tangent assignment has $p_\ell=1$, while a scalar-only alignment with a complete linear fermion vector has $p_\ell=p_X$ in the aligned tree supercurrent approximation. In the latter case the absence of the ordinary strong contact does not exclude a Goldstino transition if the alignment arises from spontaneous breaking. An explicit soft deformation alone predicts no such emission.

In the pion rest frame define the signed polarization to be positive for the ordinary weak helicity, namely positive helicity for $\ell^-$ and negative helicity for $\ell^+$. A spin-zero parent gives equal helicities of the two oppositely moving daughters. The massless invisible fermion fixes one helicity of the massive lepton in each chiral term. Thus
$$
 P_{\ell G}=\frac{|C_{\ell R}|^2-|C_{\ell L}|^2}{\Sigma_\ell}.
$$
There is no velocity dilution in the two-body rest-frame longitudinal polarization. For CP-conjugate couplings this signed expression holds for either pion charge. Equal left and right strengths yield zero polarization, and the fraction in the weak-forbidden helicity is one half. A purely right contribution can copy the weak helicity. A charged Dirac assignment without equal amplitudes is insufficient to predict depolarization.

### A joint test using two ordinary decay measurements

Assume a massless Goldstino orthogonal to the unobserved neutrino states and no other nonstandard amplitudes. Both invisible species have the same two-body recoil momentum. Their rates add incoherently. At Born level for a massless weak neutrino, use
$$
 \Gamma_{\ell W}=\frac{G_F^2 |V_{ud}|^2 f_\pi^2 m_\ell^2 m}{8\pi}
 (1-r_\ell)^2,
$$
where $\langle0|\bar d\gamma^\mu\gamma_5u|\pi^+\rangle=i f_\pi p^\mu$ and $f_\pi=\sqrt2 F$ in the Cartesian axial convention. Define $b_\ell=\Gamma_{\ell G}/\Gamma_{\ell W}$, the inclusive line ratio $R=\Gamma_{e+\mathrm{inv}}/\Gamma_{\mu+\mathrm{inv}}$ and the weak ratio $R_W$. Then
$$
 \frac{R}{R_W}=\frac{1+b_e}{1+b_\mu},\qquad
 P_\mu=\frac{1+b_\mu P_{\mu G}}{1+b_\mu},\qquad
 \frac{b_e}{b_\mu}=\frac{1}{R_W}
 \left(\frac{1-r_e}{1-r_\mu}\right)^4 \frac{\Sigma_e}{\Sigma_\mu}.
$$
For $P_{\mu G}\ne1$, the Goldstino fraction in the muon line is $(1-P_\mu)/(1-P_{\mu G})$. Eliminating the absolute rate gives
$$
 \boxed{
 \frac{R}{R_W}
 =1+\frac{1-P_\mu}{1-P_{\mu G}}
 \left[\frac{m_\mu^2}{m_e^2}
 \left(\frac{1-r_e}{1-r_\mu}\right)^2
 \frac{\Sigma_e}{\Sigma_\mu}-1\right].}                            \tag{G3}
$$
In the equal-strength muon case $P_{\mu G}=0$. If only the muon has a transition, $R/R_W=P_\mu$. A second lepton with a nonzero projection gives the positive additional term $(1-P_\mu)(m_\mu^2/m_e^2)[(1-r_e)/(1-r_\mu)]^2\Sigma_e/\Sigma_\mu$. The two Goldstino widths alone have the ratio $[(1-r_e)/(1-r_\mu)]^4\Sigma_e/\Sigma_\mu$. Near-degeneracy suppresses the muon transition, while the ordinary weak electronic mode is helicity suppressed. Even a small electron projection can change the relative test. A single normalized pion cannot be assigned unit elementary projection independently to two orthogonal charged fermions. A projection sum rule requires a common canonical frame and does not constrain arbitrary finite transition factors without matching.

If a measurement bounds the extra muon branching fraction within its line by $f_{\rm max}$, it implies
$$
 \frac{\mathcal F}{\sqrt{\Sigma_\mu}}\ge
 \left[\frac{m^5(1-r_\mu)^4}{16\pi f_{\rm max}\Gamma_{\mu+\mathrm{inv}}}\right]^{1/2}.
$$
This is a bound on a mass-squared scale divided by a transition strength. It cannot determine an overlap without an independent breaking scale. Radiative and helicity-flip photon events, polarization transport and acceptance must be unfolded consistently. With inclusive corrections one should use the measured or calculated weak polarization in place of one and the matched weak ratio in the unsimplified equations. If invisible states overlap coherently the addition law fails. A massive gravitino or pseudo-Goldstino needs its own phase space, spin sum and Ward assumptions. No experimental limit has been fitted here.

### Restoration paths in a spontaneous completion

For fixed nonzero $m_\mu$ the aligned model returns the two $X$ scalars to the muon and sends the true Goldstone's $X$ probability to zero. A pion lighter than the muon cannot decay to it. In a massive tangent restoration with a supersymmetric axial spurion the two charged scalars instead approach the muon mass, so the open phase space closes at degeneracy. On simultaneous massless paths the overlap can remain finite while $m$ and $m_\mu$ both go to zero. At fixed ratio below unity and fixed $\mathcal F$ the width scales as $m^5\Sigma_\mu$. If the total spontaneous-breaking scale also tends to zero one must insert its scaling and stay within the valid Goldstino effective theory. Restoring visible soft parameters need not restore the full hidden sector. No extrapolation of (G2) to $\mathcal F=0$ at fixed masses is justified.

### How much room is there?

With $m=139.57039$ MeV, $m_\mu=105.6584$ MeV and $m_e=0.5110$ MeV the kinematic factor $(1-r_\ell)^4$ is about $0.03322$ for the muon and $0.99995$ for the electron. At equal regular transition strength the muon width is a factor of about 30 smaller. In (G3) the multiplier of $\Sigma_e/\Sigma_\mu$ is about $2.35\times10^5$ at Born level.

The [charged-pion listing, pp. 3 and 5](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf) gives a lifetime of $26.033(5)$ ns and a radiative-inclusive ratio $1.2327(23)\times10^{-4}$. The central total width $2.53\times10^{-17}$ GeV sets a conservative scale. Requiring each orthogonal new rate alone to fit within it gives, for nonzero $\Sigma_\ell$,
$$
 \frac{\sqrt{\mathcal F}}{\Sigma_\ell^{1/4}}\ \gtrsim\
 \begin{cases}
 452\ {\rm GeV}&(\ell=e),\\
 193\ {\rm GeV}&(\ell=\mu).
 \end{cases}
$$
This uses only (G2) and the central total width. Equivalently a conjectured breaking scale $\sqrt{\mathcal F}=1$ GeV would require $\Sigma_e\lesssim2.4\times10^{-11}$ or $\Sigma_\mu\lesssim7.3\times10^{-10}$ in the respective channel. A scale in the strong spectrum does not determine the supersymmetry-breaking order parameter. Assigning both scales the same value and taking a unit transition fails the lifetime test.

If the electron line accepts a massless invisible particle with the same efficiency and matched radiation, allocating even the entire observed electronic fraction to the new decay raises its corresponding scale to roughly $4.3$ TeV. This is a sensitivity estimate. Compare [PIENU's event selection](https://arxiv.org/pdf/1506.05845#page=4) and the [inclusive weak calculation](https://arxiv.org/abs/0707.3439). Their use in a fit requires radiative corrections to the two hypotheses. [TWIST](https://arxiv.org/pdf/1104.3632#page=15) measures the product $P^\pi_\mu\xi$ with the muon-decay asymmetry parameter $\xi$. A new muon decay amplitude would change its interpretation. A [resolved extra-peak search](https://arxiv.org/abs/1904.03269) also cannot separate two massless invisible species just by their line energies. No confidence level or independent polarization measurement is inferred here.

## 6. A muon test without a muon collider

Let $m=m_{\pi^\pm}$, $s_c=4m^2$, $x=(s-s_c)/s_c$, $\beta_i=\sqrt{1-4m_i^2/s}$ and $\alpha=e^2/(4\pi)$. The kinematic requirement $m_e\ll m_\mu<m$ opens the muon pair on both sides of $s_c$. There is no requirement that a charged pion decay to any new neutral particle. Take the electron to be an ordinary probe. Use one fixed electric charge convention, retain the photon vacuum-polarization contribution in the annihilation amplitudes, and remove ordinary radiation, angular boxes and beam smearing in a common matching prescription. The equations first describe the short-range threshold expansion with photons external except for the production exchange and its vacuum polarization.

For unpolarized annihilation with negligible electron mass and a vector current the angular distribution resolves two timelike form factors.
$$
 \frac{d\sigma_\mu}{d\cos\theta}=\frac{\pi\alpha^2\beta_\mu}{2s}
 \left[(1+\cos^2\theta)|G_M|^2+
 \frac{4m_\mu^2}{s}\sin^2\theta |G_E|^2\right].
$$
These are the magnetic and electric Sachs amplitudes, normalized to one for pointlike photon exchange. For a common Dirac vector interaction $G_E=G_M$, and the integrated cross section divided by $4\pi\alpha^2\beta_\mu(1+2m_\mu^2/s)/(3s)$ suffices. Other spin or angular structures require partial-wave separation. Define
$$
 |F_e(s)|^2=\frac{3s\,\sigma(e^+e^-\to\pi^+\pi^-)}{\pi\alpha^2\beta_\pi^3}.
$$
The limit $s\downarrow s_c$ is taken after division by phase space. For the crossed pion-pair to muon amplitude define $F_{\mu,M},F_{\mu,E}$ by factoring out the same photon $e^2/s$, pion momentum difference and muon current structures. These are the reduced P-wave amplitudes, with tree photon exchange equal to one. The sign convention is that of [the pion vertex, (P2)](PION-TANGENT.md).

For either projected muon form factor write
$$
 G_i(s)=A_i(s)+B_i(-x-i0)^{3/2}+o(|x|^{3/2}),\qquad i=M,E .
$$
Here $A_i$ is regular on the chosen rim of all earlier cuts. Assume a short-range two-body threshold with no coincident new threshold or pole and a regular differentiated expansion if taking derivatives. The P-wave powers come from one power of pion momentum at each end and one from phase space. The transverse phase-space tensor is
$$
 \frac{1}{2}\int d\Phi_2(k_+-k_-)^\alpha(k_+-k_-)^\nu
 =\frac{\beta_\pi^3}{48\pi}(q^\alpha q^\nu-sg^{\alpha\nu}).
$$
Cutting the two pion lines therefore gives
$$
 \boxed{|B_i|=\frac{e^2}{48\pi}|F_e(s_c)|\,|F_{\mu,i}(s_c)|.}             \tag{M1}
$$
In a Born calculation the two reduced amplitudes are real. With other open channels, the isolated pion branch is obtained by continuing across that cut only. Equivalently, insert the nonanalytic pion propagator once between production and absorption vertices already dressed by regular amplitudes at threshold. Subsequent such insertions bring higher powers. On this sheet the two threshold vertices need not appear as complex conjugates. Their modulus product is unchanged. An imaginary part on the physical rim alone would also contain all earlier cuts.

There is a useful way to determine $|B_i|$ without fitting the phase of $A_i$. Set $R_i(x)=|G_i|^2$ and $R_{i0}=R_i(0)>0$. Measure the real one-sided limits
$$
 C_{i\pm}=\lim_{h\downarrow0}
 \frac{R_i(\pm2h)-2R_i(\pm h)+R_{i0}}{(2^{3/2}-2)h^{3/2}}.
$$
Since $(-x-i0)^{3/2}$ is positive real below threshold and $+ix^{3/2}$ above it, $C_{i-}=2\mathrm{Re}(A_i^* B_i)$ and $C_{i+}=-2\mathrm{Im}(A_i^* B_i)$ evaluated at threshold. The unknown analytic constant and slope disappear from the finite difference and the analytic curvature is suppressed by $\sqrt h$. In particular
$$
 \boxed{\mathcal U_i=\frac{24\pi}{e^2|F_e(s_c)|^2\sqrt{R_{i0}}}
 \sqrt{C_{i-}^2+C_{i+}^2}
 =\left|\frac{F_{\mu,i}(s_c)}{F_e(s_c)}\right| .}                    \tag{M2}
$$
The two channels alone determine the right side. A zero of the regular annihilation amplitude would require another extraction. The unpolarized *total* rate can mix inequivalent phases if $G_M\ne G_E$. The separate angular coefficients avoid that ambiguity at finite muon mass.

For a pointlike charged tangent muon in the contact regime the interaction $-j_\pi\cdot j_{\mu,\mathrm{electric}}/(2F^2)$ predicts
$$
 F_{\mu,M}=F_{\mu,E}=F_e-\frac{s}{2e^2F^2}F_C,\qquad
 \mathcal U_{M,E}=\left|1-\frac{2m^2}{e^2F^2}\frac{F_C(s_c)}{F_e(s_c)}\right|.
$$
At this order the ordinary photon contribution gives $B=-e^2/(48\pi)$ and the contact contributes $+s_c/(96\pi F^2)$, consistent with inserting the pion polarization once between the photon and the contact. No ultrarelativistic approximation for the muon is used in this vector limit. Using the illustrative values $F=0.0920$ GeV, $m=0.13957039$ GeV and $\alpha^{-1}=137.035999177$ from [the tangent calculation](PION-TANGENT.md), the pointlike factor $2m^2/(e^2 F^2)$ is about 50.2. Thus $\mathcal U_i\simeq49.2$ and $|B_i|\simeq0.0299$ versus $\mathcal U_i=1$ and $|B_i|\simeq0.000608$ for photon exchange alone. This enhancement multiplies the threshold coefficient. The relative change in the full cross section is much smaller. For example $2|B_i| |x|^{3/2}$ is only about $0.0019$ at $|x|=0.1$ with a unit real regular amplitude. No precision exclusion follows without data and matching.

The prediction requires $s_c,m_\mu^2\ll m_{\rm radial}^2,m_{\rm extra}^2,(4\pi F)^2$ and no new leading vector operator. An invariant mass on the tangent triplet is a constant bilinear in the orthonormal compact frame. Additional noninvariant sources, a light neutral exchange, or chirality-changing terms can alter the P-wave. Formula (M2) measures the full vector projection then, without implying the pointlike prediction. It is insensitive to an angular-independent analytic shift of $G_i$ but not to a physical additional $\pi\pi\mu\mu$ vertex. A nontrivial $F_C/F_e$ and possible extra leptonic cuts require separate control. In the aligned linear model the charged $X$ fermion has no such vertex. With ordinary probe electrons and electromagnetic couplings only, it predicts $\mathcal U_i=1$ up to matched radiation and other interactions even if the scalar overlap is large.

**Threshold matching.** The literal limit at fixed nonzero Coulomb coupling is not the short-range threshold limit. Ladder exchange produces a P-wave Coulomb factor above threshold and pionium poles below. One needs a Coulomb-subtracted nonrelativistic threshold fit, including radiation and the beam profile, or an intermediate window $\alpha^2\ll |x|\ll1$ with uncertainties from $\alpha/\sqrt{|x|}$ and the higher short-distance powers controlled. A tabulated dimuon cross section already undressed by deleting the charged-pion vacuum polarization cannot be used directly in (M2). Neither can a photon luminosity calibration that fits away the same cusp. A reference such as two-photon production can calibrate the luminosity with its own radiative corrections. This test remains meaningful when all neutral thresholds obey $M_N+m_\mu>m$.

### A finite-energy bound from the reverse process

**1 January 2027.** Continue the single vector structure as a hypothesis on the physical short-range $J=1$ wave. Write $F_\mu/F_e=1-ZP$ with $Z=s/(2e^2F^2)$ and $P=p F_C/F_e$. The parameter $p$ denotes a projection in the amplitude. Identifying it with the mixing probability in a specific portal requires that portal's current matching. A single measured pion cross section constrains the complex product $P$, including phases.

Let $R_\pi=3s\,\sigma(e^+e^-\to\pi^+\pi^-)/(4\pi\alpha^2)$ and $r_\mu=\beta_\mu(1+2m_\mu^2/s)$. In the common Dirac vector limit the crossed muon process gets the flux and spin factor $(1+2m_\mu^2/s)/\beta_\mu$. Detailed balance then gives
$$
 \sigma(\pi^+\pi^-\to\mu^+\mu^-)
 =\frac{4r_\mu}{\beta_\pi^2}\,\sigma(e^+e^-\to\pi^+\pi^-)|1-ZP|^2
 \le\frac{12\pi}{s\beta_\pi^2}.
$$
The inequality is the spinless inelastic partial-wave ceiling $\pi(2J+1)/k_\pi^2$, from the norm of the off-diagonal entries of one unitary scattering column. It applies after separating universal long-range radiation. Thus
$$
 \boxed{|P-1/Z|\le \frac{3}{2\alpha Z\sqrt{r_\mu R_\pi}} .}
$$

With $F=92$ MeV, the [SND Born rates, Table 1](https://arxiv.org/pdf/2004.00263#page=15) give the following central values. The last column also assumes $P=1$ and the leading elastic two-pion discontinuity. It diagnoses where that extrapolation becomes too large.

| Energy (MeV) | Pion rate (nb) | Maximum $\lvert P\rvert$ | $\alpha R_\pi Z/3$ |
|---:|---:|---:|---:|
| 565.2 | 244.3 | 1.063 | 0.450 |
| 585.0 | 265.0 | 0.920 | 0.560 |
| 604.8 | 344.7 | 0.730 | 0.832 |
| 644.6 | 464.2 | 0.520 | 1.446 |

At 604.8 MeV substituting even $328.8-3(8.7+3.0)$ nb from the smaller physical column gives $|P|<0.80$. This is a sensitivity test without a confidence interpretation. An undiminished contact sharing the pion form factor cannot be the full vector wave throughout this range. Rescattering, another exchange or a resolved vertex can suppress the effective ratio. A low-energy normalization at zero momentum does not fix that ratio on the cut.

**The dispersive ambiguity.** In the same-phase unit-contact extrapolation, cutting the pion pair adds $I(s)=\alpha R_\pi Z/3$ to $\operatorname{Im}G$. Take a subtraction at zero. Linear interpolation of $I$ in $s$ over the eight SND points from 525.1 to 664.5 MeV gives the following diagnostic contribution to the real part from this interval alone,
$$
 \Delta\operatorname{Re}G_{[a,b]}(s)=\frac{s}{\pi}\operatorname{PV}
 \int_a^b\frac{I(t)}{t(t-s)}\,dt .
$$
For $I(t)=At+B$ between successive knots $l,h$, the contribution is $[(As+B)\log|(h-s)/(l-s)|-B\log(h/l)]/\pi$. At 605, 625 and 645 MeV the real contributions are $0.361,0.189,-0.209$ and the imaginary ones $0.834,1.065,1.456$. The [KLOE-2 dimuon data divided by the fixed-charge simulation, Table 2](https://arxiv.org/pdf/1609.06631#page=14), give $1.015(10)(11),1.022(9)(14),1.011(9)(12)$ for the squared moduli in the corresponding 10 MeV bins. We use only the directly measured column. For a bin-centre estimate without other absorptive terms the first value requires a total real part of magnitude 0.565. The latter two would require a negative square. Contributions beyond the window, subtractions and other cuts are undetermined. The exact partial-wave bound above avoids that dispersive ambiguity. A precision fit would have to integrate the response over the experimental bins with matched radiation and the actual $F_C/F_e$. [Reproduction](../scripts/response_benchmarks.py) · [Issue 38](https://github.com/arivero/dualsm/issues/38)

## What would identify the pair?

The restoration computation asks which two scalar poles exhaust the charged supercurrent residues at fixed lepton mass. The axial current tests which of those poles actually carries the pion. The Goldstino test requires an additional spontaneous-breaking completion. The threshold scan measures an independent pion–muon interaction. Even success in one test would leave the others to be explained in the same model. The constructions here lack a chiral electroweak matching and a derivation of the observed QCD spectrum. Neither proximity in mass nor a shared massless endpoint fixes the assignment.
