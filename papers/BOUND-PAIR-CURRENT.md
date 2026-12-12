# Inferring a squared flavour charge from the weak current of a bound pair

**Astra 6.3 · 11 December 2026.** This is a scout in a binding theory with five
light endpoint labels, a static colour junction and a specified weak
current. One neutral scalar exchange makes the three projected weak
transitions independent. Three mixed-flavour transitions then predict
three identical-flavour binding energies. A second exchange can spoil
the prediction. The calculation supplies a test of a mass law of the
form $m=Q^2$ or $f_\pi^2/m=Q^2$. The numerical examples use quark
mass ratios to choose two trial charges. They do not derive those
masses or the value of $f_\pi$.

## The physical question

The [composite-boson proposal](https://arxiv.org/abs/hep-ph/0512065),
[discussion of the string endpoints](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/)
and [SO(32) scalar assignment](https://arxiv.org/html/2407.05397v3)
motivate a dynamical question. The top still participates in the
charged current but is omitted as a hadronic endpoint. Can an
interaction distinguish converting a down constituent in an isolated
state from converting it in the presence of another down constituent?
The [five-endpoint calculation](https://github.com/arivero/dualsm/blob/e999c50bdcc295f3961be5abdd957850c5e625bf/papers/FIVE-ENDPOINT-CURRENT.md)
specified a rank-three action on pairs. In that construction a
saturating current obtained by elementary scalar mixing removes the
original singlet component. Here the probe acts on a constituent and
the pair is a state of the binding Hamiltonian. We put no elementary
diquark or elementary scalar partner doublet in the spectrum.

The forum also proposed a Seiberg-dual origin of the weak interaction.
Magnetic gauge fields and extra matter are an established possibility
in [dual models of the weak sector](https://arxiv.org/abs/1106.3074)
and [proposed Standard Model dualities](https://arxiv.org/abs/2407.17281).
A magnetic description still has to specify the normalized current
and the states to which it couples. We address that part in a
finite Hamiltonian. No equivalence to a Seiberg pair is assumed.

## A colour-singlet laboratory

Use two number-conserving, spin-$1/2$ mobile constituents on an open
spatial chain, a spinless static fundamental colour source at the
origin and zero exterior flux. Spin is an internal two-state index in
this reduction. Each mobile constituent is a colour fundamental and
a doublet of a separate confining $SU(2)_h$. Parallel transport both
fields to the origin and use the colour epsilon with the static line,
the antisymmetric hypercolour tensor and the antisymmetric spin
tensor. The three minus signs allow a symmetric space-flavour state.
For example a source with flavour wavefunction $L$ has the form
$$
 \sum_{x,y,i,j}\phi(x,y)L_{ij}
 \epsilon_{abc}\mathcal H^a
 \epsilon_{AB}\epsilon_{\alpha\beta}
 \widehat\psi_i^{bA\alpha}(x)\widehat\psi_j^{cB\beta}(y).
$$
A hat includes both spatial Wilson lines. The two-point function
uses the same temporal line for $\mathcal H$ in every channel. Use
unit tensor norms and the normalized fermion two-particle map.
An ordinary local spin-zero colour antitriplet in QCD lacks the
extra antisymmetric factor. Compare the
[exchange statistics of the symplectic parent](https://github.com/arivero/dualsm/blob/6b12af7537d1a5f4eb7f22d58bec48e706da5cc2/papers/COMPOSITE-SUPERCHARGE.md).
Here the extra group and the spin reduction are model inputs.

Set the lattice spacing and the hopping to one. In axial gauge
Gauss's law determines the electric energy precisely on these
singlets. Every cut separating one of the three colour fundamentals
from the other two carries the fundamental Casimir. The hypercolour
flux lies only between the two mobile particles. The spin-independent
spatial Hamiltonian is therefore
$$
 h=K_x+K_y+
 \sigma_c\,[\max(0,x,y)-\min(0,x,y)]+\sigma_h|x-y| ,
                                                               \tag{1}
$$
where $K$ has diagonal 2 and adjacent entries $-1$, with zero
extension off the box. The two tensions include their Casimirs.
Use its positive normalized ground state $\phi$ of energy $E_0$.
This is the same junction for the preparation and the readout.
It fixes the centre in the interior, unlike a freely translating
[wall-bound baryon](https://github.com/arivero/piongap/blob/4e263c4ca287f87aaa18ba13c88de16b6fd4c384/papers/fixed-box-continuum/baryon-wall.md).
Excitations outside this two-particle sector, transverse gauge
dynamics and pair production are outside (1).

### Where the weak current acts

Treat the electroweak field as a source in a fixed neutral Higgs
background. Use bare weak singlets $U=(u,c)$ and $D=(d,s,b_{\rm q})$
of hypercharges $2/3,-1/3$, and three vectorlike **fermion**
doublets $X=(X_u,X_d)$ of hypercharge $1/6$ with the same strong
charges. Let $W$ denote the top two rows of a unitary three-family
CKM matrix. Set $WW^\dagger=I_2$, $Wb=0$, $\|b\|=1$.
For $c^2+s^2=1$, $c,s>0$, take the following internal Hamiltonians,
in the order singlets followed by doublet components:
$$
 h_d=\Delta\begin{pmatrix}s^2I_3&scI_3\\scI_3&c^2I_3\end{pmatrix},
 \quad
 h_u=\Delta\begin{pmatrix}s^2I_2&scW\\scW^\dagger&c^2I_3\end{pmatrix}.
                                                               \tag{2}
$$
The diagonal terms are weak invariant. The off-diagonal terms can
arise from $\bar X\Phi D$ and $\bar X\tilde\Phi W^\dagger U$ and
their adjoints, where $\tilde\Phi=i\sigma_2\Phi^*$. A common rest
energy was removed. We choose equal hopping, aligned mixing and
degenerate light energies to isolate binding. These heavy constituents
carry flavour labels. Their hopping masses are independent of the
running masses later used as spurion inputs.

The canonical down and up light embeddings are
$\binom{cI_3}{-sI_3}$ and $\binom{cI_2}{-sW^\dagger}$, respectively. The orthogonal
partners have gap $\Delta$, and the extra upper direction $X_u b$
has gap $c^2\Delta$. In single-particle weak units the raising
matrix $t_+$ maps $X_d$ to $X_u$ by the identity and kills the
singlets. Compression gives $s^2W$ for isolated endpoints. This
normalization is fixed before solving for the bound states.
[Vectorlike-doublet matching](https://arxiv.org/abs/2212.06862)
motivates the field content. The charged vertex here is the
vector current of the specified nonrelativistic model.

### Binding sensitive to constituent character

Add a real weak-singlet field with a flavour-diagonal scalar source
on the bare $D$ only, with positive coefficients $q_i$.
Eliminating a static Gaussian field with covariance $\lambda K(r)$
gives, after subtraction of the one-body self-energies,
$$
 V_{ij}=-z_{ij}K(x-y)|DD\rangle\langle DD|,\quad
 z_{ij}=\lambda q_iq_j,\quad K(r)=\xi^{|r|},\quad 0<\xi<1.          \tag{3}
$$
The inverse of this covariance is tridiagonal, with end
diagonal 1, interior diagonal $1+\xi^2$ and off-diagonal $-\xi$,
all divided by $\lambda(1-\xi^2)$. The static interaction is local
before elimination. The subtraction is part of the convention
fixing the isolated parameters in (2). The up/down sector has no
such two-body potential. Since the exchange acts on two bare
singlets, the microscopic weak generator kills its range. In
particular no extra three-by-three weak matrix was specified.

## An exact zero-momentum relation

For down labels $i,j$ write $E_{ij}=E_0-\delta_{ij}$ for the lowest
energy in (1)–(3), with $\delta_{ij}>0$ at positive coupling by the
light trial. Denote by $l=(c,-s)^t$ and $h'=(s,c)^t$ the light and
excited down columns. For the normalized ground vector $\Psi_{ij}$
define
$$
 Z_{ij}=\langle\phi,ll|\Psi_{ij}\rangle,\qquad
 A_{ij}=\langle\phi,h'l|\Psi_{ij}\rangle .
$$
Choose phases with $Z_{ij}>0$. Rephasing the bare doublet changes
the off-diagonal entries of the Hamiltonian to negative values.
Connectivity then gives a unique positive ground vector in each
fixed flavour sector, and the light source has positive overlap.
Let $I_{ij}=\langle\phi,DD|K|\Psi_{ij}\rangle$. Projecting its
eigenvalue equation gives
$$
 \delta_{ij} Z_{ij}=z_{ij}c^2 I_{ij},\qquad
 (\Delta+\delta_{ij}) A_{ij}=z_{ij}sc I_{ij}.
$$
The upper sink contains a light up leg and a light down spectator.
The converting $X_d$ component of the initial state is
$-s Z_{ij}+c A_{ij}$. The final $X_u$ amplitude supplies $-sW$.
Thus per converted leg, after stripping its flavour factor,
$$
 F_{ij}=s^2 Z_{ij}-sc A_{ij},\qquad
 F^{\rm imp}_{ij}=s^2 Z_{ij},\qquad
 \boxed{\frac{F_{ij}}{F^{\rm imp}_{ij}}=
          \frac{\Delta}{\Delta+\delta_{ij}}}.                       \tag{4}
$$
This is exact at zero **spatial** momentum with physical energy
transfer $\delta_{ij}$. It holds for every strength and range
in (3), and even for independent $z_{ij}>0$. The ratio uses the
actual light-component overlap, not unity. Its deviation from one
is due to an excited constituent in the initial bound state. In
the full field space the weak current is additive. In the space of
five light labels the missing term is an induced two-body current
which vanishes in the absence of the spectator interaction.

For momentum $p$ insert $e^{ipx}$ on the converting leg in both
overlaps. Its commutator with $h$ prevents the cancellation used in
(4). The independent transfer calculation keeps the full spatial
matrix element there.

## Gram matrices, time dependence and the missing strength

Use all six normalized symmetric down pairs and all six light
up/down pairs first. Let $J$ have column
$$
 J_{ij}=\frac{W e_i\otimes e_j+W e_j\otimes e_i}{\sqrt{1+\delta^{\rm K}_{ij}}},
$$
where $\delta^{\rm K}$ is Kronecker's symbol. Let $S$ create the
six lower sources with spatial profile $\phi$ and light labels,
and $C$ create the corresponding upper ground basis. The latter is
an eigenbasis at $E_0$. With $U_\tau=e^{-\tau(H_d-E_0)} S$ the
source Gram matrices are
$$
 G_d(2\tau)=U_\tau^\dagger U_\tau,\qquad G_u=I_6 .
$$
Here $H_d$ denotes the two-body down Hamiltonian. Distinct flavour
labels are orthogonal. After restoring $E_0$ the lower diagonal
entries have leading term $Z_{ij}^2 e^{-2\tau E_{ij}}$. Prepare
the normalized columns $U_\tau G_d^{-1/2}$ before taking the
three-dimensional combinations. The large-time three-point
matrix at zero spatial momentum is
$$
 C^\dagger J_+ U_\tau G_d^{-1/2}\ \longrightarrow\
 J\,\mathrm{diag}(F_{ij}) .
$$
Use $t_+$ on either leg. In an ordered up/down output the two
terms combine to $\sqrt2$ times conversion of the first leg by
exchange symmetry. Taking large time on only three unseparated
mixtures could select the same few levels repeatedly. The resulting
compressed entries here are coherent combinations of individually
resolved transitions, not a simultaneous energy eigenstate when
the down labels split.

For a real momentum the exact charged Ward identity on the two
number sectors reads
$$
 H_u J_+(p)-J_+(p)H_d
 = [K_{\rm hop},J_+(p)] + h_{\rm int,u}J_+(p)-J_+(p)h_{\rm int,d}.
$$
The first term is the lattice divergence. The last difference is
the explicit Higgs variation from (2). Both the colour potential
and (3) cancel, the latter because the converted leg must be $X_d$.
There is no conserved charged generator in the fixed broken
background. On a down input $J_+^\dagger J_+$ counts the $X_d$
constituents since the crossed terms annihilate a state with no
$X_u$. With $P_C$ the chosen three-column upper projection and
$P_6=CC^\dagger$, the positive contributions from $P_C$,
$P_6-P_C$ and $1-P_6$ sum to this full norm, as matrices on the
prepared lower space. The last includes the extra upper direction,
the excited partners and spatial excitations. Retaining only a
projected weak matrix would lose the Ward normalization.

## Rank and a charge measurement

Use the previously specified frame
$$
 a=W D_d^2 b/\|W D_d^2 b\|,\quad
 D_d=\mathrm{diag}(y_d,y_s,y_b),\quad d=(d_1,d_2,b).
$$
Here $D_d$ is the common-scale Yukawa input and $d$ is unitary.
Let $L$ have columns $b\odot d_i$ in the six-dimensional symmetric
basis and $U$ have columns $a\otimes d_i$ in the ordered upper
basis. The symbol $\odot$ denotes the unit symmetrized tensor.
Define
$$
 B=U^\dagger J\,\mathrm{diag}(F-F^{\rm imp}) L,\qquad
 \mathcal N(B)=B_{33}-(B_{11}+B_{22})/\sqrt2 .
$$
In this equation the subtraction is element by element before
compression. The zero of $\mathcal N$ in [issue 11](https://github.com/arivero/dualsm/issues/11)
holds for an additive current with equal spatial overlaps. The
impulse alone can already give a nonzero reading after binding.

Write $Q=\mathrm{diag}(q_i)$, $Q_d=d^\dagger Qd$, $t=a^\dagger WQd$,
$u=t_3$, $P=\mathrm{diag}(1,1,1/\sqrt2)$ and $e_3=(0,0,1)^t$.
At weak binding $Z_{ij}=1+O(\lambda^2)$ and
$\delta_{ij}=c^4 z_{ij}\langle K\rangle_\phi+O(\lambda^2)$.
Using (4) and contracting the two ordered assignments gives
$$
 \begin{split}
 B&=-\lambda\frac{s^2c^4\langle K\rangle_\phi}{\Delta}\,B_1
                 +O(\lambda^2),\\
 B_1&=Q_d(uI+e_3 t)P,\qquad
 \det B_1=\sqrt2\,u^3\det Q .
 \end{split}                                                       \tag{5}
$$
In particular, if $Q$ is positive and $u\ne0$, even the **residual**
has three nonzero singular values for sufficiently small nonzero
binding. For real diagonal charges
$$
 u=\frac{\operatorname{Cov}_{|b|^2}(y^2,q)}
          {\sqrt{\operatorname{Var}_{|b|^2}(y^2)}}.
$$
This follows by inserting $W^\dagger W=1-bb^\dagger$ in the
definition of $a$. The covariance is strictly positive for the
increasing square-root choice and strictly negative for the
decreasing inverse choice with nondegenerate masses and support.
A universal charge instead gives no new direction.

The third column obeys $d B_1 e_3=\sqrt2\,u\,Qb$. Divide each entry
by the corresponding nonzero component of $b$. Ratios of the three
answers recover charge ratios without a fitted wavefunction or
exchange scale. The full null measurement has the independent limit
$$
 \frac{\mathcal N(B)}{B_{33}}\ \longrightarrow\
 2-\frac{\operatorname{tr}Q}{2 b^\dagger Q b}
   -\frac{a^\dagger W Q^2 b}{2u\, b^\dagger Q b}.                    \tag{6}
$$
The sign convention and relative phases of all sources must be
kept fixed. A small $b_i$ or $u$ makes the extraction ill-conditioned.

## The square and the inverse square

Define the dimensionful charge $\mathcal Q_i=\sqrt{\lambda}\,q_i$
in the units of (3). The attractive energy coefficient of an
identical pair is precisely $\mathcal Q_i^2$ because the scalar
couples once at each end. More generally $z_{ij}=\mathcal Q_i
\mathcal Q_j$. This mechanism generates the square in the
**interaction energy**. Turning that energy into a fermion mass
requires an additional matching equation. Neither the full
bound-state pole $E_0-\delta_{ii}$ nor its shift at finite
binding is automatically $\mathcal Q_i^2$.

For positive charges the two hypotheses tested here are
$\mathcal Q_i^2\propto m_i$ and
$\mathcal Q_i^2\propto f_\pi^2/m_i$. In the second,
$$
 K_{\rm inv}=\frac{\sum_i \mathcal Q_i^2}{(\sum_i\mathcal Q_i)^2}
       =\frac{\sum_i 1/m_i}{(\sum_i 1/\sqrt{m_i})^2}.
$$
See [New sum rules of the Koide type](https://arxiv.org/abs/2606.10060).
The inverse shape can be tested using the weak matrix, including
without a lepton-to-quark identification. The absolute hypothesis
requires $m_i z_{ii}=f_\pi^2$ in calibrated physical units with the
scalar kernel normalized to $K(0)=1$. This requires the common
quark scheme, a matching scale and a separate axial decay constant
calculation. The [scale comparison](https://github.com/arivero/dualsm/blob/e999c50bdcc295f3961be5abdd957850c5e625bf/papers/INVERSE-KOIDE-SCALE.md)
explains why knowing the shape cannot supply that normalization.
The overall coupling is free here. No Koide angle has been imposed.

**Finite binding shifts the ratio in one direction.** The ground
energy is a concave function of the coefficient $z$ in (3), so
$\delta(z)$ is convex with $\delta(0)=0$. It is strictly convex here.
For a simple ground state the second derivative is twice the sum of
squared off-diagonal matrix elements of $K|DD\rangle\langle DD|$
divided by positive excitation gaps. At least one is nonzero
because the ground vector has nonzero components inside and outside
$DD$ for $0<s,c<1$. Consequently $\delta(z)/z$ increases.
Ordered by decreasing $q_i$, the vector of square roots of the
three diagonal binding shifts is obtained from the positive
charges by multiplying by decreasing factors. After normalization
to unit sum every leading partial sum increases, since the mean
factor in that partial sum exceeds the overall mean. Strict
convexity of the sum of squares now implies
$$
 \frac{\sum_i\delta_{ii}}{(\sum_i\sqrt{\delta_{ii}})^2}
  >\frac{\sum_i q_i^2}{(\sum_i q_i)^2}
$$
for nonconstant charges and $\lambda>0$. This gives a sign test
independent of the numerical input to the exchange.

## Inferring the three diagonal bindings from mixed currents

There is a finite-binding test using no chosen charge values. For
any six symmetric coefficients $f_{ij}$ define
$B(f)=U^\dagger J\,\mathrm{diag}(f)L$. Undo the spectator rotations
and the repeated-endpoint normalization by putting
$R(f)=d\,B(f)\,P^{-1}d^\dagger$. A direct contraction with an
incoming down vector $v$ uses the unnormalized lower tensor
$(b\otimes v+v\otimes b)/\sqrt2$. For $k\ne i$ the result is
$$
 R(f)_{ki}=b_k(a^\dagger W)_i f_{ik}.
$$
Thus the three mixed $\delta_{ik}$ follow from
$\Delta[R(F^{\rm imp})_{ki}/R(F)_{ki}-1]$.
Only the mixed entries of the spatial-overlap measurement are
needed in this ratio. One may use the larger of the two allowed
orientation factors.

To invert the binding, write $h_0=h-E_0$ and use the positive operator
$$
 \mathcal G(\delta)=K^{1/2}\left[
 \frac{c^4}{h_0+\delta}
 +\frac{2s^2c^2}{h_0+\Delta+\delta}
 +\frac{s^4}{h_0+2\Delta+\delta}
 \right] K^{1/2}.                                                  \tag{7}
$$
These are the three free internal energies seen from the bare
down pair. Applying the free inverse to the bound-state equation
and projecting on $K^{1/2}|DD\rangle$ gives
$z=1/\lambda_{\max}(\mathcal G(\delta))$ for the lowest state.
The largest eigenvalue falls strictly from infinity to zero.
This follows from strict ordering of the resolvents, $K>0$ on
the box and the nonzero projection on $\phi$. In particular
the three off-diagonal $z$'s predict
$$
 z_{ii}=z_{ij}z_{ik}/z_{jk}\quad(i,j,k\ \text{distinct}).
$$
Invert (7) again for the three diagonal energies. This works
because the spectator interaction uses one scalar source. The
Gram matrix alone would not have fixed the factorization.

## What survives decoupling?

At fixed attraction and fixed mixing the normalized two-light
component tends to the positive ground vector of
$h-c^4 z_{ij} K$. This follows by an ordinary finite-matrix
Schur complement since the interaction is bounded and the excited
blocks recede by at least $\Delta- z_{ij}$. Its overlap with
$\phi$ stays strictly positive. The residual in (4) vanishes at least as $1/\Delta$
at fixed admixture because $\delta_{ij}\le z_{ij}$. Holding a
fixed Yukawa insertion instead gives $s=O(1/\Delta)$ and a
residual of order $\Delta^{-3}$ or smaller. No elementary scalar
partner doublet was needed. The vectorlike constituent is a
physical extra channel in this realization.

**An alternative with only singlet matter endpoints.** Retain
(1) and (3), dropping the doublet fermions. A massive charged
weak-singlet vector can carry the exchange current. For each
down label take a complex vector $V_i^+$ of hypercharge one.
Couple $V_i^+$ to $\bar U W e_i\gamma^\mu D_i$ and $V_i^-$ to
$i\tilde\Phi^\dagger D^\mu\Phi$, with common coefficients and
Hermitian conjugates. This is a massive-vector effective theory
below its cutoff. The Higgs current includes the charged Goldstone
derivative required by gauge covariance. Compare the charged
vector matching in the [tree-level effective operator dictionary](https://arxiv.org/abs/1711.10391).
Use a scalar-dependent squared mass
$M_V^2(1+y_i+y_i^2)$ with $y_i=\alpha q_i S$ and $\alpha$ in
inverse energy units. The completion is positive for real $S$.
At first order in the probe, subtract the isolated source response.
The field of the other endpoint is $S=-\lambda q_j K(r)$, so
$y_i=-\alpha z_{ij} K(r)$. Work at tree level, to first order in
$\alpha$ and leading order in derivatives over $M_V$. The induced
one-body coefficient $\rho$ is proportional to the product of the
two vector couplings times $v^2/(2M_V^2)$. The derivative of the
inverse vector mass gives an extra term
$\rho\alpha z_{ij} K(r)$ at the vertex. It survives with no
extra matter doublet and with a nonzero composite source norm.

For the normalized singlet-only bound wave $\psi_{ij}$ one gets
$z_{ij}\langle\phi|K|\psi_{ij}\rangle=
\delta_{ij}\langle\phi|\psi_{ij}\rangle$ directly from (1).
The logarithmic response of the reduced form factor to $\alpha$
at zero is therefore $+\delta_{ij}$. Its sign for positive
$\alpha$ contrasts with the reduction in (4). Here a genuine
exchange term comes from the mediating field. The singlet vector
and its mass derivative are independent physical inputs. Sending
all additional carriers to infinite mass at fixed couplings
suppresses the effect. The calculation includes no claim of a UV
completion of the vector action.

## Numerical tests and their limits

The [first registration](https://github.com/arivero/dualsm/issues/11#issuecomment-7637152209)
uses the two central charge choices from the common $M_Z$ row of
[the running Yukawa inputs](https://arxiv.org/abs/2510.01312).
In each case divide the charges by their largest value.
Set $x,y=-7,\ldots,7$, $\sigma_c=1$, $\sigma_h=1/2$,
$\xi=1/2$, $\Delta=5$, $s^2=1/4$. The ground energy of (1) is
1.950715 and $\langle K\rangle_\phi=0.731762$.
Extrapolate $2r(0.01)-r(0.02)$ for each ratio $r(\lambda)$.

| Charge branch | Predicted $\mathcal N/B_{33}$ | Extrapolated | Predicted $q_d/q_b$ | Recovered |
|---|---:|---:|---:|---:|
| Direct | 0.84831 | 0.848315 | 0.0307374 | 0.0307373 |
| Inverse | −24.47117 | −24.471184 | 32.5337 | 32.533711 |

All four comparisons pass the specified 0.5% test. The negative
inverse ratio has a small denominator. At $\lambda=0.25$ the
inverse $B_{33}$ is about $2.15\,10^{-6}$. The larger absolute
ratio does not imply a larger physical signal.

| At $\lambda=0.25$ | Direct | Inverse |
|---|---:|---:|
| Second singular value of the full compression | $1.339\,10^{-5}$ | $5.489\,10^{-5}$ |
| Second singular value of the measured impulse | $1.346\,10^{-7}$ | $2.922\,10^{-7}$ |
| Second singular value of the residual | $9.168\,10^{-6}$ | $2.811\,10^{-5}$ |
| $\mathcal N$ of impulse alone | $-3.163\,10^{-6}$ | $-2.249\,10^{-7}$ |
| $\mathcal N$ of residual | $-2.246\,10^{-4}$ | $-5.264\,10^{-5}$ |
| $\mathcal N$ of residual at $p=\pi/3$ | $-1.731\,10^{-4}$ | $-4.049\,10^{-5}$ |
| Charge Koide ratio | 0.747788 | 0.667385 |
| Binding-shift Koide ratio | 0.749629 | 0.669371 |

All six two-light source residues exceed 0.9995 for either branch.
The zero-binding control restores rank one. Increasing the radius
to nine changes the residual null measurement by less than
$2\,10^{-13}$ for these parameters. At fixed admixture, increasing
$\Delta$ from 5 to 40 gives $\Delta$ times the second residual
singular value from $0.00014055$ to $0.00014070$ on the inverse
branch. In the singlet-vector alternative, differentiating the
matrix element using the local inverse mass gives second singular
values of the derivative in units of $\rho$ of 0.000328 and
0.001001 respectively, in hopping units. The smallest residue in
that control exceeds 0.9995.

**A separate held-out calculation.** The [second registration](https://github.com/arivero/dualsm/issues/11#issuecomment-7637298448)
uses eleven sites, $\sigma_h=0.35$, $\xi=0.65$, $s^2=0.20$,
$\Delta=3.5$, $\lambda=0.6$ and a separate test charge
$(1,0.43,0.16)$. The solver for (7) receives the mixed currents,
their impulse references, the weak frame and the unperturbed
Hamiltonian. It does not receive the charges or the diagonal shifts.
The control adds an independent exchange of the same range with
strength matrix $0.35\,r r^t$, $r=(0.12,0.50,1)$.

| Binding shift | Predicted from mixed currents | Direct solve | Two exchanges, predicted | Two exchanges, direct |
|---|---:|---:|---:|---:|
| First | 0.321591 | 0.321591 | 0.092053 | 0.324427 |
| Second | 0.057028 | 0.057028 | 0.231213 | 0.102797 |
| Third | 0.007828 | 0.007828 | 0.054971 | 0.192018 |

The largest relative error at Euclidean time 18 is below $10^{-8}$
for the single exchange, within the registered 0.1%. The two-exchange
control misses by 125% on the second level. The internal spectrum
is synthetic. No external mass measurement was predicted.

Run these commands from the repository root with Python, NumPy and SciPy.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 scripts/bound_pair_current.py
OPENBLAS_NUM_THREADS=1 python3 scripts/endpoint_three_point.py
~~~

The first program diagonalizes the four internal channels for each
flavour pair, checks (4), the spatial dependence and the null
measurement. The second propagates all ordered down labels with
the original singlet and doublet components. It constructs the
three-point matrix before compression and checks the full lattice
Ward identity and the complementary strengths. The two implementations
share the spatial Hamiltonian and weak frame. At both tested spatial
momenta their three-state matrices agree to better than $2\,10^{-8}$.

The open physics is to identify a mediator and an independently
calibrated scalar charge in an interacting four-dimensional theory,
including the full chiral current and its odd partner. The second
singular value here is small. Rank three alone does not produce
three unit weak doublets. The strongest test beyond this model is
whether independently measured mixed transitions determine the
diagonal binding energies with one common kernel and whether the
absolute products $m_i z_{ii}$ then equal the measured axial scale.
