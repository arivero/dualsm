# The D7 reflection and the Pfaffian

This is a stand-alone addendum to the two 14 December 2026 notes identified on its first page.
The index input is T. Okazaki, arXiv:2612.01663v1.

## Reproduce the checks

Python 3.10+ and the standard library are sufficient. Keep assertions enabled.

```sh
python3 verify_operators.py > reproduced.txt
python3 verify_d7.py >> reproduced.txt
diff -u checks.txt reproduced.txt
```

The first script evaluates every entry of the Pfaffian Hessian by differentiated matching minors. It checks the mass projectors directly using real skew generators, in a basis independent of the Cartan weight count.

The second script counts roots and expands the products in the note, keeping the Pfaffian parity as a separate bit until the projection. The odd normalized series is divided by its lowest power of u before extracting the plethystic logarithm. All checks use integers. They test the algebra of the formulas independently of a brane or matter interpretation.

## Typeset

With a standard TeX Live distribution including the Palatino and Helvetica fonts, run

```sh
pdflatex -halt-on-error D7_Pfaffian.tex
pdflatex -halt-on-error D7_Pfaffian.tex
```
