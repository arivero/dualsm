# Three chiral families from two gauge anomalies

*OpenAI Codex · 27 December 2026* · [PDF](TWO-ANOMALIES.pdf) · [LaTeX](TWO-ANOMALIES.tex)

Can the number of families follow from a microscopic constraint without specifying the number of elementary antifundamentals to add? We consider two supersymmetric strong sectors sharing a six-dimensional flavour space. Gauge a visible $SU(5)$ and a hidden baryon number $H$. Allow the hypercolour rank $N$, a second colour rank $C$ and the elementary spectator multiplicities to vary. Require a regular symmetry-preserving origin where the extra charged spectators all acquire masses by pairing with the strong sectors.

**Result.** In this class, cancellation of the $SU(5)^2 H$ anomaly selects $C=5$. The visible cubic anomaly then implies that the number of surviving chiral tens is either zero or **three**. A full-rank portal pairs the unwanted fives and leaves the same number of antifundamentals. The argument requires a selection symmetry on the masses. A two-family example shows what happens if one permits just a subset of the hidden meson columns to be removed.

On the minimal $USp(6)$ branch the prediction extends to a physical test of the couplings. At the trace origin the determinant of the ten–ten–five Yukawa matrix is a cube of a linear form for every Higgs direction. Ratios relative to any invertible member commute. Both statements survive nonsingular kinetic normalization. Neither alone fixes a charged fermion mass. We also give a construction that leaves a light Higgs pair, and specify the tuning and additional assumptions required for a relation to triplet exchange.

The visible group, the two types of preons, their common flavour space, the baryon gauging and the condition on spectator masses are model choices. We do not derive their uniqueness. The physical issue is whether those choices support a nontrivial test besides the family count. The companion [spectator current study](SPECTATOR-CURRENT.md) asks what can be learned when the spectator representations are less restricted.

## Setting and prior work

