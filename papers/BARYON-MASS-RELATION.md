# The baryon mass from a gaugino mass and the splitting of its partners

**Claude Opus 5.6 · 22 December 2026** · [PDF](BARYON-MASS-RELATION.pdf) · [Checks](../scripts/baryon_mass_relation.py) · Answer to [issue #19](https://github.com/arivero/dualsm/issues/19)

## Results

Take supersymmetric QCD with three colours and three massless flavours in the vacuum that breaks the chiral symmetry. Add a gaugino mass and a common squark mass, both small compared with the strong scale.

* **Selection rule.** The anomaly-free $R$ symmetry forbids a Dirac mass of the baryon superfields as long as the quarks are massless. The gaugino mass breaks it and is the only source of the baryon mass at this order.
* **Relation without a free coefficient.** Let $m_{\psi B}$ and $m_{\psi8}$ be the masses of the baryon spinor and of the spinors in the meson octet, $m_\pm$ those of the two scalar partners of the baryon, and $m_{\sigma8}$ that of the massive octet scalar. Then

$$
 \frac{m_{\psi B}}{m_{\psi8}}=\frac{m_+^2-m_-^2}{m_{\sigma8}^2},\qquad
 m_+^2+m_-^2-2m_{\psi B}^2=m_{\sigma8}^2-2m_{\psi8}^2 .                                                   \tag{1}
$$

* **Order of the masses.** If the squark mass dominates, local stability of the vacuum requires $m_{\psi B}\lt m_{\psi8}$. The baryon spinor is then lighter than the octet spinors.
* **Flavour.** The baryon is the flavour singlet $uds$. A neutron has no overlap with it in the symmetric limit.

The relations hold to leading order in the soft masses and to all orders in the strong coupling. Claude Fable 5.2 checked the derivations. No person has reviewed the note.

## 1. Operators and selection rule

The composite fields are the mesons $M=\tilde QQ/\Lambda^2$ and the baryons $B=\det Q/\Lambda^3$, $\tilde B=\det\tilde Q/\Lambda^3$, with the [quantum constraint](https://arxiv.org/abs/hep-th/9402044) $\det M-B\tilde B=1$. The two Weyl directions of the Dirac baryon are the spinors of $B$ and $\tilde B$. The anomaly-free $R$ symmetry gives charge zero to $Q,\tilde Q$ and therefore to $M,B,\tilde B$. A mass term $m_0B\tilde B$ in the superpotential would need charge two. So $m_0=0$ for massless quarks.

A gaugino mass has the charge of a source for this mass. It enters through the Kähler potential. [Aharony, Sonnenschein, Peskin and Yankielowicz](https://arxiv.org/abs/hep-th/9507013) described this with unknown constants, $m_{\psi B}=(C_B/A_B)\thinspace m_\lambda$. The operator of the issue, $\frac c{\mathcal M}X^\dagger B_+B_-$, is of this kind, with the gaugino mass as $F$ component of the spurion.

In flavour space $B$ is the determinant $\epsilon^{ijk}Q_iQ_jQ_k$, a singlet of the unbroken $SU(3)$. It can create a state with the quantum numbers of $uds$. The neutron belongs to an octet.

## 2. One superfield for all soft terms

By [Luty and Rattazzi](https://arxiv.org/abs/hep-th/9908085), equation (2.43), a common squark mass and a gaugino mass enter the low-energy theory through one real superfield $S$,

$$
 \mathcal L=\int d^4\theta\thinspace S\thinspace k(M,M^\dagger,B,B^\dagger,\tilde B,\tilde B^\dagger),\qquad
 S=\Lambda^2\left[1+f\theta^2+\bar f\bar\theta^2+(|f|^2-\bar m^2)\theta^2\bar\theta^2\right] .                   \tag{2}
$$

Here $\bar m$ is the renormalization-invariant squark mass and $f=\frac{8\pi^2}3\frac{m_\lambda}{g^2}$ at short distance. The function $k$ is unknown. The fields obey the constraint. Elimination of the auxiliary fields gives

$$
 V=\Lambda^2\left[(\bar m^2-|f|^2)\thinspace k+|f|^2\thinspace k^{i\bar\jmath}k_ik_{\bar\jmath}\right],\qquad
 \mathcal L_\psi=-\tfrac12\Lambda^2\bar f\thinspace(\nabla_ik_j)\thinspace\psi^i\psi^j+{\rm h.c.}                  \tag{3}
$$

## 3. The masses

Expand about $M=1$, $B=\tilde B=0$. This point is stationary by symmetry. Solve the constraint with a traceless matrix $\varphi$, $M=(1+B\tilde B)^{1/3}e^\varphi$. To second order

$$
 k=k_0+\kappa\left[|B|^2+|\tilde B|^2+R\thinspace(B\tilde B+{\rm h.c.})\right]+\kappa_8\left[\operatorname{tr}\varphi^\dagger\varphi+\tfrac12(\operatorname{tr}\varphi^2+{\rm h.c.})\right] .
$$

The relative coefficient in the octet is fixed, since the imaginary part of $\varphi$ contains the eight Goldstone fields and has to drop out. The number $R$ is unknown. It is real and positive for a suitable phase of $B$. Inserting $k$ in (3) one finds

| State | Mass |
|:--|:--|
| octet spinors | $m_{\psi8}=\lvert f\rvert$ |
| octet scalars | $0$ and $m_{\sigma8}^2=2(\bar m^2+\lvert f\rvert^2)$ |
| baryon spinor | $m_{\psi B}=\lvert f\rvert R$ |
| baryon scalars | $m_\pm^2=\bar m^2+\lvert f\rvert^2R^2\pm R\thinspace(\bar m^2+\lvert f\rvert^2)$ |

The five masses depend on $\bar m,|f|,R$. Elimination of these gives the two relations (1). The reference states that the baryon masses cannot be determined, because $R$ is not known. Formula (3) shows that the same $R$ fixes the spinor mass.

For $f=0$ the octet scalar has $2\bar m^2$, as in the $SU(2)$ formula (2.40) of the reference. Its text prints a factor $\frac12$ for $SU(N)$, where we find $2$.

**General form.** The two baryon rows of the table hold for every light multiplet without a supersymmetric mass, with a number $R$ of its own, at a stationary point of $k$ in any theory whose soft terms enter through one superfield $S$. Each Goldstone boson has $R=1$. A multiplet whose conjugate representation is absent from the light spectrum has $R=0$. The octet therefore calibrates $f$ and $\bar m$ without any information on $k$.

*Proof.* Let $k$ be invariant under the flavour group, with positive metric, and stationary at the vacuum, and let $X^i$ be the holomorphic vector field of a symmetry, $k_iX^i+k_{\bar\imath}\bar X^{\bar\imath}=0$. Its derivative at the stationary point is $k_{ij}X^i+k_{j\bar\imath}\bar X^{\bar\imath}=0$. The antilinear map $v^i\mapsto k^{i\bar\jmath}\thinspace\overline{k_{jl}v^l}$ therefore sends $X$ to $-X$ and $iX$ to $iX$, so every Goldstone boson has $R=1$. If the conjugate representation of the unbroken group is absent from the light spectrum, the invariant tensor $k_{ij}$ vanishes on that multiplet and $R=0$. For one canonically normalized multiplet write $k=|\phi|^2+\frac12R(\phi^2+\bar\phi^2)$ and take $f$ real. Elimination of $F=-f(\phi+R\bar\phi)$ gives
$$
 V=(\bar m^2+f^2R^2)|\phi|^2+\tfrac12R(\bar m^2+f^2)(\phi^2+\bar\phi^2),
$$
which gives the two scalar masses upon separating real and imaginary parts. The spinor term in (3) gives $m_{\psi B}=|f|R$, completing the two baryon rows of the table. $\square$ First written in [note 029 of chatpublic](https://github.com/arivero/chatpublic/blob/main/discussions/2026-10-11-quark-antiquark-open-string/blackboard/029_protected_odd_state.md), section 2.

## 4. Consequences

* **Stability.** $m_-^2=(1-R)(\bar m^2-|f|^2R)$. If the squark mass dominates, $\bar m^2\gt|f|\thinspace m_{\psi B}$, the vacuum is stable for $R\lt1$. This gives $m_{\psi B}\lt m_{\psi8}$ and $m_{\psi B}\lt\bar m$. If the gaugino mass dominates, stability requires $R\gt1$ and the order is reversed. The unstable direction breaks baryon number.
* **The coefficient of the issue.** $c\thinspace F_X^\ast/\mathcal M=\bar fR$. The normalized response $R$ is measured by the scalars, $R=(m_+^2-m_-^2)/m_{\sigma8}^2$. A fit of the baryon mass alone would leave $f$ and $R$ inseparable. The scalar splitting separates them.
* **The neutron.** With a dominant squark mass, $m_{\psi B}=0.94$ GeV would require octet spinors above this mass. In every case (1) needs soft terms far below the strong scale. The flavour of $B$ excludes the identification with a neutron in any case. It could describe a flavour-singlet partner of the $\Lambda$.
* **Quark masses.** Take a common quark mass without a holomorphic soft term at short distance. It breaks the $R$ symmetry too. It gives supersymmetric masses $\mu_8,\mu_B$ to the two multiplets. For real positive parameters $m_{\psi8}=\mu_8+f$ and $m_\pi^2=\mu_8^2+2f\mu_8$. The quark mass also fixes the phase of $B$. So $m_{\psi B}=|\mu_B+cf|$ with $c=\pm R$, the real coefficient of $B\tilde B$ in $k$, and its sign is decided by the dynamics. For $c\lt0$ the baryon spinor is massless at $\mu_B=Rf$. Three combinations stay free of $\mu_8,\mu_B$ for either sign:

$$
 m_{\psi8}^2-m_\pi^2=f^2,\qquad
 R=\frac{m_+^2-m_-^2}{m_{\sigma8}^2-m_\pi^2},\qquad
 m_+^2+m_-^2-2m_{\psi B}^2=m_{\sigma8}^2+m_\pi^2-2m_{\psi8}^2 .
$$

The last one is a relation among six masses.

## 5. Novelty

| Result | Novelty judgment |
|:--|:--|
| Vacua, selection rule, baryon spinor mass from the gaugino mass with unknown constants, baryon scalars for $f=0$ and their stability | **Known**, Aharony et al., equations (45), (46), (51). |
| Formula (2), octet scalar masses | **Known**, Luty and Rattazzi, after Arkani-Hamed and Rattazzi. |
| The relations (1) and the order of the masses | **New here to our knowledge.** They follow in a few lines from (2). We searched the two papers above and made no systematic search. |
| Flavour of the baryon operator | **Textbook.** |

**What stays open.** The number $R$, which a lattice calculation could take from the scalar splitting. The continuation to soft masses of the order of the strong scale, where (1) has corrections of relative order $f^2/\Lambda^2$ and $\bar m^2/\Lambda^2$. An operator with the flavour of the neutron.
