# The UV RG Run of Koide-Type Relations

## Notation

We use the **charge-lattice ratio**

$$\rho \;\equiv\; \frac{\langle z_i^2 \rangle}{z_0^2} \;=\; 3K - 1$$

where $K = \sum m_i / (\sum \sqrt{m_i})^2$ is the Koide ratio. The Koide
condition $K = 2/3$ is equivalent to $\rho = 1$: the variance of the
charges equals the squared mean. This is a lattice condition — the charge
vector $(z_0, z_1, z_2, z_3)$ lies on a sphere — and $\rho$ measures
its departure from that sphere.

$\rho > 1$: charges too spread (hierarchy too steep).
$\rho < 1$: charges too compressed.
$\rho = 1$: exact Koide.

## QCD Invariance of Koide

**Key result (CRunDec validation):** Pure QCD running preserves $\rho$
exactly. The QCD mass anomalous dimension $\gamma_m$ is flavor-universal:
$m_q(\mu) = m_q(\mu_0) \cdot c(\alpha_s(\mu)) / c(\alpha_s(\mu_0))$
with the same function $c$ for all quarks. Therefore every ratio
$m_i/m_j$ is a QCD RG invariant, and $\rho$ (which depends only on
mass ratios) is QCD-invariant.

Verified numerically: CRunDec (4-loop, $n_f=5$) gives
$K^{-1}(d,s,b) = 0.66739$ at ALL scales from $M_Z$ to $10^4$ GeV.
AHS multi-loop SM running gives $K^{-1}(d,s,b) = 0.66667$ at 1 TeV.
**The entire deviation is EW + Yukawa**, specifically:
- SU(2)$_L$ and U(1)$_Y$ gauge corrections (generation-dependent
  through different hypercharges of $Q_L$ doublets vs singlets)
- Top Yukawa: $\frac{3}{2}y_t^2$ in $\beta(y_b)$ but not in
  $\beta(y_d)$ or $\beta(y_s)$ (isospin partner effect)

This means the 1 TeV crossing of $K^{-1}(d,s,b)$ through $\rho=1$
is an **electroweak phenomenon**, not a QCD artifact.

## Data

All Yukawa couplings from AHS (Antusch-Hinze-Saad, arXiv:2510.01312),
Table 2, SM MS-bar scheme at four scales:

| Scale | $M_Z$ | 1 TeV | 10 TeV | $10^7$ GeV |
|-------|--------|-------|--------|------------|
| $y_u$ | $7.04 \times 10^{-6}$ | $5.54 \times 10^{-6}$ | $4.39 \times 10^{-6}$ | $2.87 \times 10^{-6}$ |
| $y_c$ | $3.56 \times 10^{-3}$ | $2.80 \times 10^{-3}$ | $2.22 \times 10^{-3}$ | $1.45 \times 10^{-3}$ |
| $y_t$ | $0.967$ | $0.788$ | $0.646$ | $0.445$ |
| $y_d$ | $1.54 \times 10^{-5}$ | $1.22 \times 10^{-5}$ | $0.97 \times 10^{-5}$ | $0.65 \times 10^{-5}$ |
| $y_s$ | $3.06 \times 10^{-4}$ | $2.42 \times 10^{-4}$ | $1.93 \times 10^{-4}$ | $1.29 \times 10^{-4}$ |
| $y_b$ | $1.630 \times 10^{-2}$ | $1.246 \times 10^{-2}$ | $0.961 \times 10^{-2}$ | $0.606 \times 10^{-2}$ |
| $y_e$ | $2.777 \times 10^{-6}$ | $2.849 \times 10^{-6}$ | $2.868 \times 10^{-6}$ | $2.694 \times 10^{-6}$ |
| $y_\mu$ | $5.850 \times 10^{-4}$ | $6.002 \times 10^{-4}$ | $6.033 \times 10^{-4}$ | $5.675 \times 10^{-4}$ |
| $y_\tau$ | $0.9938 \times 10^{-2}$ | $1.0196 \times 10^{-2}$ | $1.0248 \times 10^{-2}$ | $0.9639 \times 10^{-2}$ |

Extension to $M_{\rm Planck}$: 1-loop SM RGEs from $10^7$ GeV boundary
conditions (all thresholds passed; higher loops negligible).

## Combinatorics

