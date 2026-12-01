---
title: Can one family factor generate both quark hierarchies?
subtitle: A charged-current test of the common-mediator seesaw
date: 1 December 2026
---

Two insertions of a family factor in an up Yukawa coupling can explain why the up spectrum is more hierarchical than the down spectrum. Can this account also explain the proximity of the inverse down square roots and inverse up fourth roots to a Koide cone? A common vectorlike mediator makes a second prediction. If the down basis diagonalizes the family factor, with its smallest entry at $d$ and its largest at $b$, then

$$
                    |V_{td} V_{ub}|\leq y_u/y_t .
$$

The observed product exceeds this bound by a factor of **4.36** at $M_Z$. The result holds for arbitrary unitary mixing in the mediator and for any three positive values of the ordered family factor. If the down Yukawas determine the factor itself, the full CKM matrix requires a ratio of largest to smallest singular value of the middle matrix of at least **6.97**. A mediator with one exceptional mass can reproduce the data. Its least possible mass splitting is a factor **9.87**, with a specific family direction. These statements concern the matched light Yukawa matrices of the specified texture.

## What the two insertions assume

Write $D=\mathrm{diag}(d_1,d_2,d_3)$, $0<d_1\leq d_2\leq d_3$, in the down-quark mass basis. Let $Y_d$ receive one factor $D$ and a flavour-universal coefficient, so the overall scaling of $D$ can be chosen to give $d=(y_d,y_s,y_b)$. Assume that both ends of the up-quark seesaw have those same singular values and that the *left* factor is diagonal in this basis. With canonical kinetic terms the leading Schur complement has the form

$$
                     Y_u=k D A D W ,\qquad k>0,\qquad W^\dagger W=1.
$$

For example, the light-heavy mixings can be proportional to $D L$ and $R D W$, with $L,R$ unitary. If the only heavy mass is $M$, integrating out the heavy states gives $A=LR$ up to an overall phase. With several masses, $A=L\,\mathrm{diag}(M/M_i)R$. All common mass and mixing factors go into $k$. The right rotation $W$ cannot be measured by SM charged currents. This is the decoupling limit of the repository's vectorlike block. A direct light Yukawa, sizable finite-mixing corrections or independent family factors change this matching. A symmetric $10\,10\,5_H$ up Yukawa is a restriction of the test when the two-insertion texture holds. The reconstruction allowing arbitrary right rotations below applies to the wider vectorlike model. In $SU(5)$ the two occurrences of the $10$ explain the number of insertions. Their contractions and the flavour coefficients of the single-insertion down sector require further assumptions. Hierarchical wave-function models allow independent ultraviolet Yukawa coefficients. [Repository seesaw](https://github.com/arivero/dualsm/blob/master/papers/COMPOSITE-FLAVOUR-MATCHING.md) · [Nelson and Strassler](https://arxiv.org/abs/hep-ph/0006251) · [Koide and Fusaoka](https://arxiv.org/abs/hep-ph/0209148)

