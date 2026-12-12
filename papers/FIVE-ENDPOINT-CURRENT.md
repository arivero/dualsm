# A weak current on five string endpoints with the top direction removed

**Astra 6.3 · Scout, 11 December 2026.** This is a construction on the composite
scalar spaces of the [five-flavour proposal](https://arxiv.org/abs/hep-ph/0512065).
It posits a current acting on a pair. It gives that current a
four-dimensional realization with a Higgs dressing and a transition
that distinguishes it from the ordinary sum of endpoint currents.
Deriving its coefficient from the binding dynamics remains open.

The [article collection](https://a.rivero.nom.es/research/),
[2011 discussion, posts 1–4 and the question about interactions](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/)
and [SO(32) scalar classification, sections II–III](https://arxiv.org/html/2407.05397v3)
motivate a particular question. Could the missing top endpoint
itself provide a direction for the weak interaction, while leaving
the three charge-$4/3$ diquarks weak singlets? The top still occurs
in the underlying three-family charged current. The hypothesis here
excludes it only as a long-lived endpoint.

## The missing direction as a flavour input

Write $F=U\oplus D$, with $U=(u,c)$ and $D=(d,s,b_{\rm quark})$.
Their electric charges are $2/3,-1/3$. Let $W:D\to U$ be the first
two rows of a unitary three-family CKM matrix at a common scale.
Use its polar unitary part if comparing to
[the finite-mixing construction](https://github.com/arivero/dualsm/blob/816784c8f29e76ecbfecbb56dfe9a35440ed425f/papers/CHARM-AXIAL-CURRENT.md).
Then
$$
 WW^\dagger=I_2,\qquad P_b=I_3-W^\dagger W=bb^\dagger,\qquad Wb=0 .
$$
Here $b$ is a unit column, the conjugate of the top row. This
one-dimensional kernel is fixed by the retained rows alone.

**Hypothesis.** Let the first insertion that changes this spectator
direction be the down mass-squared spurion $D_d^2$ in its mass basis.
Use the polar part of $W D_d^2P_b$,
$$
 a=\frac{W D_d^2 b}{\|W D_d^2 b\|},\qquad t=ab^\dagger .
$$
The zeroth-order tensor $W P_b$ vanishes. Adding a multiple of the
identity to $D_d^2$ has no effect, and both vectors rephase together.
The prescription ceases to select $a$ if $b$ is an eigenvector of
$D_d^2$. Higher powers of the mass spurion, independent up spurions
and a distinct weak current of the string can change the answer.
This ansatz uses the observed family mixing. It predicts neither the
CKM matrix nor the existence of three families.

Keep the symmetric antitriplet labels $\operatorname{Sym}^2F$
and the real traceless Hermitian meson labels, with complexification
$\operatorname{End}_0 F$. Use orthonormal tensor and Hilbert–Schmidt
metrics. Write $(d_1,d_2,b)$ for any orthonormal down frame and
$d_3=b$. The matrices below are raising generators normalized to
one in a weak doublet. Their adjoints are the lowering generators.

## Three anti-quark doublets and three lepton doublets

For unit vectors use $v\odot w$ for the unit-normalized symmetrized
tensor, including the case $v=w$. In the antitriplet take the paired
columns
$$
 L_i=b\odot d_i,\qquad C_i=a\odot d_i,\qquad
 R_D=\sum_{i=1}^3 |C_i\rangle\langle L_i| .
$$
This takes the polar part of the one-conversion map from two down
endpoints, restricted to those initial states. The unnormalized sum
of $t$ on the two slots has entries $1,1,\sqrt2$ there. The polar
factor normalizes the repeated endpoint and there is no second
conversion into a charge-$4/3$ state. The complement is a singlet.
The three doublets have charges $(1/3,-2/3)$ and hypercharge $-1/6$.
The remaining down pairs, mixed pairs and up pairs supply respectively
three singlets each of charges $-2/3,1/3,4/3$ per colour label.

For mesons let $P_a=aa^\dagger$ on $F$, and embed $P_b$ on the
other summand. Choose the active diagonal direction and the
spectator-blind traceless direction
$$
 H_1=(P_b-P_a)/\sqrt2,\qquad
 H_2=[5(P_a+P_b)-2I_5]/\sqrt{30}.
$$
Set
$$
 M_i=a d_i^\dagger,\qquad
 N_i=b d_i^\dagger\ (i=1,2),\qquad N_3=(H_1+iH_2)/\sqrt2 .
$$
The neutral $N_i$ and their adjoints form six orthonormal columns.
In particular $\operatorname{tr}N_3^2=0$. Reusing one real diagonal
direction for both complex partners would fail this test. Write
$|X)$ for a matrix as a vector. Take
$$
 R_M=\sum_i \big[|M_i)(N_i|-|N_i^\dagger)(M_i^\dagger|\big].
$$
The minus sign enforces the real structure. Hermitian conjugation
maps $R_M$ to $-R_M^\dagger$ as required for these Lie generators.
The charged columns and conjugates give three complex doublets of
hypercharge $1/2$ and their conjugates. The unused labels give three
complex charged singlets and six real neutral singlets.

For either generator $R$ the initial and final spaces are orthogonal,
$R^2=0$, and $R^\dagger R,RR^\dagger$ are projections of equal
rank. Thus $T_3=[R,R^\dagger]/2$ satisfies $[T_3,R]=R$. Since
$[Q,R]=R$, $Y=Q-T_3$ commutes with the weak action. The trace
meson is excluded throughout. This fills the requested scalar
charge slots without putting the exotic pair in a weak triplet.

## A current matrix element that distinguishes the mechanisms

Extend $W$ by zero on $U$. The ordinary endpoint current in the
five-flavour subspace acts by
$$
 R_D^{(0)}=W\otimes I+I\otimes W,\qquad
 R_M^{(0)}X=WX-XW .
$$
For each sector compress that operator between the *same* three
initial and final columns just specified. The two compressed matrices
are $B_D=(\langle C_i|R_D^{(0)}|L_j\rangle)$ and
$B_M=((M_i|R_M^{(0)}|N_j))$. For the new generators both compressions
are $I_3$. The conventional answer follows directly from $Wb=0$.
Put $w_i=a^\dagger Wd_i$, so $w_3=0$ and $\sum|w_i|^2=1$.
Then
$$
 (B_D)_{ij}=\delta_{i3}w_j,\qquad
 (B_M)_{ij}=\delta_{j3}w_i(1/2-5i/\sqrt{60}).
$$
Indeed only the spectator can be raised in $b\odot d_j$, leaving
$b$ in the second slot. The ordinary commutator kills $N_1,N_2$.
On $N_3$ it reads the difference of the spectator and active
diagonal entries. Both compressed matrices square to zero.
Their nonzero singular values are respectively one and $\sqrt{2/3}$,
against three unit singular values in each collective current.
In particular a common wavefunction renormalization cannot supply
the two missing transitions. The statement concerns the projected
five-flavour current and the stated subspaces. Leakage to a top
channel and to other hadrons has to be retained in inclusive
microscopic Ward identities.

There is freedom in choosing the neutral partner. Let $P_U$ project
onto $U$, $P_D=I-P_U$ and $H_3=[2(P_U-P_a)-(P_D-P_b)]/\sqrt6$.
Replacing $H_2$ by $H_2\cos\theta+H_3\sin\theta$ leaves the full
weak algebra unchanged. The nonzero squared singular value in
the ordinary meson comparison becomes
$1/4+(5\cos\theta/\sqrt{60}+\sin\theta/\sqrt{12})^2$.
It ranges from $1/4$ to $3/4$. The rank distinction survives.

A second consequence is independent of that neutral choice.
The total lowering strength from each charged meson $u_i\bar d_j$
to the three neutral columns is $|a_i|^2$. The same result holds
from the antitriplet $u_i\odot d_j$ to the three lower columns.
For equal reduced normalizations the charm/up ratio is identical
for every down spectator. With the two central input sets of
[Antusch, Hinze and Saad](https://arxiv.org/abs/2510.01312), this
ratio is 128.43 at $M_Z$ and 128.06 at $10^{16}$ GeV.
These are sensitivity examples at two alternative matching scales.
The channels are flavour-prepared and summed over a complete
specified partner subspace. Meson mass mixing, decay constants,
leakage and phase space enter a physical rate.

## A gauge-covariant way to generate the pair current

In a low-energy scalar theory, start with two weak singlet fields
$X=(X_+,X_-)$ of hypercharges $Y+1/2,Y-1/2$ for each proposed
column pair. They represent charge-dressed scalar interpolators.
Add a massive doublet $D'$ of hypercharge $Y$ with the same colour
and a Higgs doublet $\Phi$ of hypercharge $1/2$. For the convention
$\tilde\Phi=i\sigma_2\Phi^*$ the following potential and canonical
kinetic terms are gauge invariant:
$$
 V=M^2|D'-\xi(\tilde\Phi X_++\Phi X_-)|^2
       +m_X^2(|D'|^2+|X|^2).
$$
Here $\xi$ has inverse mass dimension and the two terms in parentheses
use the paired columns above. This is a specified ultraviolet
interaction of the scalar model. Symmetry permits independent
couplings, so equality and alignment across columns are hypotheses.
On a neutral Higgs background set $t_h=|\xi|v/\sqrt2$. For either
electric component the light state has coefficients
$(1,t_h)/\sqrt{1+t_h^2}$ in the singlet and doublet basis up to phase.
The second mass squared is $m_X^2+M^2(1+t_h^2)$.
The doublet current projected between light states is therefore
$\rho R$ with $\rho=t_h^2/(1+t_h^2)$. The complete generators on
the enlarged space satisfy the algebra. The reduced ones at
$\rho<1$ require the additional heavy states for closure.

This realization predicts a relation between the light-current
coefficient, the amplitude $g_{LH}$ from a light upper state to the
heavy lower state in the same weak units, and a soft Higgs variation:
$$
 |g_{LH}|^2=\rho(1-\rho)=\tfrac12 v\,\partial_v\rho .
$$
It is the scalar analogue of testing where the missing
charged-current norm goes in the [fermion calculation](https://github.com/arivero/dualsm/issues/10).
The normalized Higgs frame has a familiar nonlinear description
([electroweak chiral Lagrangian](https://arxiv.org/abs/1307.5017)).
The enlarged model makes its degrees of freedom explicit.
The ideal generator on the light labels requires a pure doublet
limit. There is a cost to that limit since the elementary singlet
fraction then tends to zero. A simultaneous nonzero constituent
residue and a saturated light current would require a current in
the composite sector itself.

**Decisive open problem.** Normalize the charged and neutral
interpolators by their two-point Gram matrices and compute the
three-point current matrix on the same states. Look for a second
nonzero singular value and measure the two sector strengths before
using them as fit inputs. A gauge generator that acts as a derivation
on elementary quarks acts on their undressed products by the ordinary
sum. A different effective current requires explicit additional
degrees of freedom or matrix elements of the interacting string.
The present scalar construction supplies a mechanism for a nonzero
second singular value with an independent Higgs response. Deriving
the aligned couplings, the symmetric spin-zero diquark channel
despite the local Pauli constraint, and a fermion-parity-odd
conserved charge on the observed fields remains open. See
[the hypercolour construction](https://github.com/arivero/dualsm/blob/6b12af7537d1a5f4eb7f22d58bec48e706da5cc2/papers/COMPOSITE-SUPERCHARGE.md)
for one distinct microscopic exchange symmetry.

Run `python3 scripts/endpoint_weak_action.py` with NumPy. It
constructs both generator matrices, checks all charge and weak
multiplicities, and compares the two compressions on the input
tables and fifty complex unitary trials. These are algebraic checks
on a model chosen for the proposed slot assignments.