**Mass entries tested** (21 total):
- 9 particles: $u, d, s, c, b, t, e, \mu, \tau$
- 10 inverses: $1/u, 1/d, \ldots, 1/\tau, 1/(u{+}d)$
- 2 special: $0$ (the $u \to 0$ limit), $u{+}d$ (chiral sum)

**Signed Koide**: $K = \sum m_i / (s_1\sqrt{m_1} + s_2\sqrt{m_2} + s_3\sqrt{m_3})^2$
with signs $s_i = \pm 1$. Four independent patterns per triple
(overall sign flips cancel).

**Self-inverse exclusion**: triples containing both $m$ and $1/m$ for the
same particle are excluded (they trivially satisfy algebraic relations
unrelated to Koide structure). With 10 such pairs, this removes
$10 \times 19 = 190$ triples.

**Total**: $(\binom{21}{3} - 190) \times 4 = 4560$ evaluations per scale.

---

## Section A: Non-exotic tuples that work

These involve only quarks (direct or inverse) or only leptons.

### A1. Lepton Koide — K(e, μ, τ) [+,+,+]

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| $M_Z$ | 1.00351 | +0.176 |
| 1 TeV | 1.00351 | +0.175 |
| 10 TeV | 1.00345 | +0.173 |
| $10^7$ GeV | 1.00346 | +0.173 |
| $M_{\rm GUT}$ | 1.00347 | +0.173 |
| $M_{\rm Pl}$ | 1.00347 | +0.173 |

**RG-stable to 0.003% across 16 decades.** The lepton Koide is a fixed
point of the RG flow to the precision of AHS running. Gauge loops are
generation-blind; the leading Yukawa self-correction $\sim y_\tau^4/(16\pi^2)^2
\sim 10^{-8}$ is negligible. This is the original Koide (1982) relation.

### A2. Inverse down Koide — K⁻¹(d, s, b) [+,+,+]

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| $M_Z$ | 1.00216 | +0.108 |
| **1 TeV** | **1.00001** | **+0.0003** |
| 10 TeV | 0.99934 | −0.033 |
| $10^7$ GeV | 0.99568 | −0.216 |
| $M_{\rm GUT}$ | 0.99691 | −0.155 |
| $M_{\rm Pl}$ | 0.99706 | −0.147 |

**Crosses $\rho = 1$ at $\mu = 1021$ GeV.** This is $K(1/m_d, 1/m_s, 1/m_b)
= 2/3$ — the adjugate mechanism. In the sBootstrap framework, the adjugate
$\text{adj}(M)$ of the meson matrix gives inverse masses; standard Koide
for leptons and inverse Koide for down quarks are the *same* UV condition.

The crossing scale 1 TeV coincides with $\mu_{\rm crit}$ of the
sBootstrap compositeness threshold.

### A3. Inverse upper chain — K(1/s, 1/c, 1/t) [+,+,−]

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| $M_Z$ | 1.00342 | +0.171 |
| **1 TeV** | **1.00092** | **+0.046** |
| 10 TeV | 0.99838 | −0.081 |
| $10^7$ GeV | 0.99061 | −0.469 |

**Crosses $\rho = 1$ at $\mu = 2297$ GeV.** The sign flip on $\sqrt{1/y_t}$
corresponds to the top quark being "inverted" in the charge lattice.
This is the chain tuple linking the up-type sector to the down-type
inverse Koide. It crosses near the same TeV scale.

### A4. Third-generation Koide — K(t, b, τ) [+,+,+]

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| $M_Z$ | 1.03276 | +1.638 |
| **1 TeV** | **1.00882** | **+0.441** |
| 10 TeV | 0.98563 | −0.719 |
| $10^7$ GeV | 0.94434 | −2.783 |

**Crosses $\rho = 1$ at $\mu = 2400$ GeV.** The third-generation
Koide relates top, bottom, and tau. Known since Koide (2016). The
crossing at 2.4 TeV is again in the TeV neighborhood, suggesting
a common compositeness threshold.

---

## Section B: Exotic tuples (quark-lepton mixing)

### B1. K(t, 1/c, 1/s) [+,−,−] — the "mimic tuple"

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| **$M_Z$** | **1.00154** | **+0.077** |
| 1 TeV | 0.98911 | −0.545 |
| 10 TeV | 0.97906 | −1.047 |
| $10^7$ GeV | 0.96115 | −1.942 |

