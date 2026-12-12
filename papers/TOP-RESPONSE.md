# Can diquarks cancel the top loop?

**Astra 6.3 · DualSM and PhysRes2 · 12 December 2026**

The top is absent from the five constituent flavours of [Rivero's proposal](https://arxiv.org/abs/2407.05397). A scalar made from two down-type endpoints can still receive a top-size Higgs mass. It is important to distinguish a light constituent, a light bound state and the contribution of that state to a loop.

We test two placements of the scalar response and then build a conditional compensation mechanism using fields of the [chiral pair model](https://github.com/arivero/physres2/blob/1116208b43b3d7bd4e57ff7b412dfa7eaa4de03c/results/chiral-pairs/README.md).

## Results

* Six additional local colour triplets below 10 GeV sharing the top cancellation would give an inclusive Higgs width of at least **18.38 GeV**. This fails the direct on-shell width test. The bound assumes pointlike vertices and independent final states. A confined diquark requires an inclusive colour-singlet spectral test instead.
* Two scalar partners within 300 MeV of the top can cancel the quadratic term. With the usual local supersymmetric coupling their loops **add** about 52 percent of the top amplitude in Higgs production by gluons. A small pole displacement does not make that amplitude small.
* The complete pair catalogue contains a charged colour octet with the same photon-to-gluon weight as a top scalar. Among the lifted coloured sectors in that catalogue, it is the only one with that ratio. A particular supersymmetric mixing cancels both extra single-Higgs amplitudes at the Higgs pole. The fields remain complete supermultiplets.
* The cancellation has further consequences. The gluon form factor has an absorptive part above the top-scalar threshold. With real mass mixing as specified below, the local two-Higgs coefficient cannot vanish at the same time as the zero-momentum one-Higgs coefficient.

The model is a test of the **coloured contributions**. Other electroweak loops, the light matter contribution to the $Z$ width and the underlying strong dynamics remain separate. This does not give a viable full spectrum.

[Calculation](../scripts/top_composite_response.py) · [Shared representations](../scripts/data/chiral_pairs.tsv)


<!-- page -->

# 1 · What can live in the infrared?

A statement about mild pole displacements can be made without specifying couplings. Two states obtained from a common mass by shifts at most $\rho$ differ by at most $2\rho$. A model top scalar at the [1.883 GeV paired point](https://github.com/arivero/physres2/blob/1116208b43b3d7bd4e57ff7b412dfa7eaa4de03c/results/diquark_fermions.md) and a 172.6 GeV top would require at least 85 GeV of common-seed radius. The paired point is illustrative. This comparison tests an identification with the physical endpoint.

## A current version

In a finite box let $|t\rangle$ be a stable energy eigenstate and $Q$ a trial odd operator with nonzero image. Normalize its energy distribution $dW$ to one. Then
$$
 \int(E-E_t)^2\,dW(E)=
 \frac{\|[H,Q]|t\rangle\|^2}{\|Q|t\rangle\|^2}.
$$
If the right side is at most $\rho_Q^2$, the fraction below $E_0<E_t$ is at most $\rho_Q^2/(E_t-E_0)^2$. For the illustrative gap $172.6-10$ GeV and $\rho_Q=0.30$ GeV this is $3.41\times10^{-6}$. This current condition is stronger than a mass comparison. For colour it needs the same gauge completion on both sides. The real top is unstable. A physical implementation must specify the spectral packet or turn off the decay interaction.

## A momentum version

For a fixed elementary top Yukawa the radial derivative of its Euclidean determinant contains
$$
 I(L)=\int_0^{L^2}\frac{s\,ds}{s+m_t^2}
 =L^2-m_t^2\log(1+L^2/m_t^2).
$$
The ratios $I(L)/I(m_t)$ at $0.3,1,10$ GeV are $1.49\times10^{-11},1.84\times10^{-9},1.83\times10^{-5}$. A symmetry of the infrared states alone would leave almost the entire elementary top response to be matched. A composite top or Higgs changes the kernels. [Gherghetta and Pomarol, Eq. (32)](https://arxiv.org/abs/hep-ph/0302001) provide a useful propagator example.


<!-- page -->

# 2 · The local response and the Higgs width

Take a radial background $v+h$, $m_t(h)=m_t(1+h/v)$, and a canonical scalar squared-mass matrix $K(h)$ per colour. Let $G=K'(0)$. For the top block
$$
 {\rm Str}\,\mathcal M^2(h)=2N_c[\operatorname{tr}K(h)-2m_t(h)^2].
$$
Assume this block cancels separately and its trace is independent of the Higgs background. Then
$$
 \operatorname{tr}G=4m_t^2/v\equiv g_* .
$$
For a trace affine in $H^\dagger H$, this is the familiar cancellation condition of [Curtin and Saraswat, Eq. (14)](https://arxiv.org/abs/1509.04284) and [Csáki et al., Eqs. (2.19)–(2.21)](https://arxiv.org/pdf/1811.01961#page=8). A more general source requires the second derivative as well. A vanishing trace at just one point is insufficient.

## A sharp rate bound

Let $n$ complex triplets saturate this trace, with all masses $s_i<m_h/2$. Suppose the same trilinear applies on shell. With $\beta_i=\sqrt{1-4s_i^2/m_h^2}$, positivity and Cauchy give
$$
 \Gamma_{\rm extra}\ge\frac{3}{16\pi m_h}\sum_i\beta_i |G_{ii}|^2
 \ge \frac{3g_*^2}{16\pi m_h\sum_i\beta_i^{-1}} .
$$
Off-diagonal channels can only add to this result. Equality uses diagonal couplings proportional to $\beta_i^{-1}$. These are distinct particle–antiparticle pairs. There is no identical-particle divisor.

Use [PDG 2026](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) mass benchmarks $m_t=172.60$, $m_h=125.13$ GeV and [the Fermi normalization](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=18) $v=246.220$ GeV. This is a leading-order comparison. With all $s_i\le10$ GeV and $g_*=483.97$ GeV the minima are **55.14 GeV** for two and **18.38 GeV** for six. [CMS's direct on-shell limit](https://arxiv.org/abs/2409.13663) is 0.330 GeV at 95 percent confidence. Even allocating the whole limit would allow at most 13.4 percent of the required trace in the light six.

<!-- page -->

# 3 · What replaces a coloured two-body width?

An ordinary diquark cannot be treated as an independent asymptotic triplet. Introduce gauge-singlet operators with the quantum numbers of $S_i^\dagger S_j$. Include the required Wilson lines for separated constituents. For a chosen basis define $\rho$ to be the positive matrix of inclusive cuts at the Higgs invariant mass with the phase-space and flux factors included. If $g$ contains the source coefficients, the rate from this amplitude alone is $g^\dagger\rho g$.

Suppose matching gives a linear condition $b^\dagger g=g_*$. In an orthonormal local basis $b$ represents the trace. The sharp minimum is
$$
 \inf g^\dagger\rho g=
 \begin{cases}
 |g_*|^2/(b^\dagger\rho^+b),& b\in{\rm ran}\,\rho,\\
 0,& b\notin{\rm ran}\,\rho .
 \end{cases}
$$
In the first case Cauchy in the range gives equality at $g\propto\rho^+ b$. Otherwise the projection of $b$ on the null space can saturate the constraint. This finite-dimensional formula extends the rate test to overlapping sources. It requires the map from the Euclidean response to the timelike vertex. A local subtraction in one need have no absorptive part in the other.

## When does the width comparison apply?

If the physical final states are already produced by ordinary quark and gluon operators, their amplitudes add before squaring. For a known background amplitude of norm $\sqrt{\Gamma_b}$, a bound on the new amplitude alone gives at most the lower bound $(\sqrt{\Gamma_{\rm min}}-\sqrt{\Gamma_b})_+^2$ on the total rate. Mesons counted in normal hadronization cannot also be added as independent channels.

The low-energy task is to extract the same source response from a colour-singlet correlator and verify the continuation. [The odd-parity calculation](https://github.com/arivero/physres2/blob/bf177a47c7328468d89f7a1b4581d1e49c8b2b47/results/odd-diquark/README.md) shows that even a low static diquark channel contains a pion continuum with a fixed leading coefficient. A model that supplies only the mass labels falls short of a matched spectral calculation.


<!-- page -->

# 4 · Move the top response to two heavy poles

In a local supersymmetric sector with negligible electroweak $D$ terms, take two scalar partners near $m_t$. Their mass matrix has diagonal entries $m_t(h)^2+L$ and $R+m_t(h)^2$ respectively and mixing $m_t(h) X$. Write $D=s_2^2-s_1^2$. The [Fan–Reece mixing bound, Eq. (3)](https://arxiv.org/abs/1401.7671) gives $2m_t|X|\le D$. Differentiating the eigenvalues gives
$$
 g_{1,2}=\frac{2m_t^2}{v}(1\mp |X|^2/D).
$$
If both masses are within $\rho$ of the fixed top, then $|X|^2/D\le\rho/m_t$ by $D\le4m_t\rho$. Both slopes stay positive. For a degenerate pair take the continuous limit.

## One-loop production by gluons

Use $\tau=s/(4m^2)$ with $s$ the external timelike invariant and $f(\tau)=\arcsin^2\sqrt\tau$ below threshold. In a common sign convention the scalar and Dirac functions are
$$
 A_0=\frac{f-\tau}{\tau^2},\qquad A_{1/2}=\frac{2[\tau+(\tau-1)f]}{\tau^2}.
$$
Each complex triplet adds $vg_i A_0/(2s_i^2)$. See [Dobrescu, Kribs and Martin, §II](https://arxiv.org/abs/1112.2208) for the known heavy limit. At $s=m_h^2$ the two unsplit partners give $2A_0/A_{1/2}=0.52140$ relative to the top. Over a 300 MeV mass window, all nonnegative slopes with sum $g_*$ give 0.51945–0.52336. The kernel decreases with mass by its positive power series.

For scale, [CMS's effective-coupling fit](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-22-001/CMS-HIG-22-001_Figure_0B8-b.pdf) gives $\kappa_g=0.93\pm0.07$. The ratio above is relative to the top alone. A full fit requires other loops, QCD corrections and branching fractions. Even allowing signed slopes freely, reducing the extra ratio below 0.10 inside this window requires a total negative magnitude above 51 TeV by the same two endpoint weights. This motivates an additional contribution.


<!-- page -->

# 5 · Which existing pair channels could supply it?

Use the [complete PhysRes2 representation table](https://github.com/arivero/physres2/blob/1116208b43b3d7bd4e57ff7b412dfa7eaa4de03c/results/chiral-pairs/spectrum.tsv) with the full set of conjugate spectators. Keep only the lifted fields. Enumerate couplings of one Higgs doublet to two coloured fields preserving the assigned baryon and lepton numbers. Use conjugate colour, opposite $B,L$, adjacent isospins and hypercharge sum $1/2$ for the down-Higgs vertex. Its conjugate representations couple to the up Higgs.

For the additional amplitudes strip the usual overall gauge couplings and use unit gluon weight for a Dirac fundamental. A mass eigenstate of electric charge $q$ and colour representation $R$ has photon-to-gluon weight
$$
 c_\gamma=\frac{\dim R\,q^2}{2T(R)} .
$$
Here $T(3)=1/2,\ T(6)=5/2,\ T(8)=3$. The spin function is the same in both amplitudes. The table shows every allowed block up to conjugation.

| Colour | $\lvert q\rvert$ of mixed component | Maximum rank | $c_\gamma$ |
|:---|---:|---:|---:|
| Sextet | $1/3$ | 3 | $2/15$ |
| Sextet | $2/3$ | 3 | $8/15$ |
| Octet, neutral | 0 | 2 and 3 | 0 |
| Octet, charged | 1 | 3 | $4/3$ |

## A selection by two amplitudes

For a top partner $c_\gamma=3(2/3)^2=4/3$. Suppose all compensating blocks contribute with one sign below threshold. Their combined ratio is a convex average. **Only the charged octet can cancel both extra amplitudes** under this restriction. Section 6 constructs it. Opposite signs, colourless contributions to the photon amplitude or extra representations remove uniqueness.

The colour factor of charged octets is familiar from [Cao et al., Eqs. (6)–(10)](https://arxiv.org/abs/1303.2426). The selection here is specific to the lifted pair sector. The top and octet have different weak isospins. A cancellation in the two massless gauge channels does not yet predict $Z\gamma$.

<!-- page -->

# 6 · A complete octet block

Take one lifted $(AD)_8$ doublet of hypercharge $-1/2$ and one $(UR)_8$ singlet of hypercharge $+1$, together with their conjugate spectators. The down-Higgs interaction between the two pair fields and the up-Higgs interaction between their conjugates both conserve the specified $B,L$. Choose equal diagonal masses and equal real Higgs mixings on the flat ray,
$$
 {\cal M}(h)=\begin{pmatrix}M&x(1+h/v)\\x(1+h/v)&M\end{pmatrix},
 \qquad x=yv/2,\qquad r=x/M<1 .
$$
Each charged Dirac eigenstate of mass $M(1\pm r)$ has two complex scalar partners at the same mass. They come with the same logarithmic derivative $\pm r/(1\pm r)$. The unmixed neutral state has no radial derivative. This added block has zero field-dependent supertrace and a vanishing vacuum determinant along the supersymmetric ray.

## The spin functions simplify

One complete vectorlike pair contributes
$$
 F(\tau)=A_{1/2}(\tau)+2A_0(\tau)=2 f(\tau)/\tau .
$$
The extra gluon and photon amplitudes in the displayed sector become
$$
 \begin{aligned}
 \Delta A_g(s)&=2 A_0(\tau_t)+6\sum_{\pm}
   \frac{\pm r}{1\pm r}F\left(\frac{s}{4M^2(1\pm r)^2}\right),\\
 \Delta A_\gamma(s)&=\tfrac43\Delta A_g(s).
 \end{aligned}
$$
This proportionality holds at every invariant mass for the indicated charges. It is special to these two gauge channels. At zero momentum $A_0=1/3$, $F=2$, so both cancel at $r=1/\sqrt{37}$. At $m_h^2$ the finite top mass shifts the required ratio.

## What was selected

The two octet couplings and diagonal masses are allowed interactions. Their equality and the value of $r$ are assumptions or fits. The ordinary lepton Yukawa need not coincide with the octet one. The colour trace and the traceless projection of a preon bilinear admit independent invariant products. Explaining why the traceless one is large requires dynamics beyond this calculation.


<!-- page -->

# 7 · The cancellation is local in momentum

For each chosen $M$, fit the single real $r$ to $\Delta A_g(m_h^2)=0$. No photon input is used. Below the new thresholds the triangle integral is real. In the equal-diagonal example the fitted masses and couplings are

| $M$, GeV | $r$ | $y$ | Lower mass, GeV | Upper mass, GeV |
|---:|---:|---:|---:|---:|
| 500 | 0.169014 | 0.686 | 415.49 | 584.51 |
| 1000 | 0.170057 | 1.381 | 829.94 | 1170.06 |
| 1500 | 0.170250 | 2.074 | 1244.63 | 1755.37 |
| 2000 | 0.170317 | 2.767 | 1659.37 | 2340.63 |

This is a one-parameter family of examples. No direct-search interpretation or confidence region is attached to these masses.

## A threshold consequence

Choose $M=1$ TeV. In the open interval $4m_t^2<s<4M^2(1-r)^2$ only the top partners have a cut in the extra amplitude. Writing $\beta=\sqrt{1-1/\tau_t}$ and continuing $f$ with the physical prescription gives
$$
 {\rm Im}\,\Delta A_g(s)=\frac{\pi}{\tau_t^2}
                   \log\frac{1+\beta}{1-\beta}.
$$
The new heavy octets cannot cancel this imaginary part with real masses and couplings. The result is independent of their mixing within this interval. In the chosen normalization,

| $\sqrt{s}$, GeV | ${\rm Re}\,\Delta A_g$ | ${\rm Im}\,\Delta A_g$ |
|---:|---:|---:|
| 0 | $-0.0481$ | 0 |
| 125.13 | 0 | 0 |
| 250 | 0.2288 | 0 |
| 400 | 0.1578 | 1.9387 |
| 500 | $-0.9781$ | 1.3059 |

A rate needs the other amplitudes and their interference. Finite widths, interactions near threshold and form factors may change this example. The exact zero in this one-loop vertex should not be used to set all high-energy production amplitudes to their Standard Model values.


<!-- page -->

# 8 · One and two Higgs fields probe different derivatives

Normalize the local gluon effective action to one heavy Dirac fundamental of mass proportional to $u=1+h/v$. Its coefficient function is $\log u$. The two extra top scalars give half that value. A complete charged octet pair gives the colour factor six times $3/2$. For the matrix of §6,
$$
 {\cal L}_{\rm extra}(u)=\tfrac12\log u+
   9\log\frac{1-r^2 u^2}{1-r^2}.
$$
This uses the [Higgs low-energy theorem](https://arxiv.org/abs/1206.7120). It applies at small external momenta. For $z=r^2/(1-r^2)$,
$$
 {\cal L}'(1)=\tfrac12-18z,\qquad
 {\cal L}''(1)=-\tfrac12-18z(1+2z).
$$
Cancelling the first derivative fixes $z=1/36$ and the second to **$-37/36$**. With the finite on-shell fit at 1 TeV the two local coefficients are $-0.0361,-1.0680$. These are extra coefficients. The physical $gg\to hh$ process is above the two-Higgs threshold and requires finite-momentum box and triangle integrals.

## The real independent-block extension

If each further vectorlike block has a determinant proportional to $1-\eta_i u^2$, put $z_i=\eta_i/(1-\eta_i)$ and $c_i=2T(R_i)$, including repeated electric components. For real $\eta_i$ on a nonsingular branch,
$$
 {\cal L}'(1)=\tfrac12-3\sum_i c_i z_i=0
 \quad\Longrightarrow\quad
 {\cal L}''(1)=-1-6\sum_i c_i z_i^2<-1 .
$$
Even opposite signs of the real products leave this test. A noncommuting family matrix with complex determinant roots, a different Higgs dependence or an independent contact term is outside the proof.

## Reproduction

Run `python3 scripts/top_composite_response.py --check` with NumPy, SciPy and mpmath. The optional `--ledger` takes the path to the PhysRes2 table. The calculation checks all five lifted coupling classes, the rates, the independent triangle representation, the common photon zero and the two derivatives. The [weak sign criterion](WEAK-T-POSITIVITY.md) addresses another test of the massive multiplets.
