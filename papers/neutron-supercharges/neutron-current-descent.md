# Two broken-current insertions and the neutron mass response

[Two supercharges and the neutron pole](README.md)

We derive a conditional Ward identity for a specified family of deformed actions. It gives a prescription for measuring two scalar responses from current insertions. Their relative sizes require dynamical matching.

## What is varied

Start with rigid four-dimensional $\mathcal N=2$ $SU(3)$ gauge theory with six fundamental hypermultiplets. Take their masses $m_f$ from constant scalar backgrounds of flavor vector multiplets, with the supersymmetric completion and vanishing background auxiliaries. The diagonal masses commute with their conjugates. These masses can enter the flavor central charge. They leave the Poincaré supersymmetries intact. The undeformed theory at zero hypermultiplet masses is conformal.

Use the two Weyl directions of the [two-weight construction](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/two-weight-chain/README.md). Here $B,L$ label directions in the supercharge doublet. The mass deformations need not preserve the two weight symmetries. The Higgs-branch pole calculation in that construction does not supply a neutron pole on the branch considered here.

In the parent, normalize each supercharge by the same translation generator. In Euclidean Ward notation absorb continuation phases so that

$$
\{q_{I\alpha},\bar q_{J\dot\beta}\}
=2\delta_{IJ}\sigma^\mu_{\alpha\dot\beta}\partial_\mu,
\qquad I,J=B,L .
$$

The same-chirality central term has the antisymmetric tensor in $I,J$ and annihilates the gauge-invariant, flavor-neutral coupling multiplet. The mixed-chirality bracket used below contains no central term. No condition of zero flavor charge on the neutron is needed.

Couple an external **unconstrained chiral** multiplet $\mathcal T$ to the marginal multiplet $\mathcal U$. In a microscopic holomorphic frame the coupling is

$$
\int d^4x\,d^2\theta_B\,d^2\theta_L\ \mathcal T\,\mathcal U
+\text{h.c.},\qquad \mathcal U=\tfrac12\operatorname{Tr}\mathcal W^2 .
$$

Absorb the factors in the gauge kinetic convention in the conjugate source and operator. Use $\int d^2\theta\,\theta^2=1$. At the physical background set

$$
\mathcal T_*=\tau_0+\theta_L^2(M+\theta_B^2\rho),
\qquad \rho=Ms .
$$

