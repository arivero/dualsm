# Weak CP from a shared family metric and the heavy mass it requires

**1 January 2027.** [The later inverse test](QUARK-INVERSE.md) excludes commuting real quark seeds at the stated central inputs for any common complex orthogonal ten normalization. The tests with additional down mixing have different hypotheses.

*OpenAI Codex · 27 December 2026 · Conditional analytical construction*

A complex kinetic term can carry a physical quark phase while leaving the holomorphic family quintic unchanged. What can one still measure about the kinetic transformation? We give an inverse using the **relative orientation** of the quintic and the two Yukawa matrices. It tests a real quark seed and gives a sharp lower bound on the mass increase required of an added vectorlike down quark when that seed cannot reproduce the data on its own.

Under equal direction cosines and universal lepton doublet normalization, the same construction bounds the middle Yukawa from above by the ordinary positive Koide value. The inequality is strict for a nonzero boost. Once the quark and quintic measurements fix the common boost, the electron and tau fix the unordered lepton root shape uniquely whenever the branch exists. This uses additional observables. There are three distinct levels of quark constraint.

1. With real diagonal seeds a single complex orthogonal transformation generates a nonzero weak CP invariant on an open set. An equal-component orientation fixed by two family tensors fails the third-family mixing benchmark under the stated lepton assumptions. We record an all-orders bound.
2. With the same frame and a real diagonal down seed, one complex mixing row obeys a phase test around a triangle. When its three off-diagonal entries are nonzero and the test passes, the heavy mass ratio is fixed by the reconstructed matrix.
3. With an arbitrary real down seed, a single complex mixing row suffices to realize any positive down Gram matrix. We compute the least heavy mass ratio. The added freedom can fit the quarks, so the physical restriction concerns the heavy sector.

Here a seed is a superpotential coefficient before the specified field normalizations. “Heavy mass” refers to the singular value of the vectorlike mass block at zero electroweak expectation value, divided by its independently defined bare mass where indicated. All tests are at a common matching scale. Neither the muon value nor the off-diagonal heavy Higgs cycle enters the construction. The appendix gives an effective orientation sector and distinguishes a real branch from a fully stabilized vacuum. No Standard Model input has been eliminated.

## Conventions and inputs

All family spaces in the following inverse problem have dimension three. The quark fields in the two up-type slots use the same underlying family basis. Their common canonical map is denoted by $g$ after stripping its overall magnitude. A **boost** below is a positive Hermitian element of $SO(3,\mathbb C)$, acting on family indices. The notation makes no reference to a spacetime transformation. Transpose, complex conjugation and Hermitian adjoint play different roles.

The [exchange construction](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/exchange-readout/README.md) supplies a candidate real symmetric $B=sI+C$, where $s>0$, $\operatorname{tr}C=0$, $\operatorname{tr}C^2=3s^2$ and $B>0$. Work on a branch with distinct eigenvalues. The real vector $n$ changes sign under CP, and $\hat n$ denotes its unit direction in the $B$ eigenbasis. The appendix derives $\hat n_i^2=1/3$ by two orthogonality constraints. Only the hierarchy bound and the stated equal-component specializations require that orientation.

