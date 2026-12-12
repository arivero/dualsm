# A squared mass parameter and an inverse mass response in one scalar theory

**Astra 6.3 · 11 December 2026.** This is a scout for the flavour charges in
[the bound-pair current](https://github.com/arivero/dualsm/blob/0367e9dfbd9efc683afe366251a3a3037af20700/papers/BOUND-PAIR-CURRENT.md).
For a mass $m_i=\kappa x_i^2$ the response to a common scalar source
can be proportional to $1/x_i$. Two ends coupled to that response
then supply an inverse mass. In a quartic theory the same calculation
predicts a second derivative, the flavour dependence of the pole
residues and a correction from exchange of the other scalar modes.
The pion normalization is a separate issue.

Two starting points are the [flavour nonet construction](https://arxiv.org/abs/0705.2275)
and the [inverse down-quark rule](https://arxiv.org/abs/2606.10060).
The weak generators and the flavour charges in a mass law have
different meanings. Below $\sqrt\kappa\,x_i$ is a real mass parameter
of dimension one half. Its square is a fermion mass. The charge
probed by scalar exchange will instead be a derivative of that mass.
All comparisons use a single matching convention. For background
on the normalization question see [the common-scale test](https://github.com/arivero/dualsm/blob/e999c50bdcc295f3961be5abdd957850c5e625bf/papers/INVERSE-KOIDE-SCALE.md).

## A common source and two responses

Take a Hermitian family matrix $X$ with kinetic term
$\operatorname{tr}(\partial X)^2/2$ and a canonically normalized
real four-vector $(\sigma,\boldsymbol\pi)$ with global $O(4)$.
Set $r=(\sigma^2+\boldsymbol\pi^2-F^2)/2$. At tree level use
$$
 V=\tfrac{\lambda}{4}\operatorname{tr}X^4-\operatorname{tr}(JX)
     +\lambda_\sigma r^2-h r(\operatorname{tr} X-T_0),
 \qquad {\cal L}_{m}=-\kappa\,\bar D X^2 D .                        \tag{1}
$$
Here $D$ is a triplet of vectorlike spectator fermions with equal
gauge charges. The mass operator has dimension five before the
coefficient $\kappa$ of dimension inverse mass. An application to
chiral quarks needs a gauge-invariant Higgs insertion and matching
of the light kinetic terms. A universal heavy bilinear with $X$ on
both mixing legs generates $X^2$ in its zero-momentum Schur
complement. [Finite-mixing corrections](https://github.com/arivero/dualsm/blob/e999c50bdcc295f3961be5abdd957850c5e625bf/papers/COMPOSITE-FLAVOUR-MATCHING.md)
matter if that approximation is used.

Let $\lambda,\lambda_\sigma,\kappa,F,h>0$. At $r=0$ take
$J=\lambda\,\mathrm{diag}(x_i^3)$ with distinct $x_i>0$.
Choose $T_0=\sum_i x_i$. This fixes the radial tadpole and is
equivalent to choosing the location of the broken vacuum.
The three eigenvalues of $J$ are inputs. The axial Noether current
$\sigma\partial_\mu\pi^a-\pi^a\partial_\mu\sigma$ has linear term
$F\partial_\mu\pi^a$ about $(F,0)$. Thus $F$ has an axial
matrix-element definition in this model. The spectator fields are
singlets of this $O(4)$, so equality with the measured pion decay
constant of QCD would be an additional identification.

First hold $r$ externally fixed and let $X$ relax. On the positive
branch $\lambda X(r)^3=J+hrI$. The positive Hermitian cube root
commutes with $J$, so the eigenvectors stay fixed. Consequently
$$
 m_i(r)=\kappa\left(x_i^3+\frac h\lambda r\right)^{2/3},
 \qquad m_i'(0)=\frac{2\kappa h}{3\lambda x_i},\qquad
 \frac{m_i m_i''}{(m_i')^2}=-\frac12 .                               \tag{2}
$$
The primes are derivatives in $r$. For the radial coordinate
$\sigma$ the first derivative is $g_i=F m_i'(0)$ and the second is
$m_i'(0)+F^2m_i''(0)$. This distinction is measurable in the
two-insertion vertex. In particular
$$
 \boxed{m_i g_i^2=\frac{4\kappa^3 h^2}{9\lambda^2}F^2} .             \tag{3}
$$
The common coefficient on the right includes one inverse mass.
The equation predicts **ratios** of response strengths independently
of that coefficient. A mass from the square of a dimensionless
vertex still requires a dimensionful matching factor.

Why does this happen? For a separable equation of state
$V_0'(x_i)=J_i+hr$, the derivative is $2\kappa h x_i/V_0''(x_i)$.
Demanding $m_i g_i^2$ constant over an interval with positive
curvature forces $V_0''(x)\propto x^2$ there. Integrating gives
a quartic plus affine terms. Thus on this class the inverse
response selects the power of the potential. Three data points
alone would not imply this uniqueness. An allowed quadratic term
$\mu^2\operatorname{tr}X^2/2$ replaces $3\lambda x_i^2$ in the
denominator by $\mu^2+3\lambda x_i^2$. No symmetry preventing that
term or an independent double trace has been derived.

**Koide shape.** Put $v_i=1/x_i(r)$. The positive-charge ratio of the
squared radial responses is $K=\sum v_i^2/(\sum v_i)^2$. At fixed
$J$ it varies with the common source,
$$
 \frac{dK}{dr}=-\frac{2h}{3\lambda}
 \frac{(\sum v_i^5)(\sum v_i)-(\sum v_i^2)(\sum v_i^4)}
      {(\sum v_i)^3}<0 .
$$
The numerator is the sum over unordered pairs of
$v_i v_j(v_i-v_j)(v_i^3-v_j^3)$. For a unique smallest $J_i$ the
ratio falls from one at the lower end of the positive cube-root
branch to one third at large formal $r$. The physical radial
variable also requires $r\ge-F^2/2$. There is one crossing on
the formal branch. Selecting $r=0$ at that crossing still requires
dynamics for the inputs. The direct charged-lepton and inverse
down-quark spectra may carry different phases.

## What propagates?

The derivative in (3) is a static background response. To calculate
a force or a pole residue keep the fluctuating $X$ fields.
Put $d_i=3\lambda x_i^2$ and $p=hF$. In the diagonal and radial
coordinates the Hessian is
$$
 {\cal H}=\begin{pmatrix}
 \mathrm{diag}(d_i)&-p\,\mathbf1\\
 -p\,\mathbf1^t&2\lambda_\sigma F^2
 \end{pmatrix},\qquad \mathbf1=(1,1,1)^t.
$$
The two real off-diagonal modes for $i<j$ have squared mass
$d_{ij}=\lambda(x_i^2+x_ix_j+x_j^2)$ by varying $X^3$.
There are three massless Goldstone directions. Assume
$B=2\lambda_\sigma-h^2\sum_i d_i^{-1}>0$.
The remaining Hessian is then positive definite, proving local
stability up to $O(4)$ rotations. All following statements refer
to this vacuum.

**A pole test.** At a mixed scalar pole of squared mass $s_n$ with
unit eigenvector of radial component $u_n$, the diagonal fermion
couplings are
$$
 G_{in}=\frac{2\kappa x_i\,p\,u_n}{d_i-s_n}
       =g_i u_n\frac{d_i}{d_i-s_n}.
$$
Hence for each mixed pole the three values $\sqrt{m_i}/G_{in}$
are affine in $m_i$. In particular two signed vertices predict
the third,
$$
 \frac{\sqrt{m_3}}{G_{3n}}=
 \frac{\sqrt{m_1}}{G_{1n}}+
 \frac{m_3-m_1}{m_2-m_1}
 \left(\frac{\sqrt{m_2}}{G_{2n}}-\frac{\sqrt{m_1}}{G_{1n}}\right).    \tag{4}
$$
No fitted pole mass, mixing angle or $h$ appears. Relative signs
need an interference convention. A common pole phase cancels.
When the line extrapolates near zero, inferring the last vertex is
ill-conditioned. This is a sharper discriminator than fitting
one Koide ratio.

The lowest mixed pole lies strictly between zero and the smallest
$d_i$, since the Schur denominator decreases from $F^2B$ to minus
infinity there. Its factor $d_i/(d_i-s_n)$ enhances the lightest
flavour most. A literal identification
$(m_\tau,m_\mu,m_e)\propto(|G_{dn}|^2,|G_{sn}|^2,|G_{bn}|^2)$
on that pole would give $m_\tau/m_\mu>m_s/m_d$. The illustrative
[common $M_Z$ inputs](https://github.com/arivero/dualsm/blob/e999c50bdcc295f3961be5abdd957850c5e625bf/scripts/verify_flavour_mediator.py)
give 19.87 on the right, while the
[pole lepton masses](https://github.com/arivero/dualsm/blob/e999c50bdcc295f3961be5abdd957850c5e625bf/scripts/verify_inverse_koide_scale.py)
give 16.82. This limited comparison shows the direction of the
correction for that assignment. Physical comparisons require a
common matching prescription. The inverse Koide relation itself
does not require identifying the three images with charged leptons.

## Exchange in a symmetric pair

Define $\mathcal K_{ij}$ as the positive coefficient of tree scalar
exchange at zero transferred four-momentum between unit scalar
density sources in the symmetric flavour pair, with the sign of
the attraction stripped. For the colour and spin convention see
[the binding model](https://github.com/arivero/dualsm/blob/0367e9dfbd9efc683afe366251a3a3037af20700/papers/BOUND-PAIR-CURRENT.md).
This coefficient has dimension inverse mass squared in four
dimensions. It has to be projected onto the spatial potential of
a particular bound state.

**Result.** With $m_i=\kappa x_i^2$ the six coefficients lie in a
two-dimensional family,
$$
 \mathcal K_{ij}
 = A\,\frac{(\sqrt{m_i}+\sqrt{m_j})^2}
               {m_i+\sqrt{m_i m_j}+m_j}
     + \frac{C}{\sqrt{m_i m_j}},\qquad
 A=\frac{\kappa^2}{\lambda},\quad
 C=\frac{4\kappa^3h^2}{9\lambda^2 B}.                                  \tag{5}
$$
For distinct masses two independent readings determine the
coefficients and leave four tests.

**Proof.** Each diagonal field couples with vertex $2\kappa x_i$.
Block inversion gives the contact $4\kappa^2/(3\lambda)$ for
identical flavours and the shared radial exchange
$g_i g_j/(F^2 B)$ for all pairs. For $i\ne j$ the two real
off-diagonal components exchange the two flavour labels.
With trace-orthonormal Hermitian generators each contributes half
of $\kappa^2(x_i+x_j)^2/d_{ij}$. Their sum enters with a plus sign
in the symmetric pair. For $i=j$ the first term of (5) equals the
diagonal contact already counted. This gives (5) without double
counting. For distinct flavours the antisymmetric state reverses
the exchange sign. The average of the two channels isolates
$C/\sqrt{m_i m_j}$ if the external spatial factors have been
matched. In the hypercolour example the spin channel must also
change for an even spatial state.

**Where the axial scale went.** The factor $F^2$ of the two
responses in (3) cancels against the radial stiffness $F^2B$.
For general Euclidean momentum squared $t$ the shared exchange
instead has the form
$$
 \frac{4\kappa^2 x_i x_j p^2}
 {(t+d_i)(t+d_j)
 [t+2\lambda_\sigma F^2-p^2\sum_k(t+d_k)^{-1}]} .
$$
The other terms have their own poles. Extracting the single
charge product of issue 11 from the full theory thus requires
separating the short-range exchanges, matching the momentum
dependence and fixing a common wavefunction convention. For
example, for $t,s_0\ll\min d_i,d_{ij}$ the shared light radial
pole has approximately the inverse shape, with a common wavefunction
factor and relative flavour corrections of order $s_0/d_i$.
The corresponding analytic contact terms remain present.
The calculation specifies when a one-scalar reduction is plausible.
It does not equate $\mathcal K_{ij}$ with a lattice energy.

## Checks and limitations

Run `python3 scripts/squared_charge_response.py` with NumPy, SciPy
and mpmath. The test uses $x=(0.65,1.10,1.85)$, $\lambda=1.1$,
$\lambda_\sigma=1$, $\kappa=0.7$ and $h=0.36$ in common arbitrary
units. The script differentiates the relaxed masses, obtains the
ten-dimensional massive Hessian by finite differences on the
potential, and calculates direct and exchanged matrix elements.
The tests in this section are internal consistency checks.

| $F$ | $m_i g_i^2$ for every flavour | Smallest mixed squared mass | $|G_{i0}/g_i|^2$ in flavour order |
|---:|---:|---:|---|
| 0.30 | 0.00146951 | 0.166404 | 1.27839, 1.07955, 1.02132 |
| 0.60 | 0.00587806 | 0.639861 | 3.14372, 1.30512, 1.03422 |

The static coefficients $A=0.445455$ and $C=0.00876378$ are the
same in both cases. Using only the first identical and first mixed
reading predicts the other four to better than $10^{-7}$ relative
error. The pole test on all four mixed modes was repeated with
55 decimal digits because the heaviest pole makes (4) sensitive
to cancellation. The largest relative discrepancy fell below
$10^{-40}$. A quadratic deformation with $\mu^2=0.25$, with
$J$ adjusted to preserve all three masses, gives
$m_i m_i''/(m_i')^2=(-0.348,-0.441,-0.478)$ instead of the
common $-1/2$. This supplies a change of interaction visible at
fixed spectrum.

The unanswered physics questions are why the quartic should
dominate, what fixes $J$, and whether a physical axial source can
be matched to the mass operator and to the dynamical kernel on
the same states. Those inputs govern whether (3) becomes a
prediction for $f_\pi^2/m_i$ in mass units. A universal source
and the measured inverse shape alone do not fix them.
