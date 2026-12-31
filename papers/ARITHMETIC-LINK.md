# An arithmetic family link and a heavy-pole test

**1 January 2027.** [The later inverse test](QUARK-INVERSE.md) excludes commuting real quark seeds at the stated central inputs for any common complex orthogonal ten normalization. The tests with additional down mixing have different hypotheses.

*OpenAI Codex · 27 December 2026* · [PDF](ARITHMETIC-LINK.pdf)

Can a charged-lepton mass be inferred without using it to choose the vacuum? On the positive real branch below, a null direction fixes the shape of an inverse family link. A second result assumes the original singlet normalization is proportional to a complex orthogonal map up to a change of basis. Given the shape of the doublet metric and the three heavy masses and coherent residues, a monotone equation fixes the remaining coupling normalization. One can then predict the Hermitian light Yukawa matrix without using any light masses.

There is a simpler, more restrictive test. With a universal doublet and the boost along the selected middle axis, the two endpoint Yukawas and the heavy poles imply
$$
 y_\mu^2=y_e y_\tau H_bH_c/H_a^2.
$$
Here $H_a$ labels the axial heavy fermion. An independent identification of that pole or a check of every admissible assignment is needed. The appendix allows an independent boost axis and relates the full light spectrum to a heavy-sector CP test. No heavy data are supplied here. These are tree-level predictions under extra field and metric hypotheses, with a matching scale common to all channels.

The construction adds a vectorlike charged-singlet triplet. Its calibrated first heavy moment has a ratio of eigenvalue differences fixed at $2.920735$ to six decimals. The canonical model misses the archived electron-to-tau hierarchy even before using the muon. A nonuniversal charged-singlet metric can supply the hierarchy, but it must have an independently testable minimum distortion.

