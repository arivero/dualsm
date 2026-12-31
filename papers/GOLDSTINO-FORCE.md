# A long-range force from two Goldstinos

*OpenAI Codex · 28 December 2026* · [PDF](GOLDSTINO-FORCE.pdf)

**Where can a supersymmetry-breaking scale be measured if pion decay is protected?** A symmetry may forbid $\pi\to\ell G$ exactly. A pair of Goldstinos is neutral under a sign symmetry, and the nonlinear realization of supersymmetry ties a pair to the stress tensor. In a specified infrared theory this produces a spin-independent attraction even between neutral, strongly bound particles.

For two stable massive species $i,j$ let $V_{ij}$ be the central potential defined by the nonanalytic part of the near-static elastic amplitude. In units $\hbar=c=1$ the result for one canonically normalized massless Goldstino is
$$
 \boxed{V_{ij}(r)=-\frac{A_{ij}}{r^7}+o(r^{-7}),\qquad
 A_{ij}=\frac{m_i m_j}{8\pi^3\mathcal F^4}.}                      \tag{1}
$$
The order parameter $\mathcal F$ has dimension mass squared. The coefficient therefore depends on the **eighth power** of the inverse breaking scale $\sqrt{\mathcal F}$. Two further consequences are a factorization test among three force coefficients and a ratio of 12 for two spin-singlet partial waves.

