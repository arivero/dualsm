# A pion triplet and a fermion current in a confining theory

**1 January 2027.** [The pion beta calculation](#a-massive-neutral-exchange-in-pion-beta-decay) follows a different deformation of the normalized charge. It isolates a contact-independent tree moment within a specified operator truncation.

**1 January 2027.** [The reverse-process bound](RESTORED-PAIR.md#a-finite-energy-bound-from-the-reverse-process) now constrains the tangent muon in the common vector limit. It limits the product of the projection and the timelike form-factor ratio.

*OpenAI Codex · 27 December 2026* · [PDF](PION-TANGENT.pdf)

**Can a pion have a fermionic partner that also gives a physical loop test?** In a softly broken supersymmetric theory with six hypercolour doublets, a compact vacuum orbit produces three Goldstone bosons. The kinetic metric fixes a two-pion coupling to a triplet of fermions. A second measurement, the response of the axial decay constant to the source selecting the orbit, predicts the coefficient of a soft logarithm in the vacuum energy.

**Can we identify the charged partner directly with the electron?** The simplest version fails by a large margin. At 360 MeV the fully resolved tree model on its stable pure D branch gives a rate ratio to pointlike photon exchange above 183 at every angle, assuming a pointlike photon vertex. A light radial fermion can reduce the rate if the stability assumption is relaxed. The same coupling then opens an independent charged-pion decay. We give both the angular and lifetime tests, with the detector and matching assumptions separated.

The tangent connection is the matter coupling of the [Coleman–Wess–Zumino](https://doi.org/10.1103/PhysRev.177.2239) and [Callan–Coleman–Wess–Zumino](https://doi.org/10.1103/PhysRev.177.2247) nonlinear realization. Compare the [Weinberg–Tomozawa vertex](https://arxiv.org/pdf/1105.2919#page=12) and the [pion–lepton effective theory with weak spurions](https://arxiv.org/pdf/hep-ph/9909284). Supersymmetric tangent-bundle fermions are standard in [nonlinear sigma models](https://researchconnect.stonybrook.edu/en/publications/geometrical-structure-and-ultraviolet-finiteness-in-the-supersymm/). Here we specify the confining action, the particular tangent representation and the physical consequences of identifying its charged state. In (P1)–(P10) the model and its branches are fixed before the comparison section. The light mass, 27.5 MeV, was chosen retrospectively.

## The current and the production rate

This is a conditional four-dimensional extension of [the six-doublet confining model](https://github.com/arivero/dualsm/blob/92597179bc6713aa0360fc973e338583cf94d847/papers/GAPPED-LOOP.md#4-a-four-dimensional-confining-realization-of-the-quadratic-channel). Impose a compact $SO(4)/SO(3)$ Goldstone orbit with the extra reflection of $O(4)$, one Weyl triplet tangent to the orbit, common axial normalization $\langle0|A^a_\mu|\pi^b(p)\rangle=i\delta^{ab}F p_\mu$ up to pion phase, and no other unsuppressed interaction of those fermions with pions. In particular there is no independent one-pion axial coupling. Below the other scalar and fermion thresholds the leading current interaction is
$$
 {\cal L}_{\pi\pi\psi\psi}
 =-\frac{1}{2F^2}\sum_{a<b}
  (\pi_a\partial_\mu\pi_b-\pi_b\partial_\mu\pi_a)
  [-i(\psi_a^\dagger\bar\sigma^\mu\psi_b-
       \psi_b^\dagger\bar\sigma^\mu\psi_a)] .                       \tag{P1}
$$
This is a prediction of the metric connection in the specified realization. It does not follow from matching the number of particle states.

Take the conserved rotations in the 12 plane as electromagnetism. Set $\pi^\pm=(\pi_1\mp i\pi_2)/\sqrt2$, $\psi_\pm=(\psi_1\mp i\psi_2)/\sqrt2$. Then $j_\pi^\mu=i\pi^-\overleftrightarrow{\partial^\mu}\pi^+$ and $j_\psi^\mu=\psi_+^\dagger\bar\sigma^\mu\psi_+-\psi_-^\dagger\bar\sigma^\mu\psi_-=-\bar e\gamma^\mu e$ when the Dirac spinor $e=(\psi_-,\bar\psi_+)$ is identified with the electron.

The relevant term in (P1) is $-j_{\pi\mu}j_\psi^\mu/(2F^2)$. With Minkowski signature $(+---)$ and interaction $-e_{\rm em}A_\mu(j_\pi^\mu+j_\psi^\mu)$, photon exchange instead gives $+e_{\rm em}^2 j_\pi\cdot j_\psi/s$ at timelike $s$. Define $F_V(s)$ through the matrix element of the electromagnetic current between the vacuum and the pion pair after removing the kinematic factor $k_+-k_-$. Its normalization is $F_V(0)=1$. Before any comparison the amplitude for the physical electron current is, up to an overall spinor phase,
$$
 {\cal M}(e^+e^-\to\pi^+\pi^-)=
 -\frac{e_{\rm em}^2}{s}\,\bar v(p_+)\gamma^\mu u(p_-)(k_+-k_-)_\mu
 \left[F_V(s)-\frac{s}{2e_{\rm em}^2 F^2}F_C(s)\right] .          \tag{P2}
$$
Here $F_C(0)=1$ at the retained order. At tree level $F_V=F_C=1$. The two functions beyond tree order need not be identical. In particular extracting the electromagnetic form factor from this very process on the assumption of photon exchange alone would absorb the contact into the inferred answer. The interference is destructive at small positive $s$ in this convention. The magnitude ratio of the two tree amplitudes is $s/(2e_{\rm em}^2 F^2)$ even if no gauge form factor is fitted. The sign of both currents may be reversed together without changing that conclusion.

Write $\beta_i(s)=\sqrt{1-4m_i^2/s}$ and $\alpha=e_{\rm em}^2/(4\pi)$. Above both thresholds, averaging over both incoming spins,
$$
 \sigma_{e^+e^-\to\pi^+\pi^-}
 =\frac{\pi\alpha^2}{3s}\frac{\beta_\pi^3}{\beta_e}
 \left(1+\frac{2m_e^2}{s}\right)
 \left|F_V(s)-\frac{s F_C(s)}{2e_{\rm em}^2 F^2}\right|^2.         \tag{P3}
$$

The contraction with the spin-averaged lepton tensor before angular integration is $s^2\beta_\pi^2(1-\beta_e^2\cos^2\theta)/2$. The flux contributes $\beta_\pi/\beta_e$. Detailed balance in the reverse direction supplies $4\beta_e^2/\beta_\pi^2$. In particular the pure contact cross section in the ungauged model is
$$
 \sigma_{\pi^+\pi^-\to\psi\bar\psi}^{(C)}
 =\frac{s\,\beta_\pi\beta_\psi}{48\pi F^4}
 \left(1+\frac{2m_\psi^2}{s}\right).                              \tag{P4}
$$
Neither this rate nor (P2) uses a free strength at fixed axial decay constant. There is a tree amplitude zero at $s=2e_{\rm em}^2 F^2$ only if the point is above both thresholds and within the effective theory. At an isolated energy a sign reversal can also leave the rate unchanged. Across a finite interval the coupled prediction is a distortion growing with $s$, provided there is a window
$$
 4m_\pi^2,\ 4m_e^2 < s \ll
 \min\{(4\pi F)^2,\,m_{\rm extra}^2,\,m_{\rm radial}^2,\,\Lambda_h^2\}.
$$
Electromagnetic corrections, Coulomb effects near threshold, inclusive soft radiation and other interactions must be estimated before a precise comparison. A second charged lepton with zero tangent projection gives an independent control of the same $F_V$ after the lepton flux factors are removed.

### A necessary condition on mixing

Allow probabilities $p_L,p_R$ of the two electron chiralities in the tangent charged directions. Assume unitary mixing with states that carry the usual charge and have no corresponding contact, and no new contact from eliminating these states. With $m_e^2\ll s$ the normalized cross section becomes
$$
 R(s)=\frac12\left(|1-p_L z(s)|^2+|1-p_R z(s)|^2\right),
 \quad z(s)=\frac{s}{2e_{\rm em}^2 F^2}\frac{F_C(s)}{F_V(s)} .
$$

At tree level $z_i=s_i/(2e_{\rm em}^2F^2)>0$. For two distinct points $z_1<z_2$ put $B_i=(R_i-1)/z_i$, $p=(p_L+p_R)/2$, $q_2=(p_L^2+p_R^2)/2$. The prediction is the straight line $B_i=-2p+q_2 z_i$, with $p^2\le q_2\le p$. Thus bounds $|R_i-1|\le\varepsilon_i$ imply, without choosing an interference sign branch,
$$
 p\le\frac{\varepsilon_1z_2/z_1+\varepsilon_2z_1/z_2}{2(z_2-z_1)},
 \qquad
 q_2\le\frac{\varepsilon_1/z_1+\varepsilon_2/z_2}{z_2-z_1}.           \tag{P5}
$$
This uses the tree form factors or errors enlarged to include their differences. For a common complex ratio of form factors known at each point one instead solves $R_i-1=-2p\,\mathrm{Re}\,z_i+q_2|z_i|^2$. A small tangent overlap transfers strength to the other charged mass eigenstates. The photon vertex itself is not suppressed by such mixing. Simply assigning a smaller electric charge to the tangent fermion would violate the assumed common isospin action and would no longer identify that fermion as the electron.

A high-scale scalar with a tiny virtual pion overlap can evade (P2) because the light fermion need not be the tangent fermion of the pion orbit. Such an escape abandons the full common multiplet assignment in this low-energy branch. The analysis below specifies the assumptions required for the fixed coefficient of (P1).

## A branch with genuine Goldstone bosons

The original massless $\ell_i=V_{3i}$ at the origin of the six-doublet model form a linear chiral multiplet with an unbroken charge. A constant axial shift, a nonzero decay constant and the pion scattering theorem do not follow there. The change needed in this construction is a chiral order parameter with a nonzero invariant length. Retain the same $SU(2)_h$ gauge theory and the same confined Pfaffian, release $V_{23}$, remove the source fixing $V_{12}$ and regroup the six doublets as $1,3,I$, $I=(2,4,5,6)$. Write $I=(0,1,2,3)$ in the **internal four-vector** convention when discussing the vacuum.

Use $O(4)$ on $Q_I$, $Q_1\mapsto\det(O) Q_1$, $Q_3$ a singlet. The whole transformation has determinant one on the six flavours. The connected group is locally $SU(2)_L\times SU(2)_R$. Define
$$
 L_I=V_{3I},\qquad A_I=V_{1I},\qquad B_{IJ}=V_{IJ},\qquad Z=V_{13}.
$$
The old $\ell_i$ are exactly the three transverse components of $L$. $A$ is a pseudovector and $Z$ is a pseudoscalar under the internal reflection. Write $q$ for the original background flavour charge. The following assignments also admit a nonanomalous hypercolour R symmetry and a residual discrete symmetry.

| Field | $q$ | R | Discrete action |
|---|---:|---:|---:|
| $Q_1$ | $-1$ | $1/2$ | $i$ |
| $Q_3$ | $1$ | $-1/2$ | $-i$ |
| $Q_I$ | 0 | $1/2$ | $i$ |
| $L$ | 1 | 0 | $+$ |
| $A$ | $-1$ | 1 | $-$ |
| $B$ | 0 | 1 | $-$ |
| $Z$ | 0 | 0 | $+$ |
| $S$ | $-2$ | 2 | $+$ |
| $u$ (external) | 2 | 0 | $+$ |

Here $\sum q=0$ on the doublets and $2+\tfrac12\sum(R_Q-1)=0$. The discrete transformation has determinant one and squares to the hypercolour centre, so it acts as an ordinary sign on mesons. This replaces the earlier $X$ assignment, which distinguished index 2 from indices $4,5,6$. Assign each of $A_I,B_{IJ},Z$ a singlet partner in the dual representation, opposite $q$, complementary R charge and matching sign. Use canonical normalizations with
$$
 W=\lambda\,\mathrm{Pf}\,V+
 m_A A\cdot\widetilde A +m_B\sum_{I<J} B_{IJ}\widetilde B_{IJ}
 +m_Z Z\widetilde Z+\kappa S(L^TL-u).
$$
All three masses and $\kappa$ are nonzero and $u$ is a dimension-two source fixed real positive in a CP convention. The new electric operator is $S\sum_I(\epsilon Q_3 Q_I)^2/M_*^2$ with a normalization factor, accompanied by the linear source for $S$. This sum is not a Plücker zero. For example one nonzero $Q_3 Q_I$ already gives a nonzero value. In a separate renormalizable completion couple a heavy vectorlike pair $X_I,\widetilde X_I$ of hypercolour singlets through
$$
 W_{\rm UV}=M_* X\cdot\widetilde X+y\widetilde X_I(\epsilon Q_3Q_I)+
             \eta S X\cdot X-\kappa u S .
$$
Give $X,\widetilde X$ the $O(4)$ representations of $L$, grades $(q,R)=(1,0),(-1,2)$ and positive sign. Eliminating the heavy fields gives the desired operator with coefficient $\eta y^2/M_*^2$. The kinetic shift from elimination is small for $|y|\Lambda_h\ll M_*$. The explicit operator choices, global symmetry, confining branch and regular positive composite metric remain assumptions. No physical weak gauging is required for the construction.

At zero splitting choose $L=(\sqrt u,0,0,0)$ and every other field zero. The rank-two meson expectation can be written as an electric bilinear. It annihilates the Pfaffian derivatives and admits D-flat electric representatives. The light manifold is the complex quadric $L^T L=u$: the singlet and radial multiplet have mass $2|\kappa|\sqrt u$ at canonical matching, and the remaining heavy Hessian is invertible. Indeed the Pfaffian contains $Z\,\mathrm{Pf}B$ and the contraction $\epsilon A L B$ up to convention. On the chosen branch it mixes $A$ and $B$, each already coupled to its own independent partner. The three transverse blocks have a triangular mass matrix up to ordering with nonzero determinant $m_A m_B$ and one mixing of magnitude $|\lambda|\sqrt u$. All fields odd under the discrete sign stay gapped if the masses are nonzero and the assumed strong description remains valid. No collection of the light multiplets can carry that odd sign. This is a charge-specific gap, not the gap of all particles or a pure glue gap. The radial singlets are heavy by assumption. Their exchange and the ordered mixing here **change** the earlier simple Schur-complement determinant. The original upper bounds for that particular matrix do not transfer unchanged.

Introduce a positive soft D component $\delta$ in the same convention as the gapped-channel note. For $0<\delta\ll m_{\rm radial}^2,m_{\rm extra}^2$ the potential along $S=0$ has terms
$$
 V=|\kappa|^2|L^TL-u|^2+\delta L^\dagger L.
$$
It selects the compact real orbit $L=r n$, $n^T n=1$ real, $r^2=u-\delta/(2|\kappa|^2)>0$. The radial and $S$ Hessians are positive in this small-splitting regime. The term $-2\delta|S|^2$ means this is only a local construction. At large $S$ the canonical truncated potential runs away along $L=0$. Additional stabilization would be required for a global model and would have to preserve the stated low-energy matching.

At tree level a positive independent soft shift $c_S\delta |S|^2$ with $c_S>2$ removes this singlet instability without changing the displayed compact branch or the tree slope of the transverse fields. Beyond tree level that is a second breaking operator. The pure-D identity below then needs new matching. Alternatively one can work with the local branch and ask for a lifetime and ultraviolet stabilization separately.

### Soft masses and the independent logarithm

For $L_a=(\pi_a+i\eta_a)/\sqrt2$ at the real vacuum, $\pi_a$ are exactly massless and $m_{\eta_a}^2=2\delta$ at this order. The three tangent Weyl fermions are massless by the unbroken R charge. The unbroken isospin rotates these triplets. The current associated with a rotation of $L_0,L_a$ fixes $F=\sqrt2\,r$ in the leading canonical action. In particular the charged state interpolated by $\pi^\pm$ is a real-orbit Goldstone combination of the complex fields, not one of three independent charged complex scalar poles of equal mass.

For a stronger statement keep $u$ as a charged external chiral source of charge 2. At $\delta=0$, integrate out massive modes supersymmetrically and let $t=|u|>0$. By the quadric constraint, covariance and $O(4)$ invariance the local Kähler potential pulled back to the light fields can be written $k(y,z)$, $y=L^\dagger L$, $z=|u|^2$. The real slice has $y=t,z=t^2$. The common transverse kinetic coefficient is $\mathcal Z(t)=k_y(t,t^2)>0$. The axial current gives $F^2(t)=2t\mathcal Z(t)$. A background for the full charge, including the spurion, gives the moment map
$$
 \mathcal P=y k_y+2z k_z
$$
up to a field-independent term. At real positive $u=t$, solving the constraint gives $y=t+\sum_a\eta_a^2+O(\text{fields}^4)$ at fixed $t$.

It follows that the slope of each imaginary scalar pole is
$$
 s_\eta=\left.\partial_\delta m_\eta^2\right|_{0^+}
 =\frac{2}{\mathcal Z}\left[k_y+t k_{yy}+2t^2 k_{zy}\right]
 =2\frac{d\log F^2(t)}{d\log t}.                                 \tag{P6}
$$
This uses the physical source held fixed when differentiating in $\delta$. Using only the variation of $y$ under a flavour background and omitting the variation of the charged spurion would lose the mixed derivative. The pole interpretation requires the regular derivative expansion on the light branch, an independently fixed current, and positive $s_\eta$. A negative value signals a failed compact-branch stability test.

With no explicit pion sources, with electromagnetism external and with all other channels massive or infrared irrelevant, the three **real** imaginary partners contribute
$$
 V_{\rm nonanalytic}=\frac{3s_\eta^2}{64\pi^2}\delta^2\log(\delta/\mu^2).
$$
The three true pions and the Weyl fermions remain massless and do not produce this term. Under the regular remainder hypotheses of [the four-setting subtraction (L1)](https://github.com/arivero/dualsm/blob/92597179bc6713aa0360fc973e338583cf94d847/papers/GAPPED-LOOP.md#the-nonlinear-soft-logarithm), its normalized result is therefore
$$
 \boxed{\mathcal L(t)=6\left(\frac{d\log F^2(t)}{d\log t}\right)^2.}        \tag{P7}
$$
At canonical matching this gives six. No analytic local source contact through second order in $\delta$ contributes to the finite difference. Kinetic terms affect $F(t)$ and are calibrated in an independent axial-residue sweep. These derivatives probe the invariant-length source $u$ in the new branch. They are distinct from the $V_{12}$ source in the initial model. One must take the infinite-volume limit first and remove explicit pion masses before this soft-log limit.

## Explicit breaking and ordinary pion scattering

Introduce a common explicit source and a leading isospin-breaking spurion at the level of the effective potential,
$$
 \Delta V=-\sqrt2\,J\,\mathrm{Re}\, L_0
            +\Delta_I(|L_1|^2+|L_2|^2).
$$
Here $J>0$ has dimension three and $\Delta_I$ has dimension two. The second tensor is the negative of the square of the 12 rotation on $L$, with a positive coefficient for $\Delta_I>0$. It is allowed by the unbroken electric subgroup. Its magnitude is independent input, not a derivation of the electromagnetic splitting in QCD. With the canonical kinetic term and $S=0$, the stationary equation is $2|\kappa|^2(r^2-u)+\delta=J/(\sqrt2 r)$. Hence
$$
 m_{\pi^0}^2=J/F,\quad
 m_{\pi^\pm}^2=m_{\pi^0}^2+\Delta_I,\qquad
 m_{\eta_3}^2=2\delta-m_{\pi^0}^2,\quad
 m_{\eta_{1,2}}^2=m_{\eta_3}^2+\Delta_I.
$$
This sign in the partner shift is required by the real vacuum. In particular at fixed $J$ one cannot lower $\delta$ through $m_{\pi^0}^2/2$ and continue to assume this branch is a minimum. The weakly split branch used for scattering has $s,|t_{\rm M}|,|u_{\rm M}|,m_{\pi^\pm}^2,m_{\pi^0}^2\ll2\delta\ll m_{\rm radial}^2,m_{\rm extra}^2$. The letters $t_{\rm M},u_{\rm M}$ here are Mandelstam invariants.

At the retained order take $L=r n$ with $n=(\sqrt{1-\pi^2/F^2},\pi/F)$. Through fourth order in the pions,
$$
 {\cal L}_\pi=\tfrac12 (\partial\pi)^2-\tfrac12 \sum m_i^2\pi_i^2
 +\frac{(\pi\cdot\partial_\mu\pi)^2}{2F^2}
 -\frac{m_{\pi^0}^2(\pi^2)^2}{8F^2}+\cdots .
$$

At this order the breaking tensor is purely quadratic in the Cartesian pion coordinates. Thus
$$
 {\cal M}_{ab\to cd}=\frac1{F^2}
 [\delta_{ab}\delta_{cd}(s-m_{\pi^0}^2)
  +\delta_{ac}\delta_{bd}(t_{\rm M}-m_{\pi^0}^2)
  +\delta_{ad}\delta_{bc}(u_{\rm M}-m_{\pi^0}^2)] .
$$
In particular $\pi^+\pi^-\to\pi^0\pi^0$ has slope $1/F^2$ and numerator $s-m_{\pi^0}^2$, even with the chosen leading charged splitting. In exact isospin the odd-isospin partial wave is $t_1^1=(s-4m_\pi^2)/(96\pi F^2)$ in the $32\pi$ partial-wave convention. The current algebra and Adler zero follow from the orbit. These facts alone do not measure a supercharge. Other breaking operators can modify the finite-mass terms.

### A charged odd state and its possible lifting

An unbroken R phase gives a massless charged Dirac particle and a massless neutral Weyl particle. A massive electron assignment therefore requires further breaking. For instance add a small real scalar tadpole $\tau_S S+\mathrm{h.c.}$, preserving $O(4)$ but breaking R. With the optional stabilizing soft term included, canonical stationarity gives
$$
 S_0=-\frac{\tau_S^*}{4|\kappa|^2 r^2+(c_S-2)\delta},\qquad
 m_\psi=2|\kappa S_0|.
$$
The transverse Hessian of the superpotential is $2\kappa S_0 I_3$. The compact orbit remains stationary with $\delta$ replaced in the radial and $\eta$ formulas by $\delta+m_\psi^2$. The new parameter lifts the charged and neutral fermions together. It does not explain an observed electron-to-neutrino mass hierarchy. Keep the induced heavy auxiliary splittings small compared to the heavy gap. The tadpole and $J,\Delta_I$ are turned off for (P6)–(P7), which require a pure D deformation.

## Deriving the two-body coupling and the first cut

The light spinor obeys $n_I\psi^I=0$ on the compact slice. Choose an orthonormal tangent frame $e_a^I$ along this sphere. For $n_0>0$ one choice is $e_a^0=-n_a$, $e_a^i=\delta_{ia}-n_i n_a/(1+n_0)$. Substituting $\psi^I=e_a^I\psi_a$ in the kinetic action gives
$$
 \omega_{\mu,ab}=e_a^I\partial_\mu e_b^I
 =\frac{n_a\partial_\mu n_b-n_b\partial_\mu n_a}{1+n_0}
 =\frac{\pi_a\partial_\mu\pi_b-\pi_b\partial_\mu\pi_a}{2F^2}+O(\pi^4).
$$
The term $i\psi^\dagger\bar\sigma^\mu\omega_\mu\psi$ is (P1). The factor $1/2$ comes from the tangent frame, not the normalization of a one-particle electric charge. Along the orbit the metric on tangent fields is a common multiple of the Euclidean metric. It cancels after canonical normalization. The reflection is important. With only proper isospin rotations one could couple the one-pion derivative to the triplet of fermion bilinears by $\epsilon_{abc}$, changing the amplitude by fermion exchange. Under the unbroken $O(3)$ the alternating tensor is odd, so this extra derivative coupling is forbidden. Higher-derivative terms, additional light fields and explicit symmetry-breaking vertices remain separate assumptions.

One must include the fermion pair in the unitarity test even below the next hadronic threshold. In the ungauged theory define the transverse current polarization by the tensor $p_\mu p_\nu-sg_{\mu\nu}$. A free unit-charge Dirac current has absorptive coefficient $\beta_\psi(1+2m_\psi^2/s)/(12\pi)$ from the two-body trace. For a charged scalar pair it is $\beta_\pi^3/(48\pi)$. Each expression vanishes below its pair threshold.

At leading order in the derivative expansion, contract the fermion pair from (P1) with the current. The longitudinal projection vanishes against the equal-mass pion difference, and the two minus signs in the contact and transverse tensor give $+s/(2F^2)$ times that polarization. The elastic scalar cut follows by integrating the odd pion amplitude against the unit vector-current matrix element. Thus for open channels
$$
 \boxed{\operatorname{Im}F_V(s)=
 \frac{s}{96\pi F^2}
 \left[\beta_\pi^3\,\theta(s-4m_{\pi^\pm}^2)
  +4\beta_\psi(1+2m_\psi^2/s)\,\theta(s-4m_\psi^2)\right]
 +\text{higher orders}.}                                            \tag{P8}
$$
With the specified breaking and charge current only the charged pion pair contributes the two-pion cut. For a massless charged fermion there is a cut down to zero, so a regular Taylor slope at zero cannot be assumed. The electric normalization $F_V(0)=1$ still holds in the ungauged current problem. Formula (P8) uses the combined current of both light sectors. It would be inconsistent to insert just the elastic pion phase into a current containing both states.

A second normalization check is independent of the contact exchange sign. In the rest frame $\int d\Phi_2=\beta/(8\pi)$ and the absorptive tensor equals one half the phase-space integral of the vacuum matrix element squared. The charge-one scalar gives angular mean $s\beta^2\delta_{ij}/3$ in spatial components. The Dirac spin sum gives $4(s+2m^2)\delta_{ij}/3$. Dividing by $s$ gives the two absorptive coefficients above. A single charged Weyl field would contribute half the massless Dirac weight. The two opposite charges of one real tangent triplet supply the full Dirac weight.

## Resolving the two-body interaction in the same model

One might lower the mass gap and hope the local contact ceases to apply. In the canonical model the tree response can be calculated before integrating out the radial fermions. Set $S_0=0$ first and work at $m_e=0$ with nonzero $J$. Then the two neutral Weyl fermions $\psi_S,\psi_0$ have Dirac mass $M=2|\kappa|r$. Absorb phases into fields. Expanding $-\tfrac12 W_{ij}\psi_i\psi_j$ in linear Cartesian variables gives
$$
 -M\psi_S\psi_0-\frac{M}{F}\psi_S
   (\pi^+\psi_-+\pi^-\psi_++\pi^0\psi_3)+\mathrm{h.c.}
$$
This uses $F=\sqrt2 r$. The two charged vertices share exactly the mass-to-decay-constant ratio. In an electron with left Weyl field $\psi_-$ and conjugate right Weyl field $\bar\psi_+$ each incoming electron of either chirality emits the negative pion. A charge-two exchange is absent. Thus $t_{\rm M}=(p_--k_-)^2$ is the only exchange variable. The chiral propagator has numerator $\not p_- -\not k_-$. The massless Dirac equation and conservation of the pair current replace this numerator between external spinors by $\tfrac12(\not k_+-\not k_-)$. With the two Yukawa vertices and the denominator $t_{\rm M}-M^2$, the coefficient of $\bar v\gamma^\mu u (k_+-k_-)_\mu$ is $+M^2/[2F^2(M^2-t_{\rm M})]$. The sign agrees with (P1). The resolved exchange replaces the contact term in linear coordinates. Adding both would count the heavy field twice. The contribution of the full tree exchange in (P2) is therefore obtained with
$$
 F_C(s,t_{\rm M})=\frac{M^2}{M^2-t_{\rm M}},\qquad
 t_{\rm M}=-\frac{s}{4}(1+\beta_\pi^2-2\beta_\pi\cos\theta).
$$
Here $\theta$ is the angle of the negative pion from the electron. At nonzero momentum transfer use the angular differential rate instead of pulling this expression outside the angular integral.

At leading electromagnetic order and with the pointlike photon vertex the resolved prediction is
$$
 \frac{d\sigma}{d\cos\theta}
 =\frac{\pi\alpha^2\beta_\pi^3}{4s}(1-\cos^2\theta)
 \left|1-\frac{s}{2e_{\rm em}^2F^2}\frac{M^2}{M^2-t_{\rm M}}\right|^2.       \tag{P9}
$$
This tree expression no longer assumes $s\ll M^2$, but still requires the canonical matching and perturbative control of the omitted interactions. In the threshold limit take the coefficient of $\beta_\pi^3$, since the actual tree cross section vanishes. The contact is reduced by the factor $M^2/(M^2+m_{\pi^\pm}^2)$. With the pure D shift and no additional $S$ soft mass, the scalar $S$ and $\eta_3$ eigenvalues give
$$
 M^2-2\delta>0,\qquad 2\delta-m_{\pi^0}^2>0 .
$$
Thus the magnitude of the extra threshold amplitude relative to photon exchange is strictly greater than
$$
 \frac{2m_{\pi^\pm}^2}{e_{\rm em}^2 F^2}
 \frac{m_{\pi^0}^2}{m_{\pi^0}^2+m_{\pi^\pm}^2}.                  \tag{P10}
$$
This lower bound tests even a relatively small radial mass. It is not a nonzero lower bound in the chiral limit. The calculation does not assume the derivative expansion for pion scattering at a low radial mass. Near a light radial threshold the simple chiral estimates (P1) and (P8) would separately require a new check.

With a small common fermion mass from the $S$ tadpole the neutral fermion mass matrix in the order $(\psi_S,\psi_0)$ is $\left(\begin{smallmatrix}0&M\\M&m_\psi\end{smallmatrix}\right)$ for real parameters. The exact chirality-preserving propagator replaces the form factor by
$$
 M^2\,\frac{M^2+m_\psi^2-t_{\rm M}}{(M^2-t_{\rm M})^2-m_\psi^2t_{\rm M}} .
$$

It differs from the massless expression by a relative $O(m_\psi^2/M^2)$ at spacelike transfer. There is also a helicity-changing propagator proportional to $M^2m_\psi$ over the same denominator, and possible spin-zero exchange. The threshold comparison (P10) concerns the leading vector amplitude with the small electron mass taken to zero before the threshold limit. For a nonzero mass one must keep the angular projection, Coulomb corrections and additional helicity contributions. Stability of the $S$ diagonal entry still requires $M^2>2\delta$ for $c_S=0$, while the imaginary pion condition becomes $2(\delta+m_\psi^2)>m_{\pi^0}^2$. A separate positive soft shift on the elementary singlet relaxes the first bound. Such a shift can make a very light radial mediator possible, with an independent mass and angular dependence in (P9).

## Limits of the symmetry test

The small-current and chiral limits are distinct. Switch off all explicit pion sources and electromagnetism to measure (P7). Keep soft splitting positive, then use small pion sources to calculate the isospin-resolved currents and scattering. If the breaking scale becomes too low for $s\ll m_\eta^2$, the extra scalars can participate in the cut and one must retain them. Lowering the splitting alone leaves the tree coupling in (P9) intact at fixed $M,F$. If new mass mixing transfers the tangent projection to a heavier charged fermion, (P5) tests the residual electron overlap. A nonstandard embedding, a new opposite-sign vector exchange, or independent derivative operators would require their own coefficients and tests.

The pure D term used here is explicit breaking. It neither implies a Goldstino nor cancels a decay to one. In a spontaneous-breaking completion the [independent light-Goldstino decay bound](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/GOLDSTINO-RESPONSE.md#can-a-spontaneously-broken-sector-furnish-the-light-endpoint) requires the same partner projection and a separate on-shell matching. The existence of a Goldstone triplet in this confining theory does not establish a shared microscopic current with ordinary QCD. A weak decay, the timelike current, and the crossed two-body rate involve distinct matrix elements that must be normalized in a common theory.

## Confronting the direct electron assignment with the pion data

There is a large discrepancy already at low energy. We use $F=92.0$ MeV as an illustrative physical calibration in the axial convention above, $m_{\pi^\pm}=139.57039$ MeV, $m_{\pi^0}=134.98$ MeV and $\alpha(0)^{-1}=137.035999177$. The axial convention has $f_{\pi^\pm}=\sqrt2 F$ in the isospin limit. For orientation, [RBC/UKQCD](https://arxiv.org/abs/1411.7017) gives $f_\pi=130.2(9)$ MeV using a hadronic scale, or $F=92.1(6)$ MeV. See also [the PDG decay constants](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-pseudoscalar-meson-decay-cons.pdf), [charged](https://pdglive.lbl.gov/Particle.action?node=S008) and [neutral](https://pdglive.lbl.gov/Particle.action?node=S009) pion entries and [CODATA](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv%7Csearch_for=atomnuc). Small changes in these calibrations have little effect on the following order-of-magnitude tests. They do not constitute a matched determination of the parameters of the new theory.

### An on-shell test with no angular extrapolation of the new term

At $\sqrt{s}=360.352$ MeV the [CMD-3 LOW2020 sample, Table V](https://arxiv.org/pdf/2302.08834v3#page=54) gives a dressed apparent form factor squared of $1.781\pm0.035\pm0.015$. At $380.968$ MeV the corresponding value is $1.950\pm0.034\pm0.016$. The quoted uncertainties are statistical and systematic. These are ratios inferred using a reference QED process, not separate measurements of the photon and contact amplitudes.

Consider the first point. With pointlike tree form factors $s/(2e_{\rm em}^2F^2)=83.65$ and the squared bracket in (P2) is about $6.83\times10^3$. Retaining the extra neutral fermion softens the prediction. Even so, in the pure D branch its mass obeys (P10). For every angle put
$$
 z(s,\theta)=\frac{s}{2e_{\rm em}^2F^2}
                   \frac{M^2}{M^2-t_{\rm M}} .
$$
Since $-t_{\rm M}\le s(1+\beta_\pi)^2/4$, one obtains
$$
 z(s,\theta)>
 \frac{s}{2e_{\rm em}^2F^2}
 \frac{m_{\pi^0}^2}{m_{\pi^0}^2+s(1+\beta_\pi)^2/4}
 \simeq 14.55.                                                     \tag{D1}
$$
In the threshold limit (P10) gives about $24.26$ for the amplitude ratio. At $360.352$ MeV the squared bracket in (P9) exceeds $183$ throughout the angular range. This is a pointwise test. Restricting to a smaller angular acceptance with any common nonnegative efficiency leaves the same lower bound on the leading rate ratio. In particular it would be unsafe to evaluate only the forward angle or to compare an angle-independent contact to a detector average when the mediator is resolved.

For a more general statement let $B$ bound the magnitude of the rest of the normalized amplitude for this helicity structure, including the photon vertex and any other known corrections to the bracket. Assume the canonical real exchange is unchanged. For a full electron assignment the squared bracket must exceed $(14.55-B)_+^2$ up to the rounding in (D1). Even $B=2$ would give a ratio above $157$. Admitting the central CMD-3 value plus both quoted errors added linearly as an illustrative cap would require $B$ at least about $13.2$ for the integrated comparison to become possible. This is a necessary size of the compensating contribution, without fitting its phase. An extra destructive term of that size, a much smaller electron projection, altered stability conditions or dynamics invalidating (P9) would have to be explained. If both chiralities have a common projection probability $p$ and the same mediator factor with $B=2$, then $p\lesssim0.231$ is necessary by this deliberately conservative pointwise bound.

**What the data comparison assumes.** The pion yield in [the CMD-3 analysis, equation (3)](https://arxiv.org/html/2302.08834v3) is normalized with electron scattering and corrected for event selection and radiation. Vacuum polarization is included in the quoted form factor. One should keep these conventions separate from a bare, final-state-radiation-inclusive cross section. [KLOE, Table 2](https://arxiv.org/pdf/1006.5313#page=12), for example, gives the latter at $s=0.125$ and $0.135$ GeV$^2$ as $76\pm9$ and $77\pm10$ nb respectively with statistical errors there. The two samples agree on the relevant scale. The Born comparison above assumes the normalization channel, electron couplings and radiation corrections stay close to the usual ones. It is not a detector-level bound on arbitrary new interactions. A precision test should use the measured angular acceptance and radiative conventions, including any new contributions to the luminosity determination. A large change to the electron sector would require a joint analysis.

### A spacelike cross-check

Take $t<0$ as the momentum transfer of the electromagnetic current. In the **local** vector approximation with common projection $p$, the electron scattering experiment would see
$$
 F_{\rm app}(t)=F_V(t)-p\,\frac{t}{2e_{\rm em}^2 F^2}F_C(t) .
$$
The extra term adds for spacelike momentum if both form factors are positive. With both set to one and $p=1$, the prediction at $t=-0.015$ GeV$^2$ is about $114$ for $|F_{\rm app}|^2$. The [NA7 table, p. 192](https://ricerca.sns.it/retrieve/e3aacdfe-2eef-4c98-e053-3705fe0acb7e/A-measurement-of-the-space-like.pdf#page=25) reports $0.944\pm0.007$ with an additional common normalization uncertainty of about $0.9\%$. A local approximation here requires a heavy mediator compared also with the crossed-channel energy at the beam momentum. One cannot infer that just from small $|t|$.

For a mass regulator making both slopes finite, the derivative of the contact at zero needs only $F_C(0)=1$. With no extra electron vertex slope, the leading apparent charge-radius shift is
$$
 \langle r^2\rangle_{\rm app}-\langle r^2\rangle_V
   =-\frac{3p}{e_{\rm em}^2 F^2}
   \simeq -150.5\,p\ {\rm fm}^2 .                                \tag{D2}
$$
This uses the local limit and a fixed photon convention. [NA7](https://doi.org/10.1016/0550-3213(86)90437-2) reports $0.439(8)$ fm$^2$ in its preferred analysis. An independent pure-QCD determination by [Wang and collaborators](https://doi.org/10.1103/PhysRevD.104.074502) gives $0.430(5)(13)$ fm$^2$. [Gao and collaborators](https://doi.org/10.1103/PhysRevD.104.114515) give $0.42(2)$ fm$^2$. These numbers show the scale of the effect. They do not imply a precision mixing bound. The matching of the electromagnetic and pure-QCD conventions, the additional cut in (P8), extrapolation to zero transfer and possible electron form factors have to be addressed. In the massless limit a nonanalytic slope can invalidate (D2). An arbitrary change in the hadronic slope can mimic a vector contact at this order, and two electron-channel experiments alone do not eliminate this ambiguity.

The original goal of this calculation was to obtain a physical check of a common composite multiplet. The supersymmetric construction supplies a pion scattering theorem and a contact-independent soft logarithm with different probes. The full electron assignment in the simplest weakly corrected branch fails the rate comparison by a large margin. The obstruction comes from the strength of the required current, even though its quantum numbers match.

## The minimum rate over unknown electromagnetic form factors

Set $m=m_{\pi^\pm}$, $m_0=m_{\pi^0}$, $e^2=4\pi\alpha$, $Z=s/(2e^2F^2)$ and $x=\cos\theta$. Let $\mathcal F$ be an arbitrary complex angle-independent photon amplitude in units of the pointlike photon amplitude. Use $\beta=\beta_\pi$. In this section $Z$ is a dimensionless kinematic factor. Normalize the integrated rate to $\sigma_0=\pi\alpha^2\beta^3/(3s)$ and write $\langle\,\cdot\,\rangle$ for the normalized angular average with weight $3(1-x^2)/4$. Define
$$
 a=s/2-m^2,\quad b=s\beta/2,\quad
 d=M^2/(M^2+a),\quad z=b/(M^2+a),\qquad f=d/(1-zx).
$$
Here $a^2-b^2=m^4$ and $0<z<1$. Elementary integration gives, with $L=\operatorname{atanh}(z)/z$,
$$
 H_1=\langle(1-zx)^{-1}\rangle=\frac{3}{2z^2}[1-(1-z^2)L],
 \quad H_2=\langle(1-zx)^{-2}\rangle=\frac3{z^2}(L-1).
$$
One check is $H_2=(zH_1)'$. The exact integrated Born result is
$$
 \boxed{\frac{\sigma}{\sigma_0}
 = |{\cal F}-Zd H_1|^2+Z^2 d^2(H_2-H_1^2)
 \ \ge\ R_{\min}=Z^2d^2(H_2-H_1^2).}
$$
The minimum is attainable pointwise in energy over arbitrary complex ${\cal F}$. It is unchanged by an extra angle-independent vector contact. There is no positive universal floor for a strictly constant contact. For $z\to0$, $H_2-H_1^2=z^2/5+O(z^4)$. A finite-angle acceptance with known efficiency uses its own normalized weight in the same variance identity. A strong angular dependence of the efficiency can change the floor substantially.

For a separate shape measurement define $B(x)=(d\sigma/dx)/(d\sigma_0/dx)$ inside the angular acceptance. For trial M,
$$
 (1-zx)^2 B(x)=|{\cal F}|^2(1-zx)^2
    -2Zd\,\operatorname{Re}{\cal F}\,(1-zx)+(Zd)^2.
$$
It is a quadratic polynomial whose coefficients obey the linear constraint that evaluation at $x=1/z$ gives $(Zd)^2$. This is a linear combination of three independently measured polynomial coefficients, not a physical event at an angle outside the acceptance. A binned analysis can fit the three templates $1,(1-zx)^{-1},(1-zx)^{-2}$ with acceptance folded into each and compare the last coefficient with $(Zd)^2$. The coefficients must also obey positivity of the squared imaginary part. If charge assignment is lost, the even average $B_{\rm ev}(x)=[B(x)+B(-x)]/2$ has
$$
 (1-z^2x^2)^2B_{\rm ev}
 = |{\cal F}|^2(1-z^2x^2)^2-2Zd\,\operatorname{Re}{\cal F}(1-z^2x^2)
   +(Zd)^2(1+z^2x^2).
$$
The analogous polynomial in $x^2$ takes value $2(Zd)^2$ at $1/z^2$. The fit becomes ill-conditioned for very heavy M. Additional angular amplitudes, two-photon exchange, radiation, and nontrivial dressing of the neutral exchange require separate control. An arbitrary function of s multiplying the electromagnetic current alone does not affect these identities.

### A comparison that retains the scattering angle

If [CMD-3 Table V](https://arxiv.org/pdf/2302.08834v3#page=54) at 400.059 MeV, $R=2.168\pm0.039\pm0.014$, were a full-angle Born ratio for this process, an illustrative ceiling $R\le2.4$, with no confidence-level meaning, would exclude $30.5\ {\rm MeV}\le M\le1.255$ GeV for the specified neutral exchange and any angle-independent ${\cal F}$ ($R_{\min}=2.464$ and $2.425$ at the endpoints). A heavier state needs $|{\cal F}|\gtrsim97$ with $g^2/(16\pi^2)>1.17$. The variance test cannot exclude a tuned constant amplitude in the infinite-mass limit. A retrospective light choice $M=27.5$ MeV, ${\cal F}=1$ reproduces three published totals but with differential ratios $0.074$ and $16.4$ at $x=\mp0.8$. No detector-level fit has been made.

## Crossing and an open decay channel

For $\pi^- e^-\to\pi^- e^-$, cross the incoming positron and outgoing positive pion. The annihilation s becomes $t_{\rm el}=-Q^2$, and the neutral propagator is evaluated at $u_{\rm el}=2(m^2+m_e^2)-s_{\rm el}-t_{\rm el}$. A fixed-target beam of energy $E_\pi$ gives $u_{\rm el}=m^2+m_e^2-2m_e E_\pi+Q^2$. At leading order in the vector amplitude the apparent form factor becomes
$$
 {\cal F}_{\rm eff}(-Q^2)={\cal F}(-Q^2)+
 \frac{Q^2}{2e^2F^2}\frac{M^2}{M^2-u_{\rm el}},
 \quad
 \Delta r^2=-\frac{6}{2e^2F^2}\frac{M^2}{M^2-u_{\rm el}(0)} .
$$
This sign is the opposite of the timelike change in the amplitude bracket expressed at positive $Q^2$. The apparent spacelike slope depends on the beam energy. A difference of apparent form factors at the same $Q^2$ and two beam energies removes an arbitrary common electromagnetic form factor, provided the spacelike amplitudes are real and their signs are set by continuity.

There is also a tree-level decay whenever $M+m_e<m$. Neglecting $m_e$ in the width and using $g=M/F$ gives $\Gamma(\pi^\pm\to e^\pm+\text{neutral})=\frac{g^2m}{8\pi}(1-M^2/m^2)^2$. At the retrospective $M=27.5$ MeV this is $0.458$ MeV, about $1.8\times10^{13}$ times the measured total width, so a light mediator that reduces the rate is excluded by the [charged-pion lifetime](https://pdg.lbl.gov/2025/listings/rpp2025-list-pi-plus-minus.pdf#page=3).

## Pion scattering near a light radial state

For the linear sigma amplitude with a finite radial pole see [Black and collaborators, equation (1)](https://arxiv.org/pdf/0904.2161), allowing for the different decay-constant normalization. The Lagrangian parameter is not an identification with the measured broad QCD scalar pole.

With the explicit sources in the candidate and vanishing S tadpole, the real radial field has
$$
 m_\sigma^2=M^2+m_0^2,\quad g_{\sigma\pi\pi}=M^2/F,
 \quad m_S^2=M^2-2\delta,\quad m_{\eta_3}^2=2\delta-m_0^2 .
$$
For example the real part of the potential is
$\frac{|\kappa|^2}{4}[(F+\sigma)^2+\pi^2-2u]^2
 +\frac{\delta}{2}[(F+\sigma)^2+\pi^2]-J(F+\sigma)
 +\frac{\Delta_I}{2}(\pi_1^2+\pi_2^2)$.
Use the stationary equation $|\kappa|^2(F^2-2u)+\delta=m_0^2$. The real radial exchange and the quartic then give the exact tree charge-exchange amplitude
$$
 \boxed{
 {\cal M}_{+-\to00}(s)=
 -\frac{M^2}{F^2}+\frac{M^4}{F^2(M^2+m_0^2-s)}
 =\frac{s-m_0^2}{F^2}\frac{M^2}{M^2+m_0^2-s}.}
$$
The crossed terms use the corresponding Mandelstam argument in each Kronecker structure. The Adler zero and its derivative survive for any nonzero M, but the radius of the derivative expansion around the zero is set by $M^2$. At the charged threshold $s=4m^2$ the ratio to the normalized leading chiral prediction is about $-0.0128$ for 27.5 MeV and has magnitude below 0.016 for $M\le30.5$ MeV. The physical scattering theorem cannot be inferred merely from the existence of the formal Adler zero in this regime.

A local minimum of the pure-D action requires $m_0^2<2\delta<M^2$, and the light exchange branch has no such interval. A stabilizer $c_S\delta|S|^2$ removes the $S$ tachyon but leaves the amplitude above and the charged-pion decay unchanged. The soft logarithm (P6)–(P7) requires $m_0\to0$ and then $\delta/M^2\to0$ at fixed nonzero $M$. It does not validate the electron identification.

A more general noncanonical theory can change the radial mass relation, the off-shell neutral vertex or the spectrum of exchanges. The exact variance bound assumes a single undressed neutral exchange of the specified strength and an angle-independent extra vector amplitude. The stability and scattering calculations assume the displayed canonical potential. Distinguishing these scopes makes the model testable without assigning the exclusions to confinement or supersymmetry in general.

## A massive neutral exchange in pion beta decay

This scout for [#29](https://github.com/arivero/dualsm/issues/29) realizes an explicitly broken current of the type requested in [#28](https://github.com/arivero/dualsm/issues/28). It keeps the charged and neutral components of one real pion triplet. Its flat visible kinetic term and weak-current matching are additional assumptions. It does not import the nonlinear tangent connection of the preceding sections. Here we can calculate the contact in a specified action and then vary it without changing either pole residue. No neutron is identified with a Goldstino.

### A pole lifted by a scalar source

Work with a single rigid supersymmetry, a nilpotent chiral field $X^2=0$, a neutral chiral field $N$ and the three visible chiral fields $\Phi_-,\Phi_+,\Phi_0$. Their visible fermions are $e,E,\nu$ respectively. Add conjugate mass partners $e^c,E^c$. Use R charges two for $X,e^c,E^c$, zero for $N,\Phi$. Use a canonical visible kinetic term initially. In a patch with positive kinetic metrics take
$$
 \begin{aligned}
 W&=f X +m_e\Phi_-e^c+m_E\Phi_+E^c,\\
 K&=N^\dagger N+K_{\rm vis}+X^\dagger X/P,\qquad
 P=1+(\mu^2 |N|^2+V_s)/f^2,\\
 \Delta V_{\rm explicit}&=-\tau(N+\bar N).
 \end{aligned}
$$
Take $f,\mu,\tau$ real positive, of dimensions two, one and three. Use scalar components in the deformation. The real quadratic polynomial $V_s$ in $P$ is the desired positive visible scalar potential minus the scalar masses already in $W$. Write
$$
 \pi^+=(\phi_++\phi_-^*)/\sqrt2,\quad
 a^+=(\phi_+-\phi_-^*)/\sqrt2,\quad
 \phi_0=(\pi^0+i a^0)/\sqrt2 .
$$
Choose the coefficients of $|\pi^+|^2,(\pi^0)^2/2$ in the total visible potential to be $m_+^2,m_0^2$, with positive masses for $a^+,a^0$ and both conjugate scalars. Keep the extra fermion $E$ and the other scalars above the pion window. The auxiliary potential at $X=0$ contains $f^2P$. Hence the origin in visible fields and $n=\langle N\rangle=\tau/\mu^2$ give a stationary local minimum with both real $N$ curvatures $\mu^2$.

Use the current of the whole undeformed action including the hidden and visible fields, normalized by $\{Q_\alpha,\bar Q_{\dot\beta}\}=2\sigma^\mu_{\alpha\dot\beta}P_\mu$. The only explicit variation is $\partial J=\sqrt2\tau\psi_N$ up to the continuation phase. The normalized spinor is $G=\psi_X/\sqrt{P_0}$, $P_0=P(n,0)$. Since $\Gamma^X_{Xi}=-\partial_i\log P$, the covariant Hessian of $W$ gives
$$
 \mathcal F=f\sqrt{P_0},\qquad M=\frac{\mu^2 n}{\mathcal F}=\frac{\tau}{\mathcal F},
 \qquad \mathcal F^2=f^2+\tau^2/\mu^2 .
$$
The direct current residue follows separately from the normalized auxiliary expectation. $G,\psi_N$ form one Dirac line. Removing $\tau$ at fixed $f$ sends $M$ to zero while $\mathcal F\to f$. At finite breaking the energy of the deformed vacuum need not equal $\mathcal F^2$. For any benchmark $0<M<\mu$ the corresponding hidden inputs are $\tau=M\mathcal F$ and $f=\mathcal F\sqrt{1-M^2/\mu^2}$. These are free parameters. This mechanism derives a fermion mass from a scalar shift but gives no gluonic calibration of $\tau$.

### Matching the two transitions and the four legs

In this basis the coupling of $G\psi_i$ is $\partial_i V_s/\mathcal F$ up to a common sign. Thus the terms involving $\pi^+ e G$ and $\pi^0\nu G$ have magnitudes
$$
 g_+=\frac{m_+^2-m_e^2}{\sqrt2\,\mathcal F},\qquad
 g_0=\frac{m_0^2}{\sqrt2\,\mathcal F}.
$$
Each $1/\sqrt2$ comes from a distinct real scalar projection. The inverse transition has the conjugate coefficient. In the projected convention of #28, for either leg $A=1/\sqrt2$, $\Delta=m_\pi^2-m_\ell^2$, $L=\mathcal Fg/(s-M^2)$ and $sL-\Delta A=M^2\mathcal Fg/(s-M^2)$. The regular part of the divergence is zero at tree level. This agrees with the $\tau\psi_N$ insertion through the chirality-changing propagator. Inside ordered products include the graded variations of the other insertions. Eliminating the auxiliaries implements their coincident contractions once. For $M>m_++m_e$ the inverse decay opens, so the real pole is a leading narrow-width approximation. The lighter $\pi^0\nu$ cut must be retained for inclusive pion decay. No constant pole width is used below threshold.

Take a measured weak vertex as an external matching input. Write $q=p-k=p'+l$, $s=q^2$ with charged and neutral pion momenta $p,p'$ and positron and neutrino momenta $k,l$. Let $J^\mu=\bar u(l)\gamma^\mu P_Lv(k)$, $g_W=2G_F V_{ud}^*$ and take neutrino masses zero. For one common neutrino direction,
$$
 \mathcal M=g_W J\cdot(p+p')+
 \left(\frac{\lambda}{M^2-s}+\frac{\kappa}{2}\right)J\cdot q,
 \qquad |\lambda|=g_+g_0 .
$$
Opposite chiral projectors keep the momentum numerator. The on-shell identities are $J\cdot l=0$ and $2J\cdot q=J\cdot(p+p\prime)+m_e\bar u(l)P_Rv(k)$, so an electron-mass term survives. For canonical $K_{\rm vis}$ there is no two-visible-scalar, two-visible-fermion connection at the origin. At this order $\kappa=0$. No other fermion has both vertices and no radial field couples to the required visible pair. A neutral source pointing along $z_i\nu_i$ interferes with the weak amplitude in proportion to $\sum_i U_{ei}^*z_i$. Its squared contribution is proportional to $\sum_i|z_i|^2$. A sterile orthogonal direction still contributes to the rate.

Now allow the real Kähler potential to include $\kappa\Phi_-\Phi_+(\Phi_0^\dagger)^2/2+\mathrm{h.c.}$ with complex coefficient $\kappa$ of dimension $-2$. It preserves all the stated exact charges. The covariant fermion kinetic term gives $i\kappa\phi_0^*\bar\nu\bar\sigma^\mu\partial_\mu(\phi_+ e)$, or the displayed contact after projection, choosing its phase accordingly. It changes no quadratic term or three-leg residue. Field redefinitions can redistribute this term and the regular part of an off-shell vertex. Their sum in the amplitude is measurable. The independent invariant here differs from [the two-external-Goldstino example](https://arxiv.org/pdf/hep-th/9709111#page=3), where a scalar is exchanged.

### Rate and a shape test after cancellation

Set $\lambda=w\lambda_0$ with $\lambda_0=(m_+^2-m_e^2)m_0^2/\mathcal F^2$. For $(m_+,m_0,m_e)=(139.57039,134.9768,0.510999)$ MeV, $M=0.940$ GeV, $\mathcal F=(0.940\ {\rm GeV})^2$, $G_F=1.1663787\times10^{-5}$ GeV$^{-2}$ and [nuclear $|V_{ud}|=0.97367(32)$](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf#page=2), the [integration](../scripts/pion_beta_pole.py) with $\kappa=0$ gives
$$
 \frac{\Gamma_{\rm Born}}{\Gamma_{\rm SM,Born}}
 =1+23.13128\,\operatorname{Re}w+133.76443\,|w|^2 .
$$
Using 0.974 instead recovers the coefficients 23.12344 and 133.67380 of the issue. The joint projection predicts $|w|=1/2$. Even the destructive phase then gives 22.875, while an orthogonal neutrino gives 34.441.

For one retrospective comparison take the [inclusive SM normalization](https://arxiv.org/pdf/2502.18384#page=8) $1.0390(8)\times10^{-8}(|V_{ud}|/0.97435)^2$, or $1.03755\times10^{-8}$ here. It contains the radiative correction. Multiplying by the Born ratio gives an illustrative minimum branching fraction $2.37\times10^{-7}$. Compare the [PIBETA pion-stop normalization](https://arxiv.org/pdf/hep-ex/0312030#page=4) $1.042(4)(10)\times10^{-8}$. This avoids normalizing to $\pi_{e2}$, which has no new tree diagram here because $G$ does not mix with $\nu$ and the neutral scalar has zero expectation. The different PIBETA normalizations use overlapping events. Moving the measured numerator up and the SM denominator down by twice their respective quadrature errors gives an illustrative ceiling 1.02713, hence $|w|\le0.1741$ for any phase or $0.01425$ for a sterile direction without contact. This is a scale comparison, without a confidence interpretation or detector acceptance fit.

To reproduce the shape, set $a=m_0^2$, $b=(m_+-m_e)^2$, $L=(s-a)/2$, $K=(m_+^2-s-m_e^2)/2$, $P=\sqrt{K^2-m_e^2s}$. Let $z$ be the cosine between $l,k$ in the $q$ rest frame. In units $g_W$ write the coefficients of $J\cdot q,J\cdot k$ as $U=2+c_q+w\lambda_0/[g_W(M^2-s)]$, $V=1+c_k$. Here $c_q=\kappa/(2g_W)$ and we allow a second constant contact $c_k$ for the test. The spin trace and factorized phase space give
$$
 \frac{d^2\Gamma}{ds\,dz}=\frac{|g_W|^2 P L^2}{64\pi^3 m_+^3 s}
 \left[(K+Pz)|U|^2+2m_e^2\operatorname{Re}(UV^*)
           +\frac{m_e^2}{s}(K-Pz)|V|^2\right].
$$

For $w=+1/2$ and $c_k=0$ two real contacts restore the SM Born rate. They have separate consequences in the same conventions.

| $c_q$ | Mean positron energy (MeV) | Extra $J\cdot q$ coefficient in units $g_W$ at crossed $s=0.10$ GeV$^2$ |
|---:|---:|---:|
| $-15.57298$ | 2.33817 | $-2.803$ |
| $-11.57111$ | 2.33259 | $+1.199$ |

The Born SM mean is 2.33506 MeV. The crossed point is above the $\pi e$ threshold. Local cancellation of the rate cannot erase the pole.

**A contact-independent Dalitz moment at this order.** Write $h=(s-a)(M^2-b)/[(b-a)(M^2-s)]$, $\rho=(b-a)/(M^2-b)$. Then $1/(M^2-s)=(1+\rho h)/(M^2-a)$. In the probability measure proportional to $P^2L^2\,ds/s$, project $h^2$ off the span of $1,h,1/s$, and normalize the residual $Q$ to unit norm with positive inner product against $h^2$. The angular moment removes the isotropic term. Its remaining bracket is $|U|^2-m_e^2|V|^2/s$. Since $U$ is affine in $h$, the projection removes the two constant contacts and their interference with the pole. Thus
$$
 \frac{\int zQ\,d(\Gamma-\Gamma_{\rm SM})}{\Gamma_{\rm SM,Born}}
 =4.635\times10^{-8}|w|^2 .
$$
This remains true for complex constant contacts and incoherent final states with the summed weight squared. The effect for the projected pair is $1.16\times10^{-8}$ in this moment, far below the accuracy implied by a tree approximation. Restoring $1/s$ in the projection matters even at small electron mass.

**What remains to match.** The rate illustration uses a common inclusive multiplier. The moment and positron means are Born observables. The [radiative Dalitz density](https://arxiv.org/pdf/hep-ph/0209226#page=4) depends on photon acceptance and momentum-dependent form factors. Independent derivative contacts, radiative corrections to the new vertices and pion isospin matching can obscure the moment. The nonlinear tangent model has a further connection term. To turn this test into a bound on a hadronic pseudo-Goldstino requires those inputs, the physical neutral overlap and a dynamical origin for the hidden deformation.
