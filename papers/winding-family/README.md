# Reproduce the winding calculation

The [article](../WINDING-FAMILY.md) studies two different choices of interaction on the same [visible gauge circle](https://github.com/arivero/conneskk/blob/cfe1aff983af6d22b5e71cb74c6cc5f0936e1a39/results/issues/gauge-circle.md). Each program starts from the fixed quark inputs and the two charged-lepton endpoints. Neither reads a solution table or a middle-lepton mass. Both use the [bisector interval method](../bisector/README.md) with the degree-60 elimination and all four up-sign assignments.

Use C++17 and GMP with its C++ headers and library. Keep assertions enabled. From this directory run

```sh
c++ -O3 -std=c++17 reflection.cpp -lgmpxx -lgmp -o reflection
c++ -O3 -std=c++17 ranked.cpp -lgmpxx -lgmp -o ranked
./reflection > calculated-reflection.tsv
./ranked > calculated-ranked.tsv
cmp reflection.tsv calculated-reflection.tsv
cmp ranked.tsv calculated-ranked.tsv
```

The standard output is tab separated. The ID is the original central quark solution in increasing portal order. Codes 0 through 3 are $(+++),(-++),(+-+),(--+)$ in up, charm, top order. All remaining entries are **integer floors after multiplication by $10^{12}$**. An entry $n$ gives an enclosure $[n,n+1)\times10^{-12}$. The middle charged-lepton output in both tables is $10^6 y_{\rm mid}^{\rm MSSM}/\sqrt{901}$. The central inputs use the common running convention of [BISECTOR](../BISECTOR.md). The winding modulus ratio $\omega=b/a$ here is $e^\zeta$ in the circle paper, whose unitary twist is fixed to $-1$.

## Reflection model

[reflection.cpp](reflection.cpp) produces [48 rows](reflection.tsv). The columns after the sign code are the portal coefficient, top projector weight, exchange eigenvalue ratio $x$, middle lepton output, tau current magnitude, normalized lepton Gram, $\omega$, weak-to-colour link ratio $\rho$, winding coefficient $\eta$, static ratio $K_2/K_3$, sufficient bias margin $3-\sqrt\omega-1/\sqrt\omega$ and microscopic coupling magnitude at the stated projections. Every margin is positive.

The program also reports a sensitivity check on standard error. Multiplying the three down-quark entries by one factor $s\in[5930/6000,6070/6000]$ keeps them inside the input intervals. The normalized down ratios and the quark inverse do not change. The down norm scales by $s$, so $\omega$ scales by $1/s$ and the static ratio by $\sqrt s$. All branches still meet the sufficient bias condition. The 48 central ratios are distinct, but 51 pairs involving 41 IDs already overlap along this one allowed variation. For increasing integer floors $i,j$ of two ratios, $6070i^2>5930(j+1)^2$ certifies overlap and $6070(i+1)^2<5930j^2$ certifies separation. Each pair passes one check. The two branches may attain a common ratio at different input points. This test supplies neither a joint confidence level nor a full marginal enclosure.

## Rank-one alternative

[ranked.cpp](ranked.cpp) produces [39 admitted rows](ranked.tsv). The columns after the code are the portal coefficient, top projector weight, three down-axis probabilities, $\omega$ (labelled `r`), heavy colour-to-weak mass ratio $\alpha$, squared mixing parameter $t^2$, middle lepton output, static ratio $K_2/K_3$, $\eta$ and the Frobenius norm of the raw down tensor with the light Higgs projection included at $\chi=1/5$.

For each of 48 quark solutions the code isolates four positive quartic roots. Of the 192 candidates, 96 have the required ordering and all 96 have positive $t^2$. The short sufficient bias test fails for all 96. Comparing the three trace minima directly leaves 18 rows below $\omega=1$ and 21 above. Only these 39 rows are printed. The ordering, mixing and bias counts are reported on standard error. The two models have different light Higgs assignments and their rows must be interpreted separately.
