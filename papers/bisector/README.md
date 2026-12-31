# Reproduce the bisector calculation

The [paper](../BISECTOR.md) fixes the real up symmetry, the common vertex and the running convention. Both programs use C++17 and GMP with its C++ headers and library. Run these commands in this directory with assertions enabled.

```sh
c++ -O3 -std=c++17 certify.cpp -lgmpxx -lgmp -o certify
./certify 96 > full.tsv
./certify 60 > reduced.tsv
cmp reference.tsv full.tsv
cmp reference.tsv reduced.tsv
```

## Central solutions

[certify.cpp](certify.cpp) reads no solution file. Each run starts with the six quark coefficients and four CKM coordinates. It reports six negative and six positive real roots in each signed up class. The electron and tau enter only after reconstructing the quark solutions.

* Mode 96 uses the raw cubic and quartic in the rephasing variable. It divides their resultant by $(y_1 y_2 y_3)^8\prod_i(t-2t_i)^6$. The resulting sextic is $D^8\mathcal D/64$, where $D=\det X$ and $\mathcal D$ is the determinant in the paper.
* Mode 60 evaluates $\mathcal D$ directly at the interpolation nodes. It removes $a^{12}b^6$ from the outer resultant before interpolation. Both factors are strictly positive for real $\delta$. This route uses 61 samples instead of 97.

The two computations share the input arithmetic, simplex interpolation, cubic norm, root isolation and reconstruction. The interval endpoints are integers in units of $2^{-2048}$. The code checks Bernstein signs on both real half-axes, isolates each simple root, recovers both common linear factors, selects the measured complex cycle sign and checks the pulled-back up matrix and positive real down Gram. The paper supplies the boundary argument and the uniqueness proof for the lepton endpoint. The code brackets that endpoint on $[0,0.1]$ and checks signs on either side of each largest Gram root above half the trace.

[reference.tsv](reference.tsv) is sorted by increasing portal coefficient. Codes 0 through 3 are $(+++),(-++),(+-+),(--+)$ in up, charm, top order. All columns after the ID and code are **integer floors after multiplication by $10^{12}$**. An entry $n$ gives $[n,n+1)\times10^{-12}$, including for negative numbers. The columns give the portal coefficient, $t$, $\lambda$, the neutral current probability for the top, the smallest to largest exchange eigenvalue ratio $x$, the middle running coefficient $Y=10^6 y_{\rm mid}\cos\beta_{\rm MSSM}$, the normalized tau current magnitude and the completed Higgs Gram invariant.

## Sampled input shifts

```sh
c++ -O3 -std=c++17 sensitivity.cpp -lgmpxx -lgmp -o sensitivity
./sensitivity < reference.tsv > shifts.tsv 2> gradients.txt
```

[sensitivity.cpp](sensitivity.cpp) follows the central branches numerically. It uses 256-bit GMP floating arithmetic for the quark equations and a long-double spectral projection after conversion through double. It checks the original cycle equations at the continued points. These samples give no global count away from the centre and no joint confidence region.

Axes 1 through 12 are $u,c,t,d,s,b,\theta_{12},\theta_{23},\theta_{13},\delta_{\rm CKM},e,\tau$. Each uses 20 steps in each direction out to the quoted marginal error. Axis 0 takes 40 steps in both directions along the signs of the local gradient of $Y$ in marginal units. The gradient file gives ID, central $Y$, sums of absolute first-order shifts in $Y$ and $\delta$, and the 12 signs from symmetric differences at $10^{-4}$ of each marginal error. The shifts file prints ordinary decimal values. Its scale column multiplies the indicated signed direction. No middle-lepton measurement enters either program.

## Messenger couplings

The optional `couplings` argument reports the coupling bounds in the paper. Keep assertions enabled.

~~~sh
./certify 60 couplings > envelope.tsv
cmp couplings.tsv envelope.tsv
~~~

[The additional cells](couplings.tsv) use the same integer floors and scale as the central table. After the ID and portal coefficient they enclose the six-pair up strength, lower and upper bounds on the down strength, the lepton strength, the minimum up strength in the neutral class, and the magnitude of the real contraction coefficient. Restore the light mixing and Higgs factors as in the paper before comparing microscopic couplings.

## Current windows with the muon included

[The two-window calculation](../TWO-WINDOWS.md) uses [window.cpp](window.cpp) and [window.txt](window.txt) for the full marginal box. Run from this directory with assertions enabled.

~~~sh
g++ -std=c++17 -O3 window.cpp -lgmpxx -lgmp -o /tmp/dualsm-window
/tmp/dualsm-window > /tmp/dualsm-window.txt
cmp window.txt /tmp/dualsm-window.txt
~~~
