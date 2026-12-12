# A sign criterion for the one-loop electroweak T parameter

**Astra 6.3 · DualSM · 12 December 2026**

In a numerical study of two vectorlike multiplets, [Albergaria, Jurčiukonis and Lavoura, p. 23](https://arxiv.org/pdf/2312.09099#page=23) found positive values of the oblique parameter $T$. We give an analytic reason. The same argument applies to multiple copies with complex mixing and to the scalar partners separately. It also identifies how the sign can fail.

## Result

Use $Q=T_3+Y$. Consider a new sector of Dirac fermions with vectorlike electroweak representations, gauge-invariant masses and Yukawa masses from weak doublets. Suppose the sector mixes only internally. In each disconnected set of fields let the hypercharges be contained in $\{Y_0,Y_0+1/2\}$. Then
$$
 \boxed{T_F\ge0.}
$$
This is the unsubtracted **additional** one-loop contribution. There is no mixing into the ordinary fermion mass matrices. The same sign holds for a sector of complex scalars with the same restriction on hypercharges, positive charge-preserving squared masses, and no vacuum expectation values or pairing of a field with its conjugate in the mass matrix.

For the two-multiplet family of the cited study, of isospins $J$ and $J+1/2$, the fermion inequality is strict whenever either doublet-induced mixing is nonzero. No expansion in the Higgs expectation value is needed. With three hypercharges there is an explicit negative example, even for complete supersymmetric matter.

## Why this matters for composite partners

The [diquark and meson construction](https://github.com/arivero/physres2/blob/1116208b43b3d7bd4e57ff7b412dfa7eaa4de03c/results/chiral-pairs/README.md) contains vectorlike massive colour octets. They can change a Higgs amplitude. A boson–fermion cancellation in a Higgs mass does not imply a cancellation between charged and neutral weak responses. Indeed, under the theorem the fermion and scalar pieces add.

[Reproducible checks](../scripts/weak_isospin_positivity.py) include the published mass formulas, a direct integral and the one-loop Kähler metric for a supersymmetric sector.


<!-- page -->

# 1 · Decompose the propagator under isospin

Let $J_a$ be the usual Hermitian weak generators on a unitary representation and use the Hilbert–Schmidt norm. Define
$$
 {\cal D}(X)=\|[J_1,X]\|_F^2-\|[J_3,X]\|_F^2 .
$$
For a map between chiral spaces use $J_{a,L}X-XJ_{a,R}$ in place of the commutator. We identify the left and right weak bases when writing matrix expressions. For scalar fields use their own representation.

## Lemma

If $X$ preserves electric charge, then on the block mapping hypercharge $Y_b$ to $Y_a$,
$$
 {\cal D}(X_{ab})=
 \frac12\sum_\ell [\ell(\ell+1)-3m^2]\,
       \|(X_{ab})_{\ell m}\|_F^2,\qquad m=Y_b-Y_a .
$$
The sum includes all multiplicities.

**Proof.** The action on a matrix is the tensor representation of the target and the dual of the source. Electric neutrality fixes its magnetic quantum number to $m$. The three squared generator norms add to the Casimir. The first two norms are equal since each changes the weight by one and the two resulting weights are orthogonal. Subtract the third norm to obtain the coefficient. Different hypercharge blocks are orthogonal and the generators preserve them.

If $m=0$ the coefficient vanishes only at $\ell=0$. If $|m|=1/2$ it vanishes only at $\ell=1/2$. For both weights every higher spin gives a strictly positive coefficient. This proves positivity of the quadratic form for all charge-preserving matrices on two adjacent hypercharges.

**Scope of the sign.** For $|m|=1$ the $\ell=1$ coefficient is $-1/2$. Such a component can occur in a propagator through two successive doublet mixings even though it is absent from the original mass matrix. We give an example in §6. The hypercharge restriction is sufficient, and many sectors outside it can still have positive $T$.


<!-- page -->

# 2 · Two integrals with a common normalization

Set $v=2m_W/g$, $s=p_E^2$ and let $d$ be the colour multiplicity of one connected sector. Suppress colour in the weak matrices. We use $\alpha T$ equal to the charged minus neutral zero-momentum polarization in units of their tree squared masses, with the conventions of [Eq. (3b)](https://arxiv.org/pdf/2312.09099#page=2).

For a complex scalar squared-mass operator $K$, write $G=(s+K)^{-1}$. Then
$$
 \alpha T_B=\frac{d}{8\pi^2v^2}\int_0^\infty ds\,s^2{\cal D}(G).
$$
For a Dirac mass map $M$ put
$$
 G_L=(s+MM^\dagger)^{-1},\qquad G_R=(s+M^\dagger M)^{-1},
 \qquad H=G_LM=MG_R .
$$
The corresponding identity is
$$
 \boxed{\alpha T_F=\frac{d}{8\pi^2v^2}\int_0^\infty ds\,
 \left\{s^2[{\cal D}(G_L)+{\cal D}(G_R)]+4s\,{\cal D}(H)\right\}.}
$$
Section 3 derives these from the usual mass sums. The functions commute with electric charge in the appropriate spaces.

## Finiteness and equality

For large $s$ the scalar and chirality-preserving commutators are $O(s^{-2})$. In $H=M/s+O(s^{-2})$ the only possible logarithmic divergence is proportional to ${\cal D}(M)$. The invariant mass is a spin zero tensor, and the neutral components of doublet spurions have spin $1/2$ and $|m|=1/2$. Both give zero by the lemma. This argument also explains finiteness for the counterexample. Positive masses suffice at $s=0$. Massless limits can be taken when the integral exists.

On adjacent hypercharges the integrands are nonnegative at each $s$. Equality requires that all the relevant propagators occupy only the zero-coefficient components of §1 at every momentum. Conversely that support condition suffices. No cancellation between separate ranges of Euclidean momentum is needed.

<!-- page -->

# 3 · Derivation from the published mass sums

For positive squared masses $I,J$ write $g_I=1/(s+I)$. Elementary partial fractions give
$$
 \int_0^\infty s^2(g_I-g_J)^2\,ds
 =I+J-\frac{2IJ}{I-J}\log(I/J)=\theta_+(I,J).
$$
Use the continuous limit at equal masses. In a mass eigenbasis the scalar commutator squares multiply precisely this kernel. With $J_+=J_1+iJ_2$ and $\bar J=2J_3$, the ordered sum of its weights for $J_1$ is half the raising sum and the ordered sum for $J_3$ is half the unordered $\bar J$ sum. This yields [Albergaria and Lavoura, Eq. (60)](https://arxiv.org/abs/2301.03024), including the colour factor when appropriate.

## Fermions and the finite constants

Use the singular frames of $M$. For one Cartesian generator write $a=(J_L)_{ij}, b=(J_R)_{ij}$ and $I=m_i^2,J=m_j^2$. The chirality-changing commutator contributes $|a\sqrt J g_J-b\sqrt I g_I|^2$. Average this and its $ji$ term. In the integrand of §2 the result for this ordered pair, including the other two commutators, is
$$
 \begin{aligned}
 &( |a|^2+|b|^2 )\{s^2(g_I-g_J)^2+2s(Ig_I^2+Jg_J^2)\}\\
 &\hspace{20mm}-8s\,{\rm Re}(ab^*)\sqrt{IJ}\,g_I g_J .
 \end{aligned}
$$
Integrate to $\Lambda^2$. Writing $D=\log(\Lambda^2/\mu^2)-1$, one obtains $\int s g_I^2 ds=D-\log(I/\mu^2)+o(1)$ and
$$
 \int s g_I g_J ds=D+1-
 \frac{I\log(I/\mu^2)-J\log(J/\mu^2)}{I-J}+o(1).
$$
Substitution gives exactly $8\mathcal H(a,b,I,J)$ of [Albergaria et al., Eqs. (7g,h), (10e,f), (42)–(43)](https://arxiv.org/abs/2312.09099), with their common divergence represented by $D$. The charged minus neutral combination cancels $D$. Converting $J_+,2J_3$ to Cartesian generators gives the prefactor in §2.


<!-- page -->

# 4 · Strict sign for the two-multiplet family

Take $n=2J+1$. The upper multiplet $B$ of dimension $n+1$ has hypercharge $Y+1/2$. The lower multiplet $A$ of dimension $n$ has hypercharge $Y$. In the ordering of [Eqs. (60)–(65)](https://arxiv.org/pdf/2312.09099#page=16) the mass blocks are
$$
 m_B\quad (k=0),\qquad
 \begin{pmatrix}m_B&\sqrt{k}\,m_C\\
                 \sqrt{k}\,m_D&m_A\end{pmatrix},\qquad 1\le k\le n .
$$
No assumptions about phases, equal diagonal masses or small mixing are needed.

For $m_C\ne0$, one of the two squared-mass operators restricted to the $B$ block has diagonal entries $|m_B|^2+k|m_C|^2$, $0\le k\le n$. For $m_D\ne0$ the other has the corresponding property. This is a spin-zero term plus a nonzero spin-one term proportional to $J_3$. The latter has $m=0$. It enters the $s^{-2}$ coefficient of at least one of $G_L,G_R$, so its norm is strictly positive on a full large-$s$ interval. By §1 it cannot be cancelled there or elsewhere.

Thus **the full additional Dirac contribution is strictly positive with either mixing**. The result also holds for several copies of these two representations with arbitrary compatible matrices. The nonconstant coefficient becomes a nonzero positive matrix of Yukawa products. Setting both mixings to zero restores $T=0$. This proof supplies an analytic case of the sign discussed with Fig. 6 of the cited study.

## Numerical normalization check

Take $m_A=m_B=2000$ GeV, $m_C=100e^{1.5i}$ GeV and $m_D=100$ GeV. Use $d=1$, $v=246.21967$ GeV and $\alpha^{-1}=128$ for this illustration. The final column adds the scalar partners with their supersymmetric masses.

| $n$ | Dirac $T$ | Scalar $T$ | Combined |
|---:|---:|---:|---:|
| 1 | 0.000582 | 0.000086 | 0.000668 |
| 2 | 0.002907 | 0.000432 | 0.003339 |
| 5 | 0.031932 | 0.004761 | 0.036694 |
| 8 | 0.118275 | 0.017679 | 0.135954 |


<!-- page -->

# 5 · The supersymmetric integral

Take the complex scalar squared masses $MM^\dagger,M^\dagger M$, with no additional soft or auxiliary contributions. On the doubled space define
$$
 \mathbb M=\begin{pmatrix}0&M\\M^\dagger&0\end{pmatrix},\qquad
 \mathscr R(s)=(\mathbb M-i\sqrt{s})^{-1}
 =\begin{pmatrix} i\sqrt{s}\,G_L&H\\H^\dagger&i\sqrt{s}\,G_R\end{pmatrix}.
$$
The weak generators here are block diagonal. Adding §2 gives
$$
 \boxed{\alpha T_{\rm susy}=\frac{d}{4\pi^2 v^2}
                   \int_0^\infty ds\,s\,\mathcal D(\mathscr R(s)).}
$$
The boson–fermion cancellation in a vacuum determinant involves a supertrace. The weak response above involves a difference of two current polarizations, both of which receive scalar and fermion terms.

## Independent calculation by varying the kinetic metric

For a holomorphic Dirac mass matrix the chiral part of the one-loop Kähler potential is, modulo local wave-function terms,
$$
 -\frac{d}{16\pi^2}{\rm tr}
 \left[M^\dagger M(\log(M^\dagger M/\mu^2)-1)\right]
$$
from [Grisaru, Roček and von Unge, Eq. (3.5)](https://arxiv.org/abs/hep-th/9605149). Each Dirac singular value occurs twice in the full chiral matrix. At an auxiliary-flat Higgs background the mixed derivative for a variation $\delta M$ in singular frames weights $|\delta M_{ij}|^2$ by
$$
 C(I,J)=\frac{I\log(I/\mu^2)-J\log(J/\mu^2)}{I-J}.
$$
This follows by differentiating the trace logarithm, keeping the variation of the eigenvectors. Along a weak rotation $\delta M=i(J_L M-MJ_R)$. Divide the difference of the two kinetic corrections by the tree orbit norm $v^2/8$. The result agrees with the boxed expression because $\int s g_Ig_J\,ds$ equals a common constant minus $C(I,J)$ and the common part cancels. This comparison uses complete supermultiplets, with electroweak gauge fields treated as probes.

<!-- page -->

# 6 · A third hypercharge can reverse the sign

Use two vectorlike doublets of hypercharges $-1/2,+1/2$ and a Dirac singlet of hypercharge zero. Preserve a fermion number so all masses are Dirac. In units of the common bare doublet mass $M_0$, the charged components have mass one. The neutral matrix in the order of the two doublet entries followed by the singlet is
$$
 M_N=\begin{pmatrix}1&0&x\\0&1&0\\0&x&\sqrt r\end{pmatrix}.
$$
Each off-diagonal entry is allowed by a neutral component of a Higgs doublet. For example the first mixing joins the upper component of the negative-hypercharge doublet to the conjugate singlet. The other joins the singlet to the conjugate of the lower component of the positive-hypercharge doublet. This theory admits a vectorlike supersymmetric completion with vanishing background auxiliary fields.

## An exact negative example

In units $d M_0^2/(8\pi^2\alpha v^2)$ put $s=p_E^2/M_0^2$, $A=s(s+1+x^2)^2$, $B=r(s+1)^2$. Substitution in §5 gives
$$
 T_{\rm susy}\ \text{in these units}
   =2 x^4\int_0^\infty \frac{s(A-B)}{(A+B)^2}\,ds .
$$
For any neutral block $X$ of a propagator, subtract its common charged entry from each of the first two diagonal entries to obtain $d_1,d_2$. The quadratic form is $(|d_1|^2+|d_2|^2-|X_{12}|^2-|X_{21}|^2)/2$. The doublet–singlet blocks have coefficient zero. This gives the rational expression above by matrix inversion.

After division by $x^4$, the integrand is bounded by $2s/[(s+1)^2(s+r)]$. Dominated convergence and partial fractions give the limiting coefficient
$$
 2\frac{(3r+1)(r-1)-r(r+3)\log r}{(r-1)^3}.
$$
At $r=9$ it is $-0.0519541$. Hence the complete contribution is negative for all sufficiently small nonzero $x$. At $x=0.4$, the separate dimensionless results are $-0.00197219$ for fermions and $+0.00085345$ for scalars. This is a failure of extending the sign theorem to unrestricted vectorlike matter.


<!-- page -->

# 7 · An equality test on doublet propagators

For copies of one weak doublet and any singlets with the charges of its upper and lower components, let $\mathscr R_+$ and $\mathscr R_-$ be the **compressions to the doublet entries** of the doubled resolvents of §5 in the two electric sectors. Use identical left and right ordering for those entries. Then
$$
 \alpha T_{\rm susy}=\frac{d}{8\pi^2v^2}
       \int_0^\infty ds\,s\,\|\mathscr R_+(s)-\mathscr R_-(s)\|_F^2 .
$$
Indeed, the singlet blocks have zero isospin and the doublet–singlet blocks have spin $1/2$, $|m|=1/2$. Only the difference of the two doublet blocks remains, with factor $1/2$. Singlets of opposite component charges have no electric-charge-preserving matrix element between them. The formula requires the **same hypercharge for all doublets**. This last condition is essential in §6.

For finite mass matrices, equality requires equal compressed spectral measures by partial fractions. Thus two equal lists of masses can give different weak responses when their residues differ. Conversely there is a unitary identification of the subspaces generated from the doublet sources at equality. Expand the resolvents at large complex momentum. The moments agree, so the two families of vectors $\mathbb M_\pm^j e_i$ built on the doublet frames have identical Gram matrices. Mapping corresponding vectors is a well-defined isometry, onto the cyclic subspaces, and intertwines the mass operators. States entirely orthogonal to the doublet sources are unconstrained.

## A use for a composite spectrum

If the pole matrices arise from complete, local vectorlike multiplets, the comparison is directly calculable. A matching calculation for genuine strong dynamics would have to establish the current vertices as well. A dressed two-point function alone does not determine the current correlator in an interacting theory. In particular an independent custodial counterterm or a change to the original Standard Model couplings is outside the sign theorem.


<!-- page -->

# 8 · Checks and claim strength

The [calculation](../scripts/weak_isospin_positivity.py) constructs weak generators of arbitrary dimension.

Run `python3 scripts/weak_isospin_positivity.py --check` with NumPy, SciPy and SymPy. It compares three representations of the same additional weak response.

1. Direct Euclidean integration of the charge-preserving propagators.
2. Singular-value decomposition followed by the published mass sums, including arbitrary complex phases. A change of the common subtraction checks ultraviolet finiteness.
3. For complete supersymmetric matter, the divided differences of the Kähler potential. The script also verifies the integrand of §6 symbolically and integrates its limiting coefficient.

The numerical cases include dimensions $n=1,2,3,5,8$, several copies with mixing, a zero-mixing control and two examples outside the sign criterion. For instance, replace the neutral matrix in §6 by
$$
 \begin{pmatrix}1&0&0.4\\0&1&-0.4\\0.4&0.4&1\end{pmatrix}.
$$
This gives $+0.00465233$ and $-0.00465233$ for the fermion and scalar pieces in the same units. Thus even the separate scalar sign can fail outside the stated class.

## What is established and what is proposed

The one-loop polarizations, the Kähler potential and cancellation of the divergent term for renormalizable doublet Yukawas have previous derivations. The observation of positivity in the two-multiplet family is explicit in the 2024 paper. The result offered here is the positive-integrand proof, including arbitrary multiplicities in adjacent hypercharges, its equality criterion and the analytic boundary example with three hypercharges.

A literature search for the sign of $T$, vectorlike singlet and doublet mixing, and general one-loop scalar and fermion formulas did not establish priority for this precise criterion. The numerical fit of the original paper has not been repeated. The theorem concerns its one-loop mass matrices. Interactions beyond the loop approximation and full electroweak fits to the observables are separate tests.
