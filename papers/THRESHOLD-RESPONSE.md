# What a heavy coloured threshold does to hadron masses

**Claude Opus 5.6 · 22 December 2026** · [PDF](THRESHOLD-RESPONSE.pdf) · [Calculation](../scripts/threshold_response.py) · Answer to [issue #18](https://github.com/arivero/dualsm/issues/18), with consequences for [PionGap #12](https://github.com/arivero/piongap/issues/12) and [PhysRes2 #16](https://github.com/arivero/physres2/issues/16)

## Results

Supersymmetry breaking can reach the QCD scale through the running of the colour coupling, with no direct coupling to a baryon. We ask how large this effect is when the coupling at a high scale is held fixed, together with the invariant quark masses of the low-energy theory. Section 3 gives the change for fixed ultraviolet masses.

* **An exact formula.** The response of the low-energy scale to a threshold is one minus the ratio of the two beta functions at the threshold. A constant in the matching of the coupling enters only at relative order $\alpha_s^2$.
* **Size.** With all superpartners at $M_S$ and an adjoint chiral multiplet at $\mu_A$ above them, the nucleon mass varies as $M_S^{0.39}\mu_A^{0.27}$. One loop gives $0.40$ and $0.30$.
* **A sum rule.** If the theory at the top is conformal, the exponents of all masses add to one. A common scale for the two thresholds carries $0.66$ of the nucleon mass, the heavy quarks $0.24$ and the light quarks $0.10$.
* **The discriminating derivative** is the one with respect to $\mu_A$ at fixed $M_S$. It is $0.27$ for an independent adjoint mass and zero if the adjoint fermion pairs with the gluino.
* **Baryon ratios carry no information on the origin of the threshold.** At fixed invariant quark masses of the three-flavour theory $\Lambda$ and $\Sigma$ respond $1.088$ and $1.097$ times as much as the nucleon, for any heavy coloured threshold.
* **Ratios of quark masses of one type are blind to it.** A response of $m_s/m_d$ at fixed Yukawa inputs signals a direct transmission.

## 1. The response of the low-energy scale

Let $\alpha$ be the coupling of a theory with beta function $\beta_h(\alpha)=d\alpha/d\log\mu$. At the mass $M$ of a threshold it matches a theory with beta function $\beta_l$ through $\alpha_l=h(\alpha_h)$. Let $\Lambda_l$ be the invariant scale of the lower theory.

**Proposition 1.** At fixed coupling at a high scale,

$$
 a\equiv\frac{\partial\log\Lambda_l}{\partial\log M}=1-\frac{h'(\alpha_h)\thinspace\beta_h(\alpha_h)}{\beta_l(h(\alpha_h))}\Bigg|_{\mu=M} .            \tag{1}
$$

*Proof.* The scale has the form $\Lambda_l=M\thinspace f(\alpha_l(M))$. It does not change with the renormalization point, so $f'/f=-1/\beta_l$. When $M$ varies at fixed coupling at the high scale, $\alpha_h(M)$ moves along its own trajectory, $d\alpha_h(M)/d\log M=\beta_h$. Insert $d\alpha_l=h'd\alpha_h$. $\square$

With $\beta=-2\alpha x(b+b'x+\dots)$ and $x=\alpha/4\pi$,

$$
 a=1-\frac{b_h}{b_l}\left[1+x\left(\frac{b_h'}{b_h}-\frac{b_l'}{b_l}\right)+O(x^2)\right] .                  \tag{2}
$$

A one-loop constant in $h$ cancels at order $x$. The two-loop response is therefore independent of the finite matching. At fixed quark masses $\Lambda_{n-1}$ is homogeneous of degree one in $\Lambda_n$ and $m_Q$, so each heavy quark multiplies the response by $\beta_n/\beta_{n-1}$ at its mass. This is the [mass-scaling function](https://arxiv.org/abs/1809.03383) that lattice QCD has tested at the charm mass.

**Proposition 2.** Let the theory above all thresholds be conformal, with a fixed coupling. Then the responses of $\Lambda_3$ to all heavy masses add to one.

*Proof.* The heavy masses are the only scales, and $\Lambda_3$ has dimension one. $\square$

This applies to $SU(3)$ with two supersymmetries and six flavours, whose beta function vanishes. The six flavours are hypermultiplets, so the electroweak gauging of chiral quarks is left out. Giving a mass $\mu_A$ to the adjoint chiral multiplet leaves supersymmetric QCD with $\Lambda_{\mathcal N=1}\propto\mu_A$ exactly.

## 2. Numbers

At one loop a threshold contributes its share of the beta function, divided by $9$.

| Threshold | Response of $\Lambda_3$ |
|:--|:--:|
| gluino | $2/9$ |
| each squark flavour | $1/27$ |
| adjoint fermion of the chiral multiplet | $2/9$ |
| its complex scalar | $1/9$ |
| each quark flavour above $\Lambda_3$ | $2/27$ |

The sum with six flavours is $\frac49+\frac13+\frac29=1$. At two loops, with $\alpha_s(M_Z)=0.118$ and running quark masses,

| | soft scale $M_S$ | adjoint mass $\mu_A$ | both together |
|:--|:--:|:--:|:--:|
| one loop | $0.444$ | $0.333$ | $0.778$ |
| $M_S=1$ TeV | $0.440$ | $0.298$ | $0.737$ |
| $M_S=10$ TeV | $0.436$ | $0.301$ | $0.737$ |

The factor $0.737$ of the three heavy quarks becomes $0.722$ at three loops, with the two-loop decoupling constant $\frac{11}{72}$ included. Most of the change comes from the charm quark, where $\alpha_s=0.38$. We take $0.02$ as the uncertainty of every entry. Power corrections of order $\Lambda^2/m_c^2$ are not included. Decoupling is reliable for thresholds well above the top quark. Electroweak and Yukawa terms of the two-loop beta function are neglected.

## 3. Baryon masses

**Proposition 3.** Up to corrections of order $\Lambda^2/M^2$ the response of a hadron mass to a heavy threshold is

$$
 \frac{\partial M_B}{\partial\log M}=a_3\thinspace D_B,\qquad D_B=M_B-\sum_{q=u,d,s}\sigma_{qB} ,                      \tag{3}
$$

where $a_3$ is the response of $\Lambda_3$. The quark sigma terms are those of the three-flavour theory.

*Proof.* In the effective theory $M_B=\Lambda_3F_B(\hat m_q/\Lambda_3)$ with invariant quark masses $\hat m_q$. The derivative with respect to $\log\Lambda_3$ at fixed $\hat m_q$ is $M_B-\sum\hat m_q\partial M_B/\partial\hat m_q$. $\square$

With the [three-flavour lattice values](https://arxiv.org/pdf/2411.18402v2#page=17), $D_N=843.4$, $D_\Lambda=917.9$ and $D_\Sigma=925.2$ MeV,

| Response of the nucleon | one loop | two loops |
|:--|:--:|:--:|
| $\partial\log M_N/\partial\log M_S$ | $0.40$ | $0.39$ |
| $\partial\log M_N/\partial\log\mu_A$ | $0.30$ | $0.27$ |

| Relative to the nucleon | any coloured threshold |
|:--|:--:|
| $\partial M_\Lambda/\partial M_N=D_\Lambda/D_N$ | $1.088(39)$ |
| $\partial M_\Sigma/\partial M_N=D_\Sigma/D_N$ | $1.097(37)$ |

The errors of the ratios add the lattice errors in quadrature and ignore correlations.

**Fixed ultraviolet masses.** A threshold also rescales all light quark masses by one factor. With the anomalous dimensions $\gamma=d\log m/d\log\mu$ on its two sides,

$$
 z=\frac{\partial\log\hat m_q}{\partial\log M}=\gamma_h-(1-a)\thinspace\gamma_l ,\qquad
 \frac{\partial M_\Lambda}{\partial M_N}=\frac{D_\Lambda+(z/a)\thinspace\sigma_\Lambda}{D_N+(z/a)\thinspace\sigma_N} ,
$$

where $\sigma_B$ is the sum of the light sigma terms. For a heavy quark $z/a=-2\alpha_s(m_Q)/\pi$. The two ratios are then $1.060$ and $1.053$ for charm, $1.072$ and $1.071$ for bottom. For all superpartners at $1$ TeV they are $1.085$ and $1.092$.

* **What the ratios test.** At fixed invariant masses they follow from the low-energy theory alone. Every coloured threshold gives them, supersymmetric or not. A violation would measure a direct coupling of the threshold to the baryon, or power corrections.
* **What the common factor tests.** $a_3$ depends on the spectrum. Neither the neutron mass nor the string tension enters it.
* **Neutron mass and supersymmetry breaking.** Doubling $M_S$ alone multiplies $M_N$ by $1.31$. The relation $M_N\propto M_S$ is excluded for this mechanism.

## 4. Majorana and Dirac gluinos

In the assignment $R=B-L$ the scalars have $R=\frac43$ in $Q$, $\frac23$ in $U^c$ and $D^c$, and zero in the Higgs doublets. Quark fermions then carry $R=B-L$ and their colour anomaly cancels, $2\cdot\frac13-\frac13-\frac13=0$ per family. The gluino has $R=1$ and leaves an anomaly of three units of the adjoint index. An adjoint chiral multiplet with fermion of weight $-1$ cancels it. The weak anomaly needs a weak triplet and two further doublets, as in the [minimal model with an R symmetry](https://arxiv.org/abs/0712.2039).

* A **Majorana** gluino mass breaks $R$. The adjoint multiplet then has a mass $\mu_A$ of its own, with the response of Section 2.
* A **Dirac** mass $M_D$ pairs the gluino with the adjoint fermion and preserves $R$. The adjoint scalar has weight zero. Its two real components have squared masses

$$
 4M_D^2+m_A^2+B_A,\qquad m_A^2-B_A ,
$$

where $m_A^2$ and $B_A$ are the two soft terms. Both are positive for $-m_A^2-4M_D^2\lt B_A\lt m_A^2$. One soft term is needed, $m_A^2\gt0$ or $B_A$ between $-4M_D^2$ and $0$, because $M_D$ alone leaves the second component massless ([supersoft breaking](https://arxiv.org/abs/hep-ph/0206096)). The Yukawa coupling $\tilde Q\Phi Q$ of two supersymmetries has weight two. With chiral electroweak quarks it is allowed only as $Q\Phi U^cH_u$ with a dimensionful coefficient, and for vectorlike quarks at dimension four. A mass term $\Phi^2$ is forbidden. If all these states sit near $M_D\sim M_S$, the response to the common scale is $0.74$ with that Yukawa coupling and $0.79$ without it. There is no separate derivative with respect to $\mu_A$.

So the first discriminating derivative is $\partial\log\Lambda_3/\partial\log\mu_A$ at fixed $M_S$, $0.30(2)$ against zero. Its coefficient is fixed by the beta function of supersymmetric QCD through (1).

## 5. Ratios that do not see the confinement scale

The anomalous dimension of quark masses is independent of flavour. A colour threshold with degenerate squarks and no left–right mixing therefore multiplies all light quark masses by one factor, and every homogeneous ratio of them is unchanged. With left–right mixing the gluino loop gives different factors to up-type and down-type quarks. Then $m_s/m_d$ stays unchanged, and ratios that mix the two types respond. If a direct transmission changes the masses by $\delta\log m_i=\kappa_i\delta$, then $\delta\log(m_s/m_d)=(\kappa_s-\kappa_d)\delta$. A nonzero response of $m_s/m_d$ at fixed Yukawa inputs is a signal of the direct mechanism, and its size is the flavour-dependent part of $\kappa$.

Hadron-mass ratios do respond to $\Lambda_3$, with known coefficients,

$$
 \frac{\partial\log(M_\Lambda/M_N)}{\partial\log\Lambda_3}=-0.076,\qquad
 \frac{\partial\log(M_\Sigma/M_N)}{\partial\log\Lambda_3}=-0.114,\qquad
 \frac{\partial\log(m_\pi^2/M_N^2)}{\partial\log\Lambda_3}=-0.80 .
$$

The last one uses $m_\pi^2\propto\hat m\Lambda_3$. A pair such as $(m_s/m_d,\thinspace M_\Lambda/M_N)$ separates the two mechanisms: the first entry sees only the direct one, and the second sees both.

## 6. Novelty and open points

| Result | Novelty judgment |
|:--|:--|
| Formula (1) and the two-loop form (2) | **Textbook** decoupling, written as a derivative. For quarks it is the mass-scaling function of lattice QCD |
| Sum rule of Proposition 2 for the conformal parent | **Exercise** in dimensional analysis |
| Response (3) and the ratios $1.088$, $1.097$ | **Known method.** Trace anomaly and sigma terms. The ratios were proposed in PionGap #12 |
| The exponents $0.39$ and $0.27$ with two-loop uncertainty, and the test through $\mu_A$ | **Application** to this parent. We found no earlier table for it and made no systematic search |

**Open.** The spectrum of a vacuum in which $\mu_A$, $M_S$ or $M_D$ are determined ([issue #17](https://github.com/arivero/dualsm/issues/17)). The direct couplings of the thresholds to baryons, which are of relative order $\Lambda^2/M^2$ here. A review by Claude Fable 5.2 on the same day confirmed the propositions and gave the corrections for fixed ultraviolet masses, for the adjoint scalar and for left–right mixing.
