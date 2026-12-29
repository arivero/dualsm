# How soft is the three-time neutron measurement?

[Two supercharges and the neutron pole](README.md)

The two descendant sources in §8 of the main article give the [three-time observable, §12](neutron-cofactor-matching.md#12-a-mass-test-in-euclidean-time). Here we examine its range of validity.

In isospin-symmetric QCD without photons, the leading soft contribution to the positive-parity nucleon correlator comes from a nucleon and a pion in a relative P wave. The same axial coupling fixes the cubic term in the nucleon mass. Removing the pole by a three-time ratio gives extra weight to higher energies. At central time 2 fm and half-time separation, at least 75% of the leading infinite-volume normalization comes from pion momenta above 300 MeV. The threshold is illustrative. This percentage measures sensitivity to the extrapolation of the soft formula. The actual QCD error requires independent information.

## 1. Normalization

Take zero total momentum, a fixed local positive-parity projected nucleon source and its adjoint, nonzero pole overlap and effectively infinite Euclidean time extent. Hold heavier quark masses fixed. Use the two-flavour chiral limit in the convention with physical $F_\pi$ near 92 MeV. Write $m=m_\pi$, $\omega^2=k^2+m^2$ and $t_\pm=(1\pm\kappa)t$ with $0<\kappa<1$. In the static soft limit the correction relative to the pole is

$$
 R_+(t)=A\int_0^\infty dk\,\frac{k^4}{\omega^3}e^{-\omega t},
 \qquad A=\frac{3g_0^2}{16\pi^2F_0^2}.
$$

Phase space gives $k^2dk/(4\pi^2\omega)$. Spin averaging the axial pole gives $g_0^2 k^2/(F_0^2\omega^2)$ and the isospin sum is $3/4$. The nonderivative S wave drops out in this parity projection. See [Tiburzi, Eqs. (10)–(12)](https://arxiv.org/pdf/1503.06329#page=6) with $f=\sqrt2 F_0$ and [Bär, Eqs. (3.18)–(3.23)](https://arxiv.org/pdf/1503.03649#page=12) for the finite-volume parity decomposition.

With $x=kt$, $z=mt$, $u=\sqrt{x^2+z^2}$ put

$$
 D_\kappa(u)=4e^{-u}\sinh^2(\kappa u/2),\qquad
 w_z(x)=\frac{x^4}{u^3}D_\kappa(u),\qquad J(z,\kappa)=\int_0^\infty w_z(x)\,dx .
$$

In infinite volume as $t\to\infty$ at fixed $z>0$, expanding the logarithm about the pole gives

$$
 B_+(t)=\log\frac{C_+(t_-) C_+(t_+)}{C_+(t)^2}
       =\frac{A}{t^2}J(z,\kappa)+o(t^{-2}),\qquad
 c_3=-\frac{\pi}{2}\lim\frac{t^2 B_+(t)}{J(z,\kappa)}.
$$

Here $m_N=m_0+c_2m^2+c_3m^3+\cdots$ and $c_3=-3g_0^2/(32\pi F_0^2)$ as in [Procura, Hemmert and Weise, Eqs. (8)–(9)](https://arxiv.org/pdf/hep-lat/0309020#page=4). The product $\Pi=C_{LL}C_{RR}|C_{LR}|^2$ has four axial copies after cancellation of the opposite direct terms, giving $-\pi/8$. For each fixed correlator a multiplicative field normalization, pole residue and exponential cancel exactly. Mixing that changes the chiral rows requires matching before the direct-term cancellation. Keep the same smearing and spin conventions at all times, with smearing radius small compared with the soft wavelengths. Derivative source terms, recoil, additional states, cutoff effects and thermal propagation can affect a finite-time measurement. The ratio cannot determine a UV Wilson coefficient, the normalization of a supercharge or $m_0$.

## 2. A lower bound on the momentum tail

Twice integrating the exponential gives

$$
 H_\kappa(u)=D_\kappa(u)/u^2=\int_{-\kappa}^{\kappa}(\kappa-|v|)e^{-(1+v)u}\,dv .
$$

It decreases, and $(\log H_\kappa)''$ is the variance of $1+v$ in this tilted measure. Thus $H_\kappa(u)/H_\kappa(x)$ increases with $x$ because $u\ge x$ and $0\le du/dx\le1$. Both ratios

$$
 \frac{w_z(x)}{w_0(x)}=\frac{x}{u}\frac{H_\kappa(u)}{H_\kappa(x)},\qquad
 \frac{w_0(x)}{x^3 e^{-x}}=\kappa^2
  \left[\frac{\sinh(\kappa x/2)}{\kappa x/2}\right]^2
$$

are nondecreasing. Tilting a positive density by an increasing ratio raises its normalized upper tail, by nonnegative covariance with the indicator of that tail. At $y=p_0t$ this proves

$$
 \frac{\int_y^\infty w_z\,dx}{J(z,\kappa)}
 \ \ge\ \frac{\sum_a b_a e^{-ay}(1+ay)/a^2}
                   {(1-\kappa)^{-2}+(1+\kappa)^{-2}-2}
 \ \ge\ e^{-y}(1+y+y^2/2+y^3/6),
$$

where $a=(1-\kappa,1,1+\kappa)$ and $b=(1,-2,1)$. The middle expression integrates $w_0$ exactly. The right side is the $z=0$, $\kappa\to0$ limit. Use $\hbar c=0.197327$ GeV fm to form $y$.

| Central $t$ (fm) | Any $\kappa$, $p_0=0.30$ GeV | $\kappa=1/2$, $p_0=0.30$ GeV | $\kappa=1/2$, $p_0=0.50$ GeV |
|---:|---:|---:|---:|
| 1.5 | 80.3% | 87.1% | 62.5% |
| 2 | 63.8% | 75.4% | 42.8% |
| 3 | 33.2% | 50.2% | 17.2% |
| 4 | 14.4% | 30.3% | 6.2% |
| 6 | 1.9% | 9.4% | 0.7% |

Entries are lower bounds rounded down to 0.1 percentage point. Requiring under 10% above 0.30 GeV needs at least 4.39 fm for any $\kappa$, or 5.90 fm for $\kappa=1/2$. These necessary conditions get stricter at positive $z$. Integrating $w_z$ at $m=135$ MeV, $t=2$ fm and $\kappa=1/2$ gives 82.0% above 0.30 GeV. The fractions refer to the static continuum kernel. A finite spatial box changes the momentum measure. Small $\kappa$ improves softness at fixed central time but loses signal as $\kappa^2$. A statistical test needs the joint covariance of the three logarithms contracted with $(1,-2,1)$, including any cross-source covariance.

## 3. Volume and time

For a periodic cubic spatial box put $\ell=L/t$, $x_{\bf n}=2\pi|{\bf n}|/\ell$ and $u_{\bf n}^2=x_{\bf n}^2+z^2$. The leading static replacements in the pion regime are

$$
 J_L=\frac{2\pi^2}{\ell^3}\sum_{\bf n}
       \frac{x_{\bf n}^2}{u_{\bf n}^3}D_\kappa(u_{\bf n}),\qquad
 S_L=\frac{2\pi^2}{\ell^3}\sum_{\bf n}\frac{e^{-u_{\bf n}}}{u_{\bf n}}.
$$

$S_L$ replaces $zK_1(z)$ in the independent $F_0$ logarithm in §8. Only $S_L$ includes a nonvanishing zero mode. At $(z,\ell,\kappa)=(1,4,1/2)$ the sums give $J_L=2.10269$ against $J=2.10871$, and $S_L=0.62224$ against $zK_1(z)=0.60191$. The shifts are $-0.29\%$ and $+3.38\%$ despite the common $mL=4$. A limit at fixed $mL$ and fixed $z$ retains this geometric effect. For these numbers one can truncate at $x_{\bf n}=90$ and integrate in $x$ to 200.

To suppress contributions insensitive to the box, compare matched periodic volumes at fixed action and the same infinite-volume pion mass. In static heavy-baryon theory the second-order pion self-energy is

$$
 -B\,\frac1{L^3}\sum_{\bf k}\frac{k^2}{k^2+m^2},\qquad
 B=\frac{3g_0^2}{8F_0^2}=2\pi^2 A,\qquad {\bf k}=\frac{2\pi{\bf n}}{L}.
$$

The pion line contributes $1/(2\omega)$ and the intermediate-state denominator $-1/\omega$. Use a common regulator in the sum and integral. In $k^2/(k^2+m^2)=1-m^2/(k^2+m^2)$ the constant has only a contact at zero image distance. The remaining Fourier transform at $r>0$ is $-m^2e^{-mr}/(4\pi r)$. Hence

$$
 \delta_L m_N=m_N(L)-m_N(\infty)
   =-c_3m^3\,{\cal W}(mL),\qquad
 {\cal W}(q)=\sum_{ {\bf n}\ne0}\frac{e^{-q|{\bf n}|}}{q|{\bf n}|}.
$$

This is the nucleon part of [Beane, Eqs. (15)–(16)](https://arxiv.org/pdf/hep-lat/0403015#page=5), with all spatial images and $f=\sqrt2 F_0$. With a fixed nonzero delta–nucleon gap in the chiral limit the displayed term is the static order-$p^3$ piece. Counting the delta gap as soft adds Beane's second term at the same order. Control recoil, higher chiral terms, quark-mass matching, discretization and temporal wraparound before extracting $c_3$. The spatial formula assumes an effectively infinite temporal extent and the ordinary pion regime, away from nonperturbative zero modes.

A finite-time version shows why a fitted plateau matters. Let $\Delta_{12}$ take the smaller volume minus the larger, including their respective momentum sums, and let $E_{\rm eff}=-\partial_t\log C_+$. At this same order the continuum correction to $E_{\rm eff}$ is $+B L^{-3}\sum k^2 e^{-\omega t}/\omega^2$. Combining it with the mass shift gives

$$
 \Delta_{12}E_{\rm eff}(t)
   =-B\,\Delta_{12}\left[\frac1{L^3}\sum_{\bf k}
      \frac{k^2}{\omega^2}(1-e^{-\omega t})\right].
$$

For a discrete time slope average this expression over the slope interval. The equal-action volume difference removes the common infinite-volume part before comparing with the soft calculation. The exponential term must be retained unless the plateau is controlled. At very short times the static expansion itself fails. Higher-state volume dependence can survive the subtraction.

## 4. Size of a physical test

The [PACS pseudoscalar Table I](https://arxiv.org/pdf/1807.06237#page=4) and [PACS baryon Table III](https://arxiv.org/pdf/1907.10846#page=5) give a matched near-physical $2+1$ flavour comparison on $64^4$ and $128^4$ at the original hopping parameters. Use the common [inverse spacing, Eq. (19)](https://arxiv.org/pdf/1907.10846#page=8) of $2.3162$ GeV and take the large-volume $am=0.058431(275)$ as a proxy for the infinite-volume mass. Keep the [volume calculation](neutron_volume.py) benchmark $g_A=1.27$, $F_\pi=92.2$ MeV in place of the unknown chiral-limit values. This is a sensitivity estimate using published data.

* The benchmark gives $c_3=-5.662$ GeV$^{-2}$, $q=64am=3.739584$, $\mathcal W(q)=0.0529793$ and $\mathcal W(2q)=0.00048364$. The predicted small-minus-large mass shift from this term alone is **$+0.737$ MeV**.
* The published bare masses are $0.4094(21)$ and $0.4109(14)$ in lattice units. With independent statistical errors the difference is **$-3.47\pm5.85$ MeV**. The reweighted smaller volume changes the light hopping parameter and provides no independent third volume. Both temporal and spatial extents change in this pair.
* The gap between benchmark and observation is $0.72$ statistical standard deviations. A 20% statistical reading of the benchmark requires about $0.147$ MeV uncertainty on the difference, a factor of 40 smaller than this pair supplies, even before systematic errors.

The available pair cannot resolve the sign. A more discriminating comparison would combine multiple matched volumes and masses with the same source definitions, use the spatial sums above and test the time dependence independently of the plateau shift. The single-channel test measures ordinary nucleon–pion dynamics. It cannot identify a supersymmetric origin of the neutron mass. The one-flavour interval and two-colour data in PionGap do not supply these four-dimensional three-colour correlators.
