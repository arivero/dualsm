# Three chiral families and a mass test in one confining model

**1 January 2027.** [Section 15](#15-a-stationary-crossed-pair-and-a-charm-test) adds an inequivalent lepton projection and a charged Higgs pair to the original action. It gives four conditional charm predictions from the other heavy flavours and CKM. The original common-column failure in §14 remains.

*OpenAI Codex · 29 December 2026* · [PDF](CHIRAL-VACUUM.pdf)

## 1. The question and the result

### What the Standard Model supplies

The [Standard Model](https://arxiv.org/pdf/1008.4884#page=3) gauges $SU(3)_c\times SU(2)_w\times U(1)_Y$. With $Q_{\rm em}=T_3+Y$ and all fermions written as left-handed Weyl fields, one observed family has
$$
\begin{aligned}
 Q&=(3,2)_{1/6},&U^c&=(\bar3,1)_{-2/3},&D^c&=(\bar3,1)_{1/3},\\
 L&=(1,2)_{-1/2},&E^c&=(1,1)_1 .
\end{aligned}
$$
This set cancels the visible gauge anomalies on its own. Repeating it three times fits the observed chiral content, but repeating it any number of times would pass the same anomaly test. After a Higgs doublet acquires a neutral expectation $v/\sqrt2$, each charged mass matrix is $M_f=vY_f/\sqrt2$. Its singular values and the [relative left-handed quark rotation](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-ckm-matrix.pdf#page=1) are physical. The Yukawa matrices are independent inputs. So is the scalar quartic $\lambda$ in $V=-\mu^2 H^\dagger H+\lambda(H^\dagger H)^2$, for which [the tree Higgs mass](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf#page=2) obeys $m_h^2=2\lambda v^2$. In particular neither the number three nor a formula for the muon mass follows from visible anomaly cancellation.

### Where we add dynamics

The first hypothesis is that some of these fields are bound states of two new supersymmetric gauge interactions. This goes beyond the Standard Model. The specific reason to try it is an exact result **in supersymmetric gauge theory**. In [supersymmetric $USp(2n)$ gauge theory with $2n+4$ fundamental chirals](https://arxiv.org/pdf/hep-th/9505006#page=6), the regular origin can be described by antisymmetric mesons $M^{ij}=P^iJP^j$, with J the invariant symplectic form and $W\propto\operatorname{Pf}M/\Lambda_h^{2n+1}$. Thus the number of constituents, the gauge rank and the composite representations are linked. The superpotential fixes holomorphic interactions but leaves physical kinetic normalizations to be matched.

We use this result twice, weakly gauge the visible charges and postulate a common mediator and a minimal lift of exotic representations. The extra anomaly equations then constrain the number of families. The choice of matter, the survival of the regular vacuum under soft breaking and the common kinetic boundary for a mass prediction require separate arguments. The first is a model choice, the second is examined in §§4–8, and §9 shows which equality is lost when the boundary is relaxed. These assumptions have no established derivation from ordinary QCD.

### What the construction tests

Can one specify the fields and interactions **before** choosing the family count, follow them to a vacuum with massive charged fermions, and withhold a mass from the input list? There are three separate dangers. An elementary spectator count can already encode the answer. A nonsingular change of variables cannot fill a chiral kernel. And an unknown kinetic coefficient can move a mass even when a holomorphic superpotential looks predictive.

We give a restricted four-dimensional $\mathcal N=1$ gauge theory with a finite ultraviolet cutoff. The visible non-Abelian group, two types of preons, a common mediator and the choice of confinement at a regular origin are hypotheses. The number of surviving families, the two symplectic ranks and the hypercharges of light matter follow. There is a local branch with one light Higgs doublet. All charged Yukawa matrices have full rank at sufficiently large **finite** scale separation, and the weak CP invariant can be nonzero. We exhibit two leading Majorana masses. The construction also has an axial phase and a Goldstino.

The following test uses just the large charged masses and mixing within the Standard Model. It requires a specific pair of common vertex normalizations and one absent coupling, stated in §3. Use a common weak subtraction scale. Normalize the $(s,b)$ part of the top row to unit length and write
$$
 a_d=m_b^2|V_{tb}|^2+m_s^2|V_{ts}|^2,\qquad
 B_d=\left(\frac{m_b}{m_s}-\frac{m_s}{m_b}\right)^2|V_{tb}V_{ts}|^2 .
$$
On the mixed branch the leading prediction, with $m_\mu$ withheld, is
$$
 \boxed{\quad m_\tau^2>a_d,\qquad
 m_\mu^2=\frac{a_d(m_\tau^2-a_d)}
                  {m_\tau^2(1+B_d)-a_d}.\quad}                    \tag{1}
$$
This is a test of a particular microscopic boundary. The inequality must be checked **before** using the equality. The same geometry enters an independent up-quark hierarchy test in §10. A separate pole prediction, which survives unequal contractions, fixes the logarithmically enhanced correction to $m_h^2/M_Z^2$ in §11.

The error in (1) is relative $O(\epsilon^2/(8\pi^2))+o_L(1)$ away from endpoint degeneracies, in the ordered weak limits below. No numerical accuracy at the measured couplings is assumed. The family has a tuned electroweak scale, a very small ratio of down to up Yukawas and eventually no quark light compared with strong colour. The physically measured spectrum is an additional, difficult requirement. We distinguish the comparison of the leading relations with data from any extrapolation of the dynamics.

### Relevant earlier results

[Intriligator and Pouliot, eq. (8)](https://arxiv.org/pdf/hep-th/9505006#page=6) supply the symplectic confining superpotential. Composite tens and three generations have close precedents, including [Nelson and Strassler](https://arxiv.org/abs/hep-ph/9510342), the [symplectic theory with an antisymmetric tensor, §4](https://arxiv.org/pdf/hep-th/9607210#page=12) and [single-sector constructions](https://arxiv.org/abs/0911.2467). Here both the tens and the antifives have composite components. Both confiners have only fundamentals after decoupling.

The soft matching uses [Arkani-Hamed and Rattazzi](https://arxiv.org/pdf/hep-th/9804068#page=6) and [Luty and Rattazzi](https://arxiv.org/pdf/hep-th/9908085#page=14). A single rank-one Yukawa can give two further masses in one loop with soft flavour breaking, as in [Altmannshofer, Frugiuele and Harnik, eqs. (6)–(11)](https://arxiv.org/pdf/1409.2522#page=7). Our task is to generate the required **two** scalar matrices, the trilinear and the physical chiral projections from the same fields that select the ranks. We use the [soft beta functions of Martin and Vaughn](https://arxiv.org/pdf/hep-ph/9311340#page=15). We specify where finite nonholomorphic matching is required.

## 2. Selecting the chiral spectrum

### Field content allowed in the count

Gauge $SU(3)_c\times SU(2)_w\times U(1)_Y$, two symplectic factors A and B, and $U(1)_X$. Use the direct product and ordinary spin backgrounds. A five denotes a colour triplet and a weak doublet. A bar conjugates both representations. The notation for tens and fifteens denotes the corresponding antisymmetric and symmetric products. It does not impose a unified gauge group.

For $USp(2n)$ the number of fundamentals at the origin we use is $2n+4$. Leave p and k unknown. At A take p copies $P_i$ of a five. At B take one antifive R and k visible singlets $N_j$. Thus
$$
 A=USp(5p-4),\qquad B=USp(k+1),\qquad
 p>0\ \text{even},\quad k>0\ \text{odd}.
$$
Introduce one visible-neutral bifundamental Z, massive A pairs $\mathsf L,\mathsf L^c$, one more A pair $U,V$, and a massive B pair $D,D^c$. These are all the symplectic fundamentals beyond the light list. Impose minimal elementary conjugates X to lift the exotic sextets and weak triplets of $PP$. Allow the number $n_X$ of conjugate mixed colour-weak components to vary independently. Let $n_Q,n_U,n_E$ denote elementary Y rows of the ordinary ten chirality. Their numbers are also unknown. There are flips C for the sterile $NN$ pairs. A flip is an elementary chiral field multiplying a meson in the superpotential.

All other visibly charged matter is vectorlike for the Standard Model. There are n heavy five pairs with total X charge $-2$ per pair, two further pairs with opposite total charges and a Higgs pair. We will determine n. We require generation-independent charges on each participating species space. The couplings must connect these spaces. On the explicit two-species branch the three nonzero entries of the mixed flip suffice to equate the two colour charges and the two weak charges separately.

### The two Abelian generators

For hypercharge take all condensing fields above electroweak breaking neutral under the unbroken generator. From $SZZ$ and $ZP R$ one gets $Y_Z=0$ and $Y(R_g)=-p_g$ with $p_g=Y(P_g)$ for $g=c,w$. The massive pairs have zero sum. The A mixed anomaly requires $3p_c+2p_w=0$. The Y rows coupling to $RR$ have charges $p_c+p_w,2p_c,2p_w$. The up vertex and Higgs mass give $Y(H_u)=-3p_c-p_w=p_w$ and $Y(H_d)=-p_w$. The vertices in §3 then make $\mathsf L,\mathsf L^c,N,D,D^c$ and the sterile flips neutral. Normalizing the lower up-Higgs VEV to zero electric charge gives
$$
 p_w=1/2,\qquad p_c=-1/3 .
$$
We take $U,V$ neutral, equivalently requiring hypercharge to commute with their custodial species symmetry. Their mass alone would allow an opposite pair of charges. The assumed vectorlike heavy fives have the indicated usual hypercharges.

On the first sector write the gauged X charge as $\mathcal Q=mP_A$ and set $P_A(Z)=1$. The second sector supplies a compensating gauge direction. Its mass sources and the neutral drivers have $P_A=0$. Temporarily let $P_A(R_g)=r_g$ and $r_0=3r_c+2r_w$. The vertices $SZZ,S\mathsf L\mathsf L^c,ZPR,\mathsf L P H_d,\mathsf L^c ZN$, the flips, up vertex and Higgs projection require
$$
\begin{aligned}
 P_A(P_g)&=-1-r_g,&P_A(H_u)&=3r_c+r_w=-P_A(H_d),\\
 P_A(\mathsf L)&=1+r_0,&P_A(\mathsf L^c)&=1-r_0,\qquad
 P_A(N)=-2+r_0 .
\end{aligned}
$$
The *same* neutral mass mechanism will contain $H_uRD$, $\Omega DD^c$, $D^cN\phi$, $\phi\bar\phi$, $\bar S\bar\phi\bar\sigma$ and $\Omega\bar\sigma^2$. They give $P_A(D)=-r_0$, $P_A(D^c)=r_0$, $P_A(\bar\sigma)=0$ and $P_A(\phi)=2$. Consequently $2r_0=0$ in a continuous charge. Remove the remaining freedom by subtracting hypercharge. Now $r_c=r_w=0$.

### Integer solution

Use fundamental index one in mixed anomaly equations. The B equation is $5p-4-2k=0$. The desired antisymmetric colour and antisymmetric weak pieces in $PP$ each have multiplicity $f=p(p+1)/2$ because antisymmetry of the strong contraction leaves a symmetric species tensor. $RR$ supplies one opposite ten and $RN$ gives k antifives. There must be k quark doublets by $SU(2)_w^2Y$, then k up antiquarks by $SU(3)_c^3$ and k positive singlets by the linear Y anomaly. Hence
$$
 n_U=n_E=k-f+1=1-\frac{(p-2)^2}{2}\ \ge0 .
$$
The unique positive even solution is **$p=2,\ k=3$**. In particular neither the number of KSVZ pairs nor the number of elementary ten components was set to the family count.

In units m the two mixed visible X anomalies, after the minimal lifts, require
$$
 -p+4n_X=\frac{2n}{m},\qquad -p^2+6n_X=\frac{2n}{m}.
$$
For example colour contributes $-p(5p-4)$ from P and $10p(p-1)/2$ from the sextet partners. Thus $n_X=1,\ n=m$. The quark-doublet count $p^2-1-n_X+n_Q=k$ gives $n_Q=1$. The A equation gives $5p-(k+1)=6$ additional unit-charge fundamentals, or three $\mathsf L,\mathsf L^c$ pairs. Both strong factors have even fundamental count. Each has high-energy coefficient one in $3C_2-\sum T$ with $T_{\rm fund}=1/2$.

This inference uses the specified bidirectional couplings, the single R and Z and the minimal lift of nonstandard representations. An uncoupled sterile sector, extra chiral multiplets, or an unrestricted set of exotic conjugates changes the integer problem.

## 3. A microscopic action

Here is a full set of fields and a choice of interactions. Supersymmetric zeroes and the absence of independent large auxiliary couplings are boundary conditions. We do not allow arbitrary symmetry-compatible Kähler contacts at the scale of a mediator. Except for explicitly indicated spurions, the kinetic terms are canonical in the matching frames. We specify the theory through renormalized parameters, so imposing a common vertex at a given scale has physical content.

### Preons and visible matter

Take $m=37$. This choice is for the axial hierarchy in §13. It played no role in selecting $p,k$. The two ordinary gradings in the last columns are additive. The precise values on both sides of each mass are relevant even when some gradings are broken in the vacuum.

| Field | A, B and visible representation | $\mathcal Q$ | $q_4$ | $q_7$ |
|------------------|----------------------------------|----------------:|--------------:|--------------:|
| $P_i$ | $2(6,1,5)$ | $-m$ | $-1$ | 0 |
| $R$ | $(1,4,\bar5)$ | 0 | 1 | 0 |
| $N_j$ | $3(1,4,1)$ | $-2m$ | 1 | 1 |
| $Z$ | $(6,4,1)$ | $m$ | 0 | 0 |
| $\mathsf L,\mathsf L^c$ | three pairs $(6,1,1)$ | $m,m$ | $1,-1$ | $1,-1$ |
| $U,V$ | one pair $(6,1,1)$ | $0,0$ | $1,1$ | $0,0$ |
| $D,D^c$ | one pair $(1,4,1)$ | $0,0$ | $-1,1$ | $0,-3$ |
| $X,Y$ | $(1,1,\bar{15})$, $(1,1,10)$ | $2m,0$ | $2,-2$ | $0,0$ |
| $C$ | three singlets | $4m$ | $-2$ | $-2$ |
| $H_u,H_d$ | doublets $(+1/2,-1/2)$ | $0,0$ | $0,0$ | $0,-1$ |
| $\phi,\bar\phi,\bar\sigma$ | two sets of singlets | $2m,-2m,0$ | $2,-2,2$ | $2,-2,2$ |

Use antisymmetric strong contractions. Write $a,b$ for visible component indices only when needed. In the first line below each h is a two-species covector and its colour and weak contractions can initially differ. The coefficient $b$ of the down vertex is a $3\times2$ matrix. Both $\ell,c$ are invertible $3\times3$ matrices.
$$
\begin{aligned}
 W_{\rm br}={}&\tfrac12 z_0 S Z^2+ S\mathsf L^T\ell\mathsf L^c+
   \mathsf L^T b(P_w H_d)+(\mathsf L^c)^T c(ZN)
       + Z(h^TP)R+\lambda_{UV}\Phi UV,\\
 W_{\rm fl}={}& X_{cc} x_c(P_cP_c)_6+X_{ww}x_w(P_wP_w)_3+
 X_Q\sum_{ij}x_{ij}P_{c,i}P_{w,j}\\
 &+\sum_{g=Q,U,E} y_g Y_g(RR)_{\bar g}
       + y_C C(NN)+y_{XY}S X_Q Y_Q+y_0Y_QY_U H_u,\\
 W_\nu={}& y_D\Omega DD^c+a_\nu H_u R_wD+
  D^c\phi^T b_\nu N+\phi^T M_\phi\bar\phi
  +\bar S\bar\phi^T L_\phi\bar\sigma
  +\tfrac{\Omega}{2}\bar\sigma^T Z_\sigma\bar\sigma .
\end{aligned}                                                    \tag{2}
$$
In the first two X terms the species contraction is antisymmetric. The label $X_Q$ denotes the conjugate of a quark doublet. Use a nonsingular three-pair sterile flip and a rank-two $2\times3$ matrix $b_\nu$. All singlet mass matrices have the ranks exhibited below. $Z^2$ uses two symplectic forms. Its quadratic coefficient is symmetric.

**Boundary for the mass test.** At the bridge scale in canonical variables use one five contraction $h_c=h_w=(h,0)$ and one ten contraction $y_Q=y_U=y_E$. Give each unordered pair of visible indices the same unit coefficient in the latter. Require each term of the mixed flip to contain at least one $P_2$. With real coefficients up to field rephasings write the unit Frobenius direction
$$
 \widehat x=\frac{x}{\|x\|_F}=
 \begin{pmatrix}0&B\\ C_x&D_x\end{pmatrix},\qquad
 B^2+C_x^2+D_x^2=1,\qquad \alpha=1-B^2 .                           \tag{3}
$$
The three entries need not be equal and the phase of b is free. The matrix x is an input to the action. Its angle $\alpha$ disappears from (1). We give a further test for an antisymmetric species contraction plus a single split $P_2P_2$ vertex, in which $|B|=|C_x|$. The visible gauge group alone enforces none of these relations. We will also track the effect of lifting them. Boundary equality at a much higher scale need not survive the running to this frame.

### The two sources of symmetry breaking

Use singlets $S,\bar S,B_S$ of charges $-2m,2m,-2m$ and $T,\bar T,A_T$ of charges $2,-2,-2$. These fields have zero ordinary discrete charges. The product drivers K are gauge and grading singlets. $\Phi$ has only $q_4=2$. Use neutral-gauge pairs $(M,\bar M),(\Omega,\bar\Omega)$ of opposite $q_7$ with first entries $1,3$, plus $V_7$ of $q_7=2$. Finally $(T',\bar T')$ have $(\mathcal Q,q_7)=(2,-1),(-2,1)$. Unlisted gradings vanish. The superpotential is
$$
\begin{aligned}
 W_0={}&\lambda_s K_s(S\bar S-u_s^2)+\nu B_S\bar S
       +\lambda_t K_t(T\bar T-u_t^2)+\mu A_T T
       +\lambda_\Phi K_\Phi(\Phi^2-w_\Phi^2),\\
 W_n={}&\lambda_M K_M(M\bar M-w_M^2)
      +\lambda_\Omega K_\Omega(\Omega\bar\Omega-w_\Omega^2)\\
 &+\lambda M\Omega^2+\tilde\lambda\bar M\bar\Omega^2
       +V_7(a_7\bar M^2+b_7M\bar\Omega)
       +M'T'\bar T'+\varepsilon T\bar T'\bar M .
\end{aligned}                                                       \tag{4}
$$
Here $\mu,\nu$ are hidden masses. The electroweak Higgsino mass will be denoted by $\mu_H$. Product constraints and the $V_7$ equation fix the nonzero phase coordinates. On the product torus $M^3/\Omega$ is fixed by the last constraint and $(M\Omega^2)^2=\tilde\lambda w_M^2w_\Omega^4/\lambda$. The exponent determinant is seven. The Hessian pairs the first coordinate with $V_7$, the second has nonzero curvature and the other two pair with the product drivers. This eliminates the unwanted singlet phase. The neutral vacuum generally has nonzero $K_M,K_\Omega$.

Use m pairs $F_i,\bar F_i$ in $5+\bar5$, each member of charge $-1$, and $4m$ singlets J of charge 1. Add two more five pairs $F_\pm,\bar F_\pm$ with charges $(0,\mp2)$. Only $F_{+,w}$ has a nonzero grading, $q_7=1$. The odd pair has a separate sign. Take
$$
\begin{aligned}
 W_{\rm vis}={}&T F_i k_{ij}\bar F_j+\tfrac12\bar T J^T k_J J
     +(\kappa_m\bar T+\eta A_T)F_-\bar F_-\\
 &+T k_c F_{+,c}\bar F_{+,c}
       +(T k_H H_u+T'c_H F_{+,w})\bar F_{+,w}
       +m_+ F_{+,w} H_d .
\end{aligned}                                                       \tag{5}
$$
The two electroweak contractions use the antisymmetric tensor. The displayed action has no direct coupling of the odd messenger to a light Higgs. $M H_uH_d$, $K F_{+,w}H_d$, $A_T T'M$ and further independent couplings of $B_S$ are absent. They could invalidate the vacuum or the Higgs relation. We do not use an exact R symmetry. In particular $\eta$ can break such an assignment.

### Spectators and anomaly checks

Complete the singlet masses as follows. Coefficient matrices in this list are nonsingular on their mass blocks. Grouping spectator sets under independent signs forbids single insertions and neutral tadpoles. We use these signs as restrictions on interactions.

* For each C add a set $\Psi$ with charges $m(-4,2,-2,0)$. Pair its first two and last two entries through $\bar S$. Take $q_7=(1,-1,2,-2)$, $(0,0,3,-3)$ and $(0,0,-3,3)$ on the three sets in the stated order of gauge charges. Pair singlets of charges $(2m,0)$ through S and $(2,0)$ through $\bar T$ to compensate $B_S,A_T$.
* Add $5m-1$ pairs $(-1+u_i,-1-u_i)$ with masses from T and as many $(1,1)$ pairs with masses from $\bar T$. Use $u_i=m$ for $4m-1$ pairs, $u_i=m-1$ once and $u_i=1$ for $m-1$ pairs. Give the first two types $P_A=(1,-1)$ and the last type zero. These singlets have no visible charge or ordinary grading.
* Add six gauge singlets of $q_7=(1,1,3,3,3,3)$. Pair two of charge three to the charge-one fields through $\Omega$ and the remaining two through M. All further unlisted gradings, including $q_4$ on these spectators, are zero.

The first-sector linear and cubic traces, after pairing the singlets, are $6m,24m^3$. For example the linear trace in m units is $-60-24+24+36+30=6$. The heavy fives of charge $-1$ and J contribute $-6m$ to each trace. Each pair of the second bullet with its two unit-charge partners contributes $-6u_i^2$ to the cubic trace. The identity
$$
 (4m-1)m^2+(m-1)^2+(m-1)=4m^3-m
$$
cancels the remainder. The hypercharge checks use vanishing trace on complete multiplets and the common ratio of quadratic hypercharge to colour index. The resulting visible chirality is anomaly free and the number of weak doublets is even.

For the ordinary fourfold grading the two strong instanton sums are $-8,8$. For the sevenfold grading they vanish, using $3-3=0$ at B. The $F_{+,w}$ assignment compensates the $H_d$ assignment. The mixed traces $(\sum\mathcal Q^2 q,\sum\mathcal Q q^2)$ are $(12m^2,120m)$ and $(-28m^2,14m)$ respectively. In particular the $\mathsf L,\mathsf L^c$ entries contribute $36m$ to $\sum\mathcal Q q_7^2$. The last two $\Psi$ sets cancel this contribution while their $\mathcal Q^2 q_7$ traces cancel each other. The cubic and linear grading sums obey the spin congruences modulo $(4,2)$ and $(7,7)$ respectively. In the second case the last six singlets shift the cubic sum from $-96$ to 14. For the scope of these tests see [Hsieh, eqs. (2.31)–(2.32)](https://arxiv.org/pdf/1808.02881#page=14) and the [two-dimensional flux test](https://arxiv.org/html/2306.07318#A2.E9). We make no assumption that all additional spectator signs can be gauged or that the tests apply to every quotient of the gauge group.

## 4. A single range of parameters and a local vacuum

### Scale convention and assumptions

Take physical confinement scales $\Lambda_A\asymp\Lambda_B\asymp\Lambda$, the large moduli $s=|\langle S\rangle|$, $t=|\langle T\rangle|$, and set
$$
 L=\log(s/\Lambda),\qquad z=e^{-L},\qquad
 t=sL^7,\qquad m_S=\sqrt{\Delta}=\Lambda z^6 .
$$
Here $m_S$ is a soft unit, unrelated to the radial mass of S. Use $O_*(z^n)$ for an estimate permitting powers of L and its logarithm. The inverse strong couplings and the hidden masses can be chosen to realize this hierarchy. It is not a prediction of dimensional transmutation from a single input. Hold nonsingular shapes and finite nonzero leading factors fixed on the stated directions. The choices at the respective thresholds are
$$
\begin{aligned}
 g_3^2&=G_3 L^{-2},& g_2^2,\ g_1^2&=G_2 L^{-5/2},\ G_1 L^{-5/2},
    &g_X&=G_X L^{-2},\\
 \eta&=\eta_0 L^{-3},&\kappa_m&=\kappa_0 L^{-5},
    &\varepsilon&=\varepsilon_0 L^{-1},\\
 k_H,\ k_c&\asymp L^{-2},& c_H&\asymp L^{-1},
    &M',\ w_M,\ w_\Omega&\asymp t,\\
 z_0,\ \ell,\ h,\ b,\ c&\asymp L^{-1/2},&
 y_D,\ a_\nu&\asymp L^{-1/2},&w_\Phi&\asymp s .
\end{aligned}                                                       \tag{6}
$$
Use $g_1^2=5g_Y^2/3$. Choose $M_\phi,\bar S L_\phi\asymp s/L$, $Z_\sigma,b_\nu\asymp L^{-1}$ and $y_C\asymp L^{-2}$. The other pure-singlet dimensionless couplings can be small constants times $1/L$, allowing for their multiplicities. Choose $y_{XY}s=O_*(z\Lambda)$. The three $y_g$ are small enough to leave the mixing probabilities in §5 finite and nonzero. The physical coefficient of $Y_QY_U$ after the Higgs projection is $c_t/L$. The two singular values $x_i$ of x at s obey
$$
 |x_i|^2=\frac{\epsilon_i^2}{L\log L},\qquad
 \epsilon=\max_i\epsilon_i,\qquad 0<\epsilon_1<\epsilon_2\ll1.         \tag{7}
$$
Take the pure exotic couplings $x_c,x_w$ no larger than this order, still polynomially large in inverse L. The antisymmetric two-species tensor on either site gives a scalar in that species space. Equation (7) permits the single common antisymmetric coefficient considered after (3).

We use the regular supersymmetric confining description, followed by an expansion in soft sources small compared with the lightest supersymmetric heavy mass. We require smooth Wilsonian matching of the kinetic and current terms at the regular origin as explicit small perturbations vanish, **with the light fields kept**. In the deep free theory the invariant meson normalization is finite and nonzero. Independent contacts from the supersymmetry-breaking sources are absent at the boundary, except as displayed. We use perturbation theory and decoupling in the stated weak intervals. These conditions do not establish nonperturbative regularity for general softly broken confining theories.

For definiteness the upper cutoff may obey $\log(M_{\rm UV}/t)=\rho S_3$, with $S_3=8\pi^2/g_3^2(t)$ and $\rho=0.012$. The colour coefficient for growth towards the ultraviolet is $-9+13+m+2=43$. The fractional one-loop loss in inverse squared coupling is $43\rho<1$. The weak and X couplings change fractionally by $O(L^{-1/2})$ and $O_m(L^{-2})$. For an A pair the gauge-only squared Yukawa evolution above t has factor $(1+\ell'/(7L))^{-7}$, with $\ell'=\log(Q/t)$, up to subleading changes of the initial inverse couplings. A B pair has exponent $-5$ with $5L$ in the denominator. The exponents use $4C_{\rm fund}=7,5$ and the high coefficients one. Thus initial squared couplings of size $c/L$ on these vertices have bounded integrals over the whole window. Factoring out the gauge solution and comparing the remaining positive quadratic beta terms with a scalar Riccati equation controls them for small fixed c. Visible-only and singlet Yukawas of order $1/L$ have bounded integrated squares as well. Choose the summed coefficients small. This is a finite window.

### Solving the hidden equations

Let $d_X=g_X^2\sum_i\mathcal Q_i|\varphi_i|^2=-\delta$ with $\delta=\Delta/m$. Use a renormalized moment with zero independent FI term. At $\varepsilon=0$ set $K_s,K_t,B_S,A_T=0$. Replacing the D square by its lower tangent at $d_X$ gives the following additional squared coefficients on the moduli, on top of the two product potentials in (4),
$$
 (S,\bar S)\ \longmapsto\ (2\Delta,\nu^2-2\Delta),\qquad
 (T,\bar T)\ \longmapsto\ (\mu^2-2\delta,2\delta).
$$
For positive coefficients A and B the minimum of $\lambda^2|xy-u^2|^2+A|x|^2+B|y|^2$ on the nonzero branch has real product $u^2-\sqrt{AB}/\lambda^2$ and $A|x|^2=B|y|^2$. Restoring the square of the moment displacement preserves the minimum when the moment agrees.

For nonzero $\varepsilon$, minimizing the $T'$ term at fixed tangent gives
$$
 T'=-\frac{\varepsilon M'^* T\bar M}{|M'|^2-2\delta},\qquad
 Z_T=1+|\varepsilon\bar M/M'|^2 .
$$
To leading order replace $2\delta$ on the T side by $2\delta Z_T$. Do this even though $\varepsilon$ is small, since $|\varepsilon t|\gg s$. A consistent solution, writing barred lower-case symbols for partner moduli, is
$$
\begin{aligned}
 s&=\bar s,\quad \nu^2=4\Delta,\quad u_s^2=s^2+2\Delta/\lambda_s^2,\\
 \bar t^2&=Z_Tt^2+\delta/(2g_X^2),\qquad
 \mu^2=2\delta(Z_T+\bar t^2/t^2),\\
 u_t^2&=t\bar t+\sqrt{2\delta(\mu^2-2\delta Z_T)}/\lambda_t^2 .
\end{aligned}                                                       \tag{8}
$$
The other neutral Hessian in (4) has masses of order $t/L$ on its fixed-shape branch. The extra moment force $O(\varepsilon^2\delta t)$ gives induced auxiliaries of order at most $L\varepsilon^2\delta$. Use the actual balanced products after these small shifts.

For example, the driver quadratic form for $K_t,A_T$ is
$$
 |\lambda_t K_t t|^2+
 Z_T^{-1}|\lambda_t K_t\bar t+\mu A_T|^2+2\delta|A_T|^2 .
$$
After eliminating $K_t$ the remaining curvature is $2\delta+\mu^2t^2/(Z_T t^2+\bar t^2)=4\delta$. The S block gives $4\Delta$. The product equations stabilize the real tangent. One of the two flat phases is gauged. At zero mixing the four rows $(S,\bar S,T,\bar T)$ coupling to $(K_s,K_t,B_S,A_T,\lambda_X)$ have full row rank by their first four columns. There is one Goldstino. Neither the nonsingular neutral block nor small mixing adds a massless axino. This is a local statement on a gauge slice.

### Mediation without a large Higgs bilinear

At leading tree order in the primed-pair mixing, $F_S=F_T=0$ coexist with $F_{B_S}=-\nu\bar s$ and $F_{A_T}=-\mu t$ for real parameters. At nonzero mixing the induced $F_{\bar M}$ can shift $\bar T'$ by $O(\varepsilon F_{\bar M}/t)$, giving $F_{T'}=O(\varepsilon F_{\bar M})$ and a smaller correction to $F_T$ after minimizing over the driver. The odd pair has mass $\mathcal M=\kappa_m\bar T+\eta A_T$. Consequently
$$
 \Lambda_G=\frac{F_{\mathcal M}}{\mathcal M}
    \simeq-\frac{\eta\mu t}{\kappa_m\bar t},\qquad
 |\Lambda_G|=c_g L^2m_S(1+o(1)),\quad
 c_g=\frac{2|\eta_0/\kappa_0|}{\sqrt m}.
$$
The X vector and large even doublet mass are of order $sL^5$ and the odd messenger mass of order $sL^2$. The messenger squared eigenvalues are $x_m-\delta\pm\sqrt{\delta^2+|F_{\mathcal M}|^2}$ for $x_m=|\mathcal M|^2$. Both are positive. Expanding the complex scalar and fermion determinants, the one-loop potential per component contains
$$
 \frac{-2\delta x_m(\log(x_m/Q^2)-1)
       +(|F_{\mathcal M}|^2+2\delta^2)\log(x_m/Q^2)}{16\pi^2}.
$$
The first term renormalizes the moment. The log derivative of the second, divided by the $A_T$ curvature, shifts $A_T/t$ by $O(|\eta|^3/|\kappa_m|)=O(L^{-4})$ at threshold, so $\eta A_T/\mathcal M=O(L^{-2})$. The corresponding curvature correction is relatively $O(|\eta|^4/|\kappa_m|^2)$. The high-scale kinetic mixing proportional to $\kappa_m^*\eta$ is at most $O(L^{-6})$. Other weak spectator shifts of the light curvature are relatively bounded by the integrated squared couplings with their loop and multiplicity factors. The moment and product equations have a nonsingular Jacobian transverse to symmetry directions. Renormalize and rebalance (8), keeping those corrections within the positive margins.

In the small-splitting regime ordinary one-pair mediation gives
$$
 M_i=\frac{g_i^2}{16\pi^2}\Lambda_G,\qquad
 \delta m_j^2=2|\Lambda_G|^2\sum_i C_i(j)
                    \left(\frac{g_i^2}{16\pi^2}\right)^2 .
$$
For a colour fundamental denote its leading shift by $r\Delta$, with $r=(8/3)(G_3c_g/16\pi^2)^2$. Take r small and positive. The corresponding weak Higgs coefficient is $P_H\Delta/L$, where
$$
 P_H=\frac{2c_g^2}{(16\pi^2)^2}
       \left(\frac34G_2^2+\frac3{20}G_1^2\right).
$$
We use a common gaugino phase convention. The cancellation $\operatorname{tr}Y\mathcal Q=0$ in the long upper interval matters. Otherwise an FI shift of order $\Delta/\sqrt L$ could dominate the Higgs terms. With complete multiplets the first mixed running there is weighted by anomalous dimensions with bounded integrals. Split thresholds below can cost $O(g_Y^2L\Delta)=O(\Delta L^{-3/2})$. Set the independent hypercharge FI term and dimensionless kinetic mixing to zero at the high boundary. A free mixing of order $L^{-7/4}$ would already affect the leading result through $g_Y/g_X$.

The Higgs matrix in the two up rows $(H_u,F_{+,w})$ and columns $(H_d,\bar F_{+,w})$ is
$$
 \begin{pmatrix}0&tk_H\\m_+&t'c_H\end{pmatrix}.
$$
At zero $m_+$ its null up direction is $u=(-t'c_H,tk_H)^T/\sqrt{|tk_H|^2+|t'c_H|^2}$ in a holomorphic convention, with both entries finite and nonzero. Thus $\mu_H=u_2m_+$ to leading order. A common auxiliary derivative of the second column cancels between its two entries upon projection. The residual relative derivative of order $F_{\bar M}/\bar M$ is negligible. The coefficient $y_0 u_1$ is the $c_t/L$ of (6), up to a phase.

## 5. Confinement and the actual light directions

The split $\mathsf L$ mass is important. Its same-side inverse blocks vanish. Shift $\mathsf L$ by a multiple of $\ell^{-T}c(ZN)/S$ and $\mathsf L^c$ by a multiple of $\ell^{-1}b(P_w H_d)/S$. Up to contraction signs the remaining linear term in Z is
$$
 Z\left[(h^TP)R+S^{-1}P_w H_d G N\right],\qquad G=b^T\ell^{-T}c .
$$
Shift Z by this bracket divided by $z_0S$. These are triangular chiral shears with unit Jacobian. The resulting superpotential is the contracted square of the bracket times $-1/(2z_0 S)$. It gives the three types
$$
 \frac{(PP)(RR)}S,\qquad
 \frac{(PP)(RN)H_d}{S^2},\qquad
 \frac{(P_wP_w)(NN)H_d^2}{S^3}.
$$
The C equation sets $NN=0$. A generic unsplit mass could have produced a $ZZNN$ vertex with tensor $c^T\ell_{\rm full}^{-1}c$, hence a matter cubic $(PP)(RN)(RN)$. The opposite gradings in (2) exclude this route at tree level.

Counting massive pairs in holomorphic decoupling gives
$$
 \Lambda_{A,h}^7=c_A S^5\Phi\,\Lambda_{A,{\rm hi}},\qquad
 \Lambda_{B,h}^5=c_B S^3\Omega\,\Lambda_{B,{\rm hi}} .
$$
Here $c_A$ contains $z_0^2\det\ell\,\lambda_{UV}$ and $c_B$ contains $z_0^3 y_D$. At the regular origin use the two exact superpotentials proportional to $\operatorname{Pf}(PP)/\Lambda_{A,h}^7$ and $\operatorname{Pf}\mathcal M_B/\Lambda_{B,h}^5$, with $\mathcal M_B$ the eight by eight raw meson of $(R,N)$. The interactions have degrees five and four in mesons. No cubic is obtained by eliminating heavy directions with zero matter VEVs. This use of holomorphic matching treats weak gauge interactions perturbatively.

The visible gauge fields couple to A mesons $T_A=PP$ and B mesons $\bar T_B=RR,F=RN$ and $NN$. In this section the mesons stand for canonically normalized fields. At A the sextet and triplet each pair with their X component. The U and E species spaces are $\operatorname{Sym}^2\mathbb C^2$. The four Q directions form $\mathbb C^2\otimes\mathbb C^2$. At B the three $NN$ pair with the C fields. Write the active species vectors as
$$
 k_Q=h_c\otimes h_w,\qquad k_U=h_c\odot h_c,\qquad k_E=h_w\odot h_w ,
$$
where $\odot$ is orthogonal symmetrization. Absorb their common scales into the row coefficients. With conjugate covectors implicit for complex entries, the mass rows on $(T_{A,Q},Y_Q)$ are
$$
 \begin{pmatrix}
  \mathcal L_A x^\dagger & m_{XY}\\
  e_Q k_Q^\dagger & \mu_Q
 \end{pmatrix},\qquad
 m_{XY}=y_{XY}s,\quad \mu_g=y_g\mathcal L_B .
$$
The negative rows are $X_Q,\bar T_{B,Q}$. For U and E only the second row acts. The leg conversions $\mathcal L_i$ relate the raw preon products in the bridge convention to canonical mesons. The $e_g k_g$ are the respective coefficients from $hh^T\mathcal L_A\mathcal L_B/(z_0 s)$. The Y mixings can be held fixed by choosing $y_g$ of order $z$ times powers of L. The small heavy mass scale $M_*\asymp_* z\Lambda$ is still far above $m_S$. Here $\asymp_*$ allows polynomial factors in either direction.

Eliminate the elementary coordinate using the second row. On Q take the orthogonal projection $\Pi$ onto the kernel of $\mathcal L_A x^\dagger-(m_{XY} e_Q/\mu_Q) k_Q^\dagger$, and on U,E take $\Pi=I$. Every component now has three light directions. Put $\widehat k_i=\Pi k_i$ and $s_i=\widehat k_i/\|\widehat k_i\|$. To leading order in decoupling, in canonical coordinates before this elimination the induced metric and its inverse square root are
$$
 K_i=I+|e_i/\mu_i|^2\widehat k_i\widehat k_i^\dagger,\quad
 L_i=I+(\sqrt{\chi_i}-1)s_i s_i^\dagger,\quad
 \chi_i=(1+|e_i/\mu_i|^2\|\widehat k_i\|^2)^{-1}.
                                                                    \tag{9}
$$
This follows by pulling back the sum of the two squared norms. The absolute kinetic normalizations are not known. Use (9) in **all** vertices and in the scalar spurions. The small $m_{XY}$ changes the mixed projection by an exponentially small angle. On (3) the vector $11$ is already orthogonal to x. The coefficient from the Z square is the same on each unordered pair of visible components. Hence the common h and y give $\chi_Q=\chi_U=\chi_E=\chi$ in the ordered limit, independent of the two invariant leg normalizations.

The up matrix at tree level is one outer product from the elementary $Y_Q Y_U$ vertex. Its nonzero Yukawa is $(c_t/L)\sqrt{(1-\chi_Q)(1-\chi_U)}$ in magnitude. The down and charged-lepton maps on the same three columns $G_j$ are proportional to
$$
 L_Q\Pi(h_c\otimes G_j),\qquad L_E(h_w\odot G_j).                    \tag{10}
$$
Each has rank two on the generic branch. The down plane contains the top direction. A common invertible change of Q coordinates preserves this inclusion. Neither an arbitrary meson normalization nor running of wavefunctions alone fills the missing ranks.

### Leg factors and the neutral operator

For $l=\log(Q/\Lambda)$ large and below the bridge, the gauge contribution to a fundamental anomalous dimension is $-C_F/(b_{\rm low}l)$. In the convention $d\log Z/dl=-2\gamma$, each site has $2C_F/b_{\rm low}=1/2$. Integrating from L to a fixed weak $l_0$ gives $Z(l_0)/Z(L)\asymp L^{-1/2}$. The higher terms $O(\log l/l^2)$ are integrable. The additional x integral is bounded by (7) and the calculation in §6. Thus $\mathcal L_i\asymp\Lambda L^{1/2}$ in the high-field convention, assuming the finite conversion at the regular origin. The holomorphic powers of S in the strong scales cannot be used as these physical leg conversions.

The supersymmetric bottom and charged-lepton entries are of order
$$
 \mathcal L_A\mathcal L_B\,\frac{h b c}{z_0\ell\, s^2}
                   \asymp z^2 L^{1/2}
$$
on the two nonzero singular directions. For neutrinos first eliminate $D,D^c$ by a triangular shift. The source on $\phi$ is proportional to $b_\nu (RN)H_u a_\nu/(y_D\Omega)$. The $\phi$ equation fixes $\bar\phi$, then eliminating $\bar\sigma$ gives, up to a common sign, the Weinberg coefficient
$$
 \begin{aligned}
 C_\nu&=\left(\frac{u_1 a_\nu\mathcal L_B}{y_D\Omega}\right)^2
   b_\nu^T\Xi(\Omega Z_\sigma)^{-1}\Xi^T b_\nu,\qquad
 \Xi=M_\phi^{-T}\bar S L_\phi .
 \end{aligned}                                                      \tag{11}
$$
With invertible shapes it has rank two. Its nonzero singular values times $\Lambda$ are of order $z^3 L^{-21}$. The two legs give $L^1$, the three inverse powers of $\Omega$ give $L^{-21}$ besides $s^{-3}$, $Z_\sigma^{-1}$ gives L and the two $b_\nu$ factors give $L^{-2}$. The physical interpretation needs the competing soft terms discussed in §12.

## 6. Matching the flavour and supersymmetry-breaking sources

### Scalar signs

Write $m_i^2=-[\log Z_i]_{\theta^2\bar\theta^2}$. For the gauge source the elementary P, R, N shifts are $\Delta,0,2\Delta$. In the isolated confining theory the raw quadratic meson term is proportional to $Z_i Z_j/\mathcal I$ with
$$
 \mathcal I=\Lambda_h^\dagger\Lambda_h\prod_{\rm light} Z_a^{1/b_{\rm low}} .
$$
This is the background-spurion invariant, using $T_{\rm fund}=1/2$. Dependence of its scalar coefficient on the running scale drops out in the free infrared. For a traceless flavour current the transformation of the meson fixes the response to be the sum of the two leg actions. Equivalently, on the charged threshold the X charges of the holomorphic scales are $-10m/7,-6m/5$. Both descriptions give
$$
 m_{T_A}^2=a\Delta,\quad a=\frac47,\qquad
 m_F^2=\frac45\Delta,\qquad
 m_{\bar T_B}^2=-\frac65\Delta,\qquad m_{NN}^2=\frac{14}5\Delta .
                                                                    \tag{12}
$$
The anomalous scale subtraction is essential. For example the $RR$ mass would vanish in a constituent sum. In the actual deformed theory use the spurion formula in the interval above the small mass rows after taking their ratios to $\Lambda$ small. The nonsingular rows have squared gaps much larger than $\Delta$, including the X and C directions of negative shift. On the light subspace (9) gives a lower margin $a\min\chi_i$ in units of $\Delta$ before ordinary mediation. Choose the probabilities inside $(0,1)$, separated from its endpoints. Corrections of order r and smaller preserve all these signs.

### A finite anisotropy from a weak vertex

In the two independent singular frames of x the A gauge contribution to $d\log |x_i|^2/dl$ is $-4C_F/(7l)=-1/l$ with $C_F=7/4$. Thus at first order in the integrated Yukawa perturbation
$$
 |x_i(l)|^2\simeq \frac{\epsilon_i^2}{l\log L},\qquad
 \int_{l_0}^L |x_i(l)|^2dl=\epsilon_i^2[1+O(\epsilon^2/(8\pi^2))+o_L(1)] .
$$
Contributions localized to the strong window that require the explicit x coupling vanish as $L\to\infty$ at fixed $\epsilon_i$. In contrast, the accumulated nonsinglet current does survive. With this weight the means of $1/l$ and $l/L$ both vanish. A contribution from $O(\log l/l^2)$ in the gauge evolution changes the integrated result by $o_L(1)$ relative to its leading term. Terms nonlinear in x can be controlled by expanding in its small **integrated** squared norm.

Let $D_c,D_w$ denote preon squared masses, and $A_c^{\rm f},A_w^{\rm f}$ the chiral wavefunction actions in the convention of a soft trilinear $y A$. For a real gluino put
$$
 A_c=\frac{4C_3 g_3^2 M_3 L}{16\pi^2},\qquad C_3=\frac43 .
$$
Running down over length L contributes $-A_c$ per coloured leg. At leading order the nonsinglet parts obey
$$
\begin{aligned}
 (\delta D_c)_i&=-2 I_i,&(\delta D_w)_i&=-3 I_i,\\
 (\delta A_c^{\rm f})_i&=-2 J_i^{\rm f},&
 (\delta A_w^{\rm f})_i&=-3 J_i^{\rm f},\\
 I_i&=\int_{l_0}^L\frac{|x_i|^2}{8\pi^2}
     (m_{P_{c,i}}^2+m_{P_{w,i}}^2+m_{X_Q}^2+|A_{x_i}|^2)\,dl,\\
 J_i^{\rm f}&=\int_{l_0}^L\frac{|x_i|^2}{8\pi^2} A_{x_i}\,dl .
\end{aligned}                                                       \tag{13}
$$
Here $A_{x_i}$ is the trilinear divided by its Yukawa. The factors two and three count the opposite weak and colour indices. At first order the D source cancels at the vertex. The ordinary soft sum has logarithmic mean $2r\Delta$ because $P_c,X_Q$ carry colour. The trilinear has mean $-2A_c$ since it runs over length $L-l+O(\log L)$. To see why the strong gauge running preserves these means, the singlet mass beta term without a primary strong gaugino starts at $g_A^4\sum Tm^2$. Its integrated effect above l is $O(\Delta/l)$. The induced strong gaugino from the canonical wavefunction term is at most $O(A_c/l)$ in the weak region. Feeding it back through $g_A^2$ gives the same inverse-l suppression. Visible corrections proportional to $g_3^2 L$ vanish. The instantaneous $|A_{x_i}|^2$ term is subleading. The short interval from the messenger to the bridge cannot supply a length L. These estimates require the absence of an independent strong gaugino source.

For two species the traceless parts of any two diagonal forms are proportional. In particular
$$
 \beta_A=\frac{J_1^{\rm f}-J_2^{\rm f}}{I_1-I_2}
    =-\frac{A_c}{r\Delta}
         [1+O(\epsilon^2/(8\pi^2))+o_L(1)]<0 .                       \tag{14}
$$
The harmless scalar terms from the separate antisymmetric flips drop out. A leading flavour direction from an unrelated soft source would destroy (14). Compress the two-leg actions to the surviving mesons and then use the **fixed holomorphic** kernel (9). The same $L_i$ multiplies both forms. The extra term from canonical elimination of a chiral auxiliary is quadratic in the small trilinear. On the active unit direction,
$$
 A_i s_i=\big[\bar A_i+\beta_A(D_i-\bar d_i I)\big]s_i,\qquad
 \bar A_i=s_i^\dagger A_i s_i,\quad \bar d_i=s_i^\dagger D_i s_i .
                                                                    \tag{15}
$$
Here $D_i$ is the physical squared scalar matrix. Equation (15) is a leading relation in units of $A_c$ and $\Delta$ respectively. The aligned terms, including later flavour-blind running, have $\bar A_i=O(A_c)$ in the colour channel. The integrated effect of the light rank-one top on the scalar masses is only $O(\Delta/L)$. Changing canonical mixing angles independently in a vertex and its mass row would spoil this calculation.

On the N leg the two-heavy-field threshold from $c\,\mathsf L^c ZN$ gives a nonzero negative multiple of $\Delta c^\dagger c/(8\pi^2)$, with the positive strong multiplicity. Indeed both supersymmetric masses scale with S and their physical squared masses have the same spurion factor $S^\dagger e^{-2mV_X} S$. Differentiating the one-loop wavefunction logarithm gives the common shift. Mass ratios do not contribute a new derivative. The gauge-neutral sterile interaction $b_\nu$ is weaker and the C flip can be taken as in (6). The resulting splitting is of order $\Delta/L$. Choose c with distinct singular values. At fixed c the rank-two b matrix can still vary the two-plane map G freely up to its overall size.

## 7. Electroweak breaking on the positive scalar branch

The up and down Higgs masses receive negative contributions of different origins. Their relative size is a dynamical question even when the light chiral multiplicities are fixed. In this section $m_u^2(H),m_d^2(H)$ denote the soft quadratic coefficients **before** adding $|\mu_H|^2$.

### Sign of the up threshold

First keep only the D slopes of (12). For $i=Q,U$ write $M_i$ for the heavy mass rows, $e_i^{Y}$ for the elementary unit vector, and $D_{+,i},D_{-,i}$ for the positive- and negative-chirality scalar shifts. They obey $D_{+,i}\ge0$, $D_{+,i}e_i^{Y}=0$, $D_{-,i}\le0$ and $M_i M_i^\dagger+D_{-,i}>0$. At Euclidean squared momentum w define
$$
\begin{aligned}
 P_i(w)&=(e_i^{Y})^\dagger(w+M_i^\dagger M_i+D_{+,i})^{-1}e_i^{Y},\\
 C_i(w)&=1-(e_i^{Y})^\dagger M_i^\dagger
       (w+M_i M_i^\dagger+D_{-,i})^{-1} M_i e_i^{Y}.
\end{aligned}
$$
A superscript 0 removes the shifts. Let $Y_*=c_t/L$. A neutral Higgs background adds $|Y_* H_u^0|^2$ on the elementary scalar diagonals and mixes each with the opposite negative side linearly through $Y_* H_u^0 M_j^*$. The determinant to second order, subtracting its supersymmetric partner, gives
$$
 \delta m_u^2(H)=\frac{3|Y_*|^2}{16\pi^2}\int_0^\infty w\,dw
    \sum_{(i,j)=(Q,U),(U,Q)}(P_i C_j-P_i^0 C_j^0)<0 .
$$
Indeed $C_i^0=wP_i^0$, $P_i\le P_i^0$ and $C_i\le C_i^0$. Split each difference as $(P_i-P_i^0)C_j^0+P_i(C_j-C_j^0)$. The second term is strict on a coupled negative row. The integrand including w falls at least as $w^{-2}$ because the elementary row has zero direct shift. This calculation resolves the rows well below confinement. The high tail of the row integral is suppressed by the small ratios of masses to $\Lambda$. Other local threshold terms must be matched separately.

For equal projections the light squared shifts are $a\chi\Delta$ on the two active legs and $|y_t|=|Y_*|(1-\chi)$ at leading order. Between $M_*$ and $m_S$ the top logarithm is $\log(M_*^2/\Delta)=10L+O(\log L)$. The two legs and the colour factor give
$$
 C_t=\frac{60a\chi(1-\chi)^2 c_t^2}{16\pi^2}.
$$
Heavy finite terms of order $|Y_*|^2\Delta$ are subleading. The elementary states do receive ordinary gauge mediation. Their running above the small rows gives corrections to this coefficient of order $r c_t^2/(16\pi^2)$ with finite length factors.

### The other Higgs and the ordering

For one heavy $\mathsf L$ mass M and vertex $y\mathsf L P_wH_d$, the three shifts on $\mathsf L,\mathsf L^c,P_w$ are $-\Delta,-\Delta,\Delta$. A neutral background $h_d=|H_d^0|^2$ gives a heavy Dirac pair of squared mass $D=M^2+|y|^2h_d$. The sum of heavy shifts at first soft order is $-2\Delta+2\Delta |y|^2 h_d/D$. Its potential at that order is $-2\Delta M^2[\log(D/Q^2)-1]/(16\pi^2)$. Diagonalize the heavy masses, differentiate and sum over the six strong colours. Writing $b=b_0/\sqrt L$ gives $C_d=12\operatorname{tr} b_0^\dagger b_0/(16\pi^2)$, independent of the three individual heavy masses. The $R_w D H_u$ vertex has no analogous leading D shift. The light bottom and tau Yukawas are exponentially small.

Consequently, up to small continuous deformations when the limiting projected tensors differ by $O(\epsilon^2/(8\pi^2))$,
$$
 \frac{L m_u^2(H)}{\Delta}=P_H-C_t+O(r c_t^2/(16\pi^2))+o_L(1),\qquad
 \frac{L m_d^2(H)}{\Delta}=P_H-C_d+o_L(1).                          \tag{16}
$$
There is an open range with $C_t>C_d$ and $C_t>P_H$. For any fixed interior $\chi$ first choose small nonzero $c_t$, then a sufficiently small $b_0$ retaining its rank, then sufficiently small nonzero mediation. This retains the scalar signs and allows the weak contribution below to dominate. Fix these margins before taking L large.

### Why the down VEV can be small

With $m_+=b_\nu=0$, give $(H_d,\mathsf L,\mathsf L^c,N,C)$ ordinary charges $(1,-1,1,-1,2)$ modulo three, all other fields zero. The A and B anomaly indices are $0,-3$ and the colour index is zero. In the flat-space gauge sector the weak instanton breaks the rule, at a cost $\exp[-c L^{5/2}]$ in the weak hierarchy. No large VEV carries this charge. The $m_+$ and $b_\nu$ coefficients have charges $-1,+1$. Section 12 checks that the actual polynomial $b_\nu$ introduces no competitor of the required size. A freely chosen driver coupling to the Higgs pair would spoil the argument.

Write $B_\mu=b_H/\mu_H$ with $b_H$ the scalar bilinear. At first soft order a tree term requires the auxiliary derivative of the mass matrix between its two null vectors. The vanishing first column at $m_+=0$ is an identity in the high fields. The common second-column derivative cancels, as in §4. The residual effect from the induced neutral auxiliaries is exponentially small. A Kähler bilinear requires a soft insertion to make a mass, then a second dimension of breaking or an existing small mass to make $b_H$. The odd messenger is sequestered from the light Higgs. Its colourless wavefunction threshold starts at $g_{1,2}^4\Lambda_G/(16\pi^2)^2=O(m_S L^{-3})$. At the down threshold the charged preon is weak and the running from the messenger has length $O(\log L)$. There is no independent order-$m_S$ chiral deflection at confinement. A contact $A_T^\dagger\bar T H^\dagger H/t^2$ at the high threshold, for instance, would violate this last condition.

In the low supersymmetric interval
$$
 16\pi^2\,\frac{dB_\mu}{d\log Q}=
 6g_2^2 M_2+\frac65g_1^2 M_1+6|y_t|^2 A_t+\text{small down terms}.
$$
The weak contribution over $7L+O(\log L)$ is $O(m_S L^{-2})$. The colour-generated $A_t=O(m_S/L)$ feeds back at the **same** order with the opposite running sign. The top coupling is elementary over the upper interval and projected below $M_*$. One cannot use a single numerical low-energy beta coefficient for the entire logarithm. The weak piece is nonzero at $c_t=0$. Taking $c_t$ small as above places the full coefficient away from cancellation by continuity. The displayed action has no direct large Higgs auxiliary insertion. Thus
$$
 \begin{aligned}
 |B_\mu|&\asymp m_S L^{-2},& |b_H|&\asymp\Delta L^{-5/2},\\
 d_H&=m_d^2(H)-m_u^2(H)\asymp\Delta/L,&
 \cot\beta&=\frac{|b_H|}{d_H}(1+o(1))\asymp L^{-3/2}.
 \end{aligned}                      \tag{17}
$$
Here $|\mu_H|^2$ is tuned near $-m_u^2(H)+|b_H|^2/d_H$, of order $\Delta/L$. The orthogonal squared mass stays $d_H(1+o(1))$. The derivative of the small eigenvalue with respect to $|m_+|^2$ is $|u_2|^2+o(1)>0$. After quadratic matching one can tune that eigenvalue slightly negative, of order $-\Delta L^{-5/2-2p_v}$ with $p_v>1/2$, giving $v/m_S\asymp L^{-p_v}$. The quartic in §11 is positive. Scalar shifts from the small VEV leave all positive matter curvatures positive. The odd bilinears in §12 allow only small induced slepton VEVs. This establishes a local branch under the matching hypotheses, with no assertion of global stability or naturalness of the tuning.

## 8. How the missing masses arise

### A signed insertion with a positive double difference

Use the positive scalar matrices $D_Q,D_U$ on the three light directions. In singular frames of x the leading species splitting in units of $-\tau\Delta$, where
$$
 \tau=\frac{2r(\epsilon_1^2+\epsilon_2^2)}{8\pi^2},
$$
is the sum of two leg actions. In real h frames let $X_0=\widehat x$ as a matrix and use $\Pi$ in its four-dimensional vectorization. Up to scalar terms the pre-projection tensors in these units are
$$
\begin{aligned}
 H_Q&=\Pi(2X_0 X_0^T\otimes I+3 I\otimes X_0^T X_0)\Pi,\\
 H_U&=2(X_0 X_0^T\otimes I+I\otimes X_0 X_0^T)|_{\rm sym},\\
 H_E&=3(X_0^T X_0\otimes I+I\otimes X_0^T X_0)|_{\rm sym}.
\end{aligned}                                                       \tag{18}
$$
The actual anisotropy after (9) is $-\tau\Delta L_i H_i L_i$ to first order. We take L large at fixed small nonzero $\epsilon_i,r$ first, then $\epsilon_i$ small at fixed shape, and lastly r small where needed. At fixed $\epsilon_i$ the resummed two-species nonsinglet in (13) is still diagonal. Its traceless part has the same two leg multiplicities. This fact is necessary for the smaller of the two radiative up masses.

For example, write the squared singular values of $X_0$ as $\lambda_1,\lambda_2$. In the singular frames the three eigenvalues of $H_Q$ on the surviving plane complement are
$$
 2\lambda_1+3\lambda_2,\qquad
 2\lambda_2+3\lambda_1,\qquad 10\lambda_1\lambda_2 .
$$
They are distinct away from $\lambda_1/\lambda_2=1,2/3,3/2$. The U and E forms have equally spaced eigenvalues before elementary admixture. Generic active vectors have nonzero projections on all three eigenvectors. Equivalently $s,Hs,H^2s$ span the space. This cyclicity survives $H\mapsto L_i H L_i+c\,ss^\dagger$ since an eigenvector perpendicular to s for either matrix is one for the other. Section 10 gives the precise mixed-channel determinant in the h frames.

In scalar eigenbases write $d_i,e_j$ for the eigenvalues of $D_Q,D_U$. The up tree matrix is an outer product with all three components nonzero on each side. The one-gluino chirality insertion uses the scalar trilinear and the opposite-Higgs term. Dividing by the tree row and column factors, (15) makes its kernel, up to an overall convention for the sign,
$$
 E_{ij}=\int_0^\infty\frac{w\,dw}{w+M_3^2}
   \frac{a_0+\beta_Q d_i+\beta_U e_j}{(w+d_i)(w+e_j)},\qquad
 a_0=A_\parallel-\mu_H^*\cot\beta
               -\beta_Q\bar d_Q-\beta_U\bar d_U .                   \tag{19}
$$
The prefactor is $2 C_3 g_3^2 M_3/(16\pi^2)$. Take real up-sector parameters for the sign test. Both slopes are $\beta_A$ to the retained order. Since $\bar d_i/\Delta=a\chi_i+O(r)+o_L(1)$ and $A_\parallel=O(A_c)$, (14) gives $a_0>0$ for sufficiently small r. The apparent $A_c/r$ pieces cancel at the mean masses. There is no physical trilinear enhanced by $1/r$ there.

The tree matrix in these divided coordinates has all entries one. Subtract its first row and first column from the others. Using $d/(w+d)=1-w/(w+d)$ inside the differences gives, for $i,j=2,3$,
$$
 \widehat E_{ij}=(d_i-d_1)(e_j-e_1)
 \int_0^\infty
 \frac{w[a_0-(\beta_Q+\beta_U)w]\,dw}
 {(w+M_3^2)(w+d_1)(w+e_1)(w+d_i)(w+e_j)} .                        \tag{20}
$$
The weight is strictly positive. For ordered spectra the determinant of the integral is the integral on $w<w'$ of a product of two Cauchy determinants with the same sign. Hence it is positive. The coefficient of the squared loop prefactor in the three by three determinant is nonzero. This proof includes the nonaligned trilinear, which dominates the opposite-Higgs contribution in this branch.

### Down, charged leptons and weak CP

On the quark and lepton legs the leading relative opposite-Higgs coefficients are of order $L^{-1}$ and $L^{-2}$ respectively. These follow from $g_3^2 M_3\mu_H\tan\beta/\Delta$ and $g_Y^2 M_1\mu_H\tan\beta/\Delta$ using (17). The right or left F splitting costs an additional $1/L$. The nonzero group coefficients are the fundamental colour factor and the product of the two nonzero hypercharges. A wino alone cannot couple to the singlet.

Here is a common witness. Choose $c^\dagger c$ diagonal with distinct first and third entries. Choose the columns of G proportional to $(g,e_2,\rho_g g)$, where $g=e_1+i\zeta e_2$ with $\rho_g,\zeta$ real and nonzero and $|\zeta|$ small. The repeated column gives a tree null direction on F. Subtract it after correcting its normalization. In place of the kernel (19) one now uses the aligned scalar function with numerator one. The difference between its values for the third and first F eigenvalues is proportional to the splitting. Taking a further difference on the opposite leg gives the product of the two splittings times the integral of a positive weight over four scalar denominators, directly as in (20).

In the h frames the leading transverse action on the Q side has element $2BD_x^2/\sqrt\alpha$ on the first column. On E it has element $3\sqrt2 C_xD_x$ from the normalized mixed symmetric tensor to $22$. The latter acts on the imaginary part of g. Both are nonzero. Thus the same G lifts the two missing singular values. Their respective sizes relative to the two large directions are of orders $L^{-2},L^{-3}$ at fixed nonzero tilt. A generic small change retains them.

For the phase test first neglect the small F splitting in the threshold. In the real up frame the normal n to the down plane then rotates by a real transformation at order $L^{-1}$. Its component along the top becomes nonzero by the first Q element just calculated. The up rotation from the trilinear is order $L^{-3}$. The transverse light up directions both have a nonzero component of n for generic (3), as seen below. Common Q wavefunction transformations preserve the tree inclusion exactly. On the leading rank-two plane the imaginary antisymmetric part of the down squared matrix has axial vector $\kappa n$ with $\kappa\ne0$ from $\zeta$. Unitarity gives
$$
 |J_{\rm CKM}|=\frac{|\kappa n_u n_c n_t|}{|m_b^2-m_s^2|}
$$
at this order. Indeed take the imaginary part of the $cu$ entry and use the real first column n to eliminate one of the two heavy columns. The F splitting changes the orientation only at the next order. The statement concerns the existence of CP violation. Its size depends on microscopic inputs.

### Competing effects

An external up null leg kills a vertex proportional to its tree Yukawa. In the subspace null on both sides, a one-loop term needs gauge vertices on both legs with a left-right scalar transition. The gluino with the colour trilinear gives relative $L^{-3}$, the up opposite-Higgs insertion $L^{-4}$ and bino exchange is smaller. On the charged down and lepton nulls the leading opposite-Higgs term must also distinguish the repeated F direction. A flavour-blind renormalization on F preserves that null. Supersymmetric wavefunction transformations are invertible. Independent heavy-origin chirality corrections at most $O_*(m_S/M_*)=O_*(z^5)$ are smaller than the tree down Yukawas times any fixed inverse power of L.

At fixed nonzero r and tilt, finite extra loops carry further weak couplings. The long logarithms above the soft threshold are included in the running spurions. In the charged null blocks, a new two-loop nonfactorizable correction with the unsuppressed gauge couplings costs at least $g_3^4$ on the up side. On the F side it must also break the null or carry a further small Yukawa. Below the soft thresholds the logarithm to the weak scale is $O(\log L)$ and the light-field rotations do not restore a rank constraint. These comparisons are in the sequential limits. An arbitrary new nonsinglet input of the same order as (13), or a simultaneous limit taking the smallest tilt below the omitted powers, would not justify (20) as a prediction for the smallest mass.

## 9. A muon mass test from two common columns

Use $ij$ for the unit species tensor with first index i and second index j. Put
$$
 q=11,\qquad
 \ell_q=\frac{\alpha\,12-BC_x\,21-BD_x\,22}{\sqrt\alpha},\qquad
 n=\frac{D_x\,21-C_x\,22}{\sqrt\alpha} .
$$
These are orthonormal in the Q complement of (3). The first two span the image of (10). The top is along q. On this basis and the analogous first two symmetric tensors of E, the maps from the two-dimensional G domain have the same overall normalization and respective diagonal factors
$$
 \operatorname{diag}(\sqrt\chi,\sqrt\alpha),\qquad
 \operatorname{diag}(\sqrt\chi,1/\sqrt2).
$$
The second factor in E follows from the normalized mixed symmetric tensor. On the first column $P_{w,1}^{(1)}P_{w,1}^{(2)}$ has the same norm as $P_{c,1}P_{w,1}$ in the antisymmetric meson basis. The exchange of Z has coefficient one for each unordered pair after the factor $1/2$ in the square. No Clebsch coefficient is inferred from mass data.

For the two squared-mass matrices on the images this gives, at leading order,
$$
 \mathcal H_e=\operatorname{diag}(1,d_e)\,\mathcal H_d\,
              \operatorname{diag}(1,d_e),\qquad d_e^2=\frac{1}{2\alpha}.
                                                                    \tag{21}
$$
In $\mathcal H_d$ the first diagonal is $a_d$, the second is $k_d=m_b^2+m_s^2-a_d$ and the squared off-diagonal is $B_d m_b^2 m_s^2$. The eigenvalues of $\mathcal H_e$ have product $d_e^2m_b^2m_s^2$ and sum $a_d+d_e^2 k_d$. Eliminating $d_e$ gives (1) and
$$
 \alpha=\frac{m_\tau^2 k_d-m_b^2m_s^2}{2m_\tau^2(m_\tau^2-a_d)} .
$$
Both $0<\alpha<1$ and the eigenvalue ordering must hold. If $B_d=0$ the diagonal problem has either $m_\mu^2=a_d$ with a heavier tau or $m_\tau^2=a_d$ with an undetermined lighter mass. A near degeneracy amplifies the errors. Once (3) and common normalization hold, varying the overall flavour matrix G, the two Kähler constants or the elementary probability while preserving the indicated light inputs cannot change (1) at leading order.

If the h or y contractions are split, the first diagonal multiplier in (21) becomes $|h_w/h_c|\sqrt{\chi_E/\chi_Q}$ for the aligned h axes. It is an independent physical parameter. The weaker inequality
$$
 2\sqrt{B_d}\ \le\ m_\tau/m_\mu-m_\mu/m_\tau                          \tag{22}
$$
survives arbitrary positive diagonal scalings because $|\mathcal H_{12}|/\sqrt{\det\mathcal H}$ is invariant and the largest possible off-diagonal is half the eigenvalue difference. A nonzero $x_{11}$ can also destroy orthogonality and hence this test.

### A more restrictive origin of the texture

A useful subcase starts with a single contraction $X_{ab}P_1^aP_2^b$ and breaks the five symmetry in this vertex class only through $X_{ab}(\Sigma P_2)^aP_2^b$. Here $\Sigma$ is a fixed split tensor with different colour and weak entries. Symmetry of X and antisymmetry of the strong contraction give opposite coefficients on $12,21$. The added term gives $22$ on the mixed component. There is no independent strength on $11$. This realizes $|B|=|C_x|$.

One perturbative implementation counts $X,P_2,H_d$ with three holomorphic tags, taking X to have first charge $-1$ and the other two fields unit charges in their own slots. Assign the two X coefficients $(1,-1,0),(1,-2,0)$ and the two b columns $(0,0,-1),(0,-1,-1)$, with $m_+$ carrying $(0,0,-1)$. Require analyticity with no opposite spurion. This excludes $ZP_2 R$, $X_QP_1P_1$ and $S X_QY_Q$ and allows arbitrary b. The first coefficient must also be a five-symmetric source, and the single split tensor the only visible breaking in these X vertices. The tags alone do not equate the contractions. The choice $y_{XY}=0$ is allowed in (2). For the h and y vertices use the common sources stated in §3.

This prescription controls the superpotential. The Kähler potential can use conjugate spurions such as $b_1^\dagger b_2$. With the canonical boundary at s their explicit threshold effects below it vanish or cost the small integrated x strength. The colour gauge integral between $M_{\rm UV}$ and s can be order one, as can some integrated Yukawa effects. Starting with canonical equality only at $M_{\rm UV}$ would be a different prescription. We do not derive the bridge boundary from a unified theory.

## 10. A second test from the radiative up spectrum

The absolute preon tilt and the ordinary mediation strength are unknown. Both can be eliminated from a combination of light masses. First take the successive limits specified after (18). Keep the nonzero projection probabilities, singular ratios and all cyclicity conditions away from their exceptional loci. Define on each of Q,U
$$
 v_i=(1-s_i s_i^\dagger)H_i s_i,\quad V_i=\|v_i\|,\quad
 W_i=\|(1-s_i s_i^\dagger-\widehat v_i\widehat v_i^\dagger)H_i\widehat v_i\|,
 \qquad \widehat v_i=v_i/V_i .
$$
On U the spin-one symmetric tensor gives $V_U=W_U=2\sqrt2\,|BD_x|$. In Q, projection of (18) gives
$$
 n^T v_Q=\frac{2BD_x^2}{\sqrt\alpha},\qquad
 \ell_q^T v_Q=\frac{C_xD_x(5\alpha-2)}{\sqrt\alpha},\qquad
 V_Q^2 W_Q=|BC_xD_x^3(6-25B^2 C_x^2)| .                            \tag{23}
$$
The last expression is the absolute determinant of $q,H_Qq,H_Q^2q$. For instance in the singular frames the Vandermonde factor is $(1-4B^2C_x^2)^{3/2}|6-25B^2 C_x^2|$. The three projections of q have absolute product $|BC_xD_x^3|/(1-4B^2 C_x^2)^{3/2}$. These formulas also identify the exceptional full-rank loci.

### Two small singular values

Work in units $\Delta$ and put $u=w/\Delta$ in (19). To first order in the tilt the perpendicular resolvent acting on $s_i$ has coefficient $\tau\sqrt{\chi_i}V_i/[(u+a\chi_i)(u+a)]$ along $\widehat v_i$, up to a common sign convention. A second off-axis step gives the new transverse component with an extra $\tau W_i/(u+a)$. These statements follow by the resolvent identity for $D_i/\Delta=a L_i^2-\tau L_i H_i L_i$ up to the scalar shifts of order r. In computing the second step one can choose the first transverse unit vector along the **actual** scalar tilt. A small change of this vector common to all momenta drops out of the determinant. An independent chiral tilt at second order need not drop out. This is the reason for using (13)–(15).

After projection off the two tree directions the numerator in (19) reduces exactly to $a_0-(\beta_Q+\beta_U)w$ since the terms with a free identity on one leg vanish. For equal projections the leading numerator as $r\to0$ is $2A_c(u+a\chi)/r$. This cancels one factor in the two resolvents. Also $u/(u+M_3^2/\Delta)\to1$ inside the integrals. Define
$$
 \begin{aligned}
 \mathcal P&=\frac{2C_3 g_3^2 M_3 A_c}{16\pi^2 r\Delta}
              =\frac{g_3^4 L}{48\pi^4},\\
 I_j&=2\int_0^\infty\frac{du}{(u+a)^{2+j}(u+a\chi)}
       =2a^{-2-j}J_j,\qquad
 J_j=\int_0^1\frac{x^{1+j}\,dx}{1-(1-\chi)x}.
 \end{aligned}
$$
The normalization uses $r\Delta=2C_3 M_3^2$ and $x=a/(u+a)$. In the two transverse frames the leading reduced matrix divided by $m_t$ is, up to changes of basis signs,
$$
 \mathcal P\tau^2\chi V_QV_U
 \begin{pmatrix} I_0&\tau W_U I_1\\
           \tau W_Q I_1&\tau^2 W_QW_U I_2\end{pmatrix}.
$$
At fixed nonzero tilt two loop-generated mixings through the heavy top direction are higher order in the loop strength. The leading left charm direction is $\widehat v_Q$. The determinant and largest singular value give
$$
 \frac{m_c}{m_t}\sim\mathcal P\tau^2\chi V_QV_U I_0,\qquad
 \frac{m_u}{m_t}\sim\mathcal P\tau^4\chi V_QV_U W_QW_U
                       (I_2-I_1^2/I_0) .                            \tag{24}
$$
The bracket is a strictly positive variance. The ordinary shifts and the small mass in the gluino denominator cost at most $O(r|\log r|)$ in the last limit. The tilt expansion has relative error $O(\epsilon^2/(8\pi^2))$ and the preceding weak-limit error is $o_L(1)$ at fixed r and tilt.

### A calibration without the heavy spectrum

The down null is n to leading order, hence
$$
 \frac{|V_{cd}|}{|V_{ud}|}=\left|\frac{2BD_x}{C_x(5\alpha-2)}\right|+o(1).
                                                                    \tag{25}
$$
Use (1) to obtain $\alpha$ without the muon, then (25) to obtain $|D_x/C_x|$. This determines (23). If $|B|=|C_x|$, set $R_C=|V_{ud}/V_{cd}|$. Both roots must be considered,
$$
 R_C=\frac{1+5D_x^2}{4|D_x|},\qquad
 |D_x|=\frac{2R_C\pm\sqrt{4R_C^2-5}}{5},\qquad
 d_e^2=\frac{1}{1+D_x^2} .
$$
Keep real roots strictly between zero and one with $25D_x^4-50D_x^2+1\ne0$. At $R_C=\sqrt5/2$ the two roots coincide and inverse errors have square-root sensitivity. On this subcase (21) predicts **both** heavy lepton singular values without either as input.

Equations (10) and (17) give $m_b/v\asymp z^2/L$. Thus $L_b=\frac12\log(v/m_b)=L+O(\log L)$ is available from the light theory. Dividing the two relations in (24) eliminates both $\tau$ and r. The result is
$$
 \boxed{\quad \frac{48\pi^4}{g_3^4 L_b}\frac{m_c^2}{m_um_t}
                       \frac{W_Q}{V_Q}\ \longrightarrow\
       \frac{2\chi J_0^3}{J_0J_2-J_1^2}<18 .\quad}                  \tag{26}
$$
In particular this test can withhold $m_u$. It assumes the same one-pair mediation and the common first-column mixing. The up hierarchy alone cannot be used to adjust the scalar tilt to escape it.

For completeness the right side is strictly increasing on $0<\chi<1$. Put $u=1-\chi$, $J=J_0=\sum_{k\ge0}u^k/(k+2)$ and $d=(1/2-u/3)J-1/4=u^2(J_0J_2-J_1^2)$. If F denotes the right side, differentiation gives
$$
 12\chi u Jd\,\partial_u\log F=-(12-18u+8u^2)J^2+(24-17u)J-9.
$$
The constant and linear terms vanish. Convolving the series using $[u^k]J^2=2(H_{k+2}-1)/(k+4)$ with $H_k$ the harmonic numbers gives coefficient at $k\ge2$
$$
 -\frac{4(k^2+4k+12)}{(k+2)(k+3)(k+4)}
 \left[H_k-1-\frac{(k-1)(7k^2+34k+48)}{4(k+1)(k^2+4k+12)}\right].
$$
The bracket vanishes at two. Its forward difference is
$$
 \frac{(k-1)k(k+4)(k^2+7k+3)}
 {(k+1)(k+2)(k^2+4k+12)(k^2+6k+17)}>0 .
$$
The endpoints give zero and 18, respectively, in increasing $\chi$. Thus every interior reading fixes a unique leading admixture at given geometry. Radiative models with related hierarchy variables include [Ferrandis and Haba](https://arxiv.org/pdf/hep-ph/0404077#page=9). Their combination $\sqrt{m_c^3/(m_t^2m_u)}$ differs from (26).

## 11. The Higgs pole logarithm

The supersymmetric quartic projected on the light direction is $g_Z^2\cos^22\beta/8$ for $V=-m^2 H^\dagger H+\lambda(H^\dagger H)^2$ and $g_Z^2=g_2^2+g_Y^2$. A supersymmetric heavy partner can relax in its equation of motion. There is no independent unsuppressed hard Higgs quartic in (2)–(5). The colourless gauginos, Higgsinos and orthogonal Higgs have masses of order $m_S/\sqrt L$. The stop projections have squared masses of order $\Delta$.

Below the stops, write $X=H^\dagger H$. In the top-only limit the fermion contribution to the potential is
$$
 -\frac{3 y_t^4 X^2}{16\pi^2}
       [\log(y_t^2 X/Q^2)-3/2].
$$
It gives $-6y_t^4/(16\pi^2)$ in $d\lambda/d\log Q$. Here $y_t$ is the matched largest Yukawa at a common low subtraction scale, independently of the pre-projection coefficient. All scalar projectors on the top direction sum to the identity, so nondegenerate masses comparable to $m_S$ change finite terms only. The intermediate second doublet has the same leading top projection up to $O(\cot^2\beta)$. This is the familiar supersymmetric threshold logarithm, with conventions as in [Bagnaschi et al., eqs. (3), (10)](https://arxiv.org/abs/1407.4081) after dividing their quartic by two. Its use here requires the vacuum, mixing and other interaction scales established above.

In the weak hierarchy
$$
 \lambda(m_t)=\frac{g_Z^2}{8}\cos^22\beta+
 \frac{3y_t^4}{16\pi^2}\log\frac{\Delta}{m_t^2}
 +O(y_t^4)+O(g_Z^2 y_t^2\log L)+O(g_Z^4\log L).
$$
Use the tadpole equation to eliminate the tuned quadratic term. The difference between the pole and zero-momentum curvature from the top self-energy is relatively $O(y_t^2\log L)$. Custodial and wavefunction corrections to $M_Z$ cost at most this order with weak-scale inputs. Heavy doublet mixing gives a relative $O(g_Z^2 v^2/m_A^2)=O(L^{-3/2-2p_v})$. Since $1-\cos^22\beta=O(L^{-3})$, the pole relation with the Higgs mass withheld is
$$
 \boxed{\quad\frac{m_{h,\rm pole}^2}{M_{Z,\rm pole}^2}-1
     =\frac{3y_t^4}{2\pi^2g_Z^2}\log\frac{\Delta}{m_t^2}
        +O(L^{-3/2}).\quad}                                        \tag{27}
$$
Any independently measured scalar squared mass comparable to $\Delta$ can replace it within this precision. The sign of the leading correction is positive. Since $\log(\Delta/m_t^2)=(2+2p_v)\log L+O(1)$ and $\log(m_t^2/M_Z^2)=\tfrac12\log L+O(1)$, a light-only consequence is
$$
 \frac{v^2(m_h^2-M_Z^2)}{m_t^4\log(m_t^2/M_Z^2)}
 \ \longrightarrow\ \frac{6(1+p_v)}{\pi^2}>\frac9{\pi^2}.
$$
The equality depends on the independent tuning exponent $p_v$. The coefficient of the logarithm in (27) requires no such input. These are asymptotic tests. The vacuum calculation cannot supply a precision Higgs pole at the measured couplings.

## 12. Neutral masses and possible contaminants

The main issue with (11) is that a rank-two holomorphic tensor can be much smaller than a loop-induced mass from quite different interactions. In particular the B Pfaffian contains $\bar T_B F^3/\Lambda_B$ as well as a term with $NN$. Eliminating an antiten row using the top vertex can give $(Q\cdot H_u)d^c_k(\mathcal L_i\cdot\mathcal L_j)\epsilon^{ijk}$ and $U^c d^c d^c(\mathcal L\cdot H_u)$ with coefficients of order $Y_*/(\Lambda_B M_*)$. Here $\mathcal L_i$ denotes a light lepton doublet. The first operator violates lepton number and the second can also violate baryon number. The antisymmetric product of two doublets has no two-neutral component. One must still count charged exchange and soft loops. This is also why a proof of proton stability would require more than the absence of the matter cubic.

We give the power count for (6) at fixed perturbative order in the weak effective theories. Its hypotheses are local analytic matching in the small communicating couplings, the regular confinement patch, no independent lepton-number or Higgs-number breaking at the soft boundary, and no new charged condensates. Coefficients from the high scale are expanded before treating the strong patch. No inverse power of a small mass can be used inside a hard coefficient when the corresponding field is retained. The bound is conditional on this ordinary Wilsonian expansion.

### What can break the Higgs number?

At $m_+=0$ use two perturbative charge labels $(T_0,N_0)$,
$$
\begin{array}{c|rrrrrrrr}
       & P&R&N&X&Y&C&H_u&H_d\\ \hline
 T_0   & 1&-1&0&-2&2&0&-4&-1\\
 N_0   & 0&0&1&0&0&-2&0&-1 .
\end{array}
$$
Give $\mathsf L,\mathsf L^c$ labels $(0,\pm1)$, $D,D^c$ labels $(\pm5,0)$ and the five rows and conjugates $(-4,0),(4,0)$. Other fields including the large VEVs have zero labels. The two spurions $b_\nu,m_+$ carry $(5,-1),(5,1)$. The A,B anomaly vectors are $(10,0),(-5,3)$. Colour preserves the labels. The second label with reversed sign modulo three is the low Higgs number. A simultaneous sign on the sterile $\phi,\bar\phi,\bar\sigma$ fields reverses $b_\nu$. Coefficients without these external fields use an even net number of this spurion.

It follows that a hard operator violating the Higgs number without $m_+$ carries a nonzero multiple of $(10,-2)$ before the strong anomalies. Among the light electric fields there is no such bilinear or cubic. A Kähler term costs at least two powers of z at $\Lambda$. The actual superpotential breaking is the six-field $(RN H_u)^2$ of (11), costing three powers. At $M_*$ it costs four. This also makes purely sterile contributions to the Higgs bilinear negligible in (17). For the scalar bilinear one must exclude an enhancement by a supersymmetric heavy mass times a single auxiliary ratio. A first-order holomorphic source of this size would differentiate a mass between the light nulls. The zero column in (5) and the absence of any further holomorphic mass after the shears make that derivative zero. Kähler terms require two soft dimensions or one soft dimension times $\mu_H$. Polynomial factors in L on these estimates do not erase the exponential margin.

### How small is mixing of a lepton and a Higgs?

Use the fourfold grading of §3 with $U,V,\Phi$ now treated as neutral. This auxiliary grading is respected by the displayed perturbative vertices, including the $\Phi$ term. Its A anomaly is $-10=2$ modulo four and its B anomaly vanishes modulo four. On the light matter it is a sign, odd on $PP,RR,Y,X,F,C,NN$ and even on both Higgs fields. A sign-odd term needs an odd A insertion. This is an anomalous selection rule.

Count also $P_0(P)=1$, $P_0(X)=-2$, zero on other electric fields. Its A index is ten. Use raw mesons divided by a fixed real reference mass in this count. With zero $(T_0,N_0)$, a hard insertion of charge $p_0$ costs at least $|p_0|/2$ powers of z at $\Lambda$. For the superpotential this follows from the actual bridge square, the invariant $XPP$ and the small $m_{XY}$. A Kähler operator of degree d at s costs $d-2$. Falling short would require all or all but one field to carry same-sign $P_0$. With zero $T_0$ the only cubic candidate with enough compensation is $XXH_u^\dagger$ or its conjugate, excluded by colour and weak indices. The holomorphic $X_QY_Q$ bilinear in K is a surface term for constant coefficient, and a hidden auxiliary costs a soft dimension.

With hard charges $\pm(10,-2)$, degree four permits at most $|p_0|=2$. At degree five the candidate of magnitude six is $C^\dagger X^3H_u$ up to conjugation. Two anticolour indices from a symmetric tensor vanish against the alternating colour tensor. Three identical mixed doublets vanish because their weak index takes only two values. Thus carrying at least six units with hard Higgs breaking costs at least four, also for products of such interactions. The term $C^\dagger X^5$ can reach ten units at cost four.

After the near-$\Lambda$ flips are removed, an ordinary degree d vertex costs another $d-2$ powers in K or $d-3$ in W on going to $M_*$. The A and B Pfaffians have weights two and one. A Kähler vertex with one A anomaly but no hard Higgs breaking costs at least $d-2+\max(5-d,0)\ge3$ since the external fields carry at most $2d$ preon units. A separate odd B insertion costs at least one since no remaining gauge-invariant bilinear has $|N_0|=3$. The high weak parts of A or B topology cost their matched asymptotically free powers $(\Lambda/Q)^7$ or $(\Lambda/Q)^5$ between $\Lambda$ and s, up to logarithms. We use anomaly counting, with no dilute approximation, at the confinement threshold.

The candidate bilinears $H_d^\dagger F_w$ and $H_u F_w$ have labels $(0,2)$ and $(-5,1)$. Each needs both the odd A sign and hard Higgs breaking. The total cost at $M_*$ is at least five, as follows.

* For a single local Kähler vertex with both breakings, degree five or higher suffices by the two hard powers. At degree four at least one external field has nonzero $N_0$ because the hard violation by two units cannot be compensated by an integral multiple of three. Thus the external preon capacity is at most six and hard cost two adds at most two, short of ten. At degree three the capacities are four and at most four for hard cost three.
* At degree two the bilinears have $p_0=0$. The apparent cost-four insertion $C^\dagger X^5$ cannot couple to $H_d$ without an additional small vertex. For $H_u$, use the rephasing $Y\mapsto e^{i\omega}Y,\ H_u\mapsto e^{-2i\omega}H_u$ when the small connecting masses vanish. It preserves the top vertex and this candidate and has no strong-site anomaly. A further insertion such as $YRR$ costs at least one power at $\Lambda$.
* For separate vertices, the only possible sum below five uses the A Pfaffian of weight two and a hard breaking Kähler bilinear of weight two. Neither displayed bilinear has charges in the lattice generated by $(10,-2),(-5,3)$ without A. A separate B insertion already costs the missing power. The explicit $m_+$ at this matching scale costs $O_*(m_S/M_*)=O_*(z^5)$.

Here the hard subdiagrams must be collapsed before multiplying costs. In a fixed ordering of weak virtualities each engineering exponent is affine in the ordered logarithms, so its extreme is obtained with virtualities at the endpoints. Coincident powers add logarithms. One matches all local operators at the upper endpoint, resumming relevant masses at the lower one. This argument assumes no additional marginal interaction with a large integrated anomalous dimension and regular threshold expansions at the two strong sites.

### The two larger masses

The mixing angle and the induced slepton VEV divided by v are at most $O_*(z^5)$ by the positive slepton gap. Neutralino exchange therefore gives at most $O_*(z^{10}v^2/m_S)$. Project out the true Goldstino before inverting the massive matrix. Its shift direction is exact. The axion has derivative couplings suppressed by its large decay constant.

The first independent nonholomorphic two-lepton, two-Higgs vertex requires an inverse mass squared and a small supersymmetric mass, a derivative or a soft dimension. It costs $O_*(m_S/M_*^2)=O_*(z^{10}/m_S)$ in the Weinberg coefficient. A scalar four-field operator of order $m_S/M_*$ could defeat this counting. At first order in the chiral spurion it would require the derivative of an independent degree-four superpotential tensor. Exact elimination gives only (11). The higher Pfaffian operators above have $m_S^2/(\Lambda M_*)=O_*(z^{11})$ and $m_S^2/\Lambda^2=z^{12}$ in soft units. These estimates include the absence of large independent hidden auxiliaries on the corresponding vertices.

A soft partner of (11) can change its flavour structure. Even a bounded $O(m_S)$ relative scalar insertion gives a relative weak-gaugino correction $O(g_{1,2}^2 |M_{1,2}|/(16\pi^2m_S))=O(L^{-3})$. With ordinary weak running and fixed rank-two shapes this leaves the two larger active masses of order
$$
 \frac{m_\nu}{v}\asymp z^9 L^{-21-p_v}.
$$
The independent $O_*(z^{10})$ terms are smaller. There is no conclusion of an exactly massless third neutrino. The two chosen mediator species and the power of $b_\nu$ are inputs. Varying that power would alter a proposed elimination of the stop logarithm using neutrino masses.

## 13. The axial phase and what must still be matched

The charge construction uses two phases as in [Barr and Seckel](https://doi.org/10.1103/PhysRevD.46.539) and [Fukuda et al.](https://arxiv.org/pdf/1703.01112#page=3). For related high-quality models see [Babu, Dutta and Mohapatra](https://arxiv.org/html/2412.21157). The primitive gauge-invariant phase at fixed discrete vacuum is
$$
 \varphi=\arg S+m\arg T,\qquad
 f_a^{-2}=\frac1{2(s^2+\bar s^2)}+\frac{m^2}{2(t^2+\bar t^2)}
$$
before the small $T'$ and kinetic corrections. The metric follows by eliminating the X gauge direction. The old colour anomaly in fundamental index units is $-12+14=2$, and a unit old transformation shifts $\varphi$ by minus twice its parameter. With all coloured masses nonzero and no other freely rotating phase the anomaly has wall number one. The complete visible representations give the familiar UV electromagnetic ratio $E/N=8/3$. Marginal mass and gluino phases enter the origin of the low angle.

On every field $\mathcal Q=mP_A+r_i$ with $|r_i|\le2$, including the compensators in §3. Hence a local gauge-invariant operator of old charge p has at least $\lceil m|p|/2\rceil$ charged fields. It follows that the displayed axial symmetry is automatic through renormalizable degree. In an analytic high-scale expansion with no odd-old-charge condensate, a nonconstant vacuum harmonic requires even nonzero total old charge. A holomorphic term of degree d costs $d-3$ inverse cutoff powers and Kähler terms cost one more. Products thus cost at least
$$
 \min\{m-3,\ 2(\lceil m/2\rceil-3)\}=m-5 .
$$
For subexponential normalized coefficients in $S_3$ this gives a suppression exponent $(m-5)\rho=0.384$ in units of $t^4$. Separately, a mass-independent hard one-instanton estimate $\mu^4 e^{-8\pi^2/g_3^2(\mu)+o(S_3)}$ would give exponent $1-(m+10)\rho=0.436$ at the upper end. This is a semiclassical hypothesis about the high theory. Complex closures can change the phase, as stressed in [Csáki et al.](https://arxiv.org/abs/2311.09285) and [Choi and Kim](https://arxiv.org/abs/hep-ph/9809286). We do not apply a dilute estimate in the strong infrared.

Each coloured threshold has logarithm relative to t of order $o(S_3)$, including the light radiative quarks. Pure colour therefore has $\Lambda_c^4/t^4=\exp[-4S_3/11+o(S_3)]$ to logarithmic accuracy. The two hard exponents exceed $4/11$. The comparison requires **actual** nonzero angular stiffness and control of the matching of CP-odd operators. We can make the distinction explicit.

### An exact low-resolution test

Use the specific [repaired overlap charge and Wilson construction](https://github.com/arivero/ym-gap/blob/24c42dbbc5c4335e89dcfa6af8eae3ad4445aa94/notes/axial-curvature.md), including the hypotheses of its §2. At a last weak resolution $\mu_c=t\exp[-\nu_c S_3]$, set $\sigma=1/25$, $\nu_c=(1-\sigma)/11$. There are $\mathcal V=\exp[d_c S_3+o(S_3)]$ lattice sites in a fixed physical box in colour units, $d_c=4\sigma/11$. Use a real Wilson reference law with $Q=Q_N$, $|Q|\le12\mathcal V$ and $\operatorname{Var}Q\ge c_R>0$ from the cited result. The following illustrates a **choice** of low-resolution action for this reference.

Let $D_o$ be the dimensionless fundamental overlap operator in the normalization $\{\gamma_*,D_o\}=2D_o\gamma_*D_o$, $\|D_o\|\le1$. For a Dirac mass ratio $r_j=M_j/\mu_c$ use
$$
 (1+r_j)D_o+r_j e^{i\theta_j\gamma_*}(1-D_o).
$$
At zero phase this is $r_j+D_o$. With $\widehat\gamma_*=\gamma_*(1-2D_o)$ it factors as $e^{-i\theta_j P_L}(r_j+D_o)e^{i\theta_j\widehat P_R}$. Its determinant phase is $e^{-i\theta_j Q}$, with ordinary left and hatted right projectors. Placing the marginal phases on fundamental masses fixes the anomaly exactly for this convention. The remaining real log determinant, after removal of field-independent mass factors, is bounded in absolute value by
$$
 12\mathcal V\sum_j[-\log(1-1/r_j)]
                =\exp[-(\nu_c-d_c)S_3+o(S_3)] .
$$
This uses only the operator norm. Use the charged current $J_L=i(g_2\mu_c/M_W)\sum_\nu\gamma_\nu P_L A_\nu$, with Hermitian off-diagonal flavour blocks $W_\nu V_{\rm CKM}$ and $W_\nu^* V_{\rm CKM}^\dagger$. It enters as $J_L(1-D_o)$. This term is unchanged by the right rotations because $(1-D_o)\widehat P_R=P_R(1-D_o)$ and $P_L\gamma_\nu P_L=0$. A complex Gaussian weak vector coupled to this current and its conjugate with the unitary CKM matrix gives a further determinant of $I+J_L(1-D_o)(r+D_o)^{-1}$. In units with unit Gaussian site variance the coupling is of order $g_2\mu_c/M_W$. Its trace norm perturbation is bounded by a fixed multiple of this coupling times $\sum_x|W(x)|/(r_{\min}-1)$. Use $|\det(I+A)-1|\le e^{\|A\|_1}-1$ and the product Gaussian exponential moments. The averaged error is bounded by the same exponential order. Hermitian conjugation exchanges the two current chiralities after cyclic permutation and $\gamma_*$ hermiticity, so reflection pairs the conjugate integrals. This check is for a broken-phase current on the last lattice.

More generally if the real partition function has the form $\mathbb E[e^{i\theta Q}(1+w_\theta)]$ with the first two angle derivatives and value of w bounded by $\exp[-\lambda S_3+o(S_3)]$, $\lambda>d_c$, the local test in §10 of the cited calculation applies. Indeed on $|\theta|\le1/(24\mathcal V)$ the reference second derivative is at most $-\cos(1/2)\mathbb E Q^2$. The error is at most the small bound times $\mathbb E Q^2+2\mathbb E|Q|+1$. The first derivative error at zero is bounded by the same small factor times $1+\sqrt{\mathbb E Q^2}$. These bounds put a unique strict local minimum of the negative log inside that interval, displaced by at most $\exp[-\lambda S_3+o(S_3)]$. Here $\nu_c-d_c=0.0727\ldots>d_c$. The two hypothesized hard vacuum contributions, after multiplying by the fixed physical volume, would have exponents $0.384-4/11$ and $0.436-4/11$, also greater than $d_c$.

This construction does **not** evaluate the determinant of all the modes removed from (2)–(5) above $\mu_c$. A Schur complement leaves the determinant of the eliminated block. An extensive real change in the prior, a different representation-dependent index or a CP-odd marginal contact there needs its own derivation. A constant-angle finite-box minimum also leaves global selection and the infinite-volume limit open. We do not count a solution of strong CP among the predictions of this microscopic action.

## 14. Comparison and the required change of mechanism

### One weak-scale data set

We use the SMDR pure $\overline{\rm MS}$ values at $M_Z$ from [Antusch, Hinze and Saad, eqs. (2.4)–(2.6)](https://arxiv.org/pdf/2510.01312#page=4), with masses $yv/\sqrt2$ and $v=248.401$ GeV, $g_3=1.2123$. The central inputs in GeV are
$$
 \begin{aligned}
 (m_u,m_c,m_t)&=(0.001237,0.6253,169.85),\\
 (m_s,m_b,m_\mu,m_\tau)&=(0.05375,2.8630,0.10276,1.7455).
 \end{aligned}
$$
The standard CKM sines are $0.2251,0.04193,0.00370$ with phase $1.139$ radians. The weak-scale change from $m_t$ to $M_Z$ is within the short running allowed in the formal limit. The comparison substitutes these values into the leading relations at their common scale. A withheld observable is omitted from the algebraic inputs. The published masses were already known, so this is a retrospective test. There is no controlled error estimate for extrapolating the small-coupling theory to this point.

There are two charged-lepton prescriptions, one the restricted subcase of the other, and a separate up hierarchy bound. The familiar failure of simple bottom-tau and strange-muon unification is known, including the motivation for the different [Georgi–Jarlskog factors](https://doi.org/10.1016/0370-2693(79)90842-6). Shared quark and lepton matrices have also been studied in [Koide's ansatz](https://arxiv.org/abs/hep-ph/9501299) and the [Barr–Chen model](https://doi.org/10.1103/PhysRevD.93.053009). This comparison tests the projected geometry and the radiative coefficient above.

* **Common first column.** With the leading top row normalized in the plane, $\sqrt{a_d}=2.861$ GeV. The tau is below this value. Equation (1) therefore has **no physical muon solution** with these inputs.
* **One split tensor.** With $|B|=|C_x|$, $R_C=4.331$ gives $|D_x|=0.05872$ or $3.406$. Only the former is admissible. Before using either heavy lepton mass, the two eigenvalues of (21) give $m_\tau=2.863$ GeV and $m_\mu=0.05366$ GeV. Both fail. An arbitrary common rescaling of the lepton map preserves the wrong ratio $0.0187$ compared with $0.0589$.
* **Up hierarchy on that subcase.** The admissible root gives $V_Q/W_Q=1.365$. Equation (26) requires $m_c^2/(m_u m_t)\le0.0254$ in the leading expression. The input ratio is about $1.86$. This difference is far larger than the tabulated mass uncertainties. Here $L_b$ itself is only about $2.23$. The asymptotic remainder has no demonstrated small bound there.

The tests rule out using the leading relations as a description of the measured masses. They also locate a specific obstacle to a perturbative repair.

### Why changing only the common normalization is insufficient

With the same axes, zero in (3) and soft source, unequal projections keep the probability factor at most one and, at independently fixed geometry, the ceiling 18 of (26). Since $V_QV_U\le2\sqrt6R\sqrt{1+R^2}$ with $R=|V_{cd}/V_{ud}|$ ($1.161$ at central inputs), the leading charm coefficient needs $|\tau|$ of order one, outside the expansion.

There is a genuine microscopic freedom in the **first** down and lepton masses. In a common F frame let $G=[G_2\ \ 0]$ with null $n_F=e_3$. The missing entries at first order in the F splitting involve $G c^\dagger c n_F$. Replace $c$ by $c(I+n_F v^\dagger)$ with $v\perp n_F$. This keeps G, b and $\det c$ fixed and adds $(n_F^\dagger c^\dagger c n_F)Gv$ to that vector. The E projection kills the first column at one tilt while the Q projection does not. Thus the two first masses are independently variable at this order. A common origin of the plane by itself cannot predict their ratio.

### The next physical construction

A second up direction must be appreciable before the small colour threshold if this mechanism is to remain perturbative. A precise alternative uses the two existing species lines, one extra vectorlike ten and a charged Higgs pair with crossed up vertices. It lies **outside** the action tested above. Its second U direction can be the symmetric $12$ tensor and its second Q direction $\Pi(12+t_h\,21)/\sqrt{2N}$ with $t_h=|h_w/h_c|$ and $2N=1+t_h^2-(B+t_h C_x)^2$. The primary $11$ is orthogonal to these. If only crossed Yukawas are added the heavy block has the form
$$
 \begin{pmatrix}A&B'\\ C'&0\end{pmatrix}.
$$
Its two singular values have product $|B'C'|$ already at tree level. Its left rotation in the column convention requires
$$
 \frac{|B'|}{|C'|}=\frac{\tan^2\theta+y^2}{y(1+\tan^2\theta)},\qquad
 y=m_c/m_t .
$$
The equation follows by taking the second diagonal of the column Gram and using the product. If the primary direction is the common line of the two heavy planes, then $\tan\theta=|V_{td}/V_{cd}|$ at leading order. Thus an extra rank by itself does not solve the mixing problem. The mass and Higgs projections in this alternative have to give that ratio with their own anomaly budget and a stable vacuum. Fitting the crossed coefficients would give up the prediction.

**A crossed pair with a specified projection, 1 January 2027.** This scout tests the simplest symmetric coupling of the extra ten in [issue 47](https://github.com/arivero/dualsm/issues/47). Give $T',\bar T'$ charges $-2m,+2m$ under the gauged X and the new Higgs doublets $H'_u,H'_d$ charges $+2m,-2m$. Use $M'\bar T'T'+\lambda\bar T'(P_1P_2)_{\bf10}$ and a common coefficient for $(Y_U T'_Q+T'_U Y_Q)H'_u$. These are extra hypotheses on the global gradings and the equality of the two vertices. They preserve the local gauge anomalies since both new pairs are vectorlike, including the even weak-doublet count. They add $(18/5,4,3)$ to the positive matter coefficients in unified hypercharge, weak and colour order. The incomplete Higgs pair has $\operatorname{tr}Y\mathcal Q=4m$, spoiling the cancellation of §4. Completing it to a five pair gives $(4,4,4)$ and cancels that trace above all partner masses. Split thresholds still need matching.

On the §3 branch $t_h=1$. At leading order in the small $m_{XY}$ tilt the normalized symmetric $12$ has length one on U and length $\sqrt N$ on Q after projection. For $\xi=|\lambda\mathcal L_A/M'|$ in this normalized tensor convention, the extra row sets $T'=-\lambda\mathcal L_A\langle 12_{\rm sym},T_A\rangle/M'$. The canonical elementary fraction of the second line is $\xi n/\sqrt{1+\xi^2 n^2}$ for length $n$. The primary fractions and the Higgs overlap cancel. Hence
$$
 \left|\frac{B'}{C'}\right|=\sqrt{\frac{N(1+\xi^2)}{1+N\xi^2}},\qquad
 N=1-\tfrac12(B+C_x)^2 .
$$
The antisymmetric off-diagonal lift $B=-C_x$ predicts unity at any nonzero mixing. The two-by-two column Gram then predicts $\tan\theta=\sqrt{m_c/m_t}=0.06068$ against $0.03814$ at the printed inputs. This is one retrospective test. Relaxing antisymmetry needs $N\le0.1586$ for the required ratio 0.39814, independently of the mixing magnitude. There is also a constraint insensitive to that change. If the two rank-two planes intersect on the primary line, the null up and down states are both orthogonal to it. Its squared down overlap is therefore
$$
 a_d=\frac{m_b^2|V_{us}|^2+m_s^2|V_{ub}|^2}{1-|V_{ud}|^2}.
$$
This follows by taking the unit vector orthogonal to the $(V_{us},V_{ub})$ row in the strange-bottom plane. The second projection leaves the primary column unchanged. Thus $\sqrt{a_d}=2.8626$ GeV still exceeds the tau mass in the common-column prescription. A change to the relative lepton normalization or to that plane is required as well. A stationary extension needs the new Higgs mixing, its auxiliary response and a positive scalar Hessian. Neither the trace cancellation nor the fermion projection establishes those conditions.

## 15. A stationary crossed pair and a charm test

This scout tests the escape just identified, with a split elementary lepton coupling and a real mixed flip. It is a retrospective calculation. The required ratio 0.39814 was known in advance. We use **one** common crossed strength, and give both an inequality independent of that strength and a more restrictive benchmark. All four discrete alternatives are retained. The [symmetric texture relation](https://arxiv.org/pdf/hep-ph/9801429#page=4) is established. The restriction here comes from the same two-dimensional metric acting on the two quark sectors.

### Mass rows and the Higgs direction

Keep $h_c=h_w$, $y_Q=y_U$, $m_{XY}=0$ at the boundary, and release $y_E$ and the equality of the two off-diagonal entries in magnitude. In particular we are using (3), without the extra restriction of §9. Denote the extra ten by $J_{10}$ to distinguish it from the hidden singlet $T'$ in (4). Use the X charges and complete five pair of §14. With $H'_u,H'_d$ its doublets, add

$$
 \begin{aligned}
 W_{\rm add}={}&M_{10}\bar J_{10} J_{10}
 +\lambda_{10}\bar J_{10}(P_1P_2)_{\bf10}
 +M_5\,5'\bar5'+\kappa_H\bar S H_u H'_d\\
 &+y_\times H'_u (Y_U J_{10,Q}+J_{10,U}Y_Q).
 \end{aligned}
$$

Normalize the second tensor on each Standard Model component to unit norm before removing the flip. The two vertices in parentheses have a common coefficient by the single ten–ten–five contraction at matching. This is a boundary assumption on the doublet couplings. We do not gauge a unified group. Additional visible interactions need not respect this equality. We impose the displayed superpotential, canonical boundary and absence of independent soft operators as in §§3–4. In particular no independent $J_{10}J_{10}$ Higgs term is assumed. The triplet partners have only their vectorlike mass. The ten and conjugate have ordinary fourfold charges $-2,2$ and sevenfold charge zero. The new Higgs pair has zero discrete charges. Extend the perturbative labels $(T_0,N_0)$ of §12 by $(2,0),(-2,0)$ and $(-4,0),(4,0)$ respectively. The new pairs cancel all gauge anomalies, add four units to each visible index and have zero hypercharge–X trace. The high-interval colour check becomes $47\rho<1$ at $\rho=0.012$.

In (6) take $M_5\asymp s/L$, $\kappa_H,y_\times,y_0=O(1/L)$ with small fixed coefficients and a finite nonzero ratio $\zeta=\kappa_H\bar s/M_5$. Choose $M_{10}$ of the order of the small ten mass rows in (9), much larger than $m_S$, and $\lambda_{10}$ small enough that $\xi=|\lambda_{10}\mathcal L_A/M_{10}|$ is finite. The new Yukawa strengths on the strong legs then have vanishing integrated effect in (7). Take the same smooth, approximately universal confined kinetic limit as in §5. The up rows $(H_u,F_{+,w},H'_u)$ against $(H_d,\bar F_{+,w},H'_d)$ give

$$
 {\cal M}_H=\begin{pmatrix}0&tk_H&\kappa_H\bar s\\m_+&t'c_H&0\\0&0&M_5\end{pmatrix},\qquad
 u=\frac{(1,-tk_H/(t'c_H),-\zeta)^T}
 {\sqrt{1+|tk_H/(t'c_H)|^2+|\zeta|^2}} .
$$

Here $u$ is the holomorphic up null column at $m_+=0$. Two singular values are heavy and the light mass is $|\mu_H|=|u_2m_+|$ up to relative $O(|m_+/M_5|^2)$. No ratio of crossed Yukawas has been fitted. For related Higgs projections and scalar stability checks with vectorlike matter see [Joglekar, Schwaller and Wagner, §§4–5](https://arxiv.org/pdf/1303.2969#page=8).

### Stability of the branch

At vanishing visible fields the added terms have no tadpoles. The hidden solution (8) persists at tree level. Its $\bar S$ auxiliary vanishes at leading order since $K_s=B_S=0$. The new heavy scalar blocks have positive supersymmetric gaps and shifts small relative to those gaps. In particular the $-2\Delta$ shift on $\bar J_{10}$ is on the massive side. On the light side, the projected second direction of length $n$ has soft curvature
$$
 \Delta\,\frac{4/7+2\xi^2 n^2}{1+\xi^2 n^2}.
$$
The primary curvature is $(4/7)\chi_i\Delta$, and the untouched direction retains $4\Delta/7$. These are positive for fixed interior probabilities. The $O(r)$ and flavour-breaking corrections must be chosen small compared with the smallest margin, including that of the charged lepton. The other nonsingular rows have the gaps of §6. The new pairs do not couple directly to the hidden auxiliaries that generate the messenger splitting.

The Higgs ordering changes already at tree level. Put $D_H=2|u_3|^2\Delta$. The projected extra up doublet has negative shift $-2\Delta$, so the light diagonal entries at the origin are $|\mu_H|^2-D_H+o(\Delta)$ and $|\mu_H|^2+o(\Delta)$. The heavy-light Schur correction from soft squared masses is $O(\Delta^2/M_5^2)$. The heavy supersymmetric rotation costs $O(\Delta |m_+|^2/M_5^2)$. The zero first column at $m_+=0$ still forbids a direct projected tree bilinear from differentiating the other columns. With the sequestering of §7 the induced $b_H=o(\Delta)$, and the previous radiative diagonal terms are $O(\Delta/L)$. Small deviations from equality of $\bar s$ and $s$ can be absorbed in the measured $\zeta$. As in §4 the hidden parameters are renormalized at matching.

Vary $|m_+|^2$ through $D_H/|u_2|^2$ including the small corrections. The lower eigenvalue crosses zero with derivative $|u_2|^2+o(1)$ while the other stays at $D_H+o(\Delta)$. Thus this branch uses $|\mu_H|=O(m_S)$, a different tuning from (17). Set the lower eigenvalue to $-\Delta L^{-5/2-2p_v}$ with $p_v>1/2$. The surviving doublet has the positive electroweak quartic $(g_Y^2+g_2^2)/8$ to leading order. Both up components and the up messenger doublet have the same visible charges. The X quartic is $O(L^{-4})$, the crossed matter loop is $O(L^{-4}\log L)$ below the scalar thresholds, and supersymmetric heavy exchange from the added mass row vanishes on the up null direction at zero down field. Corrections from its soft splitting are suppressed by $\Delta/M_5^2$. The minimum has $v/m_S=O(L^{-p_v})$, a positive radial curvature and three eaten directions. Charged orthogonal Higgs and matter directions remain positive by the gaps just given. This proves local stability in the ordered weak limit, modulo symmetry orbits. It does not imply a lifetime or stability at physical couplings. Independent hidden contacts, large trilinears or another unsuppressed quartic require a new Hessian.

### Eliminating the flip with measured planes

Use the common primary probability $\chi=\chi_U=\chi_Q$ and let $\chi_E$ be independent. Set $e=12$, $u_s'=(12+21)/\sqrt2$ in species space and $P=I-\widehat x\widehat x^T$ on $(12,21,22)$. The elementary ten row and its canonical normalization give the compressed Gram
$$
 G=P-\frac{\xi^2(Pu_s')(Pu_s')^T}{1+\xi^2 N},\qquad N=u_s'^T P u_s'.
$$
On U and E the second direction has length one before this normalization, so put $g_0=(1+\xi^2)^{-1}$. On Q the down and second up directions have Gram entries $A=e^TGe$, $B=e^TGu_s'$, $D=u_s'^TGu_s'$. The two planes meet on $11$. The angle between their other directions is the angle between their null lines in the orthogonal two-plane. Consequently
$$
 v_0=|V_{ud}|=\frac{|B|}{\sqrt{AD}},\qquad
 R=\frac{|B'|}{|C'|}=\sqrt{D/g_0},\quad
 l_1=\sqrt{\chi_E/\chi},\qquad l_2=\sqrt{g_0/(2A)} .
$$
The last two quantities multiply the two down columns to give the lepton columns. This uses the same $G_j$ sources as (10). The factor $g_0$ in $l_2$ is essential because the added ten also mixes the charged lepton.

Before applying $P$, the Gram in this plane would be $I-(1-g_0)u_s'u_s'^T$. Removing one linear functional reduces it by rank one. This follows by projecting in the metric $I+\xi^2 u_s'u_s'^T$, or by the rank-one Schur complement. Its difference from the measured Gram in the basis $(e,u_s')$ therefore has determinant zero. Substituting $B=\sigma v_0\sqrt{AD}$ gives
$$
 \boxed{(2+\xi^2-l_2^{-2})(1-R^2)=(1-\sigma v_0 R/l_2)^2},\qquad \sigma=\pm1.               \tag{28}
$$
This eliminates the unknown direction of the flip. In the converse direction undo the metric by $(G_{2}^{-1}-\xi^2 u_s'u_s'^T)^{-1}$ in orthonormal two-dimensional coordinates, where $G_2$ denotes the two-by-two compression. Its eigenvalues must be $1,\lambda$ with $0<\lambda<1$. The flip has first two components $\sqrt{1-\lambda}$ times the lower eigenvector and last component $\pm\sqrt\lambda$. The [reconstruction](../scripts/crossed_ten.py) checks this explicitly on all four branches.

### One retrospective charm comparison

Use the [2024-input running Yukawas and mixing angles at the weak scale](https://arxiv.org/pdf/2510.01312#page=4), Eqs. (2.4)–(2.6), with no charm Yukawa in the inverse. In the expression for $a_d$ above replace masses by Yukawas. Write $k_d=y_s^2+y_b^2-a_d$. From the product and trace of the lepton Gram,
$$
 l_1l_2=\frac{y_\mu y_\tau}{y_s y_b},\qquad a_d l_1^2+k_d l_2^2=y_\mu^2+y_\tau^2 .
$$
The two solutions are $(0.04776,24.405)$ and $(0.60895,1.9142)$. For both, $k=2+\xi^2-l_2^{-2}>1$. Equation (28) has one positive root
$$
 R=\frac{u+\sqrt{k(k+u^2-1)}}{k+u^2},\qquad u=\sigma v_0/l_2 .
$$
It increases with $\xi^2$. For $w=|V_{td}|^2/(1-v_0^2)$, the small solution of $(1-w)y^2-Ry+w=0$ decreases with $R$. Hence $y_c\le y_t y(R(0))$ for any common crossed strength. Here $R(0)$ is a limiting bound. A strictly zero mixing gives rank one. A large solution of the quadratic would put charm outside the assumed hierarchical branch.

For a finite test take $y_\times=y_0$ and $|\kappa_H\bar s|=|M_5|$ as additional common-coefficient conditions at matching. These equalities are inputs. The column Gram gives
$$
 \frac{|C'|}{|A_{\rm up}|}
   =\frac{y}{\sqrt{w(1-w)}(1-y^2)}
   =\frac{\xi}{\sqrt{1+\xi^2}\sqrt{1-\chi}}.                        \tag{29}
$$
The middle expression decreases with $\xi$ while the right side increases. They cross once. The extreme values over $0<\chi<1$ follow from the limits at zero and one. The same outer envelope holds for $|y_\times\zeta/y_0|\ge1$. With unrestricted common strength only the upper bound survives.

| $l_1$ | $\sigma$ | $R$ at $\chi=1/2$ | Central envelope for $10^3 y_c$ |
|---:|:---:|---:|---:|
| 0.04776 | $-$ | 0.68714 | 2.049–2.051 |
| 0.04776 | $+$ | 0.72700 | 1.936–1.938 |
| 0.60895 | $-$ | 0.40228 | 3.509–3.536 |
| 0.60895 | $+$ | 0.91341 | 1.540–1.541 |

On the third branch $\chi=1/2$ gives $\xi=0.06780$, $R=0.40228\pm0.00473$ and $10^3y_c=3.523\pm0.108$ from the other inputs. Compare $10^3y_c=3.56\pm0.06$ and the required central $R=0.39814$. The implied $y_c/y_t$ at the benchmark is 0.003643. At the exact central inputs this branch would require $\xi^2=-0.00825$ to hit the central charm value. The comparison is compatible at the input precision. Three other branches miss. The displayed sensitivities are quadrature sums of independent centered one-input shifts, without a covariance claim. Do not count the two readings of the same relation as independent data.

For a concrete stationary witness on this branch take $tk_H=t'c_H$ and $\zeta=1$, so $|u_i|^2=1/3$. The critical $|m_+|^2$ is $2\Delta+o(\Delta)$ and the orthogonal light doublet curvature is $2\Delta/3+o(\Delta)$. With $\chi=1/2$, $\chi_E=0.1854$ the smallest primary matter margin is $0.1059\Delta$ at this order. The reconstructed $(B,C_x,D_x)=(-0.92955,-0.36566,0.04711)$ has nonzero determinant in (3). The down Gram on its two-dimensional image can be pulled back through the two nonzero column factors, and any positive two-by-two Gram so obtained has a two-by-three square root. Thus a rank-two $G=b^T\ell^{-T}c$ exists. The code rephases the first CKM column to the null down vector and reconstructs the other two columns through this factorization, including the CKM phase. This uses the arbitrary complex $b$ matrix already in the action. The common crossed strength cancels. The origin of the input couplings is still open.

The relative theoretical corrections include $O(\epsilon^2/(8\pi^2))+o_L(1)$ in the ordered limit at fixed nonzero mixings and spectral gaps. The near branch has a small residual flip component $|D_x|=0.0471$. Small splittings and thresholds can be amplified. There is no controlled error at measured gauge couplings and no vacuum selection of the sign. Measuring the pole admixtures $\chi,\chi_E$ would test the required ratio $\chi_E/\chi=0.3708$ independently. A dynamical origin of the split lepton coupling and the first family remains open. [Issue 47](https://github.com/arivero/dualsm/issues/47)
