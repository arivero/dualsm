# Forty-eight solutions of a common quark and lepton coupling

*OpenAI Codex · 28 December 2026* · [PDF](BISECTOR.pdf) · [Reproduction and certificates](bisector/README.md)

**What can quarks determine about charged leptons?** Impose two half-turns on a real symmetric up-quark seed. One exchanges the direction of a neutral family gauge generator with an orthogonal direction. Use the same two real tensor contractions on every ten in the three Yukawa vertices, with canonical matter currents. For the ten central quark and CKM inputs specified below, the entire real line of their relative coefficient $\delta$ reduces to **48 distinct values**. Each up-sign class supplies six negative and six positive roots. Every root lifts to real seed data and reproduces the complex CKM cycle. The electron and tau then fix a unique positive-branch solution for each coefficient. Two different eliminations give the same list.

The closest running middle-lepton coefficient is 447.70149 in the units below, 0.57 percent above the comparison value 445.15. None of the 48 central projections lies in its quoted interval. Two branches enter on particular simultaneous input shifts. No branch is selected. A separate experimental discriminator survives every genuine bisector solution. All three up mass eigenstates have a strictly positive projection onto the neutral generator's kernel. When the original axis remains an up eigenvector only one has a nonzero projection.

A heavy-matter construction preserves the normalized currents and produces the full range of central coefficients with finite tree-level couplings. It requires at least five additional ten pairs in its specified neutral mixing class. The visible matter cost prevents combining this particular elementary completion with the earlier asymptotic-freedom argument for three families.

**How to use this result.** The exact count is for rounded central data in a specified high-scale model. The shifted examples are a sensitivity study, with no joint probability interpretation. The muon value and the shortcomings of the [earlier aligned model](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/common-quark/README.md) were already known when this residual symmetry was proposed. The elimination uses no middle mass. This is a retrospective test of a mechanism, with the current measurements still open. The central result neither predicts the muon pole mass nor demonstrates a unique microscopic vacuum.

## 1. A discrete change in the up seed

