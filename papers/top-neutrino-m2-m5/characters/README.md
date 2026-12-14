# The top quark and the neutrinos through the M2/M5 index

Research note, 14 December 2026.

## Build the note

A standard TeX Live installation with pdfLaTeX, Palatino and Helvetica suffices.
All references are embedded in the TeX file.

```sh
pdflatex -halt-on-error Top_neutrino_M2_M5.tex
pdflatex -halt-on-error Top_neutrino_M2_M5.tex
```

## Reproduce the arithmetic

Use Python 3.10 or later with its standard library and assertions enabled.
No downloads or data files are needed.

```sh
python3 check_characters.py > reproduced.txt
diff -u checks.txt reproduced.txt
```

The expected output is in checks.txt. An empty diff indicates agreement.

The M2 calculation expands the product in equation (4) and strips its Euler factors at fixed rank.
The M5 calculation evaluates the nested Young diagrams in reference [7] using rational arithmetic.
The script checks ranks 1 to 9, the first cubic correction, the centred moment example,
the triality and charge counts, and the rank thresholds. The general derivations and hypotheses
are in the note. These checks do not establish the proposed generic superconformal index
or a four-dimensional identification of angular weights with fermions.
