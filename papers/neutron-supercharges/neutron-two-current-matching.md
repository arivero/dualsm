# Two calibrated currents in the pion and lepton channel

[Two supercharges and the neutron pole](README.md)

This is a scout in the six-flavour theory with an added, freely normalized lepton probe. It computes the linear response at zero probe coupling. The lepton is an input. Its coupling cannot be used to adjust the neutron mass in this limit.

## 1. Two descendants of each source

Take the canonical rigid parent of [PhysRes2, §§2–3](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/two-weight-chain/README.md#L22-L81). Under $Q_B$ the six hypermultiplets have chiral components $(q_i,\psi_i),(\widetilde q_i,\widetilde\psi_i)$. Labels $1,2,3$ stand for $d',u,d$, with electric charges $(-1/3,2/3,-1/3)$ on the untilded fields and opposite on the tilded fields. Electromagnetism is a global probe. Both charges commute with vector baryon number $B_v=N/3$, where $N=1$ on the untilded fields and $-1$ on the tilded fields.

Choose the $SU(2)_R$ rotation taking $(q,\widetilde q^\dagger)$ to $(-\widetilde q^\dagger,q)$. Then

$$
\begin{aligned}
 [Q_B,q]&=\sqrt2\,\psi,&[Q_B,\widetilde q]&=\sqrt2\,\widetilde\psi,\\
 [Q_L,q^\dagger]&=\sqrt2\,\widetilde\psi,&
 [Q_L,\widetilde q^\dagger]&=-\sqrt2\,\psi .
\end{aligned}
$$

Each row annihilates the other two scalar coordinates. Conjugation of the commutator reverses the order. Define

$$
 H=\epsilon q_u q_d\widetilde q_d^\dagger,\qquad
 S=q_u^\dagger q_d,\qquad X=\widetilde q_u q_d .
$$

| Source | $[Q_L,\cdot]/\sqrt2$ | $[\bar Q_B,\cdot]/\sqrt2$ | $B_v$ |
|---|---|---|---|
| $H$ | $-\epsilon q_u q_d\psi_d$ | $-\epsilon q_u q_d\bar{\widetilde\psi}_d$ | 1 |
| $S$ | $\widetilde\psi_u q_d\equiv T_L$ | $-\bar\psi_u q_d\equiv -T_R$ | 0 |
| $X$ | 0 | 0 | 0 |

The other variation is $[Q_B,X]/\sqrt2=T_L+\widetilde q_u\psi_d$. At $q_0=v_H I_3,\widetilde q_0=0$ only $T_L$ has linear overlap. It is the lepton source of PhysRes2 without dividing by $v_H$. That division is unavailable at the QCD end. In the $(B,L)$ grading of PhysRes2 the weights of $H$ and its two descendants are $(-1,-1),(-1,0),(0,-1)$. For $S$ they are $(0,0),(0,1),(1,0)$. These weights involve $R$ generators broken by the deformations. The action preserves $B_v$ throughout. The original baryonic Higgs vacuum breaks it spontaneously and the QCD vacuum preserves it. A common pole in a fixed vacuum would not prove continuity between these vacua.

The neutral component follows by replacing $u$ by $d'$ in $S,X$ and the probe coupling below. It has flavour $\bar d'd$. For $d'=s$ this is a neutral kaon channel. Electric neutrality alone does not give the neutral pion.

## 2. A probe compatible with the restoration limit

Include a free colourless hypermultiplet $(E,\ell),(E^c,\ell^c)$ of electric charges $-1,+1$ and $B_v=0$ in the parent. Initially it is massless and both charges act on it by the same rules as in §1. Its stress tensor is included in $P_\mu$. On physical operators at zero deformation,

$$
 \{Q_{I\alpha},\bar Q_{J\dot\beta}\}
 =2\delta_{IJ}\sigma^\mu_{\alpha\dot\beta}P_\mu,\qquad I,J=B,L .
$$

Write $W_0=\sqrt2g\,\mathrm{tr}(\widetilde q\Phi q)$. In the chiral coordinates of $Q_B$ use

$$
 \Delta W=\frac{M(1+\theta_B^2 s)}{2}\mathrm{tr}\Phi^2
 +\sum_{i=1}^{6}m_i\widetilde q_i q_i + m_\ell E^c E
 + \eta E\widetilde q_d q_u .
$$

Here $M$ multiplies the trace in the displayed superpotential. For $\Phi=\Phi^A T^A$ with $\operatorname{tr}T^A T^B=\delta^{AB}/2$ and canonical $\Phi^A$, the coefficient of $\Phi^A\Phi^A/2$ is $M/2$. Use this canonical mass in physical threshold matching, as in [the cofactor calculation, §2](neutron-cofactor-matching.md#2-adjoint-fermion-exchange). The probe interaction violates ordinary lepton number for lepton-neutral quarks. To extend this vertex to the full global doublet one can add a neutral pair and use $\eta\sum_{i=1,2}E^i\widetilde q_d q_i$. The probes are vectorlike. A chiral electroweak embedding is open.

Removing $\Phi$ gives $-g^2[\mathrm{tr}\widehat M^2-(\mathrm{tr}\widehat M)^2/3]/[M(1+\theta_B^2s)]$ with $\widehat M_{ij}=\widetilde q_i q_j$. This step preserves $Q_B$ at $s=0$ and explicitly breaks $Q_L$. Holomorphic matching of the chiral operators does not fix the matrix elements of $S,H$.

Take the branch $|M|\gg|s|\gg T\gg m_t$ with all six flavours active at the superpartner threshold. Assume the colour-preserving vacuum and perturbative matching there. The [ISS expansion](https://arxiv.org/abs/hep-th/0602239) around the magnetic vacuum applies to a different hierarchy. Write

$$
 \Delta{\cal H}_s\supset\sum_a m_{s,a}^2|\phi_a|^2+
 \left(\sum_i b_i\,\widetilde q_i q_i+\frac12 M_3\lambda^a\lambda^a+
 \mathrm{h.c.}\right).
$$

Use the leading adjoint threshold inputs $a=g_s^2/(16\pi^2)$, $C_F=4/3$, $M_3=-3as$, $b_i=-4C_F a s\,m_i$ and $M_{\tilde q}^2/|M_3|^2=8/9$. The sign of $b_i$ is for the Hamiltonian. This calculation takes these inputs from the common matching calculation. It needs $|b_i|\ll M_{\tilde q}^2$.

The probe has a supersymmetric Dirac mass $m_\ell$ and two scalars at that same mass at $\eta=0$. There is no independent soft scale for it. Everywhere below a term linear in $\eta$ or $\eta^*$ denotes a derivative at zero coupling. By the probe number symmetry of the free point its effects on the vacuum energy and neutron mass start at $|\eta|^2$. The reference algebra is restored by removing all of $\Delta W$, including the probe interaction, in the ultraviolet. The inverse-mass expansion cannot be used to take that limit.

## 3. Currents and divergences

Let $J_B[W]$ be the canonical Noether current of the full chiral and vector system, obtained by making the supersymmetry parameter local and taking the coefficient of its derivative including the surface term. Use no additional improvement. With $R$ the rotation in §1 acting also on the gaugino doublet, define the ultraviolet insertions

$$
 J_B=J_B[W_0+\Delta W|_{s=0}],\qquad J_L=R J_B[W_0] R^{-1}.
$$

This prescription includes the gauge and auxiliary parts. In particular the hypermultiplet kinetic pieces are, up to overall current phases,

$$
\begin{aligned}
 J_L^\mu\big|_{\rm kin}
 &=\sqrt2\,\sigma^\nu\bar\sigma^\mu
 \sum_i(\widetilde\psi_i D_\nu q_i-\psi_i D_\nu\widetilde q_i),\\
 \bar J_B^\mu\big|_{\rm kin}
 &=\sqrt2\,\bar\sigma^\nu\sigma^\mu
 \sum_i(\bar\psi_i D_\nu q_i+\bar{\widetilde\psi}_i D_\nu\widetilde q_i).
\end{aligned}
$$

The sum includes $q_i=E,\widetilde q_i=E^c$. The rotated massless current is a specified insertion even at nonzero masses. Write $\mathsf H_0$ for the parent Hamiltonian, $\mathsf H_W$ for its supersymmetric deformation and $\mathsf H=\mathsf H_W+\Delta\mathsf H_s$ for the total. At separated points,

$$
 \partial_\mu J_B^\mu(x)= i[\Delta\mathsf H_s,J_B^0(x)],\qquad
 \partial_\mu J_L^\mu(x)= i[\mathsf H-\mathsf H_0,J_L^0(x)] .
$$

Subtract the Heisenberg equations of the corresponding conserved systems. The ultraviolet deformations contain no canonical momenta. For time-ordered products add a contact $\delta^4(x-x_j)[Q_I,O_j\}$ at each insertion, with one minus sign per preceding odd insertion. For $J_L$ the commutator includes the full change in the scalar potential after eliminating the auxiliaries. Integrating out fields requires matching the divergences and the contacts too. We do not assume the undeformed algebra closes on the deformed Hamiltonian.

## 4. Two spinor sources for one lepton pole

Couple independent external sources to the canonical products in §1 without extra local terms linear in the lepton. The definition matters because interpolators can be redefined. We isolate the term linear in $\eta b_d^*$ at fixed matched light masses. Isolating this Wilson coefficient does not make $b_d$ a free parameter. For related ingredients see the [two-vertex neutrino mass loop, p. 6](https://arxiv.org/pdf/hep-ph/9807327#page=6) and [chirality-changing quark self energies](https://arxiv.org/abs/1103.4272). Here one vertex is an external source.

Let $I_n(a_1,\ldots,a_n)=\int d^4k/(2\pi)^4\prod_j(k^2+a_j)^{-1}$ in Euclidean signature. Allow left and right squared masses $M_L^2,M_R^2$ of order $T^2$. The holomorphic propagator from $q_d$ to $\widetilde q_d$ is $-b_d^*/[(k^2+M_L^2)(k^2+M_R^2)]$ to first order. Use $-\eta\widetilde q_d(\ell\psi_u)$ at the other end. The $\widetilde\psi_u$ to $\psi_u$ contraction supplies $m_u^*$. The $\bar\psi_u$ to $\psi_u$ contraction supplies momentum. Choose the routing in which both scalar propagators depend on $k$. Four-dimensional angular averaging gives

$$
 \left.\partial_{p_\nu}\frac{(k+p)_\mu}{(k+p)^2+|m_u|^2}\right|_{p=0}
 \longrightarrow
 \delta_{\mu\nu}
 \left[\frac1{k^2+|m_u|^2}-\frac{k^2}{2(k^2+|m_u|^2)^2}\right].
$$

For $N_c=3$ and

$$
 I=I_3(0,M_L^2,M_R^2)
 =\frac{\log(M_R^2/M_L^2)}{16\pi^2(M_R^2-M_L^2)}
$$

the resulting Dirac pole amplitudes are

$$
\begin{aligned}
 T_L&\ \longrightarrow\ c_L\ell,& |c_L|&=N_c|\eta b_d\,m_u| I,\\
 T_R&\ \longrightarrow\ c_R\bar\ell^c,& |c_R|&=\tfrac12 N_c|\eta b_d\,m_\ell| I .
\end{aligned}
$$

The second row uses the lepton Dirac equation **at the pole**. For $M_L=M_R=M_{\tilde q}$ one has $I=1/(16\pi^2M_{\tilde q}^2)$. The amplitude ratio of these terms is $|m_\ell|/(2|m_u|)$ with the up mass renormalized at matching. The diagonal weights involve the square. The mixed chiral block has numerator $m_\ell c_Lc_R^*$ with the corresponding orientation. The second projection vanishes at this order for a massless lepton.

Corrections include colour loops, terms of order $m_{u,\ell}^2/T^2$ times possible logarithms, and soft contributions of order $\eta b_d^*\langle\bar u u\rangle/T^4$ to $T_L$. The latter need not be negligible if $m_u\to0$ at fixed $T$. The $b_d$ insertion shifts $m_d$ by an amount of order $2C_Fg_s^2 |M_3 b_d|I_3(|M_3|^2,M_L^2,M_R^2)$. Include this threshold in fixing the light inputs. Additional couplings induced in the probe sector at matching need their Wilson coefficients before the displayed contribution can be taken as a precision prediction for the total residues.

## 5. The pion pole with both squark mixings

Use densities $P_L=\widetilde\psi_u\psi_d=\bar u_R d_L$ and $P_R=\bar\psi_u\bar{\widetilde\psi}_d=\bar u_L d_R$. Normalize the charged axial current by $\langle0|\bar u\gamma^\mu\gamma_5d|\pi^-(k)\rangle=i f_\pi^{\rm ch} k^\mu$. In parity-preserving QCD without photons, the axial Ward identity gives

$$
 |\langle0|P_R|\pi^-\rangle|
 =|\langle0|P_L|\pi^-\rangle|
 \equiv P_\pi=\frac{f_\pi^{\rm ch}m_\pi^2}{2(m_u+m_d)} .
$$

The two residues have opposite signs. Masses and densities are renormalized in the same scheme. Work at zero probe coupling for this step.

At leading order take common squark masses and real quark masses. Write $z=|M_3|^2$, $x=M_{\tilde q}^2$, $I_3=I_3(z,x,x)$ and $I_4=I_4(z,x,x,x)$. Majorana gluino exchange joins the two scalars of $X$ to two left-handed quarks. For $S$ a $b_d^*$ insertion on the $d$ leg gives two conjugate quarks and a $b_u$ insertion on the $u$ leg gives two left-handed ones. The two vertices of magnitude $\sqrt2g_s$ give $2g_s^2$ and the colour singlet gives the factor $C_F$. At zero external momenta in the hard subgraph, with $Z_{\pi,O}=\langle0|O|\pi^-\rangle$,

$$
\begin{aligned}
 |Z_{\pi,X}| &= 2g_s^2 C_F |M_3| I_3 P_\pi,\\
 |Z_{\pi,S}^{(b)}| &= 2g_s^2 C_F |M_3 b_d^*-M_3^*b_u| I_4 P_\pi .
\end{aligned}
$$

A second term enters at the same order in $m_i/T$. Take an incoming $d$ of momentum $p$ and outgoing $u$ of momentum $p'$. The chirality-preserving gluino contraction gives

$$
 \int\frac{d^4k}{(2\pi)^4}
 \frac{k_\nu}{(k^2+z)((k-p)^2+x)((k-p')^2+x)}
 =\frac{(p+p')_\nu}{2}(I_3-x I_4)+O(p_{\rm ext}^3/T^4).
$$

This follows by angular averaging of $k_\nu k_\rho$. Complete the derivative covariantly. Between physical states the Dirac equation reduces $\bar u i\overleftrightarrow{\slashed D}\,\mathcal P_L d$ to $m_u P_L+m_d P_R$, with $\mathcal P_L=(1-\gamma_5)/2$. Separate equation-of-motion contacts before extracting poles. Thus

$$
 |Z_{\pi,S}^{(\partial)}|=2g_s^2 C_F\, |m_d-m_u|\,
 \frac{I_3-x I_4}{2}P_\pi .
$$

The reverse triangle inequality suffices for a phase-independent test. In the aligned case $b_i=B m_i$ with $B/M_3$ real,

$$
 \left|\frac{Z_{\pi,S}}{Z_{\pi,X}}\right|_{\rm gluino}
 \ \ge\ \frac{|m_d-m_u|}{|M_3|}\frac{z I_4}{I_3}
 \left|\,\frac{|B|}{|M_3|}-\frac{I_3-xI_4}{2z I_4}\,\right| .
$$

Let $r=x/z$ and $f(r)=(r-1-\log r)/(r-1)^2$. Radial integration gives $16\pi^2z I_3=f(r)$ and $16\pi^2 z^2 I_4=-f'(r)/2$. At $r=8/9$ the two dimensionless factors $zI_4/I_3$ and $(I_3-xI_4)/(2zI_4)$ are $0.367612$ and $0.915685$. The chosen threshold gives $|B/M_3|=16/9$, so cancellation fails at this order whenever $m_u\ne m_d$.

Numerically the lower bound is $0.3169\,|m_d-m_u|/|M_3|$. This is a result for the indicated leading hard diagrams, not a bound on the full QCD overlap. For checks, at $r=1$ the two dimensionless factors tend to $1/3$ and $1$. In the isospin limit the leading pseudoscalar overlap of $S$ vanishes for aligned soft terms. There is no such zero for $X$. Higher-dimensional operators with a gluon field, the finite-adjoint threshold, running between thresholds, and higher-loop matching require control before using this small isospin difference quantitatively. Common QCD renormalization of the two chiral densities cancels from the displayed ratio when all coefficients are matched at a common scale.

## 6. A separate measurement of both currents

The same probe interaction includes $-\eta E P_L+\mathrm{h.c.}$. At first order in the probe coupling, the $E$ equation gives

$$
 (\Box+m_\ell^2) E=-\eta^* P_R+\ldots,\qquad
 Z_{\pi,E}=-\frac{\eta^*\langle0|P_R|\pi^-\rangle}{m_\ell^2-m_\pi^2}.
$$

Here $\eta$ is the matched coefficient of the scalar probe coupling at the same scale as the density. A scalar of mass $m_\ell$ is present in the free probe by construction. Require $m_\ell^2\ne m_\pi^2$ and take $|\eta|P_\pi\ll |m_\ell^2-m_\pi^2|$ before removing the coupling. At coincidence degenerate mixing must be resolved. There is a second pole of the probe propagator at $k^2=m_\ell^2$. The displayed expression is the residue of the pion pole only.

Each current in §3 contains one term with this **same** field $E$ and an external lepton. Let $p$ be the outgoing lepton momentum, $k$ the incoming pion momentum and $t=k-p$. Use generic $t^2$ with a transverse gamma-traceless vector-spinor source. It removes purely longitudinal terms and terms proportional to $\sigma^\mu$ or $\bar\sigma^\mu$. For $w_c=\langle\ell^-|\ell^c|0\rangle$ and $\bar w=\langle\ell^-|\bar\ell|0\rangle$ define

$$
\begin{aligned}
 \langle\ell^-|J_L^\mu|\pi^-\rangle
 &\doteq -i\,D_L\, k^\mu w_c,\\
 \langle\ell^-|\bar J_B^\mu|\pi^-\rangle
 &\doteq -i\,D_B\, k^\mu \bar w .
\end{aligned}
$$

The symbol $\doteq$ denotes equality after projection. Choose kinematics with nonzero reference projections. Using $\sigma^\nu\bar\sigma^\mu=2g^{\mu\nu}-\sigma^\mu\bar\sigma^\nu$ and the conjugate identity gives

$$
 \boxed{\quad
 \left|\partial_{\eta^*}D_L\right|_0=
 \left|\partial_{\eta^*}D_B\right|_0=
 \frac{2\sqrt2\,P_\pi}{|m_\ell^2-m_\pi^2|}\quad}
$$

at leading order. For a real calibrated probe the same magnitudes follow by varying its real coupling. The chiralities differ. These are reduced amplitudes. Calibrating one predicts the other. The coefficient uses the charged-current convention for $f_\pi^{\rm ch}$, including the normalization of the charged generator.

The result follows from a light exchange. At tree level the other matter kinetic terms require a heavy propagator. For example $q_u=-\eta^*(\bar\ell\bar{\widetilde\psi}_d)/M_L^2+\ldots$ and $\widetilde q_d=-\eta^*(\bar\ell\bar\psi_u)/M_R^2+\ldots$. They give operators suppressed by $1/T^2$, including derivatives on quarks. For the leading comparison take fixed nondegenerate light momenta and masses, then $T\gg\Lambda_{\rm QCD}$. The free hypermultiplet contribution has canonical normalization at $\eta=0$. Current operators localized at the heavy threshold must also be matched. In particular a nonderivative bilinear of two quarks and a lepton has dimension $9/2$ and needs an inverse heavy mass in a local operator of dimension $7/2$. Such terms are suppressed at fixed light masses. We do not extrapolate the tree result through arbitrary current improvements or through strong matching.

Near the external poles a three-point function with sources $S,T_{L,R}$ contains the product of $Z_{\pi,S}$, the corresponding $c_{L,R}$ and the current matrix element, with the usual external spin numerator. Divide by the separately determined two-point residues at small nonzero $\eta$ before taking the limit. The unamputated double-pole contribution with these two composite sources starts at quadratic order in the probe. With an elementary lepton source it starts at linear order. Neither the two-point overlap nor the finite-recoil vertex by itself measures a conserved integrated charge.

## 7. A divergence check

For transparency set $m_\ell=0$ in the current vertex and use an elementary external lepton. The $T_R$ projection of §4 vanishes at this point. The divergence of the kinetic term of §6 is proportional to $(\Box E)w$ with the corresponding chirality. The derivative of the external spinor drops out by its free equation. At the pion pole the scalar equation gives

$$
 -m_\ell^2 Z_{\pi,E}-\eta^*\langle0|P_R|\pi^-\rangle
 =-m_\pi^2 Z_{\pi,E}.
$$

For $Q_L$ the density comes directly from varying the conjugate interaction with $[Q_L,E^\dagger]=\sqrt2\ell^c$. For $\bar Q_B$ the probe interaction is supersymmetric. The products $M_L^2 q_u\bar\psi_u$ and $M_R^2\widetilde q_d\bar{\widetilde\psi}_d$ in the variation of the soft masses survive the heavy limit. Insert the heavy scalar equations in §6 and use the dotted Schouten identity for three odd spinors,

$$
 \bar\psi_u(\bar\ell\bar{\widetilde\psi}_d)
 +\bar{\widetilde\psi}_d(\bar\ell\bar\psi_u)
 =-\bar\ell(\bar\psi_u\bar{\widetilde\psi}_d).
$$

This gives the density term in the effective divergence up to the overall phase of the current. Dropping the heavy soft insertions would erroneously remove it. This check is linear in $\eta$ and zeroth order in $b_i/T^2$, at tree level in the low-energy matching. For nonzero $m_\ell$ the spinor derivative gives a further structure of order $m_\ell k$ and the auxiliary parts must be retained for a full divergence. The projection in §6 removes the gamma traces before comparing the two coefficients.

The pion and lepton residues coexist in one vacuum with the two baryonic descendants of §1. In that vacuum both currents are neutral under exact $B_v$. Neither can create the neutron from the vacuum or transform the neutron into this pion or lepton. The two chiral neutron sources can share a pole with each other, and the two chiral lepton sources can share a different pole. The additional probe lets the two normalized currents reach the same pion–lepton transition. It vanishes when the probe is disconnected. This mechanism assumes a free charged scalar in the external probe theory. Raising its mass independently would introduce another soft scale and replace the scalar propagator denominator in §6. No physical Goldstino assignment, chiral weak embedding or baryon mass relation follows.