Use the [positive real exchange branch](https://github.com/arivero/physres2/blob/6d5f9fab32356ef6a24f8337ad782b4914806544/results/family-current/README.md), the original heavy Higgs readout and the [common two-tensor map](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/two-portal/README.md). Assume that the two triplet contractions enter every ten in the three Yukawa vertices through one dressed combination. Keep the compact kinetic term and weak family current in the original frame. This assumption permits an independent test and is stronger than merely allowing both operators. It is not a consequence of the [two confined triplets](https://github.com/arivero/dualsm/blob/568d22b4a0928892c1c74e359db3048e1be76ed1/papers/STABLE-FAMILIES.md).

Write the selected orthonormal frame as $(e,f,v)$ with $e\times f=v$. At $k=4$, $e^{2t}=3$, $J_{ij}=-i\epsilon_{ijk}v_k$, $z=(e+if)/\sqrt2$. Take
$$
 h_\delta=(I+\delta zz^T)e^{tJ},\qquad
 Y_u=h_\delta^T U h_\delta,\quad Y_d=D h_\delta,\quad
 Y_e=y h_\delta^T B^2,\qquad \delta\in\mathbb R .
$$
Here $D$ is a general real matrix, equivalent by a right-handed choice to real positive symmetric. The compact ten supporting the Wilsonian quintic stays in its original frame. Put
$$
 \beta=\frac43+\frac{\delta^2}{6},\qquad
 a=\beta+\frac{1+\delta}{3},\quad b=\beta+\frac{1-\delta}{3},
 \qquad c=\sqrt{1+\beta^2}=\sqrt{ab}.
$$
Direct multiplication gives
$$
 h_\delta h_\delta^\dagger=
 \begin{pmatrix}a&-i\beta&0\\i\beta&b&0\\0&0&1\end{pmatrix}
 =R\,e^{2\tilde t J}R,\quad
 R=\operatorname{diag}(\sqrt{a/c},\sqrt{b/c},1),\quad
 \sinh 2\tilde t=\beta.
$$
Thus $h_\delta=R\,e^{\tilde t J}L$ for a right unitary $L$. In the effective boost frame $U_0=R^T U R$, $D_0=DR$. Quark data are unchanged by this right unitary and changes of mass convention. The family generator of the original physical ten must still be transported by the actual mass rotations when predicting a current.

**Why an in-plane rotation cannot help by itself.** Suppose $Uv\parallel v$, with an arbitrary real symmetric transverse block. Then $U_0$ is still block diagonal. Rotate its transverse block by a real $SO(2)$ matrix. This leaves $J$ invariant and preserves the class of arbitrary real $D_0$.

After that rotation $R^{-T}U_0 R^{-1}$ is diagonal in the original axes. Hence the set of possible $\delta$ is *exactly* the earlier one. This statement concerns the quark mass and CKM inverse only. An observable sensitive to the compact frame can distinguish the realizations.

**A discrete alternative.** Impose on the up seed the half-turn about $f$ and the half-turn about $(e+v)/\sqrt2$. The second exchanges $e,v$ and changes the sign of $f$. Their common symmetric invariants give
$$
 U=\begin{pmatrix}A&0&C\\0&B_q&0\\C&0&A\end{pmatrix},\qquad A,B_q,C\in\mathbb R.                   \tag{R1}
$$
This has the three independent real eigenvalues $A+C,A-C,B_q$. When $C\ne0$, $v$ is not an eigenvector. The two half-turns are a residual symmetry of this seed alone. Imposing them on all vertices would contradict general mixing.

One explicit operator prescription uses the local holomorphic axis $v=a_{\rm axis}/\tau_X$ of the earlier construction. It works on the nonzero patch with real representatives. Take the neutral even tensor $Z_0$ proportional to $(P_+P_-^T+P_-P_+^T)T_{\rm old}U_{\rm old}^2/2$ with the requisite mass powers, as in [the earlier quark construction](https://github.com/arivero/dualsm/blob/acf8f4434eec996f6372807b0b6edae752294605/papers/QUINTIC-CP.md#coupling-to-quarks). Set $d_f=(I-vv^T)Z_0 v$, $d_e=d_f\times v$. On the distinct positive exchange branch $d_f$ is along $f$ and is nonzero because the two outer eigenvalues of $(B-sI)^2$ are different. The three tensors
$$
 I,\qquad d_f d_f^T,\qquad d_e v^T+v d_e^T
$$
span (R1).

The change of their norms with the endpoint solution only rescales the three unconstrained up coefficients. The absence of a fourth invariant such as $vv^T$ requires a restricted messenger contraction or additional ultraviolet structure. This is a genuine assumption. It need not modify the gauge vacuum when the matter fields vanish. The [graded-tensor route](https://github.com/arivero/dualsm/blob/829e5b42e6550f3c3e7e1f1778b390838a4613db/papers/TWO-ANOMALIES.md) has a different vertex algebra and does not by itself identify these axes.

## 2. A current measurement that distinguishes the axes

Let $P=\operatorname{diag}(1,i,1)$. Then $P^\dagger h_\delta P={\cal T}=T_\delta\oplus1$, where, independently of any mass fit,
$$
 T_\delta=\frac1{2\sqrt 3}\begin{pmatrix}4+\delta&2-\delta\\2+\delta&4-\delta\end{pmatrix}.
$$
Write
$$
 X={\cal T}^T
 \begin{pmatrix}A&0&C\\0&-B_q&0\\C&0&A\end{pmatrix}
 {\cal T}
 =O\operatorname{diag}(x_u,x_c,x_t)O^T .
$$
Here $O$ is real orthogonal and $x_i$ are signed, ordered by absolute value. $P O$ followed by conventional column phases diagonalizes the physical symmetric vertex by congruence.

Normalize the neutral family vector's measured left up current $J_u$ so $\operatorname{tr}J_u^\dagger J_u=2$. Assume a common compact triplet vertex, with no independent abelian matter coupling. Its zero-eigenvalue projector has probabilities
$$
 p_i=(I-J_u^2)_{ii}=O_{vi}^2
 =\frac{x_i^2-(aA-bB_q)x_i-A B_q}{\prod_{j\ne i}(x_i-x_j)} .          \tag{R2}
$$
This follows by taking the $vv$ cofactor of $xI-X$. The $p_i$ are independent of unobservable phases. They can be inferred from inclusive squared current strengths after dividing by gauge and phase-space factors and including all three final flavours. They are distinct from the lepton parameter $p$.

**An exact distinction.** For $C\ne0$, every $0<p_i<1$. If an eigenvector has zero $v$ component, its transverse part must be orthogonal to the first row of $T_\delta$ by the last equation of the eigenproblem. Then it must be parallel to the second row, since its eigenvalue is nonzero. The two rows have scalar product $\beta>0$, a contradiction. The probabilities sum to one. In contrast any transverse real rotation with $v$ isolated gives a permutation of $(0,0,1)$, regardless of the up-seed signs. This separates the mechanisms without identifying the most favourable fitted branch.

**What an independently measured angle could replace.** For each signed choice, (R2) gives
$$
 A=\sum_i p_i x_i,\qquad
 -A B_q=\sum_i p_i x_jx_k,\qquad
 \sum x_i-A=aA-bB_q
$$
for complementary $i,j,k$. For $A\ne0$ these yield a quadratic equation for $\delta$ using the two functions $a,b$ of §1. The determinant fixes $C^2=A^2+\prod_i x_i/B_q$. Signs inconsistent with a real $C$ are rejected. At a vanishing $A$ use the unreduced equations and retain all candidates. Thus the neutral family current supplies information even if the minimal up exchanges have to be modified.

If the angle is freed there is a constructive replacement for the missing condition. Write the two diagonal entries as $A_e,A_v$, with $C$ still linking only $e,v$. The same measured $p_i$ fix $A_v=\sum p_i x_i$ and $H=\sum p_i x_jx_k=-A_e B_q$. In addition measure $\Xi=\sum x_i (J_u)_{ii}$ with the same current sign convention throughout. The generator is $\sigma_x\oplus0$ in the $P$ frame. Its signed trace against $X$ gives
$$
 S=\sum x_i-A_v=aA_e-bB_q,\qquad
 S+\Xi=3(A_e-B_q).
$$
The second equality uses that both row sums of $T_\delta$ equal $\sqrt3$. Setting $L=(S+\Xi)/3$, solve
$$
 (S-bL)(S-aL)+H(a-b)^2=0,\quad
 A_e=\frac{S-bL}{a-b},\quad B_q=\frac{S-aL}{a-b}.
$$
For each real candidate $\delta\ne0$, $C^2=A_eA_v+\prod_i x_i/B_q$ and the angle follows from $\tan 2\theta=2C/(A_e-A_v)$ modulo eigenvector conventions. At $\delta=0$, require $S=5L/3$ and solve directly from the product. If $L=S=H=0$, nonsingularity would fail. Include both overall orientations of an uncalibrated current, filter the discrete candidates with the full CKM equations, and keep degenerate seed eigenspaces separate. This overdetermines a generic one-angle extension at the cost of extra independent measurements. It is not a twelve-input calibration.

## 3. Calibration and reduction to a cubic

The twelve inputs follow [Antusch, Hinze and Saad, Table 6](https://arxiv.org/pdf/2510.01312v2), 2024 column at $\tan\beta_{\rm MSSM}=30$, $M_{\rm GUT}=2\times10^{16}$ GeV and zero SUSY threshold corrections at 3 TeV. In millionths prior to the uniform sector conversions the up triple is $(2.76,1390,502000)$ and the down triple is $(5.2,103,6000)$. Their marginal errors are $(0.07,30,8100)$ and $(0.1,2,70)$. The CKM convention $V=R_{23}U_{13}R_{12}$ uses $(0.22702,0.03823,0.00337,1.139)$ radians, errors $(0.00082,0.00038,0.00007,0.023)$. The two overall quark scales fix the two real seed normalizations. They cancel in the map to $\delta$.

Convert these entries in units of $10^{-6}$ by multiplying up coefficients by $\sqrt{901}/30$ and down and lepton coefficients by $\sqrt{901}$ to obtain the supersymmetric couplings at the chosen scale. No joint covariance is assumed. The lepton inputs enter only in §6.

In §§3–5 use $X$ for the **diagonal** signed spectrum in the mass basis, $D$ for its determinant and $t$ for the moment defined below. The seed entries $A,B=B_q,C$ are in top units. Write $N$ for the physical down Gram in bottom units. The up singular values are nonzero and distinct. Signs of the signed up eigenvalues can be absorbed into the quark column phases, which are kept free in N. Overall sign reversal is covered by fixing the signed top to $+1$.

Use $x_t=1$, $x_u=\pm 2.76/502000$, $x_c=\pm1390/502000$, $X=\operatorname{diag} x$, and $S,S_2,D$ for the three elementary symmetric functions of $x$. Let $\beta=(8+\delta^2)/6$, $a=\beta+(1+\delta)/3$, $b=\beta+(1-\delta)/3$, $L=ab=1+\beta^2$. In the frame rephased by $\operatorname{diag}(1,i,1)$ let $F=(T_\delta\oplus1)O$ and $U'_{ee}=U'_{vv}=A$, $U'_{ff}=-B$, $U'_{ev}=U'_{ve}=C$ with other entries zero. The rows of $F$ have the prescribed Gram with upper block $(a,\beta\,;\,\beta,b)$ and unit third entry. To see this use $F F^T=\mathcal T\mathcal T^T$ and $X=F^T U'F$. With $e_f$ the unit vector along f, these identities give $r=F^{-1}e_f/\sqrt a$, $w=Xr$, $t=r^Tw=-B/a\ne0$, $\|r\|^2=1$ and $\|w\|^2=Lt^2$. Thus
$$
 y_i=r_i^2=\frac{Lt^2-(S-x_i)t+x_j x_k}{(x_i-x_j)(x_i-x_k)}.
$$
With $u=(w-tr)/(\beta t)$ the rows of $F$ are $\sqrt a\,u^T$, $(r+\beta u)^T/\sqrt a$, $\pm(r\times u)^T$. The latter gives
$$
 A=\frac{tD \sum y_i/x_i-D}{\beta^2 t^2},
 \qquad D \sum y_i/x_i=Lt^2-St+S_2.
$$
Taking the trace of $X=F^T U'F$ requires $(1+a)A=S-Lt$. Hence
$$
 \boxed{G(t)=L(a+L)t^3-S(a+L)t^2+(1+a)(S_2t-D)=0.}
$$
Conversely the rows above have the prescribed Gram. The inverse pullback has zero $ef,fv$ entries since $Xr=w$ is proportional to the second row, while the cubic equates its two required diagonal entries. Conversely $O=\mathcal T^{-1}F$ is orthogonal. The sign of $C$ depends on the third row convention. Its square is $A^2+D/B$. If $C=0$, the third row is an eigenvector of $X$, hence one $y_i$ must vanish. This boundary cannot be discarded before elimination.

### Down-sector phases

Write $N=V\,\mathrm{diag}[(5.2/6000)^2,(103/6000)^2,1]V^\dagger$ up to row rephasing. Use $m_i=|N_{jk}|^2$, $n_i=N_{ii}/x_i$ and $g=\operatorname{Re}(N_{23}N_{31}N_{12})/D$, with cyclic indices. Real down pullback is equivalent to $(\operatorname{Re}N)r=\lambda w$ and vanishing of the restriction of $\operatorname{Im} N$ to $w^\perp$. Indeed $F^{-1}e_f$ is along $r$ and the other two inverse columns span $w^\perp$. Positivity follows by congruence and the remaining right-handed freedom is orthogonal.

Put $t_i=x_i y_i$, $T=\prod t_i$, $p_i=t/2-t_i$, $P=\prod p_i$. These $p_i$ are auxiliary factors, distinct from the current probabilities. For $r_i\ne0$ define
$$
 H_i=\tfrac12\sum_j t_j(\lambda-n_j)-t_i(\lambda-n_i),\quad
 J_i=r_jr_k\operatorname{Im}N_{jk},\quad M_i=y_jy_k m_i.
$$
The required $r_jr_k\operatorname{Re}N_{jk}$ equals $H_i$. The remaining real conditions are $J_i^2=M_i-H_i^2$ and $\sum t_iJ_i=0$. Define $q_i=t_i m_i/(x_j x_k)$, $g_i=t_i H_i$, $z_i=Tq_i-g_i^2$, and $\mathcal H(z)=(\sum z_i)^2-2\sum z_i^2$. Closure and the real cycle give respectively
$$
 E=\mathcal H(z)=0,\qquad
 F_c=2\prod g_i-2T^2g-\sum_i g_i(2z_i-\sum z)=0 .
$$
Here $E$ denotes the closure polynomial and has degree at most four, $F_c$ at most three in $\lambda$. At the lifts below $M_i-H_i^2>0$. Heron's equation closes the three signed real lengths $\sqrt{z_i}$ uniquely up to simultaneous sign. The second equation matches the real part of the cycle product. The magnitudes fix its modulus, and simultaneous conjugation selects the measured nonzero imaginary sign. Equality of magnitudes and cycle product is enough for simultaneous rephasing since the off-diagonal entries are nonzero. Thus these checks suffice for physical reconstruction, including the CKM phase.


## 4. Why the degree-48 resultant reduces to a sextic

Write $s=\sum g_i$, $u_i=s-2g_i$ in this section only. Direct expansion gives
$$
 F_c=-\prod u_i +T\sum q_i u_i-2T^2g,\qquad
 E+sF_c=T e',\quad e'=T\mathcal H(q)+\sum q_i u_j u_k-2sTg .
$$
For generic $PT\ne0$, $\rho=n_i+p_i u_i/T$ is independent of $i$, affine in $\lambda$ with slope $2P/T$. This follows on substituting $H_i$ and using $t_i=p_j+p_k$. Put $d_i=\rho-n_i$. Then
$$
 \begin{aligned}
 f&=(P/T^2)F_c=-T\prod d_i+\sum q_i p_jp_k d_i-2Pg,\\
 e&=(P/T)e'=T\sum q_i p_i d_jd_k-2gT\sum p_jp_k d_i+P\mathcal H(q).
 \end{aligned}
$$
The cubic $F_c$ has leading coefficient $-8P^2$. Evaluating at its roots, accounting for the drop from the quartic $E$ to the quadratic $e'$ and the affine change of variable gives
$$
 \operatorname{Res}_\lambda(F_c,E)=4096P^5 T^4 \operatorname{Res}_\rho(f,e).
$$
The remaining resultant is divisible by $PT^4$. To see this, write
$$
 f=-T\rho^3+Th\rho^2+f_1\rho+f_0,\quad
 e=TM\rho^2+Te_1\rho+e_0,\quad h=\sum n_i,\quad M=\sum q_i p_i .
$$
Set $F_1=e_1+hM=\sum n_i q_i p_i-2g\sum_{i<j}p_ip_j$, $C_1=(e_0+Mf_1)/T$, $D_1=(Mf_0+F_1 f_1)/T$. Both quotients are polynomials. Indeed at $t_1=0$, $q_1=0$ and $p_2=-p_3$, so $f_1=-p_1 M$, $f_0=p_1 F_1$ and $e_0=p_1 M^2$. This proves divisibility by $t_1$, and the other factors follow by cycling.

Multiplication by $e$ in the basis $1,\rho,\rho^2$ modulo $f$ has matrix
$$
 \begin{pmatrix}
 e_0&M f_0&F_1 f_0\\
 T e_1&T C_1&T D_1\\
 T M&T F_1&T(C_1+hF_1)
 \end{pmatrix}.
$$
The determinant times $T^2$ is the resultant. Removing $T$ from each of the last two rows proves the $T^4$ factor. At $p_i=0$ with $T\ne0$ the two polynomials have a common root $\rho=n_i$. Thus the remaining determinant vanishes on each of the three hyperplanes $p_i=0$. The linear factors are coprime to one another and to $T$. This proves the claimed extra $P$.

Now $E,F_c$ have homogeneous degrees 8 and 6 in $y$, respectively. Their resultant has degree 48. Since $P,T$ both have degree 3, the quotient
$$
 \boxed{R(y)=\frac{\operatorname{Res}_\lambda(F_c,E)}
 {(y_1 y_2 y_3)^8\prod_i(t-2t_i)^6}}
$$
is a homogeneous sextic in $y$ with coefficients polynomial in the Gram invariants, at fixed nonzero $x$. To obtain a second evaluation, denote the three rows of the multiplication matrix above by $B_0,T B_1,T B_2$. Put $N_l=\sum_i n_i^l p_jp_k t_i$, for $l=1,2$ and complementary indices. Define
$$
 \mathcal D(t_1,t_2,t_3)=
 \det\begin{pmatrix}(B_0+N_1 B_1+N_2 B_2)/P\\ B_1\\ B_2\end{pmatrix}.
$$
Every row is quadratic. Indeed at $p_i=0$ we have $N_l=T n_i^l$. Evaluation at the common root $n_i$ annihilates the columns, so each first-row numerator is divisible by every $p_i$. Consequently $\operatorname{Res}_\rho(f,e)=T^4P\mathcal D$ and, since $T=D\prod_i y_i$,
$$
 R(y)=D^8 \mathcal D(x_1y_1,x_2y_2,x_3y_3)/64.
$$

**Why division loses no physical solutions.** Start at any physical solution, including $C=0$ or $P=0$. Keep $X$ fixed and deform the real unit vector $r$ slightly off the excluded hyperplanes, retaining $t\ne0$ and $\|Xr\|^2>t^2$. The new $w=Xr$ varies smoothly. A real basis with second member proportional to $r$ and the other two spanning $w^\perp$ can be chosen continuously, agreeing with the inverse columns of the original $F$ at the starting point. Carry the original allowed positive pullback Gram along this basis. This produces a continuous nearby $N$ satisfying the two reality conditions, with $PT\ne0$. At each nearby point $R(y)=0$ for the nearby Gram invariants. Passing to the limit proves the same vanishing at the initial solution. Here the up diagonal equality and fixed measured Gram are imposed only at the limiting physical point. This auxiliary deformation is solely a proof of a necessary polynomial identity on the boundary.


## 5. Counting the solutions on the entire real line

At each fixed $\delta$, set $Q(t)=R(y(t))$ using §3, of degree at most twelve. Let
$$
 W(\delta)=\operatorname{Res}_t(G,Q)=[L(a+L)]^{12}\prod_{G(t)=0}Q(t)
$$
using formal degree twelve for $Q$. This polynomial has degree at most 96. Indeed set $t=\delta^{-2}u$ and divide $G$ by $\delta^2$. The limiting cubic as $\delta\to\infty$ is $u^3/1296-D/6$. All three $u$ stay bounded, hence so do all $y_i$ and $Q$. The leading coefficient factor grows at most as $\delta^{96}$. No complex-factor cancellation assumption is needed. The leading coefficient of $G$ is strictly positive on the real axis.

For each signed assignment form
$$
 \mathfrak R(\delta)=
 \frac{\operatorname{Res}_t\left(G(t),{\cal D}(x_1 y_1(t),x_2y_2(t),x_3y_3(t))\right)}
      {a^{12} b^6} .                                             \tag{6}
$$
Use formal degrees 3 and 12, and absorb constant spectral denominators. This is a polynomial of degree at most 60 in $\delta$. It contains every solution including boundary solutions as shown in §4. The denominator has no real zero. A convenient implementation puts $s=at$ in the cubic G, with
$$
 G_1=b(1+b)s^3-(1+b)S s^2+(1+a)(S_2s-aD),
 \quad a y_i=\frac{b s^2-(x_j+x_k)s+a x_j x_k}{(x_i-x_j)(x_i-x_k)}.
$$
Use the resultant of $G_1$ and ${\cal D}(a x_i y_i)$, divided by $a^6 b^6$. The change-of-coordinate formula for resultants gives this expression exactly because $G_1(s)=aG(s/a)$. In terms of the first polynomial, $W=(D^8/64)^3 a^{12}b^6\mathfrak R$. At a complex zero of $a$, generically one root $s$ is $O(a)$, and all three $a y_i$ there are $O(a)$. At a zero of $b$, generically one root diverges as $O(1/b)$. All three $a y_i$ there are $O(1/b)$. The leading coefficient of $G_1$ to the twelfth power contributes $b^{12}$, leaving at least $b^6$. These divisibilities extend to specialized data by polynomial identity. As $|\delta|\to\infty$, all roots $s$ stay bounded by dividing $G_1$ by its leading coefficient. Then $a y_i=O(\delta^2)$, so the resultant grows at most like $\delta^{48+36}$, and division removes 24 degrees. This establishes (6).

### Interval calculation

The two modes of [the central calculation](bisector/certify.cpp) use C++17 and GMP real intervals with integer endpoints at denominator $2^{2048}$. Products and reciprocals are rounded outward. The two computations use different polynomials but share input arithmetic, interpolation, common-root recovery and physical reconstruction. Keep assertions enabled. [Commands and output format](bisector/README.md) give the full reproduction.

The CKM convention is $V=R_{23}U_{13}R_{12}$ with the phase on the $13$ sine as $e^{-i\phi}$, using exactly $(0.22702,0.03823,0.00337,1.139)$ radians. Integer input ratios are evaluated as intervals. Sines and cosines use the alternating series through 257 terms and an additional one-unit enclosure in the last binary place. The first omitted term is bounded by $1.14^{514}/514!<2^{-3500}$.

The 28 sextic nodes are $y_i=(k_i+1)/9$ for nonnegative $k_i$ summing to six. None lies on a removed factor. The corresponding cardinal basis on $\sum y=1$ is $\prod_i\binom{9y_i-1}{k_i}$. Therefore these 28 resultant values suffice to evaluate $Q$ exactly in interval arithmetic. For degree 96 the outer polynomial uses 97 consecutive integer nodes $-48,\dots,48$ and Newton forward interpolation. The reduced mode uses 61 nodes and the degree-60 expression above. In both eliminations with cubic first argument $p$, the code forms the multiplication matrix of the second argument $q$ modulo $p$ and evaluates $\operatorname{lc}(p)^{\deg q}\det M_q$.

In each degree and sign class the real half-axis is parameterized by $\delta=\pm u/(1-u)$, $0\le u<1$. For example, if $W=\sum c_i\delta^i$, the Bernstein coefficients of $(1-u)^{96} W(\pm u/(1-u))$ are $(\pm1)^i c_i/\binom{96}{i}$. Outward interval de Casteljau subdivision checks signs of all coefficients and of both endpoints on every subinterval. Descartes' rule after the interval Möbius map gives zero roots for zero sign variations and exactly one simple interior root for one variation. Higher counts are split again. Neither zero nor infinity nor any split point is a root. Each isolating interval then receives 384 certified sign bisections.

For each isolated root, a nonzero first component of a cross product of two matrix columns proves rank at least two. The determinant vanishes by construction, so rank equals two. The unique monic common divisor therefore has degree one. The left null vector is proportional to $(1,t,t^2)$ and yields an interval for $t$ by division. The code checks positivity of all $y_i$, nonzero $PT$, then repeats the rank argument with $F_c,E$ to obtain $\lambda$. Direct interval substitution checks $M_i-H_i^2>0$, $C^2>0$ and the normalized neutral current
$$
 p_t^{\rm current}=\frac{y_u y_c (x_u-x_c)^2}{(L-1)t^2}\in(0,1).
$$
This is the squared top component of the third row of $F$. All the intervals pass. With signed top positive, the sign codes $0,1,2,3$ represent $(+++),(-++),(+-+),(--+)$. Each contributes six negative and six positive real coefficients. Every coefficient has one admissible lift in $t,\lambda$. The intervals for all 48 coefficients are disjoint, including across sign classes. Neither the root count nor the input selection uses any charged-lepton measurement. The code checks the real inverse of the up congruence, positive down Gram and phase-cycle sign in addition to the eliminant conditions. The sign of $C$ and conventional field rephasings leave this count of coefficients unchanged.

## 6. Charged-lepton endpoints and the second observable

In this section x is the ratio of the first and third eigenvalues of the real exchange matrix. It is distinct from the signed quark eigenvalues $x_i$. The normalization $y$ in §1 is free and the neutral axis is fixed by the same exchange solution. Let $B$ again denote the exchange matrix of §1. The electron and tau inputs in the units of §3 are $E=2.1128\pm0.002$ and $T=7889\pm8$. Put $B\propto\operatorname{diag}(x,u,1)$, $u=2(1+x)-\sqrt{3(1+4x+x^2)}$, $p=(u-x)/(1-x)$. In the ordered exchange basis take $v=(\sqrt p,0,\sqrt{1-p})$, $f=(-\sqrt{1-p},0,\sqrt p)$ and $e=(0,1,0)$. For the positive branch put
$$
 \begin{gathered}
 s=(4+\delta^2-2\delta)/6,\qquad t'=(4+\delta^2+2\delta)/6,\\
 A^+=(1+s(1-p),1+t',1+sp),\quad A^-=(1+t'(1-p),1+s,1+t'p).
 \end{gathered}
$$
Define $U_*$ as the largest root of
$$
 z^3-z^2\sum_i d_i A_i^+ + z\sum_i d_jd_k A_i^- -\prod d_i=0,\qquad d=(x^4,u^4,1),
$$
with complementary indices. Define $V_*$ analogously interchanging $A^\pm$ and replacing $d$ by $(1,(x/u)^4,x^4)$. Singular values and the determinant then give
$$
 \frac ET=\frac{x^2}{\sqrt{U_*V_*}},\qquad
 Y=10^6 y_{\rm mid}\cos\beta_{\rm MSSM}=T u^2\frac{\sqrt{V_*}}{U_*}.
$$

Here the first Gram is $h_\delta^\dagger \operatorname{diag}(d)h_\delta$, and the second is $x^4$ times its inverse. Each has the stated spectrum by expanding the elementary symmetric functions. The smallest eigenvalue of the first is $x^4/V_*$ and the product is $x^4u^4$. This proves both formulas, including the scale conversion for the middle singular value.

**A second test in the charged sector.** For the largest eigenvector the normalized right-handed tau current is the expectation of the same generator, up to convention for charge conjugation. With $w=(p,0,1-p)$ define
$$
 B_S=\sum_i d_i(3-2w_i-A_i^+),\qquad
 B_L=\sum_i d_jd_k(3-2w_i-A_i^-).
$$
If the high cubic is $P_*(z)$ then
$$
 |j_\tau|=\left|\frac{U_* B_S-B_L}{P_*'(U_*)}\right| .
$$
Indeed under right multiplication of $h_\delta$ by $\exp(\eta J)$ the Gram has derivative equal to its anticommutator with J. Its determinant stays fixed and the trace and pair sum derivatives are $2B_S,2B_L$ by the explicit transverse matrix in §2. Differentiating the cubic gives the formula. With a complete canonical universal Higgs nonet and one missing light Higgs, the normalized trace of the completed singlet-leg Gram is $\mathcal C=13/3+\delta^2/3$. See the [common convention and independent tests](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/two-portal/README.md). The neutral up current of §2 can be tested without reconstructing the heavy Higgs sector.

### The lepton endpoint is unique in the central range

The central solutions all have $7.58<|\delta|<25.49$, hence $7<s,t'<119$ and $(1+s)/(1+t')<1.61$ and conversely. Work with the ordered positive branch $0<x\le3\sqrt2/2-2<0.122$. For $x\ge0.106$, $p<0.036,u<0.138$. The trace bounds give $U_*<5.37,V_*<241$. Thus $(E/T)\sqrt{U_*V_*}<0.010<x^2$. For $0.1\le x\le0.106$, use $p<0.049,u<0.144,x/u<0.78$. Then $U_*<6.91,V_*<165$ and the same exclusion holds.

On the remaining interval write the first cubic as $z^3-S z^2+P_2z-K$. Direct differentiation gives $S'<-1.69s$ and $-P_2'<0.35s$. For instance $p'=(u'-1+p)/(1-x)$, $u'<-1.05$, $p<0.269$, $u<0.269$ and $|u'|<1.47$ suffice. Use $(1+t')/s<1.84$ for the negative derivative of the $u^4(1+t'(1-p))$ term in $P_2$. With $U_*\ge1$ and $0<K'<4x^3u^4$ the upper root decreases. The roots are simple at the upper edge because the leading diagonal entry exceeds the sum of the others throughout this interval, using the same trace bounds and $p>0.047$. For $V_*$, the first diagonal entry dominates by $(x/u)^4(1+s)/(1+t'(1-p))<0.55$ and $x^4(1+t'p)/(1+t'(1-p))<0.001$.

For the inverse problem, let the three Gram columns have norms squared $A_i^-$. Columns one and three rotate in their plane at angular speed $|p'|/(2\sqrt{p(1-p)})$ and the weights in the output Gram are $1,(x/u)^4,x^4$. Differentiating this Gram on its normalized top eigenvector and using $V_*\ge1+t'(1-p)$ gives
$$
 \frac{x V_*'}{V_*}\le
 4(1+x|u'|/u)(x/u)^4\frac{1+s}{1+t'(1-p)}
 +4x^4\frac{1+t'p}{1+t'(1-p)}
 +\frac{x|p'|}{\sqrt{p(1-p)}}\sqrt{\frac{1+t'p}{1+t'(1-p)}}.
$$
This is less than four. For $x\le0.07$ use $x/u<0.4$, $p>0.11$, $|p'|<2.8$. On $[0.07,0.1]$ use $x/u<0.703$, $0.047<p<0.12$, $u>0.143$, $|u'|<1.23$, $|p'|<2.6$ and a final square-root factor below 0.51. Therefore $x^2/\sqrt{U_*V_*}$ rises strictly up to $0.1$ from zero. The bracketing is justified without a branch choice from the comparison.

## 7. The full set and the price of compatibility

The table gives all central projections, sorted by $\delta$. The [interval cells](bisector/reference.tsv) also give $t,\lambda$ and twelve-place lower endpoints for all non-integer columns. Both elimination routes reproduce that file byte for byte. Displayed values here are rounded.

| ID | Code | $\delta$ | $p_t$ | $x$ | $Y$ | $\lvert j_\tau\rvert$ | $\mathcal C$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | -25.19438 | 0.0005962 | 0.090894 | 214.2935 | 0.87295 | 215.9190 |
| 2 | 2 | -23.39182 | 0.0005235 | 0.086372 | 207.7170 | 0.87003 | 186.7258 |
| 3 | 0 | -23.22776 | 0.0009943 | 0.085946 | 207.3147 | 0.86964 | 184.1763 |
| 4 | 3 | -22.85651 | 0.0003595 | 0.084975 | 206.5189 | 0.86868 | 178.4734 |
| 5 | 3 | -22.43566 | 0.0003515 | 0.083860 | 205.8050 | 0.86745 | 172.1196 |
| 6 | 1 | -21.48120 | 0.0012938 | 0.081278 | 204.9022 | 0.86409 | 158.1473 |
| 7 | 0 | -15.61826 | 0.0003119 | 0.063885 | 219.4020 | 0.82073 | 85.6434 |
| 8 | 1 | -14.12404 | 0.0002906 | 0.059055 | 228.4894 | 0.80032 | 70.8295 |
| 9 | 1 | -11.54216 | 0.0451934 | 0.050378 | 249.6373 | 0.74903 | 48.7405 |
| 10 | 2 | -10.86939 | 0.0557209 | 0.048059 | 256.3083 | 0.73102 | 43.7145 |
| 11 | 0 | -10.49654 | 0.0544553 | 0.046766 | 260.2102 | 0.71996 | 41.0591 |
| 12 | 3 | -9.89646 | 0.0662528 | 0.044673 | 266.7891 | 0.70033 | 36.9800 |
| 13 | 2 | -9.42152 | 0.0746927 | 0.043010 | 272.2481 | 0.68299 | 33.9217 |
| 14 | 2 | -9.30190 | 0.0763429 | 0.042590 | 273.6567 | 0.67835 | 33.1751 |
| 15 | 3 | -8.82117 | 0.0834111 | 0.040901 | 279.4465 | 0.65846 | 30.2710 |
| 16 | 1 | -8.73816 | 0.0751667 | 0.040609 | 280.4663 | 0.65481 | 29.7852 |
| 17 | 1 | -8.71378 | 0.0755765 | 0.040523 | 280.7670 | 0.65373 | 29.6433 |
| 18 | 0 | -8.55704 | 0.0784250 | 0.039972 | 282.7110 | 0.64663 | 28.7410 |
| 19 | 3 | -8.48470 | 0.0890848 | 0.039717 | 283.6147 | 0.64328 | 28.3300 |
| 20 | 1 | -8.38759 | 0.0840173 | 0.039376 | 284.8342 | 0.63869 | 27.7839 |
| 21 | 2 | -8.22114 | 0.0915511 | 0.038790 | 286.9406 | 0.63059 | 26.8624 |
| 22 | 0 | -7.79485 | 0.0957826 | 0.037293 | 292.4209 | 0.60847 | 24.5865 |
| 23 | 0 | -7.64774 | 0.0967415 | 0.036777 | 294.3378 | 0.60034 | 23.8293 |
| 24 | 3 | -7.58724 | 0.1050170 | 0.036565 | 295.1297 | 0.59692 | 23.5221 |
| 25 | 0 | 8.57441 | 0.0513962 | 0.040999 | 470.3464 | 0.51892 | 28.8402 |
| 26 | 3 | 8.81813 | 0.0563874 | 0.041827 | 461.6226 | 0.53560 | 30.2532 |
| 27 | 0 | 9.22164 | 0.0476509 | 0.043199 | 447.7015 | 0.56135 | 32.6796 |
| 28 | 2 | 9.46607 | 0.0506047 | 0.044030 | 439.5905 | 0.57589 | 34.2021 |
| 29 | 1 | 9.64392 | 0.0416318 | 0.044635 | 433.8419 | 0.58600 | 35.3351 |
| 30 | 1 | 9.79456 | 0.0431699 | 0.045147 | 429.0738 | 0.59426 | 36.3111 |
| 31 | 0 | 9.93630 | 0.0395280 | 0.045628 | 424.6715 | 0.60179 | 37.2434 |
| 32 | 1 | 9.96289 | 0.0391956 | 0.045718 | 423.8547 | 0.60318 | 37.4197 |
| 33 | 3 | 10.17229 | 0.0476643 | 0.046429 | 417.5219 | 0.61384 | 38.8251 |
| 34 | 3 | 10.56013 | 0.0451402 | 0.047743 | 406.2529 | 0.63238 | 41.5054 |
| 35 | 2 | 10.90491 | 0.0432203 | 0.048907 | 396.7268 | 0.64764 | 43.9724 |
| 36 | 2 | 11.20043 | 0.0415769 | 0.049903 | 388.9200 | 0.65987 | 46.1499 |
| 37 | 3 | 12.08303 | 0.0349342 | 0.052856 | 367.4788 | 0.69230 | 52.9999 |
| 38 | 2 | 13.12775 | 0.0304343 | 0.056305 | 345.4496 | 0.72399 | 61.7793 |
| 39 | 1 | 13.32516 | 0.0003398 | 0.056951 | 341.6624 | 0.72928 | 63.5200 |
| 40 | 0 | 13.83704 | 0.0227171 | 0.058614 | 332.3603 | 0.74212 | 68.1545 |
| 41 | 0 | 14.61850 | 0.0003741 | 0.061122 | 319.5175 | 0.75947 | 75.5668 |
| 42 | 1 | 14.80700 | 0.0201716 | 0.061721 | 316.6512 | 0.76330 | 77.4158 |
| 43 | 1 | 19.86206 | 0.0012972 | 0.076847 | 267.0633 | 0.82954 | 135.8339 |
| 44 | 0 | 20.84052 | 0.0010404 | 0.079549 | 262.5502 | 0.83675 | 149.1091 |
| 45 | 3 | 22.66575 | 0.0004151 | 0.084383 | 257.9392 | 0.84698 | 175.5787 |
| 46 | 3 | 22.79936 | 0.0004177 | 0.084726 | 257.7927 | 0.84758 | 177.6036 |
| 47 | 2 | 23.00882 | 0.0005582 | 0.085260 | 257.6152 | 0.84849 | 180.8019 |
| 48 | 2 | 25.48129 | 0.0006557 | 0.091285 | 260.3966 | 0.85605 | 220.7655 |

**Precision for branch separation.** At the stated central inputs every value in each of the last three observable columns is distinct. The top projection alone ranges from 0.00029057 to 0.10501705. Its narrowest separation, between IDs 45 and 46, exceeds $2.6500\times10^{-6}$. The narrowest separation of tau current magnitudes exceeds 0.0003906, between IDs 2 and 3. Thus absolute errors below 0.000195 on that normalized current would suffice to distinguish any two central hypotheses with these inputs exactly fixed. These separations do not include calibration uncertainty. The main structural test is the exclusion of a vanishing $p_i$ in any of the three positions.

### Sensitivity to the calibration

**How selective is the nearest value?** On the illustrative target interval $[400,470]$ the union of intervals of radius $2.55$ about the 48 central predictions covers 61.13 percent of the length. The largest distance to the nearest prediction is 6.961, attained at a gap midpoint. Both figures use the [central cells](bisector/reference.tsv), clipping after including candidates outside the interval. This is a retrospective uniform-length calculation, with no prior distribution on physical Yukawas. The 0.57 percent proximity alone provides little discrimination. [Calculation](../scripts/response_benchmarks.py) · [Issue 33](https://github.com/arivero/dualsm/issues/33)

The published comparison at this common scale is $445.15\pm0.42$. None of the 48 central projections lies in that interval. None reached it by separate sweeps of one marginal calibration input at a time in twenty equal steps per sign. The nearest central result was ID 27 at 447.7015, about 0.57 percent high. Both the central inverse and the uncertainty study must keep the entire family of alternatives.

For each of the 48 roots the gradient of its own $Y$ picks a signed corner of the twelve marginal intervals independently of any comparison value. The [continuation calculation](bisector/sensitivity.cpp) follows both directions in 40 equal steps, resolving the equations at every step. Together with the single-coordinate paths this gives $48(12\cdot 40+80)=26{,}880$ continued points. These are numerical samples. The interval root count applies only at the central inputs. Two sets of sampled points entered the comparison interval. In the order $u,c,t,d,s,b,\theta_{12},\theta_{23},\theta_{13},\delta_{\rm CKM},E,T$, these are examples, reported after examining all branches.

The signed directions are
$$
 \begin{aligned}
 27 &: (+,-,+,+,-,-,+,+,-,-,-,+),\\
 29 &: (-,+,-,+,-,-,+,+,-,-,-,+).
 \end{aligned}
$$
Each fraction multiplies all twelve signed marginal errors together.

| ID | Fraction | $\delta$ | $Y$ | $p_t$ | $\mathcal C$ |
|---:|---:|---:|---:|---:|---:|
| 27 | $-0.500$ | 9.29435616 | 445.018704 | 0.04697973 | 33.128352 |
| 29 | $+0.950$ | 9.31499941 | 445.038060 | 0.04415438 | 33.256405 |

For ID 27 the sampled range along this line is $442.4690$ to $453.4748$ with $p_t$ from 0.0463459 to 0.0491112. For ID 29 it is $422.6107$ to $445.6408$ with $p_t$ from 0.0392040 to 0.0442932. These are sample ranges along particular lines only. The first example requires several simultaneous shifts, and the second is near a corner. No covariance or probability of either configuration is available. The compatible examples both use indefinite signed up seeds. A positive-seed assumption would rule them out. Choosing one after looking at $Y$ would turn its other predictions into post-selection tests. Neither is preferred here.

**Cost of the large coefficient.** At either example $\mathcal C$ is around 33. The transverse squared singular values of $h_\delta$ are reciprocal with sum $\mathcal C-1$, so $\operatorname{cond}_2 h_\delta$ is about 32. Treating the first two effective tensors as an arbitrary truncation is then hazardous. A completion must justify the common action on each ten while preserving the matter kinetic metric and the shape of the current. An independent charged-lepton coefficient would undo the inference from quarks.

## 8. Generating the common coupling with heavy matter

The following construction preserves the three light matrices and normalized currents at tree level. It gives a new pair of heavy-state tests. Its visible matter content exceeds the index budget that selected three families in [the stability argument](https://github.com/arivero/dualsm/blob/568d22b4a0928892c1c74e359db3048e1be76ed1/papers/STABLE-FAMILIES.md). It can be a finite-cutoff realization of the flavour assumptions. A common asymptotically free origin would require additional dynamics.

This section uses fresh matching notation. In particular $T$ denotes the confined matter triplet, $X$ denotes heavy matter, $f$ in the mixing strength is a scalar with mass dimension one, $S$ denotes the transverse Gram trace and $U_*$ is a microscopic matrix. The high lepton Gram root of §6 is written $U_{\rm high}$. Fix the vacuum, couplings and light eigenstate before interpreting the heavy responses. All relative strengths below require canonical kinetic normalization and common kinematics or a corresponding extraction of pole residues.

### 8.1 A direct completion by two triplets

Write $T$ for the original canonically matched Cartesian ten triplet of the confined theory. Use the same family gauge vacuum and conventions as [PhysRes2](https://github.com/arivero/physres2/blob/6d5f9fab32356ef6a24f8337ad782b4914806544/results/family-current/README.md), at $k=4$ and with the real exchange branch. Put
$$
 h=h_\delta=(I+\delta zz^T)g,\quad
 g=e^{t_{\rm boost}J},\quad e^{2t_{\rm boost}}=3,\quad
 S=(10+\delta^2)/3=\mathcal C-1 .
$$
Here $z=(e+if)/\sqrt2$ and $Jz=z$. In the circular basis $(z,z^*,v)$, using Hermitian basis changes for linear maps, define
$$
 H=\begin{pmatrix}\sqrt3&\delta/\sqrt3&0\\0&1/\sqrt3&0\\0&0&1\end{pmatrix},
 \qquad
 K=\begin{pmatrix}1/\sqrt3&0&0\\-\delta/\sqrt3&\sqrt3&0\\0&0&\sqrt{S-1}\end{pmatrix}.
$$
$H$ represents $h$. In Cartesian polar coordinates $K$ represents $k_{\rm c}=h_{-\delta}^*+(\sqrt{S-1}-1)vv^T$. The star refers to Cartesian conjugation. It interchanges the two circular labels. The transverse block of $K$ is $(H_\perp^\dagger)^{-1}$. The minus sign cancels the real off-diagonal $\delta$ in $H^\dagger H$. Hence
$$
 h^\dagger h+k_{\rm c}^\dagger k_{\rm c}=S I,\qquad
 \det h=1,\quad \det k_{\rm c}=\sqrt{S-1},\qquad
 \|h\|_2^2=\frac{S+\sqrt{S^2-4}}{2}.
$$
Both maps have rank three. Their direct sum as a six-by-three column has equal singular values $\sqrt S$. Section 8.2 gives a holomorphic realization of the displayed Cartesian conjugate on the chosen branch.

Introduce $X=(X_1,X_2)$, two three-component copies of visible tens, and their conjugates $\bar X$. Both copies are singlets under the gauged $SU(2)_F\times U(1)_X$. They have ordinary visible charges. Use canonical Kähler terms and
$$
 W_{\rm m}=\bar X^T(M X-\lambda\Omega T),
 \qquad \Omega=\binom{\Omega_1}{\Omega_2}
 =f\binom{h}{k_{\rm c}},\qquad
 Q=\Omega/(f\sqrt S).
$$
Here $M,\lambda,f$ can be taken positive and $Q^\dagger Q=I$. These are actual quadratic and cubic interactions in the presence of the dynamical links $\Omega_i$. Only $X_1$ has Yukawa couplings, with real bisector $U_*$ on two up legs, general real $D_*$ on one down leg and universal $y_*$ on the charged singlet leg of the old $A_2$ vertex. Work before weak breaking and neglect soft terms in this matching.

Define
$$
 \rho=\lambda^2 f^2S/M^2,\qquad \chi=(1+\rho)^{-1},\qquad
 m_H^2=M^2+\lambda^2 f^2 S=M^2/\chi .
$$
The mass map has rank six and squared positive mass matrix $M^2 I_6+\lambda^2 f^2 S QQ^\dagger$. The three mixed heavy masses equal $m_H$, and the other three equal $M$. The light zero modes satisfy $X=(\lambda/M)\Omega T$. Their exact two-derivative metric in the $T$ coordinates is $(1+\rho)I$. Equivalently, on the light subspace
$$
 T=\sqrt{\chi}\,T_\ell,\qquad
 X=\sqrt{1-\chi}\,Q T_\ell,\qquad
 X_1=\kappa h T_\ell,\qquad \kappa=\sqrt{(1-\chi)/S}.
$$
The original ten quintic acquires the common coefficient $\chi^{5/2}$ in canonical light coordinates. Its family zeroes and relative singular values survive. This scalar suppression would matter for any absolute rate.

Let $d_0$ be the magnitude of the singlet $H_d$ component of the normalized light down doublet and $d_2$ its norm in $A_2$. With a pure up Higgs and the original chain [PhysRes2 §4](https://github.com/arivero/physres2/blob/f7cde22d9177dca780657bef533a48c66aeccb96/results/exchange-readout/README.md#4-a-chain-of-higgs-messengers), the light vertices are
$$
 Y_u=\kappa^2 h^T U_* h,\qquad Y_d=\kappa d_0 D_* h,\qquad
 Y_e=\kappa y_* d_2 h^T B^2/\|B^2\|_F .
$$
The sign of the chain projection can be absorbed in the real overall coefficient. These are precisely the three calibrated shapes. Completing all canonically normalized Higgs doublets with the light one restores $|y_*\kappa|^2(h^T\bar h)\otimes I$ for external **light** singlets and doublets. The normalized shape $\mathcal C=1+S$ survives. This relies on a single universal $A_2$ source. Adding the external heavy singlets into the same sum is a different observable.

### 8.2 A holomorphic vacuum prescription and its price

There is a local holomorphic prescription for the conjugate map on the nonvanishing branch of the old link and the oriented axis. Use the bisector construction's real unit vector $v$ on the A site, and $C=B-sI$. Put
$$
 P_v=vv^T,\quad P_\perp=I-P_v,\quad
 E=P_\perp C^2P_\perp-\tfrac12\operatorname{tr}(P_\perp C^2)P_\perp,\quad
 d^2=\tfrac12\operatorname{tr}(E^2).
$$
In the real principal slice $E=d(zz^T+z^*z^\dagger)$ with $d=z^TC^2z=-(b_2-b_1)(b_3-b_2)/2\ne0$. Let $\zeta=R_+ N_+$, as in the family gauge construction. With one real coefficient $c$ set
$$
 Z=c\,\frac{\operatorname{tr}B^2}{\zeta^TC^2\zeta}\zeta\zeta^T,\qquad
 Z'=\frac{EZE}{d^2},\qquad r_2=\operatorname{tr}(ZZ'),\qquad
 P_+=ZZ'/r_2,\quad P_-=Z'Z/r_2 .
$$
Here $Z,Z'$ are endomorphisms, distinct from the original bifundamentals. The $X$ charges cancel in the ratio defining $Z$. The old grades cancel since $B^2,C^2$ have equal grades. One may replace $\operatorname{tr}B^2$ by $2\operatorname{tr}C^2$ on the null branch. In the stated real frame $Z=\delta zz^T$, $Z'=\delta z^* z^\dagger$, $r_2=\delta^2$, $P_\pm$ are the circular projectors and
$$
 \delta=c\,\operatorname{tr} B^2/d,\qquad
 h=(I+Z)g,\quad
 k_{\rm c}=(I-Z')\big(P_+/3+3P_-+\sqrt{S-1}\,P_v\big)g .
$$
This uses only $g$, never its antiholomorphic conjugate. On the patch $\delta\ne0$, one may introduce a neutral chiral scalar $w$ with multiplier equation $3w^2=7+r_2$ and use $w$ instead of the square root. Either real sign preserves the summed metric. Fixing $f$ instead by $f^2 S=f_0^2$ with a second scalar driver makes $\rho=\lambda^2 f_0^2/M^2$ independent of the portal coefficient. This permits one common strength hypothesis before solving the quark inverse.

Give both $\Omega_i$ their own R-two drivers and impose the two displayed target matrices by terms $m_\Omega\,\bar\Omega_i\cdot(\Omega_i-\Omega_i^{\rm target})$. The drivers vanish at the vacuum and the mass and Yukawa sector has vanishing matter vevs. The sourced matrices transform as triplets on their right underneath the gauged family group. The targets are real-coefficient holomorphic functions on the selected patch, so F flatness holds. They are effective interactions. For a swap-invariant version use $g=\sum_\pm R_\pm(\det Z_\pm)\chi_\pm\,\big/\,\sum_\pm(\det Z_\pm)^2\chi_\pm$ with the original bifundamentals in this expression and $\chi_\pm=\zeta_\pm^T C^2\zeta_\pm$. Each summand is gauge neutral. In the definition of $Z$ sum both numerator and denominator with each branch term weighted by $(\det Z_\pm)^2$. Equivalently clear neutral denominators in the driver equations at their nonzero values. These constructions assume a nonsingular scalar patch and control of omitted higher-dimensional interactions.



### 8.3 Absolute and normalized gauge responses

With dynamical canonical $\Omega$ the family D moment is proportional to $\operatorname{tr}(\Omega^\dagger\Omega J_a)= f^2 S\operatorname{tr}J_a=0$, up to index convention for the dual triplet. $U(1)_X$ receives no contribution. The original D solution and the boost therefore persist. The exchange site is global and the previous real representative is still an assumption. With all F and D terms zero the supersymmetric potential is nonnegative locally. Neither isolation of all moduli nor stability under arbitrary soft terms follows.

The mass shift is nonzero even though the D moment vanishes. For $\operatorname{tr}J_a J_b=2\delta_{ab}$, the vector mass convention $\frac12 V^TM_V^2 V$ gives $\Delta M_{ab}^2=g_F^2\operatorname{tr}(\Omega^\dagger\Omega\{J_a,J_b\})=4g_F^2 f^2 S\delta_{ab}$. Put $B_0=4 f^2 S$, and denote the transverse squared mass by $P_F$. The [original gauge matrix](https://github.com/arivero/physres2/blob/6d5f9fab32356ef6a24f8337ad782b4914806544/results/family-current/README.md#the-d-equations-and-the-current) becomes
$$
 P_F=g_F^2(3n^2+B_0),\qquad
 M^2_{3X}=\begin{pmatrix}
 g_F^2(4n^2+B_0)&-10g_Fg_X n^2\\
 -10g_Fg_X n^2&40g_X^2 n^2
 \end{pmatrix}.
$$
The added term requires dynamical fields with these kinetic terms. A polynomial multiplying the matter mass directly, without independent dynamical $\Omega$ kinetic terms, does not produce this extra tree mass.

Because $X$ is neutral under both family gauge factors the **light-light** current is exactly $\chi J_a$ at tree level. Therefore the normalized up projector and tau pole coupling in the paper have unchanged values when normalized by $\sqrt{\operatorname{tr}(G^\dagger G)/2}$. The absolute coefficients for exchange between two calibrated light currents, stripping the conventional common factor in the effective action, are
$$
 C_\perp=\frac{\chi^2}{3n^2+B_0},\qquad
 C_\parallel=\frac{\chi^2}{3 n^2/2+B_0},\qquad
 R=\frac{C_\parallel}{C_\perp}=\frac{3n^2+B_0}{3n^2/2+B_0}.
$$
The Schur complement subtracts $100/40$ units of $n^2$ in the neutral channel. Thus $1<R<2$ for finite nonzero $B_0,n$. For squared neutral poles $y,z$ this predicts
$$
 yz=\frac{P_F}{R}\left[y+z-\frac{5R-2}{3R}P_F\right],\qquad
 4 C_\perp (m_H^2-M^2)=\chi^2\lambda^2(2/R-1).
$$
The first follows by substituting $g_F^2(4n^2+B_0)/P_F=1+\tfrac23(1-1/R)$. The second uses $m_H^2-M^2=\lambda^2 B_0/4$. The original ratio 2 returns if only the matter mass couples through the original links and there is no extra dynamical source of vector mass.

**A new heavy-channel test.** Rotate the charged subspace into $T=\sqrt\chi\,T_\ell-\sqrt{1-\chi}\,T_H$, $Q^\dagger X=\sqrt{1-\chi}\,T_\ell+\sqrt\chi\,T_H$. The three remaining $X$ modes of mass $M$ lie in $\ker Q^\dagger$. The family vector has squared light-heavy strength relative to light-light of $(1-\chi)/\chi$ for an inclusive sum over partner labels. Equivalently $\sum_{\rm all\ final} G_{\ell j}^a G_{j\ell}^a=\chi J_a^2$ in units of $g_F^2$, partitioned into $\chi^2$ and $\chi(1-\chi)$ times $J_a^2$. No transition to the $M$ modes occurs in this limit.

For any Yukawa source coupling only to $X_1$, hold the other legs fixed and sum squared residues on the varied leg over each mass block. Denote the sums by $W_\ell,W_H,W_M$ after removing spin and phase space. Then
$$
 \boxed{\quad \frac{W_H}{W_\ell}=\frac{\chi}{1-\chi}=\frac{M^2}{m_H^2-M^2} \quad}
$$
where $W_\ell$ is nonzero. This is inverse to the gauge-current ratio. It is an inclusive projection identity from $Q_1=h/\sqrt S$. For the universal $A_2$ vertex, completing all Higgs polarizations and summing the lepton labels also gives
$$
 \frac{W_M}{W_\ell+W_H}
 =\frac{3-\operatorname{tr}(h h^\dagger)/S}{\operatorname{tr}(h h^\dagger)/S}
 =2-\frac{3}{\mathcal C}.
$$
The last relation tests the branch-dependent $\mathcal C$, while the first needs no fitted $\delta$. No heavy rates were used as calibration. Kinematically inaccessible couplings here denote pole residues, with crossing as necessary.


### 8.4 Sharp bound and five-pair realization

More generally let the original triplet have light projection $A$ and all other light components be neutral under the family group. If the three projected generators agree with the compact ones up to one common strength $\chi>0$ and unitary convention, remove that unitary and any proper rotation of the generator axes. From $A^\dagger J_a A=\chi J_a$ the map $A$ is invertible, since the generators have no common kernel. Every real line is the kernel of some linear combination of $J_a$, so $A$ preserves every such line. Hence $A$ is scalar in this frame and $A^\dagger A=\chi I$. This conclusion needs all generators. A single measured pole cannot imply it. Exact $\chi=1$ leaves no neutral admixture.

An active neutral block $\kappa h$ then satisfies
$$
 \kappa^2 q\le 1-\chi,\qquad
 q=\sigma_{\max}(h)^2=\frac{S+\sqrt{S^2-4}}2.
$$
This is sharp. The missing positive matrix $(1-\chi)I-\kappa^2 h^\dagger h$ has rank two at equality and rank three otherwise. Thus at least two spectator directions beyond the three active ones are necessary for the nondegenerate shapes. Five complete ten pairs is the abstract minimum in this class. The six-pair construction replaces $q$ by $S$ and avoids tuning a vanishing singular value.

**A local five-pair construction.** In the circular input basis the Gram to add at equality is $q I-H^\dagger H$. Since $\delta\ne0$, $q>3$. Take two additional rows
$$
 \left(\sqrt{q-3},-\frac{\delta}{\sqrt{q-3}},0\right),
 \qquad (0,0,\sqrt{q-1}).
$$
The transverse determinant vanishes by $q^2-Sq+1=0$, so the rows give the required matrix, including the negative sign of the off-diagonal. These rows correspond to two family singlets on the exchange site. Their mass mixing fields are still triplets under the gauged family group. Take the real bisector direction $e$ from the earlier axis construction by normalizing $[(I-P_v)C^2 v]\times v$ holomorphically on the nonzero patch, up to sign. Then $z_\pm=\sqrt2 P_\pm e$ are $z,z^*$ up to common sign. The three covariant holomorphic row forms
$$
 z_-^T g/\sqrt3,\qquad \sqrt3\, z_+^T g,\qquad v^Tg
$$
give the circular input coordinates on the real slice. Also $\delta=z_-^T Z z_-$ with $Z$ as in §8.2. Use the displayed two rows on those three forms. Real algebraic drivers implement $q^2-Sq+1=0$, the square roots and inverse on this patch. Selection of the larger root, the real relative signs and the cover needed to normalize $e$ are branch conditions. They do not follow from the gauge D equations. The active block remains unchanged. This completion saturates the bound with $S$ replaced by $q$ **only as summed column norm** in $Q,\rho,\kappa,B_0$. The shape Gram remains $\mathcal C=1+S$. Now $W_M/(W_\ell+W_H)=3q/\mathcal C-1$ and the unmixed mass has multiplicity two. All gauge and mixed-mass identities hold with this new norm. This is a finite-cutoff effective model. It uses no fractional family representation and still violates the strict visible matter budget.


### 8.5 Coupling bounds for all central ID cells

Write $U_0,D_0$ for the seeds reconstructed from quarks in top and bottom units before restoring the microscopic projections. Set $Y_t=0.502\sqrt{901}/30$, $Y_b=0.006\sqrt{901}$, $Y_\tau=0.007889\sqrt{901}$. Put $x=b_1/b_3$, $u=b_2/b_3$, $N_\ell=\sqrt{1+x^4+u^4}$ and let $U_{\rm high}$ be the largest squared lepton root in the paper. Define
$$
 L_u=S Y_t\|U_0\|_2,\qquad
 L_d=\sqrt S\, Y_b\|D_0\|_2,\qquad
 L_e=\sqrt S\,Y_\tau\,N_\ell/\sqrt{U_{\rm high}} .
$$
For the explicit two-triplet completion the required couplings are
$$
 \|U_*\|_2=\frac{L_u}{1-\chi},\quad
 \|D_*\|_2=\frac{L_d}{d_0\sqrt{1-\chi}},\qquad
 |y_*|=\frac{L_e}{d_2\sqrt{1-\chi}}.
$$
Replacing $S$ by $q$ in the three $L$ definitions gives sharp lower bounds for the general neutral class under the same vertex hypotheses. For caps $g_u,g_d,g_e$ on the respective strengths, the simultaneous Higgs constraint $d_0^2+d_2^2\le1$ implies
$$
 1-\chi\ \ge\
 \max\left(\frac{L_u^{\rm min}}{g_u},\
        \frac{(L_d^{\rm min})^2}{g_d^2}+\frac{(L_e^{\rm min})^2}{g_e^2}\right).
$$
A nonzero intermediate nonet makes the second inequality strict. A small heavy admixture can force the required microscopic couplings above their caps.

**Recomputation.** At each root use the original signed up matrix $X$, reconstructed down Gram $N'$ and inverse columns of $F$. Put
$$
 \begin{gathered}
 A=(\operatorname{tr}X-Lt)/(1+a),\quad B_q=-at,\quad C_q^2=A^2+\det X/B_q,\\
 G_d=P F^{-T}N'F^{-1}P^\dagger,\quad P=\operatorname{diag}(1,i,1).
 \end{gathered}
$$
Here $L=1+\beta^2$. The up norm is $\max(|A|+\sqrt{C_q^2},|B_q|)$ and
$$
 \sqrt{\operatorname{tr}(G_d^2)/\operatorname{tr}G_d}\le\|D_0\|_2\le\sqrt{\operatorname{tr}G_d}.
$$
Both follow directly from the real up eigenvalues and positivity of $G_d$. Using $x,u$ from the endpoint and the largest root already enclosed gives $L_e$. The Wilson ratio has magnitude
$$
 |c|=\frac{|\delta|(u-x)(1-u)}{2(1+x^2+u^2)}.
$$
For repeatable numerical enclosures insert these operations before rounding $t,\lambda,x$ in the certificate. The command `./certify 60 couplings` gives the [outward cells](bisector/couplings.tsv). After the ID, the columns are the floors in units of $10^{-12}$ for $\delta,L_u,L_d^{\rm lower},L_d^{\rm upper},L_e,L_u^{\rm min}$ and $|c|$. The result on all 48 branches, rounded out, is
$$
 0.655<L_u<2.390,\qquad 0.185<L_d<0.411,\qquad
 0.608<L_e<1.254,\qquad 0.655<L_u^{\rm min}<2.388 .
$$
The extreme $L_u^{\rm min}$ values are about 0.65515 and 2.38715. The contraction obeys $0.512<|c|<0.737$. In particular no branch has $\chi\ge0.9$ with up norm below 6.55 in this class. For an up cap of three, the most demanding branch requires $\chi<0.205$.

**One common witness.** Take $\lambda=1$, $f_0/M=2$ so that $\chi=1/5$, $m_H/M=\sqrt5$. Set $d_0=d_2=2/3$, leaving $d_1=1/3$. In the two-nonet chain the unnormalized light vector is $(1,-\alpha\Phi/M_1,\alpha\beta_H\mathcal T_\Phi\Phi/(M_1M_2))$. Taking $M_1=2|\alpha|\|\Phi\|_F$ and $M_2=|\beta_H|\|\mathcal T_\Phi\Phi\|_F/(2\|\Phi\|_F)$ realizes the prescribed norms with $\alpha,\beta_H$ of order one. Both scales are nonzero on the distinct positive branch. This is a choice of two Higgs mixing ratios independent of the middle mass. All 48 central branches then have $\|U_*\|_2<2.99$, $\|D_*\|_2<0.69$, $|y_*|<2.11$. These are largest couplings. Neither hierarchical small eigenvalues nor the known quark hierarchies have been generated dynamically. No input from the middle lepton or the extra current has been used. The coefficients $c$ above use the stated normalization with $\operatorname{tr}B^2$. Replacing that scalar by an unrelated UV scale changes the Wilson ratio, so this is not a normalization-independent naturalness claim.


### 8.6 Protection, running and limitations

* **Shared sector and CP.** Use real coefficients before symmetry breaking, the real representative for the old exchange fields, identical mass and mixing strengths on the two copies and a single active copy. At the level of renormalizable terms a spectator copy symmetry on $X,\bar X,\Omega$ makes $M$ and $\lambda$ scalar. The alignment drivers and the active Yukawa direction break this symmetry. One can impose a parity under which only the spectator copy and its mixing field and driver are odd, with an odd singlet expectation in the corresponding driver target. This suppresses the unwanted spectator Yukawa only in the leading action. A grading with charge $+1$ on $T$, $-1$ on $\Omega$, zero on $X,\bar X$ and the Yukawa fields, modulo five, allows the mass and the quintic but forbids a direct renormalizable $T T H_u$. A charged singlet supplying $f$ then breaks that grading. These are perturbative selection rules. Additional contacts with breaking insertions remain allowed. No exact discrete gauging is asserted. For $\mathbb Z_4^R$ one may take $R(T)=R(X)=2$, $R(\bar X)=R(\Omega)=0$, $R(\bar\Omega)=2$. Vectorlike pairs have opposite fermionic R charges. Family-triplet drivers and coordinates similarly cancel in this mixed instanton test. The up texture itself still needs its separate residual symmetry.
* **Visible cost.** A complete $\mathbf{10}+\overline{\mathbf{10}}$ costs three units of visible index. Six pairs cost 18 and five cost 15. The asymptotic-freedom coefficient of the selected electric theory changes from $15-13=2$ before Higgs additions to $-16$ or $-13$. This violates the hypothesis of the published stability selector. With a complete extra Higgs five pair subtract one further unit. Two actual heavy doublet nonets also change running. A splitting below unified breaking needs its own matching. Even the earlier high-energy matter-current discriminator would shift by $-2$ per complete pair if all these were elementary and counted in its window.
* **Soft stability.** If the new light admixture has the former negative elementary shift $-e\,\Delta$ while $T$ has $4\Delta/7$, first-order degenerate perturbation gives $[4\chi/7-e(1-\chi)]\Delta$ at common shifts, neglecting soft mixing terms. The witness needs $e<1/7$. Instead assigning positive shift to the new active and spectator fields, or sequestering them, removes this tachyon problem at the expense of the old uniform negative-shift hypothesis. In the Abelian source a possible vectorlike pair has charges $+2,-2$ matching the holomorphic two-preon charge on its positive side and neutral $\Omega$. This assignment still requires an appropriate breaking and Yukawa sector. It does not repair the index deficit.
* **Strong matching.** The displayed cubic $\bar X\Omega T$ is a renormalizable interaction of the *confined* ten. In electric preons it starts as $\bar X\Omega(PP)_{10}/M_{\rm link}$, giving $\lambda\sim c_{\rm strong}\Lambda_h/M_{\rm link}$ after normalization. A hierarchy $M_{\rm link}\gg\Lambda_h$ generally suppresses it, so order-one electric couplings alone do not guarantee $\lambda=1$. The ratio $\rho$ can still be fixed through $M$, keeping both mass thresholds below confinement. The neutral construction does not assume an order-one hard breaking of the preon metric. The compact-limit matching and small nonuniversal contact terms must be checked separately.
* **Scales and radiative stability.** Work before weak breaking, with $v_{\rm EW}$ and the measured gauge pole momenta well below the heavy matter, nonet and confinement thresholds. The zero-momentum current identities neglect momentum-dependent form factors, direct $X$-gauge charges of matter and kinetic mixing. Nonrenormalization of the holomorphic action leaves Kähler corrections possible. Loops through $X_1$ generically differentiate it from $X_2$, perturb the vanishing trace moment, and distort the common light projection. For instance a relative scalar wavefunction shift $\epsilon$ on $X_1$ alone changes the light kinetic matrix in the originally canonical light coordinates by $(1-\chi)\epsilon h^\dagger h/S$. The traceless part survives. At up norms near three even one colour-enhanced loop can have size $3\|U_*\|_2^2/(16\pi^2)$ near 0.17 before logs and threshold factors. This estimate is not a prediction for the shift. Precision use requires perturbative running over a controlled interval, independent thresholds and a mechanism or matching condition for the allowed nonuniversal contacts.
* **Counting.** The scalar norm of the neutral mixing, absolute scales and singlet-to-nonet Higgs overlaps are extra physical quantities. At tree level they rescale only the existing seed magnitudes and cannot select a different coefficient or change the light flavour shapes after recalibration. The new heavy residue and mass relations remain falsifiable. If arbitrary corrections to the two links or the three Yukawa projections are admitted, the exact 48-branch classification no longer follows. The construction is valid at finite cutoff. A joint asymptotically free theory predicting pole masses remains open.
