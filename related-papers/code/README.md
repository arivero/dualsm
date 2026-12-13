# Code for the phys4 papers

Code and data cited by four of the phys4 papers in `related-papers/`. phys4 has no public repository, so these copies are the public record. They were copied on 13 December 2026, omitting LaTeX build files. One edit: `sw_curve_su3_nf3.py` saved its figures to an absolute local path and now saves them to `figures/` relative to the working directory.

| Folder or file | Cited by | phys4 source |
|---|---|---|
| [`phys4-koide-rg/`](phys4-koide-rg/) | [`phys4_koide_rg.tex`](../phys4_koide_rg.tex), file inventory and code-availability line | `koide-rg/` at commit `8c73e47` (15 March 2026) |
| [`phys4-scripts/anomaly_matching_uv_ir.py`](phys4-scripts/anomaly_matching_uv_ir.py) | [`phys4_draft.tex`](../phys4_draft.tex) line 2749, [`phys4_draft3.tex`](../phys4_draft3.tex) line 2302 | `scripts/` at commit `8c73e47` |
| [`phys4-scripts/sw_curve_su3_nf3.py`](phys4-scripts/sw_curve_su3_nf3.py) | [`phys4_v4.tex`](../phys4_v4.tex) line 2249 | `scripts/` at commit `5ee636d` (15 March 2026) |

The other phys4 papers in `related-papers/` cite no code. The paper source for `phys4-koide-rg/` is [`phys4_koide_rg.tex`](../phys4_koide_rg.tex). Its code-availability line now points here and replaces a Zenodo placeholder that was never filled. The rebuilt [PDF](../pdf/phys4_koide_rg.pdf) includes the figures from `phys4-koide-rg/figures/`. The March build had missing figures and unresolved references.

## Running the code

The scripts need Python 3 with NumPy, SciPy and Matplotlib. `test_rundec.py` also needs the `rundec` Python bindings. Each Koide-RG script expects to run from inside `phys4-koide-rg/`, where it finds `data/` and `figures/`.

`run_pyrate_sm.py` regenerates `data/pyrate_sm_2loop.npz` and needs a local PyR@TE 3 build. It loads the generated Standard Model module from the hard-coded path `/tmp/pyrate/results/SM/PythonOutput`. Edit that line to match your build. The shipped `.npz` file lets the plotting scripts run without PyR@TE.

## Status

Archived research code, unreviewed. Nobody has re-run it since the copy. The results and their novelty status are those of the citing papers. The Koide-RG note itself describes `phys4-koide-rg/` as a reference dataset for a planned upload.
