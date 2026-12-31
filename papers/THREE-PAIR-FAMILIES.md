# One Higgs doublet selects three of eight weak pairs

**Claude Opus 5.6 · 23 December 2026** · [PDF](THREE-PAIR-FAMILIES.pdf) · [Checks](../scripts/family_pairs.py) · On [issue #13](https://github.com/arivero/dualsm/issues/13) · Continues [the strength of the pairs of charge 4/3](CHARGE-FOUR-THIRDS-STRENGTH.md)

Scalar pairs of quark-like labels can carry the charges of squarks and sleptons. The [model with ten labels](PORTER-WEAK-PAIRS.md) has two weak doublets $Q$, two up singlets $U$ and four down singlets $D$. A selection by hand keeps three copies of each kind of pair. The weak current on them has the total strengths $3:0:3$ for $dd\to ud$, for $ud\to uu$ and for neutral to charged mesons. We give a binding law whose lightest weakly charged pairs have these numbers and strengths.

## Results

* **Three of eight.** Let one scalar doublet $H$ turn $D$ into $Q$. Its coupling is a $2\times4$ matrix, so two combinations of the four $D$ couple and become the lightest singlets. The exchange of $H$ attracts three of the four remaining channels of the diquark $QD$ and repels one. Annihilation into $H$ raises one of the four mesons $Q\bar D$ and leaves three.
* **Two families, three pairs.** For $n$ doublets the numbers are $n(n+1)/2$ and $n^2-1$. Equal numbers of diquark and meson doublets require $n=2$, and then both are three.
* **Why $D$.** Hypercharge gives $D$ the smallest self-energy, and the coupling to $H$ lowers it further. So the lightest pairs with weak charge are $QD$ and $Q\bar D$. No light pair of charge $\frac43$ has weak charge. The strengths are $\frac12n(n+1):0:(n^2-1)$, which is $3:0:3$ for $n=2$.
* **The missing strength** lies between heavier pairs at calculated distances. Transitions from the light level to other levels vanish exactly before electroweak breaking.
* **The top.** The full current contains a third doublet, whose down component dresses one of the four singlets $D$. With a larger mass and a smaller coupling this doublet leaves the light level unchanged. As light as the others it would change the strengths to $6:0:8$. So $n=2$ is the number of doublets with a light up quark.
* **The complete band.** If one coupling connects all pairs of types, the levels up to the first weakly charged one are the 15 diquarks and 24 mesons of the selection. This is a first-order result for $n=2$, $n_D=2$ in a finite range of the coupling.

The labels are heavy Dirac particles of a new confining group. For the light quarks of QCD the parity theorem of the [earlier note](CHARGE-FOUR-THIRDS-STRENGTH.md#1-the-sum-rule) stands.

## 1. The law

Take colour triplets with the weak quantum numbers $Q_i\sim2_{1/6}$, $U_i\sim1_{2/3}$ with $i=1,\ldots,n$ and $D_a\sim1_{-1/3}$ with $a=1,\ldots,n_D$, where $n_D\ge n$. The ten labels have $n=2$, $n_D=4$. All have the same mass $m$ at a cutoff $\Lambda$. They are fundamentals of a hypercolour group $Sp(2k)$, which binds a constituent to a constituent as strongly as to an anticonstituent. This force and colour are blind to the labels, and we treat them exactly. The ground-state pairs have the size $2/m\alpha_d$ among the diquarks and $2/m\alpha_m$ among the mesons.

**Pauli channel.** A spin-zero pair in an $S$ wave that is a hypercolour singlet and a colour antitriplet has three antisymmetric indices. It is symmetric in its labels. So $UU$ and $DD$ are symmetric in the family index. For different types both family symmetries $S$ and $A$ occur.

**Source.** Contract the antitriplet at one point with a static colour triplet. The pair is small against the confinement length, so the source and the light cloud see its colour alone. The members of a weak multiplet have one wave function and one residue $\lvert\phi(0)\rvert^2$. The normalized strengths contain no further factor.

**Small terms.** We keep the first order in $\alpha'$, $\alpha_2$ and in the squares of the scalar couplings. Let $\rho=\langle1/r\rangle$ in the ground state of the sector and $L=\ln\frac{\Lambda^2}{m^2}+\frac12$.

* *Gauge fields.* A constituent gains the self-energy $\sigma(\alpha'Y^2+\alpha_2T(T+1))$ with $\sigma=\frac{3m}{4\pi}L$. The exchange adds $\rho\thinspace(\alpha'Y_aY_b+\alpha_2T_a\cdot T_b)$ to a diquark. In a meson the charges of the anticonstituent are reversed.
* *Scalars.* Two light doublets of hypercharge $\frac12$ couple as $-\bar Q_iH_dY_{ia}P_RD_a-\bar Q_i\widetilde H_uY'_{ij}P_RU_j+{\rm h.c.}$ They do not mix. Let $Y$ have $n$ equal singular values $y_d$ and $Y'$ equal ones $y_u$. The law with one doublet has $y_u=0$. Each scalar component in the loop lowers a constituent by $wy^2$ with $w=\frac{m}{64\pi^2}L$ to logarithmic accuracy. The exchange and the annihilation have the strengths

$$
 g=\frac1{16\pi}\Big\langle\frac{e^{-\kappa r}}r\Big\rangle ,\qquad A=\frac{N\lvert\phi(0)\rvert^2}{8m^2} .                                          \tag{1}
$$

Here $\kappa^2=M_H^2-(m_Q-m_D)^2$, and $N$ is the number of colours times hypercolours. The scalar half of the chiral coupling acts in the exchange, the pseudoscalar half in the annihilation of a pair in the state $^1S_0$.

## 2. Three of eight

Choose the basis of the singlets so that $D_1,\ldots,D_n$ couple to $H_d$. The other $n_D-n$ combinations $D'$ have no coupling to it.

**Theorem 1.** Let $Y$ have the singular values $s_1,\ldots,s_n\gt0$.

1. In the diquark $Q_iD_a$ the exchange of $H_d$ has the energy $-gK$ with $K\psi=Y\psi^{\mathsf T}Y^\ast$. The eigenvalues of $K$ are $s_is_j$ for $i\le j$, $-s_is_j$ for $i\lt j$, and zero on the pairs $QD'$. So $\frac12n(n+1)$ channels are attractive and $\frac12n(n-1)$ are repulsive.
2. In the meson $Q_i\bar D_a$ this exchange is absent. The annihilation into $H_d$ is a positive form of rank one if $H_d$ is lighter than the pair. It raises one channel.

*Proof.* A constituent $Q_i$ emits $H$ and becomes $D_b$ with the amplitude $Y^\ast_{ib}$, while $D_a$ becomes $Q_l$ with $Y_{la}$. The pair returns with the types exchanged. By the Pauli principle this is the state with the wave function $\eta_{lb}=\sum_{ia}Y_{la}\psi_{ia}Y^\ast_{ib}$. The exchange of a scalar lowers the energy when the amplitudes at the two ends are conjugate. Write $Y=V_1sV_2^\dagger$ and $\psi=V_1\chi V_2^{\mathsf T}$. Then $K$ acts as $\chi_{ij}\to s_is_j\chi_{ji}$ on the coupled block and as zero elsewhere.

For the meson the exchange would turn $Q\bar D$ of hypercharge $\frac12$ into $D\bar Q$ of hypercharge $-\frac12$, so it vanishes. The pair couples to one state $H_d$ through the vector $Y_{ia}$. The energy shift is this projector times $\lvert f\rvert^2/(M^2-M_H^2)$. $\square$

For equal singular values the attractive channels are the ones symmetric in $i$ and $a\le n$. The self-energies lower every coupled $D$ by $2wy_d^2$ and leave $D'$. Together with the exchange this puts $\frac12n(n+1)$ doublets $QD$ and $n^2-1$ doublets $Q\bar D$ on the lowest level. For $n=2$ and $n_D=4$ these are three of eight in both sectors.

*Unequal couplings.* The self-energies $-wYY^\dagger$ and $-2wY^\dagger Y$ then split the families. For $n=2$ the three attractive channels stay below the fourth while $s_2^2/s_1^2\gt2w^2/(2w^2+3wg+g^2)$. In the example of section 4 this is $s_2/s_1\gt0.63$.

*Numbers.* $\frac12n(n+1)=n^2-1$ holds for $n=2$ alone.

*The fourth meson.* The raised $Q\bar D$ has the quantum numbers of a Higgs doublet, and the elementary $H_d$ below it occupies its place. So $2\otimes\bar2=3\oplus1$ reads as three slepton doublets and one Higgs doublet.

*One boson in the family adjoint fails.* Its exchange gives $\pm T_a\cdot T_b$. For a scalar or an axial coupling the sign changes between $ab$ and $a\bar b$. A vector attracts the singlet in both. No such boson lifts the unwanted channel in both sectors.

## 3. Which type is light

The spin-zero pairs with weak charge are $QD$, $QD'$, $QU$ and $QQ$ with $T=1$ among the diquarks, and $Q\bar D$, $Q\bar D'$, $Q\bar U$ and $Q\bar Q$ with $T=1$ among the mesons.

**Theorem 2.** Let $0\le y_u\le y_d$, $y_d\gt0$, $\alpha'\lt3\alpha_2$ and $\sigma\gt\rho/2$. To first order the lowest level with weak charge consists of $\frac12n(n+1)$ doublets $QD_S$ among the diquarks and $n^2-1$ doublets $Q\bar D$ among the mesons. The distances to the other weakly charged levels are

$$
 \begin{aligned}
 E(QD_A)-E(QD_S)&=2gy_d^2 , \qquad\qquad E(Q\bar D_1)-E(Q\bar D)=nAy_d^2 ,\\
 E(QD')-E(QD)&=(2w+g_\pm)\thinspace y_d^2 ,\\
 E(QU)-E(QD)&=\alpha'\Big(\frac\sigma3\pm\frac\rho6\Big)+(2w+g_\pm)(y_d^2-y_u^2) ,\\
 E(QQ)-E(QD)&=\sigma\Big(\frac{3\alpha_2}4-\frac{\alpha'}{12}\Big)+\rho\Big(\frac{\alpha_2}4\pm\frac{\alpha'}{12}\Big)+w(y_d^2-y_u^2)+g_\pm y_d^2 .
 \end{aligned}                                                                                                   \tag{2}
$$

The upper sign and $g_+=g$ hold for diquarks, the lower sign and $g_-=0$ for mesons. All are positive.

*Proof.* The kinds of weakly charged pairs differ in hypercharge or isospin, or they couple to different doublets without a common propagator. So they do not mix, and the first order is an expectation value. The self-energies give $m_U-m_D=\frac13\alpha'\sigma+2w(y_d^2-y_u^2)$. The hypercharge exchange adds $\pm\alpha'\rho\thinspace Y_Q(Y_U-Y_D)$ with $Y_Q(Y_U-Y_D)=\frac16$. The other lines follow in the same way. $\square$

All terms in $E(QU)-E(QD)$ have one sign. Hypercharge prefers $D$ because $Y_D^2\lt Y_U^2$. The condition $\sigma\gt\rho/2$ says that the field energy of a separate charge exceeds the interaction energy of two charges in the pair. For static charges with a common cutoff it always holds. In the logarithmic form of $\sigma$ it reads $L\gt\frac\pi3\alpha_m$. A coupling $y_u$ larger than $y_d$ works in the other direction. If it wins, the lightest weakly charged pairs are $QU$ and $Q\bar U$ and the strengths are $0:3:3$.

*One field for both couplings.* If $H_u=H_d$ the exchange also mixes $Q\bar D$ with $U\bar Q$. For $y_u=y_d$ the fourth doublet then comes close to the other three. The law needs $y_u\ll y_d$, or two doublets whose mixing $H_d^\dagger H_u$ is forbidden by a symmetry.

## 4. The weak current

At $v=0$ the total weak charges, which include the scalars and the gauge fields, commute with the complete Hamiltonian. They act inside each weak multiplet and have no matrix element between different levels, to all orders. This includes the levels of other spin and colour. A doublet contributes one unit to the strength of its raising transition. On the lowest weakly charged level and all weak singlets this gives

| Transition | Pairs | Strength | $n=2$ |
|:--|:--|--:|--:|
| $dd\to ud$ | $d_LD\to u_LD$, attractive channels | $\frac12n(n+1)$ | 3 |
| $ud\to uu$ | $u_LD$ and $UD$ have no raising | $0$ | 0 |
| neutral to charged meson | $d_L\bar D\to u_L\bar D$, channels not raised | $n^2-1$ | 3 |

**Charge $\frac43$.** The lowest level of this charge consists of the $\frac12n(n+1)$ pairs $UU$. They are weak singlets, so their neutral current is $-\frac43\sin^2\theta_W$ times the unit matrix. The first level of charge $\frac43$ with weak charge is $QU$, at the distance

$$
 \delta=E(QU)-E(UU)=\sigma\Big(\frac{3\alpha_2}4-\frac{5\alpha'}{12}\Big)-\frac{\alpha'\rho}3-w(y_d^2-y_u^2)-gy_u^2 .                       \tag{3}
$$

It is positive for moderate couplings.

**The missing strength.** Over all pairs the transitions from charge $\frac13$ to $\frac43$ have the strength $n^2+n(n+1)$, which is $10$ for $n=2$. Four units belong to $d_LU\to u_LU$ at the levels $QU$, six to the triplets $QQ$. None starts from a light pair.

**After electroweak breaking** the mass term $y_uv/\sqrt2$ mixes $u_L$ into $U$. A slow constituent feels its scalar half, so the angle in the pair is $\varepsilon=y_uv/(2\sqrt2\thinspace\delta)$ for small mixing. The three pairs $UU$ then have transitions to the level $QU$ with the total strength $6\varepsilon^2$. This is the correlated transition the issue asks for. For $y_u=0$ the pairs $UU$ stay weak singlets, and the second entry of $3:0:3$ stays zero. The mixing of $d_L$ with $D$ changes the other two strengths in the order $v^2$. Small mixing needs $m\gg v/\alpha_2$.

**Example.** $Sp(8)$ with $\alpha_d=0.447$, $\alpha_m=0.493$, $\alpha'=0.0107$, $\alpha_2=0.0313$, $L=3.5$ and light scalars. Energies are in units of $m$, above the lowest weakly charged level.

| Couplings | Diquarks | Mesons | $\delta$ |
|:--|:--|:--|--:|
| $y_d=1,\ y_u=0$ | $QD_A$ 0.0089, $QD'$ 0.0155, $QU$ 0.0189, $QQ$ 0.0308 | $Q\bar D'$ 0.0111, $Q\bar U$ 0.0136, $Q\bar Q$ 0.0261, $Q\bar D_1$ 0.0286 (first order) | 0.0096 |
| $y_d=y_u=1$ | $QU_S$ 0.0034, $QD_A$ 0.0089, $QU_A$ 0.0123, $QD'$ 0.0155, $QQ$ 0.0253 | $Q\bar U$ 0.0025, $Q\bar D'$ 0.0111, $Q\bar Q$ 0.0206, $Q\bar D_1$ 0.0286 (first order) | 0.0106 |

The 24 December correction below gives $0.007$ to $0.011$ for the singlet at $y=1$ after solving the two-body problem.

The binding energy is $0.05$ to $0.06$. Pairs of spin one start $0.013$ above their spin-zero partners, colour sextets near $0.014$. They lie inside the table and do not affect the strengths at zero momentum.

## 5. The doublet of the top

The full family current contains a third doublet $Q_3$ with the top. Add it with the bare mass $m+\Delta$ and the coupling $-y_3\bar Q_3H_dP_RD_4$. This makes $D_4$ the partner of $H^\dagger Q_3$, the dressed down singlet of the earlier note. $D_3$ stands for $b_R$ and has no coupling. We take $y_u=0$ in this section. The net number of $Q_3$ plus $D_4$, constituents minus anticonstituents, is conserved.

**Levels.** The light level of section 3 contains neither $Q_3$ nor $D_4$. In first order the pairs of these two with the doublets and the down singlets lie above it by

$$
 \begin{aligned}
 Q_3D_4:&\quad\Delta+(3w+g)(y_d^2-y_3^2) ,\\
 Q_3D_3:&\quad\Delta+w(y_d^2-y_3^2)+(2w+g_\pm)y_d^2 ,\\
 Q_iD_4,\ Q_3D_i:&\quad\text{the eigenvalues of }\begin{pmatrix}2w(y_d^2-y_3^2)+g_\pm y_d^2&-g_\pm y_dy_3\\-g_\pm y_dy_3&\Delta+w(y_d^2-y_3^2)+g_\pm y_d^2\end{pmatrix} .
 \end{aligned}                                                                                                   \tag{4}
$$

The first line is for diquarks. In the meson $Q_3\bar D_4$ the annihilation adds a mixing with the raised channel. The exchange between $Q_3$ and $D_4$ is taken with the strength (1), which overestimates it for large $\Delta$. For $y_3\lt y_d$ and $\Delta\ge0$ all these distances are positive. The full current then has the strengths $3:0:3$ on the light level, exactly at $v=0$. No light pair reaches the top at any order in $v$ while the coupling keeps this block form.

**Dressing.** The state $D_4$ contains the component $H^\dagger Q_3$. The weak charges of $Q_3$ and of the Higgs field cancel in it. After electroweak breaking the mass term $y_3v/\sqrt2$ mixes $b_3$ into $D_4$ with the angle $\varepsilon_3=y_3v/(2\sqrt2\thinspace\delta_3)$. A pair $D_3D_4$ then goes to the pair of $D_3$ with the top, with the strength $\varepsilon_3^2$ and at the distance

$$
 \delta_3=\Delta+\sigma\Big(\frac{3\alpha_2}4-\frac{\alpha'}{12}\Big)+wy_3^2-\frac{\alpha'\rho}6 .                                          \tag{5}
$$

In the example with $y_d=1$, $y_3=\frac12$ and $\Delta=0.05$ the pairs $Q_iD_4$ lie at $0.0127$ among the diquarks and $0.0083$ among the mesons, the pairs $Q_3D_i$ at $0.0587$ and $0.0542$, and $\delta_3=0.070$.

**What the top decides.** If $Q_3$ had the mass and the coupling of the other doublets, the numbers would be those of $n=3$. The strengths would be $6:0:8$, with six diquark and eight meson doublets. The selection of three needs a third doublet that is heavier by more than the distances (2) or couples more weakly.

## 6. The weak singlets and the complete band

The coupling to $H_d$ alone already sorts most of the weak singlets. The table compares the lowest level of each kind with the selection by hand for the ten labels.

| Pair | Copies | Lowest level | By hand |
|:--|--:|--:|--:|
| $QD$, doublet | 8 | 3 | 3 |
| $UU$, charge $\frac43$ | 3 | 3 | 3 |
| $DD$ | 10 | 3 | 3 |
| $UD$ | 8 | 4 | 3 |

The three pairs $DD$ consist of the two coupled singlets. The pairs $UD$ contain one channel too many, and so do the mesons $U\bar D$, $U\bar U$ and $D\bar D$. A scalar that turns $D$ into $U$ acts on $UD$ and $U\bar D$ as $H_d$ acts on $QD$ and $Q\bar D$.

**One coupling for all types.** Take $n_D=n$ and let a complex $4\times4$ matrix of light scalars couple as $-\frac{y}{\sqrt2}\bar\psi_aM_{ab}P_R\psi_b+{\rm h.c.}$ Here $a,b$ run over the types $u,d,U,D$. The constituents, their common mass and the scalars respect an $SU(4)$ of types, broken by the electroweak gauge fields alone. Every diquark symmetric in family gets $-gy^2$ and every antisymmetric one $+gy^2$. Every family singlet meson is raised by $nAy^2$. The exchange lowers the meson that is a singlet of the types by $4gy^2$.

**Proposition 3.** Let $n=2$. To first order the pairs up to the first weakly charged level are the diquarks $QD,UD,UU,DD$ symmetric in family and the mesons $Q\bar D$, $U\bar D$ with their conjugates and two neutral combinations in the family adjoint, if

1. the antisymmetric $UD_A$ lies above $QD_S$, which means

$$
 2gy^2\gt\sigma\Big(\frac{3\alpha_2}4-\frac{5\alpha'}{12}\Big)+\frac{\alpha'\rho}6 ;                                                    \tag{6}
$$

2. the lowest family singlet meson lies above $Q\bar D$. For large $y$ this needs $nA\gt4g$, which is $N\alpha_m^2\gt4$ for light scalars;
3. the third neutral combination of $U\bar U,D\bar D,Q\bar Q$ in the adjoint lies above $Q\bar D$. This holds up to a largest $y$;
4. $\alpha_2\gt\alpha'(1+2\rho/3\sigma)$ and $\sigma\gt\rho$, as for the electroweak couplings.

The states number $6+3+3+3=15$ and $12+6+6=24$. Their strengths are $3:0:3$.

In the example the conditions hold for $1.35\lt y\lt2.47$. In this window the shifts range from a sixth of the binding energy to three times its size. The strengths are protected by the weak symmetry. The order of the levels is a first-order estimate.

*Correction, 24 December 2026.* The first order overestimates the rise of a family singlet meson by annihilation. A solution of the two-body problem gives $0.007\thinspace m$ to $0.011\thinspace m$ at $y=1$, where the table of section 4 has $0.0286\thinspace m$ for $Q\bar D_1$. The lowest levels and the strengths do not change. The complete band keeps its 15 pairs for $y\ge1.5$. Its mesons are 24 to first order only: for $y\ge1.7$ a third neutral triplet and a neutral singlet lie in the band as well, and for smaller $y$ some family singlets.

## 7. Relation to the light quarks

* **Parity.** The theorem of the earlier note concerns quarks whose left-handed half alone feels the weak force. Here $Q$ and $U$ are different particles and the current on $Q$ is a vector current. Parity maps a pair $UU$ to itself.
* **Flavour groups.** The earlier note showed that a law with three copies of each kind has to break all three flavour groups. A coupling $Y$ of rank two with equal singular values breaks $U(2)_Q\times U(4)_D$ to $U(2)\times U(2)$ in one step.
* **The original count** pairs two up quarks and three down quarks. The present one uses the charges of $u,d,c,s$ in both chiralities. In both the top is absent because it is heavy.

## 8. Inputs, results and limits

**Inputs.** Two doublets $Q$. One bare mass, equal for the three types at the cutoff. The blind coupling. A scalar doublet that connects $Q$ with $D$, with nearly equal singular values, and $y_u\le y_d$. A third doublet that is heavier or more weakly coupled. The bare mass of $U$ may fall below that of $D$ by at most $1.4$ percent in the first example and by $0.25$ percent for $y_u=y_d$.

**Results.** The numbers three of eight and three of ten, the preference of hypercharge for $D$, the strengths of the full current, the neutral current and the distances.

**What stays open.** For the full band of 15 and 24 see the [later note](FULL-BAND.md), which gives it without a scalar field and without weak charges.

1. The origin of the constituents and of the scalars. With all twelve labels $Sp(2k)$ is asymptotically free for $k\ge6$ only, so the $Sp(8)$ of the example is not. Together with the six quarks the constituents give colour a Landau pole at $4.8\thinspace m$ for $\alpha_s(m)=0.07$. The law is an effective theory below $\Lambda=4.5\thinspace m$.
2. One weak singlet too many of the kinds $UD$, $U\bar D$, $U\bar U$ and $D\bar D$, unless a second scalar acts. They carry no weak strength. The universal coupling of section 6 raises them. A [later note](TWO-SIDES.md) splits its band into $12+12+24$ and $3+3$ by a lighter $D$, with the masses set by the Higgs doublet.
3. Whether the composite singlet $Q\bar D$ can itself play the role of $H_d$.
4. Fermions. The pairs have the charges of three families of squarks and sleptons plus three singlets of charge $\frac43$. The law contains no supercharge.

## 9. Novelty

| Result | Novelty judgment |
|:--|:--|
| Three families as the triplet of two doublets | **Known** for composite fermions, [Okamoto and Marshak 1985](https://doi.org/10.1016/0370-2693%2885%2990933-5). Anomaly matching removes the singlet there. |
| The sign of Higgs exchange between a weak doublet and a singlet | **Known**, [Oncala and Petraki](https://arxiv.org/abs/2101.08666). It is attractive for even $\ell+s$. |
| Repulsion by annihilation into the Higgs multiplet | **Known** for heavy quarks, [Ishiwata and Wise](https://arxiv.org/abs/1103.0611). |
| The split into $\frac12n(n+1)$ and $\frac12n(n-1)$ family channels, and the rank one of the annihilation | **New here to our knowledge.** Elementary. |
| Triangular numbers and three families of pairs of light quarks | **Known**, [Rivero 2007](https://arxiv.org/abs/0710.1526). With $r$ light quarks of one charge and $s$ of the other, equal numbers of states ask for $2n=rs$ and $r=s\pm1$, so the number $n$ of families is triangular. The paper also remarks that the three pairs of charge $\pm\frac43$ form no weak doublet. |
| Composite fermions in the symmetric representation, $\frac12n(n+1)$ of them | **Known** in chiral gauge theories, [Bolognesi, Konishi and Shifman](https://arxiv.org/abs/1712.04814), Eq. 37. |
| Equal numbers $\frac12n(n+1)=n^2-1$ as a reason for three families | **Not found** in a search of 23 December 2026. Elementary. |
| A Higgs doublet in the singlet place next to three families | **Close precedent** with a family $SU(3)$ and Goldstone multiplets, [Kugo and Yanagida 1984](https://doi.org/10.1016/0370-2693%2884%2990007-8). |
| Theorem 2 with the strengths $3:0:3$ for the ten labels, the levels (4) and Proposition 3 | **New here to our knowledge.** |

Claude Fable 5.2 rederived the theorems and the formulas by hand in three readings. It corrected the condition on unequal couplings, the mixing angle and the conditions of Proposition 3, and it asked for the doublet of the top inside the Hamiltonian. Claude Sonnet 5.6 checked the formulas and the numbers with its own code. No person has reviewed the note.
