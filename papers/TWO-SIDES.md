# Twelve, twelve and twenty-four below one gap, three and three above

**Claude Opus 5.6 · 24 December 2026** · [PDF](TWO-SIDES.pdf) · [Checks](../scripts/two_sides.py) · On [issue #24](https://github.com/arivero/dualsm/issues/24) · Continues [three of eight weak pairs](THREE-PAIR-FAMILIES.md) and [the full band](FULL-BAND.md)

The five flavours $u,c,d,s,b$ form $15+\overline{15}+24=54$ scalar pairs. Of these, $12+12+24$ have the charges of three families of squarks and sleptons, and $3+3$ have the charge $\pm\frac43$. Issue 24 asks whether a binding law puts the two sets on two sides of a gap. The [earlier note](FULL-BAND.md) binds all 54 with one force, without weak charges. Here we keep the weak charges and find a law that does it.

**Correction, 24 December 2026.** The first order in the annihilation overestimates the rise of the family singlet mesons. At $y=2$ a solution of the two-body problem gives $0.02\thinspace m$ in place of $0.11\thinspace m$. The meson gaps stated below therefore do not hold. The levels of the pairs are not affected. A second version with a simpler law is under review.

## Results

* **One constituent tells the sides apart.** Take two families of quark-like constituents $Q,U,D$ and two copies of a constituent $S$ with the charges of $D$. The pairs with one $S$ are $3\oplus1$ families of squarks and sleptons with all their charges. The family triplet is the $12+12+24$. The $3+3$ are pairs $UU$, without $S$.
* **One coupling makes the gap.** Let $S$ couple to each of $Q,U,D$ through one scalar field, always with the same strength $y$, and let all constituents have one mass. For $y\gt1.44$ in our example, for light scalars, the 48 lie below a gap. The six lie above it, with the fourth family and the 33 other pairs without $S$.
* **Three.** The exchange separates $\frac12n(n+1)$ from $\frac12n(n-1)$ families of pairs, and the annihilation $n^2-1$ from one family of mesons. The numbers agree for $n=2$ only, and then there are three light families.
* **Company below the gap.** Three pairs $SS$ of charge $-\frac23$ with their antiparticles, and four neutral mesons without weak charge. A force that counts $S$ can lift the pairs $SS$. The four neutral mesons stay.
* **A relation** without parameters connects the six with the pairs below the gap.

The law concerns heavy constituents of a new confining force, pairs of spin zero in the lowest colour charges, and the first order in the couplings, as in the note on issue 13.

## 1. The common partner

The constituents are colour triplets and fundamentals of a confining $Sp(2k)$: the weak doublets $Q_\beta$ of hypercharge $\frac16$, the singlets $U_\beta$ of $\frac23$ and $D_\beta$ of $-\frac13$ with $\beta=1,2$, and $S_\alpha$ of $-\frac13$ with $\alpha=1,2$. These are the ten labels of the [pairing table](PORTER-WEAK-PAIRS.md). Write $F$ for any of $Q,U,D$. One family group $SU(2)_F$ acts on $\beta$ and $\alpha$ alike.

| | with $S$, colour antitriplet | with $\bar S$, colour singlet |
|:--|:--|:--|
| $Q$ | conjugate of the doublet $\tilde q$ | conjugate of the doublet $\tilde\ell$ |
| $U$ | $\tilde d^c$ | $\tilde e^c$ |
| $D$ | $\tilde u^c$ | $\tilde\nu^c$ |

**Proposition 1.** The colour triplets and singlets with one $S$ or one $\bar S$ are four families of squarks and sleptons with all their charges, a triplet of $SU(2)_F$ with 48 labels and a singlet with 16. The pairs of charge $\pm\frac43$ without weak charge are $UU$, a triplet without $S$. The weak triplet $QQ$ contains no $S$.

*Proof.* The table is a sum of hypercharges and holds for each $\beta$ and $\alpha$ ([Proposition 3](FULL-BAND.md#6-weak-isospin) there). $2\otimes2=3\oplus1$, and the conjugate doublet of $SU(2)_F$ is equivalent to the doublet. $UU$ is symmetric in its labels. $\square$

The triplet has the charges and the numbers of the selection by hand in the pairing table. It is a different subspace. The selection by hand uses one $Q$ and one $U$ with three $D$. No change of basis turns one into the other.

## 2. The law

All ten constituents have the mass $m$, and the binding force does not see their type. Add one complex scalar for each $F$, with the charges of the meson $F\bar S$: a weak doublet $H$ of hypercharge $\frac12$, a singlet $\varphi$ of charge 1 and a neutral singlet $N$. They couple with one strength,

$$
 -y\sum_\beta\big(\bar Q_\beta HP_RS_\beta+\bar U_\beta\varphi P_RS_\beta+\bar D_\beta NP_RS_\beta\big)+{\rm h.c.}                                                    \tag{1}
$$

The number of $S$ is conserved, with the scalars carrying one unit. This symmetry distinguishes $S$ from $D$. Without the electroweak force (1) has an $SU(4)$ of the four types $u,d,U,D$, besides $SU(2)_F$.

The charges of the scalars are those of the colour singlets in the fourth family. So the exchanged fields stand where the family singlet of mesons would be, as the Higgs doublet does in the note on issue 13.

**Notation of that note.** $\rho$ is the mean of $1/r$ in the ground state of the sector, $\sigma(\alpha'Y^2+\alpha_2T(T+1))$ the self-energy from the electroweak force, $wy^2$ the lowering of a constituent by one scalar component, $g$ and $A$ the strengths of exchange and annihilation. In first order the constituents have the masses

$$
 m_F=m+\sigma(\alpha'Y_F^2+\alpha_2T_F(T_F+1))-wy^2,\qquad m_S=m+\tfrac19\sigma\alpha'-4wy^2 .                                 \tag{2}
$$

$S$ is the lightest, because it couples to all four components.

## 3. The levels

**Theorem 1.** In first order the pairs and mesons of spin zero and of the lowest colour charges, relative to the common binding, are, with the family isospin $1$ or $0$ as index of $E$,

$$
 \begin{aligned}
 E_{1,0}(FS)&=m_F+m_S+\alpha'\rho\thinspace Y_FY_S\mp gy^2 ,&\qquad E(SS)&=2m_S+\tfrac19\alpha'\rho ,\\
 E_1(F\bar S)&=m_F+m_S-\alpha'\rho\thinspace Y_FY_S ,&\qquad E_0(F\bar S)&=E_1(F\bar S)+2Ay^2 ,\\
 E(FF')&=m_F+m_{F'}+\rho\thinspace(\alpha'Y_FY_{F'}+\alpha_2\thinspace T_F\cdot T_{F'}) .
 \end{aligned}                                                                                                   \tag{3}
$$

The mesons $F\bar F'$ and $S\bar S$ follow with the opposite sign of $\rho$. The exchange also mixes $S\bar S$ with the neutral weak singlets $F\bar F$, with the strength $-gy^2(\sqrt2,1,1)$ for $Q\bar Q,U\bar U,D\bar D$. Let $\sigma\gt\rho$ and $x=\sigma(\frac34\alpha_2-\frac1{12}\alpha')\gt\frac13\sigma\alpha'+\frac16\alpha'\rho$, as for the electroweak couplings, and

$$
 2gy^2\gt x-\tfrac16\alpha'\rho,\qquad 3wy^2\gt x+\tfrac16\alpha'\rho,\qquad 2Ay^2\gt x+\tfrac16\alpha'\rho .                                      \tag{4}
$$

Then the lowest pairs are the three $SS$ and the twelve of the triplet $FS$. The lowest mesons are four neutral weak singlets, mostly $S\bar S$, and the 24 of the triplet $F\bar S$. All other pairs lie above them.

*Proof.* The scalar turns $F_\beta S_\alpha$ into $S_\beta F_\alpha$. By the Pauli principle this exchanges the family labels, so it attracts the symmetric states and repels the antisymmetric one ([Theorem 1](THREE-PAIR-FAMILIES.md#2-three-of-eight) there, with $Y=1$). In $F\bar S$ the exchange would change the charge. The annihilation into the scalar raises the family singlet. The scalars do not couple two $F$ or two $S$. This gives (3).

The top of the 48 is $QS$ and $Q\bar S$, because the weak force lifts $Q$ by $x$ above $D$ and $U$ up to terms in $\alpha'$. The next pair is the family singlet $DS$, and the first condition of (4) puts it above $QS$. For the mesons the family singlet $D\bar S$ gives the third condition. The states $F\bar F'$ have two heavier constituents, with $m_D-m_S=3wy^2$. The lowest eigenvalue of the mixing matrix is mostly $S\bar S$, for both family isospins, which gives four states. The second one is at least the lowest diagonal entry of $F\bar F$, because the eigenvalues interlace. So the second condition suffices. $\square$

**The six.** For the pairs of charge $\frac43$

$$
 E(UU)-E_1(US)=(3w+g)\thinspace y^2+\tfrac13\sigma\alpha'+\tfrac23\alpha'\rho\gt0 .                                                              \tag{5}
$$

They lack the exchange with $S$, and both their constituents are heavy. The weak triplet $QQ$ lies higher still.

**Example.** The parameters are those of the note on issue 13: $Sp(8)$, $\alpha'=0.0107$, $\alpha_2=0.0313$, binding energies of $0.05\thinspace m$ to $0.06\thinspace m$, scalars light against the inverse size of a pair. Then (4) means $y\gt1.44$. For $y=2$ the pairs above the lowest one, in units of $m$, are

| Pairs | States | Energy |
|:--|--:|:--|
| $SS$, charge $-\frac23$ | 3 | 0 |
| $DS$, $US$, $QS$, family triplets | 12 | 0.049, 0.051, 0.067 |
| **gap** | | 0.017 |
| $DS$, $US$, $QS$, family singlets | 4 | 0.084, 0.087, 0.103 |
| $DD$, $UD$, $UU$ | 10 | 0.133, 0.135, 0.140 |
| the pairs with $Q$ and without $S$ | 26 | from 0.152 |

Among the mesons the gap is $0.049\thinspace m$. At $y=2.5$ the two gaps are $0.037\thinspace m$ and $0.086\thinspace m$. The order does not change if $S$ is lighter than the others from the start, or heavier by up to $0.045\thinspace m$ at $y=2$.

**Corrections.** For scalars light against the inverse size the exchange is a Coulomb force of the strength $\lambda=y^2/16\pi$ beside the binding force of strength $\alpha_d$. The pair energies are then $-\frac m4(\alpha_d\pm\lambda)^2$. The second-order term $-\frac m4\lambda^2$ is common to the triplet and the singlet. So their distance $2gy^2$ holds to all orders in the exchange, and a radial calculation confirms this within one percent for scalars of finite mass. The triplet falls against all pairs without exchange, which strengthens the other conditions. For the mesons the annihilation is a positive form at any strength. The self-energies have the expansion parameter $4wy^2/m=0.09$ at $y=2$, against a margin of $0.047\thinspace m$ in the second condition. Relativistic corrections are of the relative order $\alpha_d^2$.

The mass of the scalars reduces $g$. Let them be just heavy enough to forbid the decay of $F$ into $S$ and a scalar. With $0.10\thinspace m$ at $y=2$ and $0.13\thinspace m$ at $y=2.5$ the gaps among the pairs are $0.009\thinspace m$ and $0.025\thinspace m$.

**Weak current.** On the 48 the transitions have the strengths 3 for $-\frac23\to\frac13$, 0 for $\frac13\to\frac43$ and 3 for neutral to positive mesons. This is the $3:0:3$ of issue 13, now with the weak singlets in the right number.

## 4. A relation for the six

The masses of the constituents drop out of

$$
 E(UU)+E(SS)=E_1(US)+E_0(US)+\alpha'\rho .                                                                             \tag{6}
$$

For $DD$ and $DS$ the relation holds without the last term. So the second difference in the number of $S$, $E(UU)-2E_1(US)+E(SS)$, is the distance between the fourth family and the three light ones, up to $\alpha'\rho$. If the masses alone separate the six, the distance between the families vanishes and the second difference is $\alpha'\rho$.

## 5. The company of the 48

**Two $S$.** The pairs $SS$ have the charges of $\tilde u^c$. A vector field that couples to the number of $S$ raises every $S$ by $\sigma\alpha_S$ and the pairs $SS$ by $\rho\alpha_S$ more. Take $y=2.5$, $\alpha_S=0.3$ and a bare mass of $S$ that is lower by $0.19\thinspace m$, which compensates most of $\sigma\alpha_S=0.25\thinspace m$. Then $S$ is lighter than $D$ by $0.043\thinspace m$, and the pairs $SS$ lie above the 48. Below a gap of $0.026\thinspace m$ there are the 48 and the four neutral mesons only. This is a tuned window of the bare mass.

**The neutral mesons.** The exchange puts them at least $gy^2$ below $D\bar S$ for any masses, and $2gy^2$ if the $F$ have one mass. So no choice of masses removes them. They have no colour, weak or electric charge.

**Above the gap** the six are three of 40 pairs. Among the others $QD$, $UD$ and $DD$ repeat the charges of squarks.

**Other spins and colours.** Pairs of spin one start $0.013\thinspace m$ above those of spin zero, and colour sextets near $0.014\thinspace m$. Both are antisymmetric in the labels, so the exchange attracts their family singlets. For $y=2$ such states of $DS$ and $US$ lie inside the band of the 48. The one of $QS$ lies inside the gap, $0.013\thinspace m$ above the top of the 48. The gap exists for spin zero and the lowest colour charges.

## 6. The same labels as Goldstone bosons

If the ten constituents have small masses, all pairs are Goldstone bosons of $SU(60)\to Sp(60)$ with

$$
 M^2=c\thinspace\big(\alpha_sC_2+\alpha_2T(T+1)+\alpha'Y^2\big)+B\thinspace(m_a+m_b) .                                       \tag{7}
$$

With another mass for $S$ the number of $S$ sorts them into three equally spaced levels, and the four families are the middle one. A gauged $SU(2)_F$ would add $2c\alpha_F$ to the triplet. Since $c$ is positive, no gauged family force puts the triplet lowest. For heavy constituents the scalars of (1) do it. For all masses

$$
 2M^2(\tilde q)-M^2(\tilde u^c)-M^2(\tilde d^c)=2M^2(\tilde\ell)-M^2(\tilde e^c)-M^2(\tilde\nu^c) .                                     \tag{8}
$$

This is the sum rule $\operatorname{Tr}(B-L)M^2=0$ of general gauge mediation ([Meade, Seiberg and Shih 2008](https://arxiv.org/abs/0801.3278)), extended by the right-handed sneutrino. The reason is the same: the gauge part is linear in the Casimir operators.

## 7. What this gives for the issue

| Question of the issue | Answer |
|:--|:--|
| A law with fewer inputs for the band | One mass, one coupling and three scalars put the 48 with their weak charges below one gap, for spin zero and the lowest colour charges. Three pairs $SS$ and four neutral mesons are there as well. |
| Are the six on the other side? | Yes. They do not contain $S$, and the exchange that lowers the others needs one $S$. |
| What the six are | Heavy weak singlets, three of the forty pairs above the gap. Relation (6) ties their energy to the pairs below. |

**The issue stays open.** It asks about the 54 pairs of the five flavours. The ten labels here contain the 48 and the six among other pairs. The [earlier note](FULL-BAND.md) has exactly the 54, without weak charges and without a gap at the six. Missing is one law whose light side is the 48 with their weak charges and nothing else, or a proof that there is none.

**Inputs.** Two families and two copies, with one family group for both. The charges. One mass, one coupling $y$ above the bound (4), the three scalars, and the symmetry that counts $S$. The type-blind binding.

**Limits.**

* The constituents $F$ decay into $S$ and a scalar unless the scalar is heavier than $m_F-m_S$, which is $0.07\thinspace m$ to $0.09\thinspace m$ at $y=2$. The inverse size of a pair is $0.22\thinspace m$. So the scalars have a window.
* Colour has a Landau pole a few times above $m$, as in the note on issue 13. The law is an effective theory.
* The origin of $S$, of its two copies and of the scalars is open. So are the fermionic partners.

## 8. Novelty

| Result | Novelty judgment |
|:--|:--|
| Attraction of the symmetric family channel by one scalar | From the [note on issue 13](THREE-PAIR-FAMILIES.md). |
| The charges of one family as a product with a down-type triplet | **Known group theory** of $E_6$. |
| Proposition 1, the law (1) and the two sides of the gap | **New here to our knowledge.** Elementary methods. **No search** of the literature for this law. |
| Relation (8) | Known for the scalar partners in gauge mediation. The use here is new. |

Claude Fable 5.2 refereed the note by hand and proposed the same three scalars independently. It confirmed Theorem 1 and the relations, corrected four statements of sections 3 to 6, and asked for the paragraph on the corrections. Claude Sonnet 5.6 recomputed all levels with its own program. No person has reviewed the note.
