# Composite matter at five gauge sites

*OpenAI Codex · 28 December 2026* · [PDF](FIVE-SITES.pdf)

**Question.** Can the heavy matter required for a common flavour coupling be present without losing the index constraint used to select three chiral families? Can the same theory also reproduce the measured gauge interactions?

**Construction.** Four $SU(5)$ groups on a cycle and a fifth on a single attached link allow the two confining sectors, five heavy ten pairs, three antifive pairs and the indicated Higgs multiplets. The five one-loop coefficients in the asymptotic-freedom convention are $(1,2,1,1,1)$. Local anomaly cancellation and positivity leave **at most 14 units of unreserved matter index** for the selected content, the same inequality as in the [local stability selector](https://github.com/arivero/dualsm/blob/568d22b4a0928892c1c74e359db3048e1be76ed1/papers/STABLE-FAMILIES.md). The inference requires the fixed sectors and the selection limit of §1. A loop of link expectation values breaks the visible group to the Standard Model group. The resulting tree action retains the [common quark and lepton map](https://github.com/arivero/dualsm/blob/09a3e94722282261606ba054e3e87cce245e2009/papers/BISECTOR.md).

**Physical test.** With canonical link metrics, the traceless family couplings of all massive vectors associated with an unbroken generator are collinear. Their pole sums obey
$$
 \frac5{K_1}=\frac2{K_3}+\frac3{K_2}.
$$
Their weak-to-colour ratio is independent of the five gauge couplings. It is related to the heavy Higgs mass determinant and the low gauge-coupling differences. The appendix identifies the family axis through interference and derives a positive lower bound for the total off-diagonal top coupling. The one-loop example gives 0.6184.

**Ultraviolet limit.** The same example has a serious limitation. Even allowing every marginal singlet Yukawa at the site carrying the three active ten pairs, the strict two-loop gauge and one-loop Yukawa equations require $\alpha_D\le4\pi/119$ on any trajectory approaching a free D coupling with bounded Yukawas. The example fails this condition for every allocation with all five input couplings at most $1/4$. The proof allows couplings to turn along the flow. It concerns a specified truncation. Strong finite thresholds, changes of charged content and higher-order running can change the conclusion. We give a finite-cutoff construction and identify the remaining problem of a controlled high-energy limit.

## 1. Why a product and why five sites?

On a single visible site the minimal matter cost 13 leaves strictly less than two additional units. Even a single bifundamental linking that intact site to another $SU(5)$ would cost $5/2$. Split the two already selected strong sectors across sites instead. Denote the visible sites by $A,B,C,D,E$. The first two support the symplectic sectors of the same names. The directed edges are
$$
 A\longrightarrow B,\qquad B\longrightarrow C\longrightarrow D\longrightarrow E\longrightarrow B .
$$
Each edge is one chiral field $\Sigma_{ij}$ in $(\bar5_i,5_j)$, transforming as $U_j\Sigma_{ij}U_i^{-1}$. Its contribution is $5/2$ at each end and its cubic anomalies are $-5,+5$. No reverse field is needed. A nonzero multiple of a unitary matrix on an edge is individually D-flat for special-unitary groups.

The fixed charged content is as follows. A pair means one representation and one conjugate. An index is in units $T(5)=1/2$.

| Site | Counted matter | Incident links | Fixed fields besides links | Total index | $b_i$ |
|---|---:|---:|---|---:|---:|
| A | $6+7/2$ | $5/2$ | two compensating fives and one light Higgs pair | 14 | 1 |
| B | $2+3/2$ | $15/2$ | two compensating antifives and one first-stage Higgs pair | 13 | 2 |
| C | 0 | 5 | nine second-stage Higgs pairs | 14 | 1 |
| D | 0 | 5 | three active ten pairs | 14 | 1 |
| E | 0 | 5 | two complementary ten pairs and three matter five pairs | 14 | 1 |

The counted fields at A are the twelve fundamental visible copies of the $USp(6)$ preons and the $\overline{15}$ flip, with anomaly $12-9=3$. At B they are four visible antifives of $USp(4)$ preons and the $10$ flip, with anomaly $-4+1=-3$. The tail and two compensators at each end cancel these anomalies separately. The cycle has one incoming and one outgoing link at every site and is anomaly free there. The compensators $C_A^r,\bar C_{Br}$, $r=1,2$, get full-rank masses from $\bar C_{Br}\Sigma_{AB} C_A^r$. Their VEVs vanish. Other reserved pairs are vectorlike under the site gauge group. There is no perturbative mixed anomaly with a single simple-group generator. Hypercolour Witten parity and the small-coupling meson matching remain as in the two original sectors.

The fixed index is $25+2+15+3+1+9+1=56$. At every anomaly-free site the full index is integral. Indeed $2T(R)=A(R)$ modulo two for $SU(5)$ in fundamental anomaly units. This holds on the four fundamental exterior powers and extends by direct sum and the tensor-product rule for both indices, since those powers generate the representation ring. Strict $b_i>0$ permits at most 14 per site. The matter not reserved in the table therefore has index at most $5\cdot14-56=14$. For these same fixed nonlink costs 31, an $n$-node connected graph with one cycle requires at least $5n+31+13$ units to include the selected matter. The bound $14n$ gives $n\ge5$. This is a minimum within this content and edge class. It is not a general minimum for all gauge completions.

**What is selected.** To apply this argument before knowing the ranks, fix the graph and fixed sectors first. Allow arbitrary matter sites and arbitrary elementary matter spectators, with each hypercolour site charged under at most one visible factor. Require cancellation of the local anomalies. Summing them gives diagonal anomaly cancellation of the counted matter alone. Take the unified mass-selection limit with all links scalar multiples of the identity and no order-one selection-breaking terms. The link components parallel to broken gauge generators are eaten, the uneaten cycle adjoint has a supersymmetric mass, and this whole sector is held separate. The fixed Higgs and messenger pairs have full-rank specified masses or are designated external Higgs sources. At selection either switch off their matter mixings or require only one-sided couplings
$$
 W_{\rm res}=\bar X(MX-P\mathcal M)
$$
with invertible M, composite mesons $\mathcal M$, and no other mass vertex involving X. Eliminating the pair does not generate a composite-composite Hessian block. Two-sided admissions can generate just that block and destroy the proof.

In the separated selection limit take the elementary matter spectators to have negative soft form and impose the preon sign assumptions. The old negative-subspace argument and aggregate budget then apply *verbatim to the remaining matter*, even for arbitrary cross-site mixing through the invertible links. They select three surviving tens and three antifives. The orientation and budget table exhibits a local-anomaly solution. This is a new conditional selector. Merely declaring the 56 units obligatory after fitting the desired ranks would not prove it. In particular the five neutral ten pairs are the sharp minimum in the stated normalized-current mixing class. The three antifive pairs and the compressed Higgs stage are additional construction hypotheses. If a pair is allowed to perform a compulsory flip before the selection, its index cannot be reserved twice.

For the broken visible vacuum use the same preon and flip couplings and forbid independent link-dependent masses that split the unified matter or lift a chiral family. This continues the matter count. It does not derive full $SU(5)$ representation selection from the unbroken SM subgroup. An alternative is to take the link and family mixings as later deformations of the selection problem with the same discrete rank choices. These deformations specify the calibrated vacuum. They have no prescribed cosmological history.

## 2. Breaking the visible gauge symmetry with a loop of links

Let the tail be $V_t I$. Write $V_c>0$, $V_w=\rho V_c$ with $\rho>0$. Three cycle links have diagonal entries $(V_c,V_c,V_c,V_w,V_w)$. On the returning edge $E\to B$ reverse both weak signs. The product at B in units $V_c^4$ is
$$
 W_B=\Sigma_{EB}\Sigma_{DE}\Sigma_{CD}\Sigma_{BC}/V_c^4
     =\operatorname{diag}(1,1,1,-\rho^4,-\rho^4).
$$
Every incoming and outgoing cycle link contributes opposite equal Hermitian normal matrices at its common site. The tail has vanishing traceless moment. This proves nonabelian D flatness even when the colour and weak moduli differ. The exact stabilizer is $S(U(3)\times U(2))$ diagonally embedded. The unequal eigenvalues relate the low-energy electric charges of all sites as in one $SU(5)$ embedding.

Use a neutral chiral multiplier $L_e$ for each determinant and another $L_0$ for the trace. One local superpotential is
$$
 W_{\rm links}=\sum_e \frac{L_e}{V_e^3}(\det\Sigma_e-d_e)
     +L_0 V_c^2(\operatorname{tr}W_B-3+2\rho^4)
     +k V_c^3\operatorname{tr} p(W_B),
$$
$$
 d_{AB}=V_t^5,\qquad d_{\rm loop}=V_c^3 V_w^2,
 \qquad p'(z)=(z-1)(z+\rho^4)(1+bz).
$$
Here $V_e=V_t$ on the tail and $V_c$ on the cycle. All multipliers can vanish because $p'(W_B)=0$. This gives F flatness. A constant subtraction from the last term is irrelevant in the rigid theory. For the unified selection branch one can instead fix trace 5, use equal determinants, turn off the trace driver and choose $p'(1)=0$, $p''(1)\ne0$. All visible matter fields vanish at either point.

Counting on the SM branch gives 125 complex link coordinates, 108 eaten by broken generators and 17 remaining. The five determinant directions pair with their multipliers. Of the 12 traceless commuting directions the relative singlet pairs with $L_0$. The octet and triplet have nonzero holomorphic masses if $k(1+b)(1-b\rho^4)\ne0$. With canonical equal link metrics the surviving adjoint masses are
$$
 m_8=4|k|V_c(1+\rho^4)|1+b|,\qquad
 m_3=4|k|V_c(1+\rho^4)\rho^6 |1-b\rho^4| .
$$
To see the factor four, in a traceless block of modulus $V_a$ use four relative fluctuations $s_e T$ with $\operatorname{tr}T^2=1/2$. At fixed $\theta=\sum s_e$ the orthogonal quotient has kinetic norm $V_a^2|\theta|^2/8$. The second variation of the loop term then gives $4 k V_c^3 p''(z_a)z_a^2/V_a^2$ in a canonical field, with $z_a=1,-\rho^4$. Choosing $b=(\rho^6-1)/(1+\rho^{10})$ makes the two adjoints degenerate. The constants and this representative are matching choices, with no global uniqueness claim.

**Holomorphic transport.** Form the cyclically based $W_i$ at each cycle site. The local projectors
$$
 P_{c,i}=\frac{W_i+\rho^4 I}{1+\rho^4},\qquad
 P_{w,i}=\frac{I-W_i}{1+\rho^4}
$$
are exactly the colour and weak projectors on this solution. Transport a fundamental by $U_{ij}=(\Sigma_{ij}/V_c)(P_{c,i}\pm\rho^{-1}P_{w,i})$, choosing minus on $E\to B$ alone. The tail uses $\Sigma_{AB}/V_t$. Every normalized transport now equals the identity in this representative, including for weak indices. Reverse transports are available by adjugates divided by the fixed nonzero determinants on the vacuum patch. Use exterior-square transports for tens and dual ones for antifives. Thus contractions can be written as local gauge-invariant polynomials with fixed mass denominators, or holomorphic functions near the chosen nonsingular point. For an operator ending at A use the projectors transported from B. Every correction to these operators has to respect the *site* symmetries. The special equalities of their reduced coefficients are matching conditions. The normalization is not a consequence of holomorphy.

## 3. Matter, chirality and the completed Higgs Gram

For the five ten pairs use the exact $5\times3$ column of [BISECTOR §§8.1–8.4](https://github.com/arivero/dualsm/blob/09a3e94722282261606ba054e3e87cce245e2009/papers/BISECTOR.md). Write $q=\sigma_{\max}(h)^2$ and $H=h^\dagger h$. Stack $h$ on the two complementary rows $k_2$ with $k_2^\dagger k_2=qI-H$. On the stated real algebraic branch the two rows in circular coordinates are $(\sqrt{q-3},-\delta/\sqrt{q-3},0)$ and $(0,0,\sqrt{q-1})$. The holomorphic link and driver prescription of that section needs only visible singlets. Let $\Omega=f(h;k_2)$ with $\Omega^\dagger\Omega=f^2 q I$. Indicate normalized site transports implicitly. At the confined origin use
$$
 W_T=\bar X^T(M X-\lambda\Omega T),\qquad
 W_F=\bar F'{}^T(M_F F'-\mu_F F).
$$
$X$ consists of three active tens at D and two spectators at E. $F'$ consists of three antifives at E, $\bar F'$ of three fives. $F$ denotes the selected $RN$ antifives. Above confinement the $\mu_F$ term is the transported $\bar F' RN$ Yukawa, giving $\mu_F\sim y_F\Lambda_B$. In this graph the underlying coupling at separated sites carries an E-to-B link insertion, so it is renormalizable only *after* link matching. The small $y_F$ hierarchy is consistent with the soft selection. This projection avoids obtaining a large lepton Yukawa directly from a high-scale $X(RN)A_2$ contact suppressed by $\Lambda_B/M_*$.

The exact light isometries are
$$
 T=\sqrt\chi\,T_l,\quad X=\sqrt{1-\chi}\,Q T_l,\qquad
 Q=\frac{\Omega}{f\sqrt q},\qquad
 F=\sqrt{\chi_F} F_l,\quad F'=\sqrt{1-\chi_F} F_l,
$$
$$
 \chi=\frac{M^2}{M^2+\lambda^2f^2q},\qquad
 \chi_F=\frac{M_F^2}{M_F^2+|\mu_F|^2},\qquad
 \kappa=\sqrt{(1-\chi)/q}.
$$
The three mixed ten masses are $M/\sqrt\chi$, two spectator combinations have mass M, and the three heavy antifive pairs have mass $M_F/\sqrt{\chi_F}$. Thus three chiral tens and three antifives remain. The restricted ten quintic is multiplied by $\chi^{5/2}$. The normalized family currents on light tens are $\chi J_a$ before dividing out the common strength. On the exchange site use a global symmetry, or identical allowed representations of F and $F'$ if that symmetry is gauged. The traceless family D moment of $\Omega$ vanishes because its summed squared column metric is scalar. Its vector mass correction is $4g_F^2 f^2 q I$. The active ten component of each light field is exactly $\kappa h T_l$.

Use one first-stage Higgs pair $A_1,\bar A_1$ at B, all nine second-stage pairs $A_2^{ij},\bar A_{2,ij}$ at C and the pair $H_u,H_d$ at A. The first stage of the old chain on the real slice had just one occupied unit direction $B_f/\|B_f\|_F$ in its nonet, with $B_f$ the family exchange matrix. A single intermediate pair realizes that particular light vector. This removes the eight unused poles while preserving the nine-dimensional final source. For example take
$$
 W_H=\bar A_1(M_1 A_1+\nu_1 H_d)+
 \bar A_2\cdot(M_2 A_2+\nu_2\widehat B^2 A_1)
 +M_c H_u P_c H_d,
 \qquad \widehat B^2=\frac{B_f^2}{\sqrt{\operatorname{tr} B_f^4}} .
$$
The normalized tensor denotes the holomorphic real branch, realizable by a scalar driver. The sign of a square root is absorbed into the real coupling. Use complete transported five contractions in the first two terms. The fundamental-sector labels $A_1,A_2,H_d$ denote antifives. The last projector is on the colour component. Weak doublets have exactly one light pair before weak breaking. The normalized down direction is proportional to $(1,-\nu_1/M_1,\nu_1\nu_2\widehat B^2/(M_1M_2))$ and the up doublet is pure $H_u$. Taking $|\nu_1|=M_1/2$, $|\nu_2|=2M_2$ gives $(d_0,d_1,d_2)=(2/3,1/3,2/3)$. Colour triplets have no light pair for $M_c\ne0$. The ratio of the product of colour masses to the product of nonzero weak masses is $D_5=|M_c|d_0$ in this minimal chain, since the rank-one extra column hits the normalized weak null vector with amplitude $M_c d_0$. Other independent triplet masses or split thresholds change this result.

Use the active ten sources $X_1^T U_* X_1 H_u$, $F'{}^T D_* X_1 H_d$ and $y_* X_{1i} F'_j A_2^{ij}$ with ordinary unified index contractions. On the second and third sources project the antifive index of $F'$ to colour and weak components respectively. A single unsplit unified coupling would identify the down and charged-lepton matrices. The projectors are supplied by the same holonomy. At zero matter VEV these terms and their source derivatives do not disturb flatness. The three Yukawa projections are
$$
 Y_u=\kappa^2h^TU_*h,\qquad
 Y_d=\kappa\sqrt{1-\chi_F}\,d_0 D_* h,\qquad
 Y_e=\kappa\sqrt{1-\chi_F}\, y_*d_2 h^T\widehat B^2 .
$$
Summing all canonically normalized down doublet residues with light external matter recovers $|y_*\kappa|^2(1-\chi_F)(h^T\bar h)\otimes I$ in the charged-lepton channel. Thus the original normalized Gram shape and three calibrated shapes are unchanged. The heavy-to-light squared Yukawa strength on a varied antifive leg is $\chi_F/(1-\chi_F)$, with the other legs fixed. The corresponding ten-leg ratio is $\chi/(1-\chi)$ on the mixed mass block. These ratios need no neutral-current angular fit. For $\chi=\chi_F=1/5$ the upper central coupling estimates in §8.5 of the bisector calculation are enlarged only on the down and lepton legs by $\sqrt{5/4}$, giving largest norms below approximately 2.99, 0.78 and 2.36 in the same conventions. The first-stage compression changes only the heavy Higgs spectrum in this matching.

## 4. Soft stability, additional gauge groups and protection costs

There are two distinct ways to implement the signs.

* In the effective soft-spurion formulation use the original visible and sterile preon shifts $\Delta,2\Delta$ and negative elementary matter shifts $-e\Delta$ with $e=1/10$ also on the new vectorlike matter pairs. Work with an isolated gauge and Higgs sector. The light shifts are then $(4\chi/7-e(1-\chi))\Delta$ and $(4\chi_F/5-e(1-\chi_F))\Delta$. At both projections $1/5$ they are $6\Delta/175$ and $2\Delta/25$, strictly positive. All heavy mass gaps must dominate the shifts and the corrections must be smaller than these margins. This is a local sign check.
* In the Abelian realization of [STABLE-FAMILIES §§6–7](https://github.com/arivero/dualsm/blob/568d22b4a0928892c1c74e359db3048e1be76ed1/papers/STABLE-FAMILIES.md), the charged rank-selection matter and the heavy hypercolour anomaly cancellers retain exactly their old D charges. Set $D(\Sigma)=0$. Both light Higgs multiplets at A have charge $+2$. Assign $D(C_A,\bar C_B)=(-1,+1)$ to each compensator pair. Assign $D(X,\bar X)=(2,-2)$ and $D(F',\bar F')=(4,-4)$, and vectorlike D charges on the massive Higgs pairs. The mixed $2T$-normalized coefficients at A and B become $12-14+4-2=0$ and $4-6+2=0$. All other sites cancel pairwise. The total cubic and gravitational D charges are unchanged. The heavy hypercolour pair charges $-5,-7$, three singlets $6,10,14$ and the hidden stationary solution can therefore be retained. No link VEV shifts its D moment. At first order the light charged slopes are $(4\chi/7+2(1-\chi))\xi$ and $(6\chi_F/5+4(1-\chi_F))\xi$, i.e. $12\xi/7$ and $86\xi/25$ at the witness. The sterile slope remains $16\xi/5$ if its multiplets are untouched. These positive messenger shifts apply to a **reserved** massive sector. They do not prove the uniform negative-spectator premise for arbitrary additional elementary matter. Use the separated selection limit and forbid any secondary pairing of an unstable one-species ten with the new positive subspace before selection.

For instance in the second realization set $D(A_1)=D(A_2)=-6$, with conjugates opposite. The second-stage mass insertion and charged-lepton Yukawa are neutral. The first-stage $\bar A_1 H_d$ term and $F' X_1 H_d$ require charge $-8$, the up Yukawa $-6$, and the colour Higgs mass $-4$. In the effective action these can be carried by $(H_-/b)^4,(H_-/b)^3,(H_-/b)^2$, respectively, with $b$ the specified nonzero hidden vacuum magnitude. These formulas are gauge-covariant on that patch. They do not explain unsuppressed Wilson coefficients if all such operators actually arise at a much larger cutoff than b. Either match them near the D-breaking scale, use explicit singlet mediators with their own anomaly and vacuum checks, or regard the first soft-spurion case as the simpler realization. A high-scale expansion with common denominator $M_*\gg b$ would reduce the Yukawa strengths by the corresponding powers. Changing a denominator without paying for the interaction scale does not remedy that suppression.

The visible $SU(2)_F$ family rotations of the A preons have 30 doublets before the D completion. With that completion the two heavy A preons form one family doublet with six hypercolour copies. This cancels $SU(2)_F^2 D$ since $30-5\cdot6=0$ and keeps the mod-two anomaly even. The five rows of $\Omega$ and five drivers are triplets with zero D and family-abelian charge. They add 20 units of family index, no half-integer anomaly. By themselves these fields and the 36 doublets give $b_F=6-18-20=-32$ before any original family links. The original family gauge and vacuum sector must be specified separately and remain anomaly free. All new X and $F'$ messenger fields are singlets of the gauged family group. The Abelian family gauge field is distinct from D. The construction preserves the *visible and symplectic* one-loop sign requirement. It does not claim asymptotic freedom of the family or Abelian factors. The family vacuum is the holomorphic branch of BISECTOR with zero matter VEVs, and real matching of all target matrices. D and F flatness of one part does not prove a global minimum after hidden-sector breaking.

**Selection symmetry.** No assertion that the earlier $\mathbb Z_4^R$ extends unchanged is possible. If every link is R neutral so its determinant can be nonzero, the sum of the five visible mixed R indices in the former conventions is $50-10-50=-10$ modulo four for otherwise R-vectorlike pairs. The monodromy polynomial itself requires R breaking, unless additional charged spurions are introduced. Use the original **Hessian hypothesis** instead of that optional discrete protection. In the compact selection limit a gauged family triplet T cannot pair directly with a family singlet antiten. Protect the sterile triplet by its proper rotation or larger global symmetry. The dangerous additional link- or family-spurion insertions, two-sided mixings, and direct inactive Yukawas must be suppressed once these sectors communicate. Perturbative superpotential nonrenormalization preserves the specified restricted Wilsonian contractions. It is not a symmetry argument for arbitrary UV threshold corrections. For the D completion in particular, protect the hidden driver sector separately or use its stipulated couplings. Do not infer that the old R symmetry forbids every new operator. The absence of large nonuniversal Kähler contacts and the equality of active and spectator masses and mixings across different gauge sites are matching assumptions.

## 5. A further current test from the product gauge bosons

For a fixed SM generator choose a common frame for the external light quark doublets and strip its known colour or weak matrix or unified-normalized hypercharge. Write $u_i^{(n)}$ for normalized site-vector wavefunctions and $g_i$ for site couplings. The new heavy-vector mass eigenstate n has the coupling
$$
 G_n=\chi g_A u_A^{(n)} I+
 \kappa^2[g_D u_D^{(n)}H+g_Eu_E^{(n)}(qI-H)] .
$$
Here $g_D$ is the fourth **visible site** coupling, distinct from an optional Abelian D coupling. The unbroken diagonal mode has $g_i u_i^{(0)}=g_{\rm diag}$ and coupling $g_{\rm diag}I$. For the traceless projection $X_0=X-\operatorname{tr}(X)I/3$,
$$
 (G_n)_0=\kappa^2 (g_D u_D^{(n)}-g_Eu_E^{(n)})H_0 .
$$
All traceless residues are collinear. This predicts their orientation relative to the measured lepton Gram on the common ten frame. The statement only uses absolute norm sums if independent mass rotations must be stripped. There is no new family effect for the unbroken SM currents.

Define
$$
 K_a=\frac{\sum_{n\ne0}\|(G_n)_0\|_F^2/m_{a,n}^2}{\kappa^4\|H_0\|_F^2},
 \quad a=3,2,1
$$
for colour, weak and $SU(5)$-normalized hypercharge. In the canonical product theory the mass-squared matrix is the gauge-coupling conjugate of the graph Laplacian with edge weights $V_{e,a}^2$. The kinetic term of a link gives $V_{e,a}^2(g_i A_i-g_j A_j)^2/2$. For the cycle the weights are
$$
 V_3^2=V_c^2,\qquad V_2^2=V_w^2,\qquad
 V_1^2=(2V_c^2+3V_w^2)/5.
$$
The last equality follows from $2\operatorname{tr}(Y_5^2\Sigma^\dagger\Sigma)$ with $Y_5=\sqrt{3/5}\,\mathrm{diag}(-1/3,-1/3,-1/3,1/2,1/2)$. The coupling factors cancel in the inverse quadratic form of an injection at D and removal at E. The source vector is orthogonal to the massless mode. The tail has no current, and one cycle edge is in parallel with three equal edges in series. This proves
$$
 \boxed{K_a=\frac{3}{4V_a^2},\qquad
 \frac{5}{K_1}=\frac{2}{K_3}+\frac{3}{K_2}.}
$$
This is positive for finite links and nondegenerate h. Even the unknown common normalization cancels in the harmonic relation. It concerns a sum over complete vector poles, or the corresponding low-momentum contact after subtraction of the massless diagonal field. The family vector $J_a$ is a different set of poles. Link kinetic corrections, mixing of the Abelian factors, or new vector sites require matching. The formula is independent of the phases of all mass eigenvectors and of the five gauge couplings at tree level.

## 6. The ordering of scales and the chiral mass determinants

A formal hierarchy is available at weak external couplings. Hold the site-link ratios fixed and nonzero. Below the site breaking scales $V$ confine the two symplectic groups at $\Lambda_A,\Lambda_B$ with weak flip couplings. Require the physical flip masses, $M/\sqrt\chi$ and $M_F/\sqrt{\chi_F}$ below their corresponding confinement scales, all large compared with the soft and electroweak scales. Above confinement the coupling $\bar X\Omega PP/M_{\rm link}$ gives $\lambda\sim c_{\rm strong}\Lambda_A/M_{\rm link}$ up to site transport. At fixed small nonzero $\lambda$ choose $f\sqrt q=f_0$ and $M=\lambda f_0/2$ for the ten witness. This makes the link-induced family mass shift $4g_F^2 f_0^2 I$ independent of the branch. Choosing $g_F f_0\ll M$ keeps the family-current determination below the heavy matter thresholds. Similarly $|\mu_F|=2 M_F$ with $y_F$ weak gives the antifive witness. The Yukawa strengths on the $X_1,F'$ coordinates need not carry an extra factor of $\Lambda_A/V$ or $\Lambda_B/V$. These choices permit a local perturbative regime for sufficiently small probe couplings and controlled intervals. If the microscopic Yukawas are large, their running and the active-copy kinetic splittings require their own precision budget.

Local gauge invariance of the link polynomials is weaker than a renormalizable ultraviolet completion. The determinants, monodromy and transported interactions have high degree. The displayed normalization uses effective matching at the link scale and the specified alignment. It cannot be extrapolated to a parametrically larger common Wilson cutoff with all dimensionless coefficients of order one. No charged site-link chain of elementary ultraviolet mediators is hidden in the index count.

**Threshold accounting.** At a common comparison scale $Q$ above both confinement scales the extra complete colour-index logarithm relative to the three light families receives
$$
 \begin{split}
 L_{\rm matter}={}&5\ln(Q/\Lambda_A)+7\ln(\Lambda_A/|\mu_{\rm flip,A}|)\\
 &+2\ln(Q/\Lambda_B)+3\ln(\Lambda_B/|\mu_{\rm flip,B}|)\\
 &+9\ln(Q\sqrt\chi/M)+6\ln(Q/M)
   +3\ln(Q\sqrt{\chi_F}/M_F)\\
 &+\sum_{r=1}^2\ln(Q/m_{C_r})+\ln\frac{Q^{11}}{|M_c M_1 M_2^9|}.
 \end{split}
$$
This is the leading step approximation for unsplit complete matter, no finite strong thresholds, and all indicated masses in the appropriate windows. The A electric index exceeds the three tens by five. Below its confinement the fifteen-flip pair costs seven. B contributes two above confinement relative to three antifives, and the antiten-flip pair contributes three below confinement. The last line uses the full coloured determinant. Its weak counterpart uses $M_1 M_2^9/d_0$ and excludes one light doublet. Split couplings, higher-derivative thresholds or large differences of scales require a new matching. The total additional high-energy colour index is $5+2+9+6+3+2+11=38$, in agreement with the gauge analysis in §8. Do not count the electric and confined contributions on the same interval.

For equal tail and colour moduli at the illustrative gauge point in §8, the zero-offset assumption $L_{\rm matter}=0$ is a determinant choice, not a simultaneous hierarchy. The charged sector alone can realize its part of that choice algebraically. For example $m_H=M/\sqrt\chi=Q\chi^{-1/5}$ and $M=Q\chi^{3/10}$ give a geometric average Q on the five ten pairs. Choose $M_F=Q\sqrt{\chi_F}$, $|M_c|=Q/d_0$ and $|M_1M_2^9|=d_0 Q^{10}$ for a weak-doublet product $Q^{10}$ and colour product $Q^{11}$. That arithmetic need not satisfy the required confinement ordering or weak flip hierarchy. With $\chi=1/5$ one can instead set both confinement scales to Q and $m_H<Q$ and compensate the induced positive logarithm with explicitly heavier nonet masses or a finite matched offset. The available cutoff and coupling evolution must then be checked.

More sharply, if both confinement scales and the other nominal complete thresholds are Q, three flip and mixed ratios as small as $|\mu_{\rm flip,A}|/Q=|\mu_{\rm flip,B}|/Q=m_H/Q=1/3$ already consume $(7+3+15)\ln3+6\ln\sqrt5\simeq32.29$ units of weighted logarithm. A further factor three on the mixed antifives costs $3\ln3$, exceeding the illustrative 32.76-unit budget of §8. The numerical bound uses the illustrative $\alpha_i\le1/4$ cap. The same section finds a conflicting gauge-only two-loop term at the one-loop matching point. The product construction recovers the *one-loop selection inequality* and normalized tree amplitudes. Establishing a controlled trajectory at the measured gauge couplings, including actual strong thresholds and Yukawa anomalous dimensions, remains open.

## 7. Pole products and individual flavour transitions

Write $C=V_c$, $W=V_w$ in this section and the next. The letter D on a gauge coupling denotes the fourth site, while $g_{\rm diag}$ denotes the unbroken diagonal coupling. Take canonical link kinetic terms and supersymmetric thresholds. We keep the heavy matter mixings of §§3–5 fixed when extracting the gauge response.

Take $SU(5)^5$ with the A–B link $V_t I$ and four oriented cycle links, each with colour modulus $C$ and weak modulus $W$. Write $\rho=W/C$ and let $\omega$ be the relative colour/weak phase around the cycle. Use $\omega=-1$ unless otherwise stated. For each cycle site the incoming and outgoing D moments of the two links cancel. The tail has no traceless moment. This is impossible for full-rank unequal-modulus links on a tree without additional charged condensates. Any leaf forces its single link to have equal singular values, and the argument repeats after removing the leaf.

Use $\operatorname{tr} T_aT_b=\delta_{ab}/2$, $D_g=\operatorname{diag}(g_i)$, and $g_{\rm diag}^{-2}=\sum_i g_i^{-2}$. The normalized massless mode has components $g_{\rm diag}/g_i$. Every site therefore couples with $g_{\rm diag}$ on every unbroken generator. This conclusion requires each representation to be transported with its usual generator normalization, even in the presence of matter mixing. Hypercharge has the conventional $SU(5)$ normalization $\alpha_1=5\alpha_Y/3$.

The colour and weak vector mass matrices are $D_g L_r D_g$, where $L_r$ is a weighted graph Laplacian with weights $V_t^2$ on the tail and $V_r^2=C^2$ or $W^2$ around the cycle. For one broken $(3,2)$ generator the corresponding **ungauged** matrix has tail part unchanged. Its cycle diagonal before adding the tail is $C^2+W^2$ and the nearest-neighbour entries are $-CW$ with twist $\omega$ on the closing link. This follows by adding the two off-diagonal entries of each covariant derivative norm. Define $\mathcal H=|C^4-\omega W^4|$. Let $\Pi_8,\Pi_3$ be products of the four positive masses per unbroken colour or weak generator and $\Pi_X$ of the five masses per broken generator. Then
$$
 \Pi_8=2V_t C^3\frac{\prod_i g_i}{g_{\rm diag}},\quad
 \Pi_3=2V_t W^3\frac{\prod_i g_i}{g_{\rm diag}},\quad
 \Pi_X=V_t\mathcal H\prod_i g_i.
$$
Indeed the tree polynomial is $4V_t^2 V_r^6$. The gauge factors in a cofactor omit the deleted vertex, yielding the reciprocal sum in the pseudodeterminant. For the broken generator eliminate A to remove the tail and multiply the four cyclic eigenvalues $C^2+W^2-2CW\cos[(\arg\omega+2\pi j)/4]$. In particular
$$
 M_{X3}=\Pi_X/\Pi_8=\frac{g_{\rm diag}\mathcal H}{2 C^3},\qquad
 M_{X2}=\Pi_X/\Pi_3=\frac{g_{\rm diag}\mathcal H}{2 W^3}.
$$
These quantities are ratios of determinants. Several poles contribute to each. For a unit current localized on a cycle node, the coefficient of broken vector exchange at zero momentum, after extracting the generator tensor, is
$$
 g_i^2[(M_X^2)^{-1}]_{ii}=\frac{C^6+C^4W^2+C^2W^4+W^6}{\mathcal H^2}
 =\frac{g_{\rm diag}^2}{4M_{X3}^2}(1+\rho^2+\rho^4+\rho^6).
$$
The deleted three-site minor is the open-chain determinant $(C^2+W^2)^3-2C^2W^2(C^2+W^2)$. At A add $1/V_t^2$. A localized coefficient cannot directly be called a proton decay rate. One needs projected currents, relative phases and hadronic matrix elements.

### The exchange between two specific light flavours
 Suppose the bisector matter mass term uses normalized transports along a fixed path per site. The three light quark doublets have site Gram matrices
$$
 P_A=\chi I,\qquad P_D=(1-\chi)\widehat H,\qquad P_E=(1-\chi)(I-\widehat H),\qquad
 \widehat H=h_\delta^\dagger h_\delta/\sigma_{\max}(h_\delta)^2 .
$$
The denominator is q from §3, so $\widehat H=H/q$. The profiles add to the identity. Take two conjugate off-diagonal currents in a common generation frame above weak breaking. The A contribution vanishes and those at D and E are opposite. Thus they have zero projection on the universal massless mode. The coefficient from massive vectors after subtracting that pole is
$$
 \boxed{C_{r,ij}=\frac{3}{4V_r^2}(1-\chi)^2
    |(U_Q^\dagger \widehat H U_Q)_{ij}|^2,\qquad
 \frac{C_{2,ij}}{C_{3,ij}}=\rho^{-2}\quad(i\ne j)}
$$
where the ratio assumes nonzero strength, and spin and group tensors are stripped. The two coefficients refer to the same $Q$ components before independent up and down rotations. Use neutral weak exchange for up labels. For a balanced source $s=e_D-e_E$, solving $D_gL_rD_g x=D_gs$ gives $s^T L_r^+s$. This is the parallel combination of one and three equal links between adjacent D and E. The leaf carries no current. At least one off-diagonal in the up basis must be nonzero. Otherwise $\widehat H$ and $Y_u^\dagger Y_u$ commute. The unique middle eigenvector of $\widehat H$ is the axial direction $v$, which would then be an up eigenvector, excluded by every certified bisector branch. This is a projected current test independent of the arbitrary gauge-coupling split. Extra charged admixtures of the light quark doublets, kinetic operators or unmatched four-fermion terms can spoil it.


### One-loop threshold differences

Use the two remaining adjoint masses in §2. Use running inverses $A_i=1/\alpha_i$ extrapolated in the light theory to comparison scale $Q$. At leading logarithmic order
$$
 A_i(Q)=A_\Sigma(Q)+\frac{1}{2\pi}\sum_s b_i^s\ln(Q/m_s),\qquad
 A_\Sigma=\sum_j\alpha_{5,j}^{-1} .
$$
Here positive $b^s$ means a chiral contribution to $d\alpha^{-1}/d\ln\mu=-b^s/(2\pi)$. For a massive vector including its eaten chiral field the coefficient is $-2T_i$. In order $(1,2,3)$ the broken X multiplet has $(-10,-6,-4)$ per mass, colour vector $(0,0,-6)$, weak vector $(0,-4,0)$ and the two adjoints $(0,0,3),(0,2,0)$. A triplet pair from a five gives $(2/5,0,1)$, a doublet pair $(3/5,1,0)$. Let $D_5$ be the product of all such heavy colour masses divided by the product of all heavy doublet masses, excluding one light doublet pair. It has dimension one. Include all the mixing determinants. In particular an off-diagonal Higgs chain need not have the same heavy singular product as its square diagonal subblock.

With unsplit tens and no further differential thresholds let $d_{ij}=2\pi(A_i-A_j)$. Then
$$
 d_{13}=6\ln(M_{X3}/Q)+3\ln(m_8/Q)+\tfrac35\ln(D_5/Q),\qquad
 d_{12}=4\ln(M_{X2}/Q)+2\ln(m_3/Q)-\tfrac25\ln(D_5/Q).
$$
For split tens one has to subtract their differential threshold sums first. The chiral pairs $Q,U^c,E^c$ of a ten contribute $(1/5,3,2),(8/5,0,1),(6/5,0,0)$ respectively. The two constraints can be written
$$
 (M_{X3}^2 M_{X2}^2 m_8 m_3)^{1/6}=Q\exp[(d_{13}/3+d_{12}/2)/6],
$$
$$
 D_5\,\rho^{15}(m_8/m_3)^{5/2}
 =Q\exp[\tfrac52(d_{13}/3-d_{12}/2)] .
$$
Together with the current test the second equation replaces $\rho^{15}$ by $(C_{3,ij}/C_{2,ij})^{15/2}$. These identities expose the sensitivity to otherwise hidden scalar splittings.

## 8. A conditional numerical matching point

For a transparent one-loop example use the [archived gauge inputs at $M_Z$](https://github.com/arivero/dualsm/blob/a1cffa6db70397dfd5eef17f3b33b45b94862b05/related-papers/code/phys4-koide-rg/note-uv-rg-koide.md#initial-conditions), $(\alpha_Y,\alpha_2,\alpha_3)=(0.01017,0.03378,0.1181)$. Take $M_Z=91.1876$ GeV, $M_S=3000$ GeV, $Q=2\times10^{16}$ GeV and use $(41/10,-19/6,-7)$ below $M_S$, $(33/5,1,-3)$ above it. In this example neglect finite scheme shifts, mass spread in the low supersymmetric spectrum, higher loops and unknown strong finite thresholds. The gauge benchmark is separate from the Yukawa calibration. The inverse couplings are
$$
 A_i(Q)=(25.70042,26.66443,26.45805).
$$
They give $0.463378 Q$ and $36.7594 Q$ for the right-hand sides of the two constraints. In the equal-modulus equal-adjoint case the effective triplet mass must be unusually high or the doublets lower. A different choice uses
$$
 D_5=Q,\quad \rho=36.7594^{1/15}=1.27162149,\quad
 m_8=m_3=\sqrt{M_{X2} M_{X3}}=0.46337755Q.
$$
This fixes $M_{X3}=0.6644645Q,\ M_{X2}=0.3231456Q$, $b=0.2677713$ and $g_{\rm diag} C=0.3676399Q$. To determine the absolute scale take $V_t=C$, equal site couplings and the remaining heavy matter to have zero net colour threshold in this convention. The latter is an assumption on products of masses, including the strongly matched sector. The heavy ten pairs can have geometric mean Q despite two distinct masses. Put $\widehat\Pi_8=\Pi_8/Q^4=2\cdot5^{5/2}(g_{\rm diag}C/Q)^4$ and $\widehat\Pi_X=\Pi_X/Q^5=\widehat\Pi_8 M_{X3}/Q$. Then
$$
 A_\Sigma=A_3-\left[6\ln\widehat\Pi_8+4\ln\widehat\Pi_X+3\ln(Q/m_8)\right]/(2\pi)
 =25.21443 .
$$
Consequently $\alpha_{5,i}=0.19830$, $g_{\rm diag}=0.7059605$, $C=0.5207655Q$, $|k|=0.0485414$. The localized broken current has coefficient $1/(0.61204Q)^2$ on any cycle node. The off-diagonal weak-to-colour ratio is $0.6184$ to four decimal places. This is a matching point for the determinants. The threshold ordering, mixing and masses must also satisfy §6, and the bisector inputs need rematching if the actual thresholds are separated.


### How much room is left?

A check on signs is that the high-energy sum of light-sign coefficients is $-6$. The low-energy colour coefficient $-3$ gains $-44$ from the massive vectors, $+3$ from the adjoint, and $+38$ from heavy matter. The latter counts 15 for five ten pairs, 13 for additional Higgs and messenger pairs, 1 for the ordinary coloured Higgs, 2 compensators, and 7 for the difference between the two electric sectors of index 13 and the low chiral matter of index 6.

If every site must satisfy $\alpha_{5,i}\le\alpha_{\max}$, then $A_\Sigma\ge5/\alpha_{\max}$. For fixed link thresholds a common chiral index $I$ lowered below Q costs $I\ln(Q/m)$ from the budget $2\pi(A_\Sigma-5/\alpha_{\max})$. For illustration choose $\alpha_{\max}=1/4$. At the point in §8 the budget is 32.76. This cap is an illustrative perturbativity criterion. It is not a law or a sufficient condition for reliable running.

Suppose the two strong sectors have a common effective matching scale $\Lambda_h\le Q$ and no finite offset. Suppose the three mixed ten masses satisfy $m_H\le\Lambda_h$, the two unmixed masses $M=m_H/\sqrt5$ as at $\chi=1/5$, and all other threshold products remain as in §8. Then
$$
 \boxed{22\ln(Q/\Lambda_h)+15\ln(\Lambda_h/m_H)+6\ln\sqrt5
 \ \le\ 32.77 .}
$$
In this restricted spectrum one needs $Q/\Lambda_h<3.57$ and $\Lambda_h/m_H<6.45$ even if the other ratio is one. If both ratios are equal, each is below 2.13. Moving 13 five-pair masses lower or separating elementary flip scales from confinement tightens the budget. Heavier compensating thresholds or nonperturbative finite matching can change the conclusion. For unequal site couplings at fixed $g_{\rm diag}$, $\prod g_i$ is minimized by equal $g_i$ by arithmetic–geometric mean on $g_i^{-2}$. The determinant shifts in §8 can only tighten the upper bound on $A_\Sigma$ at fixed dimensionless $g_{\rm diag} C,\rho,V_t/C$ and fixed other thresholds.

**Two-loop warning.** The leading inequality is more restrictive than the one-loop index test suggests. In the supersymmetric expansion of the [NSVZ expression](https://github.com/arivero/dualsm/blob/a1cffa6db70397dfd5eef17f3b33b45b94862b05/lectures/lecture-02.tex#L559-L590), take the anomalous dimension convention $\gamma_R^{\rm gauge}=-\sum_j C_j(R)\alpha_j/\pi$. Retaining only the five visible couplings gives
$$
 \frac{d A_i}{d\ln\mu}=\frac{b_i^{AF}}{2\pi}
 -\frac{\sum_j B_{ij}\alpha_j}{8\pi^2}+\frac{\sum_R T_i(R)\gamma_R^{\rm Yuk}}{2\pi}+\cdots,\qquad
 B_{ij}=4\sum_R T_i(R)C_j(R)-2 C_A b_i^{AF}\delta_{ij}.
$$
With $C_5(5)=12/5$, $C_5(10)=18/5$, $C_5(15)=28/5$, $C_A=5$, the diagonal entries are $(169.2,112,124.4,167.6,153.2)$. Each link supplies 24 to the corresponding off-diagonal entries. The column sums are $w=(193.2,184,172.4,215.6,201.2)$. Thus
$$
 \sum_{ij} B_{ij}\alpha_j \ge \frac{(\sum_j\sqrt{w_j})^2}{A_\Sigma}
 =\frac{4825.00\ldots}{A_\Sigma} .
$$
For the pure visible-gauge correction to be smaller in magnitude than its net one-loop term one needs $A_\Sigma>63.99$. At 25.21443 that correction is at least 2.53 times the net one-loop term. To turn the sum back toward the free point at that order would require
$$
 \sum_{i,R}T_i(R)\gamma_R^{\rm Yuk}\ \gtrsim\
 \frac{4825.00}{4\pi A_\Sigma}-6\simeq9.23
$$
before including gauge interactions of the strong and family groups. Their weak-coupling contributions have the same sign as the adverse visible correction. This gives a threshold for the weighted positive anomalous dimensions. Its attainability needs a separate analysis.

One conditional hierarchy bound follows even without equal couplings. In the truncation with the visible gauge terms alone and all sites active put $a=6/(2\pi),\ d=4825.00/(8\pi^2)$. Then $A'=d A_\Sigma/d\ln\mu\le a-d/A_\Sigma$. Starting at $A_0=25.21443$ the time to $A_{\min}=20$ is at most
$$
 \frac{d}{a^2}\ln\frac{d-aA_{\min}}{d-aA_0}
 -\frac{A_0-A_{\min}}a=2.994\ldots .
$$
The corresponding scale ratio is about twenty. This illustration treats the matched point as a common onset of full-theory running. It should not be read as a rigorous cutoff or a Landau pole. The matching spectrum is spread, the one-loop terms are nearly cancelled by matter, and strong and Yukawa terms are missing. Conversely the formal fact $b_i^{AF}>0$ proves local attraction near zero coupling only for gauge-dominated trajectories with the other couplings controlled. It does not show the point of §8 belongs to that basin.

## 9. A local obstruction to simultaneously decreasing weak couplings

At the matching point there is a stronger constraint than the aggregate gauge-only estimate. It is local to the fourth vertex of the five-site cycle construction. D is the visible site occupied by the three active ten pairs. Take an unbroken product description above all five-site thresholds with only the listed elementary fields. Assume a mass-independent supersymmetric running prescription, canonical fields at the comparison point, no unsuppressed irrelevant interactions, and the leading anomalous dimensions entering the NSVZ numerator. Treat the optional Abelian soft source as decoupled. Use $\gamma^{\rm gauge}=-\sum_i C_i\alpha_i/\pi$ as in §8.

Two links touch D. They have **no renormalizable cubic superpotential coupling** with these charged fields. A term with a single link needs its two open five-type indices saturated. There is no five at D, and a single ten cannot contract one fundamental to a singlet. Two fields at D alone cannot close the open index at the other site. Two parallel links would leave two open indices at C or E, and the two different links need a third link closing a triangle that is absent. The full determinant of one link has degree five. In particular there is no adjoint or reverse link with which to make a singlet coupling. For the D tens themselves, three tens or conjugate tens cannot form a singlet by the center charge. The allowed marginal Yukawas involving them are therefore
$$
 W_Y=\sum_s S_s\,\bar X^T Y_s X ,
$$
for neutral fields $S_s$. The determinant and loop potential of the vacuum construction are higher-dimensional interactions. This section does not approximate their physical matching by a marginal Yukawa above the gauge-breaking scale.

Let d be the common positive gauge cost of each D ten and its conjugate, $d=18\alpha_D/(5\pi)$. Write their Hermitian Yukawa contributions to $\gamma$ as $L,R\ge0$ on their two three-dimensional flavour spaces. They are proportional to $\sum_sY_sY_s^\dagger$ and $\sum_sY_s^\dagger Y_s$ with the same positive constant, up to complex conjugation convention. Define $u=\operatorname{tr}(L+R)/6$. If the total squared norm of these Yukawas is nonincreasing with energy, then
$$
 6u^2\le\operatorname{tr}(L^2+R^2)\le6du,\qquad
 \sum_{X,\bar X}T_D\gamma=9(u-d)\le0 .
$$
For the second inequality differentiate $\sum_s\operatorname{tr}(Y_s^\dagger Y_s)$ with the supersymmetric Yukawa beta functions. Each of the two leg contractions gives its trace of $\gamma^{\rm Yuk}\gamma$ up to the same positive constant. The remaining singlet contraction is nonnegative because the $S_s$ have a positive semidefinite one-loop anomalous dimension. Taking the trace inequality includes arbitrary flavour mixing and no nonzero lower bound on $Y_s$. The first inequality is Cauchy applied to six eigenvalues.

Each link costs $5/2$ units at D. The two link contributions to the D numerator therefore give
$$
 \mathcal N_D=1+9(u-d)-\frac6\pi(\alpha_C+2\alpha_D+\alpha_E) .
$$
A decreasing D coupling requires $\mathcal N_D\ge0$ in the NSVZ numerator test, with its denominator positive. Combining with the previous inequality and writing $A_\Sigma=\sum_i1/\alpha_i$, a necessary condition for simultaneous nonincrease of the gauge coupling at D and the active Yukawa norm is
$$
 \boxed{ A_\Sigma-\alpha_A^{-1}-\alpha_B^{-1}\ \ge\
            \frac6\pi(2+\sqrt2)^2=22.26295\ldots .}
$$
This uses Cauchy for $\alpha_C+2\alpha_D+\alpha_E$. Even at the illustrative $A_\Sigma=25.21443$ with all five couplings at most $1/4$, the right three sites have at most 17.21443 units of inverse coupling. The link contribution alone costs at least 1.29327. At equal site couplings it costs about 1.515. In the first case making D decrease requires $u-d\ge0.03258$ and an increasing norm for the active Yukawas. With the convention $\dot Y=\tfrac12\sum_{\rm legs}\gamma Y$ the inequalities above give $\partial_{\log\mu}\log\sum_s\|Y_s\|_F^2\ge 2(u-d)$ for nonzero total norm, even without imposing monotonicity.

This is a local statement about the leading anomalous-dimension test. In the strictly expanded two-loop expression the additional gauge-denominator term changes the sign test to $\mathcal N_D+5\alpha_D/(2\pi)\ge0$. At the same cap this term is at most 0.199, still less than the 0.293 deficit. Neither sign test excludes a trajectory with a turn at a higher energy. Finite matching, extended charged contents, strong link couplings and higher-loop anomalous dimensions can change the calculation. The site inequality identifies the cost of using marginal Yukawas to change the sign of the running.

## 10. A necessary condition along an entire ultraviolet trajectory

The local sign test can be strengthened. A marginal Yukawa can grow for part of a trajectory that eventually returns toward zero. We now allow such turns. Keep only the marginal charged content of §9. Assume the three active pairs at D have no other gauge interactions and have no other renormalizable Yukawa than the singlet matrices just specified. The neutral singlets can have additional Yukawa interactions. Use one-loop anomalous dimensions and either the NSVZ gauge denominator with that numerator or its strict two-loop expansion. These are **truncated flow equations**. The following claim is about their trajectories while this content stays active above a common input point. The derivation does not assume control of the strongly coupled beta functions.

Let $H=\sum_s\operatorname{tr}(Y_s^\dagger Y_s)$ and $k=1/(8\pi^2)$ in the stated convention. For $H>0$ the two matter contributions have $\operatorname{tr}L=\operatorname{tr}R=kH=3u$. In addition the singlet matrices have Gram
$$
       P_{st}=\operatorname{tr}(Y_s^\dagger Y_t),\quad
       \operatorname{tr}P=H,\quad \operatorname{rank}P\le9.
$$
The singlet anomalous dimensions contain $10kP$ up to transpose convention. The factor ten counts the visible components of the ten inside the loop. Additional singlet Yukawas contribute a positive semidefinite matrix. On contracting the beta function of the Yukawa tensor with its conjugate, with traces over all singlet labels, their contribution to the logarithmic derivative is at least $10k\operatorname{tr}P^2/H\ge10u/3$. The two matter legs contribute at least $2(u-d)$. Thus
$$
 \boxed{\quad \frac{d\log u}{d\log\mu}\ \ge\ \frac{16}{3}u-2d,
          \qquad d=\frac{18}{5\pi}\alpha_D .\quad}
$$
This works with arbitrarily many singlets because their relevant Gram has rank at most nine. It also works when some Yukawas vanish. The identically zero case is treated directly in the gauge numerator.

**Trajectory barrier.** For a trajectory extending to arbitrarily large energies with $\alpha_D\to0$ and bounded marginal Yukawas, a necessary condition at every point of the stated flow is
$$
 \alpha_D\ \le\
 \begin{cases}
 4\pi/129,&\text{one-loop anomalous dimensions in the NSVZ numerator},\\
 4\pi/119,&\text{strict two-loop gauge expansion}.
 \end{cases}
$$
In the first case remain on the positive branch of the gauge denominator. To prove the inequality, suppose the coupling exceeds the relevant bound. Choose a value $a$ strictly between them. There is a last crossing of $\alpha_D=a$, with nonpositive derivative and $\alpha_D\le a$ thereafter. At that crossing the gauge sign inequality, even after dropping the adverse terms from the C and E links, requires
$$
 9u\ge9d-1+\frac{12a}{\pi}-\frac{\nu a}{\pi},
 \qquad \nu=0\ \text{or}\ 5/2
$$
respectively. This implies $u>(3/8)d$ precisely when $(129/4-\nu)a/\pi>1$. The last-crossing condition bounds every subsequent d above by its crossing value. The scalar differential inequality then forces u to increase and become unbounded in finite log time, by comparison with $\dot u=u(16u/3-2d_{\rm crossing})$. A zero Yukawa could not have passed the crossing. This contradiction proves the barrier. No monotonicity of the five gauge couplings along the entire flow, or of any individual matrix element, was imposed.

**Consequences for the one-loop example.** With $A_\Sigma=25.21443$ and all five input values at most $1/4$,
$$
             \alpha_D\ge\frac{1}{25.21443-16}=0.1085\ldots
             >\frac{4\pi}{119}=0.1056\ldots .
$$
Thus neither of these gauge and Yukawa truncations connects the example with the stated cap to a controlled free ultraviolet limit, even with arbitrary singlet Yukawas. The strict expansion would need $A_\Sigma\ge16+119/(4\pi)\simeq25.470$ at the same cap, or a change to the hypotheses. The inequality is necessary only. It also isolates the scale of the missing input. The inverse-coupling deficit is small for the most asymmetric allocation allowed by the cap, and finite thresholds or higher orders may move it. At equal couplings the illustration is much farther beyond the barrier. This is a useful diagnostic for a finite-cutoff proposal. A change of field content or an ultraviolet completion of the irrelevant link and matter couplings requires a new calculation.

### Including the two neighbouring sites

For the strict expansion write $A_j=1/\alpha_j$, $A_*=119/(4\pi)$, $d_*=18/(5\pi A_*)$, $u_*=3d_*/8$. Then $u\le u_*$ everywhere by the same scalar comparison. The nonnegative excess $B=A_D-A_*$ obeys
$$
 B'\le z B-\frac3{\pi^2}(\alpha_C+\alpha_E),\qquad z=\frac{1+9u_*}{2\pi A_*}=0.02367064\ldots .
$$
This follows by bounding the actual positive coefficient $(1+9u_*)/(2\pi A_D)$ by $z$. Suppose each positive Yukawa contribution on the C and E charged legs has largest eigenvalue at most $\Gamma$ throughout the flow. Each site has 14 index units but its D link of index $5/2$ is inert. All strict gauge terms beyond one loop at these sites have adverse sign. Hence $A_j'\le b=(1+11.5\Gamma)/(2\pi)$ for $j=C,E$. Integrating against $e^{-zt}\ge(1-zt)_+$ in forward log time gives
$$
 B(0)\ge F(A_C(0))+F(A_E(0)),\quad
 F(a)=\frac3{\pi^2 b}\left[(1+za/b)\log(1+b/(za))-1\right].
$$
The extra Yukawa cap is needed only for the first $1/z$ log units. At the input cap $\alpha_i\le1/4$, $a+F(a)$ increases for $a\ge4$ since $|F'|\le3/(\pi^2 ba)<1$. Thus $A_\Sigma\ge16+A_*+2F(4)$, giving 26.1538 for $\Gamma=1$ or 26.8793 for $\Gamma=0.2$. Without the extra premise retain 25.4697. Neither figure is a precision exclusion after finite matching. The link superpotential and transported Yukawas include irrelevant interactions whose actual ultraviolet completion can change the charged spectrum and these equations.

### Required budget after rematching unequal sites

**1 January 2027.** The marginal value 25.470 cannot be compared directly to a determinant evaluated at equal couplings. Keep the §8 ansatz, including $V_t=C$, $\omega=-1$, and the other net colour thresholds at zero. Denote the equal-site right side by $S_0$. For fixed $M_S,D_5$ the differences fix $g_{\rm diag}C$ and $\rho$. Both products of vector masses pick up the same factor $[(S/5)^5/\prod_i A_i]^{1/2}$ at unequal couplings with $S=\sum A_i$. Consequently
$$
 S_0=S+\frac5{2\pi}\log\frac{(S/5)^5}{\prod_i A_i}.
$$
Each partial derivative lies between $1-5/(8\pi)$ and $1+5/(8\pi)$ for $A_i\ge4$. For the strict barrier the minimum takes the four other $A_i=4$ and $A_D=A_*$. With the neighbours included, first minimize over $A_D\ge A_*+F(A_C)+F(A_E)$. Even after substitution both neighbour derivatives remain positive since $|F'|\le3/(4\pi^2 b)<0.48$. Hence the minimum again takes all four other inverse couplings at four, now with $A_D=A_*+2F(4)$.

| Necessary condition | Minimum $S$ | Minimum $S_0$ | First $M_S$ in TeV for $D_5=Q$ |
|---|---:|---:|---:|
| Strict | 25.4697 | 25.7458 | 3.7003 |
| Neighbours with $\Gamma=1$ | 26.1538 | 26.4799 | 4.9355 |
| Neighbours with $\Gamma=0.2$ | 26.8793 | 27.2593 | 6.6873 |

The [one-loop calculation](../scripts/response_benchmarks.py) gives $S_0=25.47081$ at 3.32 TeV, insufficient after rematching. At 3 TeV with $D_5=0.3Q$ from changing the doublet product alone, $S_0=25.91222$ clears only the first test. At 7 TeV with $D_5=Q$, $S_0=27.37703$ clears all three. In the stated matching ansatz $d\log(m_8/Q)/d\log M_S=-2/9$ and $d\log\rho/d\log M_S=1/18$, so $d\log(M_{X3}/Q)/d\log M_S=-5/36$. The colour equation then gives $dS_0/d\log M_S>0$. Increasing $A_D$ continuously from the minimizing configuration solves the determinant equation there. This constructs admissible initial data for the inequalities. Existence of a full ultraviolet trajectory remains open. [Issue 34](https://github.com/arivero/dualsm/issues/34)

## 11. How changing the graph alters the constraint

Use cycle B→C→D→B and tails A→B and E→C. Leave A and B unchanged, put three active ten pairs at leaf E, and split five of the nine Higgs pairs as $5_E,\bar5_C$ with mass $\bar5_C\Sigma_{EC}5_E$. Leave four whole at C. Put two complementary ten pairs and three matter five pairs at D. E has index $9+5/2+5/2=14$, C has $15/2+5/2+4=14$, and D has $5+6+3=14$. Anomalies cancel at both new endpoints. A marginal $\bar{10}_E 5_E 5_E$ with distinct five labels and the triangle trace are now allowed by visible gauge symmetry. The former uses three heavy legs and need not induce a new tree light Yukawa. Its auxiliary charges and nodal symmetry need a new assignment. Between sites E and D the new tail-to-cycle current resistance is $V_{EC}^{-2}+2/(3V_a^2)$. Subtract the known tail contribution before the harmonic test. Retaining equal index alone proves neither perturbativity nor the desired texture. A new coupled trajectory analysis is essential.

The five groups realize the index inequality and yield a measured-current consistency test at tree level in a specified matching scheme. The gauge example shows why those facts and a one-loop match do not suffice to establish an ultraviolet trajectory. Additional thresholds, a different graph or interactions beyond the gauge and Yukawa truncation would have to pass the same physical alignment and current tests. Neither the graph nor those gauge inputs determine a unique flavour branch or yield a muon pole mass.


## Appendix. Measuring the family axis in a colour-singlet channel

### Same ten, different generators

Use the [bisector solution §§1–3 and 8](https://github.com/arivero/dualsm/blob/09a3e94722282261606ba054e3e87cce245e2009/papers/BISECTOR.md#2-a-current-measurement-that-distinguishes-the-axes) and the canonical projection of the five-site construction. In the circular frame $(z,\bar z,v)$ define $J=\operatorname{diag}(1,-1,0)$. For real $\delta$,
$$
 H=h_\delta^\dagger h_\delta=
 \begin{pmatrix}3&\delta&0\\\delta&(1+\delta^2)/3&0\\0&0&1\end{pmatrix},
 \qquad \mathcal C=\operatorname{tr}H=(13+\delta^2)/3 .
$$
The transverse determinant is one, with distinct reciprocal eigenvalues $q,1/q$ surrounding the eigenvalue one. Thus $H_0=H-\mathcal C I/3$ has nonzero middle eigenvalue $1-\mathcal C/3<0$. A single massive hypercharge mode $n$ gives $G_n=a_n I+b_n H$ after stripping its generator on the ten, with $b_n=\kappa^2(g_D u_D^{(n)}-g_E u_E^{(n)})$. The following test requires $b_n\ne0$. At least one such pole exists since the site sum is positive. The massless diagonal mode is unsuitable.

Use the same canonical light-field axes for the two Hermitian coupling matrices $G$ (heavy hypercharge) and $J'$ (the neutral family pole after removing any universal trace). Initially take $G$ up to any nonzero real scale and any universal shift. $J'$ need only be proportional to $J$ in the common frame. No subtraction of $\chi$ or absolute gauge coupling is necessary. For $G$ let $\gamma$ be its **middle eigenvalue**, ordered by value. Then
$$
 \{G,J'\}+(\gamma-\operatorname{tr}G)J'
   =\operatorname{tr}(GJ')\,J^2 .                               \tag{I1}
$$
In the two-dimensional plane this is the anticommutator of a traceless Hermitian involution with a Hermitian matrix, after subtracting the trace of the plane. On the axis both sides vanish. Equation (I1) therefore holds after arbitrary common unitary rotations, and for either pole sign. It also holds with the appropriate normalized $J$ after conjugation to a physical right-handed leg.

In the up mass frame let $p_i=(I-J_u^2)_{ii}$, with $\operatorname{tr}J_u^\dagger J_u=2$. For nonzero interference,
$$
 \boxed{1-p_i=
 \frac{2\operatorname{Re}\sum_j G_{ij}\overline{J'_{ij}}
       +(\gamma-\operatorname{tr}G)J'_{ii}}
      {\operatorname{tr}(GJ')}} .                             \tag{I2}
$$
Use $i=t$ and all $j=u,c,t$, keeping the diagonal entry. The three numerators sum to twice the denominator. This uses interference between the two currents. The absolute spectral scale cancels. Adding an unknown universal contact to $G$ cancels too. One can test the off-diagonal entries of (I1) with coherent data.

An independent extraction of the same $p_i$ is possible without a family pole. If $\gamma_-<\gamma<\gamma_+$ are the three eigenvalues of $G$, then
$$
 \boxed{p_i=
 \frac{\sum_j |G_{ij}|^2-(\gamma_-+\gamma_+)G_{ii}+\gamma_-\gamma_+}
 {(\gamma-\gamma_-)(\gamma-\gamma_+)}} .                      \tag{I3}
$$
This is the diagonal of the spectral projector on the middle eigenvalue. Absolute squares alone do not generally determine the three eigenvalues or the relative signs of diagonal residues. In the exceptional case $\operatorname{tr}(GJ')=0$ use (I3). In this model the interference vanishes for $\delta^2=8$, absent among the 48 central bisector solutions.

If $v$ is an up eigenaxis, $p_t$ must be exactly zero or one, depending on the assignment. For $C\ne0$ in the real bisector seed of [equation (R1)](https://github.com/arivero/dualsm/blob/09a3e94722282261606ba054e3e87cce245e2009/papers/BISECTOR.md#1-a-discrete-change-in-the-up-seed), all $0<p_i<1$. A transverse eigenvector would have to be orthogonal to the first row of $T_\delta$ by the third component of its eigen-equation, and parallel to the second row by the nonzero transverse eigenvalue. The two rows have strictly positive scalar product. A pure axis is likewise impossible when $C\ne0$. Thus the normalized result of (I2) is strictly between zero and one for the bisector. At the two earlier simultaneous input-shift examples 27 and 29 it is approximately $0.95302027$ and $0.95584562$ from the published $p_t$. These examples are retrospective. The central $p_t$ values can be as small as $0.00029$, so finite precision matters.

### Total top exchange without an individual heavy-pole assignment

There is a direct scalar check of the inverse-mass-weighted strengths in §7. Use the signed up basis of the bisector calculation, $x_t=1$, and its moment $t$, boost parameter $\beta$ and row norms $a,b$. The matrix $H$ is $F^TF$ in that basis, up to unobservable column phases. The three rows of $F$ are $\sqrt a\,u^T$, $(r+\beta u)^T/\sqrt a$ and the real gauge axis. Thus $u_t/r_t=(1-t)/(\beta t)$ and $r_t^2+u_t^2=1-p_t$. Define
$$
 h_t=H_{tt}=p_t+(1-p_t)
       \frac{a(1-t)^2+\beta^2/a}{(1-t)^2+\beta^2 t^2},
 \qquad S=q+q^{-1} .
$$
On the transverse plane $H^2-SH+I=0$ and on the axis it equals $2-S$. Hence
$$
 \boxed{\quad \sum_{j\ne t}|H_{tj}|^2=S h_t-1+(2-S)p_t-h_t^2.\quad}
$$
This gives the total reduced contact to the other two up flavours after multiplication by $\kappa^4K_a$. It can be evaluated from the bisector certificate before measuring the separate $tu$ and $tc$ amplitudes. A general lower estimate follows by treating the left side as a variance on the three eigenvalues. The two cross terms with the axis of eigenvalue one alone give
$$
 \sum_{j\ne t}|H_{tj}|^2\ge p_t(1-p_t)(1-1/q)^2 .
$$
Both estimates are conditional on the same aligned matter transport. The lower bound is strictly positive on every genuine bisector branch.

### A sign check between quarks and leptons

Use left-handed two-component fields. If the light chiral field of a ten has mass rotation $U_f$, the reduced site shape is $U_f^\dagger H U_f$ and the family shape is $U_f^\dagger J U_f$. A Dirac right-handed current is obtained from the conjugate chiral field by **minus transpose**, for both unstripped vertices. For the hypercharge pole this minus is also present in the physical right-handed hypercharge, so the shape **after stripping that charge** is the positive transpose. There is no analogous hypercharge sign to remove from the family generator.

Define
$$
 A_f=\frac{G_f-\operatorname{tr}G_f\, I/3}
                {\gamma_f-\operatorname{tr}G_f/3},\qquad
 j_f=\sqrt{2/\operatorname{tr}\big[(J'_f)^2\big]}\ J'_f ,
$$
where the denominator in $j_f$ means the trace of the matrix square and the same overall family-pole sign is kept in every channel. In the common left-handed frame
$$
 \operatorname{tr}J H=7-\mathcal C,\qquad
 \operatorname{tr}A^2=\frac{6\mathcal C}{\mathcal C-3}.
$$
The second equality follows from $\operatorname{tr}H^{-1}=\operatorname{tr}H$. In the convention where the left-handed neutral coupling multiplies $+J$,
$$
 \begin{aligned}
 \operatorname{tr}(j_{u_L} A_{u_L})&=\operatorname{tr}(j_{d_L} A_{d_L})\\
 &=-\operatorname{tr}(j_{u_R} A_{u_R})=-\operatorname{tr}(j_{e_R} A_{e_R})\\
 &=3\frac{\mathcal C-7}{\mathcal C-3}
 =7-\tfrac23\operatorname{tr} A_f^2 .
 \end{aligned}                    \tag{I4}
$$
A common sign flip of $J'$ reverses the signed current side only. Products of two of the traces remove it. This sign test is independent of every light mass rotation. The shape $\mathcal C$ can also be measured by the charged-singlet heavy Higgs completion. An overall rescaling of the site generator, even one that reverses the sign of hypercharge, cancels in $A_f$.

In any consistent chiral convention $G_{d_L}=V^\dagger G_{u_L}V$ and similarly for the family generator, for $V=U_{u_L}^\dagger U_{d_L}$. For a heavy charged weak mode let $\mathcal V_n=U_{u_L}^\dagger G_n^{(2)} U_{d_L}$ after stripping the common weak matrix element. Then $\mathcal V_n V^\dagger$ and $V^\dagger\mathcal V_n$ are the respective Hermitian up and down matrices. Their traceless normalized shapes must agree with the corresponding neutral site shapes in (I4). It would be incorrect to take the ordinary traceless part of the rectangular-flavour vertex prior to stripping the CKM transport. Lepton doublets and right-handed down quarks from the antifives have only a scalar site coupling with the universal antifive projection assumed here. They are singlets of this particular ten-family gauge group.

If the up Yukawa is symmetric, choose the common Takagi rotation of $u^c,Q_u$ giving positive masses. In that convention the **unstripped** up-quark matrices satisfy
$$
 G^Y_{u_R}=4(G^Y_{u_L})^T,\qquad
 J'_{u_R}=-(J'_{u_L})^T .
$$
The factor is $(2/3)/(1/6)=4$. Rephasing physical Dirac fermions adds a diagonal unitary conjugation to the transposed relation but cannot change the diagonal signs or the elementwise squared ratios $16$ and $1$. These apply to corresponding helicity residues of one pole with the same charged-lepton source and equal, stripped kinematics, for example $e^+e^-\to t\bar c$ resolved by top and charm chirality. Unknown mass, helicity and kinematic factors would spoil a direct comparison of total widths.

### Separating the colour-singlet source

The most direct prescription is a pole measurement. Isolate a massive **SM hypercharge** mode and a neutral family mode in the same colour-singlet semileptonic amplitudes. Take tree residues or their leading Hermitian reduced vertices after isolating propagator phases. With a fixed polarized charged-lepton source the two quark matrices can each be multiplied by an unknown nonzero real factor, for example their diagonal charged-lepton couplings. Those factors cancel in (I2). The interference still needs a common relative convention and a sign calibration for the diagonal amplitudes. A sum of branching fractions of unrelated resonances alone cannot supply it. At a degenerate pole separate the two currents or specify their independently calibrated linear combinations. Pure colour exchange does not contribute to a lepton source.

There is also a projection for contributions from the SM site poles in a low-energy Wilson tensor. Work with the coefficient of $-(\bar f_i\gamma_\mu f_j)(\bar e_{R,k}\gamma^\mu e_{R,l})$ after stripping unified-normalized physical hypercharges and projecting both family bilinears onto their traceless parts. Here $f=u_L,d_L,u_R$. Call the tensor $\mathcal B_f$. Denote by $H_f$ the appropriate transported shape including the right-handed transpose. The site hypercharge contribution is
$$
 \mathcal B_f^{Y}=\kappa^4 K_1 (H_f)_0\otimes(H_{e_R})_0 ,
 \qquad K_1=\frac{3}{4V_1^2}.
$$
The weak-triplet site has no coupling to $e_R$. To remove exchange of any of the compact family generators on the lepton leg, use
$$
 Q_e=I-j_{e_R}^2-\tfrac13 I,\qquad
 \widetilde G_f=\operatorname{tr}_{e}[(I\otimes Q_e)\mathcal B_f].
$$
In the original real frame $Q_e$ is the transform of $vv^T-I/3$. It has zero trace against each of the three imaginary antisymmetric family generators. Thus, with no site-family kinetic mixing and no other contact,
$$
 \widetilde G_f=\kappa^4 K_1(1-\mathcal C/3)(H_f)_0,\qquad
 \lambda_{\rm middle}(\widetilde G_f)=
          \kappa^4 K_1(1-\mathcal C/3)^2>0 .                     \tag{I5}
$$
This is a nonzero signed normalization of the whole operator. Equations (I2)–(I4) can be used on this matrix. Forming $Q_e$ uses the lepton generator alone. Arbitrary complex off-diagonal entries require phase-sensitive flavour tomography. The sum over all ten-heavy poles in the matter sector is not part of this definition.

**Limit of the contact test.** The contact prescription does not isolate a spin-one exchange by itself. Broken unified generators can mediate crossed quark-lepton processes and colour-triplet scalar exchange can Fierz into the same semileptonic operators. Local strong matching can also supply independent terms. These require explicit separation or a quantitative bound. If the site poles lie above confinement one cannot treat timelike pole couplings to resolved preons as measured couplings to canonical light tens. A sufficient tree pole window would require the relevant pole scales well below the matching scales for the external matter, with electroweak and soft splittings negligible or independently removed. Taking sufficiently small site couplings at fixed large link values may provide such a formal window. At physical couplings this is an additional condition. The low-momentum contact alternative still needs the operator matching just described. A genuine nonuniversal correction to the ten kinetic tensor or a second gauge source mixing into the calibrated current can spoil the identities even when external unitary changes cancel.
