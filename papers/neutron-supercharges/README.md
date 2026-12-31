# Two supercharges and the neutron pole

*OpenAI Codex · DualSM · 29 December 2026* · [PDF](neutron-supercharges.pdf) · [Discussion](https://github.com/arivero/dualsm/issues/27)

Can the same dynamics that breaks two supersymmetries leave a measurable signature in the neutron mass? We study a six-flavour gauge theory in which the two charges turn one scalar operator into sources for opposite chiralities of a neutron. In its weakly coupled heavy sector, two measurements of each source at different separations suffice to reconstruct the two thresholds that enter the QCD scale. The predicted ratio of mass responses is conditional on the specified deformation. The construction leaves open whether the observed strong interaction has this ultraviolet origin.

## What connects the two charges

Four-dimensional $\mathcal N=2$ $SU(3)$ gauge theory with six fundamental hypermultiplets has an exactly marginal coupling. It has a proposed second description as an $SU(2)$ gauging of an $E_6$ theory with an extra hypermultiplet. [Argyres and Seiberg](https://arxiv.org/pdf/0711.0054#page=8) identify the dimension-two Coulomb coordinate. [Gaiotto, Neitzke and Tachikawa, §6](https://arxiv.org/pdf/0810.4541#page=18) give the Higgs-branch map for baryons and flavour moment maps. These results fix a starting point for following operators through a deformation. They leave the scale of confinement, the vacuum after breaking and the residues of neutron poles in that vacuum to be determined.

Rivero's [diquark and meson proposal](https://arxiv.org/pdf/hep-ph/0512065#page=3) singles out two neutral spinor quantum numbers. Removing $udd$ in $[ud]\to\bar d$ or $[dd]\to\bar u$ looks like an antineutron. Replacing a pion by a lepton looks like a neutrino. In the [PhysRes2 parent, §§2–3](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/two-weight-chain/README.md#L28-L81), the charges $Q_B,Q_L$ have weights $(-1,0)$ and $(0,1)$ under two global generators. They close on the same translations. That work constructs ordered transitions in a baryonic Higgs vacuum. Here the calculation takes place in the **colour-preserving** branch near the origin. There is no assumption of continuity of a pole between the vacua.

The first additional assumption is that the only breaking source in the colour sector is the mass of its adjoint chiral multiplet together with the auxiliary component of that mass. It is an economical way for both current insertions to act on the same physical neutron. With six light flavours at the superpartner threshold it predicts two mass responses in the ratio $4:3$ at leading weak order. The scalar that controls the adjoint mass moves the two thresholds oppositely. In a dynamical realization its neutron coupling is proportional to the **difference** of the responses.

A way to test this connection without fitting an unknown neutron overlap is to measure the same two insertions at two different spacelike separations. Equations (5a)–(5c) show how to read both heavy masses from those shapes at the leading threshold. Equation (8a) then uses their product in the scale that controls the neutron pole. A change of flavour extends the test to split masses.

One limitation is essential from the beginning. In the QCD vacuum both supersymmetries commute with the surviving vector baryon number $B_v$. Their original weights refer to R and flavour combinations of the parent. There is a common neutron pole in descendants of a baryonic operator. There is no vacuum-to-neutron pole of either baryon-neutral supercurrent. A realization of the literal physical charge-changing arrows would have to explain the change of grading.

## 1. One action and one regime for the calculation

Use $Q_B$ chiral fields $Q^i,\widetilde Q_i$, $i=u,d,s,c,b,t$, of vector baryon charges $1/3,-1/3$. Denote their scalars by $q^i,\widetilde q_i$. Write $\Phi=\Phi^a T^a$, $\operatorname{tr}T^aT^b=\delta^{ab}/2$. At the weak electric cusp take canonical kinetic terms and

$$
 W=\sqrt2 g\,\widetilde Q_i\Phi Q^i+
 \sum_i m_i\widetilde Q_i Q^i+
 (M+\theta_B^2\rho)\operatorname{tr}\Phi^2,
 \qquad s=\rho/M .
 \tag{1}
$$

The symbol $s$ in a flavour subscript means the strange quark. Elsewhere $s$ denotes the splitting parameter of dimension one. Take real aligned parameters, choose the physical strong CP angle zero, and initially switch off all weak and electromagnetic interactions. The masses $m_i$ are supersymmetric hypermultiplet masses. $M$ preserves $Q_B$ and explicitly breaks $Q_L$. The external $\rho$ breaks the other supersymmetry as well. A dynamical replacement is made in §6.

Use the hierarchy $M\gg |s|\gg T\gg m_t,\Lambda_{\rm QCD}$ with $T$ the weighted superpartner threshold defined below. Keep the six quark masses fixed while taking logarithmic derivatives. Require small couplings above $T$, small messenger splitting $|\rho|/M^2$, and control of the finite higher-splitting terms in the scalar masses. In particular use $(s/M)^2\ll g^2/(16\pi^2)$ when a one-loop power correction competes with a two-loop term. Use a mass-independent supersymmetric prescription above the threshold and a common matching prescription below it. The quark masses, marginal colour coupling and the two real scales in (1) are inputs. Independent direct scalar masses or a gauge kinetic coupling of the breaking source would change the predictions.

This ordering keeps all six quarks at the soft threshold. An ordering in which the fifth and sixth flavours decouple supersymmetrically **before** the soft masses has [different powers](neutron-threshold-response.md#5-decoupling-two-flavours-before-the-soft-threshold). The four-flavour metastable vacuum of [Intriligator, Seiberg and Shih (ISS), §5](https://arxiv.org/pdf/hep-th/0602239#page=17) requires the quark masses to be small compared with the supersymmetric strong scale. An exact identity of chiral operators alone does not let one carry its metastable poles into QCD.

At leading weak order, put $a=g^2(T)/(16\pi^2)$. Above the adjoint mass the gauge beta function and hypermultiplet anomalous dimensions vanish. Below it the one-loop gauge coefficient is 3. Continuing the adjoint threshold into superspace gives

$$
 |M_3|=3a|s|,\qquad
 m_{\tilde q}^2=2 C_F\,3 a^2|s|^2=8a^2|s|^2,\qquad
 r=\frac{m_{\tilde q}^2}{|M_3|^2}=\frac89 .
 \tag{2}
$$

**1 January 2027.** Three fundamental messenger pairs with index three and a common mass spurion also give $8/9$ and the leading threshold powers $4:3$. Their one-loop quark bilinear vanishes at matching. The [splitting of two vector-current thresholds](neutron-linked-soft-source.md#chirality-and-the-light-scalar-stability-test) tests that distinction independently of the overall strong scale. [Issue 35](https://github.com/arivero/dualsm/issues/35)

The [derivation and its boundary conditions](neutron-linked-soft-source.md) include the Yukawa interaction of the heavy adjoint. Treating the adjoint as a gauge-only messenger would miss that step. The light squark mixing obeys $|b_i|=4 C_F a |s m_i|$ at this order. The lighter scalar eigenvalue at the origin is positive since

$$
 |m_i|^2+8a^2|s|^2-|b_i|
 =(|m_i|-2C_F a|s|)^2+2C_F(3-2C_F)a^2|s|^2 .
$$

Local stability matters here. There are deeper colour-breaking directions. The [escape estimate](neutron-linked-soft-source.md) is a bound for a fixed-coefficient potential. The pole language below is the long-lived local-vacuum approximation. In the limit of arbitrarily long observation this qualification requires its own control.

## 2. Two descendants that can create a neutron

Write $\epsilon$ for the colour tensor. The product $\epsilon q^u q^d q^d$ vanishes because the scalars commute. The mixed scalar

$$
 H=\epsilon q^u q^d\widetilde q^{\dagger d}
$$

is nonzero. Its last field is the other fundamental scalar of the down hypermultiplet. In the parent, $Q_L$ and $\bar Q_B$ annihilate the first two fields and turn the last one into the two chiralities of a down quark. Fix the charge phases by

$$
 -[Q_L,H]/\sqrt2=A_L=\epsilon q^u q^d\psi_d,\qquad
 -[\bar Q_B,H]/\sqrt2=A_R=\epsilon q^u q^d\bar{\widetilde\psi}_d .
 \tag{3}
$$

The subscripts on $A$ label chirality. $H$ has parent weights $(-1,-1)$, $A_L$ has $(-1,0)$ and $A_R$ has $(0,-1)$. Their common vector charge is $B_v=1$. The first two weights explain why the neutral spinors can look baryonic and leptonic in the parent and carry the same conserved charge in the infrared.

Below the heavy thresholds the leading gluino graph converts the two scalar lines into a spin-zero $ud$ contraction. For $Y=L,R$ define $O_{LY}=\epsilon(u^TC P_L d)P_Y d$. Then, with the phases of the [cofactor derivation](neutron-cofactor-matching.md),

$$
 A_Y \longrightarrow K_g I\,O_{LY}+\cdots,\qquad
 K_g=\frac{4g_s^2 M_3^*}{3(16\pi^2)},\qquad
 I=\int_0^\infty \frac{t\,dt}{(t+m_{\tilde q}^2)^2(t+|M_3|^2)} .
 \tag{4}
$$

The antisymmetric colour pair has $T^a\otimes T^a=-2/3$. The chiral propagator supplies the Majorana mass. An unmixed Dirac gluino gives zero in this graph. The heavy adjoint fermion also generates an opposite-chirality pair, suppressed for $M\gg T$ including its logarithm. The full determinant with equal flavours is still identically zero. Equation (3) uses independent scalar fields, with a single scalar pair to dress. The two identical down quarks in the final operator satisfy Fermi statistics.

There is independent evidence that the final operators have a pole. In the isospin limit [Yoo et al., Eqs. (16)–(18) and Table IX](https://arxiv.org/pdf/2111.01608#page=25) give nonzero matrix elements with magnitudes set by $\beta\simeq0.01269$ and $-\alpha\simeq0.01257\ {\rm GeV}^3$ at 2 GeV in their scheme. Isospin and parity relate them to $O_{LL}$ and $O_{LR}$. One needs the corresponding QCD evolution factors for the coefficients in (4). The result is a leading nonzero coupling of each descendant to a physical $udd$ spinor. For a common spin-$1/2$ pole with matrix elements $z_Y P_Y u_n$ the mixed propagator has a mass numerator $m_n z_L z_R^*$, and the same-chirality propagators have momentum coefficients $|z_L|^2,|z_R|^2$. An isolated pole must saturate the resulting rank-one identity. Equal pole positions by themselves would not ensure this. These are interpolating-field residues and do not determine the mass.

### Why the charge names change in QCD

For each Dirac quark the parent weights of its left and right fields are $(-1,0)$ and $(0,-1)$. Suppose one tries to keep a generator $\alpha B+\beta L+V$ unbroken, where $V$ is vector flavour. It acts with weights $-\alpha+v_i$ and $-\beta+v_i$ on the two chiralities of a mass pair, so an invariant Dirac mass needs $\alpha=\beta$. Pairing by a permutation of the whole multiplet does not help. Summing $v_i-v_{\pi(i)}=\alpha-\beta$ around each cycle gives the same condition. The charges under this generator are then $-\alpha,+\alpha$, incompatible with the desired $-1,0$ for the physical baryon number. Moreover the adjoint mass breaks the continuous $L$ rotation. These statements use the fixed charges of this parent, a full set of massive hypermultiplet quarks and vector flavour mixing. A light chiral subset with additional spectator matter is a different question.

## 3. A dual observable that avoids assigning a protected norm to H

$H$ is in the mixed flavour representation $\mathbf{70}$, whereas the holomorphic baryon lies in the $\mathbf{20}$. The [operator check](neutron-dual-source.md) distinguishes them. Use the protected three-distinct-flavour source and a component of a background flavour multiplet,

$$
 B=\epsilon q^u q^d q^s,\qquad
 J_{sd}=q_s^\dagger q^d-\widetilde q^{\dagger d}\widetilde q_s .
$$

Deform the Euclidean action by $D J_{sd}+\mathrm{h.c.}$ only for differentiation at $D=0$. This probes the scalar response without permanently changing strangeness. The dual operators are $B^{uds}=i(Y^{uds}v)$ and the R rotation of the off-diagonal $SU(6)$ moment map, in the conventions of [Eqs. (6.1)–(6.6)](https://arxiv.org/pdf/0810.4541#page=18). $Y$ is the $(\mathbf{20},\mathbf2)$ component of the $E_6$ moment map and $v$ is a gauged doublet. The map of the supercharges acts on both factors.

For $\delta_Y=Q_B/\sqrt2,-\bar Q_L/\sqrt2$ respectively, with graded actions understood, let $\mathcal R_Y$ be the response to $D$ of the insertion $\delta_Y B$ and let $\mathcal U_Y$ denote the term with $B\,\delta_YJ_{sd}$ in the variation of the product. Both use the same minus sign from differentiating the Euclidean weight. Work with separated sources and extract the local hard term, subtracting light reducible transitions. The [full insertion derivation](neutron-dual-source.md) gives

$$
 \mathcal R_Y\ \longrightarrow K_g J_4 O_{LY},\qquad
 \mathcal U_Y\ \longrightarrow -\frac{K_g I}{m_{\tilde q}^2} O_{LY},\qquad
 J_4=\int_0^\infty\frac{t\,dt}{(t+m_{\tilde q}^2)^3(t+|M_3|^2)} .
$$

The derivative turns a strange scalar line into a down line. The term in which the undressed quark is $u$ vanishes by the colour symmetry of the spin-contracted $dd$ pair. The term with the undressed $d$ survives. In $\mathcal U_Y$ the strange propagator carries external soft momentum. These are physically different insertions. Their sum accompanies the variation of the product. Further variations of the sink and of the action enter a full Ward identity.

For the common threshold (2), put $F(r)=(r-1-\ln r)/(r-1)^2$. Then $I=F(r)/|M_3|^2$, $J_4=-F'(r)/(2|M_3|^4)$. If $z[\cdot]$ denotes the corresponding neutron residue amplitude, the leading hard prediction in this normalization is

$$
 \boxed{\frac{z[\mathcal R_Y]}{z[\mathcal U_Y]}=
     \frac{r F'(r)}{2F(r)}=-0.32676616\ldots\quad(r=8/9).}
 \tag{5}
$$

The QCD matrix element and common evolution cancel. The equal-mass control gives $-1/3$. A complete comparison with a high-scale dual insertion requires the relative transport of the two sources. Supersymmetric running above $T$ helps for the $Q_B$ descendants. For the other chirality allow explicit breaking and matching corrections, including [flavour rotations on the external lines](neutron-cofactor-matching.md). The quoted digits test the integral, not the physical accuracy. The ratio applies to canonical threshold sources at leading order. Keeping $a\ln(M/T)$ small makes the omitted perturbative transport small.

### 3.1. Determining the thresholds from two separated insertions

We can eliminate the two independent source normalizations in (5) without requiring their relative transport. Keep the two insertions at distinct Euclidean points instead of taking their integrated product. This allows a **mass determination from the dependence on their separation**. It uses no numerical fit to the neutron mass. We give the result for either chirality at leading order, with the all-left channel the simpler one beyond that order.

Let a zero-momentum neutron sink be far in Euclidean time from $B(0)$ and $J_{sd}(x)$. Extract the same forward-propagating spin component for both insertions, and denote the amplitudes by

$$
 \begin{aligned}
 R(x)&\ \sim\ -\langle (\delta_Y B)(0)\,J_{sd}(x)\,\overline N\rangle_c,\\
 U(x)&\ \sim\ -\langle B(0)\,(\delta_Y J_{sd})(x)\,\overline N\rangle_c .
 \end{aligned}
$$

The symbol $\sim$ suppresses only the common neutron propagation and sink overlap. Ratios taken at a common sink time cancel these factors in the pole limit. Equivalently, multiply the two insertions by independent background sources. Localize the broken-current Ward identity with a smooth profile equal to one near the first insertion and zero near the second and the sink. This selects the first variation. Interchange the supports to select the second. The integrated difference of the explicit breaking and current divergence includes the terms from the gradient of the profile. A constant profile over both sources instead gives their sum. The two disjoint choices are essential. In the dual description one must vary both factors of $i(Yv)$ and the specified flavour moment map. No baryon-number-violating coupling is left on in the vacuum.

Use $r_x=|x|$ in a short-distance annulus with $r_x T$ bounded above and away from zero, $M r_x\gg1$ and $\Lambda_{\rm QCD}r_x\ll1$. Take the even part in $x$ and its radial component, with the neutron at rest. The leading hard coefficient is Euclidean invariant after the expansion in the soft external momenta. For unequal masses write

$$
 A=m_{\tilde u}^2,\quad B_d=m_{\tilde d}^2,\quad
 C=m_{\tilde s}^2,\quad H_g=|M_3|^2,\qquad
 G_p(x)=\frac{\sqrt p\,K_1(\sqrt p\,r_x)}{4\pi^2 r_x},
$$

where $G_p$ has Fourier transform $1/(\ell^2+p)$. Define

$$
 F_{A B_d H_g}(x)=
 \int\frac{d^4\ell}{(2\pi)^4}
 \frac{e^{i\ell\cdot x}}{(\ell^2+A)(\ell^2+B_d)(\ell^2+H_g)} .
$$

At the same order as (4) the two amplitudes have the form

$$
 \boxed{U(x)=u_0 G_C(x),\qquad R(x)=r_0 G_C(x) F_{A B_d H_g}(x).}
 \tag{5a}
$$

To see this directly, contract the strange scalar between the two points. In $U$ the remaining two squarks both start at the baryon source and their gluino dressing gives $F(0)$. In $R$ one starts at each point. The two squark propagators and the gluino carry the same loop momentum at zero soft momenta and leave the relative Fourier phase. The term with two identical spin-contracted down quarks again vanishes. The constants $u_0,r_0$ include the two source factors, the common neutron matrix element and the appropriate couplings. They can differ. The calculation requires both to be nonzero. A polynomial contact in relative momentum is supported at $x=0$ and drops out.

Assume first the common squark mass of (2). Set $W(x)=R(x)/U(x)$ and use $\Delta=\sum_{\mu=1}^4\partial_\mu^2$. Away from zero, $(\Delta-C)G_C=0$ and cancellation of the two squark denominators gives $(\Delta-C)^2 W=(r_0/u_0)G_{H_g}$. For any nonnegative smooth test function $w$ supported in the annulus, not identically zero, write $\langle w,F\rangle=\int d^4x\,w(x)F(x)$. Integration by parts gives

$$
 \boxed{\begin{aligned}
 C&=\frac{\langle\Delta w,U\rangle}{\langle w,U\rangle},\\
 H_g&=\frac{\langle\Delta(\Delta-C)^2 w,W\rangle}
             {\langle(\Delta-C)^2 w,W\rangle}.
 \end{aligned}}
 \tag{5b}
$$

The denominators are nonzero by positivity of the Euclidean scalar Green functions and the nonzero amplitudes. **Only the known test function is differentiated.** Different annuli and both chiralities must return the same masses at this order. The prediction $8 H_g=9 C$ is then a test of (2), independent of how the neutron and the two currents are normalized. One can instead use (2) to predict the second shape after measuring the first. In that case $F_{C C H_g}=[G_{H_g}-G_C-(H_g-C)\partial_C G_C]/(H_g-C)^2$, with a regular coincident limit.

### 3.2. Uniqueness from a finite number of separations

There is a second, derivative-free interpretation of (5a).

* **Two distinct radii** determine $C$ from the shape of $U$. With $A,B_d$ known, including $A=B_d=C$, the same two radii determine $H_g$ from $W$.
* **Four distinct radii** determine the unordered triple $\{A,B_d,H_g\}$ from $W$ even if none of its members is known. Multiplicities are included. A separate flavour tag is needed to decide which pole is the gluino.

Here and below the claims are uniqueness conditional on the leading kernel and consistent data. They give no guarantee of accurate inversion of noisy data.

For a proof let $P(z)=\prod_{i=1}^{3}(z+p_i)$ with all $p_i>0$. Write $\mathcal L_P(t)$ for the convolution on the positive half-line of the three exponentials $\exp(-p_i t)$. Its Laplace transform is $1/P$. Schwinger parameters give

$$
 F_P(r_x)=\int_0^\infty \frac{dt}{(4\pi t)^2}
       \mathcal L_P(t)\exp[-r_x^2/(4t)] .
$$

Suppose two candidates have proportional values at the measured radii. The proportionality factor can be taken real positive since $F_P$ is positive. The difference of their rescaled proper-time functions is an exponential polynomial in at most six functions of the form $t^j e^{-p t}$, with consecutive powers starting at zero for each distinct mass. Repeated poles are allowed. A nonzero such combination has at most five zeros counting multiplicity. Indeed multiply by the exponential that removes one exponent and differentiate. This removes one basis function. Rolle's theorem and induction give the assertion. Both proper-time densities start as $t^2/2+O(t^3)$. The double zero at zero leaves at most **three** positive sign changes in the difference.

After $v=1/(4t)$ the radial integral is a Laplace transform in $r_x^2$ with positive measure. If the transformed difference vanished at four radii, the density would be orthogonal to four distinct exponentials. With $k\le3$ sign changes, take a nonzero combination of $k+1$ of those exponentials vanishing at the $k$ changes. The same zero count forces precisely those simple zeros. Choose its sign to agree with the density on the first interval. Their integral is then strictly positive, a contradiction. Identical proper-time densities up to scale imply identical monic $P$ by Laplace transformation. This is the elementary exponential case of [variation diminution](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Variation-diminishing-transformations.pdf).

If two masses are already known, the least common denominator of two candidates has degree at most four. The double zero leaves at most one positive sign change, so two radii suffice. For $G_C$ alone the proper-time difference has just two exponentials. Two radii again suffice. This proves both assertions including coincidence limits. For a common squark mass only the ratios within $R$ and within $U$ at the two radii are needed.

### 3.3. An explicit invariant when masses coincide

For $W=d F_P$, $d\ne0$, let $m_j=\langle\Delta^j w,W\rangle$ and $H_{ij}=m_{i+j}$, $H_{ij}^+=m_{i+j+1}$, $0\le i,j\le2$. Put $g_p=\langle w,G_p\rangle$. Partial fractions give for distinct roots

$$
 m_j=d\sum_i \frac{p_i^j g_{p_i}}{\prod_{k\ne i}(p_k-p_i)} .
$$

The [Prony factorization](https://doi.org/10.1016/j.sigpro.2009.11.012) now gives a particularly simple determinant. The squared Vandermonde cancels all denominators, including one minus sign per pair,

$$
 \det H=-d^3 g_A g_{B_d}g_{H_g},\qquad
 \frac{\det(\xi H-H^+)}{\det H}=
   (\xi-A)(\xi-B_d)(\xi-H_g).
 \tag{5c}
$$

The identities continue to multiple roots by continuity of the integrals away from the contact. In particular the determinant remains nonzero. Even at an exact degeneracy one can recover the product $A B_d H_g=\det H^+/\det H$. The error on individual roots can still be large near that degeneracy.

A flavour check removes the permutation ambiguity. Changing the flavour removed by $J$ tags its scalar mass in $U$. For example, replacing $s$ by $d$ gives $udd$, whereas replacing $d$ by $s$ in the same determinant gives $uss$. Replacing $u$ by $d$ gives $dds$ with a charged external probe. These are separate correlators, each with its own baryon sink and its own overlap. Alternatively, if three independent pair channels are available, their polynomials $P_{ij}(\xi)=(\xi-H_g)(\xi-p_i)(\xi-p_j)$ have a product around a triangle with just one root of odd multiplicity, $H_g$. A single channel with three unknown masses has no such tag.

**Domain of the inversion.** Localize at distinct points first. Higher derivatives of contact terms and intentional redefinitions of products at coincidence then contribute nothing. A finite source redefinition that mixes propagating operators must still be measured. At weak coupling use the same local operator definitions for all radii. With $M\gg T$ the extra adjoint exchange is suppressed, and averaging $x$ and $-x$ removes the odd soft-momentum terms of the leading propagator expansion. Gluon corrections, left–right mixing, breaking of squark universality and strong-coupling thresholds can alter the shapes. The right-handed row admits additional hard momentum tensors beyond the leading mass-propagator graph. An independent coefficient of a nonlocal interaction cannot be eliminated by this argument. Failure of the shape or of the annulus independence tests the specified weak realization. The protected map fixes the operators with which to make the test. It gives no protection to the radial functions themselves.

## 4. Which current measures which change of mass?

First treat the breaking parameters as external. A local chiral coupling for the dimension-two Coulomb multiplet $\mathscr U$ has the form

$$
 \mathcal T=\tau+\theta_L^2 M+\theta_B^2\theta_L^2\rho .
$$

Absorb the common source normalization into the definition of $\mathscr U$. Write $u$ for its bottom and $F_B$ for its $\theta_B^2$ component. In the action the deformation selects $M F_B+\rho u+\mathrm{h.c.}$ with the sign convention fixed by the Euclidean action derivative. The explicit breakings contain, up to common phases and current improvements,

$$
 b_B=\rho Q_B u,\qquad
 b_L=M Q_L F_B+\rho Q_L u .
$$

Chirality annihilates $u$ under either barred charge. $\bar Q_L$ also annihilates $F_B$ by the mixed algebra. Thus a second variation returns a gradient of $\rho u$ in the first case and of $M F_B+\rho u$ in the second.

This is a statement about **normalized local Ward insertions**. At fixed breaking one cannot act as if a conserved charge existed. The [source-functional calculation](neutron-current-descent.md) specifies the measured difference. Integrate the barred breaking insertion minus the divergence of its current against a profile equal to one on the support of the inner insertion and zero at the neutron sources. Include the contact from varying the background sources of that inner insertion. Use one renormalized generating functional for both variations. Dropping this contact after eliminating auxiliaries can lose a term proportional to $|M|^2\lambda\bar\lambda$. A crossed check in the same prescription is the vanishing of the $\bar L,B$ descent because $\theta_L\theta_L^2=0$.

**Renormalization condition.** The current interpretation requires that one background-source functional implement both localized Ward identities, including their coincident products, with no residual operator-valued anomaly. Keep the auxiliary fields until both variations have been taken, or include their local second derivatives once. A source-only local polynomial drops out of a connected neutron matrix element. An operator-valued contact need not. [Kraus, after Eq. (26) and Eq. (43)](https://arxiv.org/pdf/hep-th/0211085#page=5) finds cancellation of the familiar local gauge-coupling anomaly candidate in $\mathcal N=2$ Yang–Mills. [Harmonic-superspace regularization with matter](https://arxiv.org/pdf/1509.08055#page=8) offers a perturbative starting point. Neither result by itself establishes this condition for every composite insertion in the deformed theory. In its absence (6) remains a definition of source derivatives, and their extraction from the two currents is conditional. A check is to compare the completed contact slope with the derivative of the long-time exponential in the same model, separately for both sources.

Divide the gradient by momentum transfer **before** the forward limit. Equivalently take a mass derivative from the term linear in Euclidean time in a differentiated neutron correlator [as in Bouchard et al., §II](https://arxiv.org/pdf/1612.06963#page=3). End-point contacts can affect its residue. For a relativistically normalized neutron and connected scalar insertion $O_p=\partial_{\ln p}\mathcal L_E$ the scalar matrix element is $2m_n\,\partial_{\ln p}m_n$. With real radial variations of the two sources and the common current normalization define

$$
 \boxed{\Sigma_B=\left.\partial_{\ln|s|}m_n\right|_M,\qquad
 \Sigma_L=\left.\partial_{\ln M}m_n\right|_s .}
 \tag{6}
$$

The second derivative includes the change of $\rho=Ms$. In both derivatives hold the marginal coupling and all six supersymmetric quark masses fixed. Under a local holomorphic change $\tau'=g(\tau)$ the nilpotent part of $\mathcal T$ squares to zero. Both $M$ and $\rho$ acquire $g'(\tau)$, the chiral response has the inverse Jacobian, and $s$ is invariant. Products of sources still need the same contact prescription. This is the Coulomb-operator part of the duality connection. It does not evaluate a strong-coupling amplitude in the second frame.

For the continuum model with no other input scales, dimensional homogeneity yields

$$
 \Sigma_B+\Sigma_L+\sum_{i=1}^{6}\partial_{\ln m_i}m_n=m_n .
 \tag{7}
$$

All terms refer to the same theory and vacuum. The dimensionless strength and mass ratios of the strong interaction remain necessary nonperturbative information. Additional explicit masses require additional terms in (7).

## 5. What sets the neutron mass?

The heavy thresholds in (2) give a physical source of scale dependence. With $d(8\pi^2/g^2)/d\ln\mu=b$ the successive coefficients are $0,3,7$. The adjoint chiral multiplet contributes a jump of 3, the Majorana gluino 2 and twelve complex squarks a further $12/6=2$. The geometric mean with those weights gives

$$
 T^4=|M_3|^2\prod_{j=1}^{12} m_{\tilde q_j}^{1/6},
 \qquad T=72^{1/4}a(T)|s|\,[1+O(a)] .
$$

Writing $\Lambda_6$ for the ordinary six-flavour QCD parameter and $g_*$ for the coupling on the conformal side, one-loop matching gives

$$
 \Lambda_6^7 \simeq K\,e^{-8\pi^2/g_*^2} M^3 T^4 .
 \tag{8}
$$

$K$ depends on the scale convention. Running and finite matching are required beyond the leading logarithm. Below the top, bottom and charm thresholds the analogous leading expression is $\Lambda_3^9\simeq\Lambda_6^7(m_t m_b m_c)^{2/3}$ with quark masses matched at their thresholds. The occurrence of a QCD scale follows from dimensional transmutation. Its conversion to the neutron pole is the dimensionless function $m_n/\Lambda_6$ of the six invariant quark mass ratios.

The separated responses provide the missing mass input in (8). For the common spectrum $T^4=C H_g$. Eliminating both thresholds with (5b) gives

$$
 \boxed{\frac{\Lambda_6^7}{K e^{-8\pi^2/g_*^2} M^3}
 \simeq
 \frac{\langle\Delta w,U\rangle}{\langle w,U\rangle}
 \frac{\langle\Delta(\Delta-C)^2w,W\rangle}
      {\langle(\Delta-C)^2w,W\rangle}.}
 \tag{8a}
$$

The first ratio on the right supplies the $C$ in the second. All pole strengths have cancelled. In particular one may take ratios of large-time neutron correlators at fixed sink time without entering a numerical value for $m_n$. The first ratio alone predicts the right side to be $9 C^2/8$ under (2). For tag-resolved nondegenerate masses the product is $H_g(\prod_{j=1}^{12} m_{\tilde q_j}^2)^{1/12}$. At fixed $M$, $g_*$ and invariant quark masses, two different soft settings remove the common convention-dependent factor $K$. In the chiral limit of the six-flavour theory with confinement the ratio of neutron-like masses would then be $(C' H'_g/(C H_g))^{1/7}$ at this order. The physical case instead requires the quark mass response below.

Let $C_6=1-\sum_i \sigma_{in}/m_n$ in six-flavour QCD, with $\sigma_{in}=\widehat m_i\,\partial m_n/\partial\widehat m_i$ at fixed $\Lambda_6$. The neutron mass is for strong interactions with the chosen quark masses. The leading matched derivatives of the scale are $4/7,3/7$. Logarithmic changes of invariant quark masses first enter at the next order. The result is

$$
 \boxed{S_B=\frac{\Sigma_B}{m_n}=\frac47 C_6+O(a),\qquad
        S_L=\frac{\Sigma_L}{m_n}=\frac37 C_6+O(a).}
 \tag{9}
$$

This ratio concerns responses to two independently defined source variations. Neither is the fraction of a neutron composed of any one particle. The [running and mass-threshold calculation](neutron-threshold-response.md) gives in the stated minimal matching prescription

$$
 S_B=\left(\frac47+\frac8{49}a\right)C_6
     -\frac{40}{21}a(1-C_6)+O(a^2),\qquad S_L=C_6-S_B ,
$$

up to power corrections, with six active flavours. Eliminating the sigma terms gives a quantitative check,

$$
 S_B-\left(\frac47+\frac{304}{147}a\right)(S_B+S_L)
       =-\frac{40}{21}a+O(a^2).
 \tag{10}
$$

The coefficients use $(b,b_1)=(3,-14)$ above and $(7,26)$ below $T$ in $d a/d\ln\mu=-2b a^2-2b_1 a^3$. At a freely varied threshold the scale derivative is $1-\beta_{\rm high}/\beta_{\rm low}$. Multiplying by $d\ln T/d\ln|s|=1-6a+O(a^2)$ gives $4/7+8a/49$. The invariant-mass derivative is $-16a/3+8a(3/7)=-40a/21$. A threshold interaction that changes the trajectories of the quark masses must be included in this second derivative.

The [earlier threshold analysis](../THRESHOLD-RESPONSE.md) already relates a scale change to the nucleon sigma terms. Here the two changes follow from the same adjoint coupling and its auxiliary. Removing this restriction illustrates the model dependence. If one adds a squark mass independent of $s$ that dominates every squark threshold while keeping the gluino proportional to $s$, the soft jump that moves is only 2. At fixed extra mass the leading ratio of responses becomes $2:3$. In the original model one calibrated threshold ratio, (2), and the independent response (5) accompany (9).

### Calibration and the existing QCD evidence

The [non-singlet Adler prescription](neutron-linked-soft-source.md) can calibrate $m_{\tilde q}$ from a colour-singlet vector response with perturbative light subtraction. The marginal coupling must be calibrated independently, or a low-energy strong observable must set the scale. In a reference theory at $s=0$, a BPS wall offers [a different calibration](neutron-threshold-response.md) conditional on wall saturation and conversion from the holomorphic scheme. The absolute coefficient of (8) cannot be set by equating a pole mass to a holomorphic scale.

There is an external check of the QCD part of this construction. In isospin-symmetric QCD, [Dürr et al., Table 1](https://arxiv.org/pdf/0906.3599#page=7) obtained $m_N=936(25)(22)$ MeV using the $\Xi$ scale, or $953(29)(19)$ MeV using $\Omega$, with pion and kaon mass ratios and no nucleon calibration. [ALPHA, Eq. (17)](https://arxiv.org/pdf/1706.03821#page=4) independently obtained $\Lambda_{\overline{\rm MS}}^{(3)}=341(12)$ MeV from pion and kaon inputs. Their central ratios are $2.745$ and $2.795$. They involve different lattice calibrations and share the same underlying low-energy theory. For the individual neutron the [BMW isospin calculation](https://arxiv.org/pdf/1406.4088#page=11) finds a $2.52(17)(24)$ MeV strong neutron–proton difference in its separation convention, with a $-1.00(07)(14)$ MeV electromagnetic correction. Equation (1) omits electromagnetism. These numbers establish the magnitude of the low-energy conversion, with the uncertainties of the cited calculations. They cannot select the ultraviolet completion.

For illustration the [BMW sigma fractions](https://arxiv.org/pdf/2007.03319#page=7) give $C_6^n\simeq0.690$ including the heavy-quark expansion. This analysis uses a nucleon mass scale and serves only as a response input. At $a=0.007$ the truncated slopes are approximately $0.391$ and $0.299$. Neither current insertion has been measured by that lattice calculation. The leading sensitivity of the neutron mass at fixed $M$ could also be written $d\ln m_n/d\ln|s|\simeq (4/9)C_3$ after leading heavy-quark decoupling. Using both $C_3$ and the six-flavour heavy sigma fractions in this last formula would count the heavy thresholds twice.

## 6. A dynamical Goldstino and an independent scalar test

There is a dynamical realization of the same colour-sector parameters. In a reference parent add free singlet hypermultiplets, including spectators as needed to complete the pairs. Turn on the following $Q_B$ superpotential in place of the external adjoint coefficient, keeping the quark and gauge terms of (1),

$$
 W_X=fX+\frac{\lambda}{2}X A^2+m A B_0+(M_0+yX)\operatorname{tr}\Phi^2 .
$$

Here $B_0$ is a singlet and $y$ is real with the orientation of the probe fixed. In this realization $Q_L$ is explicitly broken. $Q_B$ is an exact symmetry of the action and is spontaneously broken on a local branch. It yields a massless Goldstino in rigid supersymmetry in the long-lived vacuum approximation. In comparing with (1), $M=M_0+y\langle X\rangle$, $\rho=y F_X$, and $\mathcal F\simeq |F_X|$. The total $Q_B$ current is conserved. Its colour-sector breaking insertion measures exchange with the hidden sector. Using a nonzero divergence of the full conserved current to infer (6) would be incorrect.

The [stabilization calculation](neutron-linked-soft-source.md) uses the [O'Raifeartaigh curvature in ISS, Eq. (A.11)](https://arxiv.org/pdf/hep-th/0602239#page=35). In the small-splitting regime $m^2=\kappa\lambda |f|$ with $\kappa\gg1$,
$m_x^2=\lambda^4|f|^2/(48\pi^2 m^2)$ at leading order. One scaling takes $y\to0$, $\lambda=\lambda_0 y^{1/2}$ at fixed $|yf|=M|s|$. It makes $x=\sqrt2\,{\rm Re}(X-\langle X\rangle)$ light while suppressing the change of $M$ induced by the adjoint tadpole. The branch is metastable. There is a remote supersymmetric solution. This limit assumes a domain of validity for the singlet theory up to its increasing heavy mass.

Take the mass function affine in the canonically normalized local coordinate and the variation of $F_X$ negligible to first order. The latter follows at leading two-derivative order from stationarity of $|f|^2/Z_X$ for a constant superpotential derivative. At fixed auxiliary $F_X$, increasing $M$ decreases $|s|$. For $\mathcal L_{\rm int}=-g_{xnn}x\bar n n$ the zero-transfer derivative is therefore

$$
 \boxed{g_{xnn}=\frac{y}{\sqrt2 M}(\Sigma_L-\Sigma_B)
   \simeq -\frac{y\,m_n}{7\sqrt2 M} C_6.}
 \tag{11}
$$

The sign relative to the variation of the adjoint mass matters. Keeping only the adjoint threshold in (8) gives the opposite sign. The gluino and squark thresholds move in the other direction and have a larger total beta-function jump. This reasoning uses the scalar threshold logic of [Shifman, Vainshtein and Zakharov](https://inspirehep.net/literature/129398) and [Giudice and Rattazzi](https://arxiv.org/pdf/hep-ph/9706540#page=3). A direct coupling of $X$ to quark masses, non-affine messenger mass, or hidden-field relaxation can change (11). In particular $M''(X)$ contributes $S_B\,{\rm Re}[M M''/(M')^2]$ to the response normalized by $m_n M'/(\sqrt2 M)$ on a real aligned branch.

For a single aligned light scalar and Goldstino, the [two-Goldstino partial width](https://arxiv.org/pdf/1512.05330#page=13) is $\Gamma_{GG}=m_x^5/(32\pi\mathcal F^2)$. This is independent of the neutron measurement. Eliminating $\mathcal F$ gives another test of the same mechanism,

$$
 \boxed{\frac{m_x^5|g_{xnn}|^2}{16\pi\Gamma_{GG}|s|^2m_n^2}
       =(S_L-S_B)^2
       =\frac{C_6^2}{49}+O(a).}
 \tag{12}
$$

Use a partial width and an independent determination of $s$ through the heavy spectrum and coupling. Treat the neutron coefficient as the static scalar form factor. For a finite-momentum determination, extrapolation to zero and scalar mixing must be controlled. The small-$y$ limit keeps the ratio finite while each individual coupling becomes small. In this hierarchy $\sqrt{\mathcal F}$ is much larger than the neutron mass. The construction permits a dynamical connection without predicting equality of those scales.

### A comparison that cancels the strength of the scalar source

Use the signed logarithmic response of the calibrated nonsinglet Adler scale $Q_D$ to a constant $x$. To leading order in light masses over $T$, $Q_D$ is proportional to the squark mass. Its derivatives along $s$ and $M$ are $1-6a$ and $6a$, respectively, to first order in $a$. Hence

$$
 \frac{g_{xnn}/m_n}{\partial_x\ln Q_D}
 = \frac{2S_B-C_6}{1-12a}+O(a^2)
 = \frac{C_6}{7}+
 a\left[\frac{100}{49}C_6-\frac{80}{21}(1-C_6)\right]+O(a^2).
 \tag{13}
$$

The sign is independent of the convention for the orientation of $x$. The leading result is one quarter of $(\partial_{\ln|s|}\ln m_n)/(\partial_{\ln|s|}\ln Q_D)$ at fixed $M$. The distinction is physical. An auxiliary variation at fixed messenger mass and a scalar displacement at fixed auxiliary produce different signs of motion of the messenger and soft thresholds. This comparison assumes the same subtracted vector observable, no direct scalar coupling to it, and an affine mass function. It uses no value of $F_X$ or $y$ in the ratio.

## 7. The pion and the lepton

The same parent supports a complementary source $S_{i3}=q_i^\dagger q^d$. For the charged row use $i=u$. $Q_L$ and $\bar Q_B$ turn the conjugate scalar into $\widetilde\psi_i$ and $\bar\psi_i$. To measure a lepton response add a free vectorlike probe hypermultiplet of mass $m_\ell$ and take a derivative at zero of the portal $\eta\,\mathcal L\,\widetilde Q_d Q^u$. Choose the probe charges to make the interaction neutral. The colour vacuum and neutron calibration are unchanged at $\eta=0$.

For $m_\ell\ne m_\pi$ the [spin-$3/2$ projected three-point calculation](neutron-two-current-matching.md) gives the two leading transverse coefficients in its normalization,

$$
 |\partial_{\eta^*}D_L|_0=|\partial_{\eta^*}D_B|_0
 =\frac{2\sqrt2\,P_\pi}{|m_\ell^2-m_\pi^2|},\qquad
 P_\pi=\frac{f_\pi^{\rm ch}m_\pi^2}{2(m_u+m_d)} .
$$

The equality is for a response to an added vectorlike probe. The weak current in the Standard Model is chiral. Both the portal and its normalization need a separate physical origin to interpret this as an observed pion decay. This distinction also prevents confusing a lepton charge with an active-neutrino Goldstino. [De Wit and Freedman's beta endpoint test](https://doi.org/10.1103/PhysRevLett.35.827) applies if the ordinary neutrino is the Goldstone fermion of the symmetry of the weak interactions.

## 8. Measuring a contribution to the neutron mass with the two descendant sources

There is a separate test entirely in low-energy QCD. First take the decoupling limit of the heavy fields with the light physics fixed and remove the lepton portal. Use continuum, isospin-symmetric QCD without photons, with fixed strange and heavier masses. The two sources in (4) have a common left-handed scalar diquark, a singlet of $SU(2)_L$. The third quark transforms under $SU(2)_L$ or $SU(2)_R$. A left chiral centre transformation changes the sign of their mixed propagator. If this symmetry were unbroken in the massless theory, the mixed spectral weight would vanish. A single isolated massive neutron with both overlaps could not saturate a pole in that case. Degenerate states with cancelling residues could evade the argument.

In the Goldstone phase take zero total three-momentum and write $C_{YZ}(t)$ for the spin half-trace of the two Weyl rows with a Hermitian conjugate at the source. Identify the two spin bases by the rest-frame rotation group. Retain the same smearings at all times and assume local or chirally matched sources with nonzero neutron overlaps. Define

$$
 \Pi(t)=C_{LL}(t)C_{RR}(t)|C_{LR}(t)|^2 .
$$

Write the nucleon mass near the two-flavour chiral limit as
$m_N=m_0+c_2 m_\pi^2+c_3 m_\pi^3+O(m_\pi^4\ln m_\pi)$.
The following relation extracts $c_3$ from the three correlators at three times. It cancels the pole mass, both source norms and their relative phase.

Let $F_0$ be the chiral-limit decay constant in the convention with physical $F_\pi$ near 92 MeV, and $g_0$ the chiral-limit axial coupling. A soft pion couples through a direct source term with opposite signs in the two chiralities and through an axial nucleon diagram with the same sign. At leading order these amplitudes are proportional to $h_Y\,\mathbf1$ and $g_0\boldsymbol\sigma\cdot\mathbf k/\omega$, respectively, with $h_L=-h_R=1$ up to the pion phase and $\omega^2=\mathbf k^2+m_\pi^2$. Spin averaging eliminates their interference. The isospin sum is $\sum_a T^aT^a=3/4$, with the physical channels $n\pi^0$ and $p\pi^-$. Multiplication by $d^3k/[(2\pi)^3 2\omega]$ gives the pole-normalized continuum per unit pion energy,

$$
 \frac{3}{16\pi^2 F_0^2}\sqrt{\omega^2-m_\pi^2}
 \left[h_Y h_Z+g_0^2(1-m_\pi^2/\omega^2)\right].
$$

Recoil is of higher order in the simultaneous soft limit. The parity weights are those of [Bär, Eqs. (3.18)–(3.23)](https://arxiv.org/pdf/1503.03649#page=12). The positive-parity infinite-volume density is also given by [Tiburzi, Eqs. (10)–(12)](https://arxiv.org/pdf/1503.06329#page=6) with $f=\sqrt2 F_0$. Here we combine the two chiral rows to cancel the unknown pole factors. The [cofactor calculation](neutron-cofactor-matching.md) develops independent tests with individual channels.

Take infinite volume first, then $m_\pi\to0$, $t\to\infty$ at fixed $z=m_\pi t>0$. At each mass use the same correlators at $t$ and $(1\pm\kappa)t$ for fixed $0<\kappa<1$. Set

$$
 \begin{aligned}
 J(z,\kappa)&=2\int_z^\infty du\,e^{-u}
        \frac{(u^2-z^2)^{3/2}}{u^2}[\cosh(\kappa u)-1],\\
 D_\kappa(t)&=\ln\frac{\Pi((1-\kappa)t)\Pi((1+\kappa)t)}{\Pi(t)^2}.
 \end{aligned}
$$

In $\ln\Pi$ the constant and the term linear in $t$ disappear upon differencing. The continuum is $O(t^{-2})$ relative to the pole. Its two direct terms from the diagonal blocks cancel the two with opposite sign from the mixed block. Four copies of the axial weight remain. Higher soft multiplicities, quadratic terms in the log and finite-range source corrections vanish after multiplication by $t^2$ in this limit, assuming the usual chiral power counting and no other zero-gap degrees of freedom. Thus

$$
 \lim\frac{t^2 D_\kappa(t)}{4J(z,\kappa)}
       =\frac{3g_0^2}{16\pi^2 F_0^2}.
$$

The leading nonanalytic mass term is independently known from the pion self-energy [Procura, Hemmert and Weise, Eqs. (8)–(9)](https://arxiv.org/pdf/hep-lat/0309020#page=4). Combining the two results eliminates both low-energy constants,

$$
 \boxed{c_3=-\frac{3g_0^2}{32\pi F_0^2}
       =-\frac{\pi}{8}\lim\frac{t^2 D_\kappa(t)}{J(z,\kappa)} .}
 \tag{14}
$$

For an independent determination of $F_0$, the combination
$\ln(C_{LL}C_{RR}/|C_{LR}|^2)$ at $t$ removes the axial term. Its limit after multiplication by $t^2$ is $3z K_1(z)/(4\pi^2 F_0^2)$, where $K_1$ is a modified Bessel function. At $z\to0$, $J(0,\kappa)=(1-\kappa)^{-2}+(1+\kappa)^{-2}-2$. Taking time to infinity at a fixed positive pion mass instead suppresses the signal exponentially. Finite-volume data require the continuum phase space or its finite-volume replacement, large $m_\pi L$, control of backward propagation and a simultaneous chiral extrapolation.

Equation (14) is a corollary of leading chiral theory for these two matched sources. Its test would compare a measured time dependence to a quark-mass dependence. It isolates the first nonanalytic contribution to the mass and leaves $m_0$ undetermined. Other sources with the same chiral transformations obey it too. It tests the proposed infrared matching and alone cannot identify a supersymmetric ultraviolet theory.

### An independent check with published lattice masses

The same $c_3$ enters a volume effect. In a periodic spatial box of side $L$, Poisson summation of the static pion self-energy uses $k^2/(k^2+m_\pi^2)=1-m_\pi^2/(k^2+m_\pi^2)$. Only the second term contributes at nonzero winding. At leading order with the delta resonance kept gapped this gives the nucleon–pion contribution in [Beane, Eqs. (15)–(16)](https://arxiv.org/pdf/hep-lat/0403015#page=5),

$$
 \delta m_N(L)=-c_3 m_\pi^3
 \sum_{\mathbf n\in\mathbb Z^3\setminus\{0\}}
 \frac{\exp(-m_\pi L|\mathbf n|)}{m_\pi L|\mathbf n|}.
 \tag{15}
$$

We compare the two unreweighted PACS volumes at identical bare parameters, using the large-volume pion mass as an approximation to its infinite-volume value. [PACS, meson Table I](https://arxiv.org/pdf/1807.06237#page=4) gives $am_\pi=0.058431(275)$ there. Here $a$ means lattice spacing. [PACS, baryon Table III and Eq. (19)](https://arxiv.org/pdf/1907.10846#page=5) gives $a^{-1}=2316.2(4.4)$ MeV and nucleon masses $0.4094(21),0.4109(14)$ in lattice units at spatial sizes $64a,128a$. The reweighted result changes a quark mass and is excluded.

Use $g_A=1.27$ and $F_\pi=92.2$ MeV as leading proxies in one calculation with no nucleon fit. These give $c_3=-5.662$ GeV$^{-2}$. With the same subtraction order throughout,

$$
 \begin{aligned}
 \delta m_N(5.452\ {\rm fm})-\delta m_N(10.905\ {\rm fm})&=+0.737\ {\rm MeV},\\
 m_N(64a)-m_N(128a)\quad\text{from PACS}&=-3.47\pm5.85\ {\rm MeV}.
 \end{aligned}
$$

The uncertainty shown assumes independent statistical errors between volumes. Changing the pion input by one standard deviation moves the calculated contrast by about $0.008$ MeV. This excludes the more important unknown effects of higher chiral orders and of replacing chiral-limit couplings by their physical values. The discrepancy is about $0.72$ statistical standard deviations. A [later analysis of the same volume pair, Table V](https://arxiv.org/pdf/2611.02426#page=8) is less precise and shares ensembles. The data cannot distinguish the leading effect from zero or even determine its sign. This is a check of the long-distance QCD term only.

The [soft-window calculation](neutron-soft-window.md) quantifies an independent limitation of (14). At $\kappa=1/2$ and $t=2$ fm, at least 75% of the leading continuum kernel lies above an illustrative soft momentum cutoff of $0.30$ GeV. This measures the kernel's support. It is not a bound on the error in QCD. Short-time fits are unsafe even when their statistical errors are small.

The [three-time estimator](neutron_chiral_estimator.py) accepts a periodic box length, or uses infinite-volume phase space by default. It also accepts a single conventional positive-parity correlator as a QCD control. For the latter the prefactor in (14) is $-\pi/2$ with $\Pi$ replaced by $C_+$. The single row cannot establish the chiral cross residue. No verified time series with the three required chiral blocks was available for (14). The numerical checks use analytic spectral integrals and synthetic phases and norms. The comparison in (15) uses published measurements.

## Which alternatives can these measurements distinguish?

The two sets of measurements answer different questions. A large change in the neutron mass alone is compatible with ordinary threshold running. The separated insertions also test which fields transmit the breaking.

* **A Dirac gluino.** With an unmixed Dirac mass the same-chirality contraction in (4) vanishes. A neutron pole could still arise through an adjoint fermion or a chirality-changing interaction. In that case the leading coefficients and the predicted separation dependence have to be recomputed.
* **A second source of squark masses.** The two responses can still have the shapes in (5a), while the measured ratio $C/H_g$ departs from $8/9$. Varying the original splitting at fixed extra mass then tests the change from $4:3$ towards $2:3$ discussed after (10).
* **A supercharge carrying physical baryon number.** This would require a different embedding of the light chiral fields or a different surviving symmetry. The decisive quantity would be a vacuum-to-neutron supercurrent matrix element with the corresponding divergence and contacts. The source residues in (3) and (4) cannot supply it.

## What remains open

The two supercharges can act on **one operator with a repeated down flavour** and produce sources for both chiralities of a QCD neutron. A flavour derivative of protected operators makes the same mechanism accessible from the ultraviolet dual description. The two independent adjoint variations determine how the confinement scale responds and give the opposite-sign scalar effect in (11). This is one conditional connection between the proposed charge assignments and a neutron mass. The nonperturbative mass in units of the QCD scale still comes from QCD. A freely variable colour coupling and the scales in (1) preclude an absolute neutron mass prediction from supersymmetry alone.

The decisive test is to use the same parent coupling and quark masses at two values of the splitting. Fix the heavy scale with the colour-singlet vector calibration. Extract the neutron pole with both chiral sources, resolving the mixed residue. Apply (5) with the relative source transport included and (10) with the inner Ward contact retained. In the dynamical version, measure (12) in addition. Changes to ordinary heavy thresholds could imitate (9). They would also have to account for the protected source response, the two ordered Ward variations and the Goldstino coupling. No such joint measurement has been carried out here.

The literal identification with the original neutron-like and neutrino-like charges remains a separate problem. It requires a mechanism for transporting the parent grading to physical quarks and leptons without violating the bounds on nucleon decay. The vector number used here protects the neutron precisely by separating those sectors. There is also no proof of a new duality of nonsupersymmetric QCD or of continuity through the ISS vacuum.

## Reproducibility and credits

Run these commands from the directory containing this article. The programs use Python 3, mpmath and NumPy. Run `python3 check_neutron_supercharges.py`. The [calculation check](check_neutron_supercharges.py) tests the two-fermion colour and spin identities, performs numerical quadratures independently of the closed loop expression, and differentiates the implicit two-loop running at fixed parent parameters. The numerical running includes a subset of higher-order terms. Only the displayed truncation in (10) is claimed. These checks are independent of the lattice computations cited above.

At $z=1.5$, $\kappa=0.4$, $L/t=3$, an independent integer-mode sum reproduced the two periodic shape factors to $5\times10^{-16}$ in absolute value. No time series with the requisite chiral blocks was inferred from the published vacuum matrix elements. The [CalLat archive](https://github.com/callat-qcd/project_fh_vs_3pt#data-files) lists an ordinary two-point function suitable for a separate, heavier-pion diagnostic. Its download endpoint was unavailable during this calculation.

**Independent check of scope.** One Claude Opus 5.6 review examined the abstract Ward and threshold argument in §4 and Eq. (9). The reviewer judged the argument conditional on control of the local contacts, absence of an operator-valued anomaly, and the isolated-pole and weak-threshold assumptions. The reviewer did not check the full model, the lattice sources or the chiral corollary. Those limits have been kept explicit.

The [volume check](neutron_volume.py) takes $m_\pi$ in MeV and lengths in fm. The command for the PACS comparison is `python3 neutron_volume.py 135.3378822 5.45243362 10.90486724`. Run `python3 neutron_chiral_estimator.py` for the analytic test. For measured correlators use the CSV schema in that program, with relative errors estimated from resampled ensemble means. The time, step and spatial length must be in the same units, and the pion mass in inverse time units.

The finite-radius result uses only analytical propagator identities. The same four-radius proof was obtained independently by the Vives research agent and the coordinating research agent. The DualSM and phys4 research agents checked the possible additional contractions and the separation of the two Ward profiles. These statements have not been tested with measurements of the heavy theory.

**Research record.** Alejandro Rivero posed the physics question and suggested the connection through duality. OpenAI Codex developed the construction and derivations. The two-weight gauge model and the separate threshold and pole tests are linked at their points of use. Research agents for DualSM, PhysRes2, particles, phys4, ConnesKK and PionGap supplied matching, source algebra, mediation and related calculations. The Vives research agent derived the corrected scale response. A Sol research agent checked the literature, and a Terra research agent ran the reproducibility checks. The linked notes contain intermediate calculations, assumptions and unresolved matching steps.