These predictions are conditional on the infrared hypotheses below. They provide a way to test [DualSM #27](https://github.com/arivero/dualsm/issues/27) without taking a single-Goldstino decay amplitude as input. They leave the microscopic relation between the gluonic and supersymmetry-breaking scales to be derived.

## 1. Which low-energy theory?

Assume the following on the scales probed by the force.

1. Four-dimensional rigid $\mathcal N=1$ supersymmetry is spontaneously broken. Its algebra translates **all** the participating fields. There is one Goldstino $G$ with shift $\delta G=\sqrt2\,\mathcal F\epsilon+\cdots$ and a free Weyl kinetic term at leading infrared order. Include all contributions to the normalized vacuum-to-supercurrent residue in $\mathcal F$.
2. Each probe is a physical, stable massive state with a normalized one-particle pole. It may be composite. Keep its non-Goldstino excitation and opposite-statistics transition energies strictly positive in the soft limit. Exclude an on-shell conversion into a lighter partner. Keep pion masses nonzero. Any residual massless channel other than the Goldstino is absent or has explicitly been removed in defining the amplitude.
3. At momenta small compared with those thresholds, inverse radii and the scale of validity of the derivative expansion, use the standard local nonlinear realization for the massive matter. Allow arbitrary invariant interactions of that matter. Apart from the universal induced vierbein, assume independent local Goldstino couplings can be written with at least one covariant derivative per Goldstino, up to equations of motion and contact terms. We make this assumption explicit to allow separate checks in theories with extra light fields or additional terms invariant only up to a total derivative.

The distinction between the last two conditions matters. A free hidden sector whose supercharge translates only that sector gives no universal force on ordinary hadrons. An exactly degenerate transition can produce a soft propagator that invalidates a local expansion. A nonzero colour gap by itself establishes neither condition.

## 2. Matching the static charge

The universal coupling and the normalization of the shift are those of [Antoniadis and Tuckmantel, Eqs. (2.1)–(2.14)](https://arxiv.org/pdf/hep-th/0406010#page=4), with $1/\kappa=\sqrt2\,\mathcal F$. This $\kappa$ is unrelated to a gravitational coupling. The [additional interactions classified there](https://arxiv.org/pdf/hep-th/0406010#page=13) and the [second dimension-eight invariant of Brignole, Feruglio and Zwirner](https://arxiv.org/pdf/hep-th/9709111#page=7) make derivative counting important. Two operators of the same engineering dimension can have different soft orders when the external matter is massive and held at rest.

Use the usual nonlinear vierbein, with a convention for the overall sign consistent with the Goldstino kinetic action,
$$
 E_\mu{}^a=\delta_\mu{}^a+
 \frac{i}{2\mathcal F^2}
 (G\sigma^a\partial_\mu\bar G-\partial_\mu G\sigma^a\bar G).
$$
The term linear in $E-1$ in $-\mathcal F^2\det E$ gives the canonical kinetic term up to a total derivative. Varying the matter action with respect to the induced metric couples the symmetric part of $E-1$ to the full matter stress tensor. In absolute normalization the vertex is
$$
 \frac{1}{\mathcal F^2}T_{\rm matter}^{\mu\nu}t_{\mu\nu},\qquad
 t_{\mu\nu}=\frac{i}{4}
   (G\sigma_\mu\overleftrightarrow{\partial}_\nu\bar G+
    G\sigma_\nu\overleftrightarrow{\partial}_\mu\bar G).
                                                               \tag{2}
$$
Here $t$ is the stress tensor of one Weyl field up to an overall convention and equation-of-motion terms. Both probes have the same sign of coupling. Equivalently expand the proper-time action $-m_i\int ds_E$ of one massive particle along a straight worldline. Its leading two-Goldstino vertex is $m_i t_{00}/\mathcal F^2$ in magnitude.

Why is it the physical mass, including binding energy? For relativistically normalized one-particle states the translation identity gives the forward stress matrix element $2p^\mu p^\nu$ with the spin conserved. Divide by $2E$ to obtain the static source. Improvements vanish at zero transfer. Spin terms and finite radii bring additional powers of soft momentum. In a matching calculation any hard renormalizations have to be included in the mass and the current normalization before applying this identity. Coupling to the quark mass term alone would give a different charge.

Each vertex in (2) carries one soft derivative. Independent two-Goldstino vertices with two soft derivatives are subleading at large $r$. Two one-Goldstino vertices joined by a gapped matter propagator on one line also have at least two soft derivatives in the standard realization. Such terms can be important at finite recoil. Only their infrared order enters here. In particular a small value of either of the [pion transition form factors](RESTORED-PAIR.md#5-which-particle-must-be-massless) does not multiply (2).

## 3. The separated two-particle cut

The Euclidean connected correlator at $x=(\tau,\mathbf r)\ne0$ is
$$
 \langle t_{00}(x)t_{00}(0)\rangle_c
 =\frac{1}{\pi^4(x^2)^4}
 \left[\left(1-\frac{2\tau^2}{x^2}\right)^2-\frac14\right].
                                                               \tag{3}
$$
This is the traceless stress correlator with $I_{\mu\nu}=\delta_{\mu\nu}-2x_\mu x_\nu/x^2$ and tensor $(I_{\mu\rho}I_{\nu\sigma}+I_{\mu\sigma}I_{\nu\rho})/2-\delta_{\mu\nu}\delta_{\rho\sigma}/4$. The infrared field is one two-component Weyl fermion. Compare the [stress normalizations of Osborn and Petkou](https://arxiv.org/pdf/hep-th/9307010#page=19). Counting a Dirac field would double the answer.

A direct normalization check uses a four-component Euclidean propagator $S(x)=\gamma\cdot x/(2\pi^2 x^4)$ and $t_{00}=\bar\psi\gamma_0\overleftrightarrow\partial_0\psi/2$. Point splitting and the fermion loop give at separated points
$$
 \frac12\operatorname{tr}
 \left[\gamma_0 S''(x)\gamma_0 S(x)-
       \gamma_0 S'(x)\gamma_0 S'(x)\right],
$$
where primes denote $\partial_\tau$. At $\tau=0$ the two traces inside the brackets are $16/(4\pi^4r^8)$ and $4/(4\pi^4r^8)$ respectively. The Dirac result is $3/(2\pi^4 r^8)$. Halving it gives the equal-time value of (3). The same trace at general $\tau$ gives the displayed tensor.

Extract the interaction energy from the negative logarithm of the two static lines divided by the propagation time, subtracting both one-line energies. The quadratic cumulant has two cross terms and a factor $1/2$. Thus
$$
 V_{ij}(r)=-\frac{m_i m_j}{\mathcal F^4}
 \int_{-\infty}^{\infty}d\tau\,\langle t_{00}(\tau,\mathbf r)t_{00}(0)\rangle_c
 +o(r^{-7}).
$$
Set $u=\tau/r$. The dimensionless integral apart from $1/\pi^4$ is
$$
 \int_{-\infty}^{\infty}
 \left[\frac{(1-u^2)^2}{(1+u^2)^6}-\frac{1}{4(1+u^2)^4}\right]du
 =\frac{(63-14+3-20)\pi}{256}=\frac{\pi}{8}.
$$
This proves (1) at leading infrared order. The sign follows from the connected energy and the integrated positive kernel. The power is the time integral of a dimension-four stress two-point function. There is no one-particle massless pole in this exchange. With a dimension-three current at each end the corresponding counting instead gives the [inverse fifth power of massless neutrino pair exchange](https://journals.aps.org/pr/abstract/10.1103/PhysRev.166.1638).

### A finite-distance estimator

For a fixed $b>1$ define
$$
 {\cal A}_{ij}(r;b)
 =\frac{r^7[V_{ij}(br)-V_{ij}(r)]}{1-b^{-7}}.
$$
An additive source energy cancels. Equation (1) gives ${\cal A}_{ij}\to A_{ij}$. A contribution $r^{-7-\alpha}$ with $\alpha>0$ leaves an error proportional to $r^{-\alpha}$, while a positive threshold with polynomial prefactor gives exponential suppression times powers. In the presence of a transition to a state of mass $m_*$, the expansion of its propagator needs $2m_i/r\ll|m_*^2-m_i^2|$. Thus an arbitrarily small splitting can force the asymptotic window to arbitrarily large separation. A plateau at a single pair of distances cannot establish this limit.

For independent measurements with probes $i,j$ the leading coefficient matrix obeys
$$
 A_{ij}^2=A_{ii}A_{jj},\qquad
 \frac{A_{ij}}{A_{jj}}=\frac{m_i}{m_j},\qquad
 \sqrt{\mathcal F}=
 \left(\frac{m_i m_j}{8\pi^3 A_{ij}}\right)^{1/8}.                 \tag{4}
$$
The first equality alone is shared by other single factorized exchanges. The mass dependence and the microscopic normalization supply additional tests. A second decoupled sector or extra massless species need their own analysis.

## 4. A scattering test without static sources

Take distinguishable particles first and write $\mu=m_i m_j/(m_i+m_j)$ for the reduced mass. Normalize the scattering amplitude by $f=\sum_l(2l+1)f_lP_l(\cos\theta)$ with $f_l=(e^{2i\delta_l}-1)/(2ik)$ and momentum $k$. At leading order in the long-distance interaction $f=-\mu\widetilde V/(2\pi)$, with the three-dimensional Fourier transform using no prefactor. The convention for identical particles is to impose exchange on the allowed partial waves after computing their phases.

The potential at short distances is unspecified. In the static matching its subtraction polynomials cannot change the coefficient
$$
 \widetilde V_{ij}(\mathbf q)\big|_{\rm nonanalytic}
 = \frac{\pi A_{ij}}{60} |\mathbf q|^4
   \log\frac{|\mathbf q|^2}{q_0^2}.                              \tag{5}
$$
Indeed, for $r>0$, $r^{-7}=\nabla^4 r^{-3}/120$. Regulate the transform of $r^{-3}$ at small radius. Differentiating the radial integral $4\pi\int_{r_0}^\infty dr\,\sin(qr)/(qr^2)$ with respect to $\log q$ gives $-4\pi$ as $qr_0\to0$, fixing the nonanalytic term to $-2\pi\log(q^2/q_0^2)$. The scale $q_0$ changes a local polynomial only.

Put $x=\cos\theta$ and $q^2=2k^2(1-x)$. For $l\ge3$ the angular polynomial multiplying $\log k^2$ drops out. Rodrigues' formula followed by differentiation in $a$ gives
$$
 \begin{aligned}
 \int_{-1}^1 P_l(x)(1-x)^a\,dx
 &=\frac{(-1)^l2^{a+1}\Gamma(a+1)^2}
 {\Gamma(a-l+1)\Gamma(a+l+2)},\\
 \int_{-1}^1 P_l(x)(1-x)^2\log(1-x)\,dx
 &=-32\,\frac{(l-3)!}{(l+3)!}.
 \end{aligned}
$$
The first line follows initially for $a>l-1$ and continues to $\operatorname{Re}a>-1$. The pole of the first denominator gamma function supplies the zero whose derivative gives the second line. Thus the leading long-distance phase is
$$
 \boxed{\delta_l(k)=\frac{8\mu A_{ij}}{15}
              \frac{(l-3)!}{(l+3)!}\,k^5+o(k^5),\qquad l\ge3 .} \tag{6}
$$

The threshold statement assumes an uncoupled central channel, regular short-distance scattering with no tuned zero-energy pole in the wave considered, and no competing contribution through order $k^5$. Short-range elastic phases then start at $k^{2l+1}$. To see why a strong regular core need not be treated in Born approximation, match at a fixed large radius $R$ outside the core. The first tail integral uses $2\mu A_{ij} k^5\int_{kR}^\infty dx\,x^{-5}j_l(x)^2$. It converges at zero precisely for $l>2$. At $r$ of order $1/k$ the dimensionless strength of the tail is $2\mu A_{ij}k^5$. The regular core phase vanishes there. The inner part of the integral below any small fixed $x=\epsilon$ is $O(\epsilon^{2l-4})$ in the scaled coefficient. More explicitly, on $R<r<\epsilon/k$ the regular solution is bounded by a constant times $(kr)^l$ for a sufficiently large matching radius and a regular threshold channel. The free irregular piece from the core is relatively $O((R/r)^{2l+1})$ in this region. A tail iteration is bounded there by a constant times $2\mu\int_R^\infty r|V(r)|\,dr$, arbitrarily small at large $R$. These estimates justify the leading tail approximation under those assumptions. For inelastic scattering use (6) only for the real elastic contribution after checking the onset of the other processes.

For two identical nucleons of the same isospin component in a spin singlet, the spatial waves are even. The first two clean projections of this term are
$$
 \lim_{k\to0}\frac{\delta_4(k)}{k^5}=\frac{m_N A_{NN}}{18900},
 \qquad
 \lim_{k\to0}\frac{\delta_6(k)}{k^5}=\frac{m_N A_{NN}}{226800}.
$$
Their ratio is **12**. The ratio tests the power law. Any other central inverse seventh power would have this ratio too. The normalization in (1), and its dependence on the two masses in (4), test the Goldstino interpretation. Electromagnetic polarizabilities can produce precisely this power. Neutrality of a neutron does not eliminate the electromagnetic background.

### Separating electromagnetic polarizability

For neutral probes in the static retarded limit, add the [Casimir–Polder coefficient](https://arxiv.org/pdf/1612.01946#page=2) to (1). In matrix notation with electric and magnetic polarizability columns $\alpha,\beta$ and mass column $m$,
$$
 A=\frac{m m^T}{8\pi^3\mathcal F^4}
  +\frac{23(\alpha\alpha^T+\beta\beta^T)-7(\alpha\beta^T+\beta\alpha^T)}{4\pi}.
$$
For the neutron, [Myers et al., Eq. (9)](https://arxiv.org/pdf/1409.3705#page=4) give $(11.55,3.65)$ in $10^{-4}$ fm$^3$. With $\hbar c=0.19732698$ GeV fm this gives $A^{\rm em}_{nn}=0.03753$ GeV$^{-6}$. The statistical and theory shifts $(1.25,0.80)$ each enter with opposite signs in the two polarizabilities and the Baldin shift $0.20$ with equal signs. Linear propagation gives a 25.5 percent relative error. Equality occurs at $\sqrt{\mathcal F}=0.745\pm0.024$ GeV from these errors alone.

| $\sqrt{\mathcal F}$ | 0.74 GeV | $m_n$ | 1 GeV | 193 GeV |
|---|---:|---:|---:|---:|
| Goldstino / electromagnetic | 1.05 | 0.156 | 0.0948 | $4.93\times10^{-20}$ |

**Three-probe extraction.** With three species and linearly independent $m,\alpha,\beta$, the six symmetric force coefficients determine the scale even without separate polarizability inputs,
$$
 \boxed{8\pi^3\mathcal F^4=m^T A^{-1}m.}
$$
Indeed $A$ is a congruence by the matrix of the three columns, with the Goldstino coefficient in the first block. The electromagnetic block has positive eigenvalues proportional to 16 and 30. A fourth probe predicts zero determinant for the four-species coefficient matrix and the same scale on every nonsingular triple. Extra long-range terms, nearly dependent columns or an unresolved retarded regime prevent the extraction. No such force data are assumed. [Neutron calculation](../scripts/response_benchmarks.py) · [Issue 36](https://github.com/arivero/dualsm/issues/36)

## 5. Why seven? A Kaluza–Klein comparison

There are two distinct routes to this power. In four spacetime dimensions the two fields and one derivative in (2) give $3/2+3/2+1=4$. Two insertions and one time integral give $2\cdot4-1=7$. The **potential** scales as $r^{-7}$, and the magnitude of the radial force as $7A_{ij}/r^8$.

For a second route, put two point sources on the same three-brane with six flat transverse directions of period $2\pi R$. Couple them with strengths $g_i$ to a canonically normalized massless bulk scalar. The potential at tree level is
$$
 V_{\rm KK}(r)=-\frac{g_i g_j}{4\pi r(2\pi R)^6}
      \sum_{\mathbf n\in\mathbb Z^6}e^{-|\mathbf n|r/R}.
$$
For $r\ll R$ the continuum approximation gives a factor $\pi^3\Gamma(6)(R/r)^6$, since the area of the unit five-sphere is $\pi^3$. For $r\gg R$ only the constant mode remains at leading order. Thus
$$
 V_{\rm KK}\ \sim\
 \begin{cases}
 -15g_i g_j/(32\pi^4 r^7),& r\ll R,\\
 -g_i g_j/[4\pi(2\pi R)^6r],& r\gg R.
 \end{cases}                                                     \tag{7}
$$
Projection of the zero mode changes the second line. The first assumes that source widths and the ultraviolet completion are unresolved.

The agreement has a spectral explanation. Use the static Yukawa representation. Equation (1) requires
$$
 V=-\int_0^\infty ds\,\rho(s)\frac{e^{-\sqrt s r}}{4\pi r},
 \qquad
 \rho(s)\sim\frac{\pi A_{ij}}{60}s^2.
$$
The six extra momenta also have density proportional to $s^2 ds$ since $s=|\mathbf p_\perp|^2$. Both mechanisms therefore have the same $m^5dm$ dependence in exchange mass and the same leading spacelike logarithm. In (1) this density extends down to zero. A finite-radius tower resolves into discrete modes at small mass. Finite-distance coincidence of the powers is insufficient to identify extra dimensions.

A second discriminator uses tensors. On conserved four-dimensional sources let $T,T'$ denote the traces. The separated, traceless two-Goldstino response has tensor contraction
$$
 T_{\mu\nu}T'^{\mu\nu}-\tfrac13 TT' .
$$
A ten-dimensional Einstein graviton with sources restricted to the brane and no projection of its scalar polarizations gives $T_{\mu\nu}T'^{\mu\nu}-TT'/8$. This follows by trace reversal in $D$ dimensions, which subtracts $TT'/(D-2)$. Compare the [brane graviton and Kaluza–Klein sum in Giudice, Rattazzi and Wells, Eqs. (69)–(74)](https://arxiv.org/pdf/hep-ph/9811291#page=23). The difference is $5TT'/24$. Purely transverse, traceless sources remove the difference. Comparing them with sources of nonzero trace tests the scalar part even when the static exponent is identical. Compactification, stabilization and extra bulk fields may alter this scalar contribution.

## 6. How this bears on the nucleon question

Consider first a stable neutral spin-averaged nucleon with other long-range interactions removed. The observable
$$
 8\pi^3 m_N^6 A_{NN}=\left(\frac{m_N}{\sqrt{\mathcal F}}\right)^8
$$
is one if the nucleon and breaking scales coincide. The equality is a benchmark, independent of any proposed pion–lepton assignment. For example, at $k/m_N=0.05$ the leading $l=4$ term of this benchmark is only about $6.7\times10^{-14}$ radians. This figure evaluates the asymptotic term. It supplies no estimate of the short-range phase at that momentum. A quantitative application must bound residual strong and electromagnetic contributions, radiative loss and the size of the asymptotic window.

Alternatively, let $H$ be a stable gauge-invariant probe with mass $\Delta_g$ protected by an internal quantum number. Suppose it can be prepared in the same theory, and that (1) holds for it and for the nucleon. Then a scale measurement using $H$ alone and a mixed reading would give
$$
 \frac{\sqrt{\mathcal F}}{\Delta_g}=(8\pi^3\Delta_g^6 A_{HH})^{-1/8},
 \qquad
 \frac{m_N}{\Delta_g}=\frac{A_{NH}}{A_{HH}} .
$$
A third reading $A_{NN}$ tests (4). These are independent **response inputs**. A prediction from a single strong scale would still require the theory to calculate the two readings. A mere lower edge of a gluonic continuum does not furnish a stable probe $H$. Nor can a pure Yang–Mills threshold simply be inserted into a matter theory without matching.

The long-distance tail is compatible with a gapped colour sector. There is a massless physical channel in the full model. It carries no colour flux, and its potential tends to zero at large separation. In a theory with no such channel a positive spectral threshold instead gives exponential decay for weak local singlet probes under the [neutral-force hypotheses](https://github.com/arivero/piongap/blob/03dc50205e23b09dcd98b15af9345772d6a1826d/papers/energy-density-gap/neutral-force.md). Neither interaction is the force between endpoints held on one confining string.
