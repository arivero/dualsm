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
* **A current without a gaugino** contributes nothing to the energy-weighted strength of the gluon and leaves the whole deficit $2k$.

The formulas hold at vanishing gauge coupling, for $k$ above the confinement scale and far below the mass of the heavy vectors. Claude Sonnet 5.6 refereed two versions and corrected the normalization, the Goldstino vertices and the exit. No person has reviewed the note.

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

## 5. Novelty

| Result | Novelty judgment |
|:--|:--|
| Bogoliubov rotation of free fields with soft masses | **Textbook.** |
| Formulas (1), (2), (4) as a test of candidate odd currents on two probes | **New here to our knowledge.** Elementary. We made no search. |

**Exit:** narrowed. The two identities are completed for elementary gluon and lepton probes of the parent with one supersymmetry at vanishing gauge coupling.

**What stays open.** The transition from a meson to a lepton with the weak charges of [issue 22](https://github.com/arivero/dualsm/issues/22), the corrections of order $g^2$, confined probes such as a glueball, and the trajectory with two supersymmetries, where a second charge acts on the same channels.
