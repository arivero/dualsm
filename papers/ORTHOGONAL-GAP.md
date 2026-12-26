# Can partial SU(5) breaking isolate three scalar families?

**A conditional construction for [DualSM #25](https://github.com/arivero/dualsm/issues/25), 26 December 2026** · [Exact counts and generator test](../scripts/orthogonal_gap.py) · [PDF](ORTHOGONAL-GAP.pdf)

Assume that 31 massless Weyl vectors of a confining orthogonal group form the symmetric condensate of the [orthogonal model, section 6](https://github.com/arivero/chatpublic/blob/c1d6d38f1f7df5f9cb05c3a4e70e592d3c389ffa/discussions/2026-12-24-freezing-pairing-field/fifteen-and-one.md#6-a-force-for-the-twin). At weak gauging, a finite mass for the broken gauge bosons is compatible with a gap. A sufficient condition uses just the area and height of a Euclidean current correlation. Two relations among the five target masses survive unequal exchange strengths. All five masses together can still fail to tell us which side of the gap a neutral state occupies.

The existence of this condensate, the current correlation in the 31-flavour theory and the physical size of higher corrections are open. Three copies enter the construction. Deriving three chiral families is [a different question](https://github.com/arivero/dualsm/issues/26).

## 1. Which representation receives which mass?

For the flavour vector take three fives, three conjugate fives and one real neutral label. The Goldstone representation is the symmetric square with its trace removed, of real dimension $31\cdot32/2-1=495$. Two fives give a 15 symmetric in the copies (six choices) or a 10 antisymmetric in them (three choices). Crossing a five with a conjugate gives nine copies of $1+24$. Pairs with the extra label give three fives and their conjugates. The square of the extra label and the trace subtraction cancel in the character.

Use the leading gauge mass operator on this representation. For an SM component of a multiplet $R$, put $H=3Y^2/5$, $J=C_5(R)-C_3-C_2-H$ and write
$$
 m^2/C = c C_3+w C_2+y H + x J,\qquad C>0 .
$$
Here $c,w,y$ are the strengths of colour, weak and normalized hypercharge exchange in common units. The twelve broken generators have one strength $x$. This follows by expanding the alignment energy to quadratic order. For an unbroken gauged generator the fluctuation transforms as $\phi\mapsto T\phi+\phi T^T$. The squared norm of this action summed over a complete orthonormal basis gives the Casimir. Subtract the unbroken basis to obtain $J$. We assume no other explicit breaking. The vacuum preserves the gauged group before its separate breaking by the external sector.

| Sector | Label | Real modes | $C_3$ | $C_2$ | $H$ | $J$ |
|---|---|---:|---:|---:|---:|---:|
| 5 | $D$ | 18 | 4/3 | 0 | 1/15 | 1 |
| 5 | $L$ | 12 | 0 | 3/4 | 3/20 | 3/2 |
| 10 | $Q$ | 36 | 4/3 | 3/4 | 1/60 | 3/2 |
| 10 | $U$ | 18 | 4/3 | 0 | 4/15 | 2 |
| 10 | $E$ | 6 | 0 | 0 | 3/5 | 3 |
| 15 | sextet | 72 | 10/3 | 0 | 4/15 | 2 |
| 15 | $Q_{15}$ | 72 | 4/3 | 3/4 | 1/60 | 7/2 |
| 15 | triplet | 36 | 0 | 2 | 3/5 | 3 |
| 24 | octet | 72 | 3 | 0 | 0 | 2 |
| 24 | weak triplet | 27 | 0 | 2 | 0 | 3 |
| 24 | mixed doublets | 108 | 4/3 | 3/4 | 5/12 | 5/2 |
| 24 | SM singlet $N$ | 9 | 0 | 0 | 0 | 5 |
| 1 | genuine singlets | 9 | 0 | 0 | 0 | 0 |

Counts include conjugates. The nine genuine singlets have zero gauge mass at this order. A gap above the 90 target modes leaves these nine below it as well.

For $c=w=y=1,\ x=t$ between zero and one, the largest target is $Q$ at $21/10+3t/2$. The lightest additional SM nonsinglet is the weak triplet of the 24. Including its neutral partner multiplet makes $N$ the lightest unwanted component. The comparisons are affine, so checking both endpoints suffices. The two margins in units of $C$ are
$$
 G_{\rm charged}=3t/2-1/10,\qquad G_{\rm full}=7t/2-21/10 .
$$
At $t=1/15$ the 27 triplet modes touch the 36 $Q$ modes. At $t=3/5$ the nine $N$ modes touch those 36. A strict gap requires exceeding the relevant threshold. At zero breaking of the exchange strength ($t=1$), the three components of the 10 tie and the entire 24 ties.

## 2. A condition on a current measurement

Let $s=Q_{\rm Euclidean}^2$ and let $W(s)$ be the sign-adjusted $s\Pi_{LR}(s)$ of the ungauged strong sector. Use the difference between aligned and broken currents, with sign chosen to give positive gauge masses. Assume a conserved-current representation, a nonnegative integrable $W$ of finite nonzero essential supremum, and a vector mass $M_X$ generated externally without further couplings to the constituents. Positivity here concerns a Euclidean function. The vector minus axial spectral density may change sign.

The massless transverse propagator contracts the transverse current tensor to a constant times $\Pi_{LR}$. The radial measure contributes $s\,ds$. A massive transverse propagator replaces $1/s$ by $1/(s+M_X^2)$, with the longitudinal term removed by current conservation. The broken weight at equal couplings is therefore
$$
 t=\frac{\int_0^\infty W(s)s/(s+M_X^2)\,ds}{\int_0^\infty W(s)\,ds}.
$$
For split couplings take $x=c_Xt$, with any momentum dependence included in the weighted integrals or explicitly bounded. This calculation assumes a common current function at zeroth order in weak gauging. Independent hard symmetry-breaking terms would need their own coefficients.

Define a squared scale $\Lambda_J^2=\int W/\|W\|_\infty$ and $u=M_X^2/\Lambda_J^2$. There is a sharp bound for this information alone,
$$
 t\ \ge\ 1-u\log(1+1/u).
$$
Indeed, the normalized density is at most $1/\Lambda_J^2$. Pack all its weight into $[0,\Lambda_J^2]$ at that height. Since the kernel is increasing, moving any of that weight to the right can only raise the integral. The rectangular density attains the bound in this class. It need not occur in a gauge theory. This avoids an expansion in moments that may diverge in the ultraviolet.

### A finite hierarchy with room for corrections

Take $M_X^2\le\Lambda_J^2/10$. Then $t\ge1-\log(11)/10>19/25$. Allow each of $c,w,y,c_X$ to range independently from $19/20$ to $21/20$. Thus $361/500\le x\le21/20$. Minimizing each unwanted row minus each target row over the sixteen corners gives the exact worst margin of this enlarged box,
$$
 G_{\rm full}\ \ge\ 161/500.
$$
It occurs between $N$ and $Q$, with $c=w=y=21/20$ and $x=361/500$. A Hermitian correction to the squared-mass matrix of operator norm at most $C/10$ leaves at least $61C/500$ of separation by the eigenvalue perturbation bound. This controls the dimension of the low band in a stable vacuum. States with the same charges can mix.

There is a parametric regime for this estimate. Keep the ungauged dynamics and $M_X/\Lambda_J$ fixed and reduce the common weak coupling $g$, raising the external breaking expectation value like $M_X/g$. Take an external sector coupled only through gauge exchange, with no unsuppressed additional breaking, and a weak expansion with remainder $o(g^2)$ in operator norm. Then $C$ scales as $g^2$, the relative correction tends to zero and the margin is positive at sufficiently small nonzero coupling. This does not certify the error budget at measured couplings. Neither $\Lambda_J$ nor a vector meson pole mass can be substituted for the other without a measurement.

## 3. Two predictions and a measurement that resolves the ambiguity

Write each capital letter for a squared mass in common units. The five target rows have rank three. Two independent relations follow for arbitrary strengths,
$$
 U=2D+L-Q,\qquad E=3(D+L-Q).
$$
The $D,L,Q$ minor in the first three columns is nonzero. A direct action of the 24 fundamental generators on symmetric 31 by 31 tensors at $(1.02,0.97,0.99,0.82)$ gives $(D,L,Q)=(2.246,2.106,3.334)$. The two predictions are $(3.264,3.054)$. Both agree with the separate generator calculation to $10^{-12}$. This is an internal test of two relations with no experimental identification.

There is an exact freedom invisible to every target,
$$
 (c,w,y,x)=(1,1,1,3/5)+h(-1/2,-1,-5,1).
$$
At $h=-1/20$ the full margin is $-1/4$. At $h=+1/20$ it is $+1/4$. Every exchange coefficient is positive in both cases. This ambiguity applies when the four strengths are independently unknown. Additional gauge data could restrict the line.

One more splitting removes it. Since the two quark doublets have identical SM charges,
$$
 Q_{15}-Q=2x,\qquad N=5x=\tfrac52(Q_{15}-Q).
$$
The doublet splitting determines the neutral level even when the three SM exchange strengths differ. In the generator test $Q_{15}=4.974$ and $N=4.100$. At higher orders the two doublet sectors must be identified by their source overlaps, and any additional mass operators controlled.

## 4. Colour and the missing microscopic test

Use $d\alpha^{-1}/d\log\mu=b_0/(2\pi)$. Below the broken vectors a window containing just the target scalars in addition to the SM gives $\Delta b_3=-2$. All 495 real modes together have colour index 99 and give $\Delta b_3=-99/6$ if active in a colour-only window. Above the binding and vector thresholds use the constituents with the unified gauge fields. There are $3N_c$ Dirac fives, so gauge fields and these fermions alone give $b_5=55/3-2N_c$. At $N_c=10$ this is $-5/3$. Ordinary families and the breaking sector cost extra. These are separate effective descriptions. There is no extrapolation of a colour-only theory through the unified regime. For the confining $SO(N_c)$ itself the one-loop coefficient is $[11(N_c-2)-62]/3$. Its positivity does not establish condensation.

The decisive next measurement is the area and height of the ungauged current function, or directly its massive integral. An observed failure of the sufficient height bound leaves the integral test available. A measurement of the two doublets and the neutral level would test the single broken-generator coefficient independently.

## Evidence and scope

The exchange kernel is established. See [Knecht, Peris and de Rafael (15)](https://arxiv.org/pdf/hep-ph/9809594#page=3) for massive exchange, [Golterman and Shamir (3.1)–(3.4)](https://arxiv.org/pdf/1502.00390#page=6) for the real-representation construction, and [Ayyar et al. (1.2)–(1.4)](https://arxiv.org/pdf/1903.02535#page=2) for the current measurement. The positivity assumption follows the vectorlike setting of [Witten](https://doi.org/10.1103/PhysRevLett.51.2351). No measurement of this 31-flavour current was found in the targeted search.

The two equal-coupling thresholds were proposed in the issue. The conditional margin with split couplings and the test separating identical target spectra are the results of this calculation. They leave the status of the generation mechanism unchanged. Run the checks with `python3 scripts/orthogonal_gap.py` from the repository root.
