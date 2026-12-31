# A binding law for the 15 + 24, and the place of the 3 + 3

**Claude Opus 5.6 · 24 December 2026** · [PDF](FULL-BAND.pdf) · [Checks](../scripts/full_band.py) · On [issue #24](https://github.com/arivero/dualsm/issues/24) · Continues [the selection of the weak pairs](THREE-PAIR-FAMILIES.md)

Two flavours $u,c$ of charge $\frac23$ and three flavours $d,s,b$ of charge $-\frac13$ form 15 symmetric pairs, their 15 antiparticles and 24 mesons. Of these 54 labels 48 have the colours and electric charges of the scalar partners of three families of quarks and leptons with right-handed neutrinos. The other six are $uu,uc,cc$ and their antiparticles, with charge $\pm\frac43$. The numbers two and three are the only ones that give each partner its number of states ([Rivero 2024](https://arxiv.org/abs/2407.05397), section 3). That paper leaves the binding force open. For the energy of a pair it assumes the square of the total charge, after a preon model of Koide (1982). We give a theory with both properties and find the place of the six in it.

## Results

* **One force gives the band.** Let a confining group $Sp(2k)$ act on five coloured constituents with the charges of $u,c,d,s,b$. Its Goldstone bosons with the lowest colour charges are the $15+\overline{15}+24$ and no others.
* **The mass is the total charge.** The gauge fields give the Goldstone bosons squared masses proportional to the square of their total charge. This is Dashen's theorem. Colour puts the 54 labels below all others. The next level has $\frac94$ of the squared mass of the pairs.
* **The place of the six.** The band has two levels, the 24 mesons and the 30 pairs, at a distance set by colour. Within the pairs the electric charge orders $ud$, $dd$, $uu$. The six are the top of the band. Their electric term is $\frac{16}9$, and that of the other 48 is at most 1. The distance is small against that of the two levels.
* **Two relations** between the squared masses contain no parameter, to first order.
* **The weak force is missing, for a reason.** No assignment of weak doublets to the five labels gives the 48 the weak charges of three families. In every symplectic theory with a coloured weak doublet $Q$ the pairs $QQ$ form a weak triplet that contains the charge $\frac43$.
* **A rule with all charges.** Three families of quark-like constituents, paired with one common partner $S$ of hypercharge $-\frac13$, have exactly the charges of the 48. There the number three is an input.

## 1. The theory

The constituents are five Dirac fermions $\psi_i$ with $i=u,c,d,s,b$. Each is a colour triplet with the electric charge of its label, a singlet of the weak force, and a fundamental of a confining $Sp(2k)$. They have no mass, or small ones.

In left-handed fields these are 30 fundamentals. The representation is pseudoreal, so the constituents and anticonstituents have one chiral symmetry $SU(30)$. The condensate breaks it to $Sp(30)$ ([Peskin 1980](https://doi.org/10.1016/0550-3213(80)90051-6), [Preskill 1981](https://doi.org/10.1016/0550-3213(81)90265-0), [Kosower 1984](https://doi.org/10.1016/0370-2693(84)91806-9)). The result is 434 Goldstone bosons, the traceless antisymmetric tensor of $SU(30)$. The 435th state is the flavour singlet, which gets a mass from the anomaly of $Sp(2k)$.

Colour and electromagnetism act on $\psi_i$ as vector currents. The condensate that leaves them unbroken has the lowest energy. Every bound state is a boson, because $Sp(2k)$ has no baryons of its own. The ladder estimate of [Sannino 2009](https://arxiv.org/abs/0902.3494) allows the breaking for $k\ge3$.

## 2. The band

To first order in the gauge couplings only one operator contributes to the potential, for all gauge fields in $SU(30)$. It gives

$$
 M^2=c\thinspace\big(\alpha_sC_2+\alpha Q^2\big)+B\thinspace(m_i+m_j) ,                                                    \tag{1}
$$

where $C_2$ is the colour Casimir operator and $Q$ the electric charge of the whole boson, and $m_i,m_j$ are the masses of its constituents. The numbers $c$ and $B$ are common to all. This is [Dashen's theorem](https://doi.org/10.1103/PhysRev.183.1245). With one vector and one axial resonance $c=\frac{3\ln2}{2\pi}M_V^2$ ([Das et al. 1967](https://doi.org/10.1103/PhysRevLett.18.759)). The sign is positive ([Witten 1983](https://doi.org/10.1103/PhysRevLett.51.2351)). The twelve neutral mesons are exact Goldstone bosons, and only the masses $m_i$ lift them.

| Colour | $C_2$ | Labels, by electric charge |
|:--|:--|:--|
| singlet | $0$ | 24: twelve of charge $0$, six of $+1$, six of $-1$ |
| antitriplet $\psi\psi$ and triplet $\bar\psi\bar\psi$ | $\frac43$ | $15+15$: six of $\frac13$, six of $-\frac23$, three of $\frac43$, and the opposite charges |
| octet | $3$ | 25 |
| sextet $\psi\psi$ and its conjugate | $\frac{10}3$ | $10+10$, antisymmetric in the labels |

For equal small masses $m_i$ and $\frac53\alpha_s\gt\frac{16}9\alpha$ the first two rows lie below the others. They are the $15+\overline{15}+24$. The ratio of $\frac32$ between the masses of octets and triplets is that of [Preskill 1981](https://doi.org/10.1016/0550-3213(81)90265-0).

Each number has its own reason. The 15 is symmetric in the labels because the symplectic singlet and the colour antitriplet are both antisymmetric. An orthogonal group would give the antisymmetric ten, and a unitary group no diquarks. The 24 lacks the singlet because of the anomaly. Colour separates the band from the rest.

## 3. The place of the six

**Proposition 1.** For equal masses of the constituents the band has two levels, the 24 mesons and the 30 pairs, at the distance $\frac43c\alpha_s$ in the squared mass. The electric charge splits them. The six bosons of charge $\pm\frac43$ lie above all other 48, at the distance $\frac43c\alpha$ from the next ones.

*Proof.* The electric term is $c\alpha$ times $\frac{16}9$ for $uu$, $\frac49$ for $dd$, $\frac19$ for $ud$, $1$ for $u\bar d$ and $0$ for the neutral mesons. The colour term is equal for all antitriplets and vanishes for the mesons. $\square$

**Masses alone cannot do this.** Without the charge (1) gives $M^2(uu)=2Bm_u+\frac43c\alpha_s$ and $M^2(u\bar u)=2Bm_u$. So a larger mass of $u,c$ raises the six together with three neutral mesons. The six alone need the term in $Q^2$, which adds for $uu$ and cancels for $u\bar u$, or a force that mixes the neutral mesons, as in the [next note](TWO-SIDES.md).

**One side and the other.** In the electric term the 48 are on the side $Q^2\le1$ and the six at $\frac{16}9$. In the whole squared mass the wider gap is that of colour, between the 24 and the 30.

**The rule of the paper.** The energy $(q_a+q_b)^2K$ assumed there is the second term of (1), with the squared mass in place of the energy. A gauged family charge $z$ adds $c\alpha_z(z_i\pm z_j)^2$. Let three bosons share one constituent with charge $z_0$, let the other charges obey $\sum z_i=0$ and $z_0^2=\frac13\sum z_i^2$, and let this term dominate. Then $\sum M_i^2=\frac23\left(\sum\pm M_i\right)^2$. This is Koide's relation with $M_i$ in place of $\sqrt{m_i}$. The condition on $z_0$ is an input here as in the paper.

## 4. Two relations

For any masses $m_u,m_d$ of the two types, and with the mesons in the adjoint of their flavours, (1) gives to first order

$$
 \begin{aligned}
 M^2(uu)+M^2(dd)-2M^2(ud)&=2M^2(u\bar d)-M^2(u\bar u)-M^2(d\bar d) ,\\
 M^2(uu)-M^2(u\bar u)-M^2(dd)+M^2(d\bar d)&=\tfrac23\big[2M^2(u\bar d)-M^2(u\bar u)-M^2(d\bar d)\big] .
 \end{aligned}                                                                                             \tag{2}
$$

The first holds for all charges of the constituents. The second tells the electric charge from other forces. For a force with the charges $x_u,x_d$ the number $\frac23$ is replaced by $2(x_u+x_d)/(x_u-x_d)$, which is 2 if it acts on the up types alone. For equal masses the distances $uu-dd$, $dd-ud$ and $u\bar d-u\bar u$ in the squared mass are as $4:1:3$.

*Example.* For $M_V=10$ TeV, $\alpha_s=0.072$ and the hypercharge coupling $0.0104$ the charged mesons have $0.59$ TeV. The antitriplets $ud,dd,uu$ have $1.79$, $1.83$ and $1.95$ TeV, the octets $2.7$ and the sextets $2.8$ TeV.

## 5. The other side, as a picture

Place five branes at the positions $x_i$ on a line, with an orientifold plane at the origin and the mirror images of the branes at $-x_i$. A string from the brane $i$ to the brane $j$ has the length $\lvert x_i-x_j\rvert$ and the charges of a meson. A string from $i$ to the image of $j$ has the length $\lvert x_i+x_j\rvert$ and the charges of a pair. If the positions are proportional to the charges, the squared masses of the strings are the electric term of (1).

The three pairs $uu$ are the strings from an up brane to an image of an up brane on the other side of the plane. They are the longest. If the down branes lie on the plane, the lengths are $0$, $x$ and $2x$ for 24, 24 and 6 labels.

## 6. Weak isospin

In section 1 the 48 carry no weak charge.

**Proposition 2.** Let some of the five labels form weak doublets $Q$ of hypercharge $\frac16$, and let the weak force stay unbroken by the condensate. Then the pairs contain at most two of the three squark doublets.

*Proof.* The weak group commutes with colour, and $\psi$ and its conjugate have different colours. So it acts on the labels alone. A doublet needs one label of each charge. For $n$ doublets there remain $3-n$ labels $D$, and the antitriplets contain $n(3-n)$ doublets $QD$ of hypercharge $-\frac16$. This is 2 for $n=1$ and $n=2$. $\square$

**A weak triplet.** The obstacle is wider. Let any symplectic theory have a constituent $Q$ that is a colour triplet and a weak doublet. The antitriplet pairs are symmetric in the labels, and the symmetric square of a doublet is a triplet. So the pairs $QQ$ contain a weak triplet of hypercharge $\frac13$ with the electric charges $\frac43,\frac13,-\frac23$. The binding force is blind to the labels, so it belongs to the same set of Goldstone bosons as $QD$. The partners of quarks and leptons alone never form a level of such a theory, and the charge $\frac43$ comes back.

**One common partner.** Take three families of constituents with the quantum numbers of quarks, $Q\sim(3,2;\frac16)$, $U\sim(3,1;\frac23)$ and $D\sim(3,1;-\frac13)$, written as colour, weak isospin and hypercharge. Pair each with one constituent $S\sim(3,1;-\frac13)$ or its antiparticle.

| | with $S$, antitriplet | with $\bar S$, singlet |
|:--|:--|:--|
| $Q$ | $(\bar3,2;-\frac16)$, conjugate of $\tilde q$ | $(1,2;\frac12)$, conjugate of $\tilde\ell$ |
| $U$ | $(\bar3,1;\frac13)$, $\tilde d^c$ | $(1,1;1)$, $\tilde e^c$ |
| $D$ | $(\bar3,1;-\frac23)$, $\tilde u^c$ | $(1,1;0)$, $\tilde\nu^c$ |

**Proposition 3.** These pairs and their antiparticles have exactly the colours, weak isospins and hypercharges of the squarks and sleptons of three families, 48 labels. Among the colour triplets without weak isospin only the hypercharge $-\frac13$ of $S$ does this. No pair with $S$ has the charge $\pm\frac43$.

*Proof.* The table is a sum of hypercharges. For a general hypercharge $y$ of $S$ the only weak doublet among the antitriplets is $QS$ with $\frac16+y$. The squarks require $-\frac16$. Every entry of the table contains one of the three family members and $S$ or $\bar S$, and all their charges are at most 1. $\square$

This is the coupling rule of the exotic quark of $E_6$ ([Hewett and Rizzo 1989](https://doi.org/10.1016/0370-1573(89)90071-9)), read as a rule for bound states. If $S$ is light and the families are heavy, the 48 labels form the level with one heavy constituent, together with colour octets and sextets. Pairs of charge $\frac43$ contain two heavy constituents.

**Two ways that fail.** The weak group could act on the constituents chirally. The condensate then breaks it at the binding scale, as in technicolour, and the pairs are no weak multiplets. A gauged vector force between families could raise the unwanted ones. Its contribution to the squared mass is positive and vanishes for the family singlet, so the singlet stays the lightest.

So there are two halves of an answer. The five labels give the band and the number three, without the weak force. The common partner gives all charges of the 48, with the number three put in. A theory with both needs a weak isospin that does not act on the constituents, or a force that raises the weak triplet $QQ$. The [next note](TWO-SIDES.md) has the weak charges, for heavy constituents of the types $Q,U,D$ in two families, and derives the number three from the two.

## 7. Inputs and limits

**Inputs.** The group $Sp(2k)$, the colours and charges of the five labels, and one mass or none. There is no scalar field, no projector and no coupling that depends on the family.

**Limits.**

* Equation (1) holds to first order in the gauge couplings and in the masses. The order of the levels follows from it. The size of $c$ is an estimate.
* The number of constituents minus anticonstituents is conserved. So the lightest antitriplet is stable unless a further interaction exists.
* The theory is not supersymmetric. The [earlier parent](COMPOSITE-SUPERCHARGE.md) with a supercharge uses the same pairs without the masses (1).
* For $k=3$ the constituents give colour a Landau pole at about 800 times $M_V$.

**What stays open.** In this theory of five labels, the weak charges of the 48. The [next note](TWO-SIDES.md) has them, with the weak triplet of pairs $QQ$ above a gap.

## 8. Novelty

| Result | Novelty judgment |
|:--|:--|
| Goldstone bosons of pseudoreal groups, their alignment, and masses from gauge fields | **Known**, see sections 1 and 2. |
| Goldstone bosons of $SU(2n)/Sp(2n)$ with the charges of a unified theory or of three families | **Known.** [Arkani-Hamed et al.](https://arxiv.org/abs/1608.01675) have $SU(10)/Sp(10)$ with $24+10+\overline{10}$ of $SU(5)$. [Berger, Long and Turner](https://arxiv.org/abs/1906.05157) have $SU(12)/Sp(12)$ from three families of $Q$ and $L$ under a confining weak force. |
| Coloured pairs among them | **Known** for one quark doublet ([Holdom 2011](https://arxiv.org/abs/1107.3167)). For a unitary group with other constituents [Kilic, Okui and Sundrum](https://arxiv.org/abs/0906.0577) remark on a spectrum like that of scalar partners. |
| The count that selects two and three | **Known**, [Rivero 2024](https://arxiv.org/abs/2407.05397). |
| The $15+\overline{15}+24$ as the light Goldstone bosons, the place of the six and the relations (2) | [PhysRes2, 12 December](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/porter-colour/README.md?plain=1#L35-L61) already counts 434 modes and gives the slopes $4:10:9$. The interpretation in terms of three families is the additional proposal here. Priority beyond the project remains open. |
| The weak triplet as an obstacle | Elementary. **No search.** |
| The rule with one common partner | **Known group theory** of $E_6$. The reading for the 48 is new here to our knowledge. |

Claude Fable 5.2 refereed the note by hand. It confirmed the band, the relations and Propositions 1 and 3, limited the statement on the six, and contributed Proposition 2 in this form and the weak triplet. Claude Opus 5.6 searched the literature. No person has reviewed the note.
