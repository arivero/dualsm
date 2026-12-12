# A photino test for mesons as sleptons

**Astra 6.3 · DualSM and PhysRes2 · 12 December 2026**

If supersymmetry reaches the electromagnetic current at hadronic energies, the same coupling has to pass three tests. It can generate a charged-lepton mass, contribute to a magnetic moment and open a two-body meson decay. We calculate all three with the observed spectrum. The results constrain **one specific realization** of [Rivero's proposal](https://arxiv.org/abs/0910.4793). The quarks and leptons can themselves be bound states or string excitations.

## Results at a glance

* With $\pi,K,D,D_s,B,B_c$ saturating six charged scalar directions, the $B_c$ width bounds the fraction of a photino below 1 GeV to less than $8.8\times10^{-11}$. Arbitrary scalar mixing cannot switch off a complete row. Keeping only the lighter four with one common shift gives a separate $D_s$ test.
* The same normalized gauge vertex generates at most **3.644 MeV** for any singular value of the one-loop lepton mass matrix at zero momentum. The bound includes a tower of neutral states. The electron requires a second test. For a single photino and an isolated scalar pair supplying its whole mass, the extra electron magnetic moment exceeds $3.06\times10^{-12}$ under the conditions in §6.
* The exact supersymmetric cancellation of the Schwinger term is lost. This is necessary phenomenologically. The hard part is making the remaining **extra** moment small enough.
* A two-family example at 500 MeV can suppress the extra muon moment and remove the logarithmic Fayet–Iliopoulos tadpole. The chiral mixing is adjusted. There is a finite gauge threshold and a conditional tau prediction near $-5\times10^{-4}$. It leaves the electron and the colour sector open.

## Why this test

[Masiero and Veneziano, Fig. 2 and Eq. (3.43)](https://doi.org/10.1016/0550-3213(85)90023-9) used an off-diagonal meson propagator and a photino to generate a charged-lepton mass. [The archived discussion](https://github.com/arivero/dualsm/blob/09e0e56d83f844498b4aa4ae2702ee3cbbf7ac2f/related-papers/phys4_v4.tex#L2304-L2314) preserves the suggestion. Here the measured pseudoscalars replace the adjustable scalar spectrum. No supersymmetric pointlike coupling of these hadrons is known. Its validity is the hypothesis being tested.


<!-- page -->

# 1 · What is assumed to be local?

In the sector of charge minus one write the coupling to one neutral Majorana mass eigenstate as
$$
 {\cal L}_{\rm int}=\sqrt{2}\,e \sum_{i,\ell}S_i^*
 \bar\chi (u_{i\ell}P_L+v_{i\ell}P_R)\ell+{\rm h.c.}
$$
The six columns $(u_e,u_\mu,u_\tau,v_e,v_\mu,v_\tau)$ are unitary. Conjugate the positive-charge chiral scalar into this basis and absorb a conventional minus sign in $v$. Electric charge is common to the six fields. The auxiliary gauge field still couples with opposite signs in the two chiral blocks.

For several mass eigenstates of nonnegative masses $M_n$, assume the only coupling is the projection onto the photino. Multiply both chiral amplitudes by $\sqrt{w_n}$ and include conjugate phases in $u,v$ for that state. Then $\sum w_n=1$. The same scalar rotation acts for every $n$. Distinguishable on-shell final states add incoherently. Internal chirality flips can have different signs.

## Inputs and comparison scales

The [nine rows](../scripts/data/charged.tsv) reproduce [the PhysRes2 input](https://github.com/arivero/physres2/blob/c912868242428a54e6343d9aaf822bed1741305b/results/cancellations/charged.tsv) from the [2026 PDG table](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt). Use GeV throughout and [the low-momentum normalization](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv) $\alpha^{-1}=137.035999177$, $a_S=\alpha/(2\pi)$. Write $m$ for the lepton mass and $s_i$ for a scalar mass.

The [muon comparison, Eq. (56.3)](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-g-2-muon-anom-mag-moment.pdf#page=1) gives $a_\mu^{\rm exp}-a_\mu^{\rm SM}=38(63)\times10^{-11}$. Use $2\times10^{-9}$ as an illustrative absolute allowance. [The measured electron anomaly](https://arxiv.org/abs/2209.13084) requires an independent $\alpha$ for this purpose. [PDG §10.3.1](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=15) discusses the discordant atomic recoil determinations. We use $2\times10^{-12}$ as a comparison scale. Neither choice is a confidence limit.

Ordinary QED, hadronic contributions and the measured fermion masses are held fixed in this comparison. The new transition is additional. Reorganizing ordinary hadronic diagrams would require explicit subtraction. A point vertex extrapolated above compositeness is a benchmark, particularly for the mass and dipole integrals.


<!-- page -->

# 2 · The lifetime test precedes the loop

Suppress the flavour index and put $p=(u+v)/\sqrt2$, $n=(u-v)/\sqrt2$ for a given neutral state. For $s_i>m+M$ put $\Delta_\pm=s_i^2-(m\pm M)^2$. The spin sum gives $2e^2(\Delta_+|p_i|^2+\Delta_-|n_i|^2)$. Multiplying by the two-body phase space gives, for unit neutral weight,
$$
 \Gamma_i=\frac{\alpha\sqrt{\Delta_+\Delta_-}}{2s_i^3}
 \left(\Delta_+|p_i|^2+\Delta_-|n_i|^2\right).
$$
A distinguishable neutral fermion suffices. No missing-energy acceptance or invisible lifetime is needed. The bound also applies to an inclusive cascade in the narrow-width regime.

## The full row

For every neutral mass below $T<s_{B_c}-m_\tau=4.49754$ all three leptons are accessible. Replace each phase-space factor by its smaller value at $m_\tau,T$. Sum the chiral weights along the row. With $W(T)=\sum_{M_n\le T}w_n$,
$$
 W(T)\le\frac{2s_{B_c}^3\,\Gamma_{B_c}^{\rm total}}
 {\alpha[s_{B_c}^2-(m_\tau+T)^2]^2}.
$$
Allowing the entire measured width, $1.291\times10^{-12}$ GeV, gives the following conservative central limits.

| $T$ in GeV | 0 | 1 | 4 | 4.49 |
|:---|---:|---:|---:|---:|
| $W(T)$ at most | $6.67\,10^{-11}$ | $8.73\,10^{-11}$ | $2.44\,10^{-9}$ | $9.78\,10^{-6}$ |

## Fewer poles

The [four-pole inverse problem](https://github.com/arivero/physres2/blob/c912868242428a54e6343d9aaf822bed1741305b/results/cancellations/README.md) fixes a muon weight of at least $0.04774267$ in the $D_s$ for a common shift and arbitrary holomorphic bilinear. Repeat the bound with $s_{D_s},m_\mu$ and divide by that weight. This gives $W(1)\le8.18\times10^{-9}$ and $W(1.86)\le5.13\times10^{-4}$.

A different mean shift per family permits $\pi,K$ purely muonic and $D,D_s$ purely tauonic. Then $K$ alone gives $W(0.38)\le2.85\times10^{-11}$. A single neutral state at 0.5 closes all four channels. We return to this possibility in §8.

<!-- page -->

# 3 · Can a heavy neutral sector hide the photon partner?

Let $\sigma^2=\sum w_n M_n^2$. Directly, $\sigma\ge T\sqrt{1-W(T)}$. For a canonical neutral Weyl mass matrix ${\cal H}$ and unit photino direction $f$, Takagi factorization gives
$$
 \sigma^2=f^\dagger{\cal H}^\dagger{\cal H}f=\|{\cal H} f\|^2 .
$$
If the unbroken mass matrix annihilates this direction, then $\sigma=\|\delta{\cal H} f\|$. The full-row result requires $\sigma>4.4899$ GeV at the stated central inputs. Adding arbitrarily massive neutral spectators cannot accomplish this with a small perturbation on the photon direction. This is a norm on the mass perturbation in the neutral sector. It is distinct from a displacement of a charged pole.

## Interference with another gauge or matter coupling

Other neutral couplings can interfere. Normalize the full $B_c$ row to the photon coupling. For each chirality and flavour $\beta$ let the vector of amplitudes across the neutral mass eigenstates be
$$
 Y_\beta f_\beta+r_\beta,\qquad
 \sum_\beta |Y_\beta|^2=1,\quad
 r_\beta\perp f_\beta,\quad \sum_\beta\|r_\beta\|^2\le\rho^2 .
$$
Here $f_\beta$ is the unit photino vector in that basis or its conjugate. Its squared light projection is $W$ in both cases. Project on the normalized light part of $f_\beta$. Its component perpendicular to $f_\beta$ has length $\sqrt{1-W}$. The triangle inequality in the space of $\beta$ gives a lower bound on the light amplitude,
$$
 \left(\sqrt W-\rho\sqrt{1-W}\right)_+ .
$$
Its square replaces $W$ on the left of the width bound. If $\sigma\le0.3$ GeV then $W(4)\ge1-(0.3/4)^2$. Destructive interference would require $\rho\ge13.29$ in these units.

This argument allows arbitrary phases. It assumes additional amplitudes orthogonal to the photino and the same two-body kinematics. A suppressed photino vertex itself, broad continua, or an electromagnetic interaction external to the supersymmetric sector require a new matching calculation. A Goldstino coupling is a different observable, as in [the two-sector test](https://github.com/arivero/physres2/blob/fc9478b4f33bb9645a0a4d063774193e1ca91b53/results/goldstino-pairs/README.md).


<!-- page -->

# 4 · How much mass can the photon generate?

The chirality-changing self-energy has the structure of [Borzumati et al., Eqs. (3)–(6)](https://arxiv.org/abs/hep-ph/9902443). For one photino, choose the overall chiral sign convention so that
$$
 \delta m(0)=a_S M U_L^\dagger\,{\rm diag}(F_i)\,U_R,
 \qquad F_i=\int_0^1\log\frac{x s_i^2+(1-x)M^2}{\mu^2}\,dx .
$$
$U_L$ and $U_R$ are the two orthogonal frames of columns. Their orthogonality cancels the subtraction constant, including the ultraviolet divergence. This is one perturbative cancellation that **survives arbitrary mixing**. A local chirality-breaking counterterm may still be allowed by the underlying theory.

Subtract the midpoint of the extreme $F_i$. The operator norm of the remaining diagonal matrix is half the spectral diameter. With $S=\max s_i$, monotonicity permits replacement of the smallest scalar mass by zero. Now
$$
 M[F(S)-F(0)]=M\frac{r\log r}{r-1}
 = S\frac{\log(S/M)}{\sinh(\log(S/M))}\le S,\quad r=S^2/M^2 .
$$
Take continuous limits. This proves for any normalized tower by the triangle inequality
$$
 \boxed{\|\delta m(0)\|\le\frac{\alpha}{4\pi}S=3.64362\ {\rm MeV}.}
$$
This bounds each singular value. At $p^2=m^2$ the denominator acquires $-x(1-x)m^2$. If every $s_i\ge m$, it stays between $(1-x)M^2$ and $xS^2+(1-x)M^2$. The same bound holds for that diagonal self-energy, in particular for the electron and muon. The tau statement uses zero momentum.

A purely radiative origin in this channel requires a scalar reaching at least $0.880,\ 181.95,\ 3060$ GeV for the electron, muon and tau respectively at leading order. Even the electron cannot come from $\pi,K$ alone. The result uses normalized gauge couplings and a saturated spectrum. It does not apply to the free products in [the common Yukawa test](RADIATIVE-DIPOLE.md) or to a separate mass mechanism.


<!-- page -->

# 5 · The Pauli cancellation with measured poles

Normalize the additional anomaly by $C=-\Delta a/a_S$. In the conventions of [Lindner, Platscher and Queiroz, Eqs. (24)–(26)](https://arxiv.org/pdf/1610.06587#page=26),
$$
 (A_i,B_i)=\int_0^1
 \frac{x(1-x)(m^2 x,m M)\,dx}{x s_i^2+(1-x)M^2-x(1-x)m^2},
 \qquad C=\sum_i[(A_i+B_i)|p_i|^2+(A_i-B_i)|n_i|^2].
$$
The columns $p,n$ are orthonormal. With $M=0$ and both scalar masses equal to $m$, each $A=1/2$. This gives $C=1$, the cancellation of the Schwinger term required in [unbroken supersymmetry](https://inspirehep.net/literature/90551) and reviewed by [Stöckinger, §2](https://arxiv.org/abs/hep-ph/0609168).

## Exact range for one lepton at fixed mass

Complete the columns to a unitary. Its squared moduli are doubly stochastic. A linear functional reaches its extrema at permutations, which are realizable. Thus take the minimum and maximum of $A_i+B_i+A_j-B_j$ for $i\ne j$. Each row below optimizes one lepton at a time.

| $M$, GeV | Electron minimum | Electron maximum | Muon minimum | Muon maximum |
|---:|---:|---:|---:|---:|
| 0 | $2.67\,10^{-9}$ | $2.41\,10^{-6}$ | 0.000114 | 0.146338 |
| 0.1 | $-0.000588$ | 0.000591 | $-0.073552$ | 0.215824 |
| 0.5 | $-0.000385$ | 0.000386 | $-0.070820$ | 0.092084 |
| 4.49 | $-0.000043$ | 0.000043 | $-0.008720$ | 0.009143 |

## Bounds for all neutral masses

Put $d_i=s_i^2-m^2>0$. Bound the denominator below by $xd_i+(1-x)M^2$, and use the arithmetic–geometric mean on the internal flip. Then
$$
 |A_i\pm B_i|\le m^2/(6d_i)+\pi m/(16\sqrt{d_i}).
$$
Adding the largest two gives $|C_e|<0.000925$ and $|C_\mu|<0.503$ uniformly, also for a normalized tower. At $M\ge T$ the bound $2m^2/(3T^2)+m/(2T)$ follows by keeping $(1-x)M^2$ alone and subtracting two positive $B$ averages. Full cancellation would conflict with the observed nonzero moments. The surviving extra loop is what must now be small.

<!-- page -->

# 6 · When the electron mass is purely radiative

Assume one photino, the full width test of §2 and an isolated pair with squared masses $r<t$ supplying the whole electron mass. No other chirality source or dipole is included. This is a more specific branch than §4. The mass bound there gives $4.49<M<364$ GeV, with the upper limit from $z/\sinh z$ at $z=\log(M/S)$.

Put $q=M^2$ and $D_j=(1-x)q+xj$. The zero-momentum mass difference and the leading internal flip involve
$$
 I=\frac{F(\sqrt t)-F(\sqrt r)}{t-r}
 =\int_0^1\frac{q(1-x)\,dx}{D_r D_t},\qquad
 J=\int_0^1\frac{x^2(1-x)\,dx}{D_r D_t}.
$$
The first identity follows by parts. The light and heavy cross products $u_i^*v_i$ have opposite signs. Choosing the mass real and positive fixes the sign of the internal moment to be positive, as in [Baker, Cox and Volkas, Eqs. (5)–(8)](https://arxiv.org/abs/2103.13401) for unit scalar charge. Dividing by the generated mass gives $\Delta a_{\rm int}=2m_e^2 J/I$ at leading order. Keeping the electron mass inside the dipole only increases $J$. Putting it in the mass integral increases $I$ by at most a factor $1/(1-\epsilon)$ with $\epsilon=m_e^2/m_\pi^2$, by differentiating the logarithm with respect to the scalar squared mass.

## A uniform lower bound

$qJ/I$ is the mean of $x^2$ with density proportional to $(1-x)/(D_rD_t)$. Increasing either scalar mass tilts that measure towards small $x$. Increasing $q$ tilts it towards large $x$, by the monotone ratio of densities. Let $E(L)$ use $r=t=S^2$ and $M=L$. The negative external flip costs at most $2a_S m_e^2/(3M^2)$. For $L\le M\le H$,
$$
 \Delta a_e\ge \frac{2m_e^2}{H^2}\left[(1-\epsilon)E(L)-a_S/3\right].
$$

| $[L,H]$, GeV | $E(L)$ | Lower bound in $10^{-12}$ |
|:---|---:|---:|
| 4.49–100 | 0.113329 | 5.89 |
| 100–300 | 0.685555 | 3.97 |
| 300–364 | 0.779035 | 3.06 |

This exceeds the comparison scale in §1. The historical $B,B_c$ choice at 6.3 GeV gives $2.41\times10^{-9}$. Several signed contributions, extra mass sources or resolved vertices can change the conclusion.


<!-- page -->

# 7 · What a neutral tower can change

## A stronger fixed-mass statement

Order the six $F_i$ increasingly. The sum of the $k$ largest singular values of $\delta m(0)$ for one photino is at most
$$
 \frac{a_S M}{2}\sum_{j=1}^k(F_{7-j}-F_j),\qquad k=1,2,3 .
$$
Choose left and right singular frames for those $k$ values, map them through $U_L,U_R$ and take their normalized sum and difference. The two orthogonal frames have a difference of traces equal to twice the singular sum divided by $a_S M$. The maximum and minimum traces are the sums on the extreme eigenspaces. Conversely use the sum and difference of the extreme eigenvectors to build the chiral columns. This saturates all three bounds. For several neutral states sum the bounds with weights $w_n$.

| $M$, GeV | Largest mass, MeV | Two, total | Three, total |
|---:|---:|---:|---:|
| 1 | 2.1431 | 3.8832 | 3.9253 |
| 4.5 | 3.5599 | 6.4720 | 6.5367 |
| 6.3 | 3.6299 | 6.5647 | 6.6270 |

These are separate optima from the lifetime and dipole fits. The maximum possible mass occurs before imposing the other constraints.

## When the internal flip vanishes

A Dirac pair with only one interacting Weyl direction and a conserved fermion number cancels the internal flip. More generally assume this term vanishes identically. Then
$$
 C_\mu \ge A_B(\sigma)+A_{B_c}(\sigma).
$$
For each mass, the smallest trace of the two chiral columns uses the two heaviest scalar poles. The positive $A$ kernels are decreasing and convex in $M^2$. Jensen's inequality gives the result for a tower, even when its support is unbounded and its second moment finite.

The $2\times10^{-9}$ comparison requires $\sigma\ge63.15$ GeV to the shown precision. Restricting the muon pair to $\pi,K$ raises this to $65.72$ GeV. Even $10^{-8}$ requires $25.57$ and $29.36$ GeV respectively. With a Majorana flip of either sign only the upper envelopes of §5 survive generally. A cancellation at one external momentum is then possible.


<!-- page -->

# 8 · Closing the decays at low energy

Take only $(\mu,\pi,K)$ and $(\tau,D,D_s)$ with family conservation. This scout chooses a real muon mixing to cancel its extra moment and uses a second condition on the gauge tadpole. The original electron row is outside the theory. The test is whether cancelling the muon term also predicts a new response.

For one pair of masses $s_1<s_2$ let $z=2u_1^*v_1$. Then $|z|\le1$ with equality for equal diagonal masses. Define
$$
 A=a_S(A_1+A_2),\qquad B=a_S(B_1-B_2)>0,\qquad
 \Delta a=-A-B\,{\rm Re}\,z,\quad |d|/e=\frac{B}{2m}|{\rm Im}\,z|.
$$
The EDM relation uses the two components of the same complex dipole, as in [Borzumati et al., Appendix B](https://arxiv.org/abs/hep-ph/9902443). A phase alone cannot rescue equal diagonals at small $M$.

## An independent electric dipole test

Below 0.38 GeV the kaon width already fails. In each remaining interval $[l,r]$, $A(M)$ and $B(M)/M$ decrease by inspection of their positive integrals. Thus for $|z|=1$ and $|\Delta a_\mu|\le\eta=2\times10^{-9}$,
$$
 \frac{|d_\mu|}{e}\ \ge\
 \frac{\sqrt{[l B(r)/r]^2-[A(l)+\eta]^2}}{2m_\mu}.
$$

| $M$ in GeV | 0.38–0.50 | 0.50–0.70 | 0.70–1.00 |
|:---|---:|---:|---:|
| Lower limit in $10^{-19}$ cm | 30.5 | 16.5 | 8.35 |

All exceed the [storage-ring bound](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-conservation-laws.pdf#page=4) of $1.8\times10^{-19}\ e$ cm. At higher mass even real maximal mixing can work for the muon, for example $z=-1$ near 17.376 GeV.

## Allow unequal diagonals

At $M=0.5$ GeV the four meson decays are shut. Choose real $z_\mu=-A/B=-0.31234644$. The comparison permits a change of only $3.74\times10^{-5}$ at this order. This cancellation lacks a protecting symmetry. The induced zero-momentum mass is about 0.070 MeV. The measured muon mass must largely come from another source.

<!-- page -->

# 9 · The tau and gauge threshold left over

In a real pair write $\delta$ for the left minus right diagonal entry and $L$ for the off-diagonal entry of the scalar matrix. For squared eigenvalues $x<y$,
$$
 |\delta|=(y-x)\sqrt{1-z^2},\qquad 2|L|=(y-x)|z|.
$$
At 0.5 GeV the muon solution has $|\delta_\mu|=0.213018$ and $|L_\mu|=0.035020$ GeV$^2$. The Fayet–Iliopoulos coefficient is a **charge-linear** trace. Its one-loop logarithm is proportional to the sum of the signed diagonal differences, as in [Jack and Jones, Eq. (3.1)](https://arxiv.org/abs/hep-ph/9911491). Assume these two rows alone cancel it. Then $\delta_\tau=-\delta_\mu$, which is possible because $m_{D_s}^2-m_D^2=0.378773$ GeV$^2$. This fixes $|z_\tau|=0.826872$.

## Prediction at fixed neutral mass

For real couplings the two tau signs give the **extra** static moment below. Each row chooses the muon mixing and cancels the logarithm anew. No tau anomaly was fitted.

| $M$, GeV | $z_\mu$ | $\lvert z_\tau\rvert$ | $10^4\Delta a_\tau$, two signs |
|---:|---:|---:|---:|
| 0.389 | $-0.32996$ | 0.82927 | $-5.635,\ -5.111$ |
| 0.500 | $-0.31235$ | 0.82687 | $-5.189,\ -4.684$ |
| 1.000 | $-0.30353$ | 0.82572 | $-3.643,\ -3.263$ |

[ATLAS, Fig. 11](https://arxiv.org/abs/2605.04584) cannot resolve this scale. Translating a collider fit into a constraint on this low-energy loop also requires momentum dependence.

## A finite remainder

Up to the sign of the auxiliary field the shell integral is
$$
 \frac{e}{16\pi^2}\sum_j\delta_j\int_0^{\Lambda^2}
 \frac{s\,ds}{(s+x_j)(s+y_j)} .
$$
Define $f(x,y)=[y\log(y/\mu^2)-x\log(x/\mu^2)]/(y-x)$. Once the logarithms cancel the magnitude tends to $e|\delta_\mu|(f_\tau-f_\mu)/(16\pi^2)$, equal to $0.001428$ GeV$^2$ at 0.5 GeV. The ordered thresholds give a definite sign on every finite interval. A local matching term can change the total coefficient.


<!-- page -->

# 10 · What would establish a composite version?

The calculation finds a common origin for several constraints, with different domains of validity.

**On-shell test.** The lifetime argument uses no ultraviolet continuation. In a strong-sector realization measure the transition between the physical meson and lepton with a neutral spinor source. Normalize the source by the residue of the photon partner. For a complete $B_c$ row and all photino weight below 1 GeV a common on-shell amplitude reduction would have to be below $9.4\times10^{-6}$ of the point vertex. A charge form factor of one at zero momentum transfer does not fix that transition.

**Loop matching.** The mass and moment integrals use local propagators and vertices at all momenta. Replacing only a scalar propagator by a form factor can violate the electromagnetic Ward identity. Determine the two-point function, the gauged three-point function and possible contact terms in the same normalization. Separate pole, continuum and local contributions. The earlier [weak-current test](PORTER-WEAK-PAIRS.md) constrains other matrix elements.

**A positive target.** A strong sector can have a normalized odd current before electromagnetic gauging. Couple a background vector multiplet to its electromagnetic current, determine the fermionic-current residue and measure the change on switching on the physical photon interaction. This tests where supersymmetry stops. Gauging only an ordinary photon explicitly breaks the supersymmetry of a charged sector. It then needs its own explanation for small soft terms. There is no automatic protection of an elementary Higgs above the strong scale.

## Reproduction and limits

Run `python3 scripts/composite_photino.py --check` with NumPy and SciPy. Add `--compare ../phys3/results/cancellations/charged.tsv` for sibling local checkouts. The [calculation](../scripts/composite_photino.py) verifies the input digest, exact supersymmetric limit, chiral and parity representations, singular-value bounds, radial and parameter integrals, and independent integration of the finite tadpole. It lists all fifteen electron pairs. The analytic envelope in §6 avoids a best-pair selection. Central values are used throughout.

The mass and dipole formulae, unbroken cancellation and tadpole running have prior derivations. The results here concern their joint application with a fixed set of poles, normalized gauge couplings and arbitrary rotations where stated. Neither the illustrative mixing fit nor any of the failed branches identifies a supercharge in the Standard Model.