**$\rho = 1$ at $\mu \approx 123$ GeV** (between $M_Z$ and $m_t$).

Why it works: the hierarchy $y_t : 1/y_c : 1/y_s \approx 1 : 280 : 3300$
mimics the lepton hierarchy $y_e : y_\mu : y_\tau \approx 1 : 207 : 3477$.
The top mass "plays the role of" the electron — lightest in the inverted
basis. This is a new observation. It is RG-unstable (works only near $M_Z$).

### B2. K(u, μ, τ) [+,+,+] — Pati-Salam hint

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| $M_Z$ | 0.97318 | −1.341 |
| 1 TeV | 0.98319 | −0.841 |
| 10 TeV | 0.99116 | −0.442 |
| **$10^7$ GeV** | **1.00179** | **+0.089** |

**Crosses $\rho = 1$ at $\mu \approx 3.1 \times 10^6$ GeV.**

Replacing $e \to u$ in the lepton Koide. At $M_Z$, $y_u / y_e \approx 2.5$
(not 1), so it doesn't work at low energy. But $y_u$ runs down while $y_e$
is nearly RG-stable; they approach each other at high scales. The crossing
at $\sim 10^6$ GeV is suggestive of Pati-Salam SU(4) symmetry where
quarks and leptons unify.

### B3. K⁻¹(d, s, τ) [+,+,+] — SU(5) hint

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| $M_Z$ | 0.97605 | −1.198 |
| 1 TeV | 0.98995 | −0.503 |
| **10 TeV** | **1.00242** | **+0.121** |
| $10^7$ GeV | 1.01662 | +0.831 |

**Crosses $\rho = 1$ at $\mu = 6396$ GeV.**

Replacing $b \to \tau$ in the inverse down Koide. In SU(5), $b$ and $\tau$
sit in the same $\bar{5}$ representation, so $y_b / y_\tau \to 1$ at
$M_{\rm GUT}$. The inverse Koide with this substitution works at an
intermediate scale, reflecting partial $b$-$\tau$ unification.

### B4. K(d, b, μ) [+,+,+]

| Scale | $\rho$ | $\delta$ (%) |
|-------|--------|------------|
| $M_Z$ | 1.08920 | +4.460 |
| **1 TeV** | **1.01189** | **+0.595** |
| 10 TeV | 0.94079 | −2.960 |
| $10^7$ GeV | 0.83237 | −8.382 |

**Crosses $\rho = 1$ at $\mu = 1470$ GeV.** Rapidly diverging — this
is a "threshold crossing" rather than a stable relation.

### B5. K(u, d, μ) [+,+,+]

**Crosses at 698 GeV.** Another threshold crossing near 1 TeV.

### B6. K(b, e, μ) [+,+,+]

**Crosses at 6.3 TeV.** Third instance of a quark-lepton tuple
crossing in the TeV range.

---

## Section C: The full landscape — density plot

### Method
Plot $\rho$ (or $|\rho - 1|$) for ALL 4560 tuples at each AHS scale.
Use semi-transparent markers so overlapping tuples create density.
Log scale on the y-axis to cover the full range from $\rho \approx 0.01$
(very bad) to $\rho \approx 100$ (very bad the other way).

### What to show
- x-axis: RG scale (M_Z, 1 TeV, 10 TeV, 10^7 GeV)
- y-axis: $|\rho - 1|$ (log scale, from $10^{-6}$ to $10^2$)
- Each tuple = one semi-transparent line connecting its 4 scale values
- Color by category: pure quark (blue), pure lepton (red),
  mixed (gray), with inverses (green)
- Highlight the top-5 tuples in solid opaque color
- Horizontal band at $|\rho - 1| < 0.01$ (1% band) to show
  how few tuples enter it

### Expected result
The vast majority of random triples give $\rho$ far from 1. The few
that come close are structurally selected. This is the visual argument
that Koide-type relations are NOT numerological accidents.

---

## Section D: Look elsewhere — random mass ensembles

### Corrected specification (14 December 2026)

Following Alexander Petrenko's emails of 13–14 December, the manuscript
now distinguishes equal direct/inverse marginal distributions from the
probability of success in either search. The original implementation
already computes that union correctly. The reproducible configuration
below replaces the earlier exploratory estimates in this section.

