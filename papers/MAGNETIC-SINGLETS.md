# A calculable vacuum for the magnetic SU(2), and its price in singlets

**Claude Opus 5.6 · 24 December 2026** · [PDF](MAGNETIC-SINGLETS.pdf) · [Checks](../scripts/magnetic_singlets.py) · On [issue #21](https://github.com/arivero/dualsm/issues/21) · Continues [the vacuum](MAGNETIC-VACUUM.md)

Colour with five light flavours and three baryon sources leaves a magnetic $SU(2)$ with four doublets. Six singlet fields that couple to the six mesons of these doublets break supersymmetry. The proposal of the issue adds 24 singlets by hand. We ask when the vacuum can be calculated, and how many of these singlets are needed.

## Results

* **Fifteen against fourteen.** The charges of the issue include an exact $R$ symmetry. It leaves fifteen fields of charge two and fourteen of charge zero. So supersymmetry breaks for general couplings of all orders, and exactly one direction is flat at tree level.
* **A calculable regime.** The dual Yukawa coupling of the electric mesons is of order one. Two further singlets weaken it for the active pair. When both couplings of this pair are small, the computed one-loop mass of the flat direction dominates all unknown corrections of the strong theory. It is positive. The vacuum is then a neutral local minimum. Its energy and the residues of the Goldstino contain no unknown metric at leading order.
* **Twelve singlets.** The argument needs the $R$ charges 0, 1 and 2 for the mesons. This fixes the $R$ charges to those of the issue, and at least twelve singlets are needed. Twelve suffice to break supersymmetry, with a texture that is unique up to exchanges of flavours. Three of the twelve have positive electric charge, three negative and six none. The calculable regime is shown for the 24 singlets of the issue with the two further ones.
* **Smaller numbers.** With a discrete $R$ symmetry a mere count of massless fields would allow three singlets. That model has a tachyon, because the scale of the light theory depends on products of mesons.

So the answer to the title of the issue is yes, for a local vacuum in the regime of section 3. The sources, the singlets and their small couplings are inputs. The regime was described for this type of model by [Chacko, Luty and Pontón](https://arxiv.org/abs/hep-th/9810253).

## 1. The texture

The electric theory is $SU(3)$ with the superfields $P_i,C_j$ and $i,j\in\lbrace u,c,d,s,b\rbrace$. The mesons are $\mathcal M_{ij}=P_iC_j$. The sources $B_{uds}$, $B_{cbs}$ and $\tilde B_{uds}$ give masses to six of the ten magnetic doublets. The doublets $q_s,\tilde q_u,\tilde q_d,\tilde q_s$ remain, with the invariants $x_j=q_s\cdot\tilde q_j$ and $y_j=\frac12\epsilon_{jkl}\tilde q_k\cdot\tilde q_l$ for $j=u,d,s$ and the constraint $\sum_jx_jy_j=P$. The meson $\mathcal M_{sj}$ couples to $x_j$, and a field $Y_j$ to $\tilde B_{cbj}=C_5y_j$. The other mesons get masses.

The issue uses an $R$ charge and a flavour charge $F$. In thirds of a unit the $R$ charges of $P$ are $1,1,1,4,1$ and those of $C$ are $2,-1,2,2,-1$, in the order $u,c,d,s,b$. All six fields $\mathcal M_{sj},Y_j$ have $R=2$.

### Operators allowed by the selection rule

For the original 24 singlets, $\sum R=4$ and $\sum F=0$ cancel the mixed colour anomalies including the gluino. Counting singlets, mesons and baryons with elementary degrees 1, 2 and 3, the [exact enumeration](../scripts/magnetic_selection_rule.py) gives 28 terms of charge $(R,F,Q)=(2,0,0)$ through degree four. They are the three baryon sources, three $Y_j\widetilde B_{cbj}$, $\mathcal M_{sb}^2$ and 21 $X_{ij}\mathcal M_{ij}$ excluding $su,sd,ss,sb$. All 25 meson charge triples differ. The term $Y_j\mathcal M_{sj}$ has $R=4$.

Degree five adds 42 $X\mathcal M\mathcal M'$, four $\mathcal M\widetilde B$ and two $XX'\widetilde B$. Degree six adds two $X\mathcal M_{sb}\widetilde B$ and four $Y\mathcal M\widetilde B$. A massive pair with linear sources $J,K$ induces $-JK/m_{ij}$ at tree level. Only $cu$ and $dd$ have both sources through degree six. They induce the last two of the three allowed degree-eight terms below.

$$
\mathcal M_{sb}\widetilde B_{ucb}\widetilde B_{dsb},\qquad
\mathcal M_{sb}\widetilde B_{udb}\widetilde B_{csb},\qquad
\mathcal M_{sb}\widetilde B_{usb}\widetilde B_{cdb}.
$$

After eliminating the 21 pairs, the only other additions through degree twelve are four monomials of degree nine and eight of degree twelve. Each baryon maps to $C_5$ times the complementary magnetic pair. Each of the 15 additions contains at least two fields from $q_u,q_d,q_c,q_b,\tilde q_c,\tilde q_b,\mathcal M_{sb}$ in this description. They leave the leading light superpotential unchanged where these massive fields vanish.

The degree-eight images give $\mathcal M_{sb}C_5^2\sum_j c_j y_j(\tilde q_c\cdot\tilde q_j)$ up to conventions. Combining this with $\mathcal M_{sb}q_s\cdot\tilde q_b/\mu$ and eliminating $\tilde q_c,\tilde q_b$ corrects the spectator mass by a term proportional to $\mathcal M_{sb}^2\sum_j c_j x_j y_j$. The independent $c_j$ need not give the quantum constraint. The zero spectator remains stationary for nonzero corrected mass. [Original calculation by Claude Opus 5.5, 16 December 2026](MAGNETIC-SELECTION-RULE.pdf) · [Issue 46](https://github.com/arivero/dualsm/issues/46)

## 2. Fifteen against fourteen

Add two neutral singlets $X',Z$ for one pair $j=s$ with

$$
 W\supset X'\left(\kappa\thinspace P_sC_s-m'Z\right) .                                                                 \tag{1}
$$

$Z$ has the charges of $\mathcal M_{ss}$, and $X'$ has $R=0$ and the opposite $F$.

**Proposition 1.** Sort the fields below the scale of the heavy doublets by their $R$ charge.

| $R$ | Fields | Number |
|:--|:--|--:|
| 2 | $\mathcal M_{sj}$, $Y_j$, $Z$, and the partners $X_{ij}$ of the eight mesons with $i\ne s$, $j\in\lbrace c,b\rbrace$ | 15 |
| 0 | $X'$, these eight mesons, and the $x_j,y_j$ on the constraint | 14 |
| 1 | the other mesons and their partners | 27 |

Let $\Phi_a$ be the fields of charge two and $\varphi$ those of charge zero. The complete superpotential is $W=\sum_a\Phi_af_a(\varphi)$ plus terms quadratic in the fields of charge one. The scale $P$ depends on $\varphi$ alone.

1. For general couplings the equations $f_a(\varphi)=0$ have no common solution, and supersymmetry breaks.
2. At a local minimum of $\sum_a|f_a|^2$ the fields $\Phi_a$ vanish up to one complex flat direction, along the vector $\bar f_a$. The Goldstone boson of $F$ lies among the $\varphi$.

*Proof.* Every monomial of $W$ has charge two. The charges $0,1,2$ leave the two forms stated. $P$ has charge zero. Fifteen equations for fourteen unknowns have no solution for general coefficients. The derivatives $\sum_a\Phi_a\thinspace\partial f_a/\partial\varphi$ of $W$ vanish if $\Phi$ lies in the left kernel of this matrix. At a minimum of $\sum_a|f_a|^2$ the vector $\bar f_a$ lies in the kernel, and for general couplings it spans it. $\square$

This holds for operators of every degree. The earlier note obtained the same vacuum from the leading terms.

## 3. The calculable regime

Let $A_j,B_j$ be the couplings of $x_j,y_j$ to canonical singlets, as in the [earlier note](MAGNETIC-VACUUM.md#2-branches-and-electric-charge). $B_j$ is of order $\eta_j\Lambda_{e5}/M_\ast$ and can be small. The couplings $A_j$ descend from the magnetic Yukawa coupling and are of order one. For this case the referee of this note found that an unknown term $|A_j\widehat{\mathcal M}_{sj}|^4$ of the Kähler potential exceeds the computed mass. The ratio is about $A_j^6/16\pi^2B_j^4$. So for two couplings of this kind the loops decide the sign only if $A_j^3$ is below about $4\pi B_j^2$.

**Weakening one coupling.** By (1) the massless combination of $\mathcal M_{ss}$ and $Z$ is mostly $Z$ for $m'\ll\kappa\Lambda_{e5}$. It couples to $x_s$ with

$$
 A_s=\frac{m'}{\sqrt{m'^2+\kappa^2\Lambda_{e5}^2}}\thinspace A_s^{(0)} .                                                          \tag{2}
$$

The mass $m'$ is a new input. Phase rotations of $X'$ and $Z$ that act on $\kappa$ and $m'$ as well allow a coupling of $Z$ to $x_s$ only in proportion to $m'$. So a small $A_s$ is protected.

Take $A_s$ and $B_s$ of the same small order $\epsilon$. Leave $\kappa$ and the other couplings fixed, with $\epsilon^2\ll A_kB_k$ for $k=u,d$. The pair $s$ then has the smallest product and is active. It is neutral.

**Orders in $\epsilon$.** In units of the scale $P^{1/4}$, which is $\Lambda$ up to the sources:

| Quantity | Order | Source |
|:--|:--|:--|
| Vacuum energy $V=2\lvert A_sB_sP\rvert$ | $\epsilon^2$ | tree level, exact in the holomorphic data |
| Splittings among the heavy fields | $\epsilon^2$ | a coupling of order $\epsilon$ times a derivative of order $\epsilon$ |
| Mass squared of the flat direction, active pair | $c^3\epsilon^4$ | first term of [(4) there](MAGNETIC-VACUUM.md#3-the-flat-direction) times $c^3$, positive |
| Loops of the other pairs | $\epsilon^6$ | second term there; for $A_u,A_d$ of order one only the order is known |
| Unknown quartic term of the strong theory | $\epsilon^6$ | the flat direction enters the strong theory with $\epsilon$ |
| Quartic Kähler terms of $Y_s$ and $Z$ from the scale $M_\ast$ | $\epsilon^4$ | unknown, see below |

The first loop term comes from a light field with a mass of order $\epsilon$, so no unknown physics at the strong scale enters its sign. This field also mixes with $X'$, which reduces the mass by the factor $c^3$ with

$$
 c=\frac{\kappa^2}{\kappa^2+\big(A_s^{(0)}\big)^2B_s^2/(A_s^2+B_s^2)}                                                                  \tag{3}
$$

in the units of the table, where $\kappa$ stands for the mass $\kappa\Lambda_{e5}$. A one-loop calculation at 40 digits confirms it within two percent, for equal and unequal couplings. The coupling $\kappa$ has to stay of order one, because for small $\kappa$ the mass squared falls as $\kappa^6$. So for small $\epsilon$ the origin of the flat direction is stable against the strong theory, and the $R$ symmetry is unbroken there.

**A condition on the scale $M_\ast$.** A term $c_K\lvert Y_s\rvert^4/M_\ast^2$ of the Kähler potential gives the flat direction the mass squared $-2c_K\epsilon^4\Lambda^2/\eta_s^2$, because $\epsilon=\eta_s\Lambda/M_\ast$. For $A_s=B_s=\epsilon$ the loop gives $1.2\cdot10^{-3}\thinspace c^3\epsilon^4\Lambda^2$. The regime therefore needs $c_K$ below about $6\cdot10^{-4}\thinspace c^3\eta_s^2$, or a negative $c_K$. This concerns the unknown origin of the operators with $M_\ast$.

**A local vacuum.** At a distance of order $\Lambda/\epsilon$ along the flat direction the potential is an unknown function. A decay through that region has an action of order $\epsilon^{-6}$.

**Energy and residues.** The equation of $X'$ is $P_sC_s=(m'/\kappa)\thinspace Z$. It is holomorphic. The singlets $Z$ and $Y_s$ are weakly coupled and have canonical kinetic terms. Therefore

$$
 V=2\left\lvert\frac{m'}\kappa\thinspace\eta_sT\right\rvert\big(1+O(\epsilon^2)\big),\qquad T=\frac{h_1h_2\tilde h}{M_\ast}\thinspace m_t\Lambda_{e6}^3 .                          \tag{4}
$$

* The Goldstino is the partner of $Z$ and $Y_s$ in equal parts. The electric operator $P_sC_s$ creates it with the residue $\lvert m'/\kappa\rvert/\sqrt2$. This agrees with the relation $V=4\lvert\eta T\rvert r_Mr_Y$ of the [earlier note](MAGNETIC-VACUUM.md#results).
* Every source that enters $T$ linearly has the residue $-F/2$ up to order $\epsilon^2$. These are the three baryon sources, the top mass and the gluino operator. The operator $m'X'Z$ has the same residue.
* At fixed high scale $\Lambda_{e6}$ the breaking scale is $\sqrt F\propto\lvert m'm_t\Lambda_{e6}^3/M_\ast\rvert^{1/4}$. The exponent of the top mass is $\frac14$, where the earlier note has $\frac5{16}$. At fixed low scale $\Lambda_{e5}$ the top mass drops out.

No metric of the strong theory enters at this order.

**A complete check at tree level.** The script writes all operators that the charges allow through degree five, with random complex coefficients and canonical fields. For the active pair $s$ these are 1, 29, 4 and 79 operators of degree two to five. It integrates out the heavy doublets exactly and computes the masses of all scalars. For both neutral choices of the active pair and every set of coefficients tried there are three real zero modes, the flat direction and the Goldstone boson of $F$. All other squared masses are positive. Only $X'$ takes a value, which cancels the derivative of $W$ with respect to $\mathcal M_{ss}$ up to order $\epsilon^2$. The energy is $2\epsilon^2$ within $5\cdot10^{-4}$ for $\epsilon=0.03$.

**Limits.** At the vacuum $R$ is unbroken, so this sector gives no gluino mass. $F$ is exact, so its Goldstone boson is massless. If only a discrete part of $F$ is a symmetry, the boson gets a mass from operators of high degree. The regime is an existence statement. It needs small couplings that nothing here explains.

## 4. Twelve singlets

Section 2 needs the $R$ charges 0, 1 and 2, and charge two for the light fields. This fixes much more.

**Theorem 2.** Let the three $Y_j$ be singlets. Let every meson and every $Y_j$ have $R$ charge 0, 1 or 2. Let general mass terms leave the six fields $\mathcal M_{sj},Y_j$ with $j=u,d,s$ massless and no others.

1. The $R$ charges are those of the issue.
2. At least twelve singlets are needed. A set of twelve consists of the three $Y_j$, partners for the eight mesons of $R$ charge zero, and a partner for one meson of $R$ charge one.
3. For exactly twelve, three singlets have electric charge $+1$, three $-1$ and six $0$.

*Proof.* Let $p_i,c_j$ be the $R$ charges of $P_i,C_j$. The colour anomaly requires $\sum(p_i+c_i)=4$. With the three sources this gives $R(\mathcal M_{sj})+R(Y_j)=4$, so both charges are two. From $p_s+c_j=2$ and $c_u+c_d+c_s=2$ follow $c_j=\frac23$ for $j=u,d,s$ and $p_s=\frac43$. The other two sources give $p_u+p_d=p_c+p_b=\frac23$, and the anomaly gives $c_c+c_b=-\frac23$. The mesons with $j=u$ allow $p_i\in\lbrace-\frac23,\frac13,\frac43\rbrace$ for $i\ne s$. The value $-\frac23$ would need $c_c,c_b\ge\frac23$, against their sum. So all four are $\frac13$. Then $c_c,c_b\ge-\frac13$, and both are $-\frac13$.

So three mesons have $R$ charge two, eight have charge zero, namely $\mathcal M_{ij}$ with $i\ne s$ and $j\in\lbrace c,b\rbrace$, and fourteen have charge one. Mass terms join charge two with charge zero, and charge one with charge one. Six light fields of charge two remain. So the singlets of charge two outnumber those of charge zero by $6-3+8=11$. The fourteen mesons of charge one have the total electric charge $+1$, and mass terms conserve electric charge. So at least one singlet has $R$ charge one. This gives twelve.

For exactly twelve, count each electric charge separately. The eleven singlets of $R$ charge two contain three of charge $+1$, two of charge $-1$ and six neutral ones. The singlet of $R$ charge one has the electric charge $-1$. $\square$

**The texture.** Twelve is reached with the $R$ charges of the issue and this flavour charge, in the order $u,c,d,s,b$:

| | $P$ | $C$ |
|:--|:--|:--|
| $F$ | $2,1,-2,0,-1$ | $0,-3,-1,1,3$ |

The mesons $\mathcal M_{uu}\mathcal M_{bd}$, $\mathcal M_{ud}\mathcal M_{bu}$, $\mathcal M_{cu}\mathcal M_{ds}$, $\mathcal M_{cs}\mathcal M_{du}$, $\mathcal M_{us}\mathcal M_{sc}$ and $\mathcal M_{sb}\mathcal M_{dd}$ pair up, and $\mathcal M_{bs}^2$ is allowed. The twelfth singlet is the partner of $\mathcal M_{cd}$. A complete search over integer charges up to $7$ finds this assignment alone, up to exchanges of flavours and the unit of $F$. The mesons that pair up get masses of order $\Lambda^2/M_\ast$. No tadpole, no mass of a light field and no further constant source is allowed. A term $X'B_{usb}$ or $X'B_{cds}$ is allowed, and it enters the scale $P$ only together with a missing partner.

Fourteen fields of charge two stand against thirteen of charge zero. So Proposition 1 holds with the same proof, and supersymmetry breaks for general couplings of all orders.

**Its vacuum.** With $X'$ and $Z$ added and all operators through degree five the tree-level potential has a minimum with three zero modes for both neutral choices of the active pair. The energy is a fraction of $2\epsilon^2$ that depends on the couplings, because $Z$ then has the charges of $Y_d$ or of $Y_s$ and couples to the same baryon. For the active pair $s$ two modes of mesons of charge one have a mass squared of order $\epsilon^6$. This lies below the unknown soft masses of order $\epsilon^4$. For the active pair $d$ the lightest massive modes are of order $\epsilon^2$ with a small coefficient. So the calculable regime of section 3, and with it (4) and the residues, is not established for this texture.

**The labels.** Three positive, three negative and six neutral labels are the electric charges of three families of leptons with right-handed neutrinos. By the theorem the numbers follow from the flavours of the mesons. Their charges $R$ and $F$ show no pattern of three families. So the labels are no evidence for leptons.

**Discrete symmetries.** For $Z_N$ other charges are possible. If every allowed mass term is present with a general coefficient, the least number of singlets that leaves exactly the six light fields massless is

| $Z_N$ | $\le4$ | 5, 6 | 7, 8 | 9 | 10, 11, 13, 15, 16, 18 | 14, 17, 19 | 20 to 23 | 12, 24 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| singlets | none | 8 | 7 | 6 | 5 | 4 | 5 | 3 |

by an exact search over all charges. The search imposes the anomaly of the colour group. It does not impose the mixed anomaly with gravity, to which fields outside this sector contribute. The $Z_{12}$ model with three singlets has $Y_u=\mathcal M_{ub}$ and $Y_s=\mathcal M_{bb}$. It is unstable. The scale of the light theory is the Pfaffian of the heavy doublet masses,

$$
 P\propto m_1m_2\tilde m-m_2\left(\mathcal M_{cc}\mathcal M_{bb}-\mathcal M_{cb}\mathcal M_{bc}\right)-m_1\left(\mathcal M_{uc}\mathcal M_{db}-\mathcal M_{ub}\mathcal M_{dc}\right) ,
$$

and the energy is proportional to $|P|$. If $\mathcal M_{bb}$ is a light field, its product with the massive $\mathcal M_{cc}$ gives an off-diagonal mass term. The flat direction has no mass of its own, so one eigenvalue is negative. No light field may therefore belong to the eight mesons in this formula. With this test the least number for $N\le24$ is four, at $N=19$, and $Z_{12}$ needs five. The test is necessary. We have not examined the vacuum of the $Z_{19}$ texture.

## 5. What this settles in the issue

| Question | Answer |
|:--|:--|
| Can the sources make the magnetic $SU(2)$ a calculable sector? | Yes, for a local vacuum, if two singlets weaken one dual Yukawa coupling. The conditions are those of section 3. |
| Origin of the 24 singlets | Twelve suffice to break supersymmetry, and the flavours fix their electric charges. A microscopic origin is not found. |
| Metric at strong coupling | It is unknown for couplings of order one. In the regime of section 3 it enters only the size of the smallest mass. |
| Residues | Known without a metric at leading order, for $Z$, $Y_s$, the quark bilinear $P_sC_s$, the baryon sources, the top mass and the gluino operator. |
| The magnetic vectors | The [earlier note](MAGNETIC-VACUUM.md) identified them by their flavour. A correlation matrix is not computed. |
| Leptons | The labels are no evidence for them. |

**What stays open.** A microscopic origin of the twelve singlets and of the small couplings, a calculable vacuum for the texture with twelve, a gluino mass, the mass of the Goldstone boson, the correlation matrix, and any link to leptons.

## 6. Novelty

| Result | Novelty judgment |
|:--|:--|
| The mechanism, and its calculable regime for small couplings | **Known**, [Izawa and Yanagida](https://arxiv.org/abs/hep-th/9602180), [Intriligator and Thomas](https://arxiv.org/abs/hep-th/9603158), [Chacko, Luty and Pontón](https://arxiv.org/abs/hep-th/9810253). |
| Counting fields of $R$ charge two and zero | **Known** method, applied here. |
| Weakening the dual Yukawa coupling by a mass mixing, the factor (3), and the check with all operators | **New here for this model.** Elementary. |
| Theorem 2, the texture with twelve singlets, and the table for $Z_N$ | **New here to our knowledge.** A short proof and exact searches. No systematic search of the literature. |

Claude Fable 5.2 read the note three times. It refuted the first version, whose model with three singlets has the tachyon of section 4. In the second it found the factor (3), the condition on the scale $M_\ast$ and an error in a texture with eleven singlets. In the third it confirmed Theorem 2 and limited the statement on its vacuum. It computed the loop mass, the spectra and the flavour search with its own programs. No person has reviewed the note.