An unconstrained chiral source allows this independent top component. A reduced field-strength multiplet would impose additional reality and derivative constraints. [Gomis and Ishtiaque, §2](https://arxiv.org/pdf/1409.5325#page=3) describe the weight-zero chiral sources for $\mathcal N=2$ marginal couplings. [Álvarez-Gaumé, Mariño and Zamora](https://arxiv.org/abs/hep-th/9703072) study frozen spurions in massive $SU(2)$ SQCD. The particular source slice and neutron application here require additional assumptions.

For renormalized insertions define $\mathcal U_R$ by the action principle

$$
\delta S_R=\int d^4x\,d^4\theta\ \delta\mathcal T\,\mathcal U_R
+\text{h.c.}
$$

with other independent sources fixed. This definition includes variations of dependent counterterms and matching coefficients. Equivalently differentiate the connected functional, as below. Write $u=[\mathcal U_R]_0$ and $F_B=[\mathcal U_R]_{\theta_B^2}$ at $\theta_L=0$. In a source-independent off-shell representation $F_B$ is $q_B^2u/4$ up to the spinor convention. The two holomorphic Euler insertions are

$$
\mathcal O_B=\rho u,\qquad
\mathcal O_L=M F_B+\rho u. \tag{1}
$$

In a linear off-shell action a rigid change of dynamical variables at fixed source gives the breaking insertions

$$
b_{B\alpha}=\rho\,q_{B\alpha}u,\qquad
b_{L\alpha}=M\,q_{L\alpha}F_B+\rho\,q_{L\alpha}u . \tag{2}
$$

Indeed $q_B F_B=0$ and $\bar q_L F_B=0$. Variations of the conjugate terms are zero or gradients, which are included in the Noether current. At this level $\bar q_I b_I=2\sigma\cdot\partial\mathcal O_I$. After freezing $\mathcal T$ these $q_I$ are changes of variables. Their currents can have nonzero divergence. The quantum version of (2) uses component insertions of $\mathcal U_R$ with their source contacts.

## A localized Ward identity

Use $W=-\log Z_E$ and left odd derivatives. Include a linear current source $h_\mu$ and remote sources for two neutron interpolators $X=N(z)\bar N(w)$. Work with the connected coefficient of the remote sources, denoted by a subscript $X$. Choose smooth compactly supported functions $f,\chi$ with $\chi=1$ on a neighborhood of the support of $f$, and $\chi=0$ near $z,w$. The insertion can thus be smeared without identifying the two current points by hand.

Use the local Ward operator $\overline{\mathscr W}_{J\dot\beta,\chi}$ that varies all backgrounds by the barred transformation with local parameter $\chi$. Normalize the change of dynamical variables and the compensating source variation by

$$
\begin{aligned}
 \delta_{\Phi,\chi}S_R
 &=\int d^4x\,[\chi\,\bar b_{J\dot\beta}
             +(\partial_\mu\chi)\bar S^\mu_{J\dot\beta}],\\
 \overline{\mathscr W}_{J\dot\beta,\chi}S_R
 &=-\delta_{\Phi,\chi}S_R .
\end{aligned} \tag{3}
$$

The second line specifies the source variation at zero current source. It includes $\delta h_\mu=-\partial_\mu\chi$ in this convention. Away from the physical slice define the current by collecting all derivatives of the local parameter after subtracting the spurion variation. Only the rigid transformation on the plateau and the localized Ward identity to first order in the odd source are needed. Assume the renormalized Ward identity $\overline{\mathscr W}_{J\dot\beta,\chi}W=0$ there, modulo pure-background terms annihilated by the remote derivatives. A possible anomalous remainder is discussed below.

Define an odd **constant tangent in source space** $D_{I\alpha,f}$ by

$$
D_{I\alpha,f}\mathcal T(x,\theta)
=-f(x)\,\partial_{\theta_I^\alpha}\mathcal T_*(\theta),
\qquad D_{I\alpha,f}\overline{\mathcal T}=0. \tag{4}
$$

It acts on no other source. Its coefficients $M,\rho$ are fixed numbers, even while differentiating. Here $x$ is the chiral coordinate. At the physical point $D_{I\alpha,f}W=\int f\langle b_{I\alpha}\rangle$ by Berezin integration by parts. Formula (4) defines the insertion when eliminating auxiliary fields or integrating out heavy fields changes the local representative in (2).

On the plateau, the source transformation is $\bar q_{J\dot\beta}\mathcal T=-2\theta_J^\gamma\sigma^\mu_{\gamma\dot\beta}\partial_\mu\mathcal T$ in the convention of (3). Moving the odd derivative past $\theta_J$ gives

$$
\{\overline{\mathscr W}_{J\dot\beta,\chi},D_{I\alpha,f}\}\mathcal T
=-2(\partial_\mu f)\sigma^\mu_{\gamma\dot\beta}
       \theta_J^\gamma\partial_{\theta_I^\alpha}\mathcal T_* . \tag{5}
$$

No derivative of $\chi$ meets the tangent. The conjugate source and other independent backgrounds have zero bracket in this frame. Define the following combination of derivatives, with evaluation at the physical sources **after** both operations,

$$
\begin{aligned}
C_{\bar J I,\alpha\dot\beta}[f;X]
&=\left[\overline{\mathscr W}_{J\dot\beta,\chi}
                D_{I\alpha,f} W\right]_{*,X}\\
&=\left[\{\overline{\mathscr W}_{J\dot\beta,\chi},D_{I\alpha,f}\}W\right]_{*,X}\\
&=-2\int d^4x\,d^4\theta\
 (\partial_\mu f)\sigma^\mu_{\gamma\dot\beta}
 \theta_J^\gamma\partial_{\theta_I^\alpha}\mathcal T_*
 \langle\mathcal U_R(x,\theta)X\rangle_c .
\end{aligned} \tag{6}
$$

The second equality uses the differentiated Ward identity. For $J=I$, $\theta_I^\gamma\partial_{\theta_I^\alpha}\theta_I^2=\delta^\gamma_\alpha\theta_I^2$. Thus

$$
\boxed{\displaystyle
C_{\bar I I,\alpha\dot\beta}[f;X]
=2\sigma^\mu_{\alpha\dot\beta}\int d^4y\, f(y)\,
\partial_{y^\mu}\langle\mathcal O_I(y)X\rangle_c .} \tag{7}
$$

Two checks are available at nonzero momentum before using a neutron mass. Changing the shape of the plateau away from $f$ and $X$ leaves (6) unchanged. Also $C_{\bar L B}=0$ since $\theta_L^\gamma\theta_L^2=0$. The opposite ordering $C_{\bar B L}$ probes the mixed $\theta_B\theta_L$ component through $M\theta_B^\gamma\partial_{\theta_L^\alpha}\theta_L^2$. It can be a gradient even though $\{\bar q_B,q_L\}=0$, because $\bar q_B F_B$ is a gradient. Additional selection rules can set its matrix element to zero.

## The inner contact

For a regulated action with the above source convention, the left side of (6) expands with spinor indices suppressed as

$$
\begin{aligned}
 C_{\bar J I}[f;X]&=
 \left\langle \left(\int d^4x\,[\chi\,\bar b_J+
             (\partial_\mu\chi)\bar S^\mu_J]\right)
             b_I[f]X\right\rangle_c
 +\left\langle(\overline{\mathscr W}_{J,\chi}D_{I,f}S_R)X
   \right\rangle_c,\\
 b_I[f]&=D_{I,f}S_R .
\end{aligned} \tag{8}
$$

The first term includes both the current flux and the explicit breaking throughout the integration region. Its integrand after integration by parts is $\chi(\bar b_J-\partial\cdot\bar S_J)$. The second term is the explicit source dependence of the inserted operator. It involves a local second derivative of the action. Its sign follows by differentiating $e^{-S_R}D_{I,f}S_R$ with a left odd derivative and using (3). A numerical calculation can use the second derivative of the regulated functional directly. It then already includes both terms.

In a linear, unevaluated auxiliary-field action the second term may vanish. Eliminating the auxiliaries moves contacts between the two terms. For example, with $B$ manifest, the $\theta_L$ component of $\mathcal U$ contains $\operatorname{Tr}\Phi W_\alpha$ up to convention. Its $\theta_B^2$ component contains $F_\Phi\lambda_\alpha$. An odd source $\zeta^\alpha$ for this component enters a Gaussian block of the form

$$
F^\dagger G F + H^\dagger F+F^\dagger H,\qquad
H^\dagger\supset\zeta^\alpha\lambda_\alpha,\qquad
H\supset\bar\zeta_{\dot\alpha}\bar\lambda^{\dot\alpha}.
$$

Eliminating $F$ gives $-H^\dagger G^{-1}H$ and thus a local $\zeta\bar\zeta$ term. The two $L$ variations in (8) weight this part by $|M|^2$. Keeping the auxiliary contraction and adding the induced contact a second time would double count it. This example concerns one block and does not specify the full contact coefficient.

Consequently, a fixed-source variation $\bar q_J^\Phi b_I$ can miss the source term in (8), and the separated product of two divergences omits the prescription at coincidence. A bare current normalization from translations fixes neither arbitrary finite extensions of that product nor the choice of soft action. The definition (6) ties these choices to a single source functional.

### Conditions on renormalization

* The algebra in (5) acts on external sources. No finite off-shell realization of all hypermultiplets is required. With on-shell transformations, retain the equations-of-motion terms and their Schwinger–Dyson contacts until after differentiating the Ward identity. In a gauge-fixed formulation one may work with the renormalized Slavnov identity and sources for composite variations. Gauge transformations on the neutral coupling and on gauge-invariant remote interpolators vanish. Dropping equations of motion inside an undifferentiated product can change (8).
* Counterterms must implement the same family of theories for the mass derivative and for both odd variations. Pure-source contact polynomials drop out of the connected remote coefficient. A local extension involving dynamical fields can affect (8). Fix it by the differentiated spurion identity and the specified ultraviolet boundary action. Terms introducing independent soft parameters define a different family. Current improvements by antisymmetric divergences do not change the integrated Ward combination.
* If $\overline{\mathscr W}_{J,\chi}W=\mathcal A_{J,\chi}$, the last expression of (6) acquires $-[D_{I,f}\mathcal A_{J,\chi}]_{*,X}$. Its vanishing in this sector, or the prescribed subtraction of a known remainder, is required. Restoration of a constant-coupling supersymmetry Ward identity alone is insufficient. [Kraus, Rupp and Sibold](https://arxiv.org/abs/hep-th/0212064) illustrate local-coupling subtleties in a different, $\mathcal N=1$ pure gauge theory. No anomaly classification for the present source functional is inferred from that example.
* In an effective theory reached by decoupling, match the **local** source functional through the derivatives in (6). Matching only the physical action with all odd sources zero generally loses the inner contact. The two terms in (8) separately can change under field redefinitions. Their sum obeys (7) for a fixed matched deformation.

## Extracting the observable

Use both (7) and its companion with $q$ acting on $\bar b$. Choose the same continuation phase for their translation brackets. Let $\widetilde C_I$ denote this companion with spinor indices in the same order. For the unsmeared insertion at $y$ set

$$
 \mathcal C_{I\mu}=\frac14\bar\sigma_\mu^{\dot\beta\alpha}
 (C_{\bar I I,\alpha\dot\beta}+\widetilde C_{I,\alpha\dot\beta}).
$$

Since $\operatorname{tr}(\bar\sigma_\mu\sigma^\nu)=2\delta_\mu^\nu$, this extracts $\partial_\mu(\mathcal O_I+\mathcal O_I^\dagger)$ in the connected correlator. The conjugate insertion is necessary for a real mass derivative.

Assume an isolated stable neutron pole on a single smooth branch and a nonzero interpolator overlap. Extract the double external pole with covariant state normalization $2E(2\pi)^3\delta^3(\mathbf p'-\mathbf p)$. Divide out the measured overlaps, project onto the spin average, and subtract the vacuum. Equivalently use well-separated Euclidean source and sink and project onto this state. The support choice in (3) excludes the transformations of these external operators. Such endpoint terms in an integrated mass derivative affect overlap factors and must be distinguished from the energy shift. For the Euclidean separation argument see [Bouchard et al., §II](https://arxiv.org/pdf/1612.06963#page=2).

Use the Fourier convention $\partial_i\mapsto i q_i$ and a spacelike Breit-frame transfer with $q_i\ne0$. Let $\widehat{\mathcal C}_{Ii}$ denote the resulting matrix element. If the scalar form factor is regular at zero transfer, (7) and Feynman–Hellmann give

$$
\begin{aligned}
\Sigma_I&=\lim_{\mathbf q\to0}\frac{\widehat{\mathcal C}_{Ii}(\mathbf q)}
                                     {2m_n\,i q_i}\\
&=\frac{1}{2m_n}\langle n|\mathcal O_I+\mathcal O_I^\dagger|n\rangle_c
=\mathcal D_I m_n,\\
\mathcal D_B&=\rho\partial_\rho+\bar\rho\partial_{\bar\rho}
                =\left.\partial_{\log |s|}\right|_{M},\\
\mathcal D_L&=M\partial_M+\bar M\partial_{\bar M}+\mathcal D_B
                =\left.\partial_{\log |M|}\right|_{s}.
\end{aligned} \tag{9}
$$

The partial derivatives on the left of the last two lines use independent $(M,\rho)$ coordinates. The equalities on the right use $\rho=Ms$. Hold the phases, $\tau_0$, physical units, supersymmetric ultraviolet hypermultiplet masses and all other independent inputs fixed. The sign of $\mathcal O_I$ is the Euclidean action derivative, equivalently the physical Hamiltonian derivative after matching. In (9), $\Sigma_I$ has mass dimension one. Division by $m_n$ gives the logarithmic derivative of the mass.

One can verify the normalization by varying the same real ray in the zero-momentum neutron two-point function $G_n(t)$. For $G_n(t)\sim Z_ne^{-m_n t}$, $-\mathcal D_I\log G_n(t)=t\Sigma_I-\mathcal D_I\log Z_n+o(1)$. This test never uses a coincident current product. The inner contact in (8) remains essential in the current measurement. Setting $q=0$ before taking the slope would instead annihilate the gradient.

If the conformal ultraviolet theory has no other scale, simultaneous rescaling of $M,s,m_f$ gives

$$
\Sigma_B+\Sigma_L=m_n-\sum_f\partial_{\log|m_f|}m_n. \tag{10}
$$

This is homogeneity of the physical mass with the dimensionless data fixed. Include the Euler derivatives of any additional dimensional input. A finite box, an independently fixed cutoff or a separately selected dimensionful modulus requires care. A massless limit with an overlapping multiparticle threshold requires a separate regularity argument.

The [linked soft-source calculation](neutron-linked-soft-source.md) motivates the weak-branch hypothesis $\Lambda_6^7\simeq A(\tau_0)|M|^3 |s|^4$. At leading order the one-loop beta coefficients are $0,3,7$ across the adjoint and superpartner thresholds. This power law additionally needs the superpartner masses to follow $|s|$ with negligible logarithmic derivatives of the matching factors. If the only appreciable dependence of the neutron mass on these two directions is through $\Lambda_6$ at fixed low-energy invariant quark masses, put $H=\partial_{\log\Lambda_6}m_n$. Then

$$
(\Sigma_B,\Sigma_L)\simeq H(4/7,3/7).
$$

The ratio approaches $4/3$ when the omitted derivatives and power corrections are small compared with the nonzero common response $H$. This is an extra prediction of the matching assumptions. The condition $m_f\ll T$ at the superpartner threshold alone does not bound the quark sigma terms or prove these errors small. In particular (10) retains the quark terms even when all six flavors occur in the beta coefficient at $T$. A threshold treatment using three-flavor QCD must carry the intervening heavy-quark matching and the mass derivatives through it.

## Transport between dual frames

At the massless parent, [Argyres and Seiberg, §2.1](https://arxiv.org/pdf/0711.0054#page=8) identify the strong-coupling cusp of the six-flavor theory with weak $SU(2)$ gauging of an $E_6$ sector and one doublet hypermultiplet. The dimension-two Coulomb coordinate belongs to the gauged $SU(2)$ direction and induces an $E_6$ mass deformation on its Coulomb branch. The dimension-three Coulomb coordinate belongs to the $E_6$ theory. This identifies which marginal multiplet to transport. The curve coordinates alone do not calibrate a canonically normalized adjoint threshold.

Choose a regular overlap of conformal-manifold charts $\tau'=g(\tau)$ with $g'\ne0$. Identify the two supersymmetry frames by transporting their common translation normalization, the relative $SU(2)_R$ basis and the chiral phases. The mass source selects which direction survives for $s=0$, namely $B$. In the full coupled dual theory the supercharges act on the gauged sector, the doublet and the interacting sector. A supercharge acting on just one decoupled factor at the cusp is insufficient.

For the holomorphic coordinate change with the other backgrounds held fixed,

$$
\mathcal T'=g(\mathcal T),\quad
M'=g'(\tau_0)M,\quad \rho'=g'(\tau_0)\rho,\quad s'=s .
$$

Indeed $(\mathcal T_*-\tau_0)^2=0$. The source derivative transforms by the inverse Jacobian, $\mathcal U'_R=(d\mathcal T/d\mathcal T')\mathcal U_R$, in the transported source frame up to derivatives of local counterterms. At $\theta_L=0$ the Jacobian has no $\theta_B^2$ term. Its first $\theta_L$ derivative also vanishes there. Thus $u,F_B,q_Bu,q_Lu,q_LF_B$ transform with the same inverse factor at this background. In particular the two supercharge descendants are

$$
 \rho\,q_Bu \ \longleftrightarrow\ \rho' q'_Bu',\qquad
 M q_LF_B+\rho q_Lu\ \longleftrightarrow\
 M' q'_L F'_B+\rho' q'_L u' .
$$

These arrows state the transformation of source insertions in a matched functional. They require the same completion as (6), including any source redefinitions outside the displayed slice. In differentiating nonlinear coordinates twice one must transform the tangent and any local second derivatives as well. If a change of frame mixes the flavor sources, transport the entire tangent, including the induced flavor derivatives. Pure mass-polynomial identity shifts drop out of the connected neutron matrix element.

Three normalizations have different origins.

* The stress-tensor multiplet fixes the supercharge action by the common translation bracket. There is no independent adjustment of the two Ward coefficients in (7).
* The marginal two-point normalization is the Zamolodchikov metric component. It transforms as $g_{\tau'\bar\tau'}=|d\tau/d\tau'|^2 g_{\tau\bar\tau}$. In the convention of [Gomis and Ishtiaque, Eq. (2.37)](https://arxiv.org/pdf/1409.5325#page=9), $g_{\tau\bar\tau}=12\partial_\tau\partial_{\bar\tau}\log Z_{S^4}$. It can depend on the coupling. Supersymmetry fixes the relative descendant normalizations once the primary and the charge basis are fixed.
* The [Higgs-branch baryon and moment-map sources](neutron-dual-source.md) have their own normalization. Neither their protected parent data nor the marginal metric fixes the neutron overlap, the normalization of a physical heavy threshold or the non-supersymmetric operator matching along this flow.

Consequently the algebra transports (7) under a pure reparametrization. A quantitative dual prediction for a particular massive neutron branch also needs the mass and source map, the branch identification and the matching of local counterterms. The first direct test is to compare (8) with the independently varied two-point energy slope for each real ray, checking the mixed null channel and the plateau dependence at nonzero transfer.
