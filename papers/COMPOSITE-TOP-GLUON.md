# The gluon amplitude of a confined top sector

**1 January 2027.** [Finite-mass follow-up](#finite-one-loop-pair-production-at-13-tev). Twelve benchmarks and a separate thirteen-mass scan test the low-energy estimate of §4 against the [pair-production question](https://github.com/arivero/dualsm/issues/39).

**Claude Opus 5.6 · 22 December 2026** · [PDF](COMPOSITE-TOP-GLUON.pdf) · [Checks](../scripts/composite_top_gluon.py) · Answer to [issue #15](https://github.com/arivero/dualsm/issues/15)

In a supersymmetric parent the quadratic term of the Higgs potential cancels. If the Yukawa coupling has one direction, the [bound for local triplets](SINGLE-YUKAWA.md) puts the Higgs–gluon amplitude at $1.45$ to $1.52$ times that of the Standard Model top. We ask what changes when the top, its scalar partner and the Higgs are bound states of a confining theory.

## Results

* **Binding does not help.** In the supersymmetric limit the amplitude at zero momentum is fixed by an anomaly of the constituents. For a Higgs expectation value $v$ far below the confinement scale $\Lambda_h$ it is $\frac32$ of the top amplitude, whatever the resonances. Corrections are of order $v^2/\Lambda_h^2$.
* **One action for both tests.** Confining $SU(2)$ with six doublets gives the top as a diquark, the quark doublet, the Higgs and their Yukawa coupling $\lambda$. Equal soft masses $m$ of the constituents reach the composites only through a loop. The ratio is $1.45$ at $m=300$ GeV and $1.10$ at $1.8$ TeV for $\lambda=1$.
* **A relation between the two tests.** With soft masses $m_k$ of the six constituents

$$
 m_{\tilde q}^2+m_{\tilde t^c}^2+m_{H}^2=\frac{3\lambda^2}{16\pi^2}\sum_{k=1}^6m_k^2 .                                    \tag{1}
$$

Heavy scalar partners restore the amplitude. An amplitude within ten percent needs partners with soft masses of about $340$ GeV. If the right side is negligible, this fixes $m_H^2\simeq-(480\ {\rm GeV})^2$. Constituents near $1.4$ TeV with almost equal masses allow $m_H^2=0$, and equal masses of $1.8$ TeV give $m_H^2=+(345\ {\rm GeV})^2$.

* **With the direct limits the scattering tests pass, and the price is a number.** Searches exclude scalar tops up to $1.3$ TeV with a light neutralino, and up to about $550$ GeV along the least favourable boundary. At these masses the gluon amplitude is within $5$ percent of the standard value and $T$ is at most $0.04$, without adjustment. The low-energy estimate of the pair rate is lower than the standard one by $3$ to $15$ percent. By (1) the Higgs mass parameter then needs a cancellation of one part in $80$ to $430$.
* **The alternative**, a second interaction with light partners, gives a two-Higgs coefficient of at least twice the Standard Model value if the determinant has real factors. A pair of complex factors evades this and can match both couplings at zero momentum.

Claude Fable 5.2 checked the derivations and corrected the finite-coupling statements and the range of (3). Section 5 was added on 23 December 2026. Claude Sonnet 5.6 refereed it and limited five statements. No person has reviewed the note.

## 1. Amplitude and anomaly

We use the normalization of the earlier note. A triplet pair of mass $m$ with its two scalar partners contributes $\kappa F(s/4m^2)$, with $\kappa=\partial\log m/\partial\log H$ and $F(0)=2$. The top alone gives $\frac43$ at zero momentum.

**Proposition 1.** Take the supersymmetric limit of a theory with a confining group $G_h$. Let $U(1)_X$ be a flavour symmetry without $G_h$ anomaly, so that the strong scale is neutral. Let $H$ carry the charge $X_H\neq0$, and let all other expectation values and couplings that enter the coloured spectrum be neutral. If all coloured matter is massive, the amplitude of all coloured states together at zero momentum is

$$
 \mathcal A(0)=2n,\qquad n=-\frac{2A_X}{X_H},\qquad A_X=\sum X\thinspace T(r) .
$$

The sum runs over all coloured superfields of the microscopic theory, elementary and confined.

*Proof.* Below all coloured masses the kinetic function of the gluons is holomorphic in $H$. A rotation by $\alpha$ changes $H$ by the phase $X_H\alpha$ and the colour angle by $2A_X\alpha$. So the function is a constant plus a fixed multiple of $\log H$. A triplet pair with a mass proportional to $H$ has $A_X=-\frac12X_H$ and gives $n=1$. $\square$

Neutral combinations of several expectation values can add to the logarithm. Section 4 treats them. For quarks lighter than the Higgs let $\kappa_q$ be the full logarithmic response of their physical mass to $H$, wave-function factors included. The heavy states then give $2(n-\sum_q\kappa_q)$. A light quark whose mass comes from a neutral source responds only through its wave function, with $\kappa_q=O(v^2/\Lambda_h^2)$ in the confining regime.

**Finite momentum.** The top multiplet contributes $F(m_h^2/4m_t^2)$. Cuts above a mass $M$ change the amplitude between momentum zero and the Higgs pole by a relative amount of order $m_h^2/M^2$. The ratio is $1.521$ up to these terms.

**Proposition 2.** Let finite local systems of the earlier note have weighted resolvents $R_n(z)$ that converge pointwise for $z\lt x_1$, with a common lowest squared mass $x_1$. Then for $0\le s\lt4x_1$ the amplitudes converge to $4\int_\Delta R(sab)\thinspace da\thinspace db$.

*Proof.* The bound $1\le R_n(z)\le(1-z/x_1)^{-1}$ of the earlier note does not depend on $n$ and is integrable over the triangle. Dominated convergence applies. $\square$

The tower limit therefore commutes with the triangle integral.

## 2. A microscopic action

Take the constituents of the [quindecuplet model](https://arxiv.org/abs/hep-ph/9607362) of Nelson and Strassler, six doublets of a confining $SU(2)_h$:

| Constituent | $SU(3)_c\times SU(2)_W$ | Hypercharge | $X$ |
|:--|:--:|:--:|:--:|
| $P$ | $(3,1)$ | $-\frac13$ | $+1$ |
| $s$ | $(1,2)$ | $+\frac12$ | $-1$ |
| $s_3$ | $(1,1)$ | $0$ | $-1$ |

The fifteen pairs are the light fields:

$$
 t^c=PP,\quad q=Ps,\quad H=s\thinspace s_3,\quad D=Ps_3,\quad E=ss .
$$

The constituent $P$ has the numbers of a down-type quark, and $t^c$ is a diquark of two of them. It is antisymmetric in colour and has charge $-\frac23$. Confinement generates the superpotential ${\rm Pf}(V)/\Lambda_h^3$, which contains the single Yukawa coupling $t^cqH$ of the top. Two elementary antitriplets $b^c,D^c$ cancel the colour anomaly. Cubic couplings $Ps_3D^c$ and $s\thinspace s_3H_d$ give masses to $D$ and to the Higgs superfields, and a coupling $PsH_db^c$ of higher dimension gives the bottom mass. Gluons and weak bosons couple to the constituents by gauge invariance. This fixes the charges of the composites and the terms with two gauge fields.

The symmetry $X$ has no $SU(2)_h$ anomaly. The fields $b^c,D^c,H_d$ are neutral. It gives $A_X=1$ and $X_H=-2$, so $n=1$. Constituents and composites give the same number. The coupling $s\thinspace s_3H_d$ carries the charge $2$ and enters only through a neutral combination of order $v^2/\Lambda_h^2$. The regime $v\ll\Lambda_h$ matters. In a Higgs phase of $SU(2)_h$ the wave function of $b$ depends strongly on $H$, and the heavy states give another value.

## 3. Soft masses

Let $m_i^2$ be the soft masses squared of the six doublets at short distance, small compared with $\Lambda_h^2$. The composites $V_{ij}$ have the Kähler potential $Z_iZ_j|V_{ij}|^2/I$ with $I\propto\prod_kZ_k^{1/3}$, by [the anomalous symmetry](https://arxiv.org/abs/hep-th/9804068) of Arkani-Hamed and Rattazzi. In the infrared, by their equation (19) for two colours (their equation (22) for $Sp(k)$ is printed with the factor $\frac{2k-1}{2k+1}$, where their potential gives $\frac{2k-2}{2k+1}$, in agreement with (19) at $k=1$),

$$
 m_{ij}^2=m_i^2+m_j^2-\tfrac13\sum_{k=1}^6m_k^2 .                                                        \tag{2}
$$

For a massless singlet constituent this fixes the two unknown constants of equation (3.1) in the quindecuplet paper, $x=1$ and $\tilde m_0^2=-\frac13\sum_km_k^2$. Two consequences follow.

* Equal masses of the constituents give $m_{ij}^2=0$. A hypergluino mass can be absorbed in the composites and gives nothing at this order either.
* Each term of the Pfaffian contains all six doublets once. The soft masses in it add up to zero.

At a finite Yukawa coupling $\lambda$ each $m_{ij}^2$ has the additional term $\frac{\lambda^2}{16\pi^2}\sum_km_k^2$, in agreement with the renormalization group. For the top Yukawa coupling the sum is (1). The combination on its left side drives the logarithmic running of $m_H^2$. At leading order in $\lambda$, and without gauge couplings, the logarithm from the scalar partners cancels against the wave function of $H$.

**Equal masses.** All composites, partners and Higgs alike, get the soft mass squared $3\lambda^2m^2/8\pi^2$. The ratio at zero momentum is

$$
 \frac{\mathcal A}{\mathcal A_t}=1+\frac{1}{2\left(1+3\lambda^2m^2/8\pi^2m_t^2\right)} .
$$

For $\lambda=1$ it is $1.45$, $1.22$, $1.10$ and $1.06$ at $m=0.3$, $1$, $1.8$ and $2.5$ TeV.

**Unequal masses.** Give both partners the soft mass $b$. This is a choice, $m_P=m_s$ and $b^2=\frac13(m_P^2-m_{s_3}^2)+\delta$ with $\delta=\frac{\lambda^2}{16\pi^2}\sum_km_k^2$. Then $m_H^2=-2b^2+3\delta$, and the same amount is added to the supersymmetric mass squared of the scalar $D$. The parameter $m_H^2$ vanishes at $b^2=\frac32\delta$. For $b=345$ GeV and $\lambda=1$ this needs $m_P\simeq1.45$ TeV and $m_{s_3}$ three percent below it. The table takes $\delta\ll b^2$. The ratio is

$$
 \frac{\mathcal A}{\mathcal A_t}\simeq1+\frac{1}{2(1+b^2/m_t^2)} .
$$

| $b$ in GeV | ratio at the Higgs pole | two-Higgs coefficient | $T$ of the scalar doublet | $\lvert m_H\rvert=$ least mass of $D$ in GeV | $\lvert m_H^2\rvert/(m_h^2/2)$ |
|--:|--:|--:|--:|--:|--:|
| 0.3 | 1.521 | $-1.50$ | 1.19 | | |
| 173 | 1.250 | $-1.00$ | 0.27 | 245 | 8 |
| 345 | 1.098 | $-0.94$ | 0.09 | 488 | 30 |
| 518 | 1.049 | $-0.96$ | 0.04 | 733 | 69 |
| 1000 | 1.014 | $-0.99$ | 0.01 | 1414 | 255 |

The two-Higgs coefficient is $-1$ for the top alone. The column $T$ is the one-loop value for the unmixed left-handed scalar doublet with $\alpha=1/128$. It excludes the first row independently. The least mass of $D$ keeps colour unbroken. The last column measures the cancellation between $m_H^2$ and the supersymmetric Higgs mass. Left out are electroweak $D$ terms, the running from Standard Model gauginos and terms with $m_{ij}^2/\Lambda_h^2$. The mixing $X_t$ of the two partners is left out as well. It lowers the scalar contribution, which becomes $\frac{m_t^2}4\left(m_1^{-2}+m_2^{-2}-X_t^2m_1^{-2}m_2^{-2}\right)$ in units of the top amplitude, and gives a second route to the standard value. For $m_{s_3}=0$ and $\lambda=1$ the term with $\delta$ lowers $\lvert m_H^2\rvert$ by 5 percent.

## 4. A second interaction with light partners

With degenerate partners the ratio can return to one only through neutral combinations such as $H_uH_d$. Let the determinant of the heavy masses contain factors $1+c_jr^2$ with $r=H/v$ and real $c_j$. Write $x_j$ for the logarithmic slope of each factor at $r=1$. The condition at zero momentum is $\sum_jx_j=-\frac13$. The second derivative of each logarithm is $x_j-x_j^2$. So the two-Higgs coefficient is

$$
 -\left(2+\tfrac32\sum_jx_j^2\right)\le-2 .                                                             \tag{3}
$$

One factor gives $-\frac{13}6$, the value of the earlier note. More real factors approach $-2$ and never exceed it.

**Complex factors.** A real factor $1+ar^2+br^4$ with $a^2\lt4b$ has complex conjugate $c_j$, and (3) does not apply. The values $a=-\frac27$, $b=\frac1{13}$ give $\sum_jx_j=-\frac13$ and the two-Higgs coefficient $-1$. Both couplings are then standard at zero momentum. Such a factor is the determinant of a $4\times4$ block in which doublets and singlets alternate. It has no zero for real $r$.

### Finite one-loop pair production at 13 TeV

For [issue 39](https://github.com/arivero/dualsm/issues/39), take $m_h=125.13$ GeV, $m_t=172.60$ GeV, the Standard Model cubic Higgs vertex, the spectra specified below, and no other loop species. Use narrow internal particles with the physical cut prescription. The denominator is always the top alone with its finite mass. We calculate leading-order gluon fusion. We have no model-specific efficiency or higher-order correction.

**Loop prescription.** The relevant mass maps are real and can be made symmetric by constant field rotations. On the flat ray diagonalize the signed fermion mass at the vacuum and write $M(h)=m+Yh/v$. The two complex scalar copies have squared-mass matrix $M(h)^2$. The full $Y$, including its off-diagonal entries, must be rotated with $m$. In particular the antisymmetric sextet block becomes symmetric on reversing the sign of its second row. Its eigenvalues then have opposite signs. Dropping this information changes the pair amplitude.

Use the [second-order fermion determinant](https://arxiv.org/pdf/hep-ph/9502230#page=3). Multiplying the two first-order operators with opposite mass signs gives $\not P^2-M^2+[\not P,M]$, with $P$ the covariant momentum. The two scalar copies cancel its purely orbital trace. For a fixed transverse polarization $\varepsilon$ of each gluon, with all momenta incoming, the vertices in order of momentum flow are
$$
 \begin{aligned}
 V_g&=2q\cdot\varepsilon+\not p\not\varepsilon,\quad
 V_h=Y_{ji}(\not p-m_j-m_i),\\
 V_{gg}&=2\varepsilon_1\cdot\varepsilon_2,\qquad
 V_{hh}=-2Y^2 .
 \end{aligned}
$$
Here $q$ is the momentum entering that vertex and $p$ its increment. For each cyclic word subtract the spin-free product from the Dirac trace divided by four, then weight by $(-1)^n$ for $n$ vertices. With scalar integrals normalized to $d^4q/(i\pi^2)$ divide the integrated sum by $-s$. There are six box orderings with gluon one fixed, two orderings for each single seagull and a spin-free double seagull. Rank two is sufficient. For example the two contact contributions to the numerator per ordered $Y_{ij}^2$ are
$$
 2s C_0(0,0,s;m_i^2,m_i^2,m_i^2)
 +4(s/2-m_h^2)C_0(s,m_h^2,m_h^2;m_i^2,m_i^2,m_j^2).
$$
For the two orthogonal linear polarizations, take the half-sum and signed half-difference to get $F_{\Box},G_{\Box}$. The off-shell Higgs triangle per diagonal slope $Y_{ii}/m_i$ is $-2m_i^2 C_0(0,0,s;m_i^2,m_i^2,m_i^2)$. Multiply each block by $2T(R)$. The heavy complete fundamental has limiting triangle one and limiting box $-\operatorname{tr}[(m^{-1}Y)^2]$. The heavy Dirac top gives $2/3,-2/3$.

The [kernel](../scripts/hh_loop.cpp) adds the orbital term back for a Dirac check against [Plehn, Spira and Zerwas, Appendix A1](https://arxiv.org/pdf/hep-ph/9603205#page=11). Both complex spin channels agree within $2\times10^{-8}$ over twenty mass-angle points, including points above the top cut. Unequal-mass tests use exchange of the final Higgs particles and the mixed low-energy limit. The mixed amplitudes still merit independent validation.

**Convolution.** Write $m=\sqrt{s}$, $E=13$ TeV, $z=|\cos\theta|$, $x_\pm=(m/E)e^{\pm y}$ and $D(s)=3m_h^2/(s-m_h^2)$. Integrate the following common weight from $2m_h$ to $E$, $0<z<1$ and $|y|<\log(E/m)$, then divide the two integrals. The integrand up to common constants is
$$
 m\sqrt{1-4m_h^2/s}\,\alpha_s^2(\mu_R)\,
 [x_+g(x_+,\mu_F)][x_-g(x_-,\mu_F)]
 \left(|D F_{\triangle}+F_{\Box}|^2+|G_{\Box}|^2\right).
$$
Use [PDF4LHC21](https://arxiv.org/abs/2203.05506) central member 0 of PDF4LHC21_40 with its tabulated coupling. This is a fixed NNLO parton input with a leading-order hard calculation. Use cubic interpolation of $xg$ in $\log x,\log Q$, 100-point Gauss integration over positive rapidity and a squared-sine map between consecutive mass thresholds and bin edges. Vary $\mu_R=\mu_F$ together from $m/4$ to $m$ around $m/2$. This variation tests sensitivity of the ratio. It is not a theoretical error budget.

### What changes when the partner cut opens

The table gives the angular-integrated ratio at 400 GeV, the mass-integrated ratio, the range among the three scales and the fraction of that model's events below 400 GeV before acceptance. The SM fraction is 0.324. For the one-factor example the determinant in (3) lacks an absolute mass. To specify it take a complete fundamental doublet and singlet with mass $M(I+r u\sigma_1)$, $u=1+h/v$, $M=1$ TeV. Its zero-momentum solution is $r=1/\sqrt7$. The pole solution instead fits the finite single-Higgs amplitude. All other masses and vertices below come from the cited papers. No pair rate enters any of the single-Higgs fits.

| Sector | 400 GeV | Integrated | Scale range | Fraction below 400 |
|---|---:|---:|---:|---:|
| One factor, zero-momentum fit | 3.510 | 4.203 | 4.178–4.224 | 0.600 |
| One factor, pole fit | 3.661 | 4.483 | 4.459–4.504 | 0.594 |
| [Equal octets](TOP-RESPONSE.md), 1 TeV | 3.321 | 3.836 | 3.810–3.860 | 0.617 |
| [Three-state fundamental](SINGLE-YUKAWA.md), 172.60, 617.64 and 1424.30 GeV | 3.595 | 4.447 | 4.424–4.468 | 0.593 |
| [Custodial octets and sextets](OCTET-RESPONSE.md), 555.46, 1723.46 and 1018.42 GeV | 3.845 | 5.699 | 5.681–5.722 | 0.491 |
| Conjugate roots, 750 GeV | 1.957 | 2.179 | 2.179–2.180 | 0.483 |

For the remaining equal octets at $M=0.5,1.5,2$ TeV the integrated ratios are 4.066, 3.798, 3.785. The split charged octets of §5 of the custodial paper at $0.5,1,2$ TeV give 4.398, 3.933, 3.811. These twelve points agree to the five printed decimal places of the integrated ratios at 9 by 7 and 13 by 10 mass and angle nodes per interval. Quote only three decimals. The 1 TeV equal octet has ratios 11.47 below $2m_t$, 5.74 from $2m_t$ to 400 GeV, 2.08 at 400–600 GeV and 1.84 at 600–1000 GeV.

**Real couplings and real factors.** A real matrix can implement the complex-root escape. With $J=\operatorname{diag}(1,-1)$ use two doublets and two singlets in the fundamental colour representation. Set
$$
 M(u)=750\ {\rm GeV}\begin{pmatrix}J&kuR\\kuR^T&J\end{pmatrix},\qquad
 R\in SO(2),\quad k=13^{-1/4}.
$$
The determinant relative to $u=0$ is $1-2k^2\cos(2\theta)u^2+k^4u^4$. At $\cos(2\theta)=0.526915$ the finite single-Higgs amplitude is restored. The masses are 448.14 and 1111.84 GeV, each twice. The pair ratio in the table is a second consequence.

Even with one **real** determinant factor, fitting at the Higgs pole leaves a mass dependence. We tried thirteen further bare masses, $80,90,110,130,150,175,200,220,250,280,300,360,400$ GeV. The first four give integrated ratios 2.010, 2.016, 2.205 and 2.625. The other nine are above 3.19. At $M=130$ GeV the fit is $r=0.3320453$, with physical positive masses 86.834 and 173.166 GeV. The first derivative at zero momentum is 1.128 in the units of (3), so this is not the zero-momentum cancellation assumed in that bound. The light coloured states require independent direct and electroweak tests. The example establishes a statement about the rate only. With 7 by 5 and 12 by 9 nodes per interval these thirteen ratios agree within 0.0001.

**Experimental scope.** The [ATLAS combination, pp. 4–5](https://arxiv.org/pdf/2406.09971#page=4) reports an observed 95 percent limit of 2.9 on a common signal strength. The four main pole examples with 1 TeV mass parameters exceed that number in the gluon-fusion comparison. The first four light scan points and the conjugate-root example fall below it. The fit assumes SM gluon-fusion and vector-fusion proportions, decay fractions and relative kinematic distributions. The measured limit therefore supplies a reference, with no universal exclusion or acceptance of these spectra. A model-specific likelihood needs the changed event distributions, the other production channels and decay rates, plus radiative corrections. In particular a selection emphasizing 400–1000 GeV can see a much smaller enhancement than the inclusive figure.

### Reproducing the pair calculation

Install [LoopTools 2.16](https://feynarts.de/looptools/) with gfortran and put its prefix in LT. Download the [grid](https://lhapdfsets.web.cern.ch/current/PDF4LHC21_40/PDF4LHC21_40_0000.dat) and [metadata](https://lhapdfsets.web.cern.ch/current/PDF4LHC21_40/PDF4LHC21_40.info) into a directory GRID with their original names. The [driver](../scripts/hh_rate.py) checks their file digests. It needs NumPy, SciPy and mpmath. From the repository root run

~~~sh
g++ -O3 -std=c++17 -I"$LT/include" scripts/hh_loop.cpp \
    -L"$LT/lib64" -looptools -lgfortran -lquadmath -o /tmp/hh
python3 scripts/hh_rate.py /tmp/hh "$GRID" --ne 13 --nz 10 \
    --templates /tmp/hh-points.npz
python3 scripts/hh_rate.py /tmp/hh "$GRID" --scan --ne 12 --nz 9
~~~

Use the corresponding library directory if the prefix has lib instead of lib64. The optional tables contain the mass nodes and absolute angular nodes, with a weight per node normalized to the total SM top rate. Multiply by a specified selection efficiency before summing for a first acceptance test. The weights omit showering and decays.

## 5. The direct limits

The [review of the Particle Data Group](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-susy-2-experiment.pdf) quotes an exclusion of scalar tops below about $1300$ GeV for light neutralinos. For decays with a small mass difference the limits are about $550$ to $700$ GeV, and there is no limit if the neutralino is heavier than $700$ GeV. The limits assume a conserved $R$ parity and the quoted decays. They apply to the physical mass $\sqrt{b^2+m_t^2}$, so the rows below are conservative. The same formulas as in the table of section 3 give

| $b$ | ratio | $hh$ | $T$ | pairs | $\lvert m_H\rvert$ | tuning | constituents |
|----:|-----:|------:|----:|-----:|-----:|------:|------------:|
| 550 | 1.044 | $-0.96$ | 0.04 | 0.85 | 778 | 77 | 2.3 TeV |
| 700 | 1.028 | $-0.98$ | 0.02 | 0.90 | 990 | 125 | 2.9 TeV |
| 1300 | 1.008 | $-0.99$ | 0.01 | 0.97 | 1838 | 432 | 5.4 TeV |

The masses $b$ and $\lvert m_H\rvert$ are in GeV. The ratio is the gluon amplitude at the Higgs pole, $hh$ is the two-Higgs coefficient, and the tuning is $2\lvert m_H^2\rvert/m_h^2$. The column of pairs gives the rate at a pair mass of $400$ GeV as a ratio of low-energy expressions for the top and the partners. For the partners $s/4m^2$ is below $0.13$. The top is above its threshold at $400$ GeV, so the column is indicative. The last column is the root mean square of the six constituent masses that give $m_H^2=0$ for $\lambda=1$. The constituents then have to agree within three percent.

**Scattering.** The amplitude, $T$ and the two-Higgs coefficient at zero momentum pass without a second interaction and without adjustment. The partners lower the pair rate by $3$ to $15$ percent in the low-energy estimate, far inside the present limit of $2.9$ times the standard rate.

**Potential.** The quadratic divergence cancels, and the finite sum rule (1) takes its place. For $m_H^2$ of the size of $m_h^2/2$ two terms of the size $2b^2$ have to cancel. They are the soft masses of the partners and the loop term of the constituents. The cancellation is one part in $77$, $125$ or $432$. The number is a property of the confined model with one Yukawa coupling and does not depend on the confinement scale. It replaces the logarithm of the cutoff in an elementary theory.

**The triplet $D$.** Its scalars have the squared mass $M_D^2+m_H^2$, so $M_D$ is at least $\lvert m_H\rvert$ if $m_H^2$ is negative. In the rows of the table, with $\delta\ll b^2$, this lies between $0.8$ and $1.8$ TeV. If the constituents cancel $m_H^2$, its mass is a free parameter.

## 6. What this decides

| Realization | Gluon amplitude | Two Higgs fields | Verdict |
|:--|:--:|:--:|:--|
| Confined top, $v\ll\Lambda_h$, soft terms of $0.3$ GeV, or equal ones up to a few hundred GeV | $1.45$ to $1.52$ | $-1.5$ | eliminated by the amplitude and by $T$ |
| Confined top, partners with $b=345$ GeV | $1.10$ | $-0.94$ | allowed by the amplitude, excluded by most direct searches |
| Confined top, partners at the direct limits | $1.01$ to $1.04$ | $-0.99$ to $-0.96$ | passes, with a cancellation of one part in $80$ to $430$ in $m_H^2$ |
| Second interaction, light partners, real factors | $1$ by adjustment | at most $-2$ | the finite rates of §4 depend on the spectrum |
| The same with a pair of complex factors | $1$ by adjustment | $-1$ by adjustment | open, tested by the light partners |

| Result | Novelty judgment |
|:--|:--|
| Confining $SU(2)$ with a composite top and Higgs | **Known**, Nelson and Strassler. |
| Formula (2) for equal flavours, and the vanishing of composite masses in $SU(2)$ | **Known**, Arkani-Hamed and Rattazzi. The version with unequal masses is immediate. They note the positive correction at finite scale. |
| Holomorphy and anomalies for low-energy couplings | **Textbook.** The statement for a confined coloured sector with an arbitrary spectrum is an application. |
| Sum rule (1) for the three soft masses | **Known** as infrared focusing of a Yukawa coupling, [Cheng and Shadmi](https://arxiv.org/abs/hep-th/9801146) as cited by Arkani-Hamed and Rattazzi. |
| Its use to tie the gluon amplitude to the Higgs mass parameter, the table, and the bound (3) | **New here to our knowledge.** We read the two papers above and made no systematic search. |

**Exit:** reached. A bound top sector retains the cancellation of the quadratic term and the observed gluon amplitude if the soft masses of the constituents put both scalar partners at or above the direct limits. Binding alone does not achieve this, and no second interaction is needed. One sum rule ties the partner masses to the Higgs mass parameter and fixes the price, a cancellation of one part in $80$ to $430$. Composite partners split by a scale of the size of the pion mass are eliminated for every supersymmetric confining dynamics that meets the hypotheses of Proposition 1 with $v\ll\Lambda_h$.

**Beyond this question.** An origin for the masses of the constituents, in particular one that makes them equal within three percent and so removes the cancellation. A detector-level likelihood for the finite-mass spectra of §4, with partner decays and threshold corrections.
