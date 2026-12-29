# A neutron source from a baryon and a flavour moment map

[Two supercharges and the neutron pole](README.md)

The ultraviolet theory is four-dimensional $\mathcal N=2$ $SU(3)$ gauge theory with six fundamental hypermultiplets. [Argyres and Seiberg](https://arxiv.org/abs/0711.0054) described a second cusp with weak $SU(2)$ gauging of an $E_6$ theory and one doublet hypermultiplet. Both descriptions have the same flavour moment maps and baryons. We use these protected operators to specify **two insertions at zero background**. Their short-distance matching produces the ordinary $udd$ neutron interpolator. This calculation never follows a particle pole through a change of vacuum.

The dynamical assumptions enter at the threshold. Give the adjoint chiral field a supersymmetric mass preserving $Q_B$. Work at the weak electric cusp with positive heavy squark masses, a Majorana gluino, negligible left-right scalar mixing and all quarks light relative to the superpartners. The low-energy theory is QCD up to irrelevant interactions. The simplest result, for a decoupled adjoint and equal heavy masses, is a ratio $-1/3$ between two neutron-source coefficients. Section 3 specifies the observable and the limits of this result.

## 1. Normalizations at the conformal origin

Let $q^i,\tilde q_i$ be the scalars and $\psi_i,\tilde\psi_i$ the Weyl fermions. Suppress colour indices in $\epsilon abc=\epsilon_{ABC}a^A b^B c^C$. Choose $B(q)=1/3$ and equal electric charges for $d,s$. Set

$$
 M^i{}_j=q^i\tilde q_j,\qquad
 B^{ijk}=\epsilon q^i q^j q^k,\qquad
 B=B^{uds},\qquad
 J_{sd}=q_s^\dagger q^d-\tilde q^{\dagger d}\tilde q_s.
 \tag{1}
$$

The symbol $B$ without an argument denotes this particular baryon. The root generator is the matrix unit $E_{sd}$, with $\mathrm{tr}\, E_{sd} E_{ds}=1$. Its action sends the $s$ component of a fundamental to the $d$ component in the variation $\delta q^s=q^d$. Take $R^+\tilde q^{\dagger i}=q^i$ and $R^+q_i^\dagger=-\tilde q_i$. Then $R^+J_{sd}=-2 M^d{}_s$. Both terms in the vector moment map are essential. In the exact flavour symmetry limit $M^d{}_s$ is related by a flavour permutation to the charged component $M^u{}_d$. Once masses are split, that statement about the operators does not fix a physical pion residue.

In the conventions of [Gaiotto, Neitzke and Tachikawa, equations (4.2), (6.1) and (6.6)](https://arxiv.org/pdf/0810.4541#page=18),

$$
 M-\tfrac16{\bf1}\,\mathrm{tr}M\ \longleftrightarrow\ X,\qquad
 \mathrm{tr}M\ \longleftrightarrow\ -3(v\tilde v),\qquad
 B^{ijk}\ \longleftrightarrow\ i(Y^{ijk}v).
 \tag{2}
$$

Here $X$ and $Y$ belong to the $(\mathbf{35},\mathbf1)$ and $(\mathbf{20},\mathbf2)$ of $SU(6)\times SU(2)$ in the $E_6$ moment map. Parentheses contract the gauged doublet with $v$. Thus $J_{sd}\leftrightarrow -R^-X^d{}_s$ for the above ladder normalization. Fix the phase of each supersymmetry generator in the two descriptions together. Its action on (2) fixes the corresponding spinor normalization, including the action on **both** $Y$ and $v$.

For a free complex scalar propagator $G(x)=1/(4\pi^2 x^2)$, Wick contraction gives

$$
 \langle B(x) B^\dagger(0)\rangle=6G^3,\quad
 \langle M^d{}_s(x)(M^d{}_s)^\dagger(0)\rangle=3G^2,\quad
 \langle J_{sd}(x)J_{ds}(0)\rangle=6G^2.
 \tag{3}
$$

The first 6 counts colour permutations, the last counts two species of three colours. These normalizations extend in a parallel protected frame on the conformal manifold by [Higgs-branch nonrenormalization and flatness](https://arxiv.org/abs/1807.04296). This fixes the individual insertions. It gives no nonrenormalization theorem for their general product along a mass flow.

Use the phases in [the cofactor calculation](neutron-cofactor-matching.md). Write $\delta_L=[Q_B,\cdot]/\sqrt2$ and $\delta_R=-[\bar Q_L,\cdot]/\sqrt2$ on the bosons, with $\chi_{iL}=\psi_i$ and $\chi_{iR}=\bar{\tilde\psi}_i$. For $Y=L,R$,

$$
 \Upsilon_Y=\delta_Y B=
 \epsilon(\chi_{uY}q^dq^s+q^u\chi_{dY}q^s+q^u q^d\chi_{sY}),
 \qquad
 \delta_YJ_{sd}=q_s^\dagger\chi_{dY}
   +\begin{cases}
    -\tilde q^{\dagger d}\tilde\psi_s & Y=L,\\
    +\tilde q^{\dagger d}\bar\psi_s & Y=R .
   \end{cases}
 \tag{4}
$$

Equation (4) defines UV insertions even after their generating symmetries are broken. After the adjoint mass only the $L$ pair retains an $\mathcal N=1$ Ward normalization. After soft breaking neither transformation is assumed to generate a conserved charge.

## 2. Which derivative is meant

Use a Euclidean perturbation $\Delta S=\int (D J_{sd}+D^* J_{ds})$. The complex derivative at zero selects $J_{sd}$, equivalently a linear combination of derivatives along the two Hermitian generators. All spectra and matrix elements are evaluated at $D=0$. For fixed external sources and connected insertions define

$$
 \begin{split}
 \mathcal R_Y(x,k)&=-\!\int d^4y\,e^{ik(y-x)}
       [\Upsilon_Y(x)J_{sd}(y)]_c,\\
 \mathcal U_Y(x,k)&=-\!\int d^4y\,e^{ik(y-x)}
       [B(x)\delta_YJ_{sd}(y)]_c .
 \end{split}
 \tag{5}
$$

$\mathcal R$ is the $D$ derivative of the spinor insertion. $\mathcal U$ can be obtained with an independent fermionic background component. The variation of the product $B J_{sd}$ gives their **sum**. A Ward identity for a full correlator also varies the sink and any symmetry-breaking action. Equating one term to this sum would change the prediction.

The flavour generator annihilates $B$ and $\Upsilon_Y$ because it acts on the entire determinant, including the strange fermion. An auxiliary scalar source changes scalar propagation. At degenerate $d,s$, $B$ is a singlet of $SU(2)_{ds}$ and the insertion is a triplet. The final $udd$ component belongs to that triplet. For real $D$, rotate to $(d\pm s)/\sqrt2$ to diagonalize the perturbation. The two propagator eigenvalues are $1/(p^2+b\pm D)$ for a common squared mass $b$. Their half-difference has derivative $-1/(p^2+b)^2$, precisely the off-diagonal propagator derivative. A unit-determinant rotation keeps the phase of the original baryon. The anti-fundamentals have the opposite transposed perturbation.

**Short distances.** Each product in (5) has total UV dimension $11/2$. Integrating one insertion allows a divergent contact only for a baryon-number-one spinor of dimension at most $3/2$. The electric description has no such gauge-invariant field. A spinor saturating the bound would be a decoupled free spinor. The first free-field contraction instead behaves as $G(y-x)$ times a dimension-$7/2$ spinor. Fix the UV definition by the linear background couplings and separated points. Extra finite local source interactions with inverse heavy masses would define a different experiment. Coincidences with other sources require their own subtractions. Polynomials in the total momentum cannot contribute a neutron pole.

**Long distances.** The collision test does not justify a constant source in the massless conformal theory. A dimension-two insertion far from the other points can have a $|y|^{-4}$ tail, giving an infrared logarithm, and an infinitesimal scalar mass splitting can change the vacuum on a flat direction. Use a smooth test profile or nonzero Euclidean $k$. The zero-transfer limit below is the analytic hard coefficient at $|k|\ll M_{\rm soft}$. The full constant-source derivative needs a stable vacuum, clustering in this channel and no unresolved degenerate intermediate poles. With a neutron sink one should first take the derivative of a separated correlator and then extract the pole. Subtract light reducible transitions or keep nonexceptional transfer when comparing to a local Wilson coefficient.

## 3. Matching at a weak, heavy threshold

Take $(a,b,c,h)=(m_{\tilde u_L}^2,m_{\tilde d_L}^2,m_{\tilde s_L}^2,|M_3|^2)$ and define

$$
 \begin{split}
 I(a,b,h)&=\int_0^\infty {t\,dt\over(t+a)(t+b)(t+h)},\\
 J_4(a,b,c,h)&=\int_0^\infty {t\,dt\over(t+a)(t+b)(t+c)(t+h)}
 =\frac{I(a,b,h)-I(a,c,h)}{c-b},\\
 K_g&={4g_s^2 M_3^*\over3(16\pi^2)},\qquad
 O_{LY}=\epsilon(u^T C P_L d)P_Y d.
 \end{split}
 \tag{6}
$$

The coincident limit $c=b$ is $-\partial_b I$. These expressions use the local matching of $\epsilon q^u q^d\chi_{dY}$ to $K_g I(a,b,h)O_{LY}$ in [the cofactor note](neutron-cofactor-matching.md). Two $\sqrt2g_s$ vertices contract with the Majorana mass propagator. The colour identity on an antisymmetric pair is $T^A\otimes T^A=-2/3$. The conventional exchange sign gives the displayed common phase. The following relative sign is fixed directly by (1), (4) and (5).

* In $\mathcal R$, differentiating the $s$-squark line into a $d$ line gives $-1/[(p^2+c)(p^2+b)]$. The first term of $\Upsilon$ produces $\epsilon(d^TC P_L d)\chi_{uY}=0$ at zero derivative order. The identical spin-contracted quarks are symmetric in colour. In the second term interchange the last two colour slots to put the surviving $d$ fermion last. This supplies a second minus sign. The last term has no strange scalar. The anti-squark term of $J_{sd}$ cannot contract with either holomorphic scalar without left-right mixing.
* In $\mathcal U$, the $q_s^\dagger$ in (4) contracts the $q^s$ in $B$. The strange line now carries **external** soft momentum. To leading order its propagator is $1/c$ outside the loop. The other term of $\delta_YJ_{sd}$ has a strange fermion and no matching scalar contraction. It cannot give three light $udd$ external fermions at this order.

Thus, for canonically normalized threshold insertions,

$$
 \boxed{\mathcal R_Y\ \mapsto\ K_g J_4 O_{LY},\qquad
        \mathcal U_Y\ \mapsto\ -K_g {I\over c} O_{LY}.}
 \tag{7}
$$

Both coefficients have dimension $-3$. This is a mass insertion in only the strange scalar line. A complete flavour rotation would also rotate the fermion slot. The cancellation for equal undifferentiated gluino dressings by the cyclic spinor identity, familiar from [proton decay, Appendix A](https://arxiv.org/pdf/hep-ph/0404260#page=9), therefore does not remove (7).

The ratio is a prediction for these two responses. For one leading chirality operator it also holds for their local neutron residues, provided that operator has a nonzero residue. The same QCD evolution, vacuum-to-neutron matrix element and common source renormalization cancel. In fact

$$
 \boxed{\frac{C_{\mathcal R}}{C_{\mathcal U}}
   =-\frac{cJ_4}{I}
   =-\left\langle\frac{c}{t+c}\right\rangle_{I}\ \in(-1,0).}
 \tag{8}
$$

The average uses the positive integrand of $I$ divided by $I$. It increases in magnitude with $c$ at fixed $a,b,h$. At $a=b=c=h=M^2$, $I=1/(2M^2)$ and $J_4=1/(6M^4)$. Hence the ratio is $-1/3$ and $(C_{\mathcal R}+C_{\mathcal U})/C_{\mathcal R}=-2$. This cancellation of the unknown neutron overlap requires no identification of that overlap with a protected ultraviolet norm.

For $Y=L$ the two products use one component of each of the same two $\mathcal N=1$ superfields, so supersymmetric running to the threshold supplies the same multiplicative factors in a common multiplet prescription. This statement assumes a unique leading baryon and flavour current with the specified quantum numbers. The $R$ comparison from the ultraviolet requires the relative transport of the two broken descendants. In either case (7) uses weak matching with no large unresummed soft logarithms. Fermion self-energies with a flavour insertion require another loop on top of the local three-quark matching. Small mass denominators in a reducible amplitude are a separate issue.

If a second heavy adjoint fermion is retained with the Yukawa interaction of the cofactor note, each operator $O_{RY}$ gets its own pair (7) with $h\to|\mu_\chi|^2$ and $K_g\to 4y^{*2}\mu_\chi/[3(16\pi^2)]$ in that convention. A common residue ratio then needs equal loop ratios or one negligible contribution. Mixing of the squark chiralities, extra source interactions, strong threshold coupling and unsuppressed higher-dimensional terms require new matching. The physical $D=0$ theory in this construction has no permanent $s$–$d$ soft mixing.

## 4. Where the mixed scalar sits

There is a useful independent check on the tempting identification of $H=\epsilon q^u q^d\tilde q^{\dagger d}$ with a protected baryon. Raising its $SU(2)_R$ weight gives $\epsilon q^u q^d q^d=0$. Thus $H$ has highest weight $1/2$ in the mixed flavour $\mathbf{70}$ of $\wedge^2\mathbf6\otimes\mathbf6=\mathbf{20}\oplus\mathbf{70}$. The protected baryon in (2) has highest weight $3/2$ and flavour $\mathbf{20}$. The two descendants of $H$ give the cofactor sources, but the $R$-rotated protected baryon with a repeated flavour vanishes.

A direct equation of motion checks the shortening. Use chiral superfields $Q^i,\tilde Q_i,\Phi$ and
$$
 W=\frac{\mu_\Phi}{2}\mathrm{tr}\Phi^2+
 y\sum_i\tilde Q_i\Phi Q^i+\sum_i m_i\tilde Q_i Q^i.
$$
Write $P_A=\epsilon_{BCA}Q^{uB}Q^{dC}$, so $P Q^d=0$. Denote the gauge-covariant superfield completion of $H$ by the same letter. For the variation $\delta\tilde Q_d=P$, the [generalized Konishi identity, section 3](https://arxiv.org/pdf/hep-th/0211170#page=26) has zero Jacobian since $P$ is independent of $\tilde Q_d$. In the convention $\bar D^2 K_i/4=W_i$ for the equations of motion, at separated insertions
$$
 \frac14\bar D^2 H=y\,P\Phi Q^d .
 \tag{9}
$$
The diagonal mass term vanishes. At the conformal origin the free dimension $3$ is the scalar semishort bound $2+2R$ for $r=0$. The polynomial on the right is nonzero already with independent free fields. Its two-point norm at leading order times $|y|^2$ lifts this free null state at weak nonzero coupling. This test excludes protection of this particular mixed tensor by the free shortening. It does not exclude accidental shortening at another point.

For nonzero $\mu_\Phi$, the traceless shift $\delta\Phi=Q^dP$ also has zero Jacobian. Let $K_\Phi\cdot(Q^dP)$ denote its contraction with the adjoint derivative of the Kähler potential. Subtracting $y/\mu_\Phi$ times that equation from (9) gives
$$
 \frac14\bar D^2\!\left[H-\frac{y}{\mu_\Phi}K_\Phi\cdot(Q^dP)\right]
 =-\frac{y^2}{\mu_\Phi}\sum_i B^{udi}M^d{}_i .
 \tag{10}
$$
The trace subtraction in the adjoint projector drops out because $PQ^d=0$. This identifies a descendant preimage of a baryon–meson relation. The product summed in (10) is trivial in chiral cohomology for finite nonzero $y^2/\mu_\Phi$. It cannot supply the physical normalization of the mixed operator. The adjoint mass generates the [traceless quartic of Leigh and Strassler, equations (52)–(53)](https://arxiv.org/pdf/hep-th/9503121#page=22). At $N_f=2N_c$ it can affect the infrared fixed point. In the separate decoupling limit with fixed $\mathcal N=1$ scale and vanishing quartic, the equation instead reduces to $\bar D^2H=0$ in SQCD. The protected-source construction (5) does not assume this special limit for $H$.

## 5. A scale comparison with a supersymmetric reference theory

Take the adjoint-decoupled theory with vanishing quartic, six nonzero holomorphic masses $m_h$ and holomorphic scale $\Lambda_{h,6}$. In the weak-cusp decoupling convention $\Lambda_{h,6}^3=\mu_\Phi^3 e^{2\pi i\tau_h}$ up to a matching convention for the marginal coordinate. Define the scale by holomorphic decoupling. Integrating out three flavours gives $\Lambda_{h,3}^6=\Lambda_{h,6}^3 m_{h,c}m_{h,b}m_{h,t}$. On the massive mesonic branch, $\det M=\Lambda_{h,3}^6$ and stationarity gives $m_{h,i}M_i=S_n$ for each light flavour, with
$$
 S_n^3=\Lambda_{h,6}^3\det m_h,\qquad
 S_{n+1}=e^{2\pi i/3}S_n,\qquad W_n=3S_n .
$$
Thus the adjacent wall charge is $|2\Delta W|=6\sqrt3\,|S_n|$. A saturating wall has this physical tension $T$ in the supersymmetric reference theory. See [Ritz, Shifman and Vainshtein, equations (15)–(19) and (25)](https://arxiv.org/pdf/hep-th/0205083#page=8). Neither the existence of the wall in ordinary QCD nor the continuity of a baryon pole is required.

Use the same ultraviolet input on a second trajectory with heavy soft masses. One-loop running with six light quarks gives $b_{\rm SQCD}=3$, $b_{\rm QCD}=7$. Removing an adjoint Weyl fermion adds $2$ to $b$ and each of twelve complex fundamental scalars adds $1/6$. Each of the three subsequent heavy-quark thresholds adds $2/3$. Hence, in a specified QCD scale convention,
$$
 \left[\frac{\Lambda_{\rm QCD,3}}{(T/(6\sqrt3))^{1/3}}\right]^9
 =
 \kappa\,
 \frac{|M_3|^2\,(\prod_{A=1}^{12} m_{\tilde q_A})^{1/6}
       (\bar m_c\bar m_b\bar m_t)^{2/3}}{|\det m_h|}.
 \tag{11}
$$
This is a leading-log threshold relation. The barred masses denote physical running thresholds. $\kappa$ accounts for the conversion between holomorphic and canonical schemes, mass and wavefunction matching and higher-order running. The numerator and denominator on the right both have dimension six. Holding the parent and physical heavy-quark thresholds fixed, a common rescaling of the superpartner masses predicts a $4/9$ logarithmic slope at this order. A numerical ratio requires the threshold calibration. Relating $\Lambda_{\rm QCD,3}$ to the neutron mass further requires the QCD function of the light-quark mass ratios.

## 6. Relation to the earlier constructions

The [earlier adjugate pairing](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/related-papers/phys4_consolidated.tex#L462-L466) uses a polynomial in a single meson matrix. The [cubic identity](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/related-papers/phys4_physrevD.tex#L2418-L2443) acts on its vacuum values. Equation (2) starts with genuine $\mathcal N=2$ charges and distinct protected operators, then specifies which symmetry is broken. The [five-flavour magnetic construction](../MAGNETIC-SINGLETS.md#1-the-texture) turns on three baryon sources including $B_{uds}$ to give masses to magnetic doublets. Its [Goldstino residues](../MAGNETIC-SINGLETS.md#results) belong to that deformed vacuum. Here the $SU(2)$ gauges part of $E_6$ at six flavours, $B_{uds}$ is an insertion and the off-diagonal flavour background is set to zero after differentiation. No Goldstino assignment follows from (7). The calculable target is a ratio of neutron responses to two independently specified sources.