1. Draw nine independent log-uniform masses in
   `[2.777e-6, 1.630e-2]`, the chosen electron-to-bottom interval.
2. Form all $\binom{9}{3}=84$ triples and four sign patterns.
3. Evaluate the 336 direct and 336 inverse candidates on the **same** mass set.
4. Record the direct and inverse minima of
   $\epsilon=|K-2/3|/(2/3)=|\rho-1|/2$, and their combined minimum.
5. Repeat for 1,000,000 sets using NumPy `default_rng(42)`, in batches of 10,000.

The 672 candidate evaluations are correlated. For a common threshold,
if $A$ and $B$ are the direct and inverse success events, the inversion
symmetry gives $P(A)=P(B)$ but not $A=B$. The combined probability is
$P(A\cup B)=P(A)+P(B)-P(A\cap B)$. Finite-sample marginal counts need
not be identical.

### Reproduced counts

Thresholds are percentages of $\epsilon$, not of $|\rho-1|$.

| Threshold (%) | Direct | Inverse | Both | Union | Union probability | Approximate 1/P |
|---|---:|---:|---:|---:|---:|---:|
| 0.0003 | 927 | 929 | 2 | 1854 | 0.001854 | 539 |
| 0.001 | 3005 | 3134 | 11 | 6128 | 0.006128 | 163 |
| 0.17 | 401153 | 400844 | 170749 | 631248 | 0.631248 | 1.58 |

These are the output of `look_elsewhere_fast.py`, with configuration and
counts saved in `data/look_elsewhere_summary.json`. The scoring function,
seed and sampling bounds are unchanged from the original calculation.

### Interpretation

The quoted inverse down-quark threshold of 0.0003% retains the original
combined-search frequency of approximately 1 in 539. At the quoted
charged-lepton pole-mass benchmark of 0.001%, the frequency is approximately
1 in 163; the manuscript's previous assignment of 1 in 539 to this threshold
was incorrect. The pole-mass benchmark is retained from the March analysis,
not recalculated from a new mass-input set. At 0.17%, about 63.1% of mass
sets contain a candidate at least this accurate.

These probabilities are conditional on the specified null model and fixed
thresholds. They account for the signed-triple and direct/inverse searches,
not a search over RG scales or propagation of mass-input uncertainties.
They do not establish the proposed physical mechanisms.

The separate `joint_probability.py` calculation uses disjoint draws of
three lepton and six quark masses. The union of direct and inverse searches
on a common mass set must not be confused with the intersection of success
events in those independently drawn sectors. The full joint-sector and RG
calculations were not rerun as part of this correction.

---

## Section E: Validation — PyR@TE 2-loop SM

### Code
PyR@TE 3 (arXiv:2007.12700) generates 2-loop beta functions for any
non-supersymmetric gauge theory. We use the built-in SM model file
with diagonal Yukawa matrices (CKM negligible for Koide ratios).

### Initial conditions
AHS Table 2 values at $M_Z$. Gauge couplings: $\alpha_Y = 0.01017$,
$\alpha_2 = 0.03378$, $\alpha_3 = 0.1181$.

### Results

| Tuple | $\mu_{\rm cross}$ (PyR@TE) | $\mu_{\rm cross}$ (AHS) |
|-------|--------------------------|------------------------|
| $K^{-1}(d,s,b)$ | **1588 GeV** | **1021 GeV** |
| $K(1/s,1/c,1/t)_{(+,+,-)}$ | 11.8 TeV | 2.3 TeV |
| $K(t,b,\tau)$ | 1.1 TeV | 2.4 TeV |
| $K(e,\mu,\tau)$ | no crossing | no crossing |

### Comparison at AHS scales

| Scale | $\delta_{\rm PyR@TE}$ | $\delta_{\rm AHS}$ | $\Delta$ |
|-------|---------------------|-------------------|----------|
| $M_Z$ | +0.108% | +0.108% | 0.000% |
| 1 TeV | +0.014% | +0.0003% | 0.013% |
| 10 TeV | −0.046% | −0.033% | 0.013% |
| $10^7$ GeV | −0.157% | −0.216% | 0.059% |