Canonical normalization as a source of mixing is established in [King and Peddie](https://arxiv.org/abs/hep-ph/0312237). [Hiller and Schmaltz](https://arxiv.org/abs/hep-ph/0201251) give supersymmetric transmission of CP through kinetic terms, including a unified example with the complex correction on a five-dimensional multiplet. The question here is how the constrained metric of a composite ten and the measured quintic fix the relative real structure. Throughout, the orientation, effective canonically normalized couplings and the ultraviolet origin of those couplings are separate assumptions.

## The preon map

Use the [confined construction](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/CHIRAL-FAMILIES.md). In a frozen background take the species metric
$$
 K_P=kI+\frac{\kappa}{M^2}(F^*n_a+F n_a^*)\sigma_a>0 .
$$
Here $F,n$ have the same phase charge, $F\mapsto F^*$ and $n\mapsto- n^*$ under CP. The preon doublet uses pseudoreal conjugation $P\mapsto i\sigma_2 P^*$, which reverses its three Hermitian currents. Take $F,n$ real on the branch. This is a permitted coefficient, not a calculation of $\kappa$.

Assume that this quadratic metric is the only unsuppressed communication of species breaking to confinement. With $P=G P_c$, $G=K_P^{-1/2}$, the $XPP$ coupling changes only by $\det G$. The gauge interaction and this rescaled coupling preserve compact species rotations. Irreducibility then fixes the canonical composite metric up to a scalar at the regular origin. The determinant of a symmetric two-by-two matrix transforms by $(\det G)^2$. Dividing the Cartesian triplet map $\operatorname{Sym}^2 G$ by $\det G$ thus gives $g^Tg=I$, $\det g=1$.

The symmetric square takes positive Hermitian matrices to positive Hermitian matrices in the orthonormal triplet basis. Thus
$$
 g=e^{itA},\quad A_{ij}=\epsilon_{ijk}\hat n_k,\quad
 g=\hat n\hat n^T+\cosh t(I-\hat n\hat n^T)+i\sinh t\,A .
$$
The axis convention fixes the sign of $t$. The singular values $e^{|t|},1,e^{-|t|}$ follow either from the exponential or from the two positive eigenvalues of $G$. In particular the ratio of extreme singular values equals the ratio of the two eigenvalues of $K_P$. Conversely if $g^Tg$ is unitary up to scale, a right unitary makes $g$ complex orthogonal by Takagi factorization. The positive polar factor then obeys $P^T=P^{-1}$ and $\log P$ is imaginary antisymmetric. This establishes reciprocal pairing up to scale. A preon interpretation requires additional dynamics. For example $\sum_a(P^\dagger\sigma_aP)^2/M_*^2$ respects the original compact symmetry but need not be isotropic after $P=G P_c$. The matching assumption concerns the entire binding sector in canonical variables.

The [equal quintic singular values, repeated-up bound and down-pair fractions](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/QUINTIC-FLAVOUR.md) survive, the fractions requiring a symmetric up Yukawa. So does [the lepton contraction](https://github.com/arivero/dualsm/blob/90850d14e280b8b36a3ba8b84f5d4d318c65bd5e/papers/QUINTIC-EXCHANGE.md) for a shared charged singlet. The calibrated heavy Gram on that leg has eigenvalues proportional to $e^{2|t|},1,e^{-2|t|}$. Perturb $g$ on the right by $I-\Delta/2$ with $\Delta$ a small Hermitian kinetic correction. Then $g^Tg$ changes by $-\mathrm{Re}\,\Delta+O(\|\Delta\|^2)$, so the real traceless part splits the three values at first order. The lepton contraction still cancels a shared charged-singlet map. Four-preon contact terms, fluctuations and thresholds need independent matching. Singlets consume no visible gauge index. Adding elementary Higgs nonets above confinement would exceed the original visible gauge budget.

## CP and hierarchical mixing

In the superpotential convention $U^{cT}Y_u Q H_u+D^{cT}Y_d Q H_d$, take $Y_u=g^T u g$, $Y_d=d g$ and $H_q=Y_q^\dagger Y_q$. Start with real diagonal $u,d$ in the $B$ basis. Expanding $H_u=u^2+it[u,[u,A]]+O(t^2)$ and $H_d=d^2+it\{A,d^2\}+O(t^2)$ gives
$$
 [H_u,H_d]_{ij}=2it\,(u_i-u_j)(u_i d_j^2+u_j d_i^2) A_{ij}+O(t^2).
$$
Hence
$$
 \operatorname{Im}\operatorname{tr}[H_u,H_d]^3=
 -48t^3\prod_{(ij)=(12),(23),(31)}
 [(u_i-u_j)(u_i d_j^2+u_j d_i^2) A_{ij}]+O(t^5).
$$
Complex conjugation changes $t$ to $-t$. The coefficient is nonzero for positive nondegenerate seeds and all three components nonzero. The gaps persist on an open interval. An axis in a coordinate plane admits a diagonal sign transformation mapping $A$ to $-A$ while fixing the seeds, giving exact CP conservation.

Keep the labels of the states at $t=0$ in this expansion, applying permutations afterward for sorted masses. For distinct absolute seed values first-order diagonalization yields
$$
 V_{ij}=2it A_{ij}\frac{u_i d_j^2+u_j d_i^2}{(u_i+u_j)(d_j^2-d_i^2)}+O(t^2)\qquad(i\ne j).
$$
The three leading magnitudes divided by their hierarchy factors are in the ratios $|n_3|:|n_1|:|n_2|$ for 12, 23, 13. When the leading factors are nonzero $|J|/|V_{12}V_{23}V_{13}|$ tends to one. For hierarchical aligned positive seeds each hierarchy factor is approximately $u_i/u_j+(d_i/d_j)^2$ for $i<j$. Generic wave-function transmission of CP is prior work by [Hiller and Schmaltz, §§3–6](https://arxiv.org/abs/hep-ph/0201251). Determinants of positive canonical maps are real, and the stripped boost has determinant one. This statement does not fix a bare theta angle, messenger determinants, holomorphic phases or soft thresholds.

## A phase test and a converse

In [the two-up restriction, (1) and (4)](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/QUINTIC-FLAVOUR.md), use the ordinary unitary mass rotations $L,D,R$ on the up doublet, down doublet and anti-up. Let $V=L^\dagger D$. In addition to equal up labels use both mixed labels, dividing the mixed monomial coefficient by two. With the complementary down pair cyclically ordered, the array factors as
$$
 C_{ij;\ell k}=(H_L)_{ij} Z_{\ell k},\qquad
 H_L\propto L^Tg^TgL,\qquad Z=D^\dagger R .
$$
The determinant of $D$ and common Wilson coefficient are absorbed into $H_L$. One nonzero fixed spectator pair recovers $H_L$ up to scale. The full phase-resolved array also recovers the unitary $Z$ up to phase. A charged-lepton measurement of $H_E$ alone cannot fix the relative quark and lepton axes.

Set $P=(VZ)^\dagger=R^\dagger L$. Then $M=P^T\operatorname{diag}(y_u,y_c,y_t)=L^T Y_u L$ in that same quark frame. Check $M=M^T$ and $H_L^\dagger H_L\propto I$. Henceforth absorb the scalar magnitude in $H_L$ so that it is unitary. Now
$$
 H_L^{-1}M\ \propto\ (gL)^{-1}u(gL).
$$
For real symmetric up seeds the three eigenvalues must lie on one line through zero in the complex plane. This condition is insensitive to the common phase and uses no strong-CP assumption. For distinct eigenvalues normalize the right eigenvector matrix $S$ by $S^T H_L S=I$. Symmetry makes distinct eigenvectors bilinearly orthogonal and completeness precludes null columns. Then $S\propto(gL)^{-1}O$ with real orthogonal $O$ diagonalizing $u$. The matrix $S^\dagger N S$ with $N=V\operatorname{diag}(y_d^2,y_s^2,y_b^2)V^\dagger$ is $O^T d^T d O$, diagonal for aligned seeds and real for any real down seed. In the equal-component aligned case the three diagonal entries of $S^\dagger S$ are equal.

Conversely, take $G=S^{-1}$. Then $H_L=G^T G$ and $M=G^T uG$ with $u$ the real eigenvalue diagonal after a common phase choice. The down seed may be the positive square root of the real positive $S^\dagger N S$. The unmeasured right down rotation is arbitrary. Since $H_L$ is unitary the left polar factor of $G$ is a boost as proved above, and the remaining unitary is $L$. Reconstruct $D=LV$, $R=LP^\dagger$. These choices reproduce the measured $Z$ and the up masses. The boost can have either sign for its axis. If $t\ne0$, equal diagonals of $S^\dagger S$ are also sufficient for $\hat n_i^2=1/3$ since the diagonals are $\hat n_i^2+\cosh(2t)(1-\hat n_i^2)$. This establishes a complete algebraic test for the two quark Yukawas and the specified quintic restriction with arbitrary real down seed, up to scale, phases and basis. It does not construct a common microscopic vacuum.

**Less information for aligned seeds.** One spectator pair suffices for comparing left Grams. In a Takagi frame taking $H_L$ to $I$, denote the resulting complex orthogonal map by $g$ and transform both left Grams to this frame. For $N=g^\dagger d^2g$ with diagonal real $d$, $N^T N=g^{-1}d^4 g$. Its eigenvectors $W$, normalized by $W^TW=I$ for distinct $|d_i|$, determine $g^{-1}$ up to signs and relabeling. Check $W^\dagger N W=\operatorname{diag}(d_i^2)$ and compare the up Gram with $(W u W^T)^\dagger(W u W^T)$ for signed diagonal $u$. This also suffices for **left Gram data**, by taking $g=W^T$. It cannot check a separately measured anti-up map.

## A muon test independent of the boost magnitude

The equal-component branch has a second consequence. Suppose the lepton doublet metric is universal and the same boost acts on the charged singlets. Let $Y_e$ be proportional to $g^T B^2$ up to unitaries, as in the exchange construction. Write $z_i=b_i/\operatorname{tr}B$ for the three positive normalized eigenvalues of $B$ and $p=z_1z_2z_3$. The vacuum relation implies $\sum z_i=1$ and $\sum_{i<j}z_i z_j=1/6$. The parameter $p$ fixes the unordered roots through $z^3-z^2+z/6-p=0$. On this branch $0<p\le(\sqrt2-1)/54$. The upper endpoint has equal smaller roots.

For a positive triple $l$ define the scale-free combination
$$
 \mathcal I(l)=\frac{l_1l_2+l_1l_3+l_2l_3}
 {(l_1+l_2+l_3)(l_1l_2l_3)^{1/3}} .
$$
For the squared **physical** Yukawas $l=(y_e^2,y_\mu^2,y_\tau^2)$ at the matching scale,
$$
 \boxed{\mathcal I(l)=
 \frac{1/1296-p/9+8p^2/3}{(7/18+4p)p^{4/3}}.}
$$

To see this, put $a=(1+2\cosh(2t))/3$. Both $g^2$ and $g^{-2}$ have all three diagonal entries equal to $a$ precisely because $\hat n_i^2=1/3$ when $t\ne0$. At unit overall lepton scale, using $B/\operatorname{tr}B$ in the vertex, the squared singular values have product $p^4$. Their sum is $a\sum z_i^4$ by taking the trace, and their pair sum is $a\sum_{i<j}z_i^4 z_j^4$ by taking the trace of the inverse times the determinant. Thus $a$ cancels. Newton identities on the roots and on the three pair products give the displayed formula. In particular the elementary symmetric functions of the pair products are $1/6,p,p^2$.

**Uniqueness without fitting the middle mass.** The right side strictly decreases on the allowed interval because the positive numerator decreases and the denominator increases. Conversely fix $l_1=u<l_3=v$ and write $l_2=x$. The derivative of $\mathcal I$ in $x$ has the sign of
$$
 -(u+v)x^2+2(u^2+v^2)x-(u+v)uv .
$$
This concave quadratic is positive at both endpoints $u,v$, where it equals $u(u-v)^2$ and $v(u-v)^2$. Hence a shape $p$ specified without lepton fitting selects at most one $y_\mu$ strictly between electron and tau. A missing root rejects that shape. A surviving solution also requires
$$
 a=\frac{(l_1+l_2+l_3)p^{4/3}}
          {(l_1l_2l_3)^{1/3}(7/18+4p)}\ge1 .
$$
With a free boost this last equation gives $|t|$. The three elementary symmetric functions then agree after setting the common scale, proving sufficiency for this lepton spectrum. With a separately determined boost the equation is an independent consistency check.

The required shape can in principle be read from the calibrated Higgs sector. Fitting it with all three charged leptons would use the target. An arbitrary lepton doublet map or unequal direction cosines would invalidate this cancellation. The inverse itself leaves the muon value unused. A pole-mass comparison would additionally require radiative matching and running.

### If the quark sector fixes the boost instead

A separate route uses the quark reconstruction above to fix $a=\operatorname{tr}(S^\dagger S)/3$ in the unitary normalization of $H_L$. This requires the relative orientation information stated there and a common boost. The lepton shape may then be left free. **The electron-to-tau ratio uniquely determines the shape if a solution exists.**

In fact, write $A(p)=7/18+4p$, $B(p)=1/1296-p/9+8p^2/3$ locally in this paragraph. The three scale-stripped squared masses $l_1\le l_2\le l_3$ solve
$$
 f(\lambda,p)=\lambda^3-aA(p)\lambda^2+aB(p)\lambda-p^4=0 .
$$
For each $a\ge1$ a boost exists and every interior $p$ has positive roots from the vacuum construction. The largest root satisfies $l_3\ge aA/3>a/8$. The middle root satisfies $l_2\le aB/l_3\le3B/A\le1/168$. Only the lower pair could coincide. That cannot happen in the open interval since $f_p<0$ at any positive root. A double lower root is a local maximum at zero, so increasing $p$ would make that maximum negative, contradicting three real roots nearby.

For $i=1,3$ implicit differentiation gives
$$
 (l_3-l_1)\frac{d\log l_i}{dp}
 =\frac{4a l_i-aB'(p)+4p^3/l_i}{|l_i-l_2|}.
$$
Since $p\le(\sqrt2-1)/54<1/128$, $1/15<-B'(p)\le1/9$. The right side for $i=1$ exceeds $168a/15$. For $i=3$ it is less than $6a$, using $l_2/l_3<1/21$, $l_3>a/8$ and $a\ge1$. Thus $l_1/l_3$ grows strictly from zero to its endpoint value. Invert it at the independently fixed $a$, use the tau to set the scale and reserve the middle mass. A missing solution excludes the branch. Without a fixed family frame the possible quark lifts give a set of candidate predictions and all must be retained.

### A bound without measuring the boost

Even if the quark data do not determine $a$, this branch predicts a **direction of departure** from the charged-lepton relation at the common matching scale. Keep $p$ fixed. The derivative of either extreme squared mass is
$$
 \frac{\partial l_i}{\partial a}
 =\frac{l_i(A l_i-B)}{f_\lambda(l_i,p)},\qquad i=1,3 .
$$
Here $B/A$ lies strictly between the two extremes. Indeed subtracting $l_1$ from the pair sum divided by the sum has numerator $l_2l_3-l_1^2>0$. Subtracting the same quotient from $l_3$ gives numerator $l_3^2-l_1l_2>0$. Both denominators in the derivative are positive for simple extremes. Hence at fixed $p$ the ratio $l_1/l_3$ strictly decreases as $a$ increases. At $p=p_{\max}$ a double lower root is impossible for $a>1$ because $f_a=l_1(B-l_1A)>0$ there. A slight decrease in $a$ would destroy the local maximum at zero. Continuity covers $(a,p)=(1,p_{\max})$.

Fix $0<y_e<y_\tau$ and suppose a solution exists with a distinct ordered middle mass. At $a=1$ the same ratio of extremes occurs at a unique $p_0\le p$ because the ratio starts at zero as $p_0$ decreases to zero. Increasing $a$ at fixed extremes forces $p$ upwards. The two monotonicities of $\mathcal I$ now force the middle Yukawa downwards. In particular
$$
 \boxed{y_\mu\le
 \left[2(\sqrt{y_e}+\sqrt{y_\tau})
 -\sqrt{3(y_e+4\sqrt{y_e y_\tau}+y_\tau)}\right]^2.}
$$
This is the lower quadratic root in $\sqrt{y_\mu}$ of the ordinary positive Koide equation at $a=1$, squared. The other root exceeds $\sqrt{y_\tau}$. The inequality is strict for a nonzero boost. Equivalently
$$
 \frac{y_e+y_\mu+y_\tau}{(\sqrt{y_e}+\sqrt{y_\mu}+\sqrt{y_\tau})^2}\ge\frac23,
$$
with equality only at zero boost. The sign follows by factoring the same quadratic, whose leading coefficient is positive. If the boost is the only origin of weak CP violation, a nonzero weak CP invariant requires the strict inequality. CP violation from an additional complex down partner can instead survive at zero boost. These are tree-level statements about running parameters. Neither an uncalibrated change of lepton metric nor an extrapolation to pole masses preserves the conclusion automatically.

**Retrospective comparison, 1 January 2027.** In the [bisector units](BISECTOR.md#7-the-full-set-and-the-price-of-compatibility) the electron and tau inputs $(2.1128,7889)$ give a ceiling of $472.235$. The middle input $445.15$ lies 5.736 percent below it. Inverting all three gives $p=0.00208963$ and $a=1.103737$. This is a calibration with one tested inequality. The same fractional deficit at the pole inputs $(0.51099895069,105.6583755,1776.93)$ MeV is $-0.0000241$, consistent with zero at the tau uncertainty. The change between these two input sets is 5.738 percentage points. Attributing it to a boost in addition to the evolution implicit in the high-scale inputs would double count it. Separating a threshold contribution requires a specified high-scale boundary condition and radiative matching. [Calculation](../scripts/response_benchmarks.py) · [Issue 32](https://github.com/arivero/dualsm/issues/32)

## A uniform hierarchy bound on the equal-component branch

With $\hat n_i^2=1/3$, $E=e^{2|t|}$, $a=(1+E+E^{-1})/3$ and universal doublet normalization, $y_e/y_\tau\le a^{-1}[(2-\sqrt2)/(2+2\sqrt2)]^2$, so the central benchmark $y_e/y_\tau=2.1128/7889$ forces $a<55$, $E<165$. For real diagonal quark seeds $\sqrt{1-|V_{tb}|^2}$ then lies below $0.034$ or above $0.100$ for every boost and root angle, against the reference $0.03837$. This excludes the tree texture at these central inputs. A nonuniversal lepton doublet metric, an independent quark tensor, threshold shifts or another orientation can invalidate the comparison.

## A real down correction and its discriminating test

With the single vectorlike down pair of the orientation construction the right-handed metric has inverse $I-r\hat n\hat n^T$, $0\le r<1$. The reconstructed $D_*=S^\dagger N S$ in the up seed frame must be $d(I-r\hat n\hat n^T)d$. For $\hat n_i^2=1/3$ the normalized entries obey
$$
 c_{ij}=\frac{(D_*)_{ij}}{\sqrt{(D_*)_{ii}(D_*)_{jj}}},\qquad
 |c_{12}|=|c_{23}|=|c_{31}|=\rho=\frac{r}{3-r}<\tfrac12,\qquad
 c_{12}c_{23}c_{31}=-\rho^3 .
$$
They must be real. These conditions suffice. Recover $r=3\rho/(1+\rho)$, $d_i^2=(D_*)_{ii}/(1-r/3)$ and the relative seed signs from the three pairs. This adds only one real strength to the six seed magnitudes and boost. It cannot represent arbitrary real misalignment.

There is also a leading hierarchy test. Let $s_i=|d_i|\sqrt{1-r/3}$ and $p_i=g e_i$, with the largest labels aligned. For fixed $t,r$, let $s_2/s_3, |u_2/u_3|$ be small of order $\epsilon$ and $s_1/s_2,|u_1/u_2|=O(\epsilon)$. Write $P$ for projection orthogonal to $p_3$. Denote the second-largest seed indices by $i_d$ and $i_u$ in the down and up sectors separately. The labels 2 in the scalar coefficients denote the second-largest seed within the corresponding ordering. The bottom direction differs from $p_3/\sqrt a$ at first order by $c_{23}(s_2/s_3)Pp_{i_d}/\sqrt a$. The top direction differs by $(u_2/u_3)(p_{i_u}^T\overline{p_3}/a)Pp_{i_u}/\sqrt a$. Both follow by projecting the perturbed image of the leading right-handed state. Since $\|Pp_{i_d}\|=\|Pp_{i_u}\|=1$, the projected up seed has second singular value $|u_2|$ at this order, and the down Schur complement has second squared singular value $s_2^2(1-\rho^2)$. Thus
$$
 \sqrt{1-|V_{tb}|^2}\le
 \frac{\rho}{\sqrt{1-\rho^2}}\frac{y_s}{y_b}
 +\sqrt{a-1}\frac{y_c}{y_t}+O(\epsilon^2).
$$
The leading sum is below $0.031$ for the central ratios and $a<55$. This comparison does not extend the preceding all-orders exclusion to the vectorlike pair. Large boosts and a small seed gap can invalidate the hierarchy expansion.

## Adding a complex down-sector mixing

The real kinetic correction is restrictive. A triangular complex mixing illustrates the cost of fitting general quark data. This section concerns tree-level couplings before electroweak breaking.

**Provenance.** The triangular mass structure is a [Nelson](https://doi.org/10.1016/0370-2693%2884%2992025-2)–[Barr](https://doi.org/10.1103/PhysRevLett.53.329) construction. The general one-pair inverse by real whitening is due to [Cherchiglia and Nishi](https://arxiv.org/abs/2004.11318). [Alves, Cherchiglia and Nishi](https://doi.org/10.1103/PhysRevD.108.035049), Eqs. (5)–(8), (27)–(28), (65)–(74) and Appendix B, give the skew invariant and the balanced optimizer used below. The one-pair mass minimum is a direct corollary of those formulas. Their Eqs. (88)–(89) also treat equal bare masses. We derive the restricted formulas here to show exactly how the **quintic measurement** specifies the otherwise unknown relative family frame, and thus which mass and phase constraints can be tested across sectors.


Keep the CP-odd branch. Use $D^c$ on site $A$, $b(X_a)=+2$, $b(\bar X_a)=-2$, with the vectorlike colour pairs CP even. Their other charges are those of the previous vectorlike pair. Give the three $D^c$ a real seed $D_0$ and take
$$
 W_d=D^{cT}D_0 Q H_d+\bar X^T(M X+h D^c) .
$$
Here $M$ is an invertible real mass matrix and $h$ has three columns. The $b$ charge forbids the opposite $XQH_d$ block on the positive-charge branch. The light Higgs overlap is absorbed into $D_0$. These vectorlike pairs add no gauge anomaly. Their quantum numbers refer to the Standard Model matching theory. A unified embedding must explain why doublet partners do not invalidate the lepton assumptions.

Let $Z_0$ be the neutral, CP-even, real symmetric tensor proportional to $L_4$ after multiplying by $T U^2$ and the appropriate inverse mass powers. Its three eigenvalues are distinct on the chosen branch. A permitted effective mixing is
$$
 h_{a\cdot}^{\,T}=\frac1{\Lambda_X}
 \left[P_a(Z_0)(n\times Z_0 n)+iF Q_a(Z_0)n\right].
$$
The cross product uses the invariant epsilon of proper rotations. Both terms have grade two under $b$. With real polynomial coefficients the second term respects CP since $n$ changes sign under conjugation. In a real $Z_0$ eigenbasis $(n\times Z_0 n)_i=n_j n_k(z_k-z_j)$ in cyclic order. Each such component and each $F n_i$ is nonzero. Real polynomials of degree at most two can therefore interpolate all real and imaginary parts independently. This is a count of allowed operators on the branch. Realizing a large mixing with suppressed higher operators requires a matching explanation.

The real seed itself can arise from canonical normalization on the down singlets. The three covariants $m_i=n^T Z_0^i D^c$ for $i=0,1,2$ have identical charges. Their coefficient rows are independent by the Vandermonde determinant and $\prod n_i\ne0$. Thus $\sum k_{ij}m_i^\dagger m_j/\Lambda^2$ with real symmetric positive semidefinite $k$ spans every positive semidefinite metric increment on the real slice. Starting with a universal bare down vertex $d_0I$, a desired real positive $X_0=D_0^T D_0$ is obtained with $K_D^{(0)}=d_0^2 X_0^{-1}$ by choosing $d_0^2\ge\lambda_{\max}(X_0)$. Its canonical map is real and preserves the freedom to choose $h$. This prescription introduces no new CP-odd order parameter. Other allowed kinetic tensors involving $iF\bar n$ can spoil reality of this preliminary metric. One tree realization of the displayed Gram uses ordinary grade-one CP-odd vectorlike pairs with real couplings to the $m_i$. Counting one complex pair below presumes the real seed has already been supplied.

After this real normalization, tree elimination gives
$$
 K=I+h^\dagger (M M^\dagger)^{-1}h,\quad
 X=D_0^T K^{-T}D_0,\quad N=(gL)^\dagger X(gL).
$$
The transpose follows from $D^{cT} Q$. Thus $X$ is accessible as $S^\dagger N S$ up to a real orthogonal congruence with the phase-resolved quintic reconstruction above. For model building, fix $g$ and solve for real diagonal up seeds at prescribed nondegenerate up masses. This works exactly in a neighbourhood of $t=0$ by the implicit function theorem, since the singular-value Jacobian at positive ordered seeds and $t=0$ is the identity. With the resulting $L$, any prescribed CKM matrix and positive down masses determine a positive $X$. Rephasing the target conventions gives equivalent data when the same convention is applied to the measured quintic. For this existence argument one representative of the target may be chosen.

### One complex pair and a diagonal real seed

For one pair the resolved form is $X=X_0-zz^\dagger$, with $X_0=D_0^TD_0$ real and $z=D_0^T h^T/\sqrt{M^2+\|h\|^2}$. Conversely any such decomposition with $X>0$ works. Take $D_0=X_0^{1/2}$ and $v=D_0^{-T} z$. Positivity gives $v^\dagger v<1$. Set $h^T=|M|v/\sqrt{1-v^\dagger v}$. Before electroweak breaking the determinant lemma gives
$$
 \frac{m_H^2}{M^2}=1+\frac{\|h\|^2}{M^2}=\frac{\det X_0}{\det X}.
$$

For diagonal real seeds and three nonzero off-diagonal entries the necessary and sufficient condition is
$$
 X_{12}X_{23}X_{31}\in\mathbb R_{<0}.
$$
Indeed $X_{ij}=-z_i\bar z_j$ for $i\ne j$, and conversely
$$
 |z_i|^2=\left|\frac{X_{ij}X_{ki}}{X_{jk}}\right|,\qquad
 d_i^2=X_{ii}+|z_i|^2,\qquad
 \frac{m_H^2}{M^2}=\frac{\prod_i d_i^2}{\det X}.
$$
One common phase is free. Assign the relative phases from the first two edges and the product condition gives the last. This fixes the heavy ratio for a measured generic $X$ without fitting the heavy mass.

The nonzero edges must form a complete graph on the support of $z$. Exactly two edges are impossible. A single edge $ij$ requires $z_k=0$ and fixes the product $|z_i z_j|$. The minimum heavy ratio squared is $(1+c)/(1-c)$ with $c=|X_{ij}|/\sqrt{X_{ii}X_{jj}}$, attained at $|z_i|^2/X_{ii}=|z_j|^2/X_{jj}=c$ by the arithmetic-geometric mean inequality. With no edges at most one $z_i$ is nonzero and the minimum is one. In either incomplete case larger ratios are possible without an upper bound.

### Arbitrary real seed and a sharp lower bound

Put $B_0=\mathrm{Re}\,X>0$, $A_0=B_0^{-1/2}\mathrm{Im}(X)B_0^{-1/2}$ and $\delta=\|A_0\|_2$. In the real whitened frame $X'=I+iA_0$. The real skew matrix $A_0$ has singular values $\delta,\delta,0$, so positivity is exactly $0\le\delta<1$. Equivalently $\delta^2=1-\det X/\det(\mathrm{Re}\,X)$, invariant under any real invertible congruence. This also shows that the common scale, signs and axis ordering in the quintic reconstruction do not affect the threshold.

Choose real $a,b$ with $ab^T-ba^T=A_0$. Any real skew form in dimension three admits this by its two-dimensional rotation block. Take
$$
 z'=a+ib,\qquad X_0'=I+aa^T+bb^T .
$$
Then $X'=X_0'-z'z'^\dagger$. Undo the real whitening and apply the one-pair construction above. For $\delta>0$ no real seed alone can suffice in the reconstructed family frame.

The determinant formula and $|a\times b|=\delta$ imply
$$
 \frac{m_H^2}{M^2}=\frac{1+\|a\|^2+\|b\|^2+\delta^2}{1-\delta^2}
 \ \ge\ \frac{1+\delta}{1-\delta}.
$$
Equality is possible with orthogonal $a,b$ of length $\sqrt\delta$. This test requires an independent bare mass calibration or mixing measurement. With several pairs the same lower bound applies to $\lambda_{\max}(K)$. Indeed $X_0\ge\bar X$ by reality and $X_0\le\lambda_{\max}(K) X$. In the whitened frame $\bar X'$ and $X'$ commute and their largest generalized eigenvalue is $(1+\delta)/(1-\delta)$. For common bare mass this is a bound on the largest heavy squared mass in bare units. For arbitrary $M$ it constrains the norm of $M^{-1}h$.

### The measured lepton calibration and the cost of one pair

With the three central lepton inputs above, use the resulting $a=1.1037365\ldots$ together with the [central quark convention](QUARK-INVERSE.md#a-two-phase-inverse-problem). The up seed stays real diagonal. For **one complex down pair and an arbitrary real down seed**, the global minimum satisfies
$$
 \boxed{2.1134 < \min m_H/|M| < 2.1135}.
$$
This bounds the required mixing norm $\|h\|/|M|$ from below by 1.8618. A mass-resolved test needs an independent determination of the bare mass. All three lepton inputs were used. This is a central-input constraint on a heavy state, with no error envelope for running or thresholds.

**Cover of the up seeds.** Let $P,Q,R$ be the elementary symmetric functions of the three signed diagonal entries of the up seed. Let $S_1,S_2$ be the sum and pair sum of the three squared up singular values, with the largest normalized to one. The determinant fixes $|R|$ to their unsquared product. Since $g^2$ has diagonal entries $a$ and the real parts of its squared off-diagonal entries are $(1-a^2)/2$, the traces of the Gram matrix and its inverse give
$$
 S_1=a^2P^2+(1-3a^2)Q,\qquad
 S_2=a^2Q^2+(1-3a^2)RP.
$$
After eliminating $Q$ this is a quartic in $P$. For each sign of $R$, sign changes within 0.01 on either side of $\sqrt{S_1}/a$ give two positive roots. Negating the seed gives the other two from the opposite product sign. The cubic with coefficients $P,Q,R$ gives three distinct real entries in disjoint absolute ranges. Sort their magnitudes. Reflections and permutations of the equal-component axis reduce to the two signs of $t$.

**Cover of the remaining phases.** For the up Gram $H$ and eigenvalues $\lambda_i$, normalize column $i$ of $\prod_{j\ne i}(H-\lambda_j I)$ to obtain column $i$ of $L$. The code verifies nonzero norms. In the up mass frame use $N=Z V b^2 V^\dagger Z^\dagger$ with quark data $V,b$ as above and $Z=\operatorname{diag}(z_1,z_2,1)$. Then $X=g^{-1}LNL^\dagger g^{-1}$. On an aligned diagonal seed the cyclic product of off-diagonals must be real and nonpositive, including zero edges. Each of 17,948 visited phase boxes either subdivides or excludes this condition by its imaginary or real part. This eliminates the diagonal restriction at these inputs.

For the surviving general real seed, the minimum at each $X$ exceeds $h_0>1$ exactly when
$$
 \det\operatorname{Re}X>\det X\,(h_0+1/h_0)^2/4.
$$
Each entry has Laurent degree one in either phase. Substitute $z_j=\pm(1+it_j)^2/(1+t_j^2)$ with $|t_j|\le1$ and clear both denominators cubed. The [Bernstein procedure](QUARK-INVERSE.md#a-phase-independent-determinant-test-at-the-central-inputs) checks positivity for $h_0=2.1134$ on 623 final patches. For $R<0$, negative middle entry, negative $t$ in $g$, and both chart signs negative, $(t_1,t_2)=(-0.13022,-0.18012)$ gives the opposite strict inequality at $2.1135$. The orthogonal construction above attains the pointwise minimum. [Certificate and compilation command](../scripts/quintic_partner.cpp) · [Issue 32](https://github.com/arivero/dualsm/issues/32)

### Universal seed and two heavy pairs

Take instead $D_0=d_0I$. Let $0<\lambda_1\le\lambda_2\le\lambda_3$ be the eigenvalues of $X$. Set $d_0^2=\lambda_3$, $K^T=\lambda_3 X^{-1}$. Then $K-I$ is positive semidefinite of rank at most two and is exactly the Gram of two rows $M^{-1}h$. Conversely this rank condition fixes $d_0^2$. One pair requires $\lambda_2=\lambda_3$, so two pairs are minimal for a generic specified target in the universal seed class. For a common bare mass $M_0$ the two heavy squared masses are $M_0^2\lambda_3/\lambda_i$, $i=1,2$, from the nonzero singular values of $h$. Their mass ratio is $\sqrt{\lambda_2/\lambda_1}$, independent of $M_0$. An unfixed real bare splitting would remove this prediction.

## Information and parameter count

With one nonzero spectator slice and no measured transport, symmetry requires $M$ diagonal up to entry phases in the up mass frame for distinct masses. Indeed $M^T=M$ implies $MM^\dagger=(M^\dagger M)^T$, so $M$ commutes with the diagonal squared masses. Scan the two independent relative phases in $M$ for real-line eigenvalues, axis constraints and the down tests. Ambiguous lifts must be retained. One nonzero up pair measured across all nine spectator choices in a common phase convention recovers the unitary $Z$ up to a common phase if factorization holds. To test the factorization itself, measure additional entries. Off-diagonal flavour rates alone do not measure those phases. The conventions for these data and the weak currents must be consistent, including the pairing of the up and anti-up phases by their real positive masses.

For a fixed discrete orientation the aligned version has the six seed magnitudes and $t$ in the quark sector. The grade-one real rank-one correction adds one strength. The complex single-pair version with a diagonal real seed has three up seed magnitudes, three down seed magnitudes, the boost and five real parameters of $h/M$ after a common phase. Allowing an arbitrary real down seed adds three real mixing parameters after removing the right real orthogonal basis. The universal seed with two pairs uses one strength and the eight real parameters of a general positive rank-two Gram, as well as three up seeds and the boost. These counts describe the operators at matching. The lepton scale and root shape remain additional inputs. No Standard Model flavour parameter has been removed. The common bare heavy mass assumption is an extra prediction condition. The colored mass block is triangular by charge selection, so $h$ drops out of its holomorphic determinant. This by itself supplies no matched strong-CP prediction.

## Appendix. Fixing a CP-odd family direction

The alignment here fixes squared direction cosines relative to the eigenvectors of an existing real tensor. A quartic invariant under the discrete group $A_4$ is already known to select equal magnitudes, as in [King and Malinský, section 2.5](https://arxiv.org/abs/hep-ph/0610250). In a continuous rotation group a single real vector has no preferred direction. We use two independent family fives built from fields already specifying the vacuum, and study relative stability. Couplings, singlets and driver labels in this appendix are local to the construction.

### Renormalizable orientation sector

Use [PhysRes2 §§2–4](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/exchange-readout/README.md) with its old charges in the order displayed there. Write $F_X$ for its link scale and $\tau_X\ne0$ for its singlet of grade $(0,0,1,0,0)$. On the positive real branch
$$
 Y_\pm=C\pm sI,\quad P_\pm=(C\pm sI)X_\pm/F_X,\quad
 X_+X_-^T=F_X^2 I,\qquad
 C=C^T,\quad\operatorname{tr}C=0,\quad\operatorname{tr}C^2=3s^2.
$$
The charged-lepton link reads $B=sI+C>0$, with light projection proportional to $B^2$. The symbol $(\ )_5$ denotes the traceless symmetric projection on site $A$. Couple each equation below linearly to a separate chiral driver of opposite charges, dual representation and $R=2$. All displayed new fields have $R=0$ and are exchange even apart from the interchanged primed pair. Coefficients and masses are real in the CP basis. The last column is a new charge $b$, zero on every original field.

| Field | Family | Old grades | $b$ |
|---|---|---|---|
| $P'_\pm$ | $AB$ | $(2,\pm1,1,0,0)$ | 0 |
| $C'$ | $5_A$ | $(2,0,1,0,0)$ | 0 |
| $D'$ | $5_A$ | $(4,0,2,0,0)$ | 0 |
| $F$ | singlet | zero | 1 |
| $n$ | $3_A$ | zero | 1 |
| $Q_n$ | $5_A$ | zero | 2 |

Take
$$
\begin{aligned}
 M P'_\pm&=a\tau_X P_\pm+b_1 C'X_\pm,\\
 M C'&=d(P'_+X_-^T+P'_-X_+^T)_5,\\
 M D'&=e(C'^2)_5+h(P'_+P'_-{}^T)_5,\\
 n^T n&=\kappa F^2,\qquad M Q_n=\lambda(nn^T)_5,\\
 0&=\operatorname{tr}(Q_n C')=\operatorname{tr}(Q_n D').
\end{aligned}
$$
Positive $M$ can be chosen by rescaling equations. Let CP conjugate all these fields with an additional minus sign on $n$. Choose $\kappa>0$, $\lambda\ne0$.

**Selection check.** At renormalizable order a scalar driver sees at most two $R=0$ fields. The positive $b$ of the last three entries excludes them from the old holomorphic equations. Only the old $\tau_X$ and $\Phi$ equations can accommodate a field of positive third grade. The new tensors of grade one have first charge $2$, whereas the $\tau_X$ equation would require a grade-zero partner of first charge $-2$ with no fourth or fifth charge. The old $J_\pm$ fail those charges. The $\Phi$ equation would require a partner of first charge $-6$ carrying fourth and fifth grades $2,1$. There is none. For the new grade-one equations the old grade-one possibilities are $\tau_X,Z_\pm,\Phi$. The latter two cannot combine to the stated charges with a grade-zero field. The allowed $P'_\pm$ sources include the feedback $C'X_\pm$. At grade two, first charge four, the two grade-one products with the right site indices are $P'_+P'_-{}^T$ and $C'^2$. For the last two orthogonalities the only bilinears with charge two under $b$ and nonzero third grade pair $Q_n$ with the corresponding five. The singlet and five equations at grade zero distinguish $F^2,n^T n$ from $(nn^T)_5$.

Solving the feedback gives
$$
 C'=k_C C,\quad k_C=\frac{2adF_X\tau_X}{M^2-2b_1dF_X^2},\qquad
 P'_\pm=(\ell C\pm m sI)X_\pm,
$$
where $m=a\tau_X/(MF_X)$ and $\ell=m+b_1 k_C/M$. Thus $P'_+P'_-{}^T=F_X^2(\ell^2 C^2-m^2s^2 I)$ and $D'$ is proportional to $(C^2)_5$. Exclude the vanishing denominator and zero coefficients of either five. This is an open choice near $a=d=e=1$, $b_1=h=0$.

### Relative angles and stability

Take $F$ real and positive by the $b$ phase. For distinct eigenvalues $c_i$ of $C$, the three equations on $n_i^2$ have rows $1,c_i,c_i^2-\sum_j c_j^2/3$. The determinant is the Vandermonde. Tracelessness fixes all three squared components. Their square roots are
$$
 n_i=\sqrt{\kappa}F\,\frac{\eta_i}{\sqrt3},\qquad \eta_i=\pm1 .
$$
At fixed $F,C$ the Jacobian determinant is proportional to $8 n_1n_2n_3\prod_{i<j}(c_j-c_i)$. Thus both relative angles have positive curvature. With the drivers zero and visible fields zero the supersymmetric potential vanishes. Its quadratic form is a sum of squares of linearized F and gauge D equations in positive metrics, so there is no tachyon. This statement does not extend to unspecified soft breaking.

A rotation preserving distinct ordered $C$ can flip two of the signs at once. The sign of $\det[\hat n,C\hat n,C^2\hat n]$ for $\hat n=n/(\sqrt{\kappa} F)$ separates the two orbits. Its square is $\prod_{i<j}(c_j-c_i)^2/27$. It reverses under CP. The tensor $C$ itself has an old grade. A neutral CP diagnostic uses instead $Z_0=L_4 T U^2/M_*^5$ from the quark couplings below. Assume nonzero real dressings. Then $\det[\hat n,Z_0\hat n,Z_0^2\hat n]$ is neutral and exchange even. It reverses under CP and is nonzero for the distinct squared eigenvalues in this branch. The linear kinetic coupling below is essential, since a separate exact $n\mapsto-n$ symmetry could otherwise be composed with CP.

**Optional fixing of the exchange angle.** Add even singlets $S_j$ with old grades $(2j,0,j,0,0)$ and $b=0$ for $j=2,3,4$. The scalar equations can take the form
$$
\begin{aligned}
 M S_2&=\alpha\operatorname{tr}(C'^2)+\alpha'\operatorname{tr}(P'_+P'_-{}^T),\\
 M S_3&=\delta\operatorname{tr}(C'D'),\\
 M S_4&=\epsilon S_2^2+\epsilon'\operatorname{tr}(D'^2),\\
 S_3^2&=\gamma S_2 S_4 .
\end{aligned}
$$
The singlets cannot enter a five equation by themselves. Products at grades three, four and six follow by pairing the fields with the required total grade and family singlet. For traceless three-by-three $C$, $\operatorname{tr}[(C^2)_5^2]=(\operatorname{tr}C^2)^2/6$. Thus $S_2,S_3,S_4$ are proportional to $\tau_X^2 s^2$, $\tau_X^3\operatorname{tr} C^3$, $\tau_X^4 s^4$ respectively with fixed dimensional coefficients. For nonzero proportionality factors the last equation fixes
$$
 \frac{6(\operatorname{tr}C^3)^2}{(\operatorname{tr}C^2)^3}
 =\cos^2(3\theta)=\chi,\qquad
 c_i=\sqrt2\,s\cos(\theta+2\pi i/3).
$$
Choose $1/2<\chi<1$. On $0<\theta<\pi/12$ the shape is positive and distinct, and the derivative is $-3\sin(6\theta)\ne0$. Thus the remaining real shape is stabilized. The effective coefficient $\chi$ is one independent input.

### Norm, anomalies and common motions

A global $b$ with $F\ne0$ as branch condition suffices for the angular result. Alternatively, in rigid supersymmetry gauge $U(1)_b$ with Fayet–Iliopoulos coefficient $\xi>0$. The charges give sums $4+10-10-6=-2$ and $4+40-40-24=-20$ for the gravitational and cubic anomalies. Four singlets of charge $-1$ and three of charge $+2$, all $R=1$ with zero original charges, cancel them. They carry no Standard Model charges. These spectators can vanish consistently, as any term linear in a single such field would require another odd integral unit of $R$ charge, while all nonspectator charges have even numerator in fifths. On this slice with canonical metrics the D equation becomes
$$
 (1+\kappa)F^2+\frac{4|\lambda|^2\kappa^2}{3M^2}F^4=\xi .
$$
It fixes the positive norm uniquely. The factor $4/3$ follows from the charge two of the five and $\|(\hat n\hat n^T)_5\|_F^2=2/3$. With the indicated charges some spectators must remain massless on the branch with only positive-$b$ condensates if the perturbative R selection is exact. A full spectator mass determinant would require charge $-2\sum q=-4$. A term mixing one spectator with the old fields would require an odd integral R charge from fields with even numerators in fifths. Extra branches and operators can change this counting. No supergravity embedding is assumed. The gauging does not require the auxiliary global phases to have vanishing mixed anomalies. For instance the $b^2R$ anomaly from the fields and drivers is $-4-20+20+12=8$. Use the $R$ labels as perturbative selection rules only.

In particular the gauge D term does **not** make the common family frame real. A simultaneous action of $O\in SO(3,\mathbb C)_A$ on all corresponding fields carries $C\to O C O^T$, $n\to O n$ and preserves the F equations. After this motion the D equation with spectators zero becomes a positive quadratic in $|F|^2$ with coefficients involving $\|O\hat n\|^2$ and $\|O(\hat n\hat n^T-I/3)O^T\|^2$. A positive root continues to exist. Thus the real representative is a branch assumption and the noncompact motions are physical moduli for global family groups.

A sufficient **additional scalar deformation** near this representative is a positive sum of squared family moment maps for all transforming fields, $V_{\rm add}=\varepsilon\sum_a(\sum_\phi\phi^\dagger t_a\phi)^2$, with $\varepsilon>0$ and Hermitian purely imaginary generators in real family representations. It vanishes on the real slice. Along $\phi\to e^{u t}\phi$ for a broken generator $t$ the corresponding moment derivative is $2\sum_\phi\|t\phi\|^2>0$. This lifts those noncompact tangents without changing the displayed vacuum at tree order. As a standalone quartic it breaks supersymmetry explicitly and removes the all-order holomorphic protection. A genuine gauging would require additional anomaly analysis, in particular the mixed $b$ with two family generators. It cannot simply be presumed.

**A supersymmetric option with additional matter.** At the matching scale with the Standard Model gauge group and assignments below, weakly gauge the family sites, taking the simply connected $SU(2)$ covers. Use only direct-product groups. Regroup three of the four $b=-1$ spectators as one $A$ triplet. Its mixed $b A^2$ cancels the contribution of $n$, while $Q_n$ and its driver cancel. The spectator charges still cancel the two pure Abelian sums. With $T(3)=2$ the mixed $A^2Y$ and $C^2Y$ anomalies before additional visible matter are $+2$ and $-2$ respectively. Indeed $Q,U^c,E^c$ contribute $1-2+1=0$ in hypercharge units on $A$, $D^c$ contributes $+1$ on $A$, and $L$ gives $-1$ on $C$. The Higgs matrix pairs are vectorlike. Add two colour and weak singlet chiral fields $\Psi_-,\Psi_+$ with $(Y,{\rm family})=(-1,3_A),(+1,3_C)$, both $b=0$, $R=1$. Give them old grades adding to minus that of the old $AC$ link $R$, and fifth charges $-1,+1$ respectively. A term $\Psi_-^T R\Psi_+$ gives full rank on the chosen branch. They cancel both mixed anomalies and are vectorlike for the Standard Model. The matching fields have integer family spin. For comparison, the electric species doublet at $A$ would have $6\cdot5=30$ copies. Thus the usual $SU(2)$ global anomaly is absent. Simple-factor traces vanish for triangles with one insertion. Vectorlike pairs charged under $b$ below cancel their mixed anomalies as well.

For canonical family-sector metrics the real slice is D flat for the family generators. Along complexified **gauge** orbits the moment-map derivative in any real combination of the family generators and $b$ is the positive Gram form above. Thus noncompact directions generated by broken gauge generators now acquire positive curvature and compact gauge directions are redundant. Other gauge-invariant link or spectator moduli can remain. This option is an effective construction at finite cutoff. The cancellation is specific to the stated split family sites. With full unified multiplets on each site the separate hypercharge traces can vanish before the additional charged pair is included, so the pair cannot simply be carried to the electric ultraviolet theory. A threshold construction or different matter content is necessary. It adds charged states and changes gauge running. It assumes weak gauge couplings and does not establish asymptotic freedom or control threshold corrections. For noncanonical family Kähler potentials the moment maps must be recomputed.

### Coupling to quarks

A two-species preon metric can contain the real coefficient term
$$
 K\supset\frac{\zeta}{M_*^2}
 (F^\dagger n_a+n_a^\dagger F)\,\mathcal P^\dagger\sigma_a\mathcal P .
$$
For gauged symmetries the covariant completion uses the corresponding vector superfields. The electric doublet CP action uses $i\sigma_2$ with conjugation, which reverses the three Pauli bilinears. The product is CP even. For the single-axis metric proportional to $I+\rho\,\hat n\cdot\sigma$ require $|\rho|<1$. Its inverse square root is a scalar times $\exp[-\operatorname{arctanh}(\rho)\,\hat n\cdot\sigma/2]$. If canonicalizing the two preon species restores the compact family symmetry of the binding sector, the induced spin-one map is a scalar times a complex orthogonal boost. The scalar is absorbed in normalization. A general strong Kähler contact need not descend from a two-species metric. The shared-vertex hypotheses and independent tests are those of [DualSM §§1–5](https://github.com/arivero/dualsm/blob/90850d14e280b8b36a3ba8b84f5d4d318c65bd5e/papers/QUINTIC-EXCHANGE.md).

For one effective theory **below unified breaking**, retain the old link and messenger charges, and put $p=(-4,0,1,2,1)$. Choose the following assignments. The matter multiplets are triplets on the indicated family sites.

| Field | Site | Old grade | $R$ | Fifth-root charge |
|---|---|---|---|---|
| $Q,U^c,E^c$ | A | zero | $2/5$ | 1 |
| $D^c$ | A | $p$ | $8/5$ | 2 |
| $L$ | C | $-p$ | $8/5$ | 2 |
| $H_d,H_u$ | singlets | $-p,0$ | $0,6/5$ | $2,3$ |
| $A_j,\bar A_j$ | AC | $(j-1)p,-(j-1)p$ | $0,2$ | $2,3$ |

The displayed fifth-root charge is just $6Y$ modulo five on the visible table and supplies no independent selection on gauge-invariant visible operators. This changes the original neutral Higgs assignment to the visible-centre action. It changes the old $H_u$ grade and separates the two antifive components. The Pfaffian, original Higgs chain, $E^c L A_2$, $Q U^c H_u$ and $Q D^c H_d$ are allowed. The new $H_u$ cannot couple to an old scalar driver by $R$ charge. The only other new $b=0$ alignment fields have positive third grade and zero fourth grade, so they cannot replace $\Phi$ in a forward Higgs link. Standard gauge anomalies still cancel with the three matter families and vectorlike Higgs messengers. Old selection phases and $R$ are perturbative selection rules. Their mixed anomalies need not vanish for this changed field content. This does not claim elementary unified multiplets within the minimal asymptotic-freedom budget.

A neutral real basis for diagonal quark seeds, with old singlets $T,\bar T,U$, is
$$
 L_4=(P_+P_-^T+P_-P_+^T)/2=C^2-s^2I,\qquad
 I,\quad L_4 T U^2/M_*^5,\quad L_4^2\bar T/M_*^5 .
$$
The first grade of $L_4$ is four. Both dressings have grade zero modulo 24 and even exchange parity. The three eigenvalues of $C^2$ are distinct on the positive distinct branch. A repeated square would require one $c_i=0$ and a pair $\pm \sqrt{3/2}\,s$, violating positivity. Polynomial interpolation supplies three real entries per quark seed. These are allowed Wilsonian terms. Keeping the original universal lepton cubic and Higgs chain while adding quark operators is a matching assumption. In particular neutral $L_4 T U^2$ also permits a non-universal $E^c L A_2$ operator at higher dimension. The absence of that term needs independent control or measurement. With only positive $b$ vevs there is no neutral holomorphic insertion linear or quadratic in $n$ on the zero-spectator slice.

A controlled **real** correction in the down sector is possible without such insertions. Introduce a vectorlike colour pair $X_d,\bar X_d$. The first has the same Standard Model and auxiliary charges as $D^c$ except it is a family singlet and has $b=+1$. The conjugate has opposite gauge and ordinary phase charges, $R=2/5$. Let both be CP odd. Take
$$
 W_X=\bar X_d(M_d X_d+\lambda_d n^T D^c).
$$
They contribute zero to all gauge anomalies. Integrating out the pair at zero weak expectation value with canonical starting kinetic terms gives exactly at two derivatives
$$
 K_D=I+\frac{|\lambda_d|^2}{|M_d|^2}\bar n n^T,\qquad
 K_D^{-1}=I-r\,\hat n\hat n^T,\qquad
 r=\frac{|\lambda_d|^2\kappa F^2}{|M_d|^2+|\lambda_d|^2\kappa F^2}.
$$
The real down seed $d$ then contributes $d(I-r\hat n\hat n^T)d$ before the common left-handed map. This correction leaves the two charged-singlet vertices unchanged at tree level.

### Inputs and discriminating tests

Before a comparison, fix the quark mass ordering, branch of the real seed signs and CP orbit. With arbitrary diagonal seeds there are six continuous real quark inputs plus the boost magnitude. The real down correction adds one strength $r$ if used. There are no independent alignment angles. The lepton sector retains its scale and one shape, either a modulus or $\chi$ above. Heavy masses and couplings are additional microscopic inputs. Fitting the tree quark masses leaves at most one continuous mixing variable in the first version and two in the second, away from singular fits. A full numerical CKM comparison requires the matching scale and radiative corrections.

Check the neutral determinant of the direction and its first two images under $Z_0$ before any quark fit. This checks orientation and does not by itself establish weak CP violation. The independent physical test is the imaginary determinant of the commutator of the two left-handed quark mass squares at nondegenerate masses. On the held-out lepton side the shared orthogonal boost predicts $H_E^\dagger H_E\propto I$ and the calibrated two-vertex identities of the cited calculation. Independent strong contacts or higher-dimensional corrections can spoil these predictions.
