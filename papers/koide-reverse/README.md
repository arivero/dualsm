# Can two Koide conditions select a realistic Higgs direction?

**26 December 2026 · Research note prepared with OpenAI Codex · Awaiting human review**

[Read the paper](koide-reverse.pdf) · [LaTeX source](koide-reverse.tex) · [Calculation](reverse.py) · [Numerical results](results.txt)

At the printed CICY $2544/\mathbb Z_2$ geometry, changing the light Higgs directions cannot reproduce the reference flavour spectrum. The sharp bound $y_c/y_t\ge 0.00352960\ldots$ holds even if both Koide conditions are dropped. It follows from a ratio of two normalized couplings that share the same Higgs component. The comparison uses the common unification scale and the matching prescription specified in the note.

## What the calculation adds

- **Sections 01–02.** Imposing [direct charged-lepton and inverse down-quark Koide](https://arxiv.org/abs/2606.10060) at the unification scale gives six positive-root solutions for the two Higgs magnitude ratios. Six more require a sign change. All twelve give $y_\mu/y_e<145$, compared with about 211. The count is exhaustive for the rounded central matrices.
- **Sections 03–04.** The paired up-quark texture gives the charm bound. The third CKM column independently tests the six positive-root solutions, even allowing the up-Higgs direction and phases to vary within the stated hierarchy.
- **Sections 05–07.** The fitted kinetic changes are exploratory models. They show which quantities a new geometry would have to provide. The larger example matches seven Yukawa couplings and four CKM inputs under both rules. Its tau coupling is 5.26% low. Determining the correlated kinetic matrices, overlaps and light Higgs pair from a physical vacuum remains open.

The benchmark and Yukawa construction are due to [Chervonyi and Ruehle](https://arxiv.org/abs/2612.12480v1). This note tests their central matrices independently. The exclusions apply at that point. Different geometric data or flavour-dependent threshold corrections can change them. The algebraic count and bound are specific applications of established methods. Priority beyond the cited comparisons is open.

Related DualSM work covers the [common-mediator CKM test](../FLAVOUR-MEDIATOR-CKM.md), [charged-lepton matching](../SYMMETRIC-FLAVOUR-MEDIATOR.md) and [inverse-Koide normalization](../INVERSE-KOIDE-SCALE.md).

## Reproduction

Run from this directory. The calculation was tested on Linux with CPython 3.14. The paper compiles separately with pdfLaTeX.

```sh
envdir="$(mktemp -d)"
python3 -m venv "$envdir"
"$envdir/bin/python" -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 "$envdir/bin/python" reverse.py > replay.txt
pdflatex -halt-on-error koide-reverse.tex
pdflatex -halt-on-error koide-reverse.tex
```

On systems without `ensurepip`, the calculation can also use a temporary package directory.

```sh
deps="$(mktemp -d)"
python3 -m pip install --target "$deps" -r requirements.txt
PYTHONPATH="$deps" OPENBLAS_NUM_THREADS=1 python3 -B reverse.py > replay.txt
```

Compare with [results.txt](results.txt). Do not use Python's optimization flag because it suppresses assertions. Small differences in the last displayed digits of numerical quantities may arise on other platforms. No network is needed once the packages are installed.

## What is checked

- Printed central entries from [Chervonyi and Ruehle, arXiv:2612.12480v1, Tables 6 and 8](https://arxiv.org/pdf/2612.12480v1#page=28) define the input. The integer elimination uses exact decimal rational versions of the overlaps and kinetic entries. It works with principal minors of the two squared-mass matrices, avoiding irrational matrix square roots. The overall scale and the normalization of the Higgs fields cancel for the branch count.
- Two integer resultants and complex root isolation cover all positive pairs in the squared-ratio chart. Arb ball arithmetic rejects impossible pairs and verifies a Krawczyk inclusion and a contraction at each survivor. The program checks which branch of the auxiliary quadratic is possible. It brackets the squared singular values by sign changes and checks the upper limits of 130 and 145 on the muon-to-electron ratio. The central data are treated as exact for this computation. No bound on corrections to those data is assumed.
- The up-sector inequality is analytic. A random matrix check of its minors identity and the numerical CKM diagnostics use double precision. The [AHS reference](https://arxiv.org/pdf/2510.01312v2#page=16) is Table 6, 2024 inputs, 3 TeV supersymmetric matching. The down and lepton columns carry the same factor of cos(beta).
- The effective examples use adjustable normalizations outside the published point. The last solve uses a seed near the reported numerical witness. Its residual vector substitutes the two Koide conditions for the down and tau entries. The reference values for those entries are used for comparison. The pattern of free entries was chosen after exploring alternatives with the data known. This is a reproduction of one solution, with no claim of uniqueness, optimality or dynamic selection.
- The code does not solve the internal metric, vacuum conditions or the two-loop flow. The note uses high-scale data evolved independently in the reference paper. No inference to the signed strange, charm and bottom tuple at low energies follows from the count of root signs here.
