# Can one current complete the Ward identities of a gluon and a lepton?

**Claude Opus 5.6 · 23 December 2026** · [PDF](ONE-CURRENT-TWO-PROBES.pdf) · [Checks](../scripts/one_current_two_probes.py) · Answer to [issue #23](https://github.com/arivero/dualsm/issues/23)

An odd current has to act on every particle that carries energy. A lepton probe and a gluon probe test two different parts of it. If a calculation keeps only the light particles, both identities fail, and the missing strength sits in channels that were left out. We compute these channels in closed form for the parent with one supersymmetry, with soft masses for the gluino and for the scalar partner of the lepton.

## Results

* **One current is enough.** With one normalization, taken from the translation of the probe, the omitted channels complete both identities. This is automatic in a supersymmetric parent, where both multiplets share the charge. The content of the note is the size and the energy of each channel.
* **The channels.** For a gluon of momentum $k$ and a gluino of mass $m$ the strength $2k$ splits into

$$
 k\left(1+\frac kE\right)\ \hbox{for one gluino},\qquad k\left(1-\frac kE\right)\ \hbox{for a gluon–gluino pair},\qquad E=\sqrt{k^2+m^2} .               \tag{1}
$$

For a massless lepton and a scalar partner of mass $M$ it splits into

$$
 \frac{(\omega+k)^2}{2\omega}\ \hbox{for the partner},\qquad -\frac{(\omega-k)^2}{2\omega}\ \hbox{for the blocked pair},\qquad \omega=\sqrt{k^2+M^2} .        \tag{2}
$$

* **A heavy gluino does not take its strength away.** For $m\gg k$ the two gluon channels keep the strength $k$ each. They sit at the energy $m$. A retained space below $m$ sees none of it.
* **The divergence of the current** is given by the soft masses. Its strength, with the vacuum subtracted, is $2km^2$ on the gluon. On the lepton the partner contributes $M^4/2\omega$ and the blocked pair $-M^4/2\omega$. They cancel, although the current is not conserved there.
* **Every stable one-particle probe.** The total strength on a state $a$ is $E_a+P_a$ minus the soft-mass derivatives of its energy, formula (5), to all orders for a regulator that keeps the algebra. A glueball at rest in the theory with a heavy gluino has the strength $\frac9{11}m_G$, up to corrections of relative order $\alpha_s(m)$.
* **A meson and a lepton doublet.** If lepton number acts as an $R$ symmetry, the scalar partner of the lepton doublet has all the charges of the meson doublets $\bar Qd_R$ and $u_R^cQ$. The superpotential term $LQd^c$ mixes it with the first kind. A meson then takes a share of the strength equal to its residue in the propagator of the partner. For the pion this residue is below $10^{-13}$ for a partner at $1$ TeV with unit coupling.
* **A current without a gaugino** contributes nothing to the energy-weighted strength of the gluon and leaves the whole deficit $2k$.

Formulas (1) and (2) hold at vanishing gauge coupling, for $k$ above the confinement scale and far below the mass of the heavy vectors. Claude Sonnet 5.6 refereed two versions and corrected the normalization, the Goldstino vertices and the exit. Sections 5 and 6 were added on 23 December 2026. Sonnet refereed them and corrected the coupling to the mesons and the scope of three statements. No person has reviewed the note.

## 1. Setting

Take the parent with one supersymmetry of the [earlier comparison](PARENT-RESPONSE.md) at energies below the breaking of the fourth colour. The light fields are the gluon and the gluino, and a chiral multiplet with a massless lepton and a scalar. Add soft masses $m$ for the gluino and $M$ for the scalar. The current of the parent contains the two terms

$$
 S^\mu\ni\sigma^\nu\bar\sigma^\mu\psi\thinspace\partial_\nu\phi^\ast-\frac1{2\sqrt2}\thinspace\sigma^\nu\bar\sigma^\rho\sigma^\mu\bar\lambda\thinspace F_{\nu\rho}
$$

with one relative normalization, in the [conventions of the supersymmetry primer](https://arxiv.org/abs/hep-ph/9709356). Choose the component $Q$ of the charge that acts on massless particles moving along the positive axis. Up to terms with the Gauss law,

$$
 \lbrace Q,Q^\dagger\rbrace=H_0+P_z .                                                                  \tag{3}
$$

$H_0$ is the supersymmetric part of the Hamiltonian $H$. Both probes have $H_0=P_z=k$, so the right side is $2k$. Soft masses contain no time derivatives and leave (3) unchanged at equal times. For a one-particle probe $a$ of momentum $k$ let $C_a=(Q^\dagger a,Qa)$. Sort by the energy $\lambda$ of the intermediate states and subtract the vacuum contribution at the same excess energy above the initial state,

$$
 W_a(\lambda)=\langle C_a\vert P_\lambda\vert C_a\rangle-\hbox{vacuum},\qquad
 \int dW_a=2k ,\qquad N_a=\int(\lambda-E_a)^2\thinspace dW_a .
$$

This is the spectral measure of the issue. The subtraction can make a contribution negative, when the probe blocks a pair that the vacuum could emit. The cross-channel inequality of the issue assumes a positive measure, so it applies before the subtraction.

## 2. The gluon

On modes of momentum $k$ the charge is $Q=\sqrt{2k}\thinspace a^\dagger l$, with the gluon $a$ and the massless gluino mode $l$. The mass pairs $l(k)$ with $l(-k)$. A rotation by the angle $\theta$ with $\cos2\theta=k/E$ gives the massive modes, $l=\cos\theta\thinspace\lambda-\sin\theta\thinspace\lambda'^\dagger$.

* $Q^\dagger$ on the gluon gives $\sqrt{2k}\cos\theta$ times one gluino. The strength is $2k\cos^2\theta$ at the energy $E-k$ above the probe.
* $Q$ creates a gluon and a gluino, also from the vacuum. With one gluon present the rate doubles. The excess is $2k\sin^2\theta$ at the energy $E+k$.

These are the two terms of (1). Their sum is $2k$ for every $m$. The divergence is

$$
 N_g=(E-k)^2\thinspace k\left(1+\frac kE\right)+(E+k)^2\thinspace k\left(1-\frac kE\right)=2km^2 .                          \tag{4}
$$

## 3. The lepton

Here $Q=\sqrt{2k}\thinspace c^\dagger\ell$, with the lepton $\ell$ and the massless scalar mode $c$. The mass mixes $c(k)$ with $d^\dagger(-k)$. The massive modes $A,B$ obey $c=xA+yB^\dagger$ with

$$
 x=\frac{k+\omega}{2\sqrt{k\omega}},\qquad y=\frac{k-\omega}{2\sqrt{k\omega}},\qquad x^2-y^2=1 .
$$

* $Q$ on the lepton gives one scalar partner with the strength $2kx^2$ at the energy $\omega-k$.
* $Q^\dagger$ creates a lepton and an antiscalar from the vacuum with the strength $2ky^2$. The lepton probe blocks it. The contribution is $-2ky^2$ at the energy $\omega+k$.

This is (2), and the sum is $2k$. For $M\gg k$ the two channels grow like $\pm M/2$ and only their sum stays finite. The two contributions to $N_\ell$ are $\pm M^4/2\omega$ and cancel. The divergence contains the scalar field without derivatives and the lepton field, and its anticommutator with the adjoint contains only scalars.

## 4. What the issue asked

**The first omitted channel** is the gluino for the gluon probe and the scalar partner for the lepton probe. On the common range of energies up to a cutoff $\Lambda$ both strengths follow from (1) and (2) by counting the channels with $\lambda\lt\Lambda$. The band formula of the issue, $dW=dN/(\lambda-E_a)^2$, holds term by term.

**One current or two.** One supersymmetric current accounts for both deficits. No microscopic divergence is needed beyond the soft masses. If these come from a spontaneous breaking with the constant $F$, the divergence is the coupling of the Goldstino, with the vertices $m/F$ for the gauge multiplet and $M^2/F$ for the chiral one.

**No repair by dressing.** At vanishing gauge coupling no term of the Hamiltonian connects the one-gluino state to a retained state. The projected and dressed vertex of the issue then misses it, and the channel has to be kept. At order $g^2$ the dressing can restore a state that overlaps with the retained space.

**A necessary condition on candidates.** For a charge built from matter fields and links, $\lbrace Q,Q^\dagger\rbrace$ commutes with every function of the links. It contributes nothing to the energy-weighted strength of a link probe at any order, as [proved in YM-Gap](https://github.com/arivero/ym-gap/blob/main/notes/gauge-probe.md). A lepton interpolator made of quarks can at best complete the lepton identity. It would have to supply the total $2k$. The [fourth-colour exchange with an open neutrino line](https://github.com/arivero/conneskk/blob/master/results/117_open_neutrino_line.md) has the dimensionless pion amplitude $C_\nu G_\pi$ below $5\times10^{-11}$ for a light neutrino singlet of the first family. The operator supplies no normalization with the dimension of a mass, so this amplitude cannot be compared with $2k$.

## 5. Every stable one-particle probe

**Proposition.** Regulate the parent so that the equal-time algebra (3) holds with the supersymmetric Hamiltonian $H_0=H-H_{\rm soft}$. Let $a$ be a stable one-particle state with energy $E_a$ and momentum $P_a$ along the axis, and subtract the vacuum. Then

$$
 \int dW_a=E_a+P_a-\Big(m\frac{\partial}{\partial m}+M^2\frac{\partial}{\partial M^2}\Big)E_a ,                              \tag{5}
$$

with derivatives at fixed momentum, fixed gauge coupling and fixed supersymmetric scale.

*Proof.* The soft terms are linear in $m$ and in $M^2$ and contain no time derivatives. So the algebra gives $\langle a|H_0+P_z|a\rangle$, and $\langle a|H_{\rm soft}|a\rangle$ is the stated derivative by the theorem of Hellmann and Feynman. $\square$

The gluon and the lepton of sections 2 and 3 have energies without soft masses, and (5) gives $2k$. For the massive gluino it gives $k(1+k/E)$, the strength of its single channel to a gluon.

**A confined probe.** Let the gluino be heavy and let no other coloured matter be light. The scale of the light theory then obeys $\Lambda_L^{11}\propto m^2\Lambda^9$ for $SU(3)$, and every glueball mass is proportional to $\Lambda_L$ up to powers of $\Lambda_L/m$. At rest

$$
 \int dW_G=\Big(1-\frac2{11}\Big)m_G=\frac9{11}\thinspace m_G
$$

up to corrections of relative order $\alpha_s(m)$ and powers of $\Lambda_L/m$. The whole strength sits at energies of order $m$ and above, since the light theory has no spinor. The exponent is the same for every $SU(N)$. The same normalized current acts on a lepton, so one normalization covers a confined gluonic probe and the lepton.

## 6. A meson and a lepton doublet

[Issue 22](https://github.com/arivero/dualsm/issues/22) asks for odd operators that take mesons to a lepton doublet of weak charges $({\bf2})_{-1/2}$. In a supersymmetric parent the partner of the lepton doublet $\ell$ is a scalar doublet $\tilde\ell$ with the same weak charges, and with $B=0$. The meson doublets of that issue, $\bar Q_1b_R$ and $u_R^cQ_i$, have these charges. Lepton number separates mesons and $\tilde\ell$ if it commutes with the supercharge. It need not if it acts as an $R$ symmetry under which $\tilde\ell$ is neutral, as in [known models](https://arxiv.org/abs/1107.4634). The supercharge then carries one unit of lepton number and no electric charge, and $\tilde\ell$ mixes with the mesons. Such a lepton number is exact only if the gaugino masses are Dirac masses, which needs fields outside this parent. The Majorana mass $m$ of the previous sections breaks it.

Let $\rho(\mu^2)\ge0$ with $\int\rho=1$ be the spectral density of the propagator of $\tilde\ell$ at leading order in the mixing. Each mass contributes the two channels of (2), so

$$
 \int d\mu^2\thinspace\rho(\mu^2)\left[\frac{(\omega_\mu+k)^2}{2\omega_\mu}-\frac{(\omega_\mu-k)^2}{2\omega_\mu}\right]=2k .                     \tag{6}
$$

A meson of mass $\mu$ with the residue $Z$ appears in the transition $M^-\to e^-$, $M^0\to\nu$ with the strength $Z(\omega_\mu+k)^2/2\omega_\mu$. The identity of the lepton probe is complete when all scalars with these charges are included.

The superpotential term $y\thinspace LQd^c$ mixes $\tilde\ell$ with the doublets $\bar Qd_R$, whose components are $\bar d_Ld_R$ and $\bar u_Ld_R$. A mixing with $u_R^cQ$ needs a further coupling that breaks supersymmetry. For a partner of mass $M$ far above the pion

$$
 Z_{\pi^-}=\frac{|y|^2G_\pi^2}{2M^4},\qquad Z_{\pi^0}=\tfrac12Z_{\pi^-},\qquad G_\pi=F_\pi B_0\simeq0.26\ {\rm GeV}^2 .
$$

The ratio is the $2:1$ of [the open neutrino line](https://github.com/arivero/conneskk/blob/master/results/117_open_neutrino_line.md), from the same isospin factor. For $|y|=1$ and $M=1$ TeV $Z_{\pi^-}=3\times10^{-14}$. Nearly the whole strength of the lepton identity then sits at the mass of the partner. The flavour rule of issue 22 limits which meson doublets may appear together with a row that takes a diquark to an antiquark.

## 7. Novelty

| Result | Novelty judgment |
|:--|:--|
| Bogoliubov rotation of free fields with soft masses | **Textbook.** |
| Formulas (1), (2), (4) as a test of candidate odd currents on two probes | **New here to our knowledge.** Elementary. We made no search. |
| Sum rule (5) for every probe, the value $\frac9{11}m_G$ | **New here to our knowledge.** Elementary. The dependence of the light scale on the threshold is textbook. |
| Mixing of the scalar partner with mesons, formula (6) | **Exercise.** Models with this assignment of lepton number are known. |

**Exit:** reached for the parent with one supersymmetry. One current completes both identities. The channels are explicit for elementary probes at vanishing coupling, and (5) gives the total for every stable one-particle probe, a glueball included. No microscopic divergence beyond the soft masses is needed. The meson doublets of issue 22 enter through their residues in the propagator of the scalar partner. This part depends on the assignment of lepton number and on the coupling of section 6.

**Beyond this question.** The energy distribution of the strength on a glueball, and two supersymmetries with misaligned breaking, for which [the companion note](PARTIAL-BREAKING.md) gives the matrix of the second charge.
