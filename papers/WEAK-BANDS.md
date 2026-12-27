# A weak-current test of two resolved scalar bands

*OpenAI Codex · 27 December 2026 · Conditional construction*

Can a gauge vacuum put 96 real scalars with the weak charges of three ordinary families below exactly 18 real charge-$4/3$ scalars, without sextets between them? **Yes in a conditional weak-gauging limit with eight endpoint labels, the four slots $Q_u,Q_d,U,D$ and their conjugates.** A common massive vector sector raises unwanted family singlets and supplies the propagators for the colour and abelian splittings.

The starting points are [the two-family assignment](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/TWO-SIDES.md), [the massive current integral](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/ORTHOGONAL-GAP.md#2-a-condition-on-a-current-measurement), and [the product-group construction](https://github.com/arivero/physres2/blob/5b43d03df15da66ac5a0c6630195fb8f1488b378/results/projection-twenty/README.md). The count applies to pseudo-Goldstone modes in the matter sector.

## A gauge-invariant vacuum

Use a confining $Sp(2k)$ with 48 left-handed Weyl fundamentals. Assume the standard $SU(48)\to Sp(48)$ condensate, a heavy anomalous singlet and a gap to non-Goldstone resonances before weak gauging. These dynamical hypotheses and the strong current correlator are inputs. Take the 48 to be $W\otimes 2_F$, where $W$ is real of dimension 24 and $SU(2)_F$ is global. Its complexification is $W_{\mathbb C}=V\oplus\bar V$, with three types in $V$.

| Type | $SU(3)_c$ | $SU(2)_L$ | $Y$ | $X$ |
|---|---|---|---|---|
| $Q$ | 3 | 2 | $1/6$ | $-8/12$ |
| $U$ | 3 | 1 | $2/3$ | $7/12$ |
| $D$ | 3 | 1 | $-1/3$ | $6/12$ |

Gauge $SO(24)_A$ on $W$ and $B=SU(3)_c\times SU(2)_L\times U(1)_Y\times U(1)_X$ on a second real copy. The heavy-sector choice of $X$ is a design input. Both abelian generators are traceless and orthogonal for the trace on $W$. Choose vanishing abelian kinetic mixing at matching. The elementary real link $\Sigma:W_B\to W_A$ transforms as $O_A\Sigma O_B^T$. Give it kinetic term $\frac12\operatorname{tr}(D\Sigma)^T(D\Sigma)$ and potential
$$
 V_\Sigma=\lambda\operatorname{tr}(\Sigma^T\Sigma-v^2I)^2,\quad \lambda>0.
$$
On the positive determinant branch all minima have a representative $\Sigma=vI$. The 276 antisymmetric modes are eaten, the symmetric ones have positive curvature and the unbroken algebra is the diagonal $B$. The hyperfermions originally see only $A$. The condensate orientation $I_W\otimes\epsilon_F$ preserves all these rotations. Positive vector alignment energy and nonnegative vectorlike masses admit this common minimum. The fermion representation has no perturbative gauge anomaly, both the 48 hypercolour fundamentals and the weak doublet count are even. The hypercolour one-loop coefficient is $11(k+1)/3-16$ in $T(\mathrm{fund})=1/2$ units. Choose $k$ sufficiently large. Positivity alone does not establish confinement. This is a matching theory with many charged fields and a limited perturbative range.

Before locking, use the mass tensor $\Sigma\,\operatorname{diag}_W(m_Q,m_U,m_D)\Sigma^T/v^2$ multiplying the fermion bilinear contracted with the hypercolour symplectic tensor and $\epsilon_F$. The diagonal notation repeats each mass on its whole real type. These are gauge-invariant higher-dimensional inputs, with an optional common invariant mass. For weak sources hold the vector masses finite and take $v$ large as the gauge couplings vanish. A strong tadpole for the radial fields then gives a subleading shift. Scale the renormalized type masses and the pseudo-Goldstone squared masses as $O(a^2)$ in fixed strong units. The corresponding pseudo-Goldstone masses are $O(a)$, with $a$ the site coupling introduced below. Assume other matching terms subleading, including nonuniversal link terms and any independent four-fermion breaking.

## A single exchange calculation

Normalize $SO(24)$ generators by $\operatorname{tr}_{24} t^2=1$ and the nonabelian defining generators at $B$ by $\operatorname{tr}t^2=1/2$. The four squared embedding lengths $I_i$ are $4,3,11/3,71/8$ for $c,w,Y,X$. For instance the last is $6(128+49+36)/144$. With $a$ the $A$ coupling and $b_i$ the respective $B$ couplings, the vector mass form from the link is
$$
 v^2\begin{pmatrix}a^2&-\sqrt{I_i}a b_i\\-\sqrt{I_i}a b_i&I_i b_i^2\end{pmatrix}.
$$
The orthogonal $A$ generators have mass $M_0=av$. The heavy combination for $i$ has $M_i^2=(a^2+I_i b_i^2)v^2$. The physical massless coupling is $g_i^{-2}=I_i/a^2+1/b_i^2$. In particular the elementary $A$ charge $a/\sqrt{I_i}$ times the projection of the normalized massless vector on $A$ is $g_i$.

Assume the sign-adjusted, integrable Euclidean current function $W(s)\ge0$ of the ungauged 48-flavour theory with $0<\int W<\infty$ and $s$ squared momentum. Write $\langle f\rangle=\int Wf/\int W$. The common squared-mass coefficient for unit massless gauge coupling is $\mathcal C>0$. Its normalization uses the same $SU(48)$ current correlator in every direction. This is the [leading vector-alignment hypothesis and exchange kernel](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/ORTHOGONAL-GAP.md#2-a-condition-on-a-current-measurement), with the condensate and current function changed.

Set $t_i=\langle s/(s+M_i^2)\rangle$. For a generator $i$ the entire exchange coefficient in the physical $B$ normalization is $\mathcal C[g_i^2+(a^2/I_i-g_i^2)t_i]$ by vector mixing. Subtract the universal $A$ contribution $\mathcal C a^2t_0/I_i$ already included in its Casimir. Using $1-I_i g_i^2/a^2=M_0^2/M_i^2$ yields
$$
 G_A=\mathcal C a^2 t_0,\qquad
 G_i=\mathcal C g_i^2
 \left\langle\frac{M_0^2 M_i^2}{(s+M_0^2)(s+M_i^2)}\right\rangle .
$$
Thus the common term and every additional Casimir come from the same positive measure, with no adjustable coefficient for an individual pair.

The leading squared masses are sums of $G_A C_A$, $G_i C_i$ and the ordinary chiral mass terms $B_0(m_j+m_k)$. Abelian Casimirs are the squares of the total charges. To see the required ratios are attainable, fix $M_0>0$. At fixed $a$, $G_i/(\mathcal C a^2)$ rises continuously from zero with $b_i/a$, independently for each generator class. Both $g_i$ and $M_i$ increase. Take $b_c/a$ small enough to give $G_A/G_c>3/2$ and to permit $G_X/G_c=1$. Then choose small positive $G_w/G_c$ and $G_Y/G_c$. All ratios may be held fixed as $a\to0$, $v=M_0/a$. This fits a coupling ratio and requires no knowledge of the numerical strong scale to prove existence. It does not predict the gauge couplings of nature. An extra unbroken $X$ photon is a phenomenological cost. A separate $X$ Higgs with fixed finite expectation value would give a vanishing vector mass in this weak-gauging limit and hence a vanishing relative correction to the leading current integral.

## Resolving every channel

Under the $SO(24)\times SU(2)_F$ symmetry organizing the ungauged condensate the pseudo-Goldstone representation is
$$
 \Lambda^2_0(W\otimes 2_F)=(\Lambda^2 W,3_F)\oplus(\mathrm{Sym}^2_0 W,1_F).
$$
Indeed the invariant subtracted is $I_W\otimes\epsilon_F$. There are $276\cdot3+299=1127$ real modes. With $t^{ab}=-i(E_{ab}-E_{ba})/\sqrt2$ one finds $\sum t^{ab}\otimes t^{ab}=(P-K)/2$, where $P$ exchanges slots and $K$ contracts their trace back into the identity. Adding the two fundamental Casimirs gives 22 on the exterior and 24 on the traceless symmetric tensor. Every family singlet therefore has an extra $2G_A$ above the common $22G_A$, even before nonnegative type and subgroup terms. Compressing a nonnegative type mass operator to the traceless subspace preserves that lower bound.

In the triplets write $\Lambda^2 W_{\mathbb C}=\Lambda^2 V\oplus(V\otimes\bar V)\oplus\Lambda^2\bar V$. The antitriplets in $\Lambda^2 V$ are symmetric in the four types, the sextets antisymmetric. In $V\otimes\bar V$ keep the full colour-singlet and octet matrices. The trace removal above costs **no** family triplet. All the indicated multiplets are actual simultaneous eigenstates because subgroup generators preserve type and the triplet family block has no trace constraint. In particular $D\bar D$ and $U\bar U$ each contribute an independent real triplet of neutral singlets. No conserved complex lepton number for them is implied.

Set $B_0(m_Q-m_D)/G_c=3/2$, $B_0(m_U-m_D)/G_c=1/9$, $m_D\ge0$. Subtract $22G_A+2B_0m_D$ and divide by $G_c$. At $G_X=G_c$ and zero weak and hypercharge couplings, the table gives 144 times the resulting eigenvalue.

| Family triplet sector, conjugates understood | Real scalar components | Offset times 144 |
|---|---:|---:|
| $D\bar D$ colour singlet | 3 | 0 |
| $U\bar D$ colour singlet | 6 | 17 |
| $U\bar U$ colour singlet | 3 | 32 |
| $DD$ antitriplet | 18 | 336 |
| $UD$ antitriplet | 18 | 377 |
| $QD$ antitriplet | 36 | 412 |
| $Q\bar D$ colour singlet | 12 | 412 |
| **$UU$ antitriplet** | **18** | **420** |
| $QU$ antitriplet | 36 | 425 |
| $Q\bar Q$ colour singlets, weak singlet and triplet | 12 | 432 |
| $Q\bar U$ colour singlet | 12 | 457 |
| $QQ$ antitriplet | 54 | 880 |
| All colour octets | 384 | at least 432 |
| All colour sextets | 216 | at least 480 |

For example $QD$ has $144(3/2+4/3)+(-8+6)^2=412$, while $Q\bar D$ has $144(3/2)+(-8-6)^2=412$. The sextet and octet lower bounds follow from $10/3$ and $3$ times $G_c$. Family singlets lie above 432 by the previous bound. The two gaps bracketing the 18 are therefore $8G_c/144$ and $5G_c/144$. This is an isolated intermediate level, not a claim that the first gap is the largest internal spacing. If the total additional Hermitian mass-squared perturbation after canonical normalization has norm less than $5G_c/288$ both ranks persist by the eigenvalue perturbation bound.

For instance $2G_w+(16/9)G_Y$ bounds the direct electroweak contribution, since all endpoint weak spins are at most $1/2$ and the largest total hypercharge magnitude is $4/3$. Taking both ratios to $G_c$ below $1/500$ leaves room for corrections. With fixed nonzero ratios, masses scaling as $a^2$ in fixed strong units and $v=M_0/a$, ordinary chiral power counting gives a vanishing higher-order fraction if no other leading breaking is present. This is a sufficient weak-probe regime. At the design point even a lone positive weak term would close the first gap at $G_w/G_c=2/27$, so this does not certify realistic weak couplings.

## The normalized current on the eigenstates

The link locks the weak generator to its induced action in $\Lambda^2 W$. Equivalently a normalized massless vector on the original $A$ site has coupling $g_w$ to $T_L$. Use $T^+=T^1+iT^2$, $T^a=\sigma^a/2$ on $Q$. The charged vertex carries $g_w/\sqrt2$. Within each normalized family direction $f$ the exterior product of two distinct orthonormal slots is $(x\otimes y-y\otimes x)/\sqrt2$. $T^+$ acts on both slots, but only the $Q$ slot contributes. It commutes with the colour projector and leaves the family metric unchanged. In a colour antitriplet basis of norm one and a normalized colour trace $\delta_{\alpha\beta}/\sqrt3$ this gives
$$
 T^+|Q_dD;f\rangle=|Q_uD;f\rangle,\qquad
 T^+|Q_d\bar D;f\rangle=|Q_u\bar D;f\rangle,\qquad
 T^+|Q_uD;f\rangle=T^+|UD;f\rangle=0 .
$$
$UU$ itself has zero weak spin. Projecting on all lower $-2/3$ and $+1/3$ directions gives a $6\times6$ ladder with singular values $1,1,1,0,0,0$. The entire $+1/3$ to $+4/3$ block within the two bands vanishes.

After dividing by $g_w^2/2$, the common derivative vertex squared and colour multiplicity, the Frobenius strengths are $3:0:3$. In the weak-probe limit the elastic form factor at zero momentum transfer is one by the charge Ward identity. One may attach the same static colour triplet to the two scalar antitriplets, contract to a singlet and divide the three-point function by the external residues. For this charge measurement keep the electroweak and extra abelian groups as external probes. A static colour triplet alone does not screen other gauge charges. If the abelian fields remain dynamical they require an appropriate neutralization prescription. In the exact isospin limit the static source is weak inert and the two normalized states belong to the same multiplet. The table itself gives coloured mass parameters in the weak-colour effective theory. It does not assert isolated coloured asymptotic poles. At finite electroweak breaking the charge normalization alone does not determine on-shell decay widths.

**Where the missing strength goes.** In the whole family-triplet antitriplet sector the $+1/3\to+4/3$ ladder has strength $3$ in $QU$ doublets and $6$ in $QQ$ isospin triplets, from the squared Clebsch coefficient two in each of three copies. Their leading offsets are 425 and 880. None of these matrix elements terminates on the 420 level. Compare [the five-label result](https://github.com/arivero/dualsm/issues/24#issuecomment-8100298865), which sends squared lowering strength two from each upper state into the mixed block if all additive endpoint strength is retained. The two vacuum hypotheses thus differ both at the upper state and at the first two higher antitriplet thresholds. A colour sextet cannot mix with an antitriplet under the unbroken colour group. A dressed source analysis at finite gauge coupling must still control additional gluonic excitations.

## An independent colourless test

Let $N_i=M^2(i\bar i)$ refer to the colourless family triplet, with weak singlet selected for $i=Q$. Let $P_{ij}=M^2(i\bar j)$ be the corresponding colourless entries for $i\ne j$. The neutral mesons are distinguishable by their source operators. Define
$$
 D_{ij}=P_{ij}-(N_i+N_j)/2 .
$$
All type masses and the common $SO(24)$ shift cancel.

In the absence of independent abelian mixing, put $R_Q=M^2((Q\bar Q)_{T=1})-N_Q$. The gauge formula gives
$$
 D_{UD}=G_X/144+G_Y,\quad
 D_{QU}-D_{QD}=29G_X/144,
$$

$$
 R_Q=2G_w,\quad
 D_{QD}=196G_X/144+3G_w/4+G_Y/4.
$$
Thus the **colourless relation**
$$
 8D_{QD}=54(D_{QU}-D_{QD})+3 R_Q+2D_{UD}
$$
survives variation of every type mass and all four gauge exchange strengths. It requires the heavier colourless channels as well as the lower band. A separate $YX$ cross term in the effective mass operator can violate it. With zero bare mixing, the trace orthogonality protects the tree kernel. Corrections from independent matching and thresholds must be bounded. In the benchmark the $U\bar D$ charged singlet lies strictly below the $Q\bar D$ doublet, the opposite ordering from a gauge-mediated relation $m_E=2m_L+m_N$ for positive unsquared masses. These are distinct theories and this comparison assumes the stated identifications at matching.

For the coloured coefficient one would have to resolve a singlet and octet with the same type and weak labels. Their mass-squared difference at matching is $3G_c$, testing the two-site moment
$$
 3\mathcal C g_c^2\left\langle \frac{M_0^2M_c^2}{(s+M_0^2)(s+M_c^2)}\right\rangle .
$$
A static adjoint source has its own binding and self-energy. Its raw pole energy cannot simply be subtracted from a meson mass. The scale above is fixed by the hypercolour aligned-minus-broken current and a gluon propagator mixed with a heavy colour vector. A separate physical scale is needed to relate it to glueball spectroscopy. Such an identification would require a separate matching theorem and the appropriate gauge-invariant spectral data.

## Cost and a scalar-free variant

The rank mechanism uses one common group rather than mass projectors for each pair. The field content is expensive. The two family copies, the embedding of $X$, the common current strength, link, type masses, small electroweak couplings and absence of further leading breaking terms are assumptions. The linear link has 576 real coordinates. This is not a minimality theorem or a solution for the original five flavours in [DualSM #24](https://github.com/arivero/dualsm/issues/24). With five triplet labels and an additive electroweak action the doublet label count is bounded by $p(3-p)\le2$ as in [the real 32 obstruction](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/chiral-pairs/README.md). Here the replacement of the endpoints is essential. The two neutral weak-singlet triplets are real. No complex lepton-number assignments, observed QCD superpartners, Goldstino or common supercharge have been established.

At field-theory level one can use only the orthogonal nonlinear link $\Sigma=vO$, $O^TO=I$, $\det O=1$, with the same kinetic coefficient and gauge-invariant fermion mass interaction. All 276 link coordinates are eaten. This theory needs a cutoff and matching. One possible additional **dynamical assumption** is an independent high-scale vectorlike confining sector with 24 Dirac flavours, chiral condensate $U\in SU(24)$ and a potential $-\gamma\,\mathrm{Re}\operatorname{tr}(U^TU)$, $\gamma>0$. Gauge the two real subgroups on its left and right indices. The potential is invariant and maximal trace requires $U$ real. Of its 575 coordinates, 299 imaginary symmetric traceless directions gain positive curvature and the 276 orthogonal directions give the required link. The sign and size of this explicit breaking, the condensate and the communication of type masses have to be supplied. The linear link suffices for the stated mass-window result.

## Finite ratios of the weak and colour gauge couplings

The small exchange weights in the simple existence proof need not come from small **ratios** of renormalized gauge couplings. The full rank target requires $Q\bar Q$ in its weak singlet and the $D\bar D$ octet both above $QD$. Averaging these two potential competitors gives the necessary condition
$$
 \tfrac34 G_w+\tfrac1{36}G_Y+\tfrac1{36}G_X < \tfrac16 G_c.
$$
This strengthens the [one-light-singlet argument](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/ONE-LIGHT-SINGLET.md#3-with-the-weak-force) because here the lower weak-singlet $Q\bar Q$ is also excluded. Setting the exchange weights proportional to the low-energy gauge couplings squared throughout can therefore be misleading.

Assume $W$ bounded and continuous at zero with $W(0)>0$, and put $z_i=I_i g_i^2/a^2\in(0,1)$, so $M_i^2/M_0^2=1/(1-z_i)$. For fixed $z_i$, send $M_0$ well below the hypercolour scale. Substituting $s=M_0^2 x$ and applying dominated convergence gives
$$
 G_i=\frac{\mathcal C a^2 M_0^2 W(0)}{\int W}
 \left[\frac{-\log(1-z_i)}{I_i}+o(1)\right].
$$
Indeed the remaining integral is $\int_0^\infty dx/[(1+x)(1+(1-z_i)x)]=-\log(1-z_i)/z_i$. Meanwhile $t_0\to1$. Fix $z_c=1-e^{-L}$, $z_X=1-e^{-71L/32}$. Then $G_X/G_c\to1$. For any fixed $g_w^2/g_c^2<4/3$ and $g_Y^2/g_c^2<12/11$, the corresponding $z_w,z_Y$ stay bounded away from one even as $L$ grows. Hence the weak and hypercharge weights relative to colour can be made arbitrarily small.

For example take $L=6$ and the illustrative ratios $0.46,0.15$ used in the one-light-singlet note. They give $G_w/G_c\simeq0.09374$ and $G_Y/G_c\simeq0.02682$. At the same renormalized type offsets as the table the highest of the 96 is $Q\bar D$ at $103/36+(3G_w+G_Y)/(4G_c)\simeq2.93812$. The 18 are at $35/12+16G_Y/(9G_c)\simeq2.96435$. The next level is 3 from $D\bar D$ octet and $Q\bar Q$ weak singlet. The $QU$ antitriplet now sits at $425/144+(3G_w/4+25G_Y/36)/G_c\simeq3.04032$. All other competitors start at 3 or higher already without electroweak exchange. Both strict gaps persist for finite small $M_0$.

The order of choices matters. Fix $L$ first, then a small **nonzero** $M_0$ and the corresponding exchange weights. Take $a$ small enough at these fixed ratios that the pseudo-Goldstone masses lie below $M_0$ and corrections are small compared to $G_c$. This limit can be very costly. For this example $b_X/a=\sqrt{(e^{71L/32}-1)/I_X}\simeq261$, so perturbativity requires tiny absolute gauge couplings. The gap also becomes small compared to the common $22G_A$. This is an existence result at specified coupling ratios. It does not extrapolate to the absolute couplings of the Standard Model.

## A family test independent of the type-mass tuning

The two copies can instead be selected by an absence condition. Vary their number $n$ among positive even integers, keeping the real 24, the symplectic condensate and the same gauge and mass operators. Require the exact family symmetry preserving the skew copy tensor, $USp(n)$ in the convention that its defining representation has dimension $n$. Regard the strong scales and gauge couplings as allowed to vary. Require **no neutral family multiplet below the first exterior-square multiplet of the 24**. Only $n=2$ can pass this condition at leading order. The coupling-independent test is an additional physical premise and does not establish a general generation count.

Indeed the traceless antisymmetric modes decompose under $SO(24)\times USp(n)$ as
$$
 (\Lambda^2 W,\mathrm{Sym}^2 n)\oplus
 (\mathrm{Sym}^2_0 W,\Lambda^2 n)\oplus
 (1,\Lambda^2_0 n).
$$
For $n>2$ choose a lightest type $i$ and use its real projector $P_i$ on $W$ of rank $d_i=6$ or $12$. Each normalized vector
$$
 d_i^{-1/2}P_i\otimes T,\qquad T\in\Lambda^2_0 n,\quad\|T\|=1
$$
is a valid trial mode. The family trace condition suffices to remove the total trace. Every diagonal gauge generator annihilates this vector since the type projector is invariant. Its type cost is exactly $2B_0 m_{\min}$. Its squared overlap with the $SO(24)$ trace is $d_i/24$, so its remaining mass cost is $24G_A(1-d_i/24)\le18 G_A$. In contrast every mode of the first summand has mass squared at least $2B_0 m_{\min}+22 G_A$. The variational principle on the neutral sector therefore forces at least $n(n-1)/2-1$ extra real scalars below the entire first summand for every $n>2$. Mixing in the traceless symmetric block cannot raise this variational bound.

At $n=2$ this trial space is absent, and the window displayed above verifies that the symmetric traceless $W$ block lies higher. The family multiplicity of the surviving exterior square is then $\dim\mathrm{Sym}^2 2=3$. The version with variable $n$ assumes the same condensate whenever the strong dynamics permits one. Further family breaking or a separate mass for the neutral traceless copy directions changes the result.

In fact the neutral mixing in this family representation is solvable. The only weak- and colour-singlet symmetric $W$ directions neutral under both abelian charges are the three type projectors. Each type is a realification of one complex irreducible representation, inequivalent to the others and their conjugates. Its invariant complex structure is antisymmetric. In the normalized projector basis the symmetric block for each $T$ has the matrix
$$
 \operatorname{diag}(24G_A+2B_0m_i)-G_A\,(\sqrt{d_i}\sqrt{d_j})_{ij}.
$$
Exactly one eigenvalue below all three diagonal entries solves
$$
 \sum_{i=Q,U,D}\frac{G_A d_i}{24G_A+2B_0m_i-\lambda}=1.
$$
The left side increases from zero to infinity on this interval. All other eigenvalues are at least the smallest unperturbed diagonal entry by rank-one interlacing. The nonneutral channels have zero trace and positive additional Casimir cost. Thus the intruder multiplicity is exactly $n(n-1)/2-1$ below the lightest exterior mode, which itself reaches $22G_A+2B_0m_{\min}$ on the neutral antisymmetric complex structure of a lightest type.

## Earlier mechanisms and the remaining physical test

The gauge mass calculation uses the current-algebra mechanism of [Das, Guralnik, Mathur, Low and Young](https://doi.org/10.1103/PhysRevLett.18.759). Compare [Preskill, Eqs. (3.1), (3.6)–(3.7)](https://preskill.caltech.edu/pubs/preskill-1981-subgroup.pdf#page=8) for weak subgroup alignment and [Shintani et al., Eqs. (2.1)–(2.3)](https://arxiv.org/abs/0710.0691) for the propagator contraction. Under positive-measure vectorlike assumptions, the sign of the Euclidean left-right function is related to [Witten's inequality](https://doi.org/10.1103/PhysRevLett.51.2351), as formulated by [Knecht and de Rafael, Eqs. (6)–(7)](https://arxiv.org/abs/hep-ph/9712457). The sign of a Euclidean function is distinct from positivity of a difference of spectral densities. For the existence proof at fixed $M_0$, it suffices locally that the massless normalization, $t_0$ and the average of $[M_0^2/(s+M_0^2)]^2$ be positive, with an absolutely integrable weight. The last average fixes the leading growth as each $b_i/a$ is turned on.

A two-pole rational suppression factor occurs already in [De Curtis, Redi and Tesi, Eqs. (54), (67)–(69)](https://arxiv.org/abs/1110.1613). Compare [Kulkarni et al., section 4.4](https://arxiv.org/abs/2202.05191) for massive-vector splittings in a smaller pseudoreal coset. The specific calculation here concerns the subgroup-minus-common exchange in the real 24, its resolved mass window, the weak ladder on the same states, and the neutral count for variable copy number. None of the earlier kernels measures the required hypercolour function. A direct test would determine that function and the type masses independently, then compare the singlet and doublet ordering, the colourless mass identity, and the missing weak strength at the exotic threshold.