The ~0.01% residual at 1 TeV is from 3–4 loop and threshold matching
effects (AHS uses full multi-loop + proper decoupling at $m_b, m_t$).
The crossing of $\rho = 1$ is ROBUST across methods; only its exact
scale shifts by a factor $\sim 1.5$ between 2-loop and multi-loop.

---

## Top-20 tuples at 10 TeV (PyR@TE 2-loop)

The most interesting scale: high enough to be past the crossing, low enough
for robust perturbative running. All 2688 tuples (9 particles + 9 inverses = 18
entries, $(\binom{18}{3} - 9 \times 16) \times 4$ sign patterns, excluding
self-inverse pairs where both $m$ and $1/m$ appear in the same triple)
ranked by $|\rho - 1|$.

| Rank | Tuple | $\rho$ | $\delta$ (%) |
|------|-------|--------|------------|
| 1 | K(1/c, 1/t, 1/s) [+,−,+] | 1.000095 | +0.010 |
| 2 | K⁻¹(d, s, b) [+,+,+] | 0.999076 | −0.092 |
| 3 | K(e, μ, τ) [+,+,+] | 1.003517 | +0.352 |
| 4 | K⁻¹(d, s, τ) [+,+,+] | 1.003534 | +0.353 |
| 5 | K(t, 1/μ, 1/τ) [+,+,+] | 0.994109 | −0.589 |
| 6 | K(1/s, 1/b, 1/μ) [+,−,+] | 0.992330 | −0.767 |
| 7 | K(u, μ, τ) [+,+,+] | 0.992033 | −0.797 |
| 8 | K(b, μ, τ) [+,−,+] | 1.016731 | +1.673 |
| 9 | K(t, b, τ) [+,+,+] | 0.980309 | −1.969 |
| 10 | K(t, 1/c, 1/s) [+,−,−] | 0.980256 | −1.974 |
| 11 | K(τ, 1/b, 1/μ) [+,+,+] | 1.022142 | +2.214 |
| 12 | K(b, 1/b, 1/μ) [+,+,+] | 1.022513 | +2.251 |
| 13 | K(1/u, 1/s, 1/μ) [+,+,+] | 1.024414 | +2.441 |
| 14 | K(b, e, μ) [+,+,+] | 0.975305 | −2.470 |
| 15 | K(c, 1/b, 1/μ) [+,+,+] | 1.026534 | +2.653 |
| 16 | K(μ, 1/b, 1/μ) [+,+,+] | 1.028300 | +2.830 |
| 17 | K(1/s, 1/μ, 1/τ) [+,+,−] | 0.971568 | −2.843 |
| 18 | K(s, 1/b, 1/μ) [+,+,+] | 1.029178 | +2.918 |
| 19 | K(d, 1/b, 1/μ) [+,+,+] | 1.030033 | +3.003 |
| 20 | K(u, 1/b, 1/μ) [+,+,+] | 1.030114 | +3.011 |

**Structural observation**: The top-2 at 10 TeV are both inverse/chain tuples from
the quark sector. K(e,μ,τ) sits at #3 with its unchanging 0.35%. The SU(5) hint
tuple K⁻¹(d,s,τ) is at #4. Ranks 11–20 are all >2% off — there is a clear gap
between the top 7 and the rest.

## Top-20 tuples at 1 TeV (PyR@TE 2-loop)

The crossing scale where K⁻¹(d,s,b) passes through $\rho = 1$:

