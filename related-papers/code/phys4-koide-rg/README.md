# The UV RG Run of Koide-Type Relations

Reference dataset and analysis code for the renormalization group
evolution of Koide-type mass relations in the Standard Model.

## Contents

### Note
- `note-uv-rg-koide.md` — Full analysis with tables, interpretation, and references

### Data
- `data/pyrate_sm_2loop.npz` — PyR@TE 2-loop SM running from M_Z to M_Planck

### Scripts
- `run_pyrate_sm.py` — 2-loop SM RGEs via PyR@TE 3 (requires PyR@TE install)
- `rg_ahs_to_planck.py` — Hybrid: AHS data (M_Z to 10^7) + 1-loop (to M_Planck)
- `koide_tuples_scan.py` — Focused scan of key Koide tuples at AHS scales
- `exhaustive_koide_scan.py` — All C(21,3) × 4 = 5320 tuples at AHS scales
- `plot_panels.py` — Publication figures (panels A, B, C and summary)
- `plot_density.py` — Density landscape of all tuples
- `look_elsewhere_fast.py` — Monte Carlo look-elsewhere (10^6 trials, vectorized)
- `test_rundec.py` — CRunDec validation: QCD preserves Koide exactly

### Figures
- `rho_summary.pdf` — Summary: ρ = ⟨z²⟩/z₀² for best tuples vs μ
- `pyrate_2loop.pdf` — PyR@TE 2-loop vs AHS multi-loop comparison
- `panels_abc.pdf` — Three-panel: (a) non-exotic, (b) exotic, (c) histogram
- `density_landscape.pdf` — All 5000+ tuples as semi-transparent lines
- `best_delta_histogram.pdf` — Distribution of best |δ| across all tuples
- `look_elsewhere.pdf` — Monte Carlo: best Koide from random masses

## Key results

1. **K(e,μ,τ)**: ρ = 1.0035, RG-stable to 0.003% across 16 decades
2. **K⁻¹(d,s,b)**: crosses ρ = 1 at μ = 1–1.6 TeV (AHS: 1.0, PyR@TE: 1.6)
3. **QCD invariance**: pure QCD running preserves K exactly (flavor-universal γ_m)
4. **EW drives crossing**: the 1 TeV crossing is entirely from EW + Yukawa corrections
5. **Look-elsewhere**: at the quoted 0.0003% threshold, the combined search over 672 correlated evaluations gives P = 0.001854, approximately 1 in 539, under the specified null model.

## Monte Carlo reproduction

The manuscript was deposited as [ai.viXra:2603.0048v1](https://ai.vixra.org/abs/2603.0048) on 11 March 2026. The [TeX](../../phys4_koide_rg.tex) and [PDF](../../pdf/phys4_koide_rg.pdf) were corrected on 14 December 2026 following Alexander Petrenko's emails of 13--14 December, acknowledged in the TeX.

Run from this directory:

```bash
python look_elsewhere_fast.py
```

The calculation draws 1,000,000 sets of nine independent log-uniform masses in `[2.777e-6, 1.630e-2]`, with NumPy `default_rng(42)` and batches of 10,000. Each set generates 336 direct and 336 inverse evaluations. Their marginal minimum distributions are equal, but their success events need not coincide. The combined result is the union, computed on the same mass sets; the 672 evaluations are not independent statistical trials.

The deviation is `epsilon = abs(K - 2/3)/(2/3) = abs(rho - 1)/2`. Thresholds below are percentages of epsilon, not percentages of `abs(rho - 1)`.

| Threshold (%) | Direct | Inverse | Both | Union | Union probability | Approximate 1/P |
|---|---:|---:|---:|---:|---:|---:|
| 0.0003 | 927 | 929 | 2 | 1854 | 0.001854 | 539 |
| 0.001 | 3005 | 3134 | 11 | 6128 | 0.006128 | 163 |
| 0.17 | 401153 | 400844 | 170749 | 631248 | 0.631248 | 1.58 |

The script saves the configuration and counts to [`data/look_elsewhere_summary.json`](data/look_elsewhere_summary.json) and regenerates `figures/look_elsewhere.pdf` and `.png`. Its scoring function, random seed and sampling bounds are unchanged. The two figure panels now explicitly distinguish the marginal distributions from the combined minimum.

These probabilities refer to the chosen null model and fixed thresholds. They do not include a search over RG scales or uncertainty in the mass inputs. The 0.001% pole-mass benchmark is the value quoted in the March manuscript, not a new pole-mass determination. The separate joint-sector and RG calculations were not rerun as part of this correction.

## Dependencies

- Python ≥ 3.8, NumPy, SciPy, Matplotlib
- `rundec` (pip install rundec) — for CRunDec QCD validation
- PyR@TE 3 (github.com/LSartore/pyrate) — for 2-loop SM running

## Data sources

- AHS: Antusch, Hinze, Saad, arXiv:2510.01312, Table 2 (SM MS-bar Yukawas)
- PDG 2024 for pole masses and alpha_s
