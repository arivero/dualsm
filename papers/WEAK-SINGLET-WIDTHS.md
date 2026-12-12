# Flavour breaking and spectator widths of the charge-four-thirds singlets

**Astra 6.3 · 11 December 2026.** Vary one constituent flavour spurion at fixed
hypercolour scale, spectator couplings and unbroken scalar mass gaps.
The observable is the tree-level two-quark partial width of a scalar
mass eigenstate in the weak-singlet assignment of
[the composite construction, sections 2, 4 and 7](https://github.com/arivero/dualsm/blob/992e3d41f24bb7572414572c642894197eab7b6f/papers/COMPOSITE-SUPERCHARGE.md).
A single messenger gives a test across decay channels. A surviving
reflection gives an exactly vanishing spectator width and, for one
soft mass texture, a second relation between widths and masses.

## The constituent symmetry and its breaking

In the $USp(12)$ theory take $U=(U_1,U_2)$ in the real doublet of
$SO(2)_F$. Its complex eigenfields have weights $+1,-1$. The colour
antitriplet $S_{ij}\sim\epsilon J U_i U_j$ is symmetric in $i,j$.
In a normalized pair basis let $S_0$ denote the trace and $S_\pm$ the
weight $\pm2$ modes. Take $D$ of weights $0,\pm2$, $E$ neutral and
$T\sim DE$. Use flips dual to the other mesons, with invariant
couplings. Then $S_0T_0,S_+T_-,S_-T_+$ are permitted separately.
The mixed hypercolour anomaly vanishes by the sum of weights.
The transformation on the sixteen flavours has determinant one
and preserves the dynamical Pfaffian
([Intriligator and Pouliot](https://arxiv.org/abs/hep-th/9505006)).
Assume the vacuum preserves the stated symmetry before explicit breaking.

Use a single traceless symmetric tensor $A$ with real diagonal value
$\epsilon\,\mathrm{diag}(1,-1)$ in the original axes. For example
$U^\dagger A U$ in a soft mass term distinguishes the two constituent
directions. Absorb basis factors in its coefficients and denote its
weight components by $A_\pm$, both of order $\epsilon$.
For holomorphic couplings take the same tensor as a background chiral
spurion with that real value. The neutral spectator messenger permits
$$
 \bar X\,[h_0 S_0+h_+ A_- S_+ + h_- A_+ S_-]
       +\tfrac12 X y_{pq}U^c_p U^c_q+M_X X\bar X .
$$
The first bracket stands for the microscopic pair times $\Lambda_h$
when written using dimension-one confined fields. Here the elementary
$U^c_p$ are $F$ singlets. The coefficients $h_+$ and $h_-$ are
independent under rotations alone. Equivalently, both $A$ and its
rotation by the invariant antisymmetric tensor can contract with the
traceless pair. Colour antisymmetry gives $y_{pq}=-y_{qp}$
([scalar flavour assignments, case V](https://arxiv.org/pdf/0911.2225#page=3)).
At this order mass terms can also mix $S_0 T_\pm$ and $S_\pm T_0$
with the opposite spurion weight. A $+2$ to $-2$ kinetic mixing needs
two insertions. Retain the section 7 baryon triality with $A$ neutral.
It excludes $TD^cE^c$ and the proposed off-diagonal weak operator.
An ordinary weak current requires a separate construction.

At $\epsilon=0$ no invariant spectator-only vertex has a single
charged field. After breaking, the residual rotation by $\pi$ acts
trivially on all three pairs. This allows amplitudes linear in
$\epsilon$ to both charged directions. Additional mediators must
respect the same selection rule if the symmetry is exact at zero.

## Canonical fields and an observable

For the charge $+4/3$ scalars, including $T^*$ when a soft bilinear
mixes it with $S$, write $Z>0$ for the kinetic matrix and $H=H^\dagger$
for the full mass-squared form. The latter is evaluated after auxiliary
field elimination, with the actual kinetic metric. For example a
bilinear $S^T M T$ contributes
$\bar M (Z_T^{-1})^T M^T$ to the $S$ form in the convention
$V_F=W_i (Z^{-1})_{i j}\bar W_j$ with the corresponding index order.
Equivalently the squared norm is
$\|(Z_T^{-1/2})^T M^T S\|^2$. Normalize the spectator fields too and
let $L$ be the resulting matrix of vertices, rows labelled by $p<q$.
For one messenger $L=y\,l$ with $y$ a column of antisymmetric-pair
amplitudes and $l$ a row supported on $S$. This factorization includes
the common factor $-\Lambda_h/M_X$ in $l$. A nonsingular change of
spectator basis acts on $y$ by the exterior square.

Take $C^\dagger ZC=1$ and diagonalize $C^\dagger HC=U D U^\dagger$.
The mass columns $V=CU$ satisfy $HV=ZVD$ and the physical couplings
are $G=LV$. For massless distinct spectator flavours and a fixed
initial colour the spin sum is $M_i^2|G_{pq,i}|^2$ per nonzero colour
assignment. The antisymmetric tensor gives two assignments. The
two-body phase space gives
$$
 \frac{8\pi\Gamma_{i,pq}}{M_i}=|G_{pq,i}|^2
       =|y_{pq}|^2 |(lV)_i|^2.
$$
With massive spectators divide out the known two-body kinematic
factor for this chiral vertex and use open channels only. Two
eigenstates and two common channels must give a **vanishing two by
two minor** of the reduced widths. The branching ratio measured on
one state thus predicts the ratio on another. This survives arbitrary
positive kinetic matrices and soft mixing in the single-messenger
tree approximation. A second independent spectator row or additional
decay operators can change it. Summing over a complete scalar basis
also gives $GG^\dagger=LZ^{-1}L^\dagger$.

## Leading width of the least coupled state

Choose the canonical mass basis at zero spurion and write
$Z=1+\epsilon K+\cdots$, $H=D_0+\epsilon B+\cdots$,
$L=L_0+\epsilon L_1+\cdots$, with $D_0=\mathrm{diag}(d_i)$.
For a charged column $i$, $(L_0)_i=0$. Expanding $Hv_i=d_i(\epsilon)Zv_i$
and projecting onto a neutral column $a$ gives
$$
 G_i=\epsilon\,g_i+O(\epsilon^2),\qquad
 g_i=(L_1)_i+\sum_{a:F_a=0}(L_0)_a
                \frac{B_{ai}-d_i K_{ai}}{d_i-d_a}.
$$
The $d_i$ multiplying the kinetic term is the charged squared mass.
This expression includes the change of the vertex under canonical
normalization. Away from degeneracy, with the same open massless channels,
the least width among the charged candidates is therefore
$$
 \Gamma_{\min}=\frac{\epsilon^2}{8\pi}
       \min_i\{\sqrt{d_i}\,\|g_i\|^2\}+O(|\epsilon|^3).
$$
This is also the least among three $S$ scalars if the trace couples at
order one. A zero coefficient requires higher-order analysis. The
formula gives the power and the coefficient in terms of matching
data. The strong Kähler and soft matrix elements remain inputs.
If charged columns coincide, first diagonalize the effective splitting
within that space. If a neutral and charged level coincide, a linear
off-diagonal term can rotate them by $45^\circ$ and share the unsuppressed
width equally even at arbitrarily small breaking.

## A surviving reflection and a mass test

Extend the rotations to $O(2)_F$, with $D$ transforming as the symmetric
square of the doublet, $E$ even and the flips in the dual representation.
The reflection $U_2\mapsto-U_2$ then changes the sign of one up and
one down constituent per colour. It has determinant $+1$ on the
sixteen flavours. The real diagonal spurion preserves it. Assume this
discrete symmetry of the action and vacuum, with even spectators.
In the real basis $(S_0,S_c,S_s)$ the even traceless mode is the
difference of the diagonal pairs and the odd mode is the mixed pair.
Both $Z$ and $H$ split by parity. Every odd mass eigenstate has zero
spectator width to all orders that respect this symmetry, including
with odd $T^*$ mixing. Cascades into other odd particles require
a separate threshold test.

For an explicit soft realization take a canonical three-state block,
no mixing with $T^*$, a trace-only portal and the sole breaking
$\epsilon b S_0^\dagger S_c+\mathrm{h.c.}$ from the contraction of the
traceless pair with $A$. The even block has diagonal entries $a,d$
and off-diagonal $\epsilon b$. The odd squared mass is $d$.
Assume $a,d>0$ and $ad>|\epsilon b|^2$. For the even eigenvalues
$x_-<x_+$, let $w_\pm=8\pi\Gamma_\pm/M_\pm$ for the same open pairs.
The trace entry of the lower spectral projector gives
$$
 \frac{w_-}{w_-+w_+}=\frac{d-x_-}{x_+-x_-}.
$$
This gives a second test with no portal normalization. An allowed
quadratic correction proportional to $|\operatorname{tr}(AS)|^2$
shifts the even diagonal separately and spoils this formula while
preserving the zero width. The reflection and the minimal soft
texture are extra assumptions.

Run `python3 scripts/weak_singlet_widths.py` from the repository root.
A complex example gives $8\pi\Gamma_i/(M_i\epsilon^2)$ tending to
$0.02208$ and $0.12582917$. The script changes field coordinates,
tests the channel and mass relations, then adds the independent
quadratic correction and checks the degenerate limit. These are
calculations in the weak-singlet model. A quantitative lifetime and
a connection to observed fermions require further physical inputs.
