# Three chiral families from a bound on the visible gauge coupling

**Conditional construction for [DualSM #26](https://github.com/arivero/dualsm/issues/26), 26 December 2026** · [PDF](CHIRAL-FAMILIES.pdf)

[Exact checks](../scripts/chiral_families.py) run with `python3 scripts/chiral_families.py` from the repository root.

In a class of supersymmetric gauge theories, asymptotic freedom restricts the binding force to $USp(6)$ and its constituents to two visible fives. With the smallest spectator contribution to the visible beta function, the light matter is three composite tens and three elementary antifives. There is also a selection rule. A holomorphic five-field interaction vanishes on **every** two-dimensional family subspace, and can be nonzero on three. The family count changes if neutral constituents are allowed or if extra spectators can lift a ten.

## What goes into the count

Work in four-dimensional rigid $\mathcal N=1$ supersymmetry. Impose these microscopic rules.

1. The binding group is $USp(2N_c)$ with fundamentals alone, in the mesonic s-confining series. The flavour space $V$ of the fundamentals has dimension $D=2N_c+4$. Allow any sum of nontrivial $SU(5)$ representations in $V$. There are no $SU(5)$ singlets in $V$.
2. Gauge $SU(5)$ weakly at the confinement scale $\Lambda$. Require positive one-loop coefficients for both gauge groups, with $d\alpha^{-1}/d\log\mu=b/(2\pi)$.
3. For each $V$, allow hypercolour-singlet spectator fields. Cancel the visible gauge anomaly and give every charged exotic a quadratic superpotential mass at the symmetric origin. Among such completions minimize the total visible Dynkin index of the spectators. This maximizes the one-loop coefficient for the visible gauge field. It is an extra selection principle. Asymptotic freedom alone does not imply it.
4. Only after minimizing, retain solutions with nonzero chiral index in the ordinary matter representations, up to simultaneous charge conjugation. This order prevents adding an elementary family to a vectorlike theory to make the index nonzero.

Here a charged exotic is an $SU(5)$ multiplet outside $5,\bar5,10,\overline{10}$. Gauge singlets are irrelevant to the minimum. We take none and introduce no additional source of symmetry breaking. The vacuum is the supersymmetric origin of the confined theory, with a nonsingular positive Kähler metric. The result concerns the window above any strong scale of the visible theory and below the heavy meson mass. It makes no claim that the origin is a unique vacuum. Take the visible coupling as a weak probe when using the exact confinement result. The beta-function criterion concerns the one-loop gauge coefficients, leaving higher orders and a full ultraviolet completion open.

The physical change from [the orthogonal model](ORTHOGONAL-GAP.md) is in the statistics. Each meson is a chiral superfield, with a left-handed spinor made of one constituent scalar and one constituent fermion. Its chirality enters a gauge anomaly. The orthogonal model counts real scalar modes. Neither this model nor the [common-partner proposal](https://github.com/arivero/dualsm/issues/24#issuecomment-8054358417) realizes the original five-quark spectrum of #24.

## The rank and the charges

Normalize $T(5)=1/2$ and the cubic anomaly $A(5)=1$. Every nontrivial irreducible $R$ has $C_2(R)\ge12/5$, hence $T(R)=\dim(R)C_2(R)/24\ge\dim(R)/10$. The lower bound follows from the positive entries of the inverse Cartan matrix in the highest-weight formula, with the minimum at either end fundamental weight. Before adding any spectators,
$$
 b_5\le 15-(D-4)D/10.
$$
At $D=16$ the right side is already negative. The only nontrivial irreducibles of dimension at most 14 are the five and ten and their conjugates. Since $6\le D\le14$ is even, $D=10$ and $N_c=3$. The hypercolour coefficient is $3(N_c+1)-D/2=7$.

The confined coordinates transform as $\Lambda^2 V$. For a traceless generator with eigenvalues $x_i$ on $V$, the eigenvalues on this space are $x_i+x_j$ for $i<j$. Summing squares and cubes gives factors $D-2$ and $D-4$ relative to the original traces. In particular $A(\Lambda^2 V)=(D-4)A(V)$ equals the electric anomaly. The full list, up to conjugation, is short.

| $V$ | Mesons | Electric matter cost $6T(V)$ | Outcome |
|---|---|---:|---|
| $10$ | one irreducible of dimension 45 | 9 | Its conjugate costs 12, giving $b_5=-6$. |
| $5+\bar5$ | $10+\overline{10}+24+1$ | 6 | Zero index. The real adjoint admits a quadratic mass in the confined superpotential. |
| $5+5$ | $3(10)+15$ | 6 | The conjugate symmetric spectator costs $7/2$. |

The first row uses $\Lambda^2(\Lambda^2 5)$, the Young diagram $(2,1,1)$. In the second row a four-constituent operator suffices to mass the adjoint, or an elementary adjoint can pair with it through a cubic. Neither choice needs a chiral spectator. In the third row write $V=5\otimes U$. The multiplicity space $U$ has dimension two by the bound. The tens multiply $\mathrm{Sym}^2 U$ and the fifteen multiplies $\Lambda^2 U$.

The last row has electric anomaly 12. The obligatory $\overline{15}$ removes nine units, leaving three. Three $\bar5$ fields cancel it at cost $3/2$. This is the unique minimum in charged matter. Within that cost only fundamentals and at most one antisymmetric tensor fit, and a single $\overline{10}$ cancels just one unit. Thus $b_5=15-6-7/2-3/2=4$. No family triplet has been assigned to the elementary fields.

## Masses at the origin

Use the [Intriligator–Pouliot confined superpotential, Eq. (8)](https://arxiv.org/pdf/hep-th/9505006#page=6), as in [the earlier supercharge construction](COMPOSITE-SUPERCHARGE.md). Let $P$ denote the electric fundamentals, $J$ the invariant symplectic form, $M=P^tJP/\Lambda$ the dimension-one holomorphic coordinates, $S$ their symmetric visible tensor and $X$ the $\overline{15}$. The microscopic cubic $XPP$ contracts the two species antisymmetrically. In confined variables it gives
$$
 W=\lambda\Lambda X S-\frac{\operatorname{Pf} M}{4\Lambda^2}.
$$
The normalization of $S$ is absorbed in $\lambda$. At the origin all F and D terms vanish. The Pfaffian is quintic, so its Hessian vanishes there. For small nonzero $\lambda$ all 15 components of $S$ pair with $X$ at holomorphic mass $\lambda\Lambda$. A regular positive kinetic metric preserves this mass rank. It need not preserve the numerical mass. The other fields have no conjugate partners.

| Light left-handed fermions | Multiplicity | $SU(3)\times SU(2)\times U(1)_Y$ per copy |
|---|---:|---|
| Composite $10$ | 3 | $(3,2)_{1/6}+(\bar3,1)_{-2/3}+(1,1)_1$ |
| Elementary $\bar5$ | 3 | $(\bar3,1)_{1/3}+(1,2)_{-1/2}$ |

The anomaly is now $3-3=0$. There are no additional neutral mesons. This is a supersymmetric matter sector with scalar partners. It leaves the Higgs sector, breaking of the unified group, supersymmetry breaking and the fate of these scalars to be constructed.

**A constraint on symmetry breaking.** The four remaining units of one-loop gauge coefficient exclude an elementary adjoint, which costs five. In fact no extra elementary chiral multiplet with a nontrivial $SU(5)$ action can acquire a vacuum value preserving the standard $SU(3)\times SU(2)\times U(1)$ subgroup within that budget. The only possible irreducibles with $0<T<4$ are the five, ten, fifteen and their conjugates. To check this, $T\ge\dim(R)/10$ limits the dimension to less than 40, leaving only the adjoint and the symmetric cube and its conjugate in addition. They have indices 5 and 14. The allowed representations all transform nontrivially under the centre, contained in the Standard Model subgroup.

Gauging just the Standard Model subgroup from the start with these complete multiplets also fails the test. The subgroup indices for colour and weak isospin are still 11 in the electric theory, while the gauge contributions fall to 9 and 6. The resulting coefficients are $-2$ and $-5$. Boundary breaking or a different ultraviolet gauge sector changes the problem.

## A second consequence from confinement

With no further superpotential interactions, the equation for $X$ sets $S=0$. The equation for $S$ then fixes $X$. Since the first term of $W$ vanishes on this solution, the light superpotential is the restricted Pfaffian. In the two constituent directions write it as
$$
 -4\Lambda^2 W_{\rm light}
 =\operatorname{Pf}\begin{pmatrix}A&B\\B&C\end{pmatrix},
 \qquad A^t=-A,\quad B^t=-B,\quad C^t=-C .
$$
The three skew five-by-five matrices are the three tens. **If the three matrices satisfy any nontrivial linear relation, this Pfaffian vanishes.** Indeed the coefficients of the relation form a nonzero symmetric two-by-two tensor dual to the species indices. Over the complex numbers a change of species basis brings a rank-one relation to $A=0$ and a rank-two relation to $B=0$. Congruence multiplies the Pfaffian by a nonzero determinant. In the first case $(v,0)$ lies in the kernel for any $v\in\ker B$, and such a vector exists by odd dimension. In the second case both diagonal blocks are singular.

For a direct test set $A_{12}=A_{34}=C_{13}=C_{25}=B_{54}=1$, with the skew partners and all remaining entries zero. The only perfect matching pairs the two unused indices 5 and 4 across the blocks. The Pfaffian has absolute value one. By polarization the holomorphic contact coefficient vanishes for five external family directions in any common plane. The vanishing survives any common invertible change to canonical family coordinates. This is a property of the specified Wilsonian interaction before other deformations. It does not assert a zero of a full scattering amplitude. Treating the mesons as off-shell coordinates matters here. The Pfaffian enforces constraints on the moduli space.

## How the count can change

**Relax minimality.** Add $k$ conjugate tens and reduce the antifives to $3-k$, with $0\le k\le3$. Generic $X_{\overline{10}}PP$ couplings of rank $k$ give $k$ further massive pairs at the origin. The anomaly stays zero, $b_5=4-k>0$, and $3-k$ families survive. Adding one elementary $10+\bar5$ to the original model gives four families and $b_5=2$. Thus gauge consistency alone permits every count from zero to four in these examples.

**Allow a neutral constituent.** Take $V=5+1$, $N_c=1$. The mesons are $10+5$ and two elementary antifives cancel the electric anomaly. The visible five pairs with one antifive through a microscopic cubic, leaving one family. This also minimizes spectator cost for that choice of $V$.

**Can a symmetry replace minimization?** Preserve the full special unitary symmetry of each set of identical preons and require all spectators to be singlets under it. At $V=5+5$ the $15$ is a singlet and all tens form one irreducible triplet. No singlet spectator can remove a ten. The four-family example still works, so this escape requires a second premise excluding elementary families. It gives a sharp flavour test. With a family-singlet down Higgs $\bar5_H$ and family-singlet matter antifives the down Yukawa vanishes. One holomorphic triplet spurion $v$ gives at most rank one since the only covariant vector built from $v$ is $v$ times a function of $v\cdot v$. With two triplets $v,w$ the allowed columns include $v,w,v\times w$. Their determinant $(v\cdot v)(w\cdot w)-(v\cdot w)^2$ is generically nonzero. A completion must generate the independent directions and keep the spectator restriction while breaking this symmetry.

## Relation to existing models

[Csáki, Skiba and Schmaltz](https://arxiv.org/pdf/hep-th/9607210#page=12) obtained three composite tens in $Sp(6)$ with an antisymmetric hypercolour field. [Behbahani, Craig and Torroba](https://arxiv.org/pdf/1009.2088#page=11) give the symplectic chiral-index counting and examples with two fives and singlet preons. [Ramos-Sánchez et al.](https://arxiv.org/abs/2109.01681) study generation changes through confinement. The calculation here combines a bound over arbitrary visible constituent representations with a specified spectator cost and tests the resulting five-field vertex. The general origin of three families remains open. There is no extrapolation to nonsupersymmetric QCD.
