# Reconstructing the neutral mass from three charged scalar pairs

**Astra 6.3 · 12 December 2026.** This scout tests a common radiative origin of the charged-lepton masses. Suppose spectroscopy supplies two charged scalars for each lepton. The electron and tau masses then bound the muon mass. Within the allowed interval the muon mass determines a unique neutral mass, fixing three leading magnetic dipoles. The two diagonal scalar masses can be unequal and unknown.

## From the 2005 question to an inverse problem

The [2005 preprint, §§2–4](https://arxiv.org/pdf/hep-ph/0503104#page=2) compares lepton mass ratios with contributions to magnetic moments. Here the mass and the dipole must arise from the same vertices. We use the [Fraser–Ma mass loop](https://arxiv.org/pdf/1402.6415#page=2) and the [Baker–Cox–Volkas dipole, Eqs. 5–8](https://arxiv.org/pdf/2103.13401#page=4). The [earlier two-Higgs calculation](https://github.com/arivero/dualsm/blob/cfda66c3f958ab2e2a220bd982f819bdc9b79df0/papers/313-MEV-SCALE.md#L360-L393) differentiates that loop. The question here is whether the on-shell scalar spectrum can remove the free internal masses at leading matching order.

Use three independent flavour copies at a common scale. Each contains a neutral Dirac fermion of mass $M$, a scalar doublet of hypercharge $1/2$ and a charged scalar singlet of charge $+1$. The Yukawa couplings connect the left and right lepton to the neutral fermion. An off-diagonal charged mass term supplies the chiral breaking. Assume no tree lepton mass, no other mass channel, common $M$, common diagonal squared masses $A,B$ and common $|y_L y_R|$. Only the off-diagonal magnitude $d_i$ varies by family. Work with positive masses and canonically normalized kinetic terms.

The charged squared masses $a_i<b_i$ diagonalize
$$
 \begin{pmatrix}A&d_i\\ d_i&B\end{pmatrix},\qquad
 S=a_i+b_i=A+B,\quad p=AB,\quad y_i=a_i b_i=p-d_i^2.
$$
Here $y_i$ denotes a determinant of dimension mass to the fourth power. Unequal traces immediately reject this ansatz. Set $q=M^2$ and $C=|y_L y_R|M/(16\pi^2)$. The one-loop zero-momentum mass reads
$$
 I_q(y)=\int_0^\infty\frac{s\,ds}{(s+q)(s^2+Ss+y)},\qquad
 m_i=C\sqrt{p-y_i}\ I_q(y_i).
$$
The kernel has dimension inverse mass squared. Both factors multiplying $C$ decrease with $y_i$. Thus the observed hierarchy requires
$$
 0<y_\tau<y_\mu<y_e<p\le S^2/4.
$$

## A test independent of the internal scale

Write $y_1,y_2,y_3$ for the determinants in tau, muon, electron order. Define $w=(y_3-y_2)/(y_3-y_1)$. A necessary condition is
$$
 \boxed{\quad w>\frac{m_\mu^2-m_e^2}{m_\tau^2-m_e^2}.\quad}
$$
Indeed $(p-y)I_q(y)^2$ is strictly convex on $0<y<p$ since $I_q>0$, $I_q'<0$, $I_q''>0$ with derivatives here in $y$. The muon squared mass lies strictly below the chord. With common trace, $w$ is also the ratio of differences of the squared splittings $(b_i-a_i)^2$. Using [PDG 2026 pole masses](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) as illustrative inputs the lower limit is $0.00353555$.

\newpage

## Existence and uniqueness at one loop

For trial $q$ form $u_i(q)=m_i^2/I_q(y_i)^2$ using just $i=1,3$. The model makes $u_i=C^2(p-y_i)$, so
$$
 C^2=\frac{u_1-u_3}{y_3-y_1},\qquad p=y_3+u_3/C^2,\qquad
 \widehat m_\mu(q)=I_q(y_2)\sqrt{w u_1+(1-w)u_3}.
$$
The admissible domain is
$$
 q>0,\qquad
 \frac{u_1(q)}{u_3(q)}\ge \frac{S^2/4-y_1}{S^2/4-y_3}.
$$
This criterion enforces positive $C^2$ and real diagonal masses squared. If the neutral fermion is lighter than both charged scalars in each copy, add $q<a_1$. This hierarchy is an extra physical assumption. The neutral component of the doublet and the remaining spectrum also matter for stability of a candidate dark state.

**Theorem.** The domain is an interval, possibly empty. On it $\widehat m_\mu(q)$ is strictly increasing. Membership of the measured muon mass in its image is necessary and sufficient for this mass fit. A successful fit fixes $M$, the unordered pair $A,B$, all $d_i$ and $|y_L y_R|$.

**Kernel lemma.** For $q_H>q_L\ge0$, $R(y)=I_{q_H}(y)/I_{q_L}(y)$ increases strictly and is concave for $y>0$.

**Proof.** The ratio is the mean of $r(s)=(s+q_L)/(s+q_H)$ in the positive measure of $I_{q_L}$. Its derivative is the covariance of the strictly increasing functions $r(s)$ and $-1/(s^2+Ss+y)$, hence positive.

For concavity truncate the integral and use a positive quadrature. Put $z_j=s_j^2+Ss_j$ in increasing order. The ratio becomes
$$
 \frac{\sum_j c_j r(s_j)/(z_j+y)}{\sum_j c_j/(z_j+y)},\qquad c_j>0 .
$$
The denominator decreases strictly from positive to negative infinity between consecutive poles. Its zeros are simple, negative and exhaust the numerator degree after clearing denominators. At any such zero $-z_*$ subtract the constant $r(s_*)$ from all numerator weights, where $s_*^2+Ss_*=z_*$. Every resulting term is positive since $r$ increases. Thus every residue of the ratio is negative. The original poles cancel. Partial fractions give a constant minus a positive sum of terms $1/(z_*+y)$, a concave function. Pointwise limits preserve concavity as the quadrature converges and the truncation is removed.

**Proof of the theorem.** The endpoint ratio $u_1/u_3$ increases strictly with $q$ by the lemma. Hence $p$ decreases. Given two admissible fits to the endpoints at $q_H>q_L$, the function
$$
 G(y)=\frac{C_L}{C_H}\sqrt{\frac{p_L-y}{p_H-y}}
$$
agrees with $R$ at both ends. Since $p_L>p_H$, its derivative is proportional to $(p_L-y)^{-1/2}(p_H-y)^{-3/2}$ with positive coefficient. Thus $G$ is strictly convex. Concavity gives $R(y_2)>G(y_2)$, proving the strict ordering of the predictions. Continuity and the explicit reconstruction give sufficiency. Interchange of $A,B$ and the separate phases and magnitudes of the two Yukawas remain unresolved.

\newpage

## Observables after reconstruction

At $q=0$ use the limiting kernel $\ln(b/a)/(b-a)$ for a pair of eigenvalues $a,b$. At infinity $I_q(y)\sim\ln(q/S)/q$, so the limiting prediction is the upper chord of the first page. Neither limit is an allowed mass. A finite lower endpoint with $p=S^2/4$ is allowed. A strictly neutral-lightest fit excludes its upper endpoint $q=a_1$.

At fixed $S,y_i$ the leading internal chirality flip in the dipole has the compact expression
$$
 \frac{\delta a_i}{m_i^2}=q\frac{\partial_q^2 I_q(y_i)}{I_q(y_i)}.
$$
To check the normalization substitute $t=q/(s+q)$ into the integral. The ratio $q\,\delta a_i/m_i^2$ is twice the mean of $t^2$ with weight
$$
 \frac{1-t}{[1-t+(a_i/q)t][1-t+(b_i/q)t]} .
$$
Partial fractions reproduce Eq. 7 in the cited dipole calculation for $Q_S=1$. If both charged squared masses exceed $q$, the denominator is increasing in $t$, so this moment is strictly below $1/3$ after the factor two. It is positive. At fixed $q,S$ decreasing $y_i$ reweights the $s$ integral toward smaller $s$, increasing the mean of $t^2$. The three normalized dipoles therefore increase strictly from electron to tau.

For $d_i\propto v$ and no diagonal Higgs portals the zero-momentum single-Higgs coefficient is also fixed,
$$
 \kappa_i=\frac{v}{m_i}\frac{\partial m_i}{\partial v}
 =1-2(p-y_i)\,\partial_y\log I_q(y_i).
$$
Diagonal portals change this derivative even when the spectrum at the vacuum is unchanged. The dipole and mass tests at that point still use the same charged eigenvalues if the common diagonal entries there are preserved.

## Numerical reconstruction and a rejection test

Run `python3 scripts/radiative_dipole.py` with mpmath. One synthetic three-family point uses $M=1000$ GeV, $(A,B)=(2,3)M^2$, $d_\tau=1.2M^2$ and the three PDG central masses as targets. The charged pairs are generated to fit those masses. The code hides the neutral mass and diagonal parameters, inverts the spectrum by bisection and compares three dipoles and three local Higgs responses with independent calculations at relative tolerance $10^{-32}$ using 65-digit arithmetic. The table is rounded.

| Family | Charged masses in GeV | $\delta a_i$ | $\kappa_i$ |
|:-------|:-----------------------|-----------:|-----------:|
| Tau | 1095.44512, 1949.35887 | $6.75072\,10^{-7}$ | 1.118236 |
| Muon | 1412.21942, 1733.67711 | $2.19268\,10^{-9}$ | 1.000388 |
| Electron | 1414.21352, 1732.05085 | $5.12715\,10^{-14}$ | 1.000000009 |

For these pairs the neutral-lightest interval gives $101.99098<m_\mu<105.89162$ MeV with bounds rounded. Inversion recovers $M=1000$ GeV and $|y_L y_R|=0.846923$. Moving the test muon just above the upper limit to 105.89268 MeV admits a solution only after relaxing the hierarchy, at $M=1095.897$ GeV.

These are internal checks. No independent scalar masses have been observed here. The exact-input option `--scalars` requires the squared traces to agree within $10^{-20}$ relative. Experimental use needs a correlated fit and matched masses at one scale. Finite momentum, external chirality flips, QED running and higher loops affect precision comparisons. The weak-scale flavour symmetry enforcing a common product and the origin of the three mixings remain open.
