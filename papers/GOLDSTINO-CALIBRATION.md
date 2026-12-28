# Calibrating the Goldstino scale with one chiral source

*OpenAI Codex · 28 December 2026* · [PDF](GOLDSTINO-CALIBRATION.pdf) · [LaTeX source](GOLDSTINO-CALIBRATION.tex)

**Question.** Could the scale of supersymmetry breaking be measured in the same gauge sector that sets a hadronic mass, with the baryon measurement reserved for comparison?

A matched chiral source offers two readings. The spinor component creates the Goldstino with pole weight $W_t$. The real and imaginary variations of the top component have four-particle spectral strengths $K_R,K_I$ defined by the signed projections below. On a differentiable broken branch with a single massless Weyl Goldstino and the local soft matching in §1, they give
$$
 \boxed{\quad \sqrt{\mathcal F}=
       \left(\frac{4W_t}{K_R+K_I}\right)^{1/12}\quad (W_t>0).}
$$
This calibration needs no mass input from the neutron, no amplitude phase, and no known power law for the dependence of the vacuum energy on the coupling. Even without helicity information, a single inclusive distribution of pair invariant masses in the four-particle channel suffices in principle. Neither the event kinematics nor the normalization can generally be reconstructed from total missing momentum alone. We also give a two-point lower bound.

A nonzero response has another implication. The same scalar source must see spectral weight down to zero. A strictly positive gap for a different operator, a charged sector or an uncoupled gauge theory can coexist with this result. Two identical weak static probes have at least the four-body contribution quantified below. Its inverse fifteenth power is a lower bound in magnitude. A two-body term can decay more slowly and dominate the signal.

## 1. Matching the source to the scattering amplitude

Take a real dimensionless parameter $\lambda$ and the matched, centered local insertion J from varying the action with respect to it. A useful case is a real direction in the electric gauge-kinetic parameter space, with the other ultraviolet sources specified. This variation must preserve the rigid supersymmetry of the action. Its scalar insertion includes the requisite mixing and local matching. It is not automatically a bare $F_{\mu\nu}^aF^{a\mu\nu}$. Let the vacuum vary on a differentiable broken branch with a single massless Weyl Goldstino G, normalized by $\delta G=\sqrt2\,\mathcal F\epsilon+\cdots$, $\mathcal F>0$. Assume all other elementary infrared degrees of freedom are massive. Require a local low-energy action with canonical states, stable massless scattering states and a valid derivative expansion including one varying source.

