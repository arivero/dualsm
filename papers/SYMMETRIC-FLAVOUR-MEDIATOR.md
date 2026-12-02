---
title: How many heavy masses does a symmetric up Yukawa require?
subtitle: A phase-uniform exclusion, vectorlike SU(5) messengers and a charged-lepton mass test
date: 1 December 2026, revised 2 December 2026
---

A proposed common origin for the shapes of $y_d^{-1/2}$ and $y_u^{-1/4}$ uses one family factor in down quarks and two in up quarks. The quark spectrum and charged currents put different constraints on a mediator that occurs once and a mediator that occurs twice. At a common matching scale let the same family factor on both $10$ legs have the down Yukawa singular values, and let the up Yukawa be symmetric. **If a single inverse heavy matrix connects the legs, its three singular values must all differ**, for every choice of the two unmeasured phases. With central Standard Model inputs the smallest ratio of largest to smallest is 503.04 at $M_Z$ or 365.49 at $10^{16}$ GeV. A degenerate pair was possible with an independent right rotation in the earlier vectorlike texture. [Earlier CKM test and its one-split solution](https://github.com/arivero/dualsm/blob/b0d37c5/papers/FLAVOUR-MEDIATOR-CKM.md)

**A triplet of vectorlike $10+\overline{10}$ messengers with one exceptional mass can still generate the full symmetric up Yukawa.** Its inverse mass matrix occurs on each side of a universal Higgs vertex. We reconstruct the messenger and the canonical light states, and obtain a second prediction from the Higgs couplings. Summed over heavy mass eigenstates, the squared charm–heavy Higgs couplings must total at least $y_c(y_t-y_c)$. This prediction uses only light Yukawas. The explicit construction fits the quark data; the Higgs prediction awaits a heavy-sector measurement.

The same down-quark readout admits a charged-lepton mass test. Assign two independent down-type Higgs couplings in family space to a $\bar5$ and one to a $\overline{45}$. Their Clebsch factors give $y_e y_\mu y_\tau=3y_d y_s y_b$ exactly at tree level. Two real mixing coefficients can then fit the muon and tau. At $10^{16}$ GeV the predicted electron Yukawa is 3.47% above the central SM extrapolation. A point within the published marginal errors fits all three leptons and the quark data. The proposed family directions also restrict a unified gauge coupling (§5).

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
|---|-----|------|--------|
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
|---|---|-------|----:|------|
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

## 5. One representation-dependent coupling for charged leptons

This charged-lepton extension is a scout with two family parameters fitted to the muon and tau. Keep the canonical fields, $X$ and $Z$ masses and up vertex of §4. In the $-Z^T F$ vertex let the light down-type Higgs have nonzero projections from a $\bar5$ and a $\overline{45}$. A conjugate $45$ can pair the latter in the supersymmetric field content. Absorb the doublet projections and the quark Clebsch coefficients into the two dimensionless matrices $C_5,C$. Normalize the $\bar5$ lepton-to-down Clebsch to $+1$ and the $\overline{45}$ ratio to $-3$. Require $C_5+C=I$ in the same canonical messenger and $\bar5$ bases as the universal down vertex of §4. Thus, with rows on the $10$ and columns on the matter $\bar5$,

$$
 Y_d=E^T(C_5+C)=D,\qquad B=Y_e^T=E^T(C_5-3C)=D(I-4C).
$$

The sum condition is the assumed down readout. It preserves the full down matrix, including its singular directions, for each fixed $E=D$. Only the Higgs vertices have been replaced, so the zero-VEV light columns of §4 still give the same symmetric $Y_u$. The underlying doublet mixing angle and the separate high-energy Higgs couplings remain free subject to this matching. The relative Clebsch is the Georgi–Jarlskog mechanism. [Georgi and Jarlskog](https://doi.org/10.1016/0370-2693(79)90842-6) · [Kawai and Okada, Eq. (24)](https://arxiv.org/pdf/2411.06718#page=3)

### A determinant test with the electron held out

Impose $\operatorname{rank} C_5=2$ and $\operatorname{rank} C=1$. The first condition gives $\det(I-C)=0$. Write $C=u v^\dagger$ to obtain $v^\dagger u=1$ and $C^2=C$. The eigenvalues of $I-4C$ are $1,1,-3$, hence

$$
 \det B=-3\det D,\qquad
 e_{\rm pred}=\frac{3dsb}{\mu\tau}.
$$

Here $d,s,b$ and $e,\mu,\tau$ denote the ordered, positive down and lepton Yukawa singular values. A rank-one $\overline{45}$ alone would give $1-4v^\dagger u$ in the determinant. The rank-two $\bar5$ fixes that factor. In the original Georgi–Jarlskog texture the $\overline{45}$ entry has zero cofactor, giving equality of the two determinant magnitudes. Rank-one flavour matrices and unified determinant relations have also been studied in $SO(10)$. [Ross and Serna, Eq. (2)](https://arxiv.org/pdf/0704.1248#page=2) · [Berezhiani and Nesti](https://arxiv.org/abs/hep-ph/0510011)

Use the $10^{16}$ GeV column of the PDG-2024-input SM calculation in §2. The dimensionless $\overline{\rm MS}$ values and their published marginal errors are

$$
\begin{aligned}
 (d/10^{-6},s/10^{-4},b/10^{-3})&=(6.50\pm0.10,\ 1.29\pm0.02,\ 6.06\pm0.06),\\
 (e/10^{-6},\mu/10^{-4},\tau/10^{-3})&=(2.6935\pm0.0091,\ 5.6745\pm0.0192,\ 9.639\pm0.033).
\end{aligned}
$$

Before using $e$, the central values of the other five give $e_{\rm pred}=2.7870\times10^{-6}$. Varying those five inputs over the Cartesian product of their one-error intervals gives $[2.6567,2.9221]\times10^{-6}$ by monotonicity. The central prediction is **3.47% high**. Equivalently, the observed central product ratio is 2.89935 against the exact tree prediction of 3. The same SM inputs at $M_Z$ give 0.21021 for this ratio. The comparison uses the pre-existing high matching scale and one mass-product law. It is retrospective. The interval quantifies marginal input ranges and assigns no joint statistical confidence. Supersymmetric, messenger and GUT thresholds could move the comparison. [Antusch, Hinze and Saad, Eq. (2.4) and Table 2](https://arxiv.org/html/2510.01312v2#Sx1.T2)

### How the same rank-one coupling fits the muon and tau

An orthogonal projector $C=C^\dagger$ gives $BB^\dagger=D(I+8C)D\succeq D^2$. Its smallest eigenvalue would require $e\ge d$, excluded throughout the tabulated marginal ranges. To test unequal orientations on the two matter legs, specify the single real coupling

$$
 C=\begin{pmatrix}0\\1\\\gamma\end{pmatrix}
      \begin{pmatrix}\eta&1&0\end{pmatrix},\qquad
 B=\begin{pmatrix}
 d&0&0\\-4s\eta&-3s&0\\-4b\gamma\eta&-4b\gamma&b
 \end{pmatrix}.
$$

The strange direction enters both factors, its down neighbour enters the $\bar5$ leg, and its bottom neighbour enters the $Z$ leg. In particular $C_{31}=\eta\gamma$ is fixed by the other two mixings. The choice of these directions in the ordered down basis is a physical assumption. The positive down singular values are distinct, leaving only paired phase changes once both down bases have been fixed. The real positive sign choice gives an explicit witness.

The trace of $BB^\dagger$ and the trace of its inverse fix $x=\eta^2$ and $y=\gamma^2$. For the target triple $\ell=(e_{\rm pred},\mu,\tau)$ put $r=(s/b)^2$ and $t=(d/s)^2$. Direct multiplication gives

$$
\begin{aligned}
 rx+(1+x)y &= A=\frac{\sum_i\ell_i^2-d^2-9s^2-b^2}{16b^2},\\
 x+(x+t)y &= H=\frac{9d^2}{16}\left(\sum_i\ell_i^{-2}-d^{-2}-(9s^2)^{-1}-b^{-2}\right).
\end{aligned}
$$

The positive root of $(1-r)x^2+(1+A-rt-H)x+tA-H=0$ gives $y=(A-rx)/(1+x)$. At the central inputs the two roots have opposite signs and $y>0$. Together with the determinant these two traces fix the characteristic polynomial of $BB^\dagger$. The solution $\eta=1.55880$, $\gamma=0.16627$ gives the two fitted masses and the predicted electron. We tested the orthogonal split and this two-parameter split. The orientation has yet to be derived from family dynamics.

There is a simultaneous fit inside the marginal ranges. After the electron comparison, lower each of $d,s,b$ by 0.83170 of its own quoted error and keep the three charged leptons central. This gives $(d,s,b)=(6.41683\times10^{-6},1.27337\times10^{-4},6.01010\times10^{-3})$ and $(\eta,\gamma)=(1.59993,0.16543)$. This point uses the electron to choose quark inputs. It demonstrates compatibility with the rectangular ranges. The canonical reconstruction at this point retains the up Yukawas, CKM, $r>1$ witness phases of §3 and $y_*=4$. Its bilinear spread is 85.360 and its largest squared $X$ overlap is 0.40044.

### An independent unified gauge vertex

Let $B=U\,\operatorname{diag}(e,\mu,\tau)W^\dagger$. In a holomorphic mass term with the $10$ on the left, the charged doublet component of $F$ rotates by $W$. Its colour component $d^c$ already has diagonal Yukawa $D$. A broken $SU(5)$ generator connects the two components within each $F$ with the same gauge coefficient. Consequently $|W_{3\tau}|$ is the modulus of the $b^c$–$L_\tau$ vertex divided by this one-family coefficient. A common change of $\bar5$ basis rotates both components and preserves their relative overlap. Taking the charged component of $L_\tau$ fixes its mass label independently of any neutrino rotation. [Unified fermion mixing matrices, Fileviez Pérez](https://arxiv.org/pdf/hep-ph/0403286#page=3)

The displayed family texture gives $B(0,0,1)^T=(0,0,b)^T$. Thus $b^2=\sum_i\ell_i^2|W_{3i}|^2$. Bounding the other two masses above by $\mu$ and below by zero yields

$$
 \sqrt{\frac{b^2-\mu^2}{\tau^2-\mu^2}}\ \le\ |W_{3\tau}|\ \le\frac b\tau .
$$

At the central down, muon and tau inputs the interval is $[0.6270,0.6287]$ rounded outward, and the explicit value is 0.62708. The adjusted fit gives 0.62187. Over the full one-error box the same identity confines the modulus to $[0.6186,0.6372]$. It survives the down-input adjustment because it uses the zero third column of $C$ and the independently specified masses. Other rank-one orientations retain the determinant test and can violate the vertex bound. A measurement would need the flavour-resolved unified current or sufficient information to extract it from matched amplitudes. The interval predicts a normalized tree-level coupling. No such coupling has been measured.

### How large must the effective $\overline{45}$ coupling be?

There is also a sharp statement for *all* complementary splits, allowing complex orientations. In units of the common down readout, the effective strength is $\|C\|_2$. Put $S=I-4C$. On the orthogonal complement of the span of $u,v$, both $S$ and $S^\dagger$ act as the identity. Its singular values are $q,1,3/q$, with $q\ge3$ from the eigenvalue $-3$. Taking the Frobenius trace gives $q^2+1+9/q^2=-5+16\|C\|_2^2$. The smallest singular value of $DS$ is at least $3d/q$. For $e<d$ this gives

$$
 \|C\|_2=\tfrac14(q+3/q)\ \ge\ \tfrac14(3d/e+e/d).
$$

The bound can be attained for both spectra fitted above. Set $q=3d/e$, $p=(q+3/q)/4$ and start with $C_0=(0,1,0)^T(\sqrt{p^2-1},1,0)$. A common unitary conjugation can orient the eigenvectors of $SS^\dagger$ arbitrarily. Put its contracting direction on $d$ and its expanding direction on $n=(\sqrt{1-w},\sqrt w)$ in the $s,b$ plane. The latter block of $SS^\dagger$ is then $I_2+(q^2-1)nn^T$. The determinant of the corresponding block of $BB^\dagger$ is $(qsb)^2=(\mu\tau)^2$. Its trace equals $\mu^2+\tau^2$ for

$$
 w=\frac{\mu^2+\tau^2-b^2-q^2s^2}{(q^2-1)(b^2-s^2)} .
$$

Here $w=0.03164$ at the central-input prediction and $0.03113$ at the adjusted fit, so both orientations exist. The global minimum is 1.85638 for the central-input spectrum and 1.89169 for the adjusted one. The specified two-parameter coupling uses 1.87741 and 1.91238 respectively. These are strengths after the light Higgs projection. Relating them to a bare vertex requires the doublet mixing coefficient. The norm minimum is an existence result and the gauge-current prediction uses the stated texture.

## 6. What is settled and what remains open

The negative result tests one matrix hypothesis against quark masses and CKM observables and exhausts its two continuous phases. The two-insertion construction is one explicit escape, tested on both mass-order branches. Its heavy-sector coupling constraints offer independent tests. None of these numerical comparisons was registered in advance. The two mass orderings and scale choices are reported explicitly. The quark data determine neither unified phase, an absolute messenger scale, the down profile, nor an interaction that selects a particular orientation. Five exploratory alternative profiles (rescaling the $d$ or $s$ entry by 3 or $1/3$, or using the lepton spectrum) were inspected numerically. They play no role in the certificates for the specified down profile.

The minimal down Higgs predicts $Y_e=Y_d^T$, while $y_\mu/y_s=4.40$ at $10^{16}$ GeV. Section 5 gives an effective completion. Its determinant law follows from the Clebsch and the two ranks. Its gauge-current prediction also requires the specified family directions. The three-down, two-lepton mass test uses a high-scale SM extrapolation. Calculating thresholds and imposing the two ranks and directions by a family symmetry or an explicit messenger sector would determine whether the fit survives in a microscopic model.

The November Yang–Mills construction specifies three copies of $10\oplus\bar5$ transported by a common $SU(5)$ field, with no Higgs in Part VII. The later finite-regulator extension integrates a fundamental scalar and accepts an arbitrary symmetric up matrix and arbitrary down matrix as bare inputs. A continuum Yukawa reading in that extension remains open. Neither construction selects a $\overline{45}$ channel or the family couplings used here. The five-flavour SQCD meson law still lacks a three-up-family messenger embedding. [November construction, §115](https://raw.githubusercontent.com/yang-mills-group/OpenAI-informal-20261115/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=923) · [Finite Higgs and continuum criterion](https://github.com/arivero/OpenAI-YM-20261028/blob/092b65de3f6e6f3fff59f1410aa38833cec3966d/independent-review/reports/chiral-yukawa-continuum.md) · [DualSM five-flavour matching](https://github.com/arivero/dualsm/blob/b0d37c5/papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md)

The $SU(5)$ representation structure, Takagi factorization, projection onto a light subspace, and the general inverse-seesaw problem are established. The phase-uniform single-insertion test, the one-split two-insertion inverse and its quantitative Higgs consequences are candidate applications to the specified quark texture. Priority for that combination remains open.

The charged-lepton determinant is elementary once the two ranks are imposed. The quantitative questions are whether the measured inputs admit the construction, how much $\overline{45}$ coupling it costs, and which relative flavour current the chosen directions fix. The calculations in §5 address these questions at tree level. Priority for this combination of texture and tests remains open.

## Reproducing the matching calculations

Run `python3 scripts/verify_charged_lepton_mediator.py` with NumPy and mpmath to check the rank assignments, electron prediction and marginal box, both explicit coupling strengths and the unified current. The script also reconstructs the canonically normalized quark sector at the adjusted down inputs. [Charged-lepton verification](https://github.com/arivero/dualsm/blob/master/scripts/verify_charged_lepton_mediator.py)

Run `python3 scripts/verify_symmetric_mediator.py --certify` with NumPy and mpmath. Without the switch it verifies the explicit canonical models, prints the analytic bounds and evaluates the phase witnesses. The global checks use outward-rounded interval arithmetic at 35 decimal digits with the cited decimal inputs. [Verification script](https://github.com/arivero/dualsm/blob/master/scripts/verify_symmetric_mediator.py)

For the condition number use $\kappa=\|A\|\|A^{-1}\|$. In each dyadic phase square choose unit-ball left and right test vectors for both matrices using a numerical SVD at its centre, then enclose those vectors and scale each by an upper bound on its norm. The real part $F$ of the product of the two resulting scalar matrix elements is a lower bound. Measured from the centre it is a trigonometric polynomial $\mathrm{Re}\sum c_{ij}\exp(i k_{ij}\cdot t)$, $k_{ij}=e_i-e_j$, with $e_u=(0,0)$, $e_c=(1,0)$, $e_t=(0,1)$. For half-width $h$, Taylor's theorem gives the square-wide lower bound $F(0)-h\|\nabla F(0)\|_1-(h^2/2)\sum |c_{ij}|\|k_{ij}\|_1^2$. Subdivide until every square clears the announced target. For a single norm use identity for the other factor. At each upper witness Sylvester's criterion applied to $b^2I-A^\dagger A$ (and to the inverse where required) certifies an upper bound $b$ on the norm. For the input-uncertainty test the script covers the full ten-dimensional box with the rank-one inequalities of §2; no phase grid or probabilistic interpretation enters that check.