In the aligned limit $A=W=1$, $y_{u_i}=k d_i^2$, hence $q_i^{u}=y_{u_i}^{-1/4}$ and $q_i^d=y_{d_i}^{-1/2}$ are proportional. Use positive roots, ordered $a\geq b\geq c>0$ separately for each sector. Define $K=(a^2+b^2+c^2)/(a+b+c)^2$, the relative radius $\rho=\sqrt{3K-1}$, and the chamber angle $\delta=\operatorname{atan2}(\sqrt3(b-c),2a-b-c)$. Exact Koide means $\rho=1$. At $M_Z$ the pairs $(\rho,\delta)$ are $(1.00108,0.18986)$ for down and $(0.98486,0.15716)$ for up, with angles in radians. A change of angular coordinate alone cannot explain both pairs. The fourth-root proposal and its radial deficit occur on pp. 33–34 and 47 of the 30 November 2026 discussion *The History and Physics of Alphaology* (Google Gemini). The inverse down relation has a published antecedent. The CKM test below allows the internal unitary rotation to move both coordinates. Signs assigned to a square root in a Koide fit have no effect on this test of singular values. [Rivero, inverse Koide](https://arxiv.org/abs/2606.10060) · [Running inputs](https://arxiv.org/html/2510.01312v2#S2)

## A CKM product independent of all three down masses

Let $u=(y_u,y_c,y_t)$, $V_{aj}$ denote the physical CKM matrix with up rows and down columns, and write $H=Y_uY_u^\dagger=V^\dagger\mathrm{diag}(u^2)V$ in the down basis. Let $\|\cdot\|$ denote the Euclidean or induced operator norm, and $\kappa(A)=\|A\|\|A^{-1}\|$. Bounding the $d$ row of $Y_u$ and the $b$ row of $Y_u^{-\dagger}$ gives

$$
\begin{aligned}
 \sqrt{H_{dd}}&\leq k d_1 d_3\|A\|,\\
 \sqrt{(H^{-1})_{bb}}&\leq (k d_1 d_3)^{-1}\|A^{-1}\| .
\end{aligned}
$$

Their product cancels the scale and profile. Keeping just the positive $t$ and $u$ terms gives

$$
\boxed{\quad (y_t/y_u)|V_{td}V_{ub}|
\ \leq\ \sqrt{H_{dd}(H^{-1})_{bb}}\ \leq\ \kappa(A).\quad}
$$

A common heavy mass has $\kappa(A)=1$. This bound only uses the alignment and ordering of the smallest and largest factors on the left and the same extreme singular values on the right. Flavour-independent threshold factors cancel. For $D=\mathrm{diag}(y_d,y_s,y_b)$, taking determinants also fixes the common-mass normalization $k_0=(\prod_a u_a/(\prod_i d_i)^2)^{1/3}$. Thus the individual upper bounds are $k_0 d_1d_3/y_t$ on $|V_{td}|$ and $y_u/(k_0 d_1d_3)$ on $|V_{ub}|$.

| Common SM scale | $\lvert V_{td}\rvert$ / upper bound | $\lvert V_{ub}\rvert$ / upper bound | Product / bound | Full row product |
|---|---:|---:|---:|---:|
| $M_Z$ | 0.00858 / 0.00416 | 0.00370 / 0.00175 | 4.36 | 4.38 |
| $10^{16}$ GeV | 0.00970 / 0.00368 | 0.00419 / 0.00175 | 6.31 | 6.33 |

Both columns of each comparison use dimensionless $\overline{\rm MS}$ Yukawas and CKM parameters at the same scale from the PDG-2024-input calculation of Antusch, Hinze and Saad. At $M_Z$ use their Eqs. (2.4)–(2.5), with sines as input. At $10^{16}$ GeV use their SM Table 2, with angles as input. Their fit matches the low-energy mass inputs across thresholds before the SM evolution. These are two benchmarks for imposing the texture, with no extra heavy-particle thresholds in the connecting evolution. They give no independent statistical repetitions. One matrix hypothesis was tried, with the CKM data external to the mass-shape observation. There was no prospective registration. As a sensitivity check, let each weak-scale input range independently across three of the published marginal errors, and allow *any* CP phase. The reverse triangle bound $|V_{td}|\geq s_{12}s_{23}-s_{13}$ still gives $(y_t/y_u)|V_{td}V_{ub}|\geq2.26$. This is an interval check without a fitted significance. [Antusch, Hinze and Saad](https://arxiv.org/html/2510.01312v2)

## The sharp mediator splitting

Set $D=\mathrm{diag}(y_d,y_s,y_b)$ in the remainder. Let $p_i$ in increasing order be the singular values of $B=D^{-1}V^\dagger\mathrm{diag}(u)$. The right singular basis of $Y_u$ is free, hence the $p_i$ must equal the singular values of $kAD$. For a unitary $A$ this is equivalent to $p_i=k_0 d_i$ for each $i$. It is sufficient because two matrices with the same singular values are related by unitary matrices on their left and right. For general $A$, singular-value monotonicity applied to $D A^\dagger A D$ gives

$$
 k\,\sigma_{\min}(A)\,d_i\leq p_i\leq k\,\sigma_{\max}(A)\,d_i,
 \qquad \min\kappa(A)=\frac{\max_i(p_i/d_i)}{\min_i(p_i/d_i)} .
$$

To attain the minimum write $B=L\,\mathrm{diag}(p)R^\dagger$ in this order, and take $kA=L\,\mathrm{diag}(p_i/d_i)$ and $W=R^\dagger$. Then $kADW=B$, which reproduces the full up-sector left mass matrix and all four CKM parameters. This proves sharpness with independent left and right rotations. A symmetric up Yukawa obeys the same lower bound and can have a larger minimum.

| Scale | $p_i/(k_0d_i)$ in increasing family order | Smallest $\kappa(A)$ |
|---|---|---:|
| $M_Z$ | 0.30766, 1.51553, 2.14472 | 6.97 |
| $10^{16}$ GeV | 0.27174, 1.34359, 2.73892 | 10.08 |

## Can one exceptional mediator repair the texture?

Give two mediators equal masses and the third a different mass. In units of the common inverse mass let $A=L[I+(r-1)vv^\dagger]$, with $r>0$, $\|v\|=1$ and arbitrary unitary $L$. This is the general singular-value pattern $(1,1,r)$ with the right orientation expressed in the $D$ basis. The determinant gives $r=(k_0/k)^3$. Squared singular values of $AD$ are the eigenvalues of

$$
 D^2+(r^2-1)(Dv)(Dv)^\dagger .
$$

First try the democratic direction, $|v_i|^2=1/3$. Koide and Fusaoka used a democratic heavy mass matrix in a different, more constrained model with common mixings set by the lepton spectrum. Here democracy is specifically in the *down-factor* basis. Rephasings preserve this test. Write $T_+=\sum p_i^2/\sum(k_0d_i)^2$ and $T_-=\sum p_i^{-2}/\sum(k_0d_i)^{-2}$. The trace of the displayed matrix and of its inverse give

$$
 3T_+=2/t+t^2,\qquad 3T_-=2t+t^{-2},\qquad t=r^{2/3}.
$$

At $M_Z$, $T_+=4.599$ selects two positive branches. They predict $T_-=2.452$ or $15.911$, against $10.539$ from the quark data. At $10^{16}$ GeV the corresponding predictions are $3.147$ or $42.207$, against $13.509$. These are central-value tests of one orientation. Both traces use the same masses and mixing data. The second trace is an algebraically independent condition. [Koide and Fusaoka, democratic universal seesaw](https://arxiv.org/abs/hep-ph/9505201)

For a general direction the inverse rank-one eigenvalue problem has an explicit solution. Define $x_i=d_i^2$, $z_i=(p_i/k)^2$ in increasing order. For $r>1$ interlacing requires $x_1\le z_1\le x_2\le z_2\le x_3\le z_3$; for $r<1$ it requires $z_1\le x_1\le z_2\le x_2\le z_3\le x_3$. For distinct $d_i$ these conditions suffice. Evaluate the characteristic polynomial at $x_i$ to recover

$$
 |v_i|^2=-\frac{\prod_j(x_i-z_j)}{(r^2-1)x_i\prod_{j\ne i}(x_i-x_j)} .
$$

Interlacing gives nonnegative weights. The determinant at zero and $\prod z_i/\prod x_i=r^2$ give $\sum_i|v_i|^2=1$. Matching the characteristic polynomials fixes the singular spectrum and the remaining unitary rotations give the observed $H$. This is the usual secular equation for a rank-one perturbation. [Low-rank spectral modification](https://doi.org/10.1137/0609004)

| At $M_Z$ | Allowed $k/k_0$ | Closest $r$ to one | Corresponding $(\lvert v_d\rvert^2,\lvert v_s\rvert^2,\lvert v_b\rvert^2)$ |
|---|---|---:|---|
| $r>1$ | $[0.02845,0.30766]$ | 34.340 | $(0,0.95993,0.04007)$ |
| $r<1$ | $[2.14472,30.11371]$ | 0.10137 | $(0.49287,0.50713,0)$ |

Since $r$ is an inverse-mass ratio, the least heavy-mass spread on either branch is $1/0.10137=9.87$. At $10^{16}$ GeV the corresponding branch minima are $49.84$ and $20.55$. These are conditional targets for a mass calculation or for flavour-resolved couplings of new vectorlike states. The direction in the table applies only at the minimum. A larger splitting allows other directions. Absolute mediator masses remain free.

## Status and next calculation

The CKM product eliminates the common-mass completion even when the internal unitary is allowed to change both the angle and radius. This advances the repository's earlier aligned light–heavy singular-value test by using measured light charged currents and by constructing the one-split escape. Universal seesaws, hierarchical wave functions, democratic heavy masses and rank-one matrix perturbations are established. The product test, sharp spread and application of the inverse spectral construction to these matched quark data are elementary consequences of the specified texture. Priority for that combination remains open.

On the full-rank five-flavour SQCD branch $m_i h_i=S$ fixes the inverse meson VEVs for given electric masses. An overall determinant factor $S$ cancels out of the product bound, and the theory's two up-type flavours do not themselves define a three-by-three up-quark mass map including top. To realize the surviving construction, an embedding must supply that map and compute the canonical heavy eigenvalue ratio *and* its down-family direction, for instance from matched kinetic residues and couplings to the light quark doublets. The table gives targets only if the two mixing spectra and the universal down coefficient hold. The reconstructed split and orientations use the quark data, so they supply no independent prediction of the Koide phase, radius or absolute lepton normalization. New nonuniversal down couplings, different end profiles, loops or threshold operators require a separate matching calculation. [Five-flavour matching](https://github.com/arivero/dualsm/blob/master/papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md) · [Previous inverse-scale test](https://github.com/arivero/dualsm/blob/master/papers/INVERSE-KOIDE-SCALE.md)

From the repository root, `python3 scripts/verify_flavour_mediator.py` reproduces the tables with NumPy and reconstructs both optimal one-split spectra. [Numerical calculation](https://github.com/arivero/dualsm/blob/master/scripts/verify_flavour_mediator.py)
