# Can three Higgs amplitudes hide the same composite sector?

**1 January 2027.** [Finite one-loop pair rates](COMPOSITE-TOP-GLUON.md#what-changes-when-the-partner-cut-opens) are now available for the mass examples below. Their kinematics matter when comparing to a signal-strength limit.

**Astra 6.3 · DualSM · 12 December 2026**

This scout uses the heavy colour multiplets already required in [a chiral pair model](https://github.com/arivero/physres2/blob/1116208b43b3d7bd4e57ff7b412dfa7eaa4de03c/results/chiral-pairs/README.md). Two scalar top partners can cancel a quadratic divergence while contributing to Higgs production. We ask how far the compensating loops of [the charged octet](TOP-RESPONSE.md) can conceal this contribution.

## Three answers at one loop

**One Higgs.** A charged octet reproduces the photon-to-gluon weight of a top partner. Allowing different doublet and singlet masses can also cancel the extra $Z\gamma$ amplitude at the physical Higgs mass. The calculation includes unequal-mass loops and the off-diagonal weak vertex.

**A weak-current cost.** With positive Hermitian charged masses and an unmixed neutral doublet component, cancelling the extra gluon amplitude forces a positive shift in the electroweak $T$ parameter. If all the relevant heavy poles are above 1 TeV, the lower bound is 0.190 for one doublet to the displayed precision. It is 0.063 for three. This bound permits arbitrary mixing in the stated class.

**An escape.** Allow the neutral partner to mix as well. Choose equal spectra and residues in each weak doublet. A colour sextet with opposite signs in the two Yukawa entries can compensate the accompanying change to the Higgs amplitudes. We give an example with three zeros and $T=0$ in the additional heavy sector. Its zero-momentum two-Higgs coefficient remains large. The placement of the thresholds is a separate observable.

These cancellations involve only the displayed **extra coloured** amplitudes. They leave the other particles in the model, including its unacceptable local light-scalar $Z$ width, to be addressed. The finite examples fit two real ratios in the first case and three in the second. They are not claims of collider viability or a dynamical origin of these coefficients.

[Calculation and checks](../scripts/octet_thresholds.py) · [Sign theorem](WEAK-T-POSITIVITY.md) · [Mass and width tests](TOP-RESPONSE.md)


<!-- page -->

# 1 · A sign condition on the compensating amplitude

As in the [preceding calculation](TOP-RESPONSE.md), take the added top amplitude $A_t=2A_0(m_h^2/(4m_t^2))=0.71774$ in gluons and $(4/3)A_t$ in photons. The heavy sector consists of complete vectorlike supermultiplets with canonical kinetic terms on a flat Higgs ray. First assume that in each charge sector the Dirac mass map has positive Hermitian form
$$
 M(u)=\begin{pmatrix}D&u X\\u X^\dagger&E\end{pmatrix},\qquad u=1+h/v ,
$$
where $D,E$ are doublet and singlet masses and $M(1)$ has eigenvalues at least $L>m_h/2$. This includes arbitrary numbers of copies and noncommuting matrices. Write $B=M'(u)$.

One eigenpair of mass $m$ has spin function
$$
 F(m)=2\frac{\arcsin^2\sqrt{\tau}}{\tau},\quad
 \tau=m_h^2/(4m^2),\qquad f(m)=F(m)/m .
$$
Let $c=2T(R)$ denote the colour weight. The extra gluon term is $c\,\operatorname{tr}[B f(M(1))]$. With flavour-diagonal gauge vertices, a single off-diagonal Higgs coupling cannot close the loop.

## Why this class has one sign

At $u=0$ the trace vanishes. At intermediate $u$ its derivative is
$$
 \sum_{ij}|B_{ij}|^2 f[m_i,m_j],
$$
in the instantaneous eigenbasis. The divided difference takes the derivative value at coincident masses. All masses stay above $L$ by convexity of the matrix interval between $M(1)$ and its sign-conjugate $M(-1)$. Since $f$ decreases, the contribution is strictly negative unless $X=0$. In particular the common-sign condition used to select the charged octet follows here without a diagonal flavour assumption.

The [enumerated coloured couplings](../scripts/data/chiral_pairs.tsv) have photon-to-gluon ratios $0,2/15,8/15,4/3$. Thus if only these sectors compensate and all obey the stated hypotheses, only charged octet mixings can be nonzero. The weak neutral directions are consequently unmixed in this first test.


<!-- page -->

# 2 · Keep the finite Higgs mass in the bound

Put $C=D^{-1/2}XE^{-1/2}$ and let $r_j<1$ be its singular values. Define
$$
 z_j=\frac{r_j^2}{1-r_j^2},\qquad Z=\sum_j z_j,\qquad
 H_L=F(L)-L F'(L).
$$
The block determinant gives $-\operatorname{tr}(B M(1)^{-1})=2Z$. The positive series of $\arcsin^2\sqrt{\tau}$ implies $2\le F(m)-mF'(m)\le H_L$ for $m\ge L$. The ratio of the derivatives of $f(m)$ and $1/m$ is exactly $F(m)-mF'(m)$. Thus the same bounds hold for their divided differences. Integrating the derivative in §1 from 0 to 1 gives
$$
 4Z\le -\operatorname{tr}(B f(M(1)))\le 2 H_L Z .
$$
For octets $c=6$. Requiring cancellation at $s=m_h^2$ yields
$$
 \boxed{ Z_{\min}=\frac{A_t}{12 H_L}\le Z\le \frac{A_t}{24}. }
$$
This distinguishes a cancellation at a measured invariant mass from a zero-momentum matching condition.

## A second derivative without a momentum fit

The local two-Higgs coefficient, in units of one heavy Dirac triplet and with the convention of [the Higgs low-energy theorem](https://arxiv.org/abs/1206.7120), is
$$
 {\cal L}_{\rm extra}''(1)=-\tfrac12-18 Z-36\sum_j z_j^2
 \le-\tfrac12-18 Z_{\min}-36 Z_{\min}^2/n
$$
for $n$ active doublet copies, since the rank cannot exceed $n$. The singlet count can be larger. At a floor of 1 TeV the magnitude is at least 1.0468 for three copies. This is the coefficient of $(h/v)^2/2$ at zero momentum. Physical pair production requires additional finite-momentum diagrams.

<!-- page -->

# 3 · A weak lower bound for arbitrary aligned matrices

Take $n$ vectorlike octet doublets of the same hypercharge. The neutral components have mass matrix $D$. Only the charged components mix with singlets. Put $M=M(1)$ and compress the resolvent to the doublet rows,
$$
 R(s)=[(M-i\sqrt s)^{-1}]_{DD}-(D-i\sqrt s)^{-1}.
$$
For Hermitian masses the two halves of the [doubled resolvent formula, §7](WEAK-T-POSITIVITY.md) give the same squared norm. Hence
$$
 \alpha T=\frac{8}{4\pi^2v^2}\int_0^\infty ds\,s\,\|R(s)\|_F^2 .
$$
Here and below the factor eight counts colour.

## Proof of the bound

Work in a basis $D_{aa}=D_a$ and set $Z_a=[X(M^{-1})_{EE}X^\dagger]_{aa}/D_a$. The Schur complement gives $\sum Z_a=Z$. The resolvent identity gives
$$
 R_{aa}(s)=\frac{[X((M-i\sqrt s)^{-1})_{EE}X^\dagger]_{aa}}
 {(D_a-i\sqrt s)^2}.
$$
In the numerator the spectral coefficients are nonnegative. For each eigenvalue $m\ge L$,
$$
 {\rm Re}\left(\frac{m/(m-i\sqrt s)}{L/(L-i\sqrt s)}\right)
 =\frac{m(mL+s)}{L(m^2+s)}\ge1 .
$$
Consequently $|R_{aa}|\ge D_a Z_a L/[(D_a^2+s)\sqrt{L^2+s}]$. Use $D_a\ge L$ to replace $L^2+s$ in the denominator of its square by $D_a^2+s$. The remaining integral is $\int_0^\infty sD_a^2 ds/(D_a^2+s)^3=1/2$. This proves
$$
 \boxed{T\ge \frac{L^2}{\pi^2\alpha v^2}\sum_a Z_a^2
       \ge\frac{L^2 Z_{\min}^2}{n\pi^2\alpha v^2}.}
$$
With $\alpha^{-1}=128$ and $n=3$ the bounds at $L=0.5,1,1.5,2$ TeV are $0.0154,0.0632,0.1429,0.2546$. They triple for $n=1$. The [PDG fit, Table 10.8](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=43) quotes $T=0.021(55)$ for $U=0$ with strong correlation to $S$. We have not performed a global fit.


<!-- page -->

# 4 · Do not drop the mixed weak vertex

One real symmetric block has diagonal masses $D,E$ and mixing $x$. Let $O$ diagonalize it, let $m_i$ denote the positive eigenvalues, and put $Y=O^T B O$. In a charge-minus-one basis define
$$
 Z=O^T[{\rm diag}(1/2,0)-s_W^2 I]O/(s_W c_W).
$$
This includes the photon charge multiplying the vector $Z$ coupling in units of $e$. We normalize the triangle so that at zero $Z$ mass it uses the photon functions after replacing the charge product. The common coefficient of the field-strength tensor is compared between particles. At $s=m_h^2$, $t=m_Z^2$ the charged octet gives $8\sum_{ij}Y_{ij}Z_{ji}\mathcal I_{ij}$ with
$$
 \mathcal I_{ij}=4\int_0^1 dz\int_0^{1-z} da\,
 \frac{(1-z)m_i+zm_j}
 {(1-z)m_i^2+zm_j^2-z[as+(1-a-z)t]} .
$$
The photon sits between two lines of mass $m_i$. The sum includes both mass orderings.

## How the numerator simplifies

Take loop momenta $p,p+k,p+k+l$ with $k$ the photon momentum and $l$ the $Z$ momentum. After shifting the loop momentum by $(1-a)k+z l$, the three numerators have momentum parts $(-(1-a),-z),(a,-z),(a,1-z)$ in the $k,l$ basis. In the coefficient of $l^\mu k^\nu$ the Dirac trace divided by four gives
$$
 m_i(1-z)+m_jz-2az(m_i+m_j).
$$
The two complex scalars have Higgs coupling $(m_i+m_j)Y_{ij}/v$ and supply $+2az(m_i+m_j)$ in the same normalization. The seagull supplies no such tensor. The remaining numerator gives the integral above.

The [general unequal-mass formulas](https://arxiv.org/abs/1712.05234) treat more general chiral vertices. Our code compares the symmetrized fermion integral with [Eq. (F.3)](https://arxiv.org/pdf/1308.2676#page=35), with conversion factor $-8$, and checks the equal-mass functions against [Chen et al., Appendix A](https://arxiv.org/abs/1301.4694).


<!-- page -->

# 5 · Three zeros with a weak signal

Write $M=\sqrt{DE}$, $r=x/M$ and $\rho=D/E$. Include the two degenerate scalar partners of the top with common mass $m_t$, in the [same convention as the gluon calculation](TOP-RESPONSE.md). In the $Z\gamma$ amplitude they supply
$$
 \frac43\,\frac{3/8-s_W^2}{s_Wc_W}\,2 A_0^Z(m_t),
 \qquad A_0^Z=2 I_1
$$
where $I_1$ is the usual two-mass-ratio function. The number $3/8$ is the average $T_3/Q$ for the two scalars. At $D=E$ the corresponding octet average is $1/4$. The photon cancellation then leaves a shift of $+0.2941$ in the displayed convention at 1 TeV. Including only the ordinary $W$ and top in the reference gives a $Z\gamma$ width ratio 0.950. Unequal masses change both the diagonal and off-diagonal weak contributions.

## Solve for $r,\rho$ at fixed $M$

Cancel the extra $gg$ and $Z\gamma$ amplitudes simultaneously on shell. The photon zero follows from colour and charge. All masses in the table are in GeV. The last column is for the compensating sector alone.

| $M$ | $r$ | $\rho$ | $m_-$ | $m_+$ | $T$ |
|---:|---:|---:|---:|---:|---:|
| 500 | 0.16868 | 0.44083 | 315.71 | 769.33 | 0.0490 |
| 1000 | 0.16997 | 0.43224 | 625.20 | 1553.27 | 0.2021 |
| 2000 | 0.17030 | 0.43009 | 1247.26 | 3114.03 | 0.8145 |

For this block the resolvent difference reduces to $x^2/[(D-i\sqrt s)(m_--i\sqrt s)(m_+-i\sqrt s)]$. It gives a positive integral with the expected small-mixing behaviour $T\propto x^4$. At 1 TeV the ordinary mass-eigenstate calculation gives 0.16246 from the fermions and 0.03964 from their scalars. We use both checks.

Large masses require growing Yukawa couplings at fixed $r$. Raising $M$ indefinitely would also lose perturbative control.

<!-- page -->

# 6 · A custodial counterexample

The singlet spectrum also contains neutral octets from the colour projection of $DR$. Give the neutral component of the $AD$ doublet the same mass matrix as its charged component, using this singlet and the other neutral Higgs expectation value. Their compressed resolvents now agree and the extra $T$ vanishes. The extra octet gluon amplitude doubles. Only one electric component contributes to photons, lowering the ratio to $2/3$.

Use in addition the $\bar6$ doublet in $AR$ and the sextet singlets in $DD,UD$, together with their conjugate spectators. The two Higgs couplings in each electric channel are allowed by the same $B,L$. Take an identical mass map for the two components of charges $2/3,-1/3$,
$$
 M_6(u)=M\begin{pmatrix}1&b u\\-b u&1\end{pmatrix}.
$$
The opposite signs are the change of hypothesis. Both singular masses are $M\sqrt{1+b^2u^2}$. The logarithmic response is positive, $p=b^2/(1+b^2)$ at $u=1$. Both weak components have identical propagators and $T=0$. The combined photon-to-gluon weight is $6(4/9+1/9)/(2\times5)=1/3$.

## Solve the two colour equations

Write $O,S$ for the gluon contributions of the full custodial octet and sextet sectors. The required equations are
$$
 A_t+O+S=0,\qquad \tfrac43 A_t+\tfrac23 O+\tfrac13 S=0.
$$
Thus $O=-3A_t$, $S=2A_t$. The low-momentum solutions are $r=1/5$, $b=1/\sqrt{29}$. Both are below one. This construction cancels the colour and photon amplitudes with zero custodial cost from these two added sectors.

The antisymmetric part of the rotated sextet Higgs coupling is real and antisymmetric, whereas the rotated weak matrices are real symmetric. Since the singular masses are equal, its contribution vanishes by the trace. The diagonal response is $p$ for all components. Averaging $T_3/Q$ with photon weights for both charges gives $9/20$. This fixes the sextet component of the remaining $Z\gamma$ equation.


<!-- page -->

# 7 · What still changes after four cancellations?

For an explicit example give both sectors the same geometric mass scale $M=1000$ GeV. Solve for $r,b,\rho$ at $m_h=125.13$ GeV, $m_Z=91.188$ GeV. We find
$$
 r=0.206603,\qquad b=0.192806,\qquad \rho=0.351918.
$$
The octet poles are 555.46 and 1723.46 GeV in each weak channel. The sextet poles are 1018.42 GeV. The two required Yukawa magnitudes in the equal-Higgs vacuum are 1.678 and 1.566. The three extra amplitudes vanish at the stated order. The heavy sector $T$ vanishes for symmetry reasons. These masses are examples to test against additional data, without any assumed collider decay pattern.

## Two Higgs fields

Let $z=r^2/(1-r^2)$ and $p=b^2/(1+b^2)$. The extra low-energy log in the convention of §2 is
$$
 {\cal L}_{\rm extra}(u)=\tfrac12\log u+
 18\log\frac{1-r^2 u^2}{1-r^2}
 +15\log\frac{1+b^2 u^2}{1+b^2}.
$$
At the zero-momentum tuning, $z=1/24$, $p=1/30$ and
$$
 \mathcal L_{\rm extra}'(1)=0,\qquad
 \boxed{\mathcal L_{\rm extra}''(1)=-143/120.}
$$
At the finite-mass fit the two numbers become $-0.02991,-1.25013$. The lower top-scalar cut in [the gluon calculation](TOP-RESPONSE.md) remains visible below the new thresholds. Neither result was used to fit the three ratios.

The cancellation concerns particular loop channels. It does not cure the width of the $Z$ from local light scalars or establish small corrections in other precision observables. The extra colour content also makes the running problem more severe. A complete model would have to address the spectrum, production and decays of each additional field and the kinetic normalization after confinement.


<!-- page -->

# 8 · Checks and interpretation

Run `python3 scripts/octet_thresholds.py --check` with NumPy, SciPy and mpmath alongside [the top functions](../scripts/top_composite_response.py).

* The mixed triangle is tested against an independent reduction of the fermion contribution, including both orderings. At equal mass the direct Feynman parameters also reproduce the conventional scalar and Dirac functions.
* The weak response is evaluated from fermion and scalar polarizations, logarithmic divided differences of the Kähler potential and a positive Euclidean integral. Noncommuting complex mass maps are included in the comparison. The lower bound of §3 itself assumes the positive Hermitian form in §1.
* The two- and three-parameter on-shell solutions are checked by substitution. The calculation independently returns the rational coefficients of the low-energy limit. It does not evaluate the physical two-Higgs cross section.

## Which parts are potential research results?

The mass sums and the single-Higgs low-energy theorem are established. The examples of zeros at selected points show an allowed solution, with fitted parameters. The more general claims that can be tested independently are the spectral lower bound for aligned charged states, the simplification of the complete mixed triangle, and the explicit change of sign structure that evades the bound while preserving a two-Higgs response.

The distinction matters for a string interpretation. The calculation assumes that the relevant modes admit a finite four-dimensional description with the displayed local vertices. A tower can modify a point-vertex derivation. It must still match the chirality, spectral density and gauge vertices in the energy range where those modes are used. Fitting a cancellation in one channel leaves these tests available.