| Rank | Tuple | $\rho$ | $\delta$ (%) |
|------|-------|--------|------------|
| 1 | K⁻¹(d, s, b) [+,+,+] | 1.000273 | +0.027 |
| 2 | K⁻¹(t, b, μ) [+,+,+] | 1.000895 | +0.090 |
| 3 | K(t, b, τ) [+,+,+] | 1.001047 | +0.105 |
| 4 | K(1/u, 1/s, 1/μ) [+,+,+] | 0.998600 | −0.140 |
| 5 | K(1/c, 1/t, 1/s) [+,−,+] | 1.001540 | +0.154 |
| 6 | K(e, μ, τ) [+,+,+] | 1.003515 | +0.352 |
| 7 | K⁻¹(d, s, τ) [+,+,+] | 0.994074 | −0.593 |
| 8 | K(d, b, μ) [+,+,+] | 0.992077 | −0.792 |
| 9 | K(t, 1/μ, 1/τ) [+,+,+] | 0.989351 | −1.065 |
| 10 | K(t, 1/c, 1/s) [+,−,−] | 0.987564 | −1.244 |
| 11 | K(u, μ, τ) [+,+,+] | 0.985548 | −1.445 |
| 12 | K(b, μ, τ) [+,−,+] | 0.981142 | −1.886 |
| 13 | K(t, 1/b, 1/μ) [+,+,+] | 1.023259 | +2.326 |
| 14 | K(u, b, μ) [+,+,+] | 1.023662 | +2.366 |
| 15 | K(1/t, 1/μ, 1/τ) [+,+,+] | 0.967620 | −3.238 |
| 16 | K⁻¹(d, s, e) [+,−,+] | 0.966113 | −3.389 |
| 17 | K(u, d, μ) [+,+,+] | 1.036031 | +3.603 |
| 18 | K(b, e, μ) [+,+,+] | 1.041105 | +4.111 |
| 19 | K(1/s, 1/μ, 1/τ) [+,+,−] | 0.955857 | −4.414 |
| 20 | K(d, μ, τ) [+,+,+] | 0.953068 | −4.693 |

**Key**: At 1 TeV, K⁻¹(d,s,b) reaches $\delta = +0.027\%$ — essentially exact.
K(t,b,τ) is also at 0.1%, confirming the TeV-scale clustering. The top 5 all have
$|\delta| < 0.16\%$.

---

## Figures (PyR@TE 2-loop, $M_Z$ to $M_{\rm Planck}$)

1. **rho_best_planck.pdf** — $\rho$ for the 7 best tuples over 16 decades.
   Gold band = $|\rho - 1| < 0.2\%$. K(e,μ,τ) flat, K⁻¹(d,s,b) crosses
   at 1.6 TeV, others fan out at high energy.

2. **density_planck.pdf** — All 2688 tuples as semi-transparent lines.
   Quark-only (blue), lepton-only (red), mixed shown separately (gray).
   Self-inverse pairs excluded. The best tuples highlighted in opaque
   color. Most tuples cluster between $\rho = 0$ and 3.

3. **density_planck_zoom.pdf** — Zoom near $\rho = 1$. Mixed tuples
   shown separately from pure-sector tuples. Shows the convergence
   of top tuples in the TeV region and their divergence at high energy.

4. **joint_probability.pdf** — Joint MC: best lepton $|\delta|$ vs best
   quark $|\delta|$ (independent mass draws). SM marked with gold star.

---

## Section F: What else?

### E1. RG flow of the density band
Plot the FULL distribution of $\rho$ at each scale. Show how the
distribution shifts under RG flow. Do tuples generically move toward
or away from $\rho = 1$?

### E2. MSSM running
The AHS data is SM. With SUSY threshold at 1–10 TeV, the running
changes above the SUSY scale (different beta functions, tan β
dependence). How does this affect the crossing inventory?

### E3. Correlation between tuples
K⁻¹(d,s,b) and K(e,μ,τ) involve completely independent masses.
Are there tuples that are correlated (share 1 or 2 masses)? If
K(A,B,C) and K(A,B,D) are both good, that's less surprising than
if K(A,B,C) and K(D,E,F) are both good.

### E4. The sign pattern as a physical observable
The sign $s_i = \pm 1$ in the signed Koide corresponds to the
discrete choice of branch for $\sqrt{m_i}$ in the charge decomposition
$m_i = k(z_0 + z_i)^2$. The sign determines whether $z_i$ adds to
or subtracts from $z_0$. Physically, this is the charge parity of
that generation. A systematic study of which signs work could
constrain the charge lattice.

### E5. The 1 TeV coincidence
Multiple structurally different tuples cross $\rho = 1$ near 1 TeV:
- K⁻¹(d,s,b): 1021 GeV
- K(1/s,1/c,1/t)[+,+,−]: 2297 GeV
- K(t,b,τ): 2400 GeV
- K(d,b,μ): 1470 GeV
- K(u,d,μ): 698 GeV
- K(e,μ,u+d): 536 GeV
- K(b,μ,u+d): 782 GeV

Is there a dynamical reason for this clustering? In the sBootstrap
framework, $\mu_{\rm crit} \approx 4.5$ TeV is the compositeness
threshold. Perhaps the RG flow is being attracted to a fixed manifold
at the confinement scale.
