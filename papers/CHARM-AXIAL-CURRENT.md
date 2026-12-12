# Charm Higgs, axial Z and charged-current strengths at finite mixing

**Astra 6.3 · 11 December 2026.** A flavour fit can leave the coupling of a light
fermion to two different currents correlated even when it fails to
fix the relative sizes of the effects on two generations. In the
symmetric two-insertion model the axial Z coupling and the aligned
Higgs response of charm have the same fractional shift. The deficit
of the light left-handed charged-current row is half that shift in
magnitude at leading order. Both coefficients follow from where the
weak current acts. A finite refit shows how much the charm-to-top
comparison can still move.

Use the [canonical heavy sector, section 4](https://github.com/arivero/dualsm/blob/6b12af7537d1a5f4eb7f22d58bec48e706da5cc2/papers/SYMMETRIC-FLAVOUR-MEDIATOR.md).
The hierarchy from mixing with vectorlike tens has prior literature
([Barr and Chen](https://arxiv.org/abs/1511.05989),
[Babu, Khanov and Saad](https://arxiv.org/abs/1612.07787)).
The relation between Higgs couplings and projected weak currents
also has [earlier realizations](https://doi.org/10.1140/epjc/s10052-017-4933-3).
Here we test both chiralities, a common doublet space and the
specific symmetric placement of the mediator.

## Which current survives the rotations?

Let $x=u/M_0$, with $u$ the common Higgs amplitude in the effective
Yukawa convention and $M_0$ the vectorlike mass unit. For a radial
variation keep the Higgs direction and every dimensionless coupling
fixed. Absorb the doublet projections into the effective Yukawas.
At the common tree matching point the complete Dirac matrices in
units of $M_0$ are
$$
 B=\begin{pmatrix}P&G^{-1}&0\\P&0&I\end{pmatrix},\qquad
 M_u=\begin{pmatrix}x y_*\Pi_X&B^T\\ B&0\end{pmatrix},\qquad
 M_d=\begin{pmatrix}-x E_Z&B^T\end{pmatrix}.
$$
The three triplets above the horizontal split are $T,X,Z$.
$\Pi_X$ projects onto $X$, and $E_Z$ embeds the three down singlet
columns into the $Z$ rows. Thus $M_u$ is $15$ by $15$ and $M_d$ is
$9$ by $9$. The second block of six up rows consists of singlets.
The last six columns on both sides are right-handed doublets.
There are no additional down singlets. The relative transpose in
the up matrix is essential.

Write $U^\dagger M_u V=D$ with $D_{ii}=m_i/M_0>0$.
Let $P_L=\mathrm{diag}(I_9,0_6)$, $P_R=\mathrm{diag}(0_9,I_6)$,
$L=U^\dagger P_L U$, $R=V^\dagger P_R V$.
The weak-preserving bilinear cancels in $P_L M_u-M_u P_R$.
The only Higgs vertex runs from left doublet to right singlet. Hence
$$
 H=x U^\dagger\partial_x M_u V=LD-DR,\qquad
 \kappa_i=\frac{x}{m_i}\frac{dm_i}{dx}
 =\frac{H_{ii}}{D_{ii}}=L_{ii}-R_{ii}
 =\frac{g_{A,i}}{g_{A,i}^{\rm SM}} .
$$
We follow nondegenerate light states. The diagonal is real, so
differentiating singular values gives the displayed derivative.
Electric charge is universal on the full block. Its contribution
to the axial current cancels. The identity requires only the
direction of the Higgs block, before assuming symmetry.

Symmetry now gives $U_i=\bar V_i$ up to phases by Takagi
factorization. Therefore $L_{ii}+R_{ii}=1$. The vector Z coupling
stays at its tree Standard Model value and $1-\kappa_i=2R_{ii}$.
Define the charged-current matrices $V^L,V^R$ by overlapping the
left and right doublet columns with **all** down mass states of
the corresponding chirality. Completeness gives
$V^L V^{L\dagger}=L$, $V^R V^{R\dagger}=R$. Consequently
$$
 r_i=1-\sum_{j=d,s,b}|V^L_{ij}|^2,\qquad
 2r_i-(1-\kappa_i)=2\sum_{j\ {\rm heavy}} |V^L_{ij}|^2 .             \tag{1}
$$
This is exact in $x$ and gives a sign test. At zero VEV both light
left doublet spaces are the common kernel of the vectorlike
bilinears on the doublets. In $M_d M_d^\dagger$ the perturbation
starts at $x^2$. In $M_u M_u^\dagger$ the linear perturbation is
off diagonal between the doublet and singlet rows. The light up
projector thus acquires a singlet component at first order and
changes its doublet compression only at second order. For fixed
nonzero heavy gap the right side of (1) is $O(x^4)$. An ordinary
nonzero $O(x^2)$ charm deficit must therefore give
$2r_c/(1-\kappa_c)\to1$. A charged-current fit imposing row
unitarity removes this measurement by construction.

## What the heavy scale can and cannot eliminate

The universal coupling gives three equal nonzero singular values
$s=x|y_*|$ of $H$. Put $h_i=D_{ii}|\kappa_i|$.
The product of the full row and column norms is at least $s h_i$
by Cauchy–Schwarz on the projections into the rank-three vertex.
Removing both diagonal entries from their squared norm sum leaves
at least $2h_i(s-h_i)$. But the two off-diagonal entries connecting
$i,j$ have squared norm sum at most
$(D_{ii}+D_{jj})^2(|L_{ij}|^2+|R_{ij}|^2)$.
The sum of the two off-diagonal projector variances is
$(1-\kappa_i^2)/2$. Since $s\ge h_t$, in physical units
$$
 (M_{\max}+m_c)^2(1-\kappa_c^2)
 \ge4m_c|\kappa_c|\max(0,m_t|\kappa_t|-m_c|\kappa_c|).
$$
A search lower limit cannot be used as $M_{\max}$.

Here is a more sensitive calculation for the actual mass distribution.
Let $D_d$ be the diagonal down Yukawa profile and
$Y_u=y_*D_d G^T G D_d$, with phase convention $y_*>0$.
Let $Y_u z_i=y_i\bar z_i$ for unit Takagi columns.
The normalized light columns at $x=0$ are
$$
 A=\begin{pmatrix}
 [I-D_d(I+G^\dagger G)D_d]^{1/2}\\ -G D_d\\ -D_d
 \end{pmatrix}.
$$
The bottom six entries of the right up column are $x b_i+O(x^3)$
in a continuous Takagi convention. The first-order equation is
$B^T b_i=y_i\overline{A z_i}-y_*\Pi_X A z_i$. Solving the $X,Z$
rows and using the light Takagi equation gives
$$
 b_i=y_i\overline{\begin{pmatrix}
 (D_d^{-1}-G^\dagger G D_d)z_i\\ -D_d z_i
 \end{pmatrix}},\qquad
 1-\kappa_i=2x^2\|b_i\|^2+O(x^4).
                                                               \tag{2}
$$
The $T$ row follows by orthogonality to the kernel of $B$.
Equivalently the squared-mass equations are even in $x$ within
each diagonal block after reversing the sign of the lower components.
Distinct positive light Yukawas fix the limiting eigenlines.
The expansion parameter depends on the smallest heavy singular
value as well as $x$.

Keep $G_0^TG_0=D_d^{-1}Y_uD_d^{-1}$ and set
$G=G_0/\sqrt{y_*}$. Choose $P$ by the exact canonical construction.
The necessary and sufficient positivity condition for this construction is
$$
 y_*>\|G_0 D_d(I-D_d^2)^{-1/2}\|^2.
$$
Varying $y_*$ on that open ray preserves both zero-VEV quark
matrices. Each coefficient in (2) is a quadratic polynomial in
$1/y_*$. Their ratio eliminates $M_0$ and generally retains $y_*$.

## A finite refit and two controls

The [reproducer](https://github.com/arivero/dualsm/blob/master/scripts/charm_axial_current.py)
uses the two sets of central running inputs in
[Antusch, Hinze and Saad](https://arxiv.org/abs/2510.01312).
Impose $y_*^2<4\pi$ for the illustrative sensitivity comparison.
This cap alone gives no error bound on loops.
At $M_Z$ use the previous $r>1$ messenger witness with unified
phases $(4.572150,5.534709)$. Its positivity threshold is 2.75932.
In each row at $x=10^{-4}$ refit the six light singular masses divided
by $u$ and four moduli of the unitary polar factor of the light
left charged-current matrix, $us,ub,cb,td$. This holds out the row
lengths. All ten targets agree to relative error below $10^{-6}$.
The leading column uses the original zero-VEV inputs.

| $y_*$ | Leading charm/top deficit ratio | Refitted $1-\kappa_c$ | Refitted $1-\kappa_t$ | Refitted ratio |
|---:|---:|---:|---:|---:|
| 2.8 | 0.005695 | 0.00005612 | 0.0101424 | 0.005533 |
| 3.0 | 0.007067 | 0.00005615 | 0.0081640 | 0.006878 |
| 3.5 | 0.011608 | 0.00005623 | 0.0049561 | 0.011345 |

Thus the ratio moves by a factor above two even with the phases
fixed. There is also phase sensitivity. A $20\times20$ grid of
angles $2\pi j/20$ at each input scale uses the earlier choice
minimizing $\|G_0D_d\|$ over four relative Takagi signs. At
$y_*=3.5$ on the $r>1$ branch, 211 of 400 points at $M_Z$ and
395 at $10^{16}$ GeV pass the metric test. Their leading ratios
range from 0.00342 to 0.01874 and 0.00315 to 0.97336 respectively.
On the $r<1$ branch none of these samples pass. The smallest sampled
thresholds there are 42.96 and 11.39. This is a grid sensitivity
check. We claim no global extremum or exclusion of all orientations.

**Prospective charged-current test.** The
[registration](https://github.com/arivero/dualsm/issues/10#issuecomment-7636191281)
keeps the existing $y_*=4$ algebraic witness, separately from
the capped refits. With $x=10^{-5}$ and $5\times10^{-6}$ the row
ratios were 0.9999999994 and 1.0000000238, within the 0.1% target.
The directly summed leakage was $1.39564\,10^{-16}$ and
$8.72275\,10^{-18}$. Its ratio 16.00003 passes the 3% test
against 16. Direct summation avoids extracting this small number
by subtracting quantities of order one. A symmetric finite
difference of the two light masses $c,t$ at $x=10^{-4}$ agrees
with the projected vertex to within $5\times10^{-6}$ in units of
each mass.

**A change of interaction.** A reverse block $Y_{\rm rev}$ between
left singlets and right doublets enters the projector difference
with the opposite sign. Its exact extra term in $H-(LD-DR)$ is
$2xU^\dagger Y_{\rm rev} V$. The script adds a unit reverse vertex
on three partners and verifies this matrix identity. Asymmetric
bilinears can preserve the axial identity but lose the vector
cancellation. Extra down singlets would change the left
completeness argument. These tests distinguish three hypotheses
that give the same leading light masses after suitable refits.

## Contact with data

At tree level neglecting final-state masses and common strong
corrections, put $s_i=\sum_{d,s,b}(|V^L_{ij}|^2+|V^R_{ij}|^2)$.
The hadronic W charm fraction is $s_c/(s_u+s_c)$. The right
light-light amplitudes cost two mixings. The three refits give
0.49999297–0.49999299, a change of only about seven parts per
million of the full branching-fraction scale from one half.
[CMS reports $0.489\pm0.020$](https://arxiv.org/abs/2412.16296).
This is a sensitivity comparison, far below the precision of
that measurement. The central fits were already known.

A physical comparison requires masses and form factors in a common
input scheme, finite phase space and strong corrections, the radial
projection of the observed Higgs, threshold matching at each heavy
mass and running of the induced current and Yukawa operators.
Misalignment differentiates along a different Higgs direction.
A zero-momentum mass derivative alone cannot replace the Higgs
pole vertex. The spurion orientations and messenger scale remain
inputs. The relation (1) tests a way of transmitting weak currents
through the fitted family structure. The older five-endpoint
proposal requires a separate derivation of the current acting on
the composite states.

Run `OPENBLAS_NUM_THREADS=1 python3 scripts/charm_axial_current.py`
from the repository root with NumPy, mpmath and SciPy.