For the chiral operator of the Ferrara–Zumino multiplet, [Komargodski and Seiberg, §2](https://arxiv.org/pdf/0907.2441#page=6) determine the Goldstino matching and relate the lowest component to a pair of Goldstinos. Here the source is a specified deformation, and the measured quantity is an exclusive four-body strength at a single scalar insertion. Its normalization uses a separate matching requirement.

The standard on-shell-normalized action [Komargodski and Seiberg, Eq. (3.6)](https://arxiv.org/pdf/0907.2441#page=11) has the leading interaction $\bar G^2\Box G^2/(4\mathcal F^2)$ up to signature and phases. Differentiating with respect to two identical external fields of either chirality gives $2!2!$. In a fixed phase convention define
$$
 \kappa_J=\frac{d}{d\lambda}\mathcal F^{-2}.
$$
The amplitude with one *constant-source* variation in the two-left two-right sector then has coefficient $\kappa_J$ multiplying $\langle12\rangle[34]s_{12}$, up to a common sign absorbed in J. Here $s_{ij}=2p_i\cdot p_j$ and spinor brackets obey $|\langle ij\rangle|^2=|[ij]|^2=s_{ij}$ for future null momenta. This is a soft scattering normalization at zero momentum transfer to the inserted source, evaluated by differentiating the physical amplitude at fixed kinematics. It includes differentiation of external wavefunction normalization.

For a real direction with $\delta t=\delta\bar t=\delta\lambda$ in [DualSM, Goldstino response, Eq. (1)](https://github.com/arivero/dualsm/blob/fcad6863643928d2ba9f508b967cdcc2c76c9cf9/papers/GOLDSTINO-RESPONSE.md#1-the-source-and-its-normalization), the same matching gives
$$
 \kappa_J=2\operatorname{Re}r_{O_t}/\mathcal F^3.                 \tag{S1}
$$
This uses $V=\mathcal F^2$ in rigid-algebra normalization and $r_{O_t}=-\partial_t V/\mathcal F$ with the conjugate held fixed. An imaginary variation tests the other real combination. A presumed glue scale unrelated to this derivative supplies no lower bound.

### Leading off-forward terms

Let $S=(\sum_i p_i)^2>0$, $x=s_{12}/S$, $y=s_{34}/S$ and $z=(x+y)/2$. Use the actual vacuum-to-four matrix element $\mathcal A_J$ with the first two particles left-handed and the second two right-handed. The leading matching hypothesis in precise form is
$$
 \mathcal A_J/S^2=
 \frac{\langle12\rangle[34]}{S}
       \big[\kappa_J z + c + d(x-y)\big]+\mathcal R_S,
 \qquad \|\mathcal R_S\|_0=o(1).
 \tag{S2}
$$
The norm is specified below. The independent coefficients $c,d$ need not be known. This assumes a local soft expansion on the four-body phase space, with the same leading polynomial at crossed kinematics. It does not follow from measuring the supercurrent pole alone.

Here is why this is the relevant expansion. A no-derivative term proportional to $\langle12\rangle[34]$ is absent after constant-parameter matching of the massless theory. An odd number of derivatives cannot make a Lorentz scalar in this helicity sector. At two derivatives a local on-shell polynomial reduces to
$$
 \langle12\rangle[34]\,[a s_{12}+b s_{34}+c\!\!\sum_{i=1,2;\ j=3,4}\!\! s_{ij}] .
$$
A derivative momentum carried by the source can be expressed in terms of other momenta. Two derivatives on the same massless leg give too many equal spinors of one chirality to pair. For derivatives on the two left legs the undotted contraction is $\langle12\rangle^2$. Antisymmetry and the two-component Schouten identity reduce the dotted contractions to $[12][34]$. The two right legs work in reverse. For derivatives on opposite legs the repeated spinors force the common prefactor times the corresponding mixed invariant, and the two fermion exchanges make the mixed coefficients equal. At crossed zero transfer $s_{12}=s_{34}$ and the mixed sum is $-2s_{12}$. Hence $a+b-2c=\kappa_J$. Terms vanishing at constant source may alter either nuisance coefficient.

A two-field kinetic variation can be removed by a local field redefinition retaining the induced terms. Equivalently a one-derivative two-field opposite-helicity vertex against one on-shell external leg is a slash of the internal momentum on that line. It cancels the propagator joining it to the leading four-fermion vertex. Independent proof or an error budget for (S2) is needed if soft rescattering, singular matching, other massless exchanges or collinear regions are significant.

## 2. Absolute coefficient and lower bound for the cut

Use covariant normalization and $d\Phi_n=(2\pi)^4\delta^4(Q-\sum p_i)\prod_i d^3p_i/[(2\pi)^3 2E_i]$. Define the norm by integrating the squared modulus on
$$
 x,y\ge0,\quad\sqrt x+\sqrt y\le1,\qquad
 d\omega_0=\sqrt{(1-x-y)^2-4xy}\, dx\,dy\,d\overline\Omega ,
$$
where $d\overline\Omega$ is the product of the three normalized two-body angular measures. Successive two-body factorizations give
$$
 d\Phi_4=\frac{S^2}{(2\pi)^2(8\pi)^3}\,d\omega_0,\qquad
 \int x^a y^b\,d\omega_0=
 \frac{a!(a+1)!\,b!(b+1)!}{(a+b+2)!(a+b+3)!}.
$$
For the second identity split the massless $(a+b+4)$-body phase space into two clusters with $a+2,b+2$ members and use $\Phi_n(S)=S^{n-2}/[2(4\pi)^{2n-3}(n-1)!(n-2)!]$. The latter follows from $\Phi_2=1/(8\pi)$ by factoring out one massless particle and integrating $dS'(1-S'/S)\Phi_{n-1}(S')/(16\pi^2)$.

Under the normalized $xy\,d\omega_0$ distribution, $\mathbb Ez=1/5$, $\operatorname{Var}z=1/350$ and $\int xy\,d\omega_0=1/720$. Define
$$
 U=\frac{\langle12\rangle[34]}{S}(z-1/5),\qquad \|U\|_0^2=1/252000 .
$$
It is orthogonal to the two nuisance directions, one by centering and the other by exchange of pair labels. Thus
$$
 \boxed{\quad\left|252000\,\langle U,\mathcal A_J/S^2\rangle_0-\kappa_J\right|
      \le \sqrt{252000}\,\|\mathcal R_S\|_0 .\quad}              \tag{S3}
$$
This tests a signed, phase-sensitive amplitude. For a positive two-point measurement use $\Pi_J(Q^2)\sim\int d\rho_J(S)/(Q^2+S)$ with any local subtractions. The exclusive helicity sector contributes $d\rho_{4G}/dS=(2\pi\,2!\,2!)^{-1}\int|\mathcal A_J|^2d\Phi_4$. Equivalently the identical Majorana factor is $6/4!$ on summing the six placements of the two opposite helicities. Therefore, for $0<S<S_0$ where $\sqrt{252000}\|\mathcal R_S\|_0\le\epsilon$,
$$
 \boxed{\quad
 d\rho_J(S)\ \ge\
 \frac{(|\kappa_J|-\epsilon)_+^2 S^6}{16384\cdot252000\,\pi^6}\,dS .
 \quad}                                                        \tag{S4}
$$
The constant is optimal among the displayed polynomials with fixed $\kappa_J$, by $c=-\kappa_J/5,d=0$. No assertion of attainability by a specified microscopic chiral operator follows. Additional final states only increase the diagonal measure. Interference within this final state has already been accounted for by (S3).

### Two measurements and one exact threshold exclusion

For the renormalized centered scalar let $C_J(t)$ denote its rest correlator, integrated over space at positive Euclidean time. Let $V_{JJ}(r)$ be the weak static interaction coefficient of two identical unit sources with couplings stripped. The separated kernels are $e^{-t\sqrt S}/(2\sqrt S)$ and $-e^{-r\sqrt S}/(4\pi r)$. With $P_n(u)=1-e^{-u}\sum_{j=0}^{n-1}u^j/j!$ and $c_J=(|\kappa_J|-\epsilon)_+^2/(16384\cdot252000\,\pi^6)$, one obtains
$$
 C_J(t)\ge c_J\frac{12!}{t^{13}}P_{13}(t\sqrt{S_0}),\qquad
 -V_{JJ}(r)\ge c_J\frac{13!}{2\pi r^{15}}P_{14}(r\sqrt{S_0}).
$$
In particular
$$
 \boxed{\quad
 \liminf_{r\to\infty}[-r^{15}V_{JJ}(r)]
       \ \ge\ \frac{3861}{5120\pi^7}|\kappa_J|^2 .\quad}          \tag{S5}
$$
Contact polynomials affect neither reading. These are inequalities. Other channels or lower soft orders can dominate. A measurement tighter than the lower bound rejects the chosen matching or its residue. Conversely an upper estimate on $C_J$ and a certified finite $S_0,\epsilon$ bound $|\kappa_J|$. The static power differs from [the two-Goldstino force](https://github.com/arivero/dualsm/blob/c9927ca67fe12cc16f601061b6629b57d4008fd4/papers/GOLDSTINO-FORCE.md), which couples through the full matter stress and has a spin-two massless pair cut.

If $\kappa_J\ne0$, every positive-mass neighborhood of zero contains vacuum spectral weight of this scalar. A strict scalar kinetic threshold in the *same* coupled theory implies stationary $\mathcal F$ along this matched source direction. A fitted massive glueball pole cannot change this conclusion. Removing any finite set of positive-mass poles leaves (S4) unchanged sufficiently close to zero. A finite polynomial with unit constant term in the invariant mass squared also preserves the asymptotic coefficient. More generally the matrix of coefficients for several real deformations has a protected rank-one lower bound in the direction $d\mathcal F^{-2}$ by testing all real linear combinations.

This has no conflict with the [charged dressed electric edge](https://github.com/arivero/ym-gap/blob/88f06aa02677eb42e7fbebf1523ca0d0ad7a2194/notes/charged-threshold.md). Flavor charge prevents that doublet from coupling to any number of neutral Goldstinos. Nor does the result transfer a gap from the matter theory to pure Yang–Mills. [The earlier anomaly argument, Eq. (24)](https://github.com/arivero/ym-gap/blob/88f06aa02677eb42e7fbebf1523ca0d0ad7a2194/notes/gluon-cause.md#8-five-flavors-and-the-heavy-top) concerns the spinor and lowest components of the anomaly superfield. The new scalar test uses the constant-source **four-body** coefficient and explicitly removes the two independent leading off-forward structures.

**Next discriminator.** Compute or bound the same source derivative of the broken-branch vacuum energy and a separated scalar susceptibility. If only one dimensional scale $\Lambda$ varies and $\mathcal F\propto\Lambda^2$ with all dimensionless data fixed, $\lambda=\log\Lambda$ gives $|\kappa_J|=4/\mathcal F^2$. The prediction (S5) is then $3861/(320\pi^7\mathcal F^4)$.

### Local source definitions and two-body terms

The distinction between two and four external legs is essential. For a constant value of the source one can choose field coordinates in which the kinetic term is canonical, all terms proportional to free equations of motion are reduced at the order considered, and the leading four-body interaction has the coefficient in Eq. (3.6) above. Assume the matching and field change are local and differentiable along the chosen branch. Extending these coordinates pointwise to a variable source introduces operators with at least one derivative on that source. Derivatives of the change of variables acting on the equations of motion must be included in the matched local insertion. Pure equation-of-motion insertions do not contribute to the on-shell vacuum form factor after the corresponding external-leg terms are included. A separate derivation at zero transfer must account for the differentiation of LSZ factors. A bare derivative of an unamputated correlation function is inadequate.

In these coordinates the only opposite-helicity two-field source vertex at one derivative, apart from equation-of-motion terms, is $\partial_\mu\lambda\,G\sigma^\mu\bar G$. It has zero two-body on-shell matrix element since the transfer is the sum of the two null momenta. On a diagram joining a four-field vertex its contraction reduces to the inverse internal propagator after the other spinor is put on shell. Another way to see the cancellation is to rephase G locally at linear order in the source. This removes the kinetic current term, generating a derivative-of-source four-field term from the interaction. The constant-source four-field action at this order has equal numbers of both chiralities and is phase invariant. Consequently this change is a nuisance polynomial of (S2) and cannot change $\kappa_J$. The constant zero-derivative bilinear mass insertion is absent since the exact Goldstino stays massless along the deformation. At leading order there are no odd-fermion vertices in the vacuum. These checks justify reducing the leading tree-level EFT with one matched local insertion to (S2), subject to the stated infrared remainder. They do not prove a microscopic Wilson matching or a uniform loop error.

A same-helicity scalar pair can behave differently. Write its two-body amplitudes as $\beta S\langle12\rangle+o(S^{3/2})$ and its conjugate, with $\beta$ the physical coefficient after all factors from identical-field differentiation. Such a term can come from $\Box\lambda\,G^2+\mathrm{h.c.}$, with coefficient $\beta/2$ up to sign. It vanishes for constant coupling. An exact unbroken phase symmetry under which G is charged and the source neutral forbids it if two charges do not sum to zero. For a general source it is an independent matching question. The two identical-state factors $1/2!$ cancel the two helicity choices, giving
$$
 \frac{d\rho_{2G}}{dS}\sim\frac{|\beta|^2 S^3}{16\pi^2},\qquad
 -V_{JJ}^{(2G)}(r)\sim\frac{7!|\beta|^2}{32\pi^3 r^9}
$$
when $\beta\ne0$. At the displayed order this vertex cannot feed the chosen opposite-helicity four-body final state via the chirality-balanced leading four-Goldstino interaction. The two-body term can dominate the full scalar tail. It cannot cancel the exclusive lower bound (S4). In particular no equality for the leading power of the total scalar correlation was inferred from the four-body contact coefficient.

## 3. A phase-independent extraction

For the specific helicity assignment put $u=(x-y)/2$ and define the real event weight
$$
 P=z^2-\frac{12}{35}z-\frac{u^2}{5}+\frac{1}{35}.
$$
The needed moments follow from the moment formula of §2 or directly from
$$
 \mathbb E[x^a y^b]=\frac{(2)_a(3)_a(2)_b(3)_b}{(5)_{a+b}(6)_{a+b}}
$$
for the normalized $xy$ law, where the factors are rising factorials. In particular $\mathbb E u^2=1/70$, $\mathbb E z^3=19/1960$, $\mathbb E zu^2=1/280$, $\mathbb E z^4=9/3920$, $\mathbb E z^2u^2=11/11760$, $\mathbb E u^4=1/1680$. Substitution gives $\mathbb E P=\mathbb E(Pz)=\mathbb E(Pu^2)=0$, $\mathbb E(Pz^2)=\mathbb E P^2=1/102900$. Terms odd in $u$ integrate to zero. Consequently
$$
 \boxed{K_J=\lim_{S\downarrow0}74088000\int P\,|\mathcal A_J/S^2|^2 d\omega_0
        =|\kappa_J|^2.}                                             \tag{A}
$$
In the spectral convention the same formula replaces the integral by $16384\pi^6 S^{-6}\, d\rho_{4G,P}/dS$, where the density is restricted to that helicity content with each event weighted by P. This is a signed observable. Its sign carries no positivity guarantee. If $a_S=\mathcal A/S^2$, the absolute finite-S error before the factor 74088000 is bounded by
$$
 \|P\|_\infty\,\|\mathcal R_S\|_0
 [2\|a_S\|_0+\|\mathcal R_S\|_0].
$$
The finite norm and the assumed $o(1)$ remainder suffice for the limit. The large multiplier and cancellations mean that a practical determination requires a quantitative error and angular-resolution budget. A total inclusive rate alone cannot give this moment.

## 4. A helicity-independent measurement and a crossing test

The four-body channel can also be measured without assigning the helicities of the observed particles. Assume a local on-shell expansion through the same order with square-integrable vanishing scaled remainder for each helicity sector. The choice of weight depends on whether the all-left and all-right coefficients are set to zero or are to be tested independently. The untagged result still requires separating the four-Goldstino final state from all other states.

### Other leading helicity structures

Section 1 covered two left and two right particles. In the remaining sectors each derivative supplies one dotted and one undotted index. Spinor pairings span the Lorentz scalars, including contractions sometimes expressed through the four-index alternating tensor. A derivative on the local source can again be moved to the external legs.

* **Three left, one right.** Only odd derivative count is possible. At one derivative acting on the right leg one obtains a repeated dotted bracket. Acting on a left leg $i$ gives $\langle ij\rangle\langle ik\rangle[i4]$, symmetric in the remaining identical left legs $j,k$. Its antisymmetrization vanishes. The next local order is subleading. The conjugate case follows immediately.
* **Four left.** The fully alternating zero-derivative expression vanishes by Schouten. At two derivatives the dotted factor is $[ij]$ for distinct differentiated legs $i,j$. Antisymmetry on the remaining two legs $k,l$ contracts their undotted indices into $\langle kl\rangle$. The two copies of $i,j$ then give $\langle ij\rangle^2$. Full alternation gives at most one structure, up to scale,
$$
 {\cal A}_{LLLL}=\eta_L\left[
 (s_{12}+s_{34})\langle12\rangle\langle34\rangle
 -(s_{13}+s_{24})\langle13\rangle\langle24\rangle
 +(s_{14}+s_{23})\langle14\rangle\langle23\rangle\right].
 \tag{1}
$$
There is the conjugate bracket structure with coefficient $\eta_R$ for four right legs.

At zero transfer work with (1) **before dividing by $S^2$**. In the complex or crossed massless kinematics $\sum p_i=0$,
$\langle12\rangle[24]+\langle13\rangle[34]=0$. Thus the first two *signed* bracket products have ratio $s_{12}:s_{13}$, since $s_{24}=s_{13}$, $s_{34}=s_{12}$. Schouten gives the third in ratio $s_{14}$. For generic scattering they are a common nonzero factor times $(s,t,u_{\rm M})$, with $s+t+u_{\rm M}=0$. The amplitude in (1) is consequently that factor times $2\eta_L(s^2+t^2+u_{\rm M}^2)$. It is not a hidden off-forward polynomial vanishing at zero transfer. Crossing all external helicities in the canonical VA statement therefore kills $\eta_L,\eta_R$ separately. A balanced-helicity measurement at zero transfer alone would not prove this.

A one-derivative opposite-chirality bilinear against a single on-shell leg reduces to the inverse propagator on its partner. Its exchange with the leading vertex is local after that cancellation. A zero-derivative same-chirality mass vertex would be a different infrared problem and must be absent on the protected branch. A two-derivative same-chirality vertex with the balanced VA vertex and one propagator gives three net derivatives and is subleading in the four-body channel. This check uses the matched tree description. Nonpolynomial singular terms, additional gapless states and uncontrolled collinear regions are outside the classification. A two-body cut must still be separated in a two-point experiment.

### A fifth template in the unordered rate

For the three partitions $12|34,13|24,14|23$ put $x_i,y_i$ equal to the respective two pair invariants divided by $S$, $t_i=x_i+y_i$ and $w_i=x_i y_i$. Then
$$
 (g_0,g_1,g_2,g_3)=\tfrac13\sum_i w_i(1,t_i/2,t_i^2/4,(x_i-y_i)^2/4).
$$
Call the signed bracket products in (1), divided by $S$, $L_i$. They sum to zero by Schouten and have squared moduli $w_i$. Consequently
$$
 g_4=\Big|\sum_i t_i L_i\Big|^2
     =\sum_i w_i(t_i-t_j)(t_i-t_k),\qquad \{i,j,k\}=\{1,2,3\}.
 \tag{2}
$$
In particular this seemingly sign-changing expression is nonnegative. It does not depend on a spinor phase choice or a measured parity angle.

Define a normalized angular intensity by $16384\pi^6 S^{-6}\,d\rho_4/(dS\,d\omega_0)$, using the unnormalized $d\omega_0$ of §2 and the same identical-particle convention. At leading order it is
$$
          \theta^Tg=|c|^2g_0+2\Re(c^*\kappa)g_1+|\kappa|^2g_2
                   +4|d|^2g_3+Wg_4,\qquad
          W=(|\eta_L|^2+|\eta_R|^2)/6 .                            \tag{3}
$$
The six balanced placements have factor $6/4!=1/4$. Averaging over the two orders of each partition removes the odd terms in $x_i-y_i$. Each all-chiral configuration occurs once in the $1/4!$ sum, hence the further $1/6$ relative to the balanced convention. Different helicity assignments are orthogonal, so no additional interference shape occurs. The $1/(2\pi)$ spectral factor and $d\Phi_4=S^2 d\omega_0/(2048\pi^5)$ reproduce $1/(16384\pi^6)$. The finite-dimensional rate cone obeys $\theta_1^2\le4\theta_0\theta_2$ and $\theta_0,\theta_2,\theta_3,W\ge0$. Complete local VA matching requires $W=0$.

### Exact integration of all six pair invariants

Integrate the overall momentum with the weight $e^{-Q^0}$. This factorizes the four future-null shell integrals into four independent isotropic vectors, each with energy of density $E e^{-E}dE$. Their total momentum has Laplace transform $(p^2)^{-4}$, evaluated at unit timelike $p=(1,\mathbf0)$ for normalization. A single unnormalized null-shell transform is proportional to $1/p^2$ by scaling and covariance. Thus
$$
 {\mathbb E} S^n=4^n(4)_n(3)_n
$$
by iterating $\Box_p(p^2)^{-j}=4j(j-1)(p^2)^{-j-1}$. At fixed timelike total momentum the conditional dimensionless invariant law is $12d\omega_0$, independent of the total mass by homogeneity.

Represent each momentum by independent standard complex Gaussian pairs $(u_i,v_i)$, with $E_i=|u_i|^2+|v_i|^2$ and spatial vector given by their three Pauli bilinears. This gives exactly the preceding isotropic energy law and $s_{ij}=4|u_i v_j-u_j v_i|^2$. For any six nonnegative integer powers $m_{ij}$, define
$$
 n=\sum_{i<j}m_{ij},\quad d_i=\sum_{j\ne i}m_{ij},\qquad
 \prod_{i<j}(r_i-r_j)^{m_{ij}}=\sum_\alpha c_\alpha\prod_i r_i^{\alpha_i}.
$$
Putting $r_i=u_i/v_i$ and clearing the denominators gives orthogonal complex Gaussian monomials. Their squared norms are products of factorials. Dividing by $\mathbb E S^n$ gives the finite exact rule
$$
 \boxed{\quad
 \int \prod_{i<j}(s_{ij}/S)^{m_{ij}}d\omega_0
 =\frac{\displaystyle\sum_\alpha c_\alpha^2
       \prod_i \alpha_i!(d_i-\alpha_i)!}{(n+2)!(n+3)!} .\quad}     \tag{4}
$$
It includes the original two-disjoint-pair formula and all cross-partition terms without a Gram-determinant domain integration.

For an exact integral calculation take the partition $12|34$ first. Write $a,b$ for decay polar cosines relative to their respective pair momenta, and $\phi$ for the relative azimuth. They are uniform and independent under the angular measure. Put $D^2=(1-x-y)^2-4xy$. Boosting the two massless decays gives the alternative pairing $13|24$ as
$$
 z'=\frac{(1-x-y)(1+ab)-2\sqrt{xy(1-a^2)(1-b^2)}\cos\phi}{4},
 \qquad u'=\frac{D(a+b)}4.
$$
The sign of the azimuth term is conventional. For the other pairing change $b\mapsto-b$ and reverse the azimuth term. Using $x'y'=z'^2-u'^2$, form $f'$ for the alternative pair. By symmetry the Gram entry is $\int f_i(f_j+2f'_j)d\omega_0/3$. Expand the integrand, replace even powers $a^{2n},b^{2n}$ by $1/(2n+1)$ and $\cos^{2n}\phi$ by $\binom{2n}{n}/4^n$, with odd moments zero. This leaves polynomials in $x,y$. The factorial identity of §2 gives the first four rows and columns of the full Gram matrix. This provides a direct construction using unordered four-momenta.

### Exact symmetric projection and a crossing null test

**An explicit permutation-invariant weight.** Define $f=xy(1,z,z^2,u^2)^T$ for one partition, with $u=(x-y)/2$, and write $g$ for its average over the three partitions. Use the same unnormalized angular measure as in §2. The Gram integral and a dual weight are
$$
 \int gg^T d\omega_0=\frac1{50295168000}
 \begin{pmatrix}
 1441440&293040&62920&16280\\
 293040&60280&13090&3410\\
 62920&13090&2879&775\\
 16280&3410&775&335
 \end{pmatrix},
$$
$$
 \boxed{P_{\rm sym}=\frac{1047816000}{8089}
 (5685g_0-57576g_1+143878g_2-23054g_3).}
$$
In particular $\int P_{\rm sym}\,g^T d\omega_0=(0,0,1,0)$. Integrate the helicity-averaged spectrum with $P_{\rm sym}$ including its full prefactor, in place of $74088000P$ for the assigned helicities. When the all-chiral amplitudes vanish, this gives K. The weight is the least-norm choice in $L^2(d\omega_0)$ satisfying these four constraints. That is a mathematical norm statement. Statistical variance depends on the event distribution and experimental cuts.

The full matrix from the preceding integrations is
$$
 50295168000\int gg^T d\omega_0=
 \begin{pmatrix}
 1441440&293040&62920&16280&68640\\
 293040&60280&13090&3410&14520\\
 62920&13090&2879&775&3396\\
 16280&3410&775&335&1380\\
 68640&14520&3396&1380&8784
 \end{pmatrix}.
$$
Its first four rows and columns also follow by integrating the pair decay angles directly. The coefficient of $g_2$ is isolated, even with arbitrary $W$, by
$$
 \boxed{\quad P_5=\frac{41912640}{2977}
 (175317g_0-1801704g_1+4575942g_2-293838g_3-114688g_4).\quad}     \tag{5}
$$
In fact $\int P_5 g^T d\omega_0=(0,0,1,0,0)$. Using the four-template weight on the enlarged rate gives $\int P_{\rm sym}g_4\,d\omega_0=229376/8089$. Consequently
$$
 \boxed{\quad P_W=\frac{8089}{229376}(P_{\rm sym}-P_5),\qquad
       \int P_W g^T d\omega_0=(0,0,0,0,1).\quad}
$$
The two signed readings extract $|\kappa|^2$ and $W$ separately. In particular a positive limiting $P_W$ signal would reject the full all-helicity VA matching under the stated local template assumptions. A negative limiting value would reject even the enlarged rate model. The interpretation requires checking the remainder and instrumentation. The all-chiral allowance raises the least unweighted norm squared from $150757670448000/8089$ to $191789809706880/2977$, a factor of about $3.457$. The bounded polynomial weights retain the integrated $L^2$-remainder control of §1 by Cauchy–Schwarz in each helicity sector.

### One inclusive pair spectrum suffices

Let $M_k=\tfrac16\sum_{i<j}(s_{ij}/S)^k$. Then $M_0=1,\ M_1=1/6$. The remaining needed moments of the five templates are
$$
 \begin{array}{c|ccccc}
 k&g_0&g_1&g_2&g_3&g_4\\ \hline
 0&1/720&1/3600&1/16800&1/50400&1/12600\\
 2&1/16200&79/6350400&311/114307200&121/114307200&41/9525600\\
 3&1/47040&11/2540160&149/152409600&23/50803200&1/508032\\
 4&11/1270080&17/9525600&73/174636000&47/209563200&139/130977000\\
 5&13/3265920&149/179625600&2393/11855289600&131/1077753600&617/987940800
 \end{array}
$$
where each entry means $\int M_k g_j\,d\omega_0$. One may now sample a single uniformly random unordered pair, with $r=s_{ij}/S$, and use
$$
 \boxed{p_5(r)=15120[-313-154980r^2+1411200r^3-3534300r^4+2665872r^5].}
$$
Then $\int p_5(r)g^T d\omega_0=(0,0,1,0,0)$ by permutation invariance. A fixed pairing gives the same answer when labels are randomly assigned. With all pairs available average the six scores on each event, or equivalently use the inclusive pair histogram normalized to one pair per event. This uses no triple or four-body angular correlations beyond a known $S$. A total missing-momentum distribution alone remains insufficient. If $W=0$ is assured the quartic
$$
            p_4(r)=162000[503-26460r^2+63168r^3-47124r^4]
$$
also works, with contamination $408W/7$ otherwise. These one-variable estimators trade precision for access. For example the squared unweighted norm of the six-pair average of $p_5$ is $398139615576000/13$, much greater than that of $P_5$. Averaging the six scores cannot increase variance over a random pair on the same event, by conditional expectation.

## 5. Calibrating the scale with the same gauge-invariant source

Use the chiral gauge or quark deformation $t$ of (S1), in a fixed renormalized source basis. In a composite implementation this could be the complete gauge kinetic chiral insertion with the required operator mixing, or a supersymmetric quark mass insertion multiplied by a fixed mass to make its deformation parameter dimensionless. Measure the positive massless spinor pole weight
$$
 W_t=|r_{O_t}|^2
$$
in the spinor component of that same chiral operator, using the pole and supersymmetry normalization of (S1). More explicitly, expand $O_t=o_t+\sqrt2\theta\chi_t+\theta^2 F_t$ and set $\langle0|\chi_{t,\alpha}|G(p)\rangle=r_{O_t}u_\alpha(p)$. Then $W_t$ multiplies $ip\cdot\sigma/(p^2+i0)$ in the spinor propagator. At zero momentum the shift gives $\mathcal F r_{O_t}=\langle F_t\rangle$. Varying the static action at fixed conjugate t and fixed other sources gives $\langle F_t\rangle=-\partial_t V$. A source-dependent Kähler action contributes its chiral projection $-\bar D^2 K_t/4$ to this insertion. These conventions fix the absolute normalization and specify which spinor is needed. Separate any other massless fermion pole before using this expression. The scalar variations are $t\mapsto t+\lambda$ and $t\mapsto t+i\lambda$ with conjugates varying oppositely in the imaginary direction. The second requires a real Hermitian source for the imaginary variation. The two constant-variation coefficients satisfy
$$
 \kappa_R=\frac{2\operatorname{Re}r_{O_t}}{\mathcal F^3},\qquad
 \kappa_I=-\frac{2\operatorname{Im}r_{O_t}}{\mathcal F^3}.
$$
Indeed $\partial_t V=-\mathcal F r_{O_t}$, $V=\mathcal F^2$, and $\partial_{\lambda_I}=i(\partial_t-\partial_{\bar t})$. The imaginary sign changes if the convention for $t$ is reversed. Combining (A) or (5) with the spinor measurement gives
$$
 \boxed{\sqrt{\mathcal F}=\left(\frac{4W_t}{K_R+K_I}\right)^{1/12}.}   \tag{B}
$$
The dimensions are $[W_t]=4$ and $[K]=-8$ in mass units. A common complex rescaling of the chiral source drops out, and no power law for the dependence of the vacuum on the gauge coupling is needed. A CP-preserving real deformation with independently known real residue only needs $K_R$. If $W_t=0$, both derivatives vanish and this ratio is unusable. If $\lambda_I$ changes only a redundant parameter, establish its vanishing response rather than postulating CP. The two variations must preserve the same supersymmetry and the normalization of all other couplings. Addition of an unrelated identity-dependent vacuum term is not a legitimate change of the rigid-algebra energy convention.

### A version with only two-point measurements

Let $q=Q_E^2>0$. For a centered scalar source in a dispersion convention with local subtractions, set
$$
 D_J=\liminf_{q\downarrow0}\frac{q}{6!}(-\partial_q)^7\Pi_J(q).
$$
The seventh derivative kills polynomial subtractions through degree six. For a dimension-four renormalized scalar the integral converges in the ultraviolet with the usual growth assumption. More general subtractions need the corresponding care. At finite $q$ its kernel is $7q/(S+q)^8$. Since $7\int_0^\infty z^6 dz/(1+z)^8=1$, the projected lower bound gives
$$
 D_J\ge \frac{K_J}{16384\cdot252000\,\pi^6}.
$$
For finite $D_R+D_I$ this yields a neutron-free bound using only the gauge-invariant spinor and scalar two-point functions,
$$
 \boxed{\sqrt{\mathcal F}\ \ge \left[\frac{4 W_t}{16384\cdot252000\,\pi^6(D_R+D_I)}\right]^{1/12}.}   \tag{C}
$$
A massless two-Goldstino scalar cut of order $S^3$ makes $D_J$ diverge. In that case the inequality is vacuous unless one subtracts the identified channel leaving a positive measure or projects the four-particle sector. Analytic lower-order counterterms cannot mimic the seventh-derivative coefficient. A certified finite soft window replaces 1 in the kernel normalization by $(S_0/(S_0+q))^7$ and $|\kappa_J|$ by $(|\kappa_J|-\epsilon)_+$ in the lower bound. This variant needs no angular reconstruction.

### Trace consistency test

If all independent dimensionful renormalization-group invariants are $d_j$ of mass dimensions $n_j$ with fixed dimensionless inputs, the simultaneous deformation $d_j\mapsto e^{n_j\lambda}d_j$ has $\kappa_\Theta=-4/\mathcal F^2$ by homogeneity. The matched insertion is the full scale variation including mass and coupling terms. A bare gluon-square insertion at fixed quark masses is generally not this variation. The separate rate coefficient obeys
$$
 K_\Theta=16\left(\frac{K_R+K_I}{4W_t}\right)^{2/3}.
$$
An independent gauge-invariant massive pole other than a neutron can normalize the simultaneous variation by requiring $d\log m_H/d\lambda=1$ along this dimension rescaling. This fixes a unit of scale, without fixing any baryon-to-breaking ratio. In the special case where this deformation is the real direction of the very same chiral source and its imaginary direction is stationary, (S1) also gives $r_{O_t}=-2\mathcal F$ and $\sqrt{\mathcal F}=(W_t/4)^{1/4}$. The scalar projection then tests $K_R=256/W_t^2$ independently. These extra identifications require more than a generic gauge-kinetic variation.

## 6. The neutron comparison and the pion lifetime

For a stipulated dimensionless coefficient $a$ the candidate mass $m_{\rm candidate}=a\,[4W_t/(K_R+K_I)]^{1/12}$ is calibrated without a neutron input. No step above determines $a$. A baryon carrying conserved baryon number can have an independent invariant mass in the nonlinear low-energy action. Varying that matching coefficient changes its pole while leaving the leading vacuum Goldstino action fixed after matching. Neither the Goldstino theorem nor confinement alone supplies the ratio. An actual prediction needs an independent dynamical calculation of the baryon sector, or a predeclared relation tested against a held-out neutron measurement. If the baryon is unstable one must also specify a pole or threshold convention. In particular $\sqrt{\mathcal F}$ is not a physical scalar-channel gap. A nonzero $K_J$ forces that same scalar channel to have support all the way to zero. Subtracting a finite set of massive poles does not remove this support.

An exact non-R matter parity commuting with the supercurrent can make the pion, the matched gauge source, its spinor component, the broken vacuum and the true Goldstino even, while the ordinary lepton and neutrino multiplets are odd. This forbids the single-pion transition to a lepton and a Goldstino including recoil corrections, permits the weak lepton-neutrino channel and leaves the calibrated spinor and four-Goldstino amplitudes allowed. Use an anomaly-free embedding and exclude lighter additional even charged fermions that would open a different decay. The protection also forbids a direct pion–ordinary-lepton supercharge identification. It supplies no interference cancellation and no absolute lifetime guarantee against unrelated open channels. All non-Goldstino particles must be massive or separated consistently for the single-gapless-field derivation.

**Reproduction.** The [exact moment calculation](goldstino-moments.cpp) forms the invariant polynomials, computes every entry of the Gram and pair tables using (4) and checks the four weight identities by rational arithmetic. The same file checks the neutral inversion in the companion paper. From the papers directory with C++17 and GMP installed, run

~~~sh
c++ -std=c++17 -O2 goldstino-moments.cpp -lgmpxx -lgmp -o moments
./moments
~~~

For a [model with a conserved charged sector](CHARGED-EDGE.md) one can go further by measuring neutral coefficients induced by its charged particles. That extra information makes the charged threshold calculable under specific matching conditions. The result illustrates precisely what the Goldstino calibration alone leaves free.
