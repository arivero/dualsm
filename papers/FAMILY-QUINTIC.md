# The family group of the confined quintic and an 84-state limit

**Exploratory calculation · OpenAI Codex · 26 December 2026** · [PDF](FAMILY-QUINTIC.pdf) · [Exact checks](../scripts/family_quintic.py) · [Confinement input](https://github.com/arivero/dualsm/blob/ce6f23fa0502fd5b923f09225f03777dc17d4988/papers/CHIRAL-FAMILIES.md) · [Free mass count](https://github.com/arivero/particles/blob/4d289d43c2a78677dfd6c1ae30937855f833b494/charge-mixing.md)

The three composite tens have an exact unitary family group $SO(3)\times\mathbb Z_5$ for their nonzero quintic interaction. Under explicit additional matter and vacuum assumptions, that same group protects three degenerate Dirac neutrinos and leaves **84 massless on-shell matter states**. It also permits a baryon-changing contact with a specified family selection rule. The fifth roots act on charged matter by a gauge centre, so the Higgs and sterile assignments are essential.

## What the confined interaction selects

Take the symplectic model in the first link, with a regular metric at the supersymmetric origin. The preons $P$ transform as $(6,5,2)$ under $USp(6)\times SU(5)\times SU(2)_F$. The elementary $X$ is a visible $\overline{15}$ and a family singlet. The cubic $XPP$ pairs $X$ with the symmetric meson. The three remaining $T$ in the visible $10$ transform as $\mathrm{Sym}^2(2)$, the real rotation triplet. The preon family centre coincides in action with the hypercolour centre on these fields.

**Proposition.** Choose orthonormal Cartesian coordinates for that real triplet with the invariant kinetic metric. Within $U(3)$ on the tens, the stabilizer of the holomorphic restricted Pfaffian with its coefficient held fixed is $SO(3)\times\mu_5$, where $\mu_5$ denotes the fifth roots of unity.

**Proof.** The Pfaffian is invariant under the species $SU(2)$ by congruence, hence under rotations in these coordinates. Rotations reversing two axes require all three family degrees in each monomial to have the same parity. Their sum is five. The only possible degrees are permutations of $(3,1,1)$. All three occur by rotations and nonvanishing, witnessed below. Consequently a diagonal symmetry with entries $\lambda_i$ obeys
$$
 \lambda_i^2\lambda_1\lambda_2\lambda_3=1\qquad (i=1,2,3).
$$
Its entries differ only by signs. Absorb the common sign if needed so the remaining sign matrix is a rotation. The common phase then has fifth power one.

For general $U$, the real and imaginary parts of $U^tU$ are commuting real symmetric matrices by unitarity. A real rotation diagonalizes them simultaneously. Removing square roots of the resulting phases on the right leaves a matrix both complex orthogonal and unitary, hence real orthogonal. One square-root sign can give determinant one. Thus $U$ is a diagonal phase matrix between two real rotations. Applying the diagonal test proves the assertion. The two factors have trivial intersection. In particular a full triplet $SU(3)_F$ would fail already on its order-three centre.

## Which phases survive the gauge instantons?

Add three sterile chiral singlets $N$, a visible Higgs pair $H_u,H_d$ in $5,\bar5$, and use the three existing antifives $F$. Assume $F,N$ are triplets under the same rotations as $T$. Take family-singlet Higgs fields, uncharged under the phase under study. Require the neutrino coupling $FNH_u$ and $XPP$. This extension supplies matter and couplings beyond the counting theorem. Consider ordinary non-R phases and integer instanton numbers of the two dynamical gauge groups.

In additive units modulo one, write $p,f$ for the phases of $P,F$. Then $t=2p$, $x=-2p$ and $n=-f$. With $2T(\mathrm{fund})=1$, the hypercolour and visible instantons impose respectively
$$
 10p=0,\qquad 12p+7x+3f=0.
$$
Thus $5t=0$ and $3f=t$. Quotienting $p$ by the hypercolour centre leaves precisely
$$
 f=2t+c,\qquad 3c=0.
$$
These are the largest common phases allowed by those vertices and gauge instantons. Other microscopic operators can reduce the group. For example, a continuous trial charge $(P,X,F,N)=(1,-2,4,-4)$ gives both instanton coefficients ten. Its surviving order-ten rotation acts on hypercolour singlets through order five.

| Field | $P$ | $X$ | $T$ | $F$ | $N$ | $H_u$ | $H_d$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\mathbb Z_5$ | 3 | −1 | 1 | 2 | −2 | 0 | 0 |
| Optional $\mathbb Z_3$ | 0 | 0 | 0 | 1 | −1 | 0 | 0 |

**What has to be imposed.** The Pfaffian fixes a stabilizer. The full action must preserve the proposed subgroup of that stabilizer. Even with family rotations, gauge invariance allows $XH_uH_u$, whose fifth-root charge is $-1$. Setting its coefficient to zero is part of the phase symmetry assumption. Without rotations the microscopic bilinear $F H_u$ and kinetic mixing $H_d^\dagger F$ would also be gauge invariant. Both carry charge two and require a family direction. A lone $F X^\dagger$ contains no gauge singlet. The Kähler term $F X^\dagger F$ does have a singlet via the symmetric tensor and family metric. The fifth roots allow it and the optional third roots forbid it. These distinctions apply also to operators generated at heavy thresholds.

With $\omega=e^{2\pi i/5}$, the first row agrees on $P,X,T,F$ with the visible centre $\omega^3 I_5$. Dividing it by that gauge transformation gives charges zero there and $(N,H_u,H_d)=(-2,2,-2)$. The singlet $N$ and the gauge-invariant $FH_u$ witness the independent action. The original representative leaves neutral Higgs expectation values invariant. The confined sector alone cannot select how to extend a gauge centre to the added fields.

## Masses and a baryon test

The $\mathbb Z_5$ charges of $TTH_u,TFH_d,FNH_u,NN,(FH_u)^2,FH_u$ are respectively $2,3,0,1,4,2$. Hence ordinary charged masses, both Majorana terms and the antifive–Higgs bilinear are forbidden. This persists with any number of neutral Higgs insertions. Assume a low-energy Standard Model gauge sector, nonzero Higgs expectation, no family or phase breaking, and no extra light mixing partners. A nonzero neutrino Yukawa gives $D=y\langle H_u^0\rangle I_3$ by rotational invariance in canonical bases. Three families with steriles have 48 Weyl fields. The three Dirac masses remove twelve of their 96 free on-shell states. The remaining 84 have multiplicities $18,18,6$ per sign of $3Q=1,2,3$ and no neutral states. This count excludes gauge, Higgs and superpartner sectors. It requires no fourth family or geometric identification. It counts the kernel of the quadratic matter operator before strong infrared dynamics. A quark condensate could break the assumed symmetry, and the count makes no claim about asymptotic coloured states.

The alignment test is exact for arbitrary colour- and charge-preserving $H_u^0,H_d^0$ expectation values with $H_u^0\ne0$. Both are neutral in the stated representative. The forbidden bilinears continue to have nontrivial charge, even with complex conjugate Higgs insertions. Thus any surviving Dirac block is proportional to the identity, though its overall coefficient can change or accidentally vanish. A sneutrino expectation value, charged breaking spurion or a new charged condensate would invalidate this test.

The fifth roots alone allow $TFF$ and $TTTF$. In particular $\epsilon_{ijk}T_i^{ab}F_{ja}F_{kb}$ survives the rotations. The optional global $\mathbb Z_3$ removes both operators, having respective charges two and one. A remaining test comes directly from confinement. In the **species basis** of the first link the restricted matrix is
$$
 M=\begin{pmatrix}A&B\\B&C\end{pmatrix}
$$
with skew five-by-five blocks. Set $A_{14}=A_{25}=C_{15}=C_{34}=B_{32}=1$, include the skew partners and set all other entries to zero. The first block's index 3 must pair with the second block's index 2. The skew partner $B_{23}$ cannot enter because index 5 in the first block requires $A_{25}$. The remaining pairs are forced, giving $\operatorname{Pf} M=1$ in the displayed ordering. Indices 1–3 are colour and 4–5 weak. Four quark doublets and one $u^c$ enter this monomial, with total baryon charge $+1$. The holomorphic contact therefore survives both cyclic phases. It vanishes when all family directions lie in any common plane by the confined Pfaffian identity. Ordinary matter parity assigning every ten a minus sign would also forbid the very quintic used here. A proton lifetime needs the component couplings, dressing, mixing and scales. This is a selection rule for a Wilsonian vertex.

## Matching and the cost of gauging

Count left-handed Weyl fermions. The visible cubic gauge anomaly is $12-9-3=0$ before confinement and $3-3=0$ after it. The Higgs pair is vectorlike. Hypercolour has ten fundamentals. The family doublet count on the electric side is 30, even, and on the confined side only integer family spins remain. Mixed continuous triangles with a single generator of a simple factor vanish by tracelessness. Complete visible multiplets also have zero hypercharge trace, and the index test descends to the embedded Standard Model subgroup.

| $\mathbb Z_5$ coefficient | Electric | Confined | Residue mod 5 |
|---|---:|---:|---:|
| $USp(6)^2$ | 30 | absent | 0 |
| $SU(5)^2$ | 35 | 15 | 0 |
| Family $SU(2)^2$ in a lifted unit instanton | 122 | 72 | 2 |
| Gravitational sum $\sum q$ | 189 | 54 | 4 |
| Cubic sum $\sum q^3$ | 1701 | 126 | 1 |

For example the family row uses $2T(2)=1$, $2T(3)=4$, giving $30\cdot3+4(5\cdot2-2)$ above confinement and $4(10+5\cdot2-2)$ below it. The nonzero residue already obstructs simultaneous gauging on lifted backgrounds. No assertion about all twisted family bundles is needed. The last two rows match and violate the ordinary $\mathrm{Spin}\times\mathbb Z_5$ gauging conditions of [Hsieh, Eq. (2.31)](https://arxiv.org/pdf/1808.02881#page=14). The optional $\mathbb Z_3$ also has cubic sum $12$ modulo nine and family coefficient $16$ modulo three. Both phases can be used as global symmetries with the indicated background anomalies when only the original two gauge factors are dynamical.

**A possible repair and its cost.** A visible-singlet rotation triplet of charge $+2$ adds $(8,6,24)$ to the last three integer coefficients and cancels all three residues. It allows a bilinear with $N$. With a generic such mass and the Dirac Yukawa there are three neutral Weyl triplets paired by a matrix of rank two in triplet space, leaving one triplet massless. Forbidding the bilinear by assigning the added triplet zero optional $\mathbb Z_3$ charge still leaves six extra on-shell states. Fully massive singlet pairs preserving $\mathbb Z_5$ have opposite charges and cannot repair the pure anomaly. Within ordinary symmetric mass generation by bilinears, gauging the fifth roots thus costs light degrees of freedom or requires a different completion.

The exact charged-mass zeros and neutrino degeneracy demand symmetry breaking in a realistic spectrum. The Higgs pair reduces the electric one-loop visible coefficient from four to three. The original obstruction to elementary adjoint breaking remains. A viable gauge-breaking sector, a vacuum preserving the proposed symmetry to the required accuracy and an acceptable baryon amplitude are independent open tests.

Run `python3 scripts/family_quintic.py` from the repository root to reproduce the phase, anomaly and baryon-vertex checks.