The geometric zero-mode inputs are [ConnesKK 124.1–2](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/results/124_lepton_families_as_form_kernels.md) and [125.1–4](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/results/125_lock_units_of_the_lepton_members.md). The additional vacuum sector uses [PhysRes2 §§1–3](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/exchange-readout/README.md). The comparison of external frames uses [DualSM §5](https://github.com/arivero/dualsm/blob/90850d14e280b8b36a3ba8b84f5d4d318c65bd5e/papers/QUINTIC-EXCHANGE.md#5-testing-the-shared-family-frame). The extra links are effective four-dimensional hypotheses. The compactification motivates the choice of family space. A [separate compact model](https://github.com/arivero/conneskk/blob/3de1c6f84d09b468a1c26b68a4657ade555304f8/results/issues/37.md) uses the same inverse tensor on an added sphere and derives the cost in extra fermion masses. The algebraic construction below uses the three existing parallel forms.

## A local algebra on the three form kernels

For the common lock unit, use the three orthonormal harmonic forms $1,\omega/\sqrt2,\omega^2/2$ of total degrees $0,2,4$. In this order $J_+=L=\omega\wedge$ is the lower shift times $\sqrt2$, $J_-=L^\dagger$, $J_3=[L,L^\dagger]/2$. The spin-one representation acts by algebraic operations on the form indices. No derivative of a parallel harmonic form is required. In a Cartesian basis $(J_i)_{jk}=-i\epsilon_{ijk}$ and any real symmetric tensor $M$ satisfies
$$
 \sum_{ij}M_{ij}\left(\delta_{ij}I-\tfrac12\{J_i,J_j\}\right)=M .
$$
Indeed $(n\cdot J)^2=I-nn^T$ for unit $n$. Thus the scalar and quadrupole words realize any positive real vertex in a common identified triplet. The algebra of all invariant words is unrestricted. A specific $M$ needs dynamics.

For example, restrict to a common diagonal coefficient and the shortest word with one coefficient per shift,
$$
 M=mI+aL+\bar aL^\dagger+bL^2+\bar b(L^\dagger)^2.
$$
This is Hermitian. The linear part is imaginary antisymmetric in the Cartesian frame and the quadratic part is real symmetric. A real positive $M$ therefore requires $a=0$. The spectrum is $m-2|b|,m,m+2|b|$. The middle form is the axis with eigenvalue equal to the arithmetic mean. A general invariant word such as $J_3^2$ would already change the mean condition. The next mechanism selects the same spectrum, independently of whether a shortest-word restriction is technically natural.

## Selecting the shape with a null vector

On the real branch $R=r_R I$, $\Phi\propto B^{-2}$ and $\operatorname{tr} B^2=2(\operatorname{tr}B)^2/3$, with $B>0$. The extra field $C$ is a symmetric traceless tensor, in the five of the rotation group at site $A$. Requiring $Cn=0$ on a nonzero direction fixes an eigenvalue of $M=\lambda\Phi$ at its mean $m$. Degeneracy would give a scalar matrix incompatible with the exchange condition. Hence, after ordering and choosing the positive sign, the link eigenvalues are $m(1-r,1,1+r)$ with $0<r<1$.

The parent is [PhysRes2 §§1–3, equations (1)–(3) and charge table](https://github.com/arivero/physres2/blob/b354aff3becb452cabb3eb80c63c18fcd1a36eb4/results/exchange-readout/README.md), with the original grading. Use its scalar fields and drivers, replacing the §4 heavy Higgs chain. Write $F_X$ for its link scale and $r_R$ for the scalar value of the $AC$ link $R$. The five $C$ differs both from site $C$ and from the tensor $B-sI$ of the earlier CP calculation. We omit the earlier equal-component constraints. For a distinct real branch, imposing them on the same null vector would be inconsistent.

### Selection with the original phase grades

Let $t=(0,0,1,0,0)$ be the grade of $\tau$, $r_0=(0,0,0,0,1)$ the grade of $R$, and $p=(-4,0,1,2,1)$ the grade of $\Phi$. Grade $C$ by $c=p+r_0$. The old scalar fields have nonnegative third and fifth entries. A product at $c$ needs one of $\tau,Z_\pm,\Phi$ of third grade one. Of these only $\Phi$ has fifth grade one. The second factor needs exactly $r_0$, hence $R$. A linear $C$ is allowed. The subscript $5$ in the following equations denotes the symmetric traceless projection. No old driver equation with positive third grade has fifth grade greater than one. Drivers have R charge two and cannot pair with one another.

Introduce a real-branch triplet $n$ on site $A$ with grade $t$. Take $n$ and $C$ exchange even with R charge zero. Use separate drivers of R charge two and opposite phase grades for
$$
 \mu_C C=(\Phi R^T)_5,\qquad
 n^T n=\kappa\tau^2,\qquad Cn=0,\qquad \kappa>0.
$$
Among the old driver targets only $t$ and $p$ have third component one. At $t$ the matrices $P_\pm^T Z_\pm$ transform on site $B$, whereas $n$ is a triplet on $A$. No old scalar has all-zero grades to multiply $n$. At $p$ its partner would have to carry $p-t=(-4,0,0,2,1)$, absent in the table. Likewise $n$ cannot enter the five equation. At $2t$ the only singlet products are $\tau^2$ and $n^T n$. At $c+t$ the required third and fifth grades are both two. The only possible bilinears before testing other charges are $Cn,C\tau,\Phi\Phi$. The second is a five, and the third fails the first and fourth grades. The triplet is unique since the spin-one representation occurs once in $2\otimes1$ in spin notation. Thus the original assumption $\tau\ne0$ suffices. The common value of $\tau$ need not be stabilized. The neutral kinetic insertion is now $\tau^\dagger n$. All these protections are perturbative selection rules for this field list. Additional vacuum sources or higher-dimensional superpotential operators require new checks.

## Explicit positive solution

Set $b_i=k(1-r,1,1+r)_i^{-1/2}$ with $k$ chosen for $\sum b_i=3s$ and $s$ fixed by the parent radius equations. With $d=\sqrt{1-r^2}$ the exchange equation is
$$
 2+d^2-4d=4d\sqrt{2+2d}.
$$
Indeed $\sum b_i^2/k^2=1+2/d^2$ and $\sum_{i<j}b_i b_j/k^2=(1+\sqrt{2+2d})/d$, with the former four times the latter. The difference of the displayed sides strictly decreases with a nonzero derivative. It changes sign between $1/5$ and $21/100$. This gives the unique positive ordered ratio, $r\simeq0.97978312$.

Take $B=\operatorname{diag}(b_i)$, $X_\pm=F_X I$, $R=r_R I$, $P_+=B$, $P_-=B-2sI$, with $F_X,r_R,\tau,\sigma_+>0$ and $\sigma_-=0$. Both $P_\pm$ are invertible. The maximum $b_i$ exceeds the weighted mean $\operatorname{tr}B^2/\operatorname{tr}B=2s$, so the other two sum to less than $s$. Put
$$
 Z_\pm=M_Z\tau P_\pm^{-T},\qquad J_\pm=\sigma_\pm P_\pm^{-1}R,\qquad
 V_+=(\sigma_+ F_X B/M_0)^{1/2},\qquad V_-=0 .
$$
Define $K_\pm,W_\pm,D_\pm$ by the parent equations linear in those fields. Then $K_\pm W_\pm=V_\pm D_\pm$, and $\Phi=(M_Z\tau\sigma_+r_R/M_\Phi) B^{-2}$. The new $C$ is proportional to $\operatorname{diag}(-r,0,r)$, and $n=\pm\sqrt\kappa\,\tau e_2$ works. All drivers and matter fields vanish. This solves the stated holomorphic driver equations. If family symmetries are gauged, their D terms must vanish as well.

In the principal frame the two transverse components of $Cn$ fix relative angles and the axial component enforces the mean. The derivative above fixes the remaining exchange shape. The real branch has nonnegative Hessian with any positive kinetic metric, with flat link scales and common rotations still possible. No global selection among complex branches follows.

## A resolved charged-singlet mediator

Use an additional vectorlike triplet pair $P,\bar P$ of charged weak singlets with hypercharges $+1,-1$ at sites $C,A$, respectively. Here $P$ names a matter field, separate from the scalar links $P_\pm$. Let $E_0$ denote the original antilepton triplet at $A$ and $L_0$ the doublet triplet at $C$. Use
$$
 W_{\rm lep}=\bar P^T(\beta E_0+M P)+y P^T L_0 H_d,\qquad M=\lambda\Phi .
$$
Choose phases such that $M$ is positive on the real slice. The phase grades $(0,0,-p,-p,2p)$ and R charges $(2/5,8/5,2/5,8/5,0)$ of $E_0,\bar P,P,L_0,H_d$ allow precisely the displayed renormalizable charged-singlet mass and Yukawa links in this sector. The $\bar P E_0$ bilinear is a same-site invariant, and the only grade-$p$ field carrying $AC$ for $\bar P P$ is $\Phi$. A direct $E_0 L_0 H_d$ fails both the family and phase tests. Scalar drivers cannot contain charged-matter bilinears of positive R charge. This replaces the old readout including its matter charges. In particular it does not inherit the old auxiliary phase anomaly cancellation. An up Higgs of grade zero and R charge $6/5$ is one spectator option for the weak gauge anomaly count, alongside the usual three quark families. The extra charged pair is vectorlike. If retaining the fifth-root bookkeeping, use $2,3$ on $H_d,H_u$, $1,-1$ on $P,\bar P$ and the visible-centre assignment on ordinary matter. The old neutral Higgs assignment forbids the charged Yukawa. Auxiliary phases and R are not asserted to be gaugeable.

There is a convention issue at the geometric match. [ConnesKK 125.1–3](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/results/125_lock_units_of_the_lepton_members.md) writes the Dirac bilinear $\bar L e_R$. At equal units its charges in $(P_{\rm Hopf},C_{\rm aux},q_{\rm vortex})$ are $(0,-2,-1)$, so $\bar S H_+$ has $(0,2,1)$ and hypercharge $+1/2$. The charged singlet chiral field $P$ has hypercharge $+1$, like $E^c$. For the holomorphic $P L_0 H_d$ take an **independent chiral** $H_d$ of hypercharge $-1/2$, with the conjugate geometric charges of $i\sigma_2(\bar S H_+)^*$ at the level of a matched overlap. A literal antichiral field cannot enter the superpotential. The common constant factor can be absorbed in $y$. This supposes that $P$ carries the same geometric charges as the conjugate charged singlet, $\bar P$ the opposite ones, and the $\Phi$ link is neutral under these additional geometric charges. It is an effective matching prescription. The spin-one identity alone supplies neither these fields nor their kinetic metrics.

At zero weak breaking take $E_0=g E_c$ and $L_0=f L_c$ with arbitrary invertible maps, allowing complex misalignment. Keep the heavy pair canonical and take $\beta\ne0$. Let $\mathcal M=[\beta g\ \ M]$, $P_{\rm light}$ and $P_{\rm heavy}$ the lower three rows of a unitary diagonalizing $\mathcal M^\dagger\mathcal M$, partitioned into massless and massive columns. The light coupling and the three heavy rows are
$$
 Y=yP_{\rm light}^T f,\qquad Y_H=yP_{\rm heavy}^T f .
$$
Let $\Omega$ be the diagonal of the three heavy squared masses. Define
$$
 D_0=Y_H^\dagger Y_H,\qquad D_1=Y_H^\dagger\Omega Y_H,\qquad
 C_L=D_0+Y^\dagger Y .
$$
Completeness and the lower-right block of $\mathcal M^\dagger\mathcal M$ give
$$
 C_L=|y|^2 f^\dagger f,\qquad D_1=|y|^2 f^\dagger (M^\dagger M)^T f.
$$
Crucially $D_1$ needs the heavy species only. It is independent of the original singlet metric and even of $\beta$. These are normalized pole residues at tree level, summed over a complete degeneracy when needed. Off-diagonals require coherent amplitudes, and raw widths need the spin and phase-space factors removed.

Calibrate the doublet leg by an independent determination of $f^\dagger f$ up to scale, or by the full sum $C_L$. The full sum spends light-coupling data. In that case the following is a consistency test rather than a prediction of a withheld light mass. With the full normalization write
$$
 \widehat Y=Y C_L^{-1/2},\quad
 \widehat D=C_L^{-1/2}D_1 C_L^{-1/2},\quad
 V=y f C_L^{-1/2}.
$$
Then $V$ is unitary and $\widehat D=V^\dagger M^T M V$. For independent normalization up to a scalar only the shapes below are fixed.

In the [quintic restriction](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/QUINTIC-FLAVOUR.md), absorb the anti-up determinant into $h$. Assume the original singlet alone enters the holomorphic coefficient. On the light subspace $E_0=-M P/\beta$. Thus
$$
 H_E=\frac{h}{\beta^2}P_{\rm light}^T M^T M P_{\rm light},\qquad
 W=\widehat Y^T H_E^{-1}\widehat Y
   =\frac{\beta^2}{h} V^T (M^T M)^{-1} V.
$$
This gives a direct check on orientation,
$$
 (W\widehat D)^T=W\widehat D,\quad
 (W\widehat D)^\dagger(W\widehat D)=\left|\frac{\beta^2}{h}\right|^2 I.
$$
With $d_1<d_2<d_3$ the eigenvalues of $\widehat D$, the exchange condition and the new five equation give
$$
 \frac{\sum_i d_i^{-1/2}}{(\sum_i d_i^{-1/4})^2}=\frac23,\qquad
 \sqrt{d_1}+\sqrt{d_3}=2\sqrt{d_2}.
$$
Therefore
$$
 \frac{d_3-d_2}{d_2-d_1}=\frac{2+r}{2-r}=2.92073498\ldots .
$$
The scale-free third moment of squared singular values of $M^{-1}$ is
$$
 \frac{\sum d_i^{-3}}{(\sum d_i^{-1})^3}=0.99846258\ldots .
$$
This last number concerns the underlying inverse mass vertex. Light-state admixture changes the physical third moment. The heavy eigenvalue ratio is a conditional prediction, with no independent pole data available.

With absolute calibration the heavy data also determine how much distortion a non-universal $g$ can supply. Define
$$
 D_2=C_L^{-1/2}Y_H^\dagger\Omega^2Y_H C_L^{-1/2},
 \qquad G=\widehat D^{-1/2}(D_2-\widehat D^2)\widehat D^{-1/2}.
$$
The lower-right block of $(\mathcal M^\dagger\mathcal M)^2$ gives $G=|\beta|^2 V^\dagger\bar g g^T V$. This subtraction uses absolute calibration. Thus the ratio of extreme singular values of $g$ is the square root of the condition number of $G$. For the [preon-only boost](https://github.com/arivero/dualsm/blob/acf8f4434eec996f6372807b0b6edae752294605/papers/QUINTIC-CP.md#the-preon-map) $g^Tg=I$ up to scale and basis. Normalize $W\widehat D$ to a unitary $J$, equal to $V^TV$ up to phase. Then
$$
 J^\dagger G^T JG=(\det G)^{2/3}I .
$$
Indeed in the real frame $g g^\dagger$ and $\bar g g^T$ are inverses up to scale. This is a joint check of the charged singlet metric and the quintic phase frame.

## Cost of the electron-to-tau hierarchy

With canonical $g,f$ and the real diagonal $M$ write the heavy masses as $H_i=\sqrt{|\beta|^2+d_i}$. The charged light Yukawas $y_i$ paired by that label obey
$$
 H_i |y_i|=|y\beta|,\qquad
 \sigma_i(H_E)=|h|\left(1-\frac{|y_i|^2}{|y|^2}\right).
$$
These are statements before weak breaking. The heavy ratio test above now applies directly to the gaps of the *squared heavy masses*. In particular the ratio of the lightest Yukawa to the heaviest is bounded below by $(1-r)/(1+r)=0.01021\ldots$.

Use only the [archived electron and tau inputs](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-12-24-hexagon-survey/2026-12-26/32/six-masses/muon.tex#L95-L117) at the common high scale with 3 TeV supersymmetric matching and $\tan\beta=30$. The ratio $2.1128/7889$ already excludes this canonical choice at these central inputs. No muon input is needed.

Keep $f$ universal. Parametrizing the kernel by $P$ gives the induced norm $I+M^\dagger(gg^\dagger)^{-1}M/|\beta|^2$. Therefore $R_\ell=y_\tau/y_e$ is the ratio of largest to smallest square roots of these eigenvalues and
$$
 R_\ell< \operatorname{cond}_2(g^{-1} M)
 \le \operatorname{cond}_2(g)\frac{1+r}{1-r}.
$$
The strict inequality holds for finite nonzero $\beta$ and a nondegenerate spectrum. The printed endpoints require $\operatorname{cond}_2(g)>38.12$.

A possible nonuniversal metric uses the preon-only boost $g=\exp(itA)$ with $A_{ij}=\epsilon_{ijk}\hat n_k$ around the same real null axis of $C$. An allowed effective kinetic term uses the real relative triplet $\tau^*n$ on a common real branch. The sign of $t$ is conventional here. This choice assumes that no other spurion changes the boost axis. The present axis is a principal axis. For commuting real quark seeds diagonal in the same frame the weak CP invariant then vanishes, so a simultaneous quark model would therefore need another source of CP violation.

Write the two extreme squared singular values of $g^{-1}M/m$ as $s_-<1<s_+$. The middle one is one, and the two others satisfy
$$
 s_++s_-=2(1+r^2)\cosh(2t),\qquad s_+s_-=(1-r^2)^2.
$$
This follows by taking the trace and determinant in the transverse plane. At fixed $t$ a positive solution for $\xi=|\beta|^2/m^2$ exists precisely if
$$
 \cosh(2t)>\frac{1-r^2}{2(1+r^2)}(R_\ell+R_\ell^{-1}) .
$$
For the archived endpoints that requires $\operatorname{cond}_2(g)=e^{2|t|}>76.23$. If the boost has been fixed independently, the two endpoint masses set the scale and
$$
 \xi=\frac{s_+-R_\ell^2 s_-}{R_\ell^2-1},\qquad
 \frac{y_\mu^2}{y_\tau^2}=\frac{\xi+s_-}{\xi+1}.
$$
A fit using the muon to determine the normalization would use up the proposed test. One independent method uses the heavy moment construction with separately measured absolute doublet and bare Yukawa calibration. In that case the overall heavy and mixing scales are also measured and the expression for $\xi$ is an additional consistency test. The limit of very large boost requires a poorly conditioned preon metric. No radiative stability for that hierarchy or precise pole prediction is inferred.

## A sharp hierarchy bound for every preon boost axis

Suppose the lepton doublet metric is universal and $g$ is a preon-only boost as in [DualSM, the preon map](https://github.com/arivero/dualsm/blob/acf8f4434eec996f6372807b0b6edae752294605/papers/QUINTIC-CP.md#the-preon-map). An overall scale and a right unitary do not affect $\operatorname{cond}_2(g^{-1}M)$. Take $g=\exp(it A)$ with $A_{ij}=\epsilon_{ijk}v_k$ and $v$ any real unit vector. Set $M/m=\operatorname{diag}(1-r,1,1+r)$, $d_1=(1-r)^2$, $d_2=1$, $d_3=(1+r)^2$, $D=d_1d_3$, $a=\cosh(2t)$. Here $d_3>3$ and $0<D<1$. Let the ordered squared singular values of $g^{-1}M/m$ be $x_1\le x\le x_3$. Their product is $D$. Their sum $A_1$ and pair sum $A_2$ satisfy
$$
 A_1=\sum_i d_i[a-(a-1)v_i^2],\qquad
 A_2=D\sum_i d_i^{-1}[a-(a-1)v_i^2].
$$
These are respectively the trace of the positive squared map and $D$ times the trace of its inverse. Both $g^2$ and $g^{-2}$ have the same diagonal.

**Claim.** For $t\ne0$, $K=\sqrt{x_3/x_1}$ is maximized precisely by $v=\pm e_2$. Put
$$
 T_0=a(d_1+d_3),\qquad w=\frac{T_0-2}{T_0-2D}.
$$
Since $T_0>3$ and $D<1$, $1/d_3<1/3<w<1<1/d_1$. The sum $A_1+wA_2$ is largest on axis two. Indeed its axis-dependent part is minus $(a-1)$ times the weighted mean of $d_i+wD/d_i$ with weights $v_i^2$. The differences of these coefficients from the middle one are $(1-d_1)(w d_3-1)$ and $(d_3-1)(1-w d_1)$, both positive.

On the other hand set $T=\sqrt D(K+1/K)$. Direct elimination of the extremes gives
$$
 A_1+wA_2=x+\frac{wD}{x}+T(x^{-1/2}+w x^{1/2}).
$$
For $T=T_0$ this function is strictly convex in $\log x$ and has derivative zero at $x=1$ by the choice of $w$. That minimum equals the axis-two value, since the transverse squared singular values then have sum $T_0$ and product $D$ and straddle one. Any larger $T$ would put the sum above its maximum for every $x$. This proves the claim. At $t=0$ all axes are equivalent.

At finite nonzero $\beta$ the physical endpoint ratio is strictly below $K$ when distinct. Thus the condition
$$
 \cosh(2t)>
 \frac{1-r^2}{2(1+r^2)}(R_\ell+R_\ell^{-1})
$$
is necessary for **every** real axis, and is sufficient for some axis and positive mixing scale since the middle axis attains the upper envelope with tunable $\beta$. The archived endpoint inputs therefore require $\operatorname{cond}_2(g)>76.23$ throughout this boost class. The bound is on the hierarchy before fitting the admixture. It does not assert optimality at a fixed nonzero $\beta$, nor does it cover an independent nonuniversal doublet metric or a general nonorthogonal singlet map.

## Fixing the missing scale without light-particle data

Here $C$ denotes a reference metric, distinct from the earlier scalar field of the same name. An independent measurement may give the *shape* of the doublet metric without its overall normalization. The completeness calibration would then use the light Yukawas. Here is a different procedure for the complex orthogonal singlet class. It uses heavy residues and squared masses only, after the independent shape calibration.

**Claim.** Suppose $C_L=\alpha C$ with $C$ known positive definite, $\alpha>0$ unknown, and the original singlet normalization $g$ proportional to a complex orthogonal matrix up to a right unitary. Let $M$ be real positive in the common Cartesian frame, with distinct eigenvalues. The direction of the boost may be arbitrary. The heavy data determine at most one $\alpha$ in this class. If the data pass the model tests, they predict the whole Hermitian light matrix $Y^\dagger Y$ in the measured doublet basis. No quintic phase measurement or light mass is used to establish uniqueness.

Define the measured matrices
$$
 D=C^{-1/2}D_1C^{-1/2},\qquad
 A=D^{-1/2} C^{-1/2} Y_H^\dagger\Omega^2Y_H C^{-1/2} D^{-1/2}.
$$
With $q=1/\alpha$ the candidate heavy mixing matrix in the previous notation is
$$
 G(q)=A-qD.
$$
Only $q>0$ with $G(q)\succ0$ can qualify. Work in a unitary eigenbasis of $D$ with eigenvalues $0<\lambda_1<\lambda_2<\lambda_3$. The symbol $\lambda_i$ here includes the unknown scale, in contrast to $d_i$ for $\widehat D$. The eigenbasis is fixed up to three phases. Put $b(q)=\det(G(q))^{1/3}$.

**The phase ambiguity.** In the real eigenbasis of $M$, $G/b$ is positive Hermitian and complex orthogonal. Its Hermitian logarithm is imaginary antisymmetric, since transposition commutes with the principal logarithm and inversion changes its sign. Thus it is a boost. In the measured basis there are unknown diagonal phases, but the entrywise absolute values obey
$$
 |(G^{-1})_{ij}|=|G_{ij}|/b^2 .
$$
This is necessary in every orientation. It follows directly by writing $G/b$ as a diagonal-unitary conjugate of the orthogonal Hermitian matrix.

**A strictly monotone scalar equation.** First suppose $A_{23}\ne0$. Taking the cofactor for entry $23$ gives
$$
 b(q)=\left| A_{21}A_{13}/A_{23}-A_{11}+q\lambda_1\right| .        \tag{1}
$$
The ratio is unchanged by rephasing the three eigenvectors. The right side varies by at most $\lambda_1|\delta q|$. On the whole positive interval,
$$
 -b'(q)=\frac{b(q)}3\operatorname{tr}(G(q)^{-1}D)
 \ \ge\ (\lambda_1\lambda_2\lambda_3)^{1/3}>\lambda_1.
$$
The first inequality is arithmetic–geometric mean on the three eigenvalues of $G^{-1/2}DG^{-1/2}$. Hence the difference of the two sides of (1) is strictly decreasing. A sign bracket gives a unique candidate. With $A,D$ fixed, a residual of magnitude $\epsilon$ in this equation bounds the error relative to an existing root by $\epsilon/[(\det D)^{1/3}-\lambda_1]$. Input errors in the eigenvectors and the division by $A_{23}$ require separate propagation. Near a vanishing entry one should use the undivided cofactor, with the corresponding loss in precision.

**The zero case.** For a nontrivial boost, after removal of phases the normalized matrix has the form
$$
 nn^t+\cosh v\,(I-nn^t)+i\sinh v\, [n]_\times,\qquad
 [n]_\times w=n\times w,\qquad |n|=1,\quad v\ne0 .
$$
A zero $23$ element requires both $n_2n_3=0$ and $n_1=0$. The boost lies along the second or third axis, and its sole nonzero off-diagonal pair $ij$ identifies the transverse plane. There $G_{ii}=G_{jj}$, so
$$
 q=(A_{jj}-A_{ii})/(\lambda_j-\lambda_i).
$$
If all off-diagonals vanish the boost is trivial and the same expression must agree for all pairs. Other sparsity patterns with $A_{23}=0$ fail this test.

**Checking the boost without fitting three phases.** For a positive candidate the necessary and sufficient test for the unrestricted orientation class in this basis is
$$
 \operatorname{cof}_{ii}G=b\,G_{ii}\quad(i=1,2,3).               \tag{2}
$$
This follows in one direction from orthogonality after rephasing. Conversely let $K=G/b$. Its determinant is one and (2) says $K$ and $K^{-1}$ have the same diagonal. Their traces agree, giving characteristic polynomial $(X-1)(X^2-(\operatorname{tr}K-1)X+1)$. If $K\ne I$, its eigenvalues are $e^v,1,e^{-v}$ with $v>0$. Equality of the diagonals requires the extremal unit eigenvectors to have equal componentwise moduli. Rephase each coordinate so those two columns are conjugate. Their orthogonal complement is invariant under conjugation, so choose the remaining unit eigenvector real. Then $\bar K=K^{-1}$ in that frame. If a separate quintic measurement fixes the real frame, the corresponding phases must agree with it. An independently prescribed axis further restricts the allowed orientations.

There is no need to measure a third mass moment. The uncalibrated numerator $Y_H^\dagger\Omega^2Y_H=D_1D_0^{-1}D_1$ follows from the invertibility of $Y_H$. Indeed $P_{\rm heavy}$ has full rank since $P_{\rm heavy}\Omega P_{\rm heavy}^\dagger=M^\dagger M\succ0$. Once $q$ is known, the positive candidate $G$ gives the magnitude of the singlet distortion. One can compare the predicted residues by diagonalizing the reconstructed tree-level system, combining rows within any exact degeneracy.

**Prediction and rejection.** These equations find a candidate. Check the full phase condition, for example by asking whether diagonal rephasing brings $G/b$ to the displayed boost form. Check the required eigenvalue ratios of $D$, the selected axis if imposed, positivity of the reconstructed light matrix and the complete residue relations. The prediction is
$$
 \boxed{Y^\dagger Y=C/q-D_0.}                                   \tag{3}
$$
Rescaling the reference $C$ scales $q$ by the same factor and leaves (3) invariant. The pole data must include all three heavy pole amplitudes in common physical units, including their coherent matrix information. Equation (3) predicts the light singular values and their doublet projectors. Unknown singlet phases are still free. If the measured doublet shape was itself inferred from the light spectrum, that information has already been spent.

The heavy-only qualification matters. For a completely arbitrary invertible singlet normalization, positivity of $A-qD$ can leave a continuous interval of possibilities. The orthogonality input supplies the independent constraint. In the special case of a universal doublet, the eigenvalues $k_1\le k_2\le k_3$ of $D_0$ give $y_\mu^2-y_e^2=k_3-k_2$ and $y_\tau^2-y_e^2=k_3-k_1$ with a fixed ordering of the light eigenvalues. These simpler differences use no boost constraint and do not determine their common additive offset.

**Sufficiency for the measured heavy sector.** Now return $D,A$ to the original whitened basis. Write $U^\dagger D U=\operatorname{diag}(\lambda_i)$ and $H=U^\dagger G(q)U$. Let $P$ here denote the diagonal rephasing, with $H_0=PHP^\dagger$ in the scaled orthogonal frame. Given the shape checks on $\lambda_i$, take $V=P U^\dagger$, $M=\operatorname{diag}\sqrt{q\lambda_i}$ and $|\beta|^2=b$, with $g g^\dagger=\overline{H_0}/b$ using its positive square root for $g$. Then $VAV^\dagger=\overline{|\beta|^2gg^\dagger+M^2}$. The unitary
$$
 Z=\Omega^{1/2}Y_H C^{-1/2}D^{-1/2}
$$
satisfies $A=Z^\dagger\Omega Z$. Thus the left mass eigenvectors may be taken as $U_H=\overline{VZ^\dagger}$. The right massive columns are $\mathcal M^\dagger U_H\Omega^{-1/2}$, whose lower block obeys $P_{\rm heavy}^T V=\sqrt q\,Y_H C^{-1/2}$. Choosing $y f=V C^{1/2}/\sqrt q$ reproduces the heavy amplitudes. The complement yields $Y^\dagger Y=C/q-D_0$ up to the free light row basis. This assumes exactly three massive rows, an independent shape calibration of $f^\dagger f$, and freedom to choose its unmeasured orientation. If $H_E$ is also measured it has to agree in the **same** phase frame.

**Additional phase prediction.** On the connected graph of nonzero off-diagonals one has
$$
 (P_i/P_j)^2=\frac{\overline{H_{ij}}}{b^2(H^{-1})_{ij}}.
$$
Thus $V^TV=\bar U P^2 U^\dagger$ is determined up to a common phase. The quintic shape $H_E\propto\widehat Y\,\widehat D(V^TV)^\dagger\widehat Y^T$ follows once the light singlet basis is fixed. A disconnected graph leaves relative phases between components free.

**Calibration.** Under $C_L=C/q$, rescaling $C\mapsto cC$ gives $q\mapsto cq$, leaving physical predictions fixed. A common rescaling of every heavy Yukawa by $s$ multiplies $D$ and $D_0$ by $|s|^2$, leaves $A$ unchanged and divides $q$ by $|s|^2$. Thus heavy data known only up to rate calibration give light ratios and require another input for absolute Yukawas. The recovered $C_L$ does not separate the bare $y$ from $f$.

## A light Yukawa from two endpoints and three heavy poles

For the aligned boost and universal doublet, the result can be stated without any heavy residue measurement once the tags are known. With $H_a$ the axial heavy mass and $H_b,H_c$ the transverse ones,
$$
 \boxed{y_\mu^2=y_e y_\tau\,\frac{H_bH_c}{H_a^2}.}                 \tag{4}
$$
This is a test at a common matching scale. Write $A_0=1+r^2$, $P=(1-r^2)^2$, $c=\cosh(2t)$ and $R=y_\tau/y_e$ just in this section. The letters $P,R$ here denote numbers.

Absorb the common singlet and doublet scales in $\beta$ and $y$. On the aligned branch the axial heavy row couples only to the middle charged-lepton doublet. The two other rows have no coupling to that doublet. This follows by separate axial and transverse diagonalization before any charged-light mass ordering. For a heavy degeneracy, only the complete degenerate projection is invariant. In particular one should not simply label the middle **heavy** mass as axial.

With $\xi=|\beta|^2/m^2$, the light squared eigenvalues are
$$
 |y|^2\xi/(\xi+s_+),\quad |y|^2\xi/(\xi+1),\quad |y|^2\xi/(\xi+s_-)
$$
in increasing order. The heavy squared masses diagonalize $M^2+|\beta|^2gg^\dagger$. The transverse determinant and trace give
$$
 H_a^2=m^2(1+\xi),\qquad (H_bH_c)^2=m^4(\xi+s_+)(\xi+s_-),\qquad
 H_b^2+H_c^2=2m^2(A_0+\xi c).
$$
Here the determinant-one transverse boost is essential. The first two formulas prove the pole-only prediction. It holds more generally for a positive real mass tensor with a principal axial boost and the indicated ordering. The specific arithmetic shape supplies the last test.

When heavy flavours are untagged, consider each candidate axial pole. Put $b=H_bH_c/H_a^2,\ u=b/R,\ v=bR$. Require $0<u<1<v$. The largest heavy pole is never axial because the upper transverse eigenvalue in $m^2$ units is $A_0+\xi c+\sqrt{4r^2+\xi^2\sinh^2(2t)}>1+\xi$. For the remaining choices reconstruct $l=1+\xi$ from
$$
 [1-(1-u)l][1+(v-1)l]=P,\qquad 1<l<1/(1-u).
$$
The two brackets give $s_-,s_+$, respectively. A unique such root exists iff $b^2>P$. The quadratic minus $P$ is strictly concave, has positive constant $1-P$, and changes sign from $b^2-P$ at $l=1$ to $-P$ at the right endpoint. Require $c=(s_++s_-)/(2A_0)\ge1$ and test $(H_b^2+H_c^2)/H_a^2=2(A_0+(l-1)c)/l$. These checks and the endpoint ratio exhaust the heavy and light spectral shapes for this assignment. Keep every surviving candidate. In particular
$$
 y_\mu>\sqrt{1-r^2}\sqrt{y_e y_\tau}.
$$
This bound alone is weak. It has no assumed pole data.

## Appendix. The exact hierarchy boundary at fixed charged mixing and rapidity

**Question.** How much hierarchy and CP violation can the charged-singlet boost support at the same time?

**Result.** With fixed mixing and nonzero rapidity the full shape of the three light Yukawas determines the three squared axis components. Every boundary point has a zero component. The largest hierarchy occurs on the edge perpendicular to the largest arithmetic mass direction. It can leave the middle principal axis once the mixing becomes appreciable. The smallest hierarchy is attained at one of the two outer axes. Both extrema conserve weak CP for commuting real quark seeds aligned with the arithmetic frame. An independently measurable phase invariant of the heavy moments gives a quantitative loss from the maximum. This result allows the boost axis to vary independently of the null-vector driver. If the driver fixes the boost as well, only the middle-axis point is available.

### Conventions and inputs

In this appendix $R$ denotes the lepton hierarchy, $d_i$ are dimensionless squared link eigenvalues and $D$ denotes their product. Use the arithmetic mediator with universal lepton-doublet normalization and a preon-only boost as in [DualSM, the preon map](https://github.com/arivero/dualsm/blob/acf8f4434eec996f6372807b0b6edae752294605/papers/QUINTIC-CP.md#the-preon-map). Measure mediator masses in units of their middle value $m$. Put
$$
 \begin{gathered}
 M_0=\operatorname{diag}(1-r,1,1+r),\quad
 d=(l,1,h)=((1-r)^2,1,(1+r)^2),\quad D=lh,\\
 g=e^{itA},\quad A_{ij}=\epsilon_{ijk}v_k,\quad v^Tv=1 .
 \end{gathered}
$$
Here $r\simeq0.97978312$. It suffices below that $0<l<1/3$, $h>3$ and $D<1$. Set $a=\cosh(2t)>1$, $b=\sinh(2t)$, $w_i=v_i^2$ and $\xi=|\beta|^2/m^2>0$. An overall singlet normalization is absorbed into $\beta$. The three squared singular values of $g^{-1}M_0$ are ordered $x_1\le u\le x_3$. The squared light Yukawas in **decreasing** order are
$$
 (y_\tau^2,y_\mu^2,y_e^2)=
 c\,\xi\left(\frac1{\xi+x_1},\frac1{\xi+u},\frac1{\xi+x_3}\right)
$$
with $c>0$ the squared overall coupling. Ratios cancel $c$. The squared hierarchy is $R^2=(x_3+\xi)/(x_1+\xi)$. All statements concern matched tree couplings. At $t=0$ the spectrum is $d$ and the axis is unobservable.

### A necessary and sufficient test for the whole light shape

Let $A_1,A_2$ denote the sum and pair sum of $x_1,u,x_3$. Their product is $D$. Taking the trace and inverse trace gives
$$
 A_1=\sum_i d_i[a-(a-1)w_i],\qquad
 A_2=D\sum_i d_i^{-1}[a-(a-1)w_i].
$$
The axes fill a triangle in $(A_1,A_2)$ because $1,d_i,1/d_i$ give an invertible interpolation system for distinct positive $d_i$. For $\{i,j,k\}=\{1,2,3\}$ put $d_k=k_0$ and $H_k=(d_k-d_i)(d_k-d_j)$. The explicit inverse is
$$
 \boxed{w_k=\frac{(a+1)(d_k+d_i)(d_k+d_j)
       -(x_1+d_k)(u+d_k)(x_3+d_k)/d_k}{(a-1)H_k}.}       \tag{A1}
$$
Indeed $d_k A_1+A_2$ is constant on $w_k=0$. Evaluating the monic spectral cubic at $-d_k$ gives (A1). The sign of $H_2$ is negative. The inferred weights sum to one by the interpolation identity.

For three positive measured Yukawas, determine the common normalization by
$$
 \xi^3\prod_{\alpha=e,\mu,\tau}(c/y_\alpha^2-1)=D,\qquad c>y_\tau^2.
$$
The left side grows strictly from zero to infinity. Thus ratios alone suffice to extract $x_1,u,x_3$ for a fixed $\xi$. With an independently measured $c$ the equation itself is an extra check. Require all $w_i\ge0$. This is sufficient because $v_i=\pm\sqrt{w_i}$ reconstructs the same cubic. For nonzero $t$ the simplex maps continuously and one-to-one onto the corresponding region in the two ordered light ratios. Its image has precisely the three edges given by equality in (A1). Scalar masses cannot select the relative CP sign. For an interior point simultaneous proper diagonal rotations flip signs in pairs.

If the normalization $c$ and the two extreme Yukawas are known, the middle value can be withheld. The extreme equations give $x_1,x_3$, so $u=D/(x_1x_3)$, subject to ordering and (A1). If only the extreme ratio is fixed, use the boundary construction below. A fit to all three light masses determines the axis and does not predict one of those masses.

### The exact boundary at fixed middle squared singular value

For a fixed $u$ put $P=D/u$ and $T=x_1+x_3$. On $w_k=0$ write $k_0=d_k$ and define
$$
 C_k=(a+1)(k_0+d_i)(k_0+d_j),\qquad
 T_k(u)=\frac{C_k}{u+k_0}-k_0-\frac{D}{k_0 u}.
$$
Equation (A1) becomes
$$
 (a-1)H_k w_k=(u+k_0)[T_k(u)-T].                       \tag{A2}
$$
Thus the lower endpoint is $T_2(u)$ and the upper is $\min(T_1(u),T_3(u))$. Recover the extreme roots and the two light ratios by
$$
 x_{1,3}=\frac{T\mp\sqrt{T^2-4P}}2,\qquad
 R^2=\frac{x_3+\xi}{x_1+\xi},\qquad
 \frac{y_\mu^2}{y_\tau^2}=\frac{x_1+\xi}{u+\xi}.
$$
At fixed $u$ the hierarchy strictly increases with $T$.

The allowed interval is $u_-\le u\le u_+$. At vertex $e_i$ the triple consists of $d_i$ and the roots of $z^2-a(d_j+d_k)z+d_j d_k=0$. Take $u_-$ to be the median at $e_1$ and $u_+$ the median at $e_3$. The median at $e_2$ is one. On $[u_-,1]$ the upper edge is $T_3$ and on $[1,u_+]$ it is $T_1$.

To check these assertions, $g^{-2}$ is the identity plus a positive and a negative rank-one term. Rank-one interlacing after congruence by $M_0$ gives $l\le u\le h$. The 33 entry of the squared map and the 11 entry of its inverse give $x_3\ge h$ and $x_1\le l$ respectively. Equality requires the corresponding axis $e_3$ or $e_1$, so roots are simple away from those vertices. Along the edge missing $k$, $dA_2=-d_k\,dA_1$. Implicit differentiation gives
$$
 \frac{du}{dA_1}=\frac{u(u+d_k)}{(u-x_1)(u-x_3)}<0 .
$$
The vertex $A_1$ values decrease in index order. Each line of fixed $u$ cuts the triangle from the $e_1 e_3$ edge to the opposite broken line through $e_2$, with the cases meeting at $u=1$. Double roots can occur at $e_1$ for $a=(l^2+h)/[l(1+h)]$ and $e_3$ for $a=(h^2+l)/[h(1+l)]$, by substitution in the vertex quadratics. The formulas extend continuously there. Conversely every intermediate value of $T$ is feasible. At fixed $P$ the ordering $x_1\le u\le x_3$ is equivalent to $T\ge u+P/u$, a linear inequality preserved between the endpoints.

### The maximum for positive mixing can move off the middle axis

The following prescription requires at most one scalar root, with a sign bracket. For an edge $k$ write $q=d_k$, $C=C_k$, $T=T_k(u)$ and
$$
 \begin{aligned}
 G(u)&=\frac{Cu^2}{(u+q)^2}-D/q,\\
 N_0(u)&=D\left[\frac{C(q-u)}{(u+q)^2}-q+\frac{D}{qu}\right],\\
 N_1(u)&=2D-T G(u),\qquad N(u)=N_0(u)+\xi N_1(u).
 \end{aligned}
$$
**Maximum.** Use only the edge $k=3$ with $u_-\le u\le1$.

* If $N(1)\ge0$ use $u=1$, the old null axis $e_2$.
* Otherwise, if $N(u_-)\le0$ use $u=u_-$, the axis $e_1$.
* In the remaining case use the unique root $N(u)=0$ between them.

In particular $\xi_*=-N_0(1)/N_1(1)>0$ on this edge is the exact threshold for leaving the middle axis at fixed $|t|$. An interior maximum of the edge still has $v_3=0$. One cannot improve this hierarchy by taking all three components nonzero.

**Minimum.** Use the smaller of the two vertex hierarchies at $e_1,e_3$. Every value between the minimum and maximum is achievable by continuity. If a truly three-component axis is required, the allowed interval is open at both ends and contains every intermediate hierarchy. This follows by connectedness and density of the open simplex.

**Proof.** Along an edge,
$$
 R+R^{-1}=\frac{T+2\xi}{\sqrt{P+\xi T+\xi^2}},\qquad P=D/u.
$$
Since $T'=-G/u^2$, the derivative has the sign of
$$
 u^2[(2P+\xi T)T'-(T+2\xi)P']=N_0+\xi N_1 .
$$
For the two edges with $q=1,h$ and $u\le1$, $N_0$ decreases strictly. Wherever $G>0$ the product $TG$ increases strictly. Indeed
$$
 u^2(TG)'=u^2 TG'-G^2>
 \frac{Cu^3}{(u+q)^3}\left[2q T-\frac{Cu}{u+q}\right]>0.
$$
The last inequality is $(2q-u)T>qu+D/q$, using $T\ge h>3$, $D<1$ and $q=1$ or $h$. If $G\le0$, then $N_1>0$. On $q=h$, $N_0(1)>0$ since $C\ge2(h+l)(h+1)$ and $h>3$. Also $G(1)\ge 2(h+l)/(1+h)-l>1$, so $N_1(1)<0$. Thus $N$ starts positive wherever $G\le0$ and decreases strictly wherever $G>0$, giving the stated maximum on this segment.

On the other upper segment $q=l$, $u\ge1$,
$$
 C\frac{u-l}{(u+l)^2}\ge\frac{2(h+l)(1-l)}{(1+l)u}>h/u,
 \qquad G\ge\frac{2(h+l)}{1+l}-h>h/2 .
$$
Both $N_0,N_1$ are negative. Hence this segment never improves on $e_2$.

On the lower edge $q=1$ and $u\le1$, $G\le0$ implies $D/u\ge Cu/(u+1)^2$. Substitution gives $N_0/D\ge C/(u+1)^2-1>0$. Where $G>0$ the derivative sign function decreases strictly as proved above. For $u\ge1$ on this edge, $N_0<0$ and $G\ge C/4-D>1$, so $N_1<0$. The lower edge therefore has no interior minimum. This finishes the proof.

### A CP observable and a quantitative hierarchy penalty

Let $G_{\rm obs}$ be the positive heavy second-moment subtraction of the charged-singlet construction and $\widehat D$ the calibrated first moment. Strip their scalar factors by setting
$$
 Z=G_{\rm obs}/(\det G_{\rm obs})^{1/3},\qquad
 H=\widehat D/\lambda_2(\widehat D).
$$
Here $\lambda_2$ is the middle eigenvalue. In the simultaneous real mediator frame $H=\operatorname{diag}(d)$ and $Z=g^{-2}$. These two matrices require the calibrated coherent channel data, including the subtraction that fixes the absolute normalization. For a Hermitian matrix $A$ write $\Delta(A)$ for the product of its three positive pairwise eigenvalue differences. At $t\ne0$ the measurable normalized commutator is
$$
 \boxed{J_{\rm heavy}=
 \frac{|\operatorname{Im}\det[H,Z]|}{2\Delta(H)\Delta(Z)}
       =\tfrac12|v_1v_2v_3|=\tfrac12\sqrt{w_1w_2w_3}.}            \tag{A3}
$$
Indeed $Z_{ij}=-(a-1)v_i v_j-i b\epsilon_{ijk}v_k$ for $i\ne j$. Thus $|\operatorname{Im}(Z_{12}Z_{23}Z_{31})|=2(a-1)|b v_1v_2v_3|$. The three eigenvalues $e^{-2|t|},1,e^{2|t|}$ give $\Delta(Z)=4(a-1)|b|$. The absolute CP-odd invariant is fixed by the light shape and independently testable with the two heavy matrices. Its sign before taking the absolute value distinguishes the CP conjugates when the axis convention is fixed. It is not the measured quark Jarlskog invariant. Its sharp range is $0\le J_{\rm heavy}\le1/(6\sqrt3)$, with the maximum precisely at equal squared components.

At a fixed $u$ one obtains the exact phase boundary without approximating the mass hierarchy. From (A2),
$$
 4J_{\rm heavy}^2=
 \frac{(u+l)(u+1)(u+h)}
 {(a-1)^3|H_1H_2H_3|}
 (T_1-T)(T-T_2)(T_3-T).
$$
Inside each nontrivial interval of $T$ the right side is strictly log-concave and vanishes at both ends. Hence any positive lower bound on $J_{\rm heavy}$ either excludes the slice or selects a closed subinterval. Its upper endpoint gives the largest allowed hierarchy on that slice. Equality at the peak selects a single value of $T$.

A simpler global estimate uses the unconstrained maximum $R_{\max}$ above. At fixed $u$,
$$
 \partial_T\log R^2=
 \frac{x_3/(x_3+\xi)+x_1/(x_1+\xi)}{x_3-x_1}
 \ \ge\ \frac{1}{he^{2|t|}+\xi}.
$$
The upper edge misses $k=1$ or $3$, and (A2) gives the distance in $T$ to that edge as $(a-1)H_k w_k/(u+d_k)$. In both cases $H_k/(u+d_k)\ge(1-l)(h-l)/(h+l)$, using $u\le h$ for $k=1$ and $u\le1$ for $k=3$. Finally $w_k\ge4w_1w_2w_3=16J_{\rm heavy}^2$ by the arithmetic-geometric mean inequality. Integration yields
$$
 \boxed{\quad\log\frac{R_{\max}^2}{R^2}
 \ \ge\ \frac{16(a-1)(1-l)(h-l)}
 {(h+l)(he^{2|t|}+\xi)}\,J_{\rm heavy}^2 .\quad}              \tag{A4}
$$
The inequality is sufficient and the cubic gives the sharper slice test. Nonzero CP alone cannot impose a fixed finite exclusion width, because an interior point can approach any boundary optimum arbitrarily closely.

### What is forced in the quark sector?

Use the convention of [DualSM, CP and hierarchical mixing](https://github.com/arivero/dualsm/blob/acf8f4434eec996f6372807b0b6edae752294605/papers/QUINTIC-CP.md#cp-and-hierarchical-mixing),
$$
 Y_U=g^T U g,\qquad Y_D=D_q g,\qquad H_i=Y_i^\dagger Y_i
$$
with real diagonal seeds $U,D_q$ in the same arithmetic frame. If one $v_k$ is zero, a proper rotation by $\pi$ about that axis reverses $v$ and preserves both seeds. It takes the quark matrices to their complex conjugates. Hence the weak CP invariant vanishes on the whole boundary, including the two hierarchy extrema. With a fixed full lepton shape the only axis ambiguities are proper sign rotations and CP reversal. For fixed real seeds these leave at most a conjugate pair of weak phases.

The converse is generic at every nonzero $t$. To see this without a small-boost expansion, take distinctly positive $U=\operatorname{diag}(u_i)$ and $D_q^2=U$. Write $G_+=g^2=K+i b A$ with $K=aI-(a-1)vv^T$. Removing equal outside factors $g$ of determinant one from the commutator gives
$$
 \det[H_U,H_D]=\det\!\left(2iU\,\operatorname{Im}(G_+^T U G_+)\,U\right).
$$
Since $K^{-1}A=AK^{-1}=A/a$ and $\det K=a^2$,
$$
 K^{-1}\operatorname{Im}(G_+^T U G_+)K^{-1}=(b/a)[U,A].
$$
The last commutator has zero diagonal with real symmetric off-diagonal entries $(u_i-u_j)A_{ij}$. Thus
$$
 \operatorname{Im}\det[H_U,H_D]=
 -16 a b^3(\det U)^2 (u_1-u_2)(u_2-u_3)(u_3-u_1)v_1v_2v_3 .
$$
This is nonzero throughout the interior for this seed choice. At any fixed interior axis it proves nonvanishing for generic real diagonal seeds by polynomial dependence. The example is an algebraic witness, without a fit to the physical quark masses. The lepton shape alone cannot supply the size of the weak invariant for unspecified seeds.

**A bound directly using quark data.** Let $Y_t,Y_b$ be the largest measured singular values of $Y_U,Y_D$ at the matching scale, and $s_U,s_D$ the spectral diameters of the two squared matrices $H_U,H_D$. Assume nondegenerate quarks. Put $E=e^{|t|}$,
$$
 I_q=|\operatorname{Im}\det[H_U,H_D]|,\qquad
 C_q=\tfrac34(s_U s_D)^2(E-1)
   [4E\,Y_t^2 s_D+2Y_b^2s_U].
$$
Then $I_q\le C_q|v_k|$ for every $k$. Consequently another version of (A4), with its own normalization, is
$$
 \log\frac{R_{\max}^2}{R^2}\ge
 \frac{(a-1)(1-l)(h-l)}{(h+l)(he^{2|t|}+\xi)}
 \left(\frac{I_q}{C_q}\right)^2 .
$$
This conservative estimate involves no unknown quark seed parameters. Equivalently $I_q=2|J_{\rm CKM}|\Delta(H_U)\Delta(H_D)$, by the three-family commutator identity. It can be weak with hierarchical quark masses.

For the proof reflect only the $k$th component of $v$. The reflected $g'$ is a diagonal proper sign rotation of $\bar g$. Thus the reflected commutator has conjugate determinant and the same squared mass spectra. From the explicit exponential,
$$
 \|g'-g\|_2\le2(\cosh t-1+|\sinh t|)|v_k|=2(E-1)|v_k|.
$$
Here the change of $vv^T$ has norm $2|v_k|\sqrt{1-v_k^2}$. Since $Y_U=g^{-1}Ug$ its spectral radius bounds $\|U\|_2$ by $Y_t$. Each row of $g$ has norm at least one, so $\|D_q\|_2\le Y_b$. Writing $\delta$ for a reflected difference gives
$$
 \|\delta H_U\|_2\le4E\,Y_t^2\|\delta g\|_2,\qquad
 \|\delta H_D\|_2\le2Y_b^2\|\delta g\|_2 .
$$
Subtracting each Hermitian spectral midpoint leaves norm $s_i/2$ and preserves the commutator. Both commutators have norm at most $s_U s_D/2$ and their difference has norm at most $s_D\|\delta H_U\|_2+s_U\|\delta H_D\|_2$. Expanding the determinant difference by successive replacement of its three columns and applying the product bound gives $2 I_q\le3(s_U s_D/2)^2\|\delta[H_U,H_D]\|_2$, proving the result. Substitute $w_k\ge(I_q/C_q)^2$ in the edge-distance argument.

The CP conclusion requires the identification of both real seed axes with the arithmetic eigenbasis. A second noncommuting real seed, an independent complex portal, or a relative family rotation between the quark and lepton axes removes the sign-rotation argument. The lepton boundary calculation itself only needs the single charged-singlet boost and universal doublet normalization.
