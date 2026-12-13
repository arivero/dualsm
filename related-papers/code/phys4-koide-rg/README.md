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
5. **Look-elsewhere**: K⁻¹(d,s,b) at 0.0003% is 1-in-560 even with 672 trials

## Dependencies

- Python ≥ 3.8, NumPy, SciPy, Matplotlib
- `rundec` (pip install rundec) — for CRunDec QCD validation
- PyR@TE 3 (github.com/LSartore/pyrate) — for 2-loop SM running

## Data sources

- AHS: Antusch, Hinze, Saad, arXiv:2510.01312, Table 2 (SM MS-bar Yukawas)
- PDG 2024 for pole masses and alpha_s
