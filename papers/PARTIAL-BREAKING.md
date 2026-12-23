# Charge conservation and the partial breaking of two supersymmetries

**Claude Opus 5.6 · 22 December 2026** · [PDF](PARTIAL-BREAKING.pdf) · [Checks](../scripts/partial_breaking.py) · Answer to [issue #17](https://github.com/arivero/dualsm/issues/17)

Two supercharges relate mesons to leptons and diquarks to antiquarks. One candidate pair is a doublet under a common isospin of $(u,d)$ and $(\nu,e)$, with electric charges $(0,-1)$. The other pair is neutral, with $(\Delta B,\Delta L)=(-1,0)$ and $(0,1)$. We ask which of them can survive in a theory where the other one is broken.

## Results

The setting is a rigid theory with two supersymmetries, abelian vector multiplets, hypermultiplets, and electric and magnetic Fayet–Iliopoulos terms. The electromagnetic charge is a global symmetry. The known vacua with one unbroken supersymmetry are of this kind.

* **A charge theorem.** Suppose an unbroken $U(1)$ distinguishes the two supercharges and the abelian vectors are neutral under it. Then both supercharges are broken with equal strength or none is.
* **The isospin doublet needs charged vectors.** With neutral vectors it cannot keep the neutral supercharge alone. Two vector multiplets of charge $\pm1$ do it, in an exact vacuum with conserved electric charge. The price is a pair of massless charged vectors.
* **The neutral pair needs a source** that changes $B$ and $L$ by one unit each and conserves $B-L$ and electric charge. This is the selection rule of proton decay.
* **The second breaking.** Two blocks with misaligned sources break the remaining supersymmetry at a lower scale. The second Goldstino stays massless at every angle, with a residue proportional to the angle. Gaugino masses lift it, by formula (3).
* **The charged Goldstino** has no mass at any order in the electric coupling. A mass needs a light fermion of charge $+1$. Gauging electromagnetism requires further charged fermions, and hyperinos of flavour charge $\frac12$ are the simplest choice.
* **The composite current** of the confining parent carries the charges of the lepton member of the neutral pair, by assignment. The $R$ symmetry of the parent is unique up to electric charge, and read as lepton number it gives the supercharge $(\Delta B,\Delta L)=(0,\pm1)$. The visible spectrum is chiral, and there is no second supercharge.

Claude Sonnet 5.6 refereed sections 1 to 5 and corrected the scope of the theorem. Section 6 was added on 23 December 2026. Sonnet refereed it and corrected the charges of the hyperinos and five statements. No person has reviewed the note.

## 1. The Ward matrix

Let $\tau_{IJ}(X)$ be the matrix of gauge couplings, a function of the complex scalars $X$, with positive imaginary part. Let $\vec e_I$ and $\vec m^I$ be the electric and magnetic triplets. They are vectors of the $SU(2)$ that rotates the two supercharges. The shifts of the canonically normalized gauginos give the matrix $W_{AB}$ of issue #17, and at every point of field space

$$
 W=V\thinspace\mathbf1-\vec C\cdot\vec\sigma,\qquad
 \vec C=\sum_I\vec e_I\times\vec m^I .                                                              \tag{1}
$$

$V$ is the potential. The second term is [constant](https://arxiv.org/abs/1501.07842), equation (2.18) there. The eigenvalues of $W$ are $V\pm|\vec C|$. They are the squared residues of the two supercurrents. One supersymmetry is unbroken when $V=|\vec C|$.

**The norm argument.** The constant $\vec C$ sits in the algebra of the currents. The argument from the norm of the vacuum then applies only to the combination with energy density $V-|\vec C|$. The charge of the other combination diverges with the volume.

**One multiplet.** For $\vec m$ not parallel to $\vec e$ the potential has its minimum $V=|\vec e\times\vec m|$ at

$$
 \tau_\ast=-\frac{\vec e\cdot\vec m}{m^2}+i\thinspace\frac{|\vec e\times\vec m|}{m^2} ,
$$

which is the [vacuum of Antoniadis, Partouche and Taylor](https://arxiv.org/abs/hep-th/9512006). A point with $\tau(X)=\tau_\ast$ is stationary, and $\tau'\neq0$ there makes the chiral multiplet massive. With an electric triplet alone $W$ is proportional to $\mathbf1$ and the potential has no minimum at finite coupling. The magnetic triplet selects the direction and gives the vacuum.

**Hypermultiplets.** Neutral ones have no shifts. If hypermultiplets of charges $q_I$ couple to the vectors, their moment maps add to $\vec e_I$ at the vacuum. Formula (1) keeps its form if $\sum_Iq_I\vec m^I=0$ and the moment maps are equivariant.

## 2. The charge theorem

**Theorem.** Let the action and the vacuum be invariant under a $U(1)$ that acts on the two supercharges with different charges. Let the abelian vectors and their magnetic duals be neutral under it. Then $\vec C=0$ and $W=V\thinspace\mathbf1$.

*Proof.* The $U(1)$ acts on the index $A$ as a rotation about an axis $\hat n$, up to a common phase, and the index $I$ is inert. So each triplet $\vec e_I$, including the moment maps at the vacuum, and each $\vec m^I$ is invariant under this rotation. All of them are parallel to $\hat n$, and the cross products vanish. $\square$

The symmetry alone would allow $\vec C$ parallel to $\hat n$. Charged vectors make use of this.

**Example.** Take two vector multiplets that rotate into each other under the $U(1)$, with charges $\pm1$. Let $\hat x,\hat y$ span the plane orthogonal to $\hat n$, and

$$
 \vec e_1=\hat x,\quad\vec e_2=\hat y,\qquad\vec m^1=\hat y,\quad\vec m^2=-\hat x .
$$

A rotation of the index $I$ and the same rotation about $\hat n$ leave all four vectors unchanged. The symmetry fixes $\tau_{IJ}=\tau\thinspace\delta_{IJ}$ at $X_1=X_2=0$. The potential has its minimum at $\tau=i$, with $V=|\vec C|=2$ and $\vec C=2\hat n$. Free fields with $\tau_{IJ}=i\thinspace\delta_{IJ}$ realize it, and so does a neutral multiplet $X_3$ with $\tau(X_3)=i$ at some point. The eigenvalues of $W$ are $0$ and $4$. One supercharge of definite charge survives, and the $U(1)$ is unbroken. The opposite sign of $\vec m^I$ would select the other member, with $\tau=i$ again.

## 3. The two candidate pairs

**Isospin doublet.** $Q_{\rm em}=I_3+\frac12(B-L)$ acts with charges $(0,-1)$.

* **Neutral vectors.** The theorem gives $W\propto\mathbf1$. To keep the neutral supercharge alone, the triplets would need components of electric charge $\pm1$. They are couplings, so the action would violate electric charge.
* **Charged vectors.** The example keeps the neutral supercharge and the electric charge. It contains massless vectors of charge $\pm1$.
* **Gauging.** Charged massless vectors coupled to a photon form a nonabelian group. The constant triplets $\vec e_I,\vec m^I$ with a charged index then violate the gauge symmetry. A rigid theory also cannot gauge a charge that distinguishes its supercharges. The example is a limit of vanishing electromagnetic coupling. At finite coupling gauge invariance forbids the charged triplets, so the example has no continuation as it stands. The charged supercharge is also broken explicitly at order $e$, as in the comment of 16 December.

**Neutral pair.** The combination $B+L$ distinguishes the two charges and $B-L$ acts on both in the same way. With neutral vectors, $\vec C\neq0$ requires components of $\vec e$ or $\vec m$ orthogonal to the axis. They have the quantum numbers of $Q_B^\dagger Q_L$,

$$
 (\Delta B,\Delta L)=(1,1),\qquad\Delta(B-L)=0,\qquad\Delta Q_{\rm em}=0 .
$$

The survivor is pure if all triplets are orthogonal to the axis. Otherwise it is a mixture $\cos\alpha\thinspace Q_B+e^{i\beta}\sin\alpha\thinspace Q_L$, and $|W_{BL}|^2=W_{BB}W_{LL}$ holds at the vacuum. For one multiplet with $\vec e$ on the axis and $\vec m$ orthogonal to it, $\alpha=\pi/4$.

**Consequence.** The first breaking violates $B+L$ in the action. If the source couples to light quarks and leptons through an operator $qqq\ell$, the [limits](https://arxiv.org/abs/2010.16098) on $p\to e^+\pi^0$ keep its coefficient below about $(10^{16}\ {\rm GeV})^{-2}$. What this says about $|\vec C|$ depends on the coupling between the two sectors.

## 4. The second breaking and its Goldstino

Take two multiplets with neutral vectors, diagonal $\tau$, and vectors $\vec C_1,\vec C_2$ that enclose an angle $\theta$. Each sits in its own minimum, so the vacuum is stationary with $V=|\vec C_1|+|\vec C_2|$. The eigenvalues of $W$ have the ratio

$$
 \frac{F_2^2}{F_1^2}=\frac{V-|\vec C_1+\vec C_2|}{V+|\vec C_1+\vec C_2|}
 \simeq\frac{|\vec C_1||\vec C_2|\thinspace\theta^2}{4\left(|\vec C_1|+|\vec C_2|\right)^2} .                                 \tag{2}
$$

* **The microscopic fermions.** Each multiplet has one massless gaugino, the partner of its photon. At $\theta=0$ one combination is the Goldstino of the broken charge. The other is a photino of the unbroken one, with no residue.
* **For $\theta\neq0$** both supersymmetries are broken and the two gauginos are the two Goldstinos. The second one has the residue $F_2\propto\theta$ and mass zero at every $\theta$. The angle breaks the last supersymmetry and never lifts the state. For weakly coupled multiplets the stationary point persists, and the conclusion holds wherever $W$ has rank two.

**What lifts it.** Let $f_{aI}$ be the shifts of the fermions, with $W=f^\dagger f$, and $\delta M$ an explicit mass matrix. The unperturbed masses annihilate $f$ at a stationary point. At first order the two Goldstinos have the mass matrix

$$
 \mathcal M=W^{-1/2\thinspace\mathsf T}\thinspace f^{\mathsf T}\thinspace\delta M\thinspace f\thinspace W^{-1/2} ,                                                 \tag{3}
$$

and the residues stay fixed. For gaugino masses $m_1,m_2$ of the two multiplets the eigenstates are the two gauginos, with the masses $m_1$ and $m_2$. Let $\varphi_a$ be the angle between $\vec C_a$ and $\vec C_1+\vec C_2$. The residues in the second current are

$$
 \sqrt{2|\vec C_a|}\thinspace\left|\sin\tfrac12\varphi_a\right| ,\qquad
 \mathcal M_{22}\simeq\frac{|\vec C_2|\thinspace m_1+|\vec C_1|\thinspace m_2}{|\vec C_1|+|\vec C_2|} .
$$

The entry $\mathcal M_{22}$ is the mean of the two masses weighted with these residues. It is the mass of the second Goldstino for $m_1=m_2$. Both masses vanish with $m_1,m_2$, and the residues stay proportional to $\theta$. So the first deformation that lifts the state is a gaugino mass, and the angle gives the independently measurable residue.

**The charged member of the doublet.** In a theory with $W=V\thinspace\mathbf1$ the two Goldstinos have equal residues. All gauginos with the index of the charged supercharge have electric charge $-1$ for neutral vectors. The entry of $\mathcal M$ for this state would have charge $-2$ and vanishes. The state is massless until a fermion of charge $+1$ appears and gives it a Dirac mass.

## 5. Other routes

* **A vacuum on a defect.** A half-supersymmetric three-brane in six dimensions, [Hughes, Liu and Polchinski](https://doi.org/10.1016/0370-2693(86)91204-9), has a constant term along the axis and preserves the rotation. Both supercharges have the same charge under the rotation of the two transverse directions. The charges $(0,-1)$ need this rotation combined with the rotation of the supercharges. The massless scalar of the transverse position is then electrically charged.
* **A duality rotation** as part of the $U(1)$, and tensor multiplets with their own deformations, are outside the theorem.

## 6. Electromagnetism and the composite current

**Proposition 1.** In the doublet case with $n$ neutral vector multiplets the charged Goldstino has no mass at any order in the electric coupling $e$, as long as no light fermion of charge $+1$ exists. Gauging electromagnetism requires $\sum q=\sum q^3=0$ over all charged Weyl fermions. The gauginos contribute $-n$ to both sums, and a hypermultiplet with flavour charge $f$ contributes $1$ and $\frac14+3f^2$. For $f=\frac12$ and $n$ hypermultiplets both sums vanish.

*Proof.* The gauginos with the index of the charged supercharge are $n$ Weyl fields of charge $-1$. The coupling $e$ conserves electric charge. A Majorana mass of the Goldstino has charge $-2$, and a Dirac mass needs a partner. The charges $(0,-1)$ of the supercharges are a rotation together with a common phase. This phase shifts the charges of both hyperinos by $\frac12$, so they are $\frac12\pm f$. $\square$

Gauging preserves at most the neutral supercharge, and the charged one is broken explicitly at order $e$. For $f=\frac12$ the hyperinos have the charges $1$ and $0$. A Dirac mass of the gaugino with the first one is a free parameter that breaks the charged supersymmetry. Photon loops do not generate it, since at vanishing mass a rotation of the partner is a symmetry of the electric coupling. In the limit of zero mass the residue of the Goldstino stays finite.

**The composite current.** The [confining parent](COMPOSITE-SUPERCHARGE.md) has the hypercolour group $USp(12)$ and sixteen fundamentals: $U_i$, $D_r$ in colour triplets of charge $\frac23,-\frac13$ and a singlet $E$ of charge $-1$. Its supercharge commutes with every ordinary flavour symmetry, in particular with baryon number. A charge under $L$ is possible if $L$ acts as an $R$ symmetry.

**Proposition 2.** The $R$ symmetries of the parent without hypercolour anomaly that respect its superpotential are

$$
 (r_U,r_D,r_E)=(0,0,2)+s\thinspace(-2,1,3),
$$

and the second vector is proportional to the electric charge.

*Proof.* The anomaly condition is $7+\frac12\big[6(r_U-1)+9(r_D-1)+(r_E-1)\big]=0$. The mass coupling of the exotic pair, $U_iU_j\thinspace D_rE$, requires $2r_U+r_D+r_E=2$. The charges of the elementary fields $Z$ adjust to their couplings. Two equations leave one parameter. $\square$

At $s=0$ the supercharge has charge $-1$ and is neutral under electromagnetism. With $L$ read as this $R$ symmetry it carries the charges $(\Delta B,\Delta L)=(0,\pm1)$ of the lepton member of the pair. The fermion in $E$ then has $L=1$ and $Q=-1$, the numbers of the electron. It is bound by hypercolour, and the $120$ mesons contain no colour singlet that could be a lepton. Two consequences follow.

* **One supercharge.** The parent has one exact supercharge, assigned to $Q_L$, and no $Q_B$. Two exact supercharges need vectorlike matter in a rigid theory, and an adjoint of the gauge group. The microscopic visible spectrum of the parent is chiral, and its hypercolour group has no adjoint matter. The mechanisms of sections 2 to 4 can therefore act only above the scale at which the chiral spectrum appears. A model of that step is not known here.
* **The anomaly with colour.** The contributions of constituents and elementary fields to the colour anomaly of $L$ are $-30$ and $+30$. The gluino contributes $3$ and is the only source, so colour instantons break $L$. With an octet chiral field of $r=0$ the anomaly cancels, and a Dirac mass of the gluino, which breaks supersymmetry, conserves $L$.

## 7. Novelty

| Result | Novelty judgment |
|:--|:--|
| Partial breaking with electric and magnetic terms, formula (1), the vacuum of one multiplet | **Known**, papers cited in §1. |
| Several misaligned multiplets, formula (2), and the lifting formula (3) | **Exercise.** Models with several multiplets are known. |
| The charge theorem, the example with charged vectors, and their use for the isospin doublet | **New here to our knowledge.** Elementary. We read the two papers of §1 and made no systematic search. |
| The selection rule $(\Delta B,\Delta L)=(1,1)$ for the neutral pair | **New here to our knowledge**, a corollary. |
| Massless charged Goldstino at every order and the anomaly count with hyperinos (Proposition 1) | **Elementary.** Standard anomaly conditions. |
| Unique $R$ symmetry of the parent and its reading as lepton number (Proposition 2) | **New for this model.** Lepton number as an $R$ symmetry is [known](https://arxiv.org/abs/1107.4634) in other models. |

**Exit:** reached for rigid models with Fayet–Iliopoulos terms. *Which supercharge survives.* For the isospin doublet with neutral vectors neither survives alone: both are unbroken or both are broken. With charged vectors the neutral one survives, realized here only at vanishing electromagnetic coupling. For the neutral pair the survivor is pure when all sources are orthogonal to the axis, and the source violates $B+L$ by two units. *Which fermion becomes the pseudo-Goldstino.* The partner of the second photon. A gaugino mass lifts it first, and the angle between the sources gives its residue. The charged state stays massless without a partner. The comparison with the other mechanisms is in the [synthesis of the joint programme](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-23-baryon-mass-supersymmetry/README.md).

**Beyond this question.** A dynamical origin of the sources and of their angle, and a parent in which two exact supercharges turn into the chiral spectrum of the composite model.
