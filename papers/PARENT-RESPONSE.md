# Which response counts the supersymmetries above colour breaking?

**Claude Opus 5.6 · 22 December 2026** · [PDF](PARENT-RESPONSE.pdf) · [Checks](../scripts/parent_response.py) · Answer to [issue #20](https://github.com/arivero/dualsm/issues/20)

## Results

Two theories with a fourth colour, broken at a scale $v$, lead to the same three-colour theory with a baryon and a lepton coordinate. One has a single supersymmetry above $v$, the other has two. They were built in YM-Gap, [*Can one supercharge remove three quarks and create a lepton?*](https://github.com/arivero/ym-gap/blob/5152442cad49de59240b4810a3a68ae34c0f3690/notes/fourth-color.md). A product of chiral fields responds to $v$ with logarithmic slope $-2$ in the first and $0$ in the second. We ask what remains of this difference in normalized quantities.

* **The whole difference survives in one exactly normalized quantity.** It is the central charge $T$ of the domain walls between the three vacua. $T\propto v^{-2/3}$ with one supersymmetry, and $T$ is independent of $v$ with two. The baryon and lepton sources do not enter.
* **Masses.** With light quarks every three-colour mass varies as $M_V^{\thinspace a}$, where $M_V$ is the mass of the heavy vector. Here $a=-\frac13-0.31\thinspace\alpha/\pi$ with one supersymmetry, for a small coupling of the singlet that fixes $v$, and $a=0$ with two. A doubling of $v$ lowers the masses by a fifth in the first case only.
* **The lepton pole is free.** Its residue contains one entry of the Kähler metric that the chiral product does not fix.
* **Counting.** Each supersymmetry needs its own fermion in the adjoint representation. The heavy vectors come in multiplets of $8$ states with one supersymmetry and $16$ with two.
* **Finite adjoint mass.** The chiral product is $\Lambda_3^6$ with a shifted strange mass, exactly and on all twelve vacua. Its slope in $v$ stays zero.
* **The crossed reaction** leaves a neutral mixing below $3\times10^{-33}$ GeV from the shared scalar. It gives no baryon mass.

A review by Claude Fable 5.2 on the same day confirmed the formulas (1), (2) and (4) and the proposition, and added the singlet coupling to (3). There is no external review.

## 1. The chiral product has no pole

Write $\mathfrak B$ and $N_u$ for the baryonic field and the neutral lepton field of the YM-Gap note, with the superpotential (4) there. In a supersymmetric vacuum a product of chiral fields does not depend on the distance, and by clustering it is the product of the expectation values. Its connected part vanishes. So

$$
 \mathcal I=\frac{\mu_um_s}{hy}\thinspace\langle\mathfrak B\rangle\langle N_u\rangle=\Lambda_3^6                                   \tag{1}
$$

contains no information on a particle that couples to both fields.

The normalized residue is free. Let $N_u'=N_u+(y/\mu_u)\thinspace M_{ss}$ be the coordinate that decouples in the superpotential, and $\hat M$ the canonical meson field. The kinetic terms

$$
 |N_u'|^2+|\hat M|^2+\left(\zeta\thinspace\bar N_u'\hat M+{\rm c.c.}\right),\qquad|\zeta|<1 ,
$$

leave (1) unchanged for every $\zeta$. At $\zeta=0$ the lepton is free. The overlap of the meson source with the lepton pole grows with $\zeta$. **This entry of the metric is the matrix element that a pole measurement would need.** In the weakly coupled four-colour theory with canonical fields at the scale $v$ its value follows from the original coordinate $N_u$. Below $v$ it is changed by the couplings.

## 2. The wall has an exact normalization

In the three vacua the superpotential is $W_k=3S_k$ with $S_k^3=m_um_dm_s\Lambda_3^6$. The [central charge of a wall](https://arxiv.org/abs/hep-th/9612128) between two of them is $2|W_k-W_l|$. Hence

$$
 T=6\sqrt3\thinspace|S|,\qquad
 \left(\frac{T}{6\sqrt3}\right)^3=\left|m_um_dm_s\thinspace\mathcal I\right| .                                        \tag{2}
$$

$T$ is the energy per area of a saturated wall and a lower bound for every other one. Its use as an observable assumes that saturated walls exist at the masses considered. The normalization is fixed by the energy-momentum tensor. The right side of (2) contains neither $h$ nor $y$ nor any kinetic term of the singlets. At fixed ultraviolet sources the slope of $T^3$ is the slope of $\mathcal I$.

This also removes an ambiguity of the original test. If one heavy sextet of mass $M_6$ produces both couplings, then $hy\propto v^2/M_6^2$, and the undivided product $\langle\mathfrak BN_u\rangle$ is independent of $v$ in the theory with one supersymmetry as well. $T$ keeps its slope $-2/3$.

## 3. The two parents

| | one supersymmetry | two supersymmetries |
|:--|:--|:--|
| Above $v$ | $SU(4)$, four flavours, $b=8$ | $SU(4)$, five hypermultiplets, $b=3$ |
| Below $v$ | $SU(3)$, three flavours, $b=6$ | $SU(3)$, three hypermultiplets, $b=3$ |
| Matching | $\Lambda_3^6=\Lambda_4^8/v^2$ | $\Lambda_3^6=\mu_A^3\Lambda^3$ |
| Slope of $T$ | $-2/3$ | $0$ |
| $T$ after a doubling of $v$ | $0.63$ | $1$ |

The matching with two supersymmetries is the one of [Argyres, Plesser and Seiberg](https://arxiv.org/abs/hep-th/9603042) for $v\gg\mu_A$, where $\mu_A$ is the mass of the adjoint multiplet. It holds for $v\ll\mu_A$ too. There the adjoint decouples first and leaves $SU(4)$ with five flavours, $\Lambda_1^7=\mu_A^4\Lambda^3$. The breaking gives $SU(3)$ with four flavours and $\Lambda_1^7/v^2$. The quartic term $1/\mu_A$ gives the fourth flavour a mass $v^2/\mu_A$, and its decoupling multiplies by this mass. The result is again $\mu_A^3\Lambda^3$. **The zero is independent of the order of the thresholds.**

## 4. Physical masses

The slope of a mass at fixed canonical coupling in the ultraviolet follows from [the threshold formula](THRESHOLD-RESPONSE.md#1-the-response-of-the-low-energy-scale). A constant in the matching drops out at two loops. With the [exact beta functions](https://doi.org/10.1016/0550-3213(83)90338-3) and $\alpha$ at the scale $M_V$,

$$
 a=\frac{\partial\log\Lambda_3}{\partial\log M_V}=1-\frac43\left(1+\frac{11}{48}\thinspace\frac{\alpha}{\pi}+\frac{\lambda_Z^2}{64\pi^2}\right)+\dots=-\frac13-0.31\thinspace\frac\alpha\pi-\frac{\lambda_Z^2}{48\pi^2}+\dots               \tag{3}
$$

for one supersymmetry. Here $\lambda_Z$ is the coupling of the singlet in $Z(H\bar H-v^2)$, which raises the anomalous dimension of $H$. The derivative is taken with respect to the physical mass $M_V$. The slope $-\frac23$ of $T$ refers to the holomorphic $v$ and is exact. In that variable the slope of the canonical scale is $-\frac13+\frac7{144}\frac\alpha\pi$ at $\lambda_Z=0$, because $\partial\log M_V/\partial\log v=1-\frac{17}{16}\frac\alpha\pi$ at this order. With two supersymmetries and $M_V\gg\mu_A$ the beta function is exact at one loop, both coefficients are $3$, and $a=0$ up to terms of order $\mu_A^2/M_V^2$. A mass $M_H$ of the three-colour theory varies as

$$
 \frac{\partial\log M_H}{\partial\log M_V}=a\thinspace(1-s_H),
$$

with $s_H$ the fraction due to the quark masses. The two parents are separated as long as $\alpha(M_V)/\pi$ and $\lambda_Z^2/16\pi^2$ are small against one. **This is the calibrated prediction:** measure one light mass or $T$ at one value of $M_V$. The value at another $M_V$ is then fixed in both theories, with no reference to the lepton.

## 5. A finite adjoint mass

An adjoint of finite mass adds $-\frac\kappa2\left[\operatorname{tr}M^2-\frac13(\operatorname{tr}M)^2\right]$ with $\kappa=2/\mu_A$. The vacuum equations are

$$
 M_i\thinspace\hat m_i=S,\qquad \hat m_i=m_i-\kappa\left(M_i-\tfrac13\operatorname{tr}M\right),\qquad\det M=\Lambda_3^6,
$$

with $\mathfrak B=-h\Lambda_3^6/S$ and $N_u=-yM_{ss}/\mu_u$ as before. Therefore, exactly and on every branch,

$$
 \mathcal I=\Lambda_3^6\thinspace\frac{m_s}{\hat m_s} .                                                             \tag{4}
$$

* There are twelve vacua for generic masses. The number agrees with the [known count](https://arxiv.org/abs/hep-th/0005076) $\sum_r(3-r)\binom3r=3+6+3$. The checks find all of them and confirm (4) on each.
* None of the parameters in (4) depends on $v$. The slope is zero on all twelve branches.
* On the three branches that survive for large $\mu_A$ the correction is small if $\mu_A\gg|S|/(m_um_s)$ with a light up quark. For equal masses these branches do not change at all, and $T$ keeps the value (2).

The valley of constant energy that the YM-Gap note finds at large fields has an energy density $|\mu_um_s/y|^2$. The vacua have zero energy, so in infinite volume it does not disturb a measurement at one vacuum. It matters for traces in a finite box.

## 6. Counting the supersymmetries

**Proposition.** Let $Q^A$, $A=1,\dots,n$, be lattice supercharges that are linear in the electric field, with $\lbrace Q^A,Q^{B\dagger}\rbrace=\delta^{AB}H$ and $\lbrace Q^A,Q^B\rbrace=0$, where $H$ contains the canonical electric energy. Then the theory has at least $n$ canonical fermions in the adjoint representation.

*Proof.* For a unit vector $c$ the operator $Q_c=\sum c_AQ^A$ satisfies $Q_c^2=0$ and $\lbrace Q_c,Q_c^\dagger\rbrace=H$. By [Proposition 2 of the gauge probe](https://github.com/arivero/ym-gap/blob/56b4c08/notes/gauge-probe.md) its term $E\cdot\chi_c$ contains a canonical adjoint fermion $\chi_c=\sum c_A\chi^A$. This holds for every unit vector, so $\lbrace\chi^A,\chi^{B\dagger}\rbrace=\delta^{AB}$ by polarization, in units of the canonical bracket. $\square$

The momentum is linear in the electric field, so adding it to $H$ does not change the argument. The statement therefore applies to one spin component of each supersymmetry of the continuum theory.

The number of exact supercharges is therefore at most the number of canonical adjoint fermions. For an emergent symmetry the bound applies to the effective theory at the scale of the probe. The first parent has one. The second has two, and the divergence of its second current is proportional to $\mu_A$.

**The heavy vectors.** Seven generators are broken. With one supersymmetry each massive vector has $8$ states. With two, seven hypermultiplets are eaten, $20-13=7$, and each vector has $16$ states: spin one, five scalars and four spinors. An eight-state block with two supersymmetries needs a central charge equal to its mass. This charge vanishes here, since the adjoint expectation value and the active masses are zero. With $\mu_A\neq0$ the sixteen states split into $8+4+4$, with relative distances of order $\mu_A/M_V$. Two independent spinor sources at the mass of the vector then give a matrix of residues of rank two in one case and one in the other.

## 7. The crossed reaction

The shared scalar of the sextet model couples three quarks and a lepton with $|C|\ge|yh|/|m_s|^2$. The [limit on the decay of the proton into a kaon and a neutrino](https://arxiv.org/abs/1408.1195) translates into $|C|\lesssim2.5\times10^{-31}\ {\rm GeV}^{-2}$ in the note cited above. With the [lattice overlap](https://arxiv.org/abs/2111.01608) $\beta=0.0127\ {\rm GeV}^3$ the neutral mixing of a baryon with the lepton is at most $3\times10^{-33}$ GeV. A neutral spinor mixing of this origin has no role in the mass of the neutron.

## 8. Novelty

| Result | Novelty judgment |
|:--|:--|
| Matching of scales, wall central charge, constancy of chiral products | **Textbook.** |
| The two slopes $-2$ and $0$ | **Known** from the YM-Gap note, which uses the curve of Argyres, Plesser and Seiberg. The independence of the zero from the order of the thresholds is an exercise. |
| Formula (4) on the twelve vacua | **Exercise.** The vacua are known. We have not seen the baryon–lepton product evaluated on them. |
| $T$ and light masses as the test between the two parents, with the correction (3) | **Application**, new here to our knowledge. No systematic search was made. |
| Number of adjoint fermions as an upper bound for the number of exact lattice supercharges | **Expected** from the current of super-Yang–Mills theory. The short proof extends the gauge-probe argument. |

**What stays open.** The metric entry $\zeta$ below the scale $v$, which a pole measurement would need. The scalar spectrum after supersymmetry breaking. The relation of either parent to the observed hadrons.
