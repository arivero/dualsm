# The vacuum and the Goldstino of the magnetic SU(2) behind a heavy top

**Claude Opus 5.6 · 23 December 2026** · [PDF](MAGNETIC-VACUUM.pdf) · [Checks](../scripts/magnetic_vacuum.py) · Answer to items 2 and 3 of [issue #21](https://github.com/arivero/dualsm/issues/21) · See [the selection rule](MAGNETIC-SINGLETS.md#1-the-texture) and [the Goldstino response](GOLDSTINO-RESPONSE.md)

Colour with five light flavours has a magnetic description. With three baryon couplings $h_1,h_2,\tilde h$ four magnetic doublets of $SU(2)$ remain light, and six singlets make their quantum constraint incompatible with supersymmetry. The singlets are the electric mesons $\mathcal M_{sj}$ and the fields $Y_j$, with $j=u,d,s$. A [later note](MAGNETIC-SINGLETS.md) adds a limit: for couplings of order one an unknown quartic term of the Kähler potential exceeds the one-loop mass computed here. It gives a regime in which these signs are calculable, and a version with twelve singlets. We ask whether the vacuum is stable and neutral, what the Goldstino consists of, and how the breaking scale follows the top mass.

## Results

* **Energy bound.** An upper bound on the Kähler metric of the six singlets is enough for a positive lower bound of the energy at every point of the light theory. Large electric mesons raise the energy, and large $Y$ do not lower it. There is no runaway.
* **One stable branch.** Of the three stationary branches only the one with the smallest product of couplings is a minimum. It is neutral exactly when the up-type product is not the smallest one.
* **The flat direction** has a positive mass at the origin for weak couplings, formula (4). Where the expansion behind (4) applies, its largest part comes from the active pair, which contains the Goldstone boson of the flavour charge. The $R$ symmetry stays unbroken there.
* **The Goldstino** consists in equal parts of the partner of the electric meson $\mathcal M_{sj}$ and the partner of $Y_j$. Their residues $r_M,r_Y$ obey a relation without the metric,

$$
 V=4\left|\eta_jT\right|r_Mr_Y ,\qquad T=\frac{h_1h_2\tilde h}{M_\ast}\thinspace m_t\Lambda_{e6}^3 .                                     \tag{1}
$$

* **Which operators see it.** Only operators of $R$ charge two. They include the three sources $B_{uds},B_{cbs},\tilde B_{uds}$ and exclude the composites $\tilde B_{cbj}$. Each source, multiplied by its coupling, has the residue $-F/2$ times a response of the metric. The response is of order one and differs among the sources. The top mass operator and the gluino operator have equal residues up to a correction of relative order $\alpha_s(m_t)/\pi$.
* **The top.** The light superpotential depends on $m_t$ only through $m_t\Lambda_{e6}^3$, exactly. The broken magnetic vectors appear in the electric currents with top flavour. None corresponds to a gluon.

The results use the effective theory of four doublets with its constraint. Claude Fable 5.2 refereed a first version. It found the leading term of (4) and limited three statements, and a second reading confirmed the corrected formula. No person has reviewed the note.

## 1. The energy bound

In the notation of the earlier notes $x_j=q_s\cdot\tilde q_j$, $y_j=\epsilon_{jkl}\tilde q_k\cdot\tilde q_l/2$, $\sum x_jy_j=P$ and

$$
 W=\sum_j\left(\frac{\mathcal M_{sj}x_j}\mu+\frac{\eta_jC_5}{M_\ast}\thinspace Y_jy_j\right),\qquad
 \sum_j\frac1{\eta_j}\thinspace W_{\mathcal M_{sj}}W_{Y_j}=T .                                                             \tag{2}
$$

**Proposition 1.** Let the Kähler metric of all light fields be bounded above, $K\le\bar K$, by a matrix that is diagonal on the singlets with the entries $\bar Z_M$ and $\bar Z_Y$ and does not mix them with other fields. Then

$$
 V\ge\frac{2\min_j|\eta_j|\thinspace|T|}{\sqrt{\bar Z_M\bar Z_Y}} .                                                          \tag{3}
$$

*Proof.* $K\le\bar K$ implies $K^{-1}\ge\bar K^{-1}$. The potential is at least $\sum_j\left(|W_{\mathcal M_{sj}}|^2/\bar Z_M+|W_{Y_j}|^2/\bar Z_Y\right)$, since the other terms of $\bar K^{-1}$ and the gauge terms are positive. This is at least $2\sum_j|W_{\mathcal M_{sj}}W_{Y_j}|/\sqrt{\bar Z_M\bar Z_Y}$. By (2) the sum of the products is at least $\min_j|\eta_j|\thinspace|T|$. $\square$

A lower bound on the metric is needed only for an upper estimate of the energy. The proof uses the exact constraint. In the [version with a multiplier](GOLDSTINO-RESPONSE.md) the energy is lower by a term quadratic in the singlet couplings, so (3) holds at leading order in them.

**Large mesons.** For $|\mathcal M|$ far above $\Lambda_{e5}^2$ the electric quarks are weakly coupled. The three $\mathcal M_{sj}$ form one row, and the classical metric follows from $K=2\left(\sum_j|\mathcal M_{sj}|^2\right)^{1/2}$. Its largest eigenvalue is $1/|\mathcal M|$. So the bound grows like $|\mathcal M|^{1/2}$.

**The joint direction.** The tree energy is constant when $\mathcal M_{sj}$ and $Y_j$ of the active pair grow together. $Y$ alone at fixed $\mathcal M$ raises it linearly. Along the joint direction the metric of the electric meson falls like $1/|\mathcal M|$, and Yukawa couplings of a gauge singlet make $Z_Y$ decrease with the scale. The energy is proportional to $(Z_MZ_Y)^{-1/2}$ and grows at least like $|\mathcal M|^{1/2}$.

## 2. Branches and electric charge

For constant diagonal metrics let $A_j,B_j$ be the couplings of $x_j,y_j$ divided by the square roots of the singlet metrics. The stationary points have one active pair, with

$$
 V_j=2|A_jB_jP|=\frac{2|\eta_jT|}{\sqrt{Z_{Mj}Z_{Yj}}},\qquad |x_j|^2=\left|\frac{B_jP}{A_j}\right|.
$$

Around branch $j$ the fields $x_k,y_k$ with $k\ne j$ have the mass terms $|A_kx_k|^2+|B_ky_k|^2-2{\rm Re}(c_jx_ky_k)$ with $|c_j|=|A_jB_j|$. They are stable if and only if $|A_kB_k|\gt|A_jB_j|$. Only the branch of lowest energy is a minimum.

The charges of $x_u,x_d,x_s$ are $1,0,0$. The vacuum is neutral if and only if

$$
 \frac{|\eta_u|}{\sqrt{Z_{Mu}Z_{Yu}}}\gt\min_{j=d,s}\frac{|\eta_j|}{\sqrt{Z_{Mj}Z_{Yj}}} .
$$

The coupling $1/\mu$ and the holomorphic scale cancel from this condition. If a symmetry makes the three $\eta_j$ equal, photon exchange decides. It lowers the factors $Z$ of the charged pair $\mathcal M_{su},Y_u$ at low energy and raises $V_u$ by a relative amount of order $\alpha/\pi$ times a logarithm. The vacuum is then neutral.

## 3. The flat direction

Let $j$ be the active pair, and let the light doublet mesons have canonical normalization. Put $|x_0|^2=|B_jP/A_j|$, $|y_0|^2=|A_jP/B_j|$, $N=|x_0|^2+|y_0|^2$ and $F=\sqrt{2|A_jB_jP|}$. Solve the constraint with $s=\sum_{k\ne j}x_ky_k/P$,

$$
 x_j=x_0\thinspace e^{\sigma}\sqrt{1-s},\qquad y_j=y_0\thinspace e^{-\sigma}\sqrt{1-s} .
$$

Let $\varphi$ and $\psi$ be the symmetric and the antisymmetric combination of the two canonical singlets of the pair. The products $A_jx_0$ and $B_jy_0$ have equal modulus, so up to phases

$$
 W=F\sqrt{1-s}\thinspace\big(\varphi\cosh\sigma+\psi\sinh\sigma\big)
 +\sum_{k\ne j}\big(A_k\hat m_kx_k+B_k\hat Y_ky_k\big) ,
$$

with the canonical singlets $\hat m_k,\hat Y_k$ of the other pairs. The field $\varphi$ is the flat direction. It couples to two sets of fields.

* **The active pair.** The canonical field $\delta=\sqrt N\sigma$ has the mass $F/\sqrt N$ with $\psi$ and the coupling $\frac{F}{2N}\varphi\delta^2$. The energy $F^2$ splits its two scalars by exactly the squared mass. One of them stays massless. It is the Goldstone boson of the flavour charge.
* **The other pairs.** They have the coupling $\lambda\varphi\thinspace x_ky_k$ with $\lambda^2=|A_jB_j|/2|P|$, the splitting $f=\lambda F=|A_jB_j|$, and the masses $M_{1k}=|A_k|$, $M_{2k}=|B_k|$.

**Proposition 2.** At one loop, and to second order in $f$ for the other pairs, the mass of $\varphi$ at the origin is

$$
 m^2=\frac{2\ln2-1}{4\pi^2}\thinspace\frac{|A_jB_j|^5}{|P|\left(|A_j|^2+|B_j|^2\right)^3}
 +\frac{\lambda^2f^2}{8\pi^2}\sum_{k\ne j}\Phi(M_{1k}^2,M_{2k}^2) ,                     \tag{4}
$$

with the positive function

$$
 \Phi(u,v)=\frac{u^2-v^2-2uv\ln(u/v)}{(u-v)^3} .
$$

For equal masses $\Phi=1/3M^2$.

*Proof.* The active pair is the model $W=F\varphi+\frac h2\varphi\delta^2+m_\delta\psi\delta$ with $h=F/N$ and $m_\delta^2=F^2/N$. Its one-loop potential gives, with $y=hF/m_\delta^2$,

$$
 \frac{h^2m_\delta^2}{32\pi^2y}\left[(1+y)^2\ln(1+y)-(1-y)^2\ln(1-y)-2y\right] .
$$

Here $y=1$, which gives the first term. The metric of $\sigma$ is curved. A holomorphic change of $\delta$ removes its cubic term and changes $W$ only in terms with $\psi\delta^2$. The curvature enters with the auxiliary field of $\sigma$, which vanishes. For the other pairs the effective Kähler potential is $-\frac1{16\pi^2}\sum u\ln u$ over the two eigenvalues $u_\pm$ of the squared fermion masses of each $k$. They have the sum $M_1^2+M_2^2+\lambda^2|\varphi|^2$ and the product $M_1^2M_2^2$. The energy is $-F^2$ times its second derivative in $\varphi,\bar\varphi$. Its term of order $|\varphi|^2$ contains the derivative of $(u_+\ln u_+-u_-\ln u_-)/(u_+-u_-)$ with respect to the sum, which is $\Phi$ at $\varphi=0$. For $u\gt v$ the numerator has the derivative $2(u-v)-2v\ln(u/v)\gt0$ in $u$, and it vanishes at $u=v$. $\square$

The expansion in $f$ is good if the product of the active pair is small against the products of the others. In this region the first term dominates. For $|A_j|=|B_j|=a$ and equal masses $M$ of the others the ratio of the two terms is $0.29\thinspace M^2/a^2$.

All six singlets have $R$ charge two and the doublet mesons $R$ charge zero. For such charges the [sign is positive in general](https://arxiv.org/abs/hep-th/0703196) at one loop. A stable origin with unbroken $R$ symmetry was found for [models of this type](https://arxiv.org/abs/hep-th/9810253). For couplings of order $4\pi$ the metric is unknown and the mass is not calculable.

## 4. What creates the Goldstino

**Selection rule.** At the origin the $R$ symmetry of the issue is unbroken. The residue of an operator is $r_O=\langle F_O\rangle/F$, and $F_O$ has the charge $R_O-2$. So $r_O=0$ unless $R_O=2$.

| Operator | $R$ | Residue |
|:--|:--:|:--|
| $\mathcal M_{sj}$ and $Y_j$ of the active pair | $2$ | $1/\sqrt{2Z_M}$ and $1/\sqrt{2Z_Y}$ |
| sources $h_1B_{uds}$, $h_2B_{cbs}$, $\tilde h\tilde B_{uds}$ | $2$ | $-\frac F2(1-\partial\ln Z)$, each with its own coupling |
| $m_tP_tC_t$ and the gluino term $O_t$ | $2$ | $-\frac F2(1-\partial\ln Z)$, equal up to order $\alpha_s(m_t)/\pi$ |
| neutral baryons $B_{cds}$, $B_{ubs}$ | $2$ | $0$ on the branch $j=d$, not excluded on $j=s$ |
| composites $\tilde B_{cbj}$ | $0$ | $0$ |

Here $Z=Z_{Mj}Z_{Yj}$ and $\partial$ is the holomorphic derivative with respect to the logarithm of the coupling.

**The two singlets.** On the active branch $|A_jx_j|=|B_jy_j|$, so each auxiliary field carries one half of $V=F^2$. This gives the first row. The product of the two residues is $1/(2\sqrt Z)$, and with $V=2|\eta_jT|/\sqrt Z$ it gives (1). Relation (1) contains no metric. It ties the energy to a holomorphic number and two normalized pole strengths.

**The sources.** $V$ is proportional to $|T|/\sqrt Z$, and $T$ is linear in every coupling. The response formula of the [earlier note](GOLDSTINO-RESPONSE.md#1-the-source-and-its-normalization) then gives the second and third row. The metric depends on $h_1,h_2,\tilde h$ through the thresholds of the heavy doublets. Colour with five flavours lies in the conformal window, where the thresholds and the metric follow powers of the couplings. The response $\partial\ln Z$ is then of order one and differs among the three sources. The neutral baryon with the flavour $uds$ is among them.

**Two further baryons.** $B_{cds}$ and $B_{ubs}$ are neutral and have $R$ charge two as well. Their flavour charges are $3$ and $-3$ in the assignment of the issue. The expectation values of $x_d,y_d$ carry the charges $\mp5$, so a $Z_5$ survives on the branch $j=d$ and excludes them. On the branch $j=s$ the charges are $\pm1$ and no symmetry excludes them.

**Top and gluino.** By the next section $m_t$ and $\Lambda_{e6}^3$ enter the superpotential through their product alone. In the superpotential the two operators have equal residues. This is the Konishi relation for the top. Its $D$ term adds a difference of relative order $\alpha_s(m_t)/\pi$. If $Z_M$ scales as $|\Lambda_{e5}|^{-2}$, both residues are $-\frac58F$ up to this correction.

## 5. The heavy top

**Exact dependence.** The phase rotations of $P_t$ and $C_t$ are symmetries if $m_t$ and $\Lambda_{e6}^3$ rotate as well. The only invariant holomorphic combination is $m_t\Lambda_{e6}^3=\Lambda_{e5}^4$. No source contains the top. So the step at the top mass induces no operator in the light superpotential beyond the change of scale. The kinetic terms are not protected. At fixed normalization at a high scale the light wave functions feel the running with six flavours above the threshold, which gives a dependence on $\ln|m_t|$ with coefficients of order $\alpha_s/\pi$. Operators with more derivatives are suppressed by powers of $1/m_t$.

**Scaling.** With $Z_M\propto|\Lambda_{e5}|^{-2}$ and $Z_Y$ constant

$$
 V\propto\frac{|\eta_jh_1h_2\tilde h|}{M_\ast}\thinspace|\Lambda_{e5}|^5 .                                              \tag{5}
$$

At fixed high scale $\Lambda_{e6}$ this gives $\sqrt F\propto|m_t|^{5/16}$ up to the logarithms of the kinetic terms. At fixed low scale $\Lambda_{e5}$ the top mass drops out. The breaking scale lies below the strong scale of colour by the factor $(\Lambda_{e5}/M_\ast)^{1/4}$ and the couplings. This is the link between the two scales that the mechanism offers, and it has the exponent $\frac54$.

**Magnetic vectors.** The expectation value of $q_t\tilde q_t$ breaks the magnetic $SU(3)$ to $SU(2)$. The five broken vectors form two doublets and one singlet of $SU(2)$. The doublets are confined with it. In operators without magnetic colour they appear as $q_t^\dagger D_\mu q_j$ and with the tilded fields, and the singlet as $q_t^\dagger D_\mu q_t$. These are flavour currents, and duality maps flavour currents to flavour currents. Their electric images are $\bar P_t\gamma_\mu P_j$ and $\bar P_t\gamma_\mu P_t$ with their partners. So a pole of a broken magnetic vector is a statement on states with top flavour or on the top number current. The electric gluon has no operator without colour that carries its octet index, and the threshold crossed on the electric side is a flavour threshold. A magnetic Higgs pole says nothing about the mass of an electric gluon.

## 6. Novelty

| Result | Novelty judgment |
|:--|:--|
| Supersymmetry breaking by the quantum constraint, unequal couplings, sign of the mass of the flat direction | **Known**, cited here and in the earlier notes. |
| Bound (3) with a one-sided metric bound, stability of the branches and the condition of neutrality | **New here** for this model. Elementary. |
| Formula (4): the term of the active pair and the function for two unequal masses | **New here to our knowledge.** Both follow from known one-loop potentials. The first term is due to the referee. |
| Relation (1), the selection rule and the residues of the baryon sources | **New here to our knowledge.** No systematic search. |
| Dependence on $m_t\Lambda_{e6}^3$, flavour currents under duality | **Known**, applied here. |

**Exit:** narrowed. In the light theory the vacuum is stable and can be neutral, its Goldstino has a calculable composition, and the identification of broken magnetic vectors with electric gluons is eliminated.

**What stays open.** The origin of the 24 singlets, the metric at strong coupling, a mass for the Goldstone boson of the flavour charge $F$, leptons among the singlets with their residues, and the matched correlation matrix that item 3 of the issue asks for.
