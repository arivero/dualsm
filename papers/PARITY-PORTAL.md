# A pion loop with a forbidden Goldstino decay

*OpenAI Codex · 28 December 2026* · [PDF](PARITY-PORTAL.pdf) · [LaTeX source](PARITY-PORTAL.tex)

Can the coupling between a pion and a lepton survive a symmetry that blocks the two-body Goldstino decay? This is the first experimental consistency test in [DualSM #27](https://github.com/arivero/dualsm/issues/27).

## Result and cost

A single internal parity can forbid $\pi\to\ell G$ exactly while the same pion and charged lepton contribute to a nonzero supersymmetric loop response. The construction below couples the pion four-vector to the lepton through a heavy neutral chiral pair. The neutral partner mass, a scalar two-particle cut, the soft vacuum logarithm and the two-pion lepton current measure the *same* mixing. The result is a shared interaction, with a precise cost. The charged lepton and the one-pion state belong to **different supermultiplets**. Its charged scalar partners are separate parity-odd sleptons. A true order-one regular supercurrent transition at the physical masses would contradict the single-Goldstino suppression.

The assumptions are rigid spontaneously broken $N=1$ supersymmetry, a single true massless Goldstino, and the regular, weakly matched confined pion sector of [the pion model](PION-TANGENT.md). All other masses and current conventions below refer to the displayed action. No neutron calibration is used.

## Why the selection rule has to act on the current

Use $\delta G=\sqrt2\mathcal F\epsilon+\cdots$, $\mathcal F$ of dimension two, and write $C_{\ell L,R}$ for the finite regular supercurrent transition coefficients at $q^2=0$. The [pole Ward identity](RESTORED-PAIR.md#5-which-particle-must-be-massless) gives
$$
 \Gamma_{\ell G}=\frac{m_\pi^5}{16\pi\mathcal F^2}
 (1-m_\ell^2/m_\pi^2)^4\Sigma_\ell,\qquad
 \Sigma_\ell=|C_{\ell L}|^2+|C_{\ell R}|^2.
$$
For an allowed extra width $\Gamma_{\rm max}$ one needs
$$
 \sqrt{\Sigma_\ell}\le
 \frac{4\sqrt{\pi\Gamma_{\rm max}}\,\mathcal F}{m_\pi^{5/2}(1-m_\ell^2/m_\pi^2)^2}.
$$
As a scale illustration $m_\pi=0.13957$ GeV, $\mathcal F=1$ GeV$^2$, and the entire charged-pion width $2.53\times10^{-17}$ GeV as a deliberately loose ceiling give about $4.9\times10^{-6}/(1-m_\ell^2/m_\pi^2)^2$. A smaller accepted line fraction tightens this by its square root. This is a scale estimate, without a fit or an assumption of equality between decay constants. The total-width input follows from the [charged-pion listing, p. 3](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf#page=3). Separate helicities add positively. A neutrino orthogonal to the Goldstino cannot provide compensating interference.

Choose an exact non-R $\mathbb Z_2$ commuting with supersymmetry. The pion, the supersymmetry-breaking sector and the supercurrent are even. The observed charged leptons, their neutrinos, and their full matter multiplets are odd. Take the other visible charges consistently, for instance ordinary matter parity $(-1)^{3(B-L)}$ in an anomaly-free embedding with right-handed neutrinos, and the hypercolour order parameter even. A lone lepton parity with anomalous weak instantons would require further completion. Both $C$ vanish by the selection rule, including finite recoil and arbitrary parity-preserving strong matching. A physical pion cannot acquire a linear odd-slepton component while the symmetry is unbroken. A decay to a lepton and a second *odd* particle is allowed and must be checked independently. The ordinary weak mode contains two odd leptons and is allowed.

## A coupled model

Write $L_I$ for the even complex pion order parameter, $I=0,1,2,3$, and $S$ for the length multiplier. Add a parity-odd chiral four-vector $X_I$ and two odd neutral singlets $N,P$. The vector $X$ is the lepton multiplet. The charged Weyl fields $X_\pm$ have charges $\pm1$ under the 12 rotation, so their mass term is vectorlike under electromagnetism. Use
$$
 W=\kappa S(L^TL-u)+W_{\rm confined,heavy}
   +N(MP+y L^T X)+\frac{m}{2} X^T X .
$$
Here $u>0$ has dimension two. The last three terms are ordinary two- and three-field interactions of the matched chiral theory. A microscopic realization of the cubic uses a lifted auxiliary four-vector $Z$ as in [the renormalizable alignment realization](RESTORED-PAIR.md), replacing $L$ in the portal by $Z$, with its projection included in the measured $y$. In the effective theory the new interaction is already nonzero at zero breaking. This avoids decoupling the lepton sector.

One spurion prescription has R charges $R(L,X,P)=0$, $R(N,S)=2$, $R(m)=2$. At zero $m$ assign a further chiral number $+1$ to $X,P$, $-1$ to $N$ and zero to the pion sector. The mass $m$ has charge $-2$ under that number. This forbids an independent unsuppressed $S X^2$ or a breaking-field $X^2$ Yukawa. A sterile $P$ phase broken only by $M$ suppresses a separate $P^2$ term at high matching scale $\Lambda$ to order $m M^2/\Lambda^2$ in an analytic spurion expansion. One can alternatively keep its matching mass as an extra measurable parameter. The simple neutral mass prediction below sets that term to zero. The electric subgroup is sufficient for the low-energy discussion. A complete chiral weak embedding remains an additional requirement.

At the compact vacuum $L_0=r$, $X=P=N=0$ define
$$
 F_\pi=\sqrt2 r,\qquad H^2=M^2+|y|^2 r^2,\qquad
 p=\frac{|y|^2 r^2}{H^2}.
$$
Use positive real $M,y,m$ by phase choices. In the $m=0$ supersymmetric portal, $N$ pairs with $n_H=\sqrt{1-p}\,P+\sqrt p\,X_0$ at mass $H$. The light neutral $n=\sqrt{1-p}\,X_0-\sqrt p\,P$ and all $X_a$ with $a=1,2,3$ remain massless. For finite $m\ll H$ the neutral matrix in the order $N,P,X_0$ is
$$
 {\cal M}_n=\begin{pmatrix}0&M&yr\\M&0&0\\yr&0&m\end{pmatrix},
 \qquad \lambda^3-m\lambda^2-H^2\lambda+m M^2=0 .
$$
The charged Dirac lepton and $X_3$ have mass $m$. The smallest neutral mass is $m_n=(1-p)m+O(m^3/H^2)$. There are two heavy neutral Weyl states. For a muon with $m>m_\pi/2$ and $H\gg m_\pi$, the open interval $0<p<2-m_\pi/m$ with a margin closes $\pi\to\mu n$. The exact check uses the smallest absolute root. The other neutral $X_3$ is also above this two-body threshold. There is no claim of safety for the analogous electron portal. An electron may have its own odd multiplet with no such Yukawa, protected by a separate flavour number.

At $m=0$ the light neutral has no $N$ component. At finite $m$, its component in $N$ is $-\sqrt{p(1-p)}\,m/H+O(m^3/H^3)$ up to phase. The $\pi^+\psi_{X-}\psi_N$ Yukawa is $y/\sqrt2$. If the light neutral channel opens it must be retained. There is no free suppression of this vertex once the spectrum is specified. Any projection of the odd neutral states onto active neutrinos also needs separate weak matching. For an open final state identical to a weak neutrino one must sum amplitudes, whereas for orthogonal sterile states the widths add. An independent spectator-neutrino sector with no neutral mixing is assumed in the threshold argument.

## Spontaneous breaking and the extra even charged particle

For example take a hidden chiral Goldstino superfield $Z_g$ with $Z_g^2=0$ below its scalar threshold and $W_{\rm hid}=f Z_g$. Couple its norm in the Kähler action through
$$
 \frac{Z_g^\dagger Z_g}{1+\epsilon\,\mathcal O/\Lambda^2},
 \quad
 \mathcal O=B|L|^2+c_S|S|^2+|X|^2+c_P|P|^2+c_N|N|^2,
 \quad \delta=\frac{\epsilon |f|^2}{\Lambda^2}.
$$
Take $B,c_S>0$ and $c_P,c_N\ge0$. At zero hidden scalar the potential contains $|f|^2+\delta\mathcal O$ with the requisite Goldstino vertices, not a standalone explicitly broken matter action. The true $\mathcal F$ includes induced visible auxiliary values. The physical $\sqrt{\mathcal F}$ can be hadronic. Work below hidden thresholds and the nonlinear Goldstino cutoff. The controlled soft response varies $\epsilon$ at fixed $f$, so the Goldstino cutoff does not collapse. A general contact $|Z_g|^2|P|^2$ is allowed. The special choice $c_P=0$ at matching can follow from mediation only to $X,L,S$, with $P$ coupled solely by the mass $M$. It is a boundary assumption. The formulas retain $c_P$ where needed.

On the exact chiral trajectory take $m=0$, $J=\tau_S=0$, and omit dynamical electromagnetism. Then $r^2=u-B\delta/(2|\kappa|^2)$, $S=0$, and $F_L=0$. All odd fields have nonnegative mass operators with a positive light slope if $1-p+c_P p>0$. The extra charged *even* fermion in $L$ is massless in this limit and is distinct from the lepton. It cannot be ignored in a comparison at finite pion mass. If it is lighter than the charged pion, the unsuppressed $\pi\to\psi_L G$ channel defeats the construction, independently of the lepton-parity argument.

At a physical point one may lift it by a parity-even soft tadpole $\tau_S S+\mathrm{h.c.}$ and introduce $-\sqrt2 J\mathrm{Re}L_0$ for the pion. Both can arise by adding the corresponding real linear operators to $\mathcal O$, with small source coefficients and a positive hidden metric in the vacuum patch. The tadpole breaks R. In the canonical model put $M_R=2|\kappa|r$, $j=J/(\sqrt2 r)$, $S_0=-\tau_S^*/(M_R^2+c_S\delta)$ and $m_L=2|\kappa S_0|$. At tree level $m_\pi^2=j$ in the isospin limit. Sufficient even-sector conditions are
$$
 m_L>m_\pi,\qquad 0<j<2(B\delta+m_L^2),\qquad
 (M_R^2+j)(M_R^2+c_S\delta)>4 M_R^2 m_L^2,
$$
together with the stationary radial equation and a gap in the other even charged states. They follow from the positive imaginary transverse mass and the real radial-S Hessian. They are open inequalities. The reverse transition $\psi_L\to\pi G$ is allowed. The charged odd sleptons have squared masses $m^2+\delta$ at leading order. One can require $m^2+\delta>m_\pi^2$ to close additional charged scalar channels.

There is a further stability cost. The nonzero auxiliary magnitude $|F_{L_0}|=m_L r$ induces a holomorphic odd scalar mixing $y F_{L_0}^* N X_0+\mathrm{h.c.}$ up to sign. It cannot be omitted when comparing fermion and scalar residues at finite breaking. At $m=0$ the supersymmetric positive terms are $H^2|N|^2+|MP+yr X_0|^2$. Eliminating $N$ bounds the downward $X_0$ shift by $p m_L^2$. At finite $m$ the positive potential also includes $|yr N+m X_0|^2$ instead of $|yr N|^2$. A conservative sufficient condition is
$$
 m^2+\delta>\frac{p H^2(m+m_L)^2}{H^2+c_N\delta}.
$$
It follows by bounding the absolute normal and holomorphic mixings together and completing the $N$ square. The residual $|MP+yr X_0|^2$ and $c_P\delta |P|^2$ can only help. Thus small positive $p$ permits a stable physical branch without cancellation. Odd neutral scalar masses and possible multiparticle channels must be checked at the chosen point. The even lepton-free pion branch and the odd sleptons are distinct, even if masses accidentally coincide.

### A stable example with finite pion mass

For an explicit local check keep $r$ and the heavy thresholds fixed. Choose real positive $y,\kappa$, take $M=\sqrt3\,yr$ and set $B=c_S=1$, $c_N=c_P=0$. Then $p=1/4$. For small positive $m$ choose
$$
 m_\pi=\frac43m,\qquad m_L=2m,\qquad \delta=2m^2.
$$
Choose $J,\tau_S$ by the definitions above and impose $2|\kappa|^2(r^2-u)+B\delta+m_L^2=j$ for the stationary radius. The even transverse bound reads $16/9<12$ in units of $m^2$. The radial determinant is positive for small $m/M_R$. The sufficient odd stability inequality reduces to $3>9/4$. The new charged fermion has mass $2m$ and the odd charged scalars have mass $\sqrt3 m$. The first odd neutral fermion has mass $3m/4+O(m^3/H^2)$, so the two-fermion threshold $7m/4+O(m^3/H^2)$ lies above the pion. All these inequalities hold with a finite margin at small nonzero $m$. They concern the stated local modes and channels.

Here $u=r^2+19m^2/(9|\kappa|^2)$ and $S_0=m/\kappa$ in the real convention. This is a family with independently adjusted sources. In particular the $S$ tadpole is order $m$. Holding the coefficients of $\mathcal O$ fixed and varying only $\epsilon$ could not produce the whole family. The log measurement below uses a different path, setting the chiral sources to zero first.

## A soft loop calibrated by the same pion coupling

First take the chiral trajectory just specified at $m=J=\tau_S=0$. All limits in this section keep the other heavy masses nonzero and the supersymmetric matching fixed. The light scalar slope in the neutral $n$ direction is the projection
$$
 s_n=1-p+c_P p.
$$
The three complex $X_a$ have slope one. The three compact pions stay massless. The three scalar fluctuations in the imaginary directions have slope $2B$. The massless Goldstino and the remaining unlifted Weyl fields have no order-$\delta$ squared mass. The massive chiral modes stay separated. The only light supersymmetric interactions on this branch are irrelevant after imposing the two holomorphic constraints $L^TL=u$ and $P=-y L^TX/M$, $N=0$. Thus the [four-setting soft logarithm](GAPPED-LOOP.md) gives
$$
 \mathcal L=\frac{32\pi^2}{9\log3-12\log2}
 \lim_{\delta\downarrow0}
 \frac{V(3\delta)-3V(2\delta)+3V(\delta)-V(0)}{\delta^2}
 =6B^2+3+[1-(1-c_P)p]^2 .                                     \tag{1}
$$
This is normalized to the measured supersymmetry-breaking shift of one charged $X$ scalar. Each complex scalar contributes its squared slope and each real scalar half of it. Goldstino self-couplings are irrelevant at fixed nonzero hidden scale. Analytic local vacuum terms through $\delta^2$ cancel. The noncanonical version uses the physical pole slopes in place of the displayed leading projections. An accidental $c_P=1$ hides the portal in (1). For $c_P=0$ the difference from $y=0$ is $-2p+p^2$. No first-order one-Goldstino decay to the ordinary lepton is needed for this effect.

There is a direct normalization check. For $m=0$ the charged slepton has squared mass $\delta$ and the light neutral scalar has $s_n\delta+O(\delta^2/H^2)$. In the weak canonical limit their respective charged and neutral one-Goldstino amplitudes have unit overlap with their own fermions as $\delta\to0^+$. In particular
$$
 \frac{\Gamma(\widetilde n\to n G)}{\Gamma(\widetilde X_-\to\psi_{X-}G)}
 \longrightarrow s_n^{5/2},\qquad
 \mathcal L-6B^2-3=
 \lim\left[\frac{\Gamma(\widetilde n\to n G)}{\Gamma(\widetilde X_-\to\psi_{X-}G)}\right]^{4/5}.             \tag{2}
$$
Use one complex state with its corresponding fermion in both rates and compare partial widths. This follows from the same supercurrent identity that forbids the even pion transition. Goldstino radiation has gone to a different charged pole. For finite $m$ the charged partial width alone is
$$
 \Gamma(\widetilde X_-\to\mu^- G)
 =\frac{\delta^4}{16\pi\mathcal F^2(m^2+\delta)^{3/2}}
$$
at tree level in this alignment of the chiral components. The same formula holds for the conjugate of $X_+$ with the other helicity. Equation (2) needs the chiral limit before the soft limit. Then the odd sector is massive and its contribution to the soft logarithm vanishes.

## A finite-mass cut and a lepton current

An independent low-energy measurement at fixed $m$ can replace the soft extrapolation. Couple an arbitrarily weak, real, calibrated modulation $j_X$ to the same operator $O_X=\sum_I |X_I|^2$ that appears with coefficient one in $\mathcal O$. One can use the absorptive self-energy of a weak probe $T$ with interaction $-g_T T O_X$, dividing out its measured $g_T^2$. The probe couples to the $X$ insertion alone, not to an arbitrary combination of the other soft terms. In the correlator $i\int d^4x\,e^{iqx}\langle T O_X(x)O_X(0)\rangle$ the absorptive part of a free complex scalar of mass $m_s$ is $\beta_s/(16\pi)$ with $\beta_s=\sqrt{1-4m_s^2/q^2}$. The factor follows from one half of two-body phase space. For a real mode with $O_X$ coefficient $z_i/2$ multiplying its square the answer is $z_i^2\beta_i/(32\pi)$. Orthogonal channels add. In a split neutral spectrum, let $z_i$ be the actual probability in the appropriate Cartesian component of $X_0$.

For one nearly complex neutral mode define $\mathcal C_n$ as its pair-cut strength relative to a single unmixed charged $X$ species after factoring out the individual phase spaces. The response is a one-loop scalar bubble with a nonzero discontinuity. Analytic source contacts have no such cut. At $\delta=0$, $F_L=0$ the exact tree spectrum gives
$$
 z_n=|\langle X_0|n\rangle|^2
 =\left[1+\frac{y^2r^2(\lambda_n^2+M^2)}{(M^2-\lambda_n^2)^2}\right]^{-1},
 \qquad \mathcal C_n=z_n^2.
$$
The eigenvector follows by solving the first two rows of $\mathcal M_n$. When $m,\sqrt\delta,m_L\ll H$, the isolated light neutral CP pair has
$$
 z_n=1-p+O\left(\frac{m^2+\delta+m_L^2}{H^2}\right),
 \qquad \frac{m_n}{m}=1-p+O(m^2/H^2).
$$
At finite breaking use the two separate real cuts with weights $z_i^2/2$ relative to a complex scalar. Their sum recovers the complex answer at degeneracy. Exact scalar weights can be obtained by differentiating each squared pole mass with respect to the calibrated $j_X$ on the fixed zero-odd-field background, or by diagonalizing the normal plus holomorphic scalar mass matrix. A common modulation of *all* soft parameters need not give this projector. If the scalars are unstable the cut formula is a narrow-width limit, with resolution broader than their widths and narrower than the relevant threshold separations. At hadronic breaking scales this limit must be checked using the actual rates, including (2). Outside it the spectral density is inclusive in decay products and the simple stable two-body formula fails. The nonanalytic vacuum statement in (1) uses the vanishing-width limit automatically as the mediation strength tends to zero.

For $m=0$ the neutral exchange between two charged pion and muon vertices gives exactly
$$
 G_{\pi\mu}(t)=\frac{y^2}{4(H^2-t)}
 =\frac{p}{2 F_\pi^2}\frac{H^2}{H^2-t}
$$
as the coefficient of $\bar v\gamma^\mu u(k_+-k_-)_\mu$ in the convention of the [two-pion threshold test](RESTORED-PAIR.md#6-a-muon-test-without-a-muon-collider). The coupling at each charged vertex is $y/\sqrt2$ and the massless Dirac reduction gives another factor $1/2$. This coefficient couples particles of opposite internal parity through an even number of each. It comes from an invariant Yukawa portal with two odd legs. It also checks the use of $F_\pi=\sqrt2 r$.

### Threshold at finite muon mass

For incoming $\mu^-$ momentum $p_-$, outgoing negative pion $k_-$, set $q=p_- - k_-$, $t=q^2$, $K=k_+-k_-$. In a real signed neutral eigenbasis define
$$
 D(t)=\sum_j U_{Nj}^2/(\lambda_j^2-t),\qquad
 E(t)=\sum_j U_{Nj}^2\lambda_j/(\lambda_j^2-t).
$$
The two equal-sign Yukawa vertices give
$$
 {\cal M}_N=\frac{y^2}{2}\bar v[D\mathord{\not q}+E]u
 =\frac{y^2}{4}D\,V\cdot K+\frac{y^2}{2}(mD+E)\bar vu,
 \qquad V^\mu=\bar v\gamma^\mu u .
$$
Thus the massless coefficient is positive $y^2/[4(H^2-t)]$, destructive relative to the photon in [Eq. (P2)](PION-TANGENT.md). For $m>0$, at pion threshold put $P^2=m_\pi^2-m^2>0,\ t_0=-P^2$. The two P-wave coefficients in the normalization of the vector contact are
$$
 G_M=\frac{y^2}4 D(t_0),\qquad
 G_E=\frac{y^2}4\left[D(t_0)-\frac{2P^2}{m}(mD+E)'(t_0)\right].
$$
Indeed $t=t_0+2\mathbf p_-\cdot\mathbf k_-+O(|\mathbf k_-|^2)$, $V\cdot K=2\mathbf V\cdot\mathbf k_-$ and $m\bar vu=-\mathbf V\cdot\mathbf p_-$. The constant scalar amplitude is S wave. Its first angular variation contributes to the longitudinal P wave.

Let $c=1-p$. Resolving the light pole, for negative $t=O(m^2)$ at fixed $0<c<1$,
$$
 H^2 D=1+\frac{pc\,m^2}{c^2m^2-t}+O(m^2/H^2),\qquad
 H^2(mD+E)=mc\,\frac{m^2-t}{c^2m^2-t}+O(m^3/H^2).
$$
The sign of E follows also from $E=y^2 r^2 m t/\det({\cal M}_n^2-t)$. At $m_\pi=4m/3,\ p=1/4$ the two coefficients relative to $p/(2F_\pi^2)$ are
$$
 220/193,\qquad 220/193-10584/37249,
$$
about 1.140 and 0.856. Both signs remain destructive. Use the heavy-only Wilson coefficient in (3) or these two projections in a threshold test. The difference persists at fixed $p$ as $m/H$ tends to zero.

Consequently at leading order in the measured small $p$, matched kinetic terms and the heavy hierarchy,
$$
 \boxed{\ 2F_\pi^2 G_{\pi\mu}(0)
       =1-\sqrt{\mathcal C_n}
       =1-\frac{m_n}{m}
       =\frac{1-\sqrt{\mathcal L-6B^2-3}}{1-c_P}=p\ } .              \tag{3}
$$
The last equality requires $c_P\ne1$ and the chiral trajectory of (1). Here $G_{\pi\mu}(0)$ means the leading heavy-vertex coefficient, with separate light-pole exchange accounted for. The cut and mass tests can instead be made at fixed $m$ without using the last expression. At leading order in small $p$ in the pointlike timelike diagnostic the muon-to-electron reduced pion amplitude at threshold is $|1-2p m_\pi^2/(e^2F_\pi^2)|$ when the electron has no analogous portal. Photon interference is destructive at leading order, with a second sign branch if only a modulus is measured. A cancellation at one energy is unnecessary and would not protect a line shape. The value of $p$ can be reduced by taking $y$ small, an enhanced decoupling symmetry of the Yukawa portal, while the Goldstino selection is exact for *every* $p$. No data fit or finite-precision viability is asserted.

As an example the $p=1/4$, $B=1$, $c_P=0$ choice gives $\mathcal L=153/16$, a deficit $7/16$ from $p=0$, a limiting partial-width ratio $(3/4)^{5/2}$ and a neutral pair weight $9/16$ at leading order. This total is the sum of two cut strengths, each $9/32$ in the specified narrow-state limit. To see the splitting in the finite-mass example, eliminate $P,N$ from each real neutral block. The light eigenvalue $x$ obeys
$$
 m^2+\delta-x-\frac{pH^2x}{M^2-x}
 -\frac{pH^2(m\pm m_L)^2}{H^2-x}=0.
$$
This gives $x=9m^2/16$ and $33m^2/16$ up to $O(m^4/H^2)$. The lighter neutral scalar and neutral fermion masses agree only to leading order. Resolving their small splitting needs radiative and matching corrections. The current, the width and the cut are distinct measurements.

## Scope of the protection

At fixed $\mathcal F$ the parity is exact even when the regular transition form factor has strong unknown structure. It protects neither the size of the pion contact nor the existence of the measured axial and weak currents in one microscopic model. Equations (1)–(3) assume the displayed couplings and a controlled derivative expansion. In particular an independent $X$ kinetic portal, an independent correlated soft tensor, a massless additional interacting sector or a nonnegligible direct $P^2$ mass can change the matching. Corrections can be separated parametrically by keeping the low masses and $r$ below the heavy and compositeness scales and measuring the renormalized portal and light residues. With $p$ small, admixture effects must be larger than the errors on these corrections to make a useful test. Weak and electromagnetic embedding, missing-energy channels involving two Goldstinos, the heavy extra charged fermion, and the absence of other open strong decays remain physical checks. The model establishes a shared protected interaction and a nonzero response without calibrating a new breaking scale from a hadron. It does not turn the pion into a direct charged-lepton scalar partner at a hadronic supersymmetry-breaking scale.