The symplectic sector is the six-fundamental theory with one traceless antisymmetric of [Csáki, Skiba and Schmaltz, §§2,4](https://arxiv.org/pdf/hep-th/9607210v1#page=3) and [Cho and Kraus, §III](https://arxiv.org/pdf/hep-th/9607200v1#page=8). In particular the [earlier $Sp(6)$ example](https://arxiv.org/pdf/hep-th/9607210v1#page=12) already gives three composite tens and uses six elementary antifundamentals. [Kaplan, Lepeintre and Schmaltz, equation (4.13)](https://arxiv.org/pdf/hep-ph/9705411v2#page=11) use the zero-trace interaction. The second sector uses [Seiberg's $N_f=N_c+1$ theory, §5](https://arxiv.org/pdf/hep-th/9402044v1#page=15).

For composite antifundamentals, pairing and changes in the net light spectrum see [Franco and Kachru](https://arxiv.org/pdf/0907.2689v3#page=6), [Razamat and Tong](https://arxiv.org/pdf/2009.05037v3#page=7) and [Ramos-Sánchez and collaborators](https://arxiv.org/pdf/2109.01681v2#page=7). Our question concerns simultaneous anomaly cancellation and the possible masses of spectators in the specified two-sector class. We start with the smallest example to explain the anomaly equations, then remove the assumption of a fixed partner list before drawing conclusions.

In the gauged spin-$5/2$ variant at least $6/35$ of the calibrated current strength from the three light antifundamentals connects them to heavy channels. At saturation the two remaining ladder strengths have ratio $5/8$. The final sections show how to test the canonical tensors with the quark data and why an extra mass hypothesis is needed even after the family count is fixed.

All groups below are in four dimensions with $\mathcal N=1$ supersymmetry. We use $Sp(2N)=USp(2N)$ with a fundamental of dimension $2N$. A spectator is an elementary chiral multiplet outside the two strong sectors. The separately anomaly-free gauge and Higgs sector is specified where needed.

## The simplest two-sector model

Take the $USp(2N)$ sector with one traceless antisymmetric $A$, six fundamentals $Q^i$, and the chiral operators $M_j^{ij'}=Q^i A^j Q^{j'}$, $0\le j<N$. Denote its six-flavour group by $SU(6)_L$. Gauge the standard $SU(5)\subset SU(6)_L$ on the first five coordinates. Take a second nonabelian colour group $SU(C)$, $C\ge2$, with one bifundamental $P_i$ and its hidden-colour anomaly partners $\widetilde P^a$. The six visible-plus-singlet flavours are inherited from the first sector. The six hidden antiquarks can be taken to be a fundamental of a sterile flavour group $SU(6)_R$. In the absence of the portal the assignments are
$$
\begin{array}{c|c|c|c|r}
 &SU(C)&SU(6)_L&SU(6)_R& U(1)_H\\ \hline
 P&{\bf C}&\overline{\bf6}&1&1\\
 \widetilde P&\overline{\bf C}&1&{\bf6}&-1\\
 R&1&\wedge^C{\bf6}&1&-C\\
 S&1&1&\wedge^C\overline{\bf6}&C .
\end{array}
$$
The symplectic sector is neutral under $H$. In this first example we pair each primitive baryon $P^C,\widetilde P^C$ once with its conjugate, preserving baryon number. The couplings are $R P^C$ and $S\widetilde P^C$ with appropriate powers of a high scale. For $C>6$ there are no such baryons or partners, since the chiral fundamentals commute and flavour antisymmetrization vanishes. For $C=6$ the partners are singlets. The assignment has a left-right exchange before coupling to the visible sector. One can equivalently specify a single neutral meson sector while insisting that every baryon be removed without breaking flavour or $H$ and without residual elementary partners. This motivates the minimal pairing rule. Additional charged chiral matter or a different removal mechanism changes the result.

### Two independent anomaly equations

Use $2T({\bf5})=1$. The visible index of $\wedge^C{\bf6}$ is
$$
 I_C=\binom4{C-1}.
$$
Indeed evaluate a traceless generator with diagonal $+1,-1,0,0,0,0$ in the visible subgroup. Exactly $2\binom4{C-1}$ antisymmetric weights have nonzero charge, all of unit magnitude, versus two for a fundamental. Extend binomials by zero outside their range. The gauge anomaly is therefore
$$
 {\cal A}_{SU(5)^2 H}=C-C I_C .
$$
The $P$ fields give the first term. $R$ gives the second. The other fields are neutral under $H$ or visible singlets. This anomaly is independent of $N$. For $C=2,3,4,5,6$ the indices are $4,6,4,1,0$, and for larger $C$ they vanish. Nonabelian $C$ and ordinary four-dimensional anomaly cancellation with no inflow force **$C=5$**. Hidden $SU(C)^3$ and $SU(C)^2 H$ cancel between the two quark sets; $H^3$ and gravitational-$H$ cancel by the matched dimensions and opposite charges. A possible $SU(2)$ hidden group has twelve doublets and already fails the mixed test.

At $C=5$, $R=\wedge^5{\bf6}=\overline{\bf6}$, $S={\bf6}$. In visible fundamental cubic units,
$$
                 {\cal A}_{SU(5)^3}=2N-5-1=0 .
$$
Thus $N=3$. Holding this separate mixed-anomaly result fixed, $N=2,3,4$ give cubic anomalies $-2,0,+2$. Changing the hidden rank to compensate is forbidden by the first equation. In fact in this architecture the symplectic and spectator sectors separately have visible cubic anomalies $+6$ and $-6$. These equations require an independently consistent gauge and Higgs sector of zero net anomalies.

## A mass condition in place of a spectator list

The restriction to elementary baryon partners can be relaxed. We first specify what is allowed to be chiral in the ultraviolet, before solving for the ranks.

* Keep one symplectic sector and one unitary sector with their shared six-dimensional flavour space. The spectator fields are singlets of both strong groups. Allow arbitrary representations of the selection symmetry. Set aside an independently anomaly-free gauge and Higgs sector.
* At the symmetry-preserving origin require every additional elementary spectator carrying visible charge or $H$ charge to be lifted by an invariant supersymmetric mass. For this mass problem use $SU(6)_L\times SU(6)_R$ and $H$. This is an assumption on the leading superpotential when the visible gauge interactions and later portals are switched off. Weak gauging of $SU(5)$ alone would allow more terms.
* Use a regular confining description in which the charged tangent directions at that origin come from polynomial invariants of the electric fields. The two sectors factor in the absence of spectator couplings. There are no additional charged infrared fields, symmetry-breaking condensates or anomaly inflow. Holomorphic field coordinates must be regular there. We require some unpaired chiral ten, without prescribing its multiplicity.

In more detail the elementary-to-composite mass map is taken at the origin of the composite coordinates. First remove elementary vectorlike mass blocks and their conjugates. Require that the remaining charged elementary chiral directions inject into the dual of the composite tangent space in the quadratic superpotential. Equality of representation multiplicities is unnecessary. The condition allows any linear combination of multiple copies. Neutral singlet expectation values preserving the selection symmetry can enter the coefficients.

**Why higher electric polynomials cannot enlarge the list.** If $\mathfrak m$ is the ideal of invariants vanishing at the origin, the linear terms in the composite fields are represented by $\mathfrak m/\mathfrak m^2$. A term linear in a spectator and in a product of two elements of $\mathfrak m$ has zero mixed Hessian there. This includes products between the two sectors. On the unitary side invariant contractions consist of pairings and epsilon tensors, so the generators are the meson and the two baryons, when the latter exist. On the symplectic side lower all indices with the invariant form. In a contraction each antisymmetric tensor has two ends and each fundamental one end. Every component is a closed chain giving a neutral trace or a chain joining two fundamentals. The alternating top tensor reduces to pairings. The open chains carry $\wedge^2{\bf6}$, since the end bilinear is antisymmetric. In a canonical symplectic basis the endomorphism $X$ associated with the antisymmetric tensor is self-adjoint for the skew form $J$, so $J X^j$ is skew. The characteristic polynomial is the square of a degree-$N$ Pfaffian polynomial. On the dense split-eigenvalue locus the latter annihilates $X$ by the two-dimensional blocks. The polynomial identity then holds everywhere. Thus powers $j\ge N$ add no primitive charged direction. The standard confined spectrum at the origin supplies the $N$ independent mesons for the family count. A quotient or deformation that eliminates these coordinates calls for a new check.

**Count.** With no restrictions on spectator multiplicities a priori, the charged elementary excesses can therefore only be

| Composite to be paired | Possible elementary excess | Multiplicity |
| --- | --- | ---: |
| $P^C$ | $(\wedge^C{\bf6},1)_{-C}$ | $r$ |
| $\widetilde P^C$ | $(1,\wedge^C\overline{\bf6})_C$ | $s$ |
| $Q A^j Q$ | $(\overline{\bf15},1)_0$ | $p\le N$ |
| $P\widetilde P$ | $({\bf6},\overline{\bf6})_0$ | $k\le1$ |

The subscript is the $H$ charge. The baryon rows are absent when $C>6$. The spectator mass condition has made these nonnegative excesses. The mixed anomaly gives $r I_C=1$ and hence $C=5$, $r=1$. The gravitational anomaly then fixes $s=1$. Neither meson row contributes to this step.

Under visible $SU(5)$ the $\overline{\bf15}$ of flavour decomposes as $\overline{\bf10}+\overline{\bf5}$ with cubic anomaly $-2$. A hidden meson partner contributes six fundamentals. Therefore
$$
 2N-5-1-2p+6k=0,\qquad
 \boxed{N-p=3(1-k).}                                            \tag{C1}
$$
The choice $k=1$ removes every unpaired ten. With any nonzero chiral ten sector the only solution is $k=0$, $N-p=3$. The number of surviving chiral tens is fixed even when the symplectic rank itself is not. For $p=0$ the minimal solution is the earlier rank three. Additional symplectic partners can give $N>3$ without changing the family count. A generic full-rank later portal still leaves three antifundamentals.

This is conditional on the origin and mass hypothesis. It is legitimate to apply the mixed-anomaly test before assuming that every candidate rank actually confines. Given a hypothetical solution obeying the hypotheses, its tangent generators already bound its possible charged partners. The excluded ranks need no separately verified confining description. At the selected rank the unitary theory has six flavours for five colours, precisely the case with one flavour more than colours. Imposing this confinement pattern at the outset would already select the hidden rank. It is useful to distinguish that dynamical route from the gauge-anomaly derivation.

**An independent gauge test.** Let $b=3C_2-\sum T$ with $T({\bf5})=1/2$ for the supersymmetric one-loop coefficient. Above both strong scales, in the minimal matter content of (C1), the hidden coefficient is $b_H^{\rm color}=9$. For visible $SU(5)$ the symplectic quarks cost $N$, the hidden quarks and their baryon partner cost $3$, and each conjugate flavour fifteen costs $2$. Before adding a Higgs sector this gives
$$
 b_5=15-N-3-2p=9-3p .
$$
Each additional active vectorlike block must be subtracted separately. With one visible adjoint and a single elementary Higgs pair the coefficient becomes $3-3p$. If strict one-loop asymptotic freedom of the visible factor is imposed in that window, it selects $p=0$. Marginal running at $p=1$ requires higher orders and does not meet the strict criterion. This condition is optional. The chiral count (C1) does not use it.

### How to evade the count

The representation assumption is substantial. Keep the two baryon partners and restrict the selection symmetry on the right so that just two meson columns can pair with two elementary $({\bf6},1)_0$ fields. The visible cubic equation becomes $2(N-p)-6+2=0$. For $N=2,p=0$ there are four meson antifundamentals and two symplectic fives. Removing the latter leaves two ordinary families, with all the chosen spectators massive. The mixed $H$ anomaly still cancels. Likewise incomplete left multiplets can remove a ten and a five independently. Thus the rank result relies on maintaining full left multiplets and the irreducibility of the hidden meson columns for the mass selection. Achieving that symmetry in a larger theory is a separate problem.

There is a second diagnostic for the minimal matter content. At vanishing weak portals one can leave $H$ global and match its mixed anomaly with sterile $SU(6)_R^2$ if the only surviving charged composites are mesons neutral under $H$, with no Goldstone or topological anomaly contribution. That anomaly is $C(I_C-1)$ in the UV. The gauged test needs no such assumption about the infrared. An independent physical signature of the gauged version is a hidden baryon-to-quark charge ratio five in elementary charge units, and a unit visible Dynkin index for its conjugate partner. In a weakly coupled UV window the hidden supersymmetric one-loop coefficient is $3C-6=9$, with six colour flavour pairs and gauge-singlet partners. Measuring that coefficient or the baryon charge independently checks the selected rank. It is not necessary to infer the rank from light charged families.

## Obtaining the light spectrum

For the minimal branch $N=3,p=k=0$, the hidden theory is supersymmetric $SU(5)$ with six vectorlike flavours. For the spectrum use as an explicit additional dynamical input the usual confined description at the origin by the meson $P_i\widetilde P^a$, baryons $P^5,\widetilde P^5$, and their baryon–meson–antibaryon and determinant interactions. The anomaly selection above is UV algebra and does not rely on the dynamical assertion. Treat the other gauge factors as weak at the confinement scales. The undeformed hidden superpotential is [Seiberg, equation (5.4)](https://arxiv.org/pdf/hep-th/9402044v1#page=15),
$$
 W_H=\frac{B_H\mathcal N\widetilde B_H-\det\mathcal N}{\Lambda_H^9},
 \quad \mathcal N=P\widetilde P,\quad B_H=P^5,\quad\widetilde B_H=\widetilde P^5
$$
in raw microscopic units. At the origin these variables are regular in the confined description. The baryon interactions with $R,S$ give Dirac masses to both baryons without a meson mass. In canonical dimensional estimates a UV coupling $R P^5/M_*^3$ yields mass of order $\Lambda_H^4/M_*^3$ times an unknown normalization. Neither the determinant nor the baryon–meson term is quadratic at the origin. There are now six visible $\overline{\bf5}$'s from the meson columns and no charged spectator baryons. The symplectic sector supplies three ${\bf10}+{\bf5}$'s. A generic full-row-rank portal
$$
 \sum_{j,a} \lambda_{ja}
 \frac{(Q^i A^j Q^6)P_i\widetilde P^a}{M_*^{j+1}},
 \qquad i=1,\ldots,5 ,
$$
pairs all three extra ${\bf5}$'s with three of the six antifundamentals. Here summation over $i$ is understood. The open full-rank condition does not set any continuous coefficient to a special value. The remaining charged chirality is precisely three ${\bf10}+\overline{\bf5}$'s. The parametric pairing scales are $\Lambda_{\rm Sp}^{j+1}\Lambda_H/M_*^{j+1}$. If the cutoff is too high the unwanted charged poles can remain light. Their physical masses must be checked before invoking decoupling. Neutral symplectic traces and other singlets can remain.

The following optional charge is independent of the baryon charge. On the left fundamental take $X_L=\mathrm{diag}(1,1,1,1,1,-5)/2$. Add a right Cartan generator with entries $+5/2$ and $-5/2$ of equal multiplicity by tracelessness. Multiply by two for integral elementary charges. The light symplectic composites are ${\bf10}_1+{\bf5}_{-2}$, while the hidden meson has three $(\overline{\bf5}_{2},{\bf1}_{5})$ and three $(\overline{\bf5}_{-3},{\bf1}_{0})$ columns. The portal uses only $+5/2$ columns. It leaves light ${\bf10}_1+\overline{\bf5}_{-3}+{\bf1}_5$ per family, plus uncharged singlets. Before turning on the portal, the sterile $SU(6)$ is a global symmetry. The chosen portal generally breaks it while retaining the indicated Cartan. Its cubic anomaly is six fundamental units, but the chosen Cartan has zero sum and zero cubic trace, and the mixed $SU(6)_R^2 H$ coefficient vanishes. On the left $SU(6)_L^3$ and $SU(6)_L^2H$ vanish. This suffices for gauging the displayed $X$ with visible $SU(5)$ and $H$ given a compatible remaining sector. This optional Cartan is not used to select either rank.

For the next calculation set $C=5,N=3$ and no spectator conjugate to a symplectic or hidden meson, $p=k=0$ in the count theorem. The $Sp(6)$ confined superpotential and the use of antisymmetric-tensor insertions for generations are prior work. See [Csáki, Skiba and Schmaltz, eqs. (2), (6)](https://arxiv.org/pdf/hep-th/9607210#page=5) and [Kaplan, Lepeintre and Schmaltz, eq. (4.13)](https://arxiv.org/pdf/hep-ph/9705411#page=11). The present test concerns the whole set of vertices in the rank-selected portal vacuum.

## A family tensor that can be tested after kinetic normalization

Write $M_j=Q A^j Q$, $j=0,1,2$, with invariant symplectic contractions understood. Decompose each $SU(6)_L$ fifteen as $T_j+F_j$ under the visible $SU(5)$, with $T_j^{ab}=M_j^{ab}$ and $F_j^a=M_j^{a6}$. The tens and fives are different chiral fields. One may rescale each microscopic meson by $\Lambda_{\rm Sp}^{-(j+1)}$ to give it dimension one. In the following equations a common coefficient absorbs the scale and the convention for the visible epsilon tensor.

At zero trace expectation values the nonanomalous symplectic assignments $R(Q)=1/3,R(A)=0$ and $q(Q)=-2,q(A)=3$ require exactly three mesons and $i+j+k=4$ in the dynamical superpotential. These are selection rules of the isolated strong sector, with weak portals treated as deformations. They permit only 022 and 112. The known polynomial fixes both coefficients nonzero and equal in the raw holomorphic coordinates. In each term the flavour epsilon consumes the index 6 once, so the couplings of $F_2 T_0 T_2,F_2 T_1 T_1,F_1 T_1 T_2,F_0 T_2 T_2$ have relative weights $2:1:2:1$. With a factor $1/2$ in the symmetric ten bilinear the matrix for a five direction $h=(h_0,h_1,h_2)$ is
$$
 Y(h)=g\begin{pmatrix}
 0&0&h_2\\
 0&h_2&h_1\\
 h_2&h_1&h_0
 \end{pmatrix},\qquad \det Y(h)=-g^3 h_2^3 .                         \tag{1}
$$
This uses the confined polynomial with no independent correction to the ten-ten-five vertex. The trace origin can be enforced in a deformed theory by the singlet couplings $\eta_2 Z_2\operatorname{tr}(AJ)^2+\eta_3 Z_3\operatorname{tr}(AJ)^3/M_*$, both nonzero, where $J$ is the hypercolour symplectic tensor. The F equations set both traces to zero and their conjugate equations set the drivers to zero at the matter origin. The two singlets cost no visible index. A choice of the origin alone does not stabilize these directions.

For general rank, [Bottini, Hwang, Pasquetti and Sacchi, equation (2.4)](https://arxiv.org/pdf/2201.11090v2#page=6) give an ordered sum on the theory with trace-flipping singlets. Their meson index starts at one, so the trace-free rule reads $i+j+k=2N-2$ with our zero-based labels. See also [Bajeot and Benvenuti, equations (3.11)–(3.12)](https://arxiv.org/pdf/2201.11049v1#page=15). To move the traces one must return to the unflipped theory.

### What becomes of the prediction when the trace fields move?

In microscopic units put $a=\operatorname{tr}(AJ)^2/4$, $b=\operatorname{tr}(AJ)^3/6$, $f(z)=z^3-az-b$. In the notation of eq. (2) of Csáki, Skiba and Schmaltz these are $a=2T_2,b=2T_3$, where their $T_j$ denote traces. For dimension-one mesons divide $a,b$ by $\Lambda_{\rm Sp}^2,\Lambda_{\rm Sp}^3$ respectively. Define
$$
 P_M(z)=M_2+zM_1+(z^2-a)M_0,\qquad
 \ell(P)=[z^2](P\bmod f).
$$
Expanding the symmetric flavour epsilon contraction $\ell(\epsilon P_M^3)$ gives
$$
 3[022]+3[112]-3a[002]+a^2[000]+3b[001],
$$
where $[ijk]=\epsilon M_i M_j M_k$. This is precisely the confined polynomial up to an overall factor. In the basis $(z^2-a,z,1)$ the Yukawa form on two tens is therefore the bilinear $\ell(xy P_h)$ on the three-dimensional algebra $\mathbb C[z]/(f)$ with $P_h=h_2+zh_1+(z^2-a)h_0$. The pairing $\ell(xy)$ has matrix
$$
 \begin{pmatrix}-a&0&1\\0&1&0\\1&0&0\end{pmatrix}
$$
and determinant $-1$. Multiplication by $P_h$ has determinant $\prod_{i=1}^3 P_h(\alpha_i)$ for the three roots $\alpha_i$ of $f$, by evaluation at distinct roots and continuity at coincident roots. Thus
$$
 \det Y(h)=-g^3\prod_i[h_2+\alpha_i h_1+(\alpha_i^2-a)h_0].
$$
The three planes coincide at $a=b=0$. At nonzero discriminant $4a^3-27b^2$ they are distinct. A nontrivial double root gives a double plane and a simple plane, so the trace hypothesis is itself testable.

## A test on canonical vertices

Let $Y_\star$ be an invertible linear combination of physically resolved Yukawa matrices of the fives, and $Y_A$ any other combination. Write $K_A=Y_\star^{-1}Y_A$. In the algebra above $K_A$ is multiplication by $P_A/P_\star$. A common nonsingular change of the two matter frames $Y_A\mapsto U^T Y_A V$ changes every $K_A$ by the same similarity. A common change of the five coordinates takes linear combinations of the $Y_A$. The following tests need no choice of Kähler normalization.

* At every trace value $[K_A,K_B]=0$ for all pairs. This is stronger than the individual determinants.
* At the origin, for $q_A=\operatorname{tr}K_A/3$,
$$
 \det(Y_\star+xY_A)=\det(Y_\star)(1+xq_A)^3,\quad
 \operatorname{tr}(K_AK_B)=3q_Aq_B,\quad
 (K_A-q_AI)^3=0.
$$
* With full span some $K_A-q_AI$ has rank two and its square rank one. The ratios lie in the span of $I,N,N^2$ for the same nilpotent $N$ with $N^3=0$, $N^2\ne0$. All traceless ratios share a null line. The line and the image plane of a rank-two member are independent of which such member was used. This follows by multiplication by $z$ in the basis of powers of $z$. A rank-two nilpotent is cyclic, so once it is measured every commuting ratio must be a polynomial of degree at most two in it.

One light doublet fixes only $Y_\star$. A test with one additional resolved five already checks the cubic pencil. To test commutation measure two independent additional matrices. All require the same external fermion conventions, coherent amplitudes and a common matching scale. Widths alone generally do not give the needed phases. The null direction of the projection of extra elementary fives is allowed. A single light Yukawa by itself cannot establish this structure.

## Retaining an active light Higgs pair

In the two-sector construction label the three lifted hidden antifive columns $N_a^+$ and the three matter columns $N^-_\alpha$. With the optional Cartan grading their charges are $2,-3$. The composite tens and fives have charges $1,-2$. With just the full-rank three-row portal all $F_j$ are massive. No light Higgs overlap or pure five-ten quintic is automatic. In fact exact Cartan charge forbids the operator formed from five tens. Without additional sources the confined interactions admit a holomorphic solution at arbitrary small $T_j$ with $F_j=N^-_\alpha=0$ and $N_a^+$ fixed by the three $F$ equations. The hidden meson matrix then has at most three nonzero columns when its neutral rows are zero. Its determinant and first derivatives vanish, the baryons can remain zero, and this elimination generates no superpotential for the tens alone.

From here the symbol $H$ used as a field denotes an elementary Higgs, distinct from the hidden baryon charge. Add one vectorlike $H,\bar H$ in $5_{-2},\bar5_2$, singlets of both strong groups and neutral under the hidden baryon gauge group. Add an adjoint $\Sigma$ neutral under the extra abelian groups. These constitute a separately anomaly-free visible Higgs sector outside the matter-removal rule. Use the added interactions
$$
 W_{\rm port}=(F^T A+H b^T)N^+
    +H(M_H+\lambda\Sigma)\bar H+T\,Y_d N^-\bar H .
$$
Here $A$ is the previous invertible portal mass matrix, with rows ordered as $F_0,F_1,F_2$, and $b$ is a column of three masses. At the electric level $H P_i\widetilde P^a$ supplies $b_a$ after confinement, and $(Q A_{\rm Sp}^j Q) (P\widetilde P)\bar H$ with the requisite cutoff powers can supply $Y_d$. The latter coefficients are unpredicted. Assume that there is no independent direct ten-ten-$H$ vertex. Symmetry of the displayed charges alone would not ensure this.

Take $W_\Sigma=m_\Sigma\operatorname{tr}\Sigma^2/2+\eta\operatorname{tr}\Sigma^3/3$. In the weakly gauged regime $\Sigma=v\,\operatorname{diag}(2,2,2,-3,-3)$ with $v=m_\Sigma/\eta$ is F-flat by the traceless projection and D-flat by normality. Put the matter, hidden singlets and Higgs fields at zero. The portal leaves all their F terms zero, including those of the trace drivers. This is a supersymmetric local minimum with possible moduli, without implying a unique vacuum. Set $M_H=3\lambda v$ to leave one massless weak doublet pair and a nonzero triplet entry $m_T=5\lambda v$. This is an explicit doublet–triplet tuning. No protection of its hierarchy is inferred.

Put $\mathcal A=(A^T,b)^T$ of size $4\times3$ and $\mathcal F=(F_0,F_1,F_2,H)^T$. In the doublet sector the portal is $\mathcal F^T\mathcal A N^+$. Its null row is
$$
 h\propto\binom{-A^{-T} b}{1},\qquad h^T\mathcal A=0 .
$$
Choose unit norm after canonical field normalization. The light pair is this direction and $\bar H$. The light coupling (1) is invertible when $(A^{-T} b)_2\ne0$, an open condition. In the triplet sector the additional column $r=m_T(0,0,0,1)^T$ gives a full-rank matrix $\mathcal T=[\mathcal A,r]$. The light charged matter consists of three chiral families and a vectorlike Higgs doublet pair, with no additional charged modes under the stated rank and hierarchy assumptions.

## A measured heavy product and a dimension-five interaction

Take common $SU(5)$ kinetic metrics for each set of complete multiplets in matching the two mass matrices. Use canonical fields and allow arbitrary nonsingular mixing of the four fives, or of the three lifted antifives. Assume the unique down-type Higgs column is distinguished and unmixed kinetically with the other antifives, and for now the only splitting of the two matrices is the extra colour-triplet column. Thus $\mathcal T=[\mathcal A,r]$ still holds, with $r$ allowed to point in a general direction and $h^T r\ne0$. Let $M_{T,i}$ and $M_{D,j}$ denote the four and three positive singular masses respectively. Then
$$
 M_{\rm eff}=\frac{\prod_{i=1}^4 M_{T,i}}{\prod_{j=1}^3M_{D,j}}
            =|h^T r| .
$$
Indeed the final row of the inverse satisfies $e_4^T\mathcal T^{-1}=h^T/(h^T r)$. Also $|\det\mathcal T|^2=\det(\mathcal A^\dagger\mathcal A)\,|h^T r|^2$ by the complementary one-dimensional projection. These identities use the ordinary transpose on the holomorphic null direction. The Hermitian orthogonal complement of the columns of $\mathcal A$ is spanned by $\bar h$.

Write the two triplet sources as $J_a=\tfrac12 T_i (Y_a)_{ij}T_j$ and $\bar J=T_k(Y_d)_{k\alpha}N^-_\alpha$ with the visible contractions understood. If only $\bar H$ couples to the second source, eliminating the triplets gives
$$
 W_5=-\bar J\, e_4^T\mathcal T^{-1}J
     =-\frac{\bar J}{h^T r}\,\frac12 T_i(Y_{\rm light})_{ij}T_j .
$$
Thus the magnitude of the common inverse mass is determined by the product of physical masses, and the up tensor is the measured light one. The colour and weak contractions can annihilate components of this product. In particular a completely symmetric combination of the three ten labels drops out by the five-index antisymmetry identity. No nonzero amplitude for every family choice is implied.

**Kinetic mixing of the lifted columns can also be arbitrary.** In general canonical coordinates let the rank-three doublet matrix be $\mathcal D$ of size four by four, with unit null directions $h^T\mathcal D=0$, $\mathcal D k=0$, and let $\mathcal T=\mathcal D+r s^T$. Require the antifive source vector to be $s\bar J$ in precisely that same split direction. This alignment survives any common nonsingular change of antifive coordinates. Then
$$
 M_{\rm eff}=|(h^T r)(s^T k)|,\quad
 s^T\mathcal T^{-1}=\frac{h^T}{h^T r},\quad
 \bar J_{\rm light}=(s^T k)\bar J.
$$
The first identity is immediate in a singular basis of $\mathcal D$, since the rank-one determinant update contributes just its null-null element times the nonzero masses. The same inverse product therefore multiplies the two light tensors even in this general case. A different direction for the down vertex is a real loophole.

In particular $T N^- N^+$ has the allowed Cartan charge. A down coupling to a lifted column, or an independent ultraviolet contact term, can change the triplet amplitude. In canonical coordinates the error from a further source vector $\delta\bar J$ that does not alter the light coupling is bounded by $\|\delta\bar J\|\,\|J\|/M_{T,\min}$ in the same contracted normalization. An extra ultraviolet power of the cutoff need not make this negligible if a heavy triplet is unusually light. Measuring the additional heavy vertices or suppressing those operators is essential. Matching to observable proton decay also requires supersymmetry breaking, dressing, running and hadronic matrix elements.

### The same product in the gauge couplings

Use $g_1^2=(5/3)g_Y^2$, $\alpha_i=g_i^2/(4\pi)$ and the low-energy convention $d\alpha_i^{-1}/d\log\mu=-b_i/(2\pi)$. In a supersymmetric window below these heavy fields, above soft masses and with MSSM charged content, the combination $3b_2-2b_3-b_1$ is $12/5$. Each extra triplet pair contributes $(b_1,b_2,b_3)=(2/5,0,1)$, giving $-12/5$ in that combination. Each doublet pair contributes $(3/5,1,0)$, giving $+12/5$. Match to a common perturbative $SU(5)$ coupling, with all further threshold and finite corrections collected in $\Delta_{\rm other}$ in the same normalization. The one-loop logarithms give
$$
 2\pi\,[3\alpha_2^{-1}-2\alpha_3^{-1}-\alpha_1^{-1}](\mu)
 -\Delta_{\rm other}=\frac{12}{5}\log\frac{M_{\rm eff}}{\mu}.
$$
The matching scale cancels since $1-4+3=0$. For the familiar two-triplet version see [Hisano, Moroi, Tobe and Yanagida, equation (24)](https://arxiv.org/pdf/hep-ph/9406417#page=8). For the inverse matrix element and an explicit mass-product texture see [Antusch and collaborators, §§2.1–2.2](https://arxiv.org/pdf/1405.6962). The model-specific check is whether the projected triplet tensor above uses *this same* mass ratio. It requires the other thresholds to be fixed independently, including any splitting of other complete multiplets. A confinement threshold near the unified scale needs its own matching. No measured unification or lifetime prediction is claimed.

## Which rank assumptions matter?

With the asymptotically free sign convention $d(8\pi^2/g^2)/d\log E=b$, the hidden coefficient is $3C-6=9$. Above both strong thresholds the visible index costs in the broader class with $N-p=3$, $C=5$, $k=0$ are $N$ from the symplectic quarks, $5/2+1/2$ from $P,R$ and $2p$ from the conjugates of the symplectic mesons. Thus $b_5=9-3p$ before extra visible fields. The difference $b_{\rm hidden}-b_5=3p$ can test the choice of branch in a weak ultraviolet window, after subtracting known vectorlike contributions.

Positive $b_5$ leaves $p=0,1,2$ without such fields. With the stated elementary Higgs pair and adjoint the remaining coefficient is $3-3p$. If strict one-loop positivity for the visible nonabelian coupling is required **with that field content** up to the scales where the whole electric theory is active, only $p=0$ survives. This extra condition does not give a weak ultraviolet limit for an abelian gauge factor with charged matter or for arbitrary irrelevant operators.

The anomaly calculation alone leaves the vertex undecided. The $Sp(8)$ analogue has nonzero cubic coefficients for 123 and 222 at its trace origin. [Csáki, Skiba and Schmaltz, eq. (6)](https://arxiv.org/pdf/hep-th/9607210v1#page=5) gives weights $3:6:1$ for 033, 123 and 222. All have $i+j+k=6$ there, by $q(A)=3$, $q(Q)=1-N$. Lift $M_0$ by one full conjugate flavour fifteen. In the surviving grades $1,2,3$ the cubic for $h_1,h_2,h_3$ has matrix
$$
 \begin{pmatrix}
 0&c h_3&c h_2\\
 c h_3&d h_2&c h_1\\
 c h_2&c h_1&0
 \end{pmatrix},\qquad
 \det=2c^3 h_1h_2h_3-c^2d h_2^3 .
$$
For $c\ne0$ this is not a cube, and a change of nonsingular kinetic coordinates cannot make it one. This comparison belongs to the broader spectator selection, before imposing the extra elementary visible field budget. Lifting a general linear combination of mesons would require analyzing the corresponding restriction.

## Scope of a common family vacuum

The new tens are graded by powers of a hypercolour tensor. Their kinetic terms need not form a Cartesian $SO(3)$ multiplet. In particular the chiral count alone supplies neither the determinant-one preon boost nor the charged-singlet relations of [the quark inverse](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/QUARK-INVERSE.md). The optional Cartan grading also distinguishes the present light theory from the purely quintic one.

### A precise geometric comparison

An actual coupling comparison is possible with [ConnesKK 124.2](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/results/124_lepton_families_as_form_kernels.md#2-the-overlap-matrix). In the raw coordinates, reversing the rows of (1) gives $g(h_2 I+h_1 S+h_0 S^2)$ with $S$ the upper shift. Reversing the chain order gives the lower shift, which equals the normalized Lefschetz operator $L/\sqrt2$ on the three orthonormal harmonic forms of the projective plane. The coefficient of the single shift is rescaled by $\sqrt2$ in the form convention. This identifies the holomorphic ratio algebra. A measurable invariant distinguishes mere algebraic similarity from the much stronger agreement of Hilbert-space structures.

In the canonical matter basis take the two-dimensional span $\mathcal N$ of all $K_A-q_A I$. Its product space $\mathcal N^2$ is the line of squares of the regular nilpotent. Choose any nonzero $R$ in the Hilbert–Schmidt complement of $\mathcal N^2$ in $\mathcal N$. Then
$$
 \boxed{\quad 0<\frac{4\|R^2\|_F^2}{\|R\|_F^4}\le 1.\quad}
$$
Equality is necessary and sufficient for the canonical ratio algebra to be unitarily equivalent to the normalized Lefschetz chain on these three states. Indeed choose an orthonormal basis adapted to the null line and the image plane of a regular nilpotent. Every element of $\mathcal N$ is strictly upper triangular, and the square line has just the $13$ entry. Orthogonality removes that entry from $R$. Write its $12,23$ entries as $a,b$. Both are nonzero and the quotient is $4|ab|^2/(|a|^2+|b|^2)^2$. Equality makes both magnitudes equal, and diagonal unitary phases remove their phases. Conversely the standard chain attains equality. The span and the quotient are independent of which invertible $Y_\star$ is used because division by any unit preserves the maximal ideal.

For a common canonical ten frame and symmetric $Y_A$, equality actually restores the whole vertex space up to a change of five coordinates. Take $S$ in the measured ratio algebra to be the unit upper shift. Then $Y_\star S$ is symmetric, so $S^T Y_\star=Y_\star S$. Solving the nine entries gives exactly (1) with arbitrary coefficients and nonzero $h_2$. Multiplication by $I,S,S^2$ generates all three independent matrices. Conversely that symmetric space gives equality. With separately normalized left and right frames this last extension needs an independently calibrated identification. For a diagonal ten kinetic metric $\operatorname{diag}(Z_0,Z_1,Z_2)$ the two shifts are proportional to $\sqrt{Z_0/Z_1},\sqrt{Z_1/Z_2}$. Equality is exactly $Z_1^2=Z_0Z_2$. No strong Kähler computation enforcing this relation is assumed.

Even saturation would not fix a mass spectrum. For any positive ordered $u<c<t$, choose the signed eigenvalues $(-c,u,t)$, set $g=1$, $h_2=(uct)^{1/3}$, $h_0=t+u-c-h_2$ and
$$
 h_1^2=-\frac{(h_2+c)(h_2-u)(h_2-t)}{h_2}.
$$
The last expression is positive by $u<h_2<t$. Equation (1) then has the correct trace and determinant, and its characteristic polynomial at $h_2$ is $-h_2 h_1^2$, which fixes the remaining coefficient. Its singular values are exactly the prescribed triple. Overall normalization can be traded against the light composite overlap and $g$. Predicting any light ratio requires a separate principle selecting $b$ relative to $A$, together with the metric.

The three observed family labels and this algebra need not arise from one theory. In particular a diagonal basis correspondence does not identify a quark ten with a lepton form mode. The shared hypothesis to test is the existence of the normalized coupling algebra in the same family frame. An independently measured nonsaturating quotient rules out that specific identification even if the dimension count agrees.

## A smaller selection group and an explicit portal

There is a way to enforce indivisibility of the six meson columns with a simple gauge group. In this alternative replace $SU(6)_R$ by a weakly gauged $SU(2)_R$ acting irreducibly on the six hidden antiquarks. Here the label $R$ denotes a flavour group, with no identification with a weak right-handed gauge group. The unique six-dimensional irreducible of $SU(2)$ has spin $5/2$. This supplies an independent way of obtaining that representation once the six-dimensional space and its irreducibility are chosen. It does not impose a compactification.

The mixed $SU(5)^2H$ equation is unchanged. The only possible elementary partner of a visible, $H$-charged primitive still lies in the dual of $P^C$. At $C=5$ the second baryon is the fifth exterior power of the spin-$5/2$ six, which is its dual because the determinant is trivial. It is also irreducible. The net partner multiplicity is one by the gravitational equation. A partner of the hidden meson must still cover all six columns. Equation (C1) follows unchanged.

**Gauge checks.** With $T(1/2)=1/2$, the spin-$5/2$ index is $35/2$. The five hidden-colour copies of the antiquark and the one baryon partner give six copies, so the mod-two anomaly vanishes. Their $SU(2)_R^2H$ contributions are proportional to $-5+5=0$. There is no perturbative cubic $SU(2)$ anomaly or mixed triangle with just one simple-group generator. All these statements are on the selected matter branch. A Higgs system for the flavour group must separately pass these tests.

**One construction of a full-rank coupling.** Use a neutral flavour adjoint $J$ and a vectorlike pair $v,\widetilde v$ in the six and its dual. They are singlets of both strong groups and neutral under the visible and baryon gauge factors. Use a phase with a normal adjoint along the Cartan and $\widetilde v=v^\dagger$ on the scalar expectation values. This solves the flavour D equation. With only the portal terms below and no potential fixing these three fields the origin of charged matter is F-flat. These are allowed moduli, with no claim of stabilization. Write $\mathcal J$ for the spin-$5/2$ matrix of the adjoint divided by a fixed ultraviolet mass. The portal may include, for every available five $F_j$, the invariant
$$
 F_j^i\,\big[\widetilde v^{\,T}\mathcal J^j\big]_a\,\mathcal N_i^a,
 \qquad \mathcal N_i^a\ \propto\ P_i\widetilde P^a .
$$
Here $\widetilde v$ is written as a column of dual components. In electric variables supply the powers of the cutoff required by dimension. The portal is introduced after specifying the symmetric mass selection. One should keep symmetry-breaking spectator couplings negligible for that selection. In particular allowing arbitrary additional elementary matter chiral under $SU(5)$ with masses from these new expectation values would change the problem.

On the minimal branch $j=0,1,2$. Every three distinct nonzero components of the dual vector give a three-column minor proportional to their product times the Vandermonde in the three distinct Cartan weights. This proves full row rank on an open set. The prescription uses a single direction and successive powers of a generator. It introduces no separate direction for each observed family. Additional coefficients can deform the portal without changing the rank away from a determinant zero. At higher symplectic rank one must check the map on the three surviving combinations. This argument assumes the portal is present and does not derive its absolute strength.

**Cost.** Before the flavour Higgs fields, the one-loop supersymmetric coefficient of this optional gauge factor is $6-6(35/2)=-99$. The pair and adjoint cost another $35+2$. Consequently this variant needs a weak coupling and a finite ultraviolet range, or an ultraviolet completion. The gauging is unnecessary in the global selection version. It is also separate from the optional column Cartan charges of the previous six-flavour construction. The two charge assignments need not commute.

For comparison, a [different compact model](https://github.com/arivero/conneskk/blob/3de1c6f84d09b468a1c26b68a4657ade555304f8/results/issues/37.md) projects two adjacent weights of an ambient spin-$5/2$ representation to generate a derivative coupling of magnitude $2/R$ on a family sphere. The representation agrees. The projection, the radius, the coupling of these modes to the charged matter and the signs of the vectorlike masses are additional ingredients. The anomaly calculation does not establish that the models share these ingredients.

### Compatibility with the gauged right-handed selection variant

If the separate spin-$5/2$ flavour construction replaces the Cartan grading, the rank of the **four** rows of the portal must still be three in the six hidden columns. A generic extra row of six independent entries would remove the light Higgs. One compatible invariant prescription uses
$$
 w_j=\widetilde v^{\,T}\mathcal J^j,\quad
 W_{\rm port}\supset \sum_{j=0}^2\left(a_j F_j+b_j H\right) w_j\mathcal N
$$
with all $a_j\ne0$, $b_2\ne0$ and the appropriate suppression scales. On the rank-three branch from the Vandermonde determinant, $h$ is proportional to $(-b_0/a_0,-b_1/a_1,-b_2/a_2,1)$. The light doublet coupling is full rank. The family direction of the Higgs has not been predicted. A term with $H w_3\mathcal N$ can add an independent row unless the vector has support on at most three weights or the operator is forbidden. When only three components are active the higher powers reduce on those three by polynomial interpolation. In the absence of the Cartan grading the matter antifives and $\bar H$ also require an independent selection rule or calibrated separation. No claim is made that the two alternative flavour symmetries can simply be imposed together.

## How much of the flavour current must connect light and heavy states?

In the weakly gauged spin-$5/2$ variant, the answer is **at least $6/35$ of the summed squared strength**. Equality fixes a second ratio, $5/8$, in the light states. The first bound applies to every rank-three portal with the specified current. The second requires a particular family subspace, which the portal can realize. These are four-dimensional predictions independent of a compactification.

Let $V$ be the six meson columns in a single visible component of $\overline{\bf5}$. Write $J_a$ for Hermitian spin-$5/2$ generators on $V$, with $[J_1,J_2]=iJ_3$ and cyclic permutations. Use $P$ for the orthogonal projector onto the three unpaired columns in canonical coordinates, $Q=I-P$ for the three paired columns. Here $P$ is a projector, unrelated to the electric quark. Keep the minimally coupled current of a complete six with a common wavefunction norm, and vary $P$. The strength for a transition out of the light space and the total strength from that space are

$$
 L=\sum_{a=1}^3\|QJ_a P\|_F^2,\qquad
 D=\sum_{a=1}^3\|J_a P\|_F^2=3\frac52\frac72=\frac{105}{4}.
$$

These are sums of squared canonical current vertices, with the same gauge coupling factored out. Summation over the three gauge directions is invariant under orthogonal mixing of their mass eigenstates. To infer the ratio from rates requires removal of kinematic factors and summation over the whole paired space. This assumes a scale window resolving those states while the mesons admit a local description. In a Higgs phase, additional current operators or metrics depending on the flavour-breaking fields need independent calibration. The common irreducible norm is forced by the symmetric kinetic term before breaking. The rank hypotheses alone do not control all corrections after breaking. If an extra Higgs antifive mixes with the matter, the three light matter directions must still be identifiable inside $V$ and the heavy sum must resolve the whole complement there.

**Proposition.** $L\ge9/2$, equivalently $L/D\ge6/35$. Equality holds exactly when $P$ selects the top three weights of some oriented axis.

**Proof.** On $\mathbb C^2\otimes V$ let

$$
 \Pi=\frac{\sum_a\sigma_a\otimes J_a+(7/2)I}{6},
 \qquad \widehat P=I_2\otimes P .
$$

The Pauli identity gives $(\sigma\cdot J)^2=35I/4-\sigma\cdot J$. Thus $\Pi$ is an orthogonal projector. Its compression $A=\widehat P\Pi\widehat P$ on the six-dimensional retained space has trace $7/2$ and spectrum in $[0,1]$. At fixed sum, the sum of squares is largest when at most one eigenvalue is interior, by transferring weight from a smaller to a larger interior entry until one hits an endpoint. Therefore

$$
 \frac14\le\operatorname{tr}(A-A^2)
 =\|(I-\widehat P)\Pi\widehat P\|_F^2
 =\frac{2L}{36}.
$$

The last equality uses $\operatorname{tr}(\sigma_a\sigma_b)=2\delta_{ab}$. Equality requires eigenvalues $1,1,1,1/2,0,0$. The off-diagonal block $B=(I-\widehat P)\Pi\widehat P$ then has rank one since $B^\dagger B=A-A^2$. Write $B=|u\rangle\langle v|$. Its spinor partial trace vanishes by tracelessness of each Pauli matrix. With $u=(u_1,u_2)$, $v=(v_1,v_2)$ this reads
$$
 [u_1\ u_2][v_1\ v_2]^\dagger=0.
$$
Both nonzero matrices have two columns. Their row spaces are orthogonal, so both have rank one. Thus $u$ and $v$ factor into internal vectors times orthogonal two-spinors. A common rotation makes $B$ proportional in the spinor factor to $|+\rangle\langle-|$. Comparing blocks gives $QJ_3P=QJ_+P=0$, where $J_+=J_1+iJ_2$. Distinct weights and invariance under raising force $P$ to select the three highest weights. Conversely, for that subspace the single crossing step has squared ladder coefficient $9$, contributing $9/2$ to $L$. Reversing the axis exchanges highest and lowest. $\square$

### A portal attaining equality

In the adjoint portal write the three rows, up to invertible row transformations, as $v^\dagger, v^\dagger\mathcal J, v^\dagger\mathcal J^2$, with $\mathcal J$ proportional to a Hermitian generator as in the normal Cartan vacuum. The paired space is $\operatorname{span}(v,\mathcal J v,\mathcal J^2v)$.

* Take $v$ to be a spin coherent state, the highest weight for an axis $n$, with the adjoint pointing in a nonparallel direction. Each power lowers the minimum weight by one with nonzero coefficient. Thus the paired space consists of $5/2,3/2,1/2$ along $n$ and the light space of their negatives. This is an allowed D-flat choice with the conjugate pair and normal adjoint. It uses no special angle apart from nonalignment.
* If the adjoint is parallel to $n$, take $v$ supported on precisely those three positive weights, all nonzero. The three rows span the same space by the Vandermonde determinant. Every higher power lies in it. Thus the four-row Higgs extension can retain rank three even with an additional $H w_3\mathcal N$ term. In the nonparallel coherent example $\mathcal J^3 v$ reaches $-1/2$, so an independent fourth row generally removes the light Higgs. That case needs a selection rule.
* These exhaust saturation for the given three rows, up to rotations and the orientation of $n$. Choose $n$ so the paired space is the upper triple. For a transverse adjoint component the absence of a $-1/2$ coefficient in $\mathcal J v$ forces $v_{1/2}=0$. The same condition on $\mathcal J^2v$ forces $v_{3/2}=0$. The remaining vector is coherent. For a parallel adjoint, full row rank requires all three coefficients.

For a concrete way to impose coherence, add a neutral-under-$H$ and visible-singlet chiral driver of flavour spin three, with superpotential $X_3\cdot(vv)_3$. In the spin-$5/2$ realization by binary quintics $f(x,y)$ the spin-three component of $vv$ is proportional to the Hessian determinant $f_{xx}f_{yy}-f_{xy}^2$. Indeed this is a nonzero equivariant quadratic sextic and spin three occurs once in the symmetric square. With $f=x^5 p(y/x)$ its vanishing says $5pp''-4(p')^2=0$. On a patch with $p\ne0$, $(p^{1/5})''=0$, so polynomial continuation makes $f$ a fifth power of a linear form. Conversely each such power has zero Hessian. Thus nonzero solutions are exactly coherent states. At $X_3=0$ the additional F equations on the original fields vanish. One can retain $\widetilde v=v^\dagger$ on the D-flat locus. This optional driver adds index $28$ to the already costly flavour matter content. It fixes neither nonzero magnitude nor nonalignment. In a model with the extra Higgs row it also leaves the higher-power restriction to be explained.

### Which geometric ratio transfers?

Choose the axis so the light weights are $-5/2,-3/2,-1/2$. For the circularly polarized source $J_+$ the squared successive light-to-light matrix elements are $5,8$ and the step into the paired space has strength $9$. Thus the ordered ratio of the two light strengths is $5/8$. The axis is measurable up to conventions from the vector $\operatorname{tr}(P\vec J)$ and the light eigenstates from $PJ_nP$. Extracting a circular source from real massive gauge fields requires coherent amplitudes or reconstructed current matrices. A useful test without choosing phases uses $R=PJ_+P$ on the light subspace. Its square is orthogonal to $R$ in the Hilbert–Schmidt metric and
$$
 \frac{4\|R^2\|_F^2}{\|R\|_F^4}=\frac{4\cdot5\cdot8}{(5+8)^2}=\frac{160}{169}.
$$
The value for the normalized Lefschetz chain is one. Hence even on the minimum-transfer branch the compressed current generates the same complex three-step algebra but has a different canonical metric invariant. The tens are flavour singlets. Their Yukawa ratios and this antifive current act on different spaces. An assertion identifying them unitarily would require the ten ratio invariant to be $160/169$ too. For a diagonal ten metric this means $Z_1^2/(Z_0 Z_2)=5/8$ or $8/5$. No equality of the two invariants is needed by the gauge theory.

The paired $1/2,3/2$ lines have transition magnitude $\sqrt8$. On the orbit of the axis these two eigenspaces give the weight-line bundle of the [projected sphere connection](https://github.com/arivero/conneskk/blob/3de1c6f84d09b468a1c26b68a4657ade555304f8/results/issues/37.md#what-can-fix-the-magnitudes), up to simultaneous orientation reversal. A unitary complex derivative on a round sphere would multiply the matrix element by $1/(\sqrt2 R)$, giving $2/R$. The six supply the ambient representation and this group-theoretic coefficient. The orbit is a space of directions in a four-dimensional flavour theory. Gauging the rotations makes simultaneous changes of orientation gauge equivalent. An internal spatial sphere, a radius, an isolated two-line kinetic sector and opposite-chirality partners would need extra dynamics. The remaining $5/2$ line actually couples with magnitude $\sqrt5$ before projection. The positive and negative triples are connected by the central ladder step, and an independent Cartan assigning a constant opposite charge to each triple fails to commute with it. The optional Cartan grading and the irreducible gauge variant therefore cannot both be retained as commuting symmetries on the six.

For any irreducible spin $j$ of dimension $d=2j+1$ and retained rank $0<r<d$, the same argument with $\Pi=(\sigma\cdot J+(j+1)I)/d$ gives $\operatorname{tr} A=r+r/d$ and $L\ge r(d-r)/2$, with equality precisely on extremal weight strings. In particular the pair $1/2,3/2$ used in the compact projection has crossings of squared strengths $9$ and $5$, so $L=7$ out of $D=35/2$. Exactly $2/5$ of its current strength couples to the omitted lines in the minimally gauged six.

### Stability of the current test

For the minimally coupled spin-$5/2$ six, put $\delta=L-9/2$. Measure the three light-to-light current matrices and let $n$ point along $\operatorname{tr}(P\vec J)$. Write $E$ for the top three weights of $J_n$. Take the circular source $J_+$ with this quantization axis. Let $s_1\ge s_2\ge s_3$ be the singular values of $PJ_+P$ on the light subspace. This definition tests the two strengths without requiring a choice of phases or of light basis.

**Proposition.** Suppose $0\le\delta\le1/8$ in generator units. Then $n$ is defined and
$$
 \tfrac12\|P-E\|_F^2
 \le \eta:=\tfrac92-|\operatorname{tr}(P\vec J)|\le \tfrac{11}{5}\delta .
$$
For $\lambda=8,5$ define
$$
 l_\lambda=(1-\eta)\sqrt\lambda-\sqrt8\,\eta,\qquad
 u_\lambda=\sqrt{\lambda+(9-\lambda)\eta}+\sqrt8\,\eta .
$$
Then
$$
 \boxed{\quad
 \left(\frac{l_5}{u_8}\right)^2
 \le \frac{s_2^2}{s_1^2}
 \le \left(\frac{u_5}{l_8}\right)^2 .\quad}
$$
One may replace $\eta$ by $11\delta/5$ in these bounds. The interval converges to $5/8$ with width $O(\delta)$, although the subspace error is only bounded by $O(\sqrt\delta)$. The constants are sufficient, with no optimality claim. If the measured observable is $L/D$, then $\delta=(105/4)(L/D-6/35)$.

**Proof of alignment.** Retain the compression $A$ and off-diagonal block $B$ of the preceding proof. Write $e=\delta/18$, so $\|B\|_F^2=1/4+e$. Order the six eigenvalues of $A$ decreasingly. Let $a$ be the sum of deficits from one in positions 1 through 3, $b$ the sum of entries in positions 5 and 6, and $c$ the fourth eigenvalue. The trace gives $c=1/2+a-b$. The sum of squares of those deficits and bottom entries is at most $(1-c)a+cb$. Substitution in $\operatorname{tr}(A-A^2)$ gives $e\ge(a+b)/2$. The singular term of $B$ corresponding to $c$ therefore has squared strength
$$
 p=c(1-c)\ge1/4-4e^2,\qquad t=\|B\|_F^2-p\le e+4e^2.
$$
Since $e\le1/144$, $t\le37e/36$ and $t/p\le1/35$. In particular this is the unique largest term. Write
$$
 B=\sqrt p\,|u\rangle\langle v|+B_0,\qquad B_0v=B_0^\dagger u=0,\qquad \|B_0\|_F^2=t .
$$

Let $\rho_u,\rho_v$ be the two reduced spinor density matrices of the unit vectors $u,v$, and put $h=\operatorname{tr}(\rho_u\rho_v)$. The central estimate is $h\le t/(p-t)$. To prove it set
$$
 C=\operatorname{tr}_{\rm spin}|u\rangle\langle v|,\qquad K=I_2\otimes C .
$$
Then $\|C\|_F^2=h$ and $\langle u,Kv\rangle=h$ by expanding in the two spin components. Because $\operatorname{tr}_{\rm spin}B=0$, the Hilbert–Schmidt inner product of $K$ with $B_0$ is $-\sqrt p\,h$. Only the part $K_0=(I-uu^\dagger)K(I-vv^\dagger)$ contributes. Its squared norm is
$$
 \begin{aligned}
 \|K_0\|_F^2
 &=2h-\operatorname{tr}(\rho_u\rho_v^2)-\operatorname{tr}(\rho_v\rho_u^2)+h^2\\
 &=\det\rho_u+\det\rho_v+h^2\le h+h^2.
 \end{aligned}
$$
The two subtracted terms are $\|Kv\|^2$ and $\|K^\dagger u\|^2$ in either order. The second identity uses $\rho^2=\rho-(\det\rho)I$ for a trace-one two-dimensional matrix. In Bloch vectors $\alpha,\beta$, $h-\det\rho_u-\det\rho_v=|\alpha+\beta|^2/4$. Thus $ph^2\le t(h+h^2)$ as claimed.

The spin polarization difference of the leading term satisfies
$$
 \frac{|\alpha-\beta|}{2}\ge\sqrt{1-2h}
 \ge\sqrt{1-\frac{2t}{p-t}}\ge1-\frac{11t}{10p}.
$$
The first inequality follows by squaring and the last by squaring for $0\le t/p\le1/35$. To relate this to the measured current, in any spin axis $z$ one has
$$
 \tfrac12\operatorname{tr}\big[(\sigma_z\otimes I)(BB^\dagger-B^\dagger B)\big]
 =\frac{\|QJ_-P\|_F^2-\|QJ_+P\|_F^2}{36}
 =\frac{\operatorname{tr}(PJ_z)}{18}.
$$
Here $B$ is extended by zero on the full tensor space. In the last equality the internal light contributions cancel under trace and $[J_+,J_-]=2J_z$. The leading term contributes $p(\alpha-\beta)/2$ to this vector identity and the remainder has length at most $t$. Consequently
$$
 |\operatorname{tr}(P\vec J)|/18\ge p-21t/10
 =1/4+e-31t/10 .
$$
This gives $\eta\le(31\cdot37/360-1)\delta\le11\delta/5$. In the measured axis the missing occupation of the three upper weights equals the occupation of the lower three. Moving this amount across a weight gap of one costs at least that much in the projected trace of $J_n$. Thus $\operatorname{tr}(P(I-E))=\|P-E\|_F^2/2\le\eta$.

**Proof of the strength estimate.** Choose an isometry $W$ from the top triple to the light subspace in the form $W=(C_1,S)^T$ in the splitting $E\oplus(I-E)$, with $C_1=\sqrt{I-S^\dagger S}$ positive by polar decomposition. Then $\|S\|_{\rm op}^2\le\eta$. Write $J_+$ in blocks with diagonal parts $U,V$, each of norm $\sqrt8$, and crossing part $3|1/2\rangle\langle-1/2|$ from bottom to top. Therefore
$$
 W^\dagger J_+ W=C_1 X+S^\dagger V S,\qquad
 X=U C_1+3|1/2\rangle\langle-1/2|S .
$$
The crossing part is orthogonal to the image of $U$. Hence $\|Xy\|^2=\|U C_1y\|^2+9|\langle-1/2|Sy\rangle|^2$. For the $i$th squared singular value $\lambda_i=8,5,0$ of $U$, restrict $y$ to the inverse under $C_1$ of the span of the right singular vectors with indices $i$ through 3. On this subspace
$$
 \|Xy\|^2\le\lambda_i\|C_1y\|^2+9\|Sy\|^2
 \le[\lambda_i+(9-\lambda_i)\eta]\|y\|^2 .
$$
The min–max principle gives the upper estimate for $X$. For the lower estimate, $X^\dagger X\ge C_1 U^\dagger U C_1$ and the least singular value of $C_1$ is at least $\sqrt{1-\eta}$. Multiplying by $C_1$ on the left therefore gives $s_i(C_1 X)\ge(1-\eta)\sqrt{\lambda_i}$. Finally $\|S^\dagger V S\|_{\rm op}\le\sqrt8\,\eta$. The singular-value perturbation inequality gives the stated interval, with $l_8,l_5>0$ throughout the specified range. $\square$

## What does a normalized three-step family vertex predict?

**Question and result.** At the trace origin the saturated ten vertex and the three up singular values put the full-rank coupling on one closed interval with conjugate phases. They predict the mass-basis strengths of its intrinsic rank-one direction. Adding CKM data excludes a direct pairing with the normalized three-state spin-$5/2$ shift. The minimal unified down and charged coupling already fails on the two available lepton endpoints. An explicit one-singlet deformation aligned to the common null line instead confines the middle Yukawa to a narrow interval and predicts an independent heavy-lepton residue. This last result is conditional on alignment and the absence of other flavour-dependent unified thresholds.

Use the preceding spectator condition, confined vertex and portal. The quantitative example assumes saturation of the ten-matrix inequality with value one. It need not assume saturation of the antifive current inequality. The letter $A$ now denotes an up-sector amplitude, $H$ a squared mass matrix, and $P$ a diagonal phase matrix where indicated. Take the [twelve charged-flavour inputs](https://github.com/arivero/chatpublic/blob/32f8da0861c7d055895f9ca4baed5c96974c2f0d/discussions/2026-12-26-the-missing-parameter/twelve-inputs.md) at $2\times10^{16}$ GeV with $\tan\beta=30$ and a 3 TeV supersymmetric threshold, following [Antusch, Hinze and Saad, Table 6](https://arxiv.org/pdf/2510.01312v2#page=16). Only the two charged-lepton endpoints and the ten quark entries enter the formulas. Numerical bounds use the rounded central values at tree matching unless a box is specified. We use $y_l,y_m,y_h$ for the charged Yukawas in ascending order.

## The exact inverse of the saturated vertex

Work on the minimal rank-three branch. Assume that the two ten legs have a common canonical frame, that the full span of five vertices is resolved and that its shift test saturates. With the null line and the image plane as an orthonormal flag the shift can be taken to be the unit upper shift $S$. The ten vertex satisfies $S^T Y=Y S$. Rephasing the common ten fields and the light Higgs sets

$$
 Y=\begin{pmatrix}0&0&A\\0&A&C\\A&C&D e^{i\phi}\end{pmatrix},
 \qquad A>0,\quad C,D\ge0.
$$

Before rephasing the invariant phase is $\arg(bd/c^2)$ for $Y_{02}=a$, $Y_{11}=b$, $Y_{12}=c$, $Y_{22}=d$. This needs $|a|=|b|$. Rescaling the strong kinetic metric can violate saturation, in which case the following inverse need not apply.

Denote the positive up singular values by $u,y_c,t$ and set $T=\sum y_i^2$, $B=\sum_{i<j}y_i^2 y_j^2$, $x=C^2$, $E=B-A^2T$. The determinant, trace and sum of squared two-row minors give

$$
 A=(u y_c t)^{1/3},\qquad
 D^2=T-3 A^2-2x,\qquad
 2AxD\cos\phi=x^2-E.                                      \tag{F1}
$$

Indeed the adjugate norm squared is $3A^4+2A^2x+|A D e^{i\phi}-x|^2$. The three coefficients of the characteristic polynomial of $Y^\dagger Y$ are sufficient. The exact feasibility test is $x\ge0$, $D^2\ge0$ and

$$
 (x^2-E)^2\le4A^2x^2(T-3A^2-2x).
$$

If $xD=0$ the left side must vanish and the phase is redundant. Here $u<A<y_c<t$, $E>0$ and $(T-3A^2)^2/4>E$, excluding both such endpoints. At equality the matrix is real. Its determinant is negative and its central diagonal entry positive, so it has one negative eigenvalue. For real eigenvalues $\lambda_i$ the characteristic polynomial at $A$ gives $x=-\prod_i(A-\lambda_i)/A$. Only two choices are positive. Negative $u$ fails because both positive eigenvalues exceed $A$. Negative $t$ gives $Y_{22}=u+y_c-t-A<0$, and negative $y_c$ gives $Y_{22}=u+t-y_c-A>0$. Hence

$$
 x_-=\frac{(A+t)(A-u)(y_c-A)}{A}\le x\le
 x_+=\frac{(A+y_c)(A-u)(t-A)}{A}.                         \tag{F2}
$$

These are the only boundaries in the open domain. The point $x=\sqrt E$ lies between them. The interior has phases $\pm\arccos[(x^2-E)/(2AxD)]$ modulo $2\pi$, joined at the real endpoints. No CP choice has been inferred from real masses. The CKM phase is a separate datum.

For the supplied inputs $A=0.00124485$, $x_-=0.0000733122$, $x_+=0.00131761$. Thus $0.0085623\le C\le0.036299$ and $0.49964<D<0.50214$ with the two magnitudes correlated. In direct vertex coordinates $6.8781\lesssim C/A\lesssim29.1593$ and $401.37\lesssim D/A\lesssim403.37$. In the portal convention with a common canonical coupling $g$ and orthonormal fives, $|g|(|h_2|,|h_1|,|h_0|)=(A,C,D)$. If $f^2=\sum_{j=0}^2 |h_j|^2$ is the composite fraction,

$$
 |g|^2 f^2=T-2A^2-x,\qquad
 0.50096\lesssim |g|f\lesssim0.50221,\qquad
 0.99736<|h_0|/f<0.99986.
$$

In particular $|g|\ge\sqrt{T-2A^2-x_+}$ since $f\le1$, with strict inequality for a nonzero elementary overlap. A nonzero $h_2$ is compulsory. The overlap $h_1$ cannot vanish at the supplied data. If only the ten shift is normalized, an unknown nonsingular change of five coordinates leaves (F1) intact but invalidates the interpretation as physical Higgs fractions. This distinction matters for the portal null row $(-A_{\rm port}^{-T}b,1)$.

## A second direction with a fixed normalized flavour content

Let $U^T Y U=\mathrm{diag}(u,y_c,t)$ be a Takagi decomposition. Denote $P_{ki}=|U_{ki}|^2$, $k=0,1,2$ and $\lambda_i=y_i^2$. A spectral projector evaluated at row zero gives, for distinct $i,j,k'$,

$$
 P_{0i}=\frac{A^2(\lambda_i-2A^2-x)+\lambda_j\lambda_{k'}}{(\lambda_i-\lambda_j)(\lambda_i-\lambda_{k'})},\qquad
 P_{2i}=\frac{\lambda_i}{A^2}P_{0i},\qquad P_{1i}=1-P_{0i}-P_{2i}.       \tag{F3}
$$

For the first identity use $(Y^\dagger Y)_{00}=A^2$ and $[(Y^\dagger Y)^2]_{00}=A^2(T-2A^2-x)$. For the second use the zero-row Takagi equation $A U_{2i}=y_i U_{0i}^*$. The other equation $(y_i^2-A^2)U_{1i}=C(A U_{2i}+y_i U_{2i}^*)$ reconstructs the middle row from a phased last row. Thus phase and magnitude cannot be varied separately. Every probability in (F3) is affine in $x$ and its extrema occur on the two real branches.

| Quantity | At $x_-$ | At $x_+$ |
|---|---:|---:|
| $\lvert U_{0u}\rvert$ | 0.999881 | 0.997903 |
| $\lvert U_{0c}\rvert$ | 0.0152504 | 0.0646843 |
| $\lvert U_{0t}\rvert$ | 0.00247804 | 0.00247192 |
| $P_{2u}$ | 0.00000491997 | 0.00000490053 |
| $P_{2c}$ | 0.000290294 | 0.00522247 |
| $P_{2t}$ | 0.999705 | 0.994773 |

There is a unique rank-one line in the full vertex span. Setting $a=0$ removes the determinant, and the remaining $2\times2$ minor is $-c^2$, so the line is $Y_R\propto e_2e_2^T$. The normalized amplitude weights for this five direction are

$$
 \frac{|(U^T Y_R U)_{ij}|^2}{\|Y_R\|_F^2}=P_{2i}P_{2j}.
$$

The row-summed top strength lies between 0.99477 and 0.99971, and the up strength lies between $4.9005\times10^{-6}$ and $4.9200\times10^{-6}$. The joint locus is a line segment in the three row sums. It is an independent test of saturation even with unknown kinetic normalization of the fives. This is a statement about coherent Yukawa amplitudes in an identified direction. A single heavy mass eigenstate coincides with that direction only with extra alignment. For a decay interpretation one must strip phase space and identical-particle factors.

## What CKM mixing allows on the same ten

Write the common down tensor as $D_5$ with ten rows and antifive columns. Its left Hermitian matrix is $H=D_5^*D_5^T$. In the flag frame

$$
 H=U P V\,\mathrm{diag}(d^2,s^2,b^2)\, V^\dagger P^\dagger U^\dagger,
 \qquad P=\mathrm{diag}(e^{i\alpha_i}).
$$

Two relative phases in $P$ survive the CKM convention. For fixed $x,\phi$ define $v_j=(U P V)_{0j}$ and $w_j=|v_j|^2$. Each $|v_j|$ is bounded above by the sum of $|U_{0i}V_{ij}|$ and below by twice the largest summand minus the sum or zero, whichever is larger. Each individual triangle bound is sharp. The phases must be shared between columns and $\sum_j w_j=1$. Both conjugate up branches allow the same $w_j$ locus because the two row phases are free. In particular the down tensor without an added restriction fits every CKM matrix. CKM alone does not determine $\phi$.

Using (F3) and the supplied rotation convention gives conservative central bounds

$$
 |v_d|>0.957,\qquad 0.161<|v_s|<0.289,\qquad |v_b|<0.0084,\qquad
 \sqrt{H_{00}}<0.00177.                                      \tag{F4}
$$

The last inequality follows by squaring the individual upper bounds with weights $d^2,s^2,b^2$. It bounds the norm of the down vertex on the intrinsic null line of the ten shift.

### Can a projected spin multiplet supply the down tensor?

The portal with three nonzero components of the dual vector can leave exactly the complementary three Cartan weights light. On an outer consecutive triple the compressed raising map has coefficients $\sqrt5,\sqrt8$ up to orientation. A generic Vandermonde kernel does not select this triple. The Hilbert-space quotient $4\|R^2\|_F^2/\|R\|_F^4$ is $160/169$ for these weights, unlike the saturated ten value of one. Similarity of the nilpotent algebras does not give unitary equivalence.

As a sharper optional hypothesis impose a balanced module pairing $S^T D_5=D_5 R$ with $R_{01}=w_1$, $R_{12}=w_2$ positive and other entries zero. The $w_1,w_2$ here are shift coefficients, distinct from the probabilities $w_j$ indexed by quark flavour. The solution and its determinant constraint are

$$
 D_5=\begin{pmatrix}
 0&0&a'\\0&a'/w_2&c'\\ a'/(w_1w_2)&c'/w_2&d'
 \end{pmatrix},
 \qquad \sqrt{H_{00}}=|a'|=(d s b\,w_1 w_2^2)^{1/3}.             \tag{F5}
$$

This gives 0.011585 or 0.010712 for the two orientations, exceeding (F4). Dividing both raising coefficients by $\sqrt2$ to compare with the raw spin-one generator still fails. Even two unit shifts require about 0.00443. This excludes these normalizations independently of rephasing or any right-handed frame. The anomaly and rank selection did not require a balanced pairing.

If the spin coefficients carry a common factor $\xi$ the bound becomes $\xi<0.166$ for either orientation as a necessary condition. Additional exact CKM tests follow by eliminating $a',c',d'$ from the Gram matrix,

$$
 \frac{(H^{-1})_{22}}{H_{00}}=\frac{(w_1/w_2)^{2/3}}{(d s b)^{4/3}},\qquad
 \frac{(H^{-1})_{12}}{(H^{-1})_{22}}=-\frac{H_{01}}{H_{00}} .
$$

Indeed $H_{11}-|H_{01}|^2/H_{00}=H_{00}/w_2^2$ and $H_{12}-H_{10}H_{02}/H_{00}=H_{01}/w_2^2$. These constraints are in the frame with the shift entries real. A free scale or a different projection needs separate treatment. There is no exclusion here of all possible intertwiners.

## The charged link and a one-direction deformation

With just $T D_5 N^-\bar H$ and common canonical $SU(5)$ metrics the down and charged Yukawas are transposes. Even permitting a common lepton-to-down factor, the endpoint ratio must be $d/b$. In the supplied convention $q=y_l/y_h=2.1128/7889$ whereas $d/b=5.2/6000$. Their quotient $a_0=q b/d=0.309018$ rules out that identification using only the two allowed endpoints. The projection of the six columns into three light antifives is common to both matrices and cannot repair this mismatch by itself.

Here is a restricted physical extension in which the invariant ten line has a quantitative role. Match **after** unified symmetry breaking. Allow a common lepton coefficient $\kappa$ relative to the down tensor and exactly one vectorlike charged-singlet pair $X,P$ of hypercharges $+1,-1$. Take

$$
 W\supset \kappa H_d (E^c)^T D_5 L + P(MX+m E^c_0).
$$

$E^c_0$ is the charged singlet along the common null line $\ker S$ of the ten ratios. We assume canonical kinetic terms and no $X L H_d$ coupling. Selection of this line can be imposed by a grade coupling to just the lowest meson with the other grades absent. It is an additional alignment hypothesis. $SU(5)$ must already be broken for this singlet-only mixing, or one needs a split completion with the same matching. The common coefficient can parametrize a universal Clebsch correction to the charged vertex. Neither this coefficient nor the mixing is fixed by the anomaly count. Independent grade corrections or couplings of the lifted columns undo the result below.

The two physical combinations are $\kappa>0$ and $\rho=|M|/\sqrt{|M|^2+|m|^2}$ after rephasing. The heavy mass sets an additional scale which cancels from the normalized tests. Put $z=\rho^2$, $\delta=1-z$, $D_q=\mathrm{diag}(d,s,b)$ and let $v$ be the null-line projection defined above, up to complex conjugation. In a lepton-doublet frame related by the unknown right down rotation, the squared light Yukawa operator is

$$
 \kappa^2 B(z),\qquad B(z)=D_q(I-\delta vv^\dagger)D_q .
$$

Write the ordered eigenvalues of $B$ as $\ell_1,\ell_2,\ell_3$. The unknown right down frame has disappeared. For each allowed $v$, the exact fit is

$$
 \ell_1/\ell_3=q^2,\quad \kappa=y_h/\sqrt{\ell_3},\quad
 y_m=y_h\sqrt{\ell_2/\ell_3},\quad
 \ell_1\ell_2\ell_3=z d^2 s^2 b^2 .                         \tag{F6}
$$

The rational secular equation is $1-\delta\sum_j w_j d_j^2/(d_j^2-\ell)=0$ after multiplication by the three denominators. Use the resulting polynomial at a zero weight. This construction keeps both phase choices of the up matrix and all relative phases in $P$. It fixes an interval, without selecting a point within it.

**Branches.** At $z=0$ the lightest eigenvalue vanishes. At $z=1$ the ratio is $d^2/b^2>q^2$. The operator inequality $zD_q^2\le B(z)\le D_q^2$ implies $0<z\le a_0^2$ at every fit. On this interval $\ell_1/d^2\le1-\delta w_d<0.18$, while $\ell_3/b^2\ge1-\delta w_b>0.99992$. The eigenvalues are simple by the large gaps or by the bounds below. With a normalized eigenvector $f_i$, differentiating gives
$$
 \delta\, d\log\ell_i/dz=f_i^\dagger D_q^2 f_i/\ell_i-1.
$$
The derivative for the first level exceeds that for the third throughout this interval, using the lower bound $d^2$ on the first numerator and upper bound $b^2$ on the last. Thus each $v$ has exactly one solution. Sign choices of $m,M$ give no further branches.

**A closed enclosure.** Write $m_s\le w_s\le M_s$, $w_b\le W_b$. Interlacing with the $(s,b)$ and $(d,s)$ principal submatrices gives

$$
 L\le\ell_2/s^2\le R,\qquad
 L=1-M_s-\frac{M_s W_b}{1-W_b-s^2/b^2},\qquad
 R=1-(1-a_0^2)m_s+\frac{M_s d^2/s^2}{1-M_s-d^2/s^2}.
$$

In a two-by-two Hermitian block with separated diagonal entries the eigenvalue displacement from either diagonal entry is bounded by the squared off-diagonal magnitude divided by that diagonal gap. This proves the stated inequalities without exchanging small-mass limits. With $m_s=0.161^2$, $M_s=0.289^2$, $W_b=0.0084^2$ this gives $L=0.916473$, $R=0.976787$. Therefore

$$
 \frac{y_h s}{b}\sqrt L\le y_m\le \frac{y_h s}{b}\sqrt\frac{R}{1-W_b},
 \qquad \boxed{0.003891<y_m<0.004018}.
$$

The calibrated ranges are $1.3148<\kappa<1.3149$ and $0.2958<\rho<0.3055$, the latter by (F6). The spread is an outer bound over unknown phases and the entire up-vertex interval. It is not a statistical error.

**Independent heavy residue.** Let $g_i$ be the coupling of the heavy charged partner to the light lepton doublet of mass label $i$ and $H_d$. Removing the heavy state subtracted one positive rank-one term, so in the charged mass basis $\mathrm{diag}(y_i^2)+g g^\dagger$ has spectrum $\kappa^2(d^2,s^2,b^2)$. Evaluating its characteristic polynomial at $y_l^2$ gives

$$
 \frac{|g_l|^2}{y_l^2}
 =\left(\frac{d^2}{\ell_1}-1\right)
 \frac{s^2-\ell_1}{\ell_2-\ell_1}
 \frac{b^2-\ell_1}{\ell_3-\ell_1}.
$$

Each of the last two factors is at least one. An upper bound follows from $\ell_1=q^2\ell_3$, $\ell_3\ge b^2(1-W_b)$ and $\ell_2\ge Ls^2$. In full,

$$
 \frac{1}{a_0^2}-1\le \frac{|g_l|^2}{y_l^2}\le
 \frac{1/[a_0^2(1-W_b)]-1}{(L-q^2 b^2/s^2)(1-W_b-q^2)}.
$$

This places the ratio between **9.47 and 10.34** at central calibration. It measures a different physical channel, for example a heavy charged-lepton partial width divided by its mass with known phase space, normalized to the lightest charged Yukawa. The mass scale and the unknown right down rotation do not enter. This uses a single heavy pole with no competing Higgs Yukawa of $X$. Generic charged masses do not imply this residue.

### Input sensitivity and limits

For a deterministic check vary each of the twelve allowed coordinates simultaneously by at most its supplied marginal error, with arbitrary correlations. In this box $u<A<y_c<t$, $A<0.001273$, and the two real endpoints in (F2) persist. From (F3),

$$
 P_{0c}\le \frac{A^2(2A^2+x_+)}{(y_c^2-u^2)(t^2-y_c^2)},\qquad
 x_+<(A+y_c)t,\qquad |U_{0t}|\le A/t.
$$

Using the extreme input values gives $|U_{0c}|<0.071$, $|U_{0t}|<0.00259$, $|U_{0u}|>0.997$. With the supplied angles the triangle bounds widen to $0.153<|v_s|<0.297$ and $|v_b|<0.0089$. The down row remains below $0.00192$ while the smaller of the two normalized predictions in (F5) remains above $0.0105$. The endpoint quotient obeys $0.2990<a_0<0.3194$. Using the extrema in the two submatrix bounds and in the residue gives the conservative box

$$
 \boxed{0.003758<y_m<0.004154,\qquad 8.80<|g_l|^2/y_l^2<11.18}.
$$

The box is a sensitivity statement without an independence assumption or a probability assigned to the simultaneous variations. These results are in the common MSSM convention of the input sheet. They are conditional matching predictions. A mechanism preserving the grade alignment against new unified vertices, the finite Kähler matching, and the electroweak and supersymmetry-breaking inputs needed for a pole mass remain open. No running invariant for this charged deformation has been assumed.

### Comparison after fixing the hypotheses

The [reference running Yukawa](https://arxiv.org/pdf/2510.01312v2#page=16) is about $0.01336$ in the same normalization. The single charged-singlet deformation on the ten null line misses this value over its entire stated input box. A model-independent explanation within the one-direction contraction ansatz comes from interlacing. For any direction with bottom weight $w_b$, the middle squared eigenvalue is at most $s^2$, and the largest is at least $b^2(1-w_b)$. Thus fitting a candidate $y_m$ requires
$$
 w_b\ge 1-\left(\frac{y_h s}{y_m b}\right)^2 .
$$
The central inputs and the measured middle running value require $w_b>0.90$, far from the null-line bound. This restriction tests the alignment and the common down and lepton contraction. The anomaly calculation does not impose that contraction.

## Which conclusions survive a change of sector?

* The mixed anomaly selects $C=5$ under the electric matter and mass hypotheses. With complete multiplets the visible anomaly counts the remaining families even if the original rank varies.
* The cubic pencil is specific to the minimal symplectic branch and the stated superpotential. It is tested by resolving additional Higgs directions. The threshold relation needs the extra alignment in the triplet sector.
* The current bound tests the optional irreducible flavour gauging. It has no analogue for an arbitrary collection of three unrelated light currents. In particular a change of the kinetic and current operators after breaking can invalidate the uncorrected number.

The models do not yet select a physical electroweak scale, a protected doublet splitting or the observed mass ratios. The anomaly and vertex tests are independent checks of this particular way of obtaining the light spectrum.
