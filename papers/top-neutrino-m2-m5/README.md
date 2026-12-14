# The top quark and the neutrinos through the M2/M5 index

14 December 2026

These two calculations test the proposed exchange of the top and neutrino sectors in the [Dirac–Majorana working paper](../../related-papers/phys4_mtheory_duality.tex). A finite character identity would have to survive the inclusion of colour, charge and the mass operator.

| Study | Files | Scope |
| --- | --- | --- |
| Finite-rank characters | [PDF](characters/Top_neutrino_M2_M5.pdf) · [TeX](characters/Top_neutrino_M2_M5.tex) · [Reproduction](characters/README.md) | Removing the free multiplets leaves a graded triplet and dual triplet in the stated limit. The calculation identifies when the symmetric tensor needed for the Majorana contraction first has positive coefficient. |
| The D₇ reflection and the Pfaffian | [PDF](pfaffian/D7_Pfaffian.pdf) · [TeX](pfaffian/D7_Pfaffian.tex) · [Reproduction](pfaffian/README.md) | The single-adjoint Hessian obeys a sum rule. A separate background and a specified coupling yield two rank-twelve operators related by the reflection. The wrapped M2 calculation distinguishes the absolute grade from the grade relative to each parity sector. |

The [companion study](https://github.com/arivero/chatpublic/blob/91f9d3d65703e27df3e3a266c92340411985f81a/discussions/2026-12-14-top-neutrino-m2-m5/complementarity/top_neutrino_M2_M5.pdf) supplies the geometry used in the second paper. The [archive](https://github.com/arivero/chatpublic/tree/91f9d3d65703e27df3e3a266c92340411985f81a/discussions/2026-12-14-top-neutrino-m2-m5) includes all three studies and their checks.

## Physical interpretation

The finite construction uses an additional common 42-dimensional space. It gives the two 84-dimensional kernels under the stated assumptions. Each exceptional subspace has the same representation under a fixed colour subgroup of the common stabilizer. The exchange of a coloured Dirac field and neutral Majorana fields therefore still needs a mechanism relating the charge embeddings and transporting the mass deformation. These calculations leave the physical mass hypothesis open.

The scripts in both directories use Python 3.10 or later and its standard library. The recorded outputs allow direct comparison after running the checks. The index proposals used in the calculations are [Okazaki](https://arxiv.org/abs/2612.01663v1) and [Bullimore and Mouland](https://arxiv.org/abs/2612.04212).
