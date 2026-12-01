---
title: How many heavy masses does a symmetric up Yukawa require?
subtitle: A phase-uniform exclusion and a vectorlike SU(5) construction
date: 1 December 2026
---

A proposed common origin for the shapes of $y_d^{-1/2}$ and $y_u^{-1/4}$ uses one family factor in down quarks and two in up quarks. The quark spectrum and charged currents put different constraints on a mediator that occurs once and a mediator that occurs twice. At a common matching scale let the same family factor on both $10$ legs have the down Yukawa singular values, and let the up Yukawa be symmetric. **If a single inverse heavy matrix connects the legs, its three singular values must all differ**, for every choice of the two unmeasured phases. With central Standard Model inputs the smallest ratio of largest to smallest is 503.04 at $M_Z$ or 365.49 at $10^{16}$ GeV. A degenerate pair was possible with an independent right rotation in the earlier vectorlike texture. [Earlier CKM test and its one-split solution](https://github.com/arivero/dualsm/blob/b0d37c5/papers/FLAVOUR-MEDIATOR-CKM.md)

**A triplet of vectorlike $10+\overline{10}$ messengers with one exceptional mass can still generate the full symmetric up Yukawa.** Its inverse mass matrix occurs on each side of a universal Higgs vertex. We reconstruct the messenger and the canonical light states, and obtain a second prediction from the Higgs couplings. Summed over heavy mass eigenstates, the squared charm–heavy Higgs couplings must total at least $y_c(y_t-y_c)$. This prediction uses only light Yukawas. The explicit construction fits the quark data; the Higgs prediction awaits a heavy-sector measurement.

## 1. Which phases are observable?

Write $D=\operatorname{diag}(y_d,y_s,y_b)>0$, $u=(y_u,y_c,y_t)$, and let the physical CKM matrix $V$ have up rows and down columns. Use the down basis on the complete unified $10$, canonical kinetic terms, and the same family basis on both up legs. The single-matrix matching hypothesis is $Y=k_0 D A D$ with $A=A^T$. Normalize $|\det A|=1$, giving $k_0=(\prod_a u_a/(\det D)^2)^{1/3}$. Takagi factorization of $Y$ and the measured $Y Y^\dagger=V^\dagger\operatorname{diag}(u^2)V$ give all possibilities, up to external diagonal rephasings,

$$
 Y=V^\dagger\operatorname{diag}(u_a e^{i\phi_a})V^*,\qquad
 A=k_0^{-1}D^{-1}Y D^{-1},\qquad \phi_u=0.
$$

All $u_a$ are distinct. Their eigenspaces in $YY^\dagger$ are fixed complex lines; their two relative Takagi phases are free. The overall phase and down-field rephasings leave singular values invariant. These phases are conventional nuisance parameters for SM charged-current measurements and can be physical in the unified theory. The common-family basis matters. If an independent right unitary $W$ is retained after the last $D$, one can choose it to make a light representative symmetric without changing its left observables. The exclusion below tests an actual congruence, $DAD$. The number of $10$ legs and the existence of unified phases are established. [Unified heavy-family mixing, Barr and Chen](https://arxiv.org/abs/1511.05989) · [Symmetric up couplings in unified flavour](https://doi.org/10.1103/PhysRevD.99.035005) · [Two phases in SU(5)](https://arxiv.org/pdf/0807.2766#page=2)

## 2. A degenerate pair fails for every phase

Let $s_1\ge s_2\ge s_3$ be the singular values of $A$ and set $x=\|A\|_2$, $z=\|A^{-1}\|_2$. Their product constraint gives $(s_1,s_2,s_3)=(x,z/x,1/z)$. Both matrices are sums of three complex symmetric rank-one terms. With $f_{aj}=V_{aj}^*/d_j$ and $g_{aj}=V_{aj}d_j$, where $d_j=D_{jj}$,

$$
 A=\sum_a (u_a/k_0)e^{i\phi_a}f_af_a^T,\qquad
 A^{-1}=\sum_a(k_0/u_a)e^{-i\phi_a}g_ag_a^T.
$$

The norm of $ff^T$ is $\|f\|^2$. Call the three term norms $a_i$ for $A$ and $b_i$ for $A^{-1}$. Charm dominates $A$, up dominates $A^{-1}$. Define $x_-=\max(0,a_c-a_u-a_t)$, $z_-=\max(0,b_u-b_c-b_t)$, $x_+=\sum a_i$ and $z_+=\sum b_i$. The triangle inequalities and the determinant yield

$$
 \frac{s_1}{s_2}\ge\frac{x_-^2}{z_+},\qquad
 \frac{s_2}{s_3}\ge\frac{z_-^2}{x_+},\qquad
 \kappa(A)=s_1/s_3\ge x_-z_- .
$$

| Common scale | $a_u,a_c,a_t$ | $b_u,b_c,b_t$ | Lower bound on $s_1/s_2$ | Lower bound on $s_2/s_3$ |
|---|---|---|---:|---:|
| $M_Z$ | 1.760, 49.686, 20.061 | 19.580, 2.501, 4.392 | 29.33 | 2.250 |
| $10^{16}$ GeV | 1.552, 43.776, 25.566 | 22.131, 2.818, 3.419 | 9.781 | 3.563 |

We use the dimensionless SM $\overline{\rm MS}$ Yukawas and CKM parameters from the PDG-2024-input calculation of Antusch, Hinze and Saad, Eqs. (2.4)–(2.5) and Table 2. Their evolution includes low-energy threshold matching. These are two alternative scales for imposing the texture on the same underlying data. Supersymmetric, messenger and GUT threshold corrections require their own matching. Even varying all six Yukawas, three CKM mixing coordinates and the CKM phase independently across three of their published marginal errors, both adjacent ratios exceed **1.02** at both scales. This interval statement allows any covariance and assigns no probability to the box. It uses no information about the two unified phases. [Primary input tables](https://arxiv.org/html/2510.01312v2)

The stronger central-input minimization covers the full two-phase torus. The numbers in square brackets enclose the true minimum. The example phases use the standard CKM convention, in radians.

| Scale | Global $\min s_1/s_3$ | Witness $(\phi_c,\phi_t)$ | Witness $(s_1,s_2,s_3)$ |
|---|---|---|---|
| $M_Z$ | $[503.038,503.040]$ | $(3.580269,5.958695)$ | $(28.77878,0.60737,0.05721)$ |
| $10^{16}$ GeV | $[365.493,365.495]$ | $(3.626208,6.030891)$ | $(18.06320,1.12019,0.04942)$ |

These intervals quantify optimization accuracy for rounded central inputs. Experimental uncertainty is much larger. The obstruction concerns a single insertion $A\propto M^{-1}$ with matched end profiles. Under that hypothesis all three heavy singular masses are distinct and taking reciprocals preserves the spread. Reconstruction of a symmetric heavy sector from a hierarchical Dirac matrix, including possible level crossings in neutrino applications, predates this test. [Akhmedov, Frigerio and Smirnov](https://arxiv.org/abs/hep-ph/0305322)

## 3. The same messenger on both up legs

Suppose that the middle matrix is instead proportional to $L^T L$, with $L$ an inverse messenger mass matrix in common mass units. Give $L$ singular values proportional to $(1,1,r)$, $r>0$. Write $L=U S W$ after removing its overall normalization, where $U,W$ are unitary and $S=\operatorname{diag}(1,1,r)$. Up to a unitary congruence the middle matrix is $S C S$, $C=U^TU$. In the messenger bilinear mass basis $C$ is also the universal heavy-heavy Higgs vertex in units of its original coefficient.

**One exceptional bilinear mass suffices.** The product $SCS$ has a unit singular value. Indeed, there is a vector orthogonal both to $e_3$ and to $C^\dagger e_3$; on that vector $(SCS)^\dagger(SCS)$ acts as the identity. If $r>1$ both remaining singular values $a\le b$ are at least one, since each factor is norm-preserving or expanding. If $r<1$ both are at most one. Taking determinants gives $ab=r^2$. Expanding the squared Frobenius norm with $S^2=I+(r^2-1)e_3e_3^\dagger$ gives

$$
 1+a^2+b^2=1+2r^2+(r^2-1)^2|C_{33}|^2,
 \qquad |C_{33}|=\frac{b-a}{|1-r^2|}.
$$

Conversely, anchor any prescribed positive Takagi spectrum at its smallest member for $r>1$ or at its largest for $r<1$. The other two normalized singular values are $a,b$. The number $c=(b-a)/|1-ab|$ is between zero and one on either branch. Take $C=1\oplus\left(\begin{smallmatrix}c&\sqrt{1-c^2}\\\sqrt{1-c^2}&-c\end{smallmatrix}\right)$. This symmetric orthogonal matrix admits the unitary square root $U=(I+C)/2+i(I-C)/2$ with $U^TU=C$. The signed eigenvalues of its scaled two-dimensional block have opposite signs, product $-r^2$ and absolute difference of magnitudes $b-a$. Its singular values are therefore exactly $a,b$. A final unitary congruence $W$ takes the resulting matrix to the desired Takagi basis. This constructs the phases and the CKM eigenvectors as well as the spectrum. For a completely equal triplet one may take $r=1$.

For fixed determinant-normalized $A$ the requisite ratio of largest to smallest messenger bilinear mass is $z^{3/2}$ on the $r>1$ branch or $x^{3/2}$ on the $r<1$ branch. The allowed phase ranges and the same method used in §2 give the following global minima. These ratios characterize the unmixed bilinear; the physical heavy poles can shift when light families mix with it.

| Scale | Branch | Certified minimum of $z$ or $x$ | Bilinear spread at witness | Witness $(\phi_c,\phi_t)$ |
|---|---|---|---:|---|
| $M_Z$ | $r>1$ | $16.7492<\min z<16.7494$ | 68.548 | $(4.572150,5.534709)$ |
| $M_Z$ | $r<1$ | $28.6164<\min x<28.6167$ | 153.082 | $(3.171421,5.571877)$ |
| $10^{16}$ GeV | $r>1$ | $19.3923<\min z<19.3926$ | 85.398 | $(4.611217,5.532549)$ |
| $10^{16}$ GeV | $r<1$ | $17.9286<\min x<17.9288$ | 75.914 | $(3.200659,5.601006)$ |

A second consequence is independent of the selected phases or any minimization principle in nature. On $r>1$, $|C_{33}|\le1/a=x/z^2$. On $r<1$, $|C_{33}|\le b=z/x^2$. Combining the table with $x_+,z_+$ gives **$|C_{33}|^2<0.0650$ at $M_Z$ and $<0.0356$ at $10^{16}$ GeV** for either branch and all phases of the central inputs. This is the fraction of total squared Yukawa coupling in the exceptional row going to itself, with both family indices referring to matter legs in the *unmixed* messenger mass basis. The summed couplings to the two degenerate partners exhaust the rest. A calculation with the family mixing switched off, or a matching of all field-resolved couplings, tests this fraction. At finite mixing the corresponding physical vertices need the light–heavy rotation described next.

## 4. A canonically normalized quark-sector construction

The following tree-level construction is a scout: its spurion and messenger orientations are reconstructed from the quark data. Besides three chiral $T_i\sim10$ and $F_i\sim\bar5$, introduce two triplets of vectorlike pairs $(X,\bar X)$ and $(Z,\bar Z)$ in $10+\overline{10}$, with canonical ultraviolet kinetic terms. Write their holomorphic masses and Yukawa interactions as

$$
 \begin{split}
 W={}&M_0\bar X^T(G^{-1}X+P T)+M_0\bar Z^T(Z+P T)\\
     &+\tfrac12 y_* X^T X H_5 - Z^T F\bar H_5 .
 \end{split}
$$

$P,G$ are dimensionless family matrices, $M_0$ is a common unit of mass, and the group contractions use the usual $10\,10\,5$ and $10\,\bar5\,\bar5$ invariants. The common spurion couples to both channels. The $Z$ channel reads it out with a universal down coupling. The $X$ channel puts it on each side of $G^TG$. These couplings and the absence of further vertices specify the example. Vectorlike $10$ mixing and two factors in up versus one in down are longstanding unified flavour mechanisms. Here the heavy up Higgs vertex has equal singular values; an arbitrary central Yukawa would change the prediction. [Barr and Chen](https://arxiv.org/abs/1511.05989) · [Babu, Khanov and Saad, §2](https://arxiv.org/abs/1612.07787)

At zero electroweak VEV the massless directions have $X=-GPT$ and $Z=-PT$. Define $J=I+G^\dagger G$, $K=I+P^\dagger JP$ and $E=PK^{-1/2}$. The normalized light fields have

$$
 Y_d=E^T,\qquad Y_u=y_* E^T G^T G E.
$$

This is exact at tree level in the family mass mixings and gives the leading electroweak Yukawa vertex. For a desired $E=D$ and $I-DJD>0$, set $P=D(I-DJD)^{-1/2}$. Then $K=(I-DJD)^{-1}$ and $E=D$ identically. Thus the apparent freedom to write a holomorphic $DAD$ survives canonical normalization in an explicit part of parameter space.

Let $A=hL^TL$ be the reconstruction of §3 with $h=s_3$ or $s_1$ according to branch, and set $G=\sqrt{k_0h/y_*}\,L$. At both $r>1$ witnesses the simple choice $y_*=4$ gives $I-DJD>0$. The largest squared admixture of a light state in $X$ is $\|GD\|^2=0.690$ at $M_Z$ and $0.401$ at the high scale. The full six-by-nine vectorlike bilinear annihilates the three constructed, orthonormal light columns, and their Higgs vertices reproduce the target quark Yukawas. Treating the mixing as infinitesimal would miss the kinetic correction. For each witness the construction compares the four relative sign choices of the Takagi columns. At the $r<1$ witnesses the overlap condition $\|GD\|<1$ requires $|y_*|>43.65$ or $11.41$ for the least-mixed of these choices. The high-scale spread 75.914 is achieved to the precision shown by a further exact canonical witness at $y_*=12$, with squared $X$ overlap 0.952. Such a large Yukawa leaves radiative control open. The 85.398 example uses $y_*=4$. The global minimum with a specified perturbative cap on $y_*$ and finite loop matching is a separate problem.

### A light-to-heavy Higgs coupling measurable at finite mixing

Rotate all nine $10$ fields unitarily to the three light quark Takagi states and the six heavy mass states, still before electroweak symmetry breaking. Let $q_i$ be the projection of light column $i$ onto the three $X$ coordinates. Choose its phase so $y_i=|y_* q_i^Tq_i|$. Completeness of the nine columns and the rank-three universal $X X H_5$ vertex give

$$
 \sum_{H\,\mathrm{heavy}}|Y_{iH}|^2
  = |y_*|^2\|q_i\|^2-y_i^2
  \ \ge\ y_i(|y_*|-y_i)\ \ge\ y_i(y_t-y_i).
$$

The first inequality uses $|q_i^Tq_i|\le\|q_i\|^2$; the second uses $\|q_t\|\le1$. The inclusive charm–heavy Yukawa norm is therefore at least **0.05856 at $M_Z$** or **0.02537 at $10^{16}$ GeV**. The $y_*=4$ canonical witnesses give 0.20047 and 0.14566. The bound is parameter-free, including the unknown $y_*$. It is a statement about canonically normalized vertices to all heavy $10$ partners. Converting any accessible partial widths to it requires the Higgs projection, phase space and matching at the common scale. There are no measured heavy couplings to compare with this prediction.

## 5. What is settled and what remains open

The negative result tests one matrix hypothesis against quark masses and CKM observables and exhausts its two continuous phases. The two-insertion construction is one explicit escape, tested on both mass-order branches. Its heavy-sector coupling constraints offer independent tests. None of these numerical comparisons was registered in advance. The two mass orderings and scale choices are reported explicitly. The quark data determine neither unified phase, an absolute messenger scale, the down profile, nor an interaction that selects a particular orientation. Five exploratory alternative profiles (rescaling the $d$ or $s$ entry by 3 or $1/3$, or using the lepton spectrum) were inspected numerically. They play no role in the certificates for the specified down profile.

The minimal down Higgs would by itself give $Y_e=Y_d^T$. At $10^{16}$ GeV the same input table gives $y_\mu/y_s=4.40$, so this simple down readout fails in the charged-lepton sector. A unified completion needs a representation-dependent down/lepton coupling or threshold correction, with the measured down profile checked again. The Georgi–Jarlskog $45$ offers one such coupling. The existing five-flavour SQCD meson inverse law supplies no three-up-family messenger embedding. The recent Yang–Mills release builds its chiral $10\oplus\bar5$ gauge model without a Higgs field, so it fixes neither the family spurion nor these Yukawa vertices. A microscopic calculation would have to select $G$, $P$ and their interaction with the Higgs, and match the charged currents and heavy couplings after kinetic normalization. [Georgi and Jarlskog](https://doi.org/10.1016/0370-2693(79)90842-6) · [DualSM five-flavour matching](https://github.com/arivero/dualsm/blob/b0d37c5/papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md) · [October Yang–Mills release, Part VII](https://github.com/yang-mills-group/OpenAI-informal-20261027/blob/main/yang-mills-with-qcd-and-su5.pdf#page=906)

The $SU(5)$ representation structure, Takagi factorization, projection onto a light subspace, and the general inverse-seesaw problem are established. The phase-uniform single-insertion test, the one-split two-insertion inverse and its quantitative Higgs consequences are candidate applications to the specified quark texture. Priority for that combination remains open.

## Reproducing the phase and input enclosures

Run `python3 scripts/verify_symmetric_mediator.py --certify` with NumPy and mpmath. Without the switch it verifies the explicit canonical models, prints the analytic bounds and evaluates the phase witnesses. The global checks use outward-rounded interval arithmetic at 35 decimal digits with the cited decimal inputs. [Verification script](https://github.com/arivero/dualsm/blob/master/scripts/verify_symmetric_mediator.py)

For the condition number use $\kappa=\|A\|\|A^{-1}\|$. In each dyadic phase square choose unit-ball left and right test vectors for both matrices using a numerical SVD at its centre, then enclose those vectors and scale each by an upper bound on its norm. The real part $F$ of the product of the two resulting scalar matrix elements is a lower bound. Measured from the centre it is a trigonometric polynomial $\mathrm{Re}\sum c_{ij}\exp(i k_{ij}\cdot t)$, $k_{ij}=e_i-e_j$, with $e_u=(0,0)$, $e_c=(1,0)$, $e_t=(0,1)$. For half-width $h$, Taylor's theorem gives the square-wide lower bound $F(0)-h\|\nabla F(0)\|_1-(h^2/2)\sum |c_{ij}|\|k_{ij}\|_1^2$. Subdivide until every square clears the announced target. For a single norm use identity for the other factor. At each upper witness Sylvester's criterion applied to $b^2I-A^\dagger A$ (and to the inverse where required) certifies an upper bound $b$ on the norm. For the input-uncertainty test the script covers the full ten-dimensional box with the rank-one inequalities of §2; no phase grid or probabilistic interpretation enters that check.
