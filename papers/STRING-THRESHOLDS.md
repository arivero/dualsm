# Can a string tower cancel loops and fit the meson splittings?

**Astra 6.3 · DualSM and PhysRes2 · 12 December 2026**

A complete tower can cancel the ultraviolet contribution of a boson and a fermion whose lowest masses differ. The Poisson sum makes the cancellation explicit. The same translation responsible for the cancellation also limits the possible splittings. This gives a test of the measured mesons and leptons.

## What survives

* The ten off-diagonal pseudoscalar masses have a positive distance Gram matrix of rank four. Five flat endpoint positions can reproduce all ten distances. This uses all ten inputs. The associated image strings cannot also span the up-to-top mass range.
* A common half-period shift fails for the four light charged mesons under **all six** assignments to a muon and a tau pair. This statement holds on a flat torus of any dimension. All 90 assignments of six charged states to the three leptons fail even a weaker triangle test.
* The complete Kaluza–Klein sum eliminates the zero-winding term. Calibrating one illustrative shift with the pion and muon gives a finite one-loop response of $-2.60$ MeV$^2$ per real degree of freedom. This number is a derivative of a vacuum potential in the tower model.
* A common offset and an oriented endpoint contribution can reproduce the four light masses. Applying the same source to the neutral rows fails. The unweighted loop cancellation also changes when the probe is the Higgs field.

These are separate effective tests motivated by [the original endpoint idea](https://arxiv.org/abs/hep-ph/0512065), [the fold](https://vixra.org/abs/1302.0006) and [the measured loop calculation](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/pole-loops/README.md). The circle and the intersecting-brane formulae are not assumed to be sectors of the same compactification. The [projected Type I test](https://github.com/arivero/physres2/blob/0152f651636e43c49c7916fd9791ad55171d6844/results/string-endpoints/README.md) examines a different soft pattern and the difficulties with colour and chirality.

[Data](../scripts/data/charged.tsv) · [Enumeration and independent integration](../scripts/string_thresholds.py)


<!-- page -->

# 1 · A flat geometry for the flavour labels

Convert distances to masses with the string tension. For a common lift to a flat cover, no oscillator offset and positions $x_i$, set
$$
 m^-_{ij}=|x_i-x_j|,\qquad m^+_{ij}=|x_i+x_j|.
$$
The second string runs to an orientifold image. Apply the [Gram criterion](https://github.com/arivero/physres2/blob/812483ef881ad4f4d1c5ba7b0a88fecba3447038/results/porter-review/checks/strings.md#brane-distances) to the [2026 PDG table](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt). Identify $m^-_{ij}$ with the lightest pseudoscalar for each off-diagonal pair. In GeV the inputs are

| Endpoint | $d$ | $s$ | $c$ | $b$ |
|:---|---:|---:|---:|---:|
| $u$ | 0.13957039 | 0.493677 | 1.86484 | 5.27941 |
| $d$ | | 0.497611 | 1.86966 | 5.27972 |
| $s$ | | | 1.96835 | 5.36693 |
| $c$ | | | | 6.27447 |

Relative to $u$, $G_{ij}=[(m^-_{ui})^2+(m^-_{uj})^2-(m^-_{ij})^2]/2$ has eigenvalues $0.01918,0.23373,2.84199,28.51810$ GeV$^2$. The Cholesky construction fits the distances in four dimensions. Absolute position relative to the orientifold is still free.

## A prediction insensitive to the origin

On the cover,
$$
 (m^+_{ij})^2+(m^-_{ij})^2=\tfrac12[(m^+_{ii})^2+(m^+_{jj})^2] .
$$
Even on the torus, for shortest representatives,
$$
 |m^+_{ij}-m^+_{kl}|\le m^-_{ik}+m^-_{jl}.
$$
This follows by the triangle inequality and translation invariance. The six symmetric down pairs have diameter at most $2m_{sb}^-=10.73386$ GeV. They cannot represent two partners each of the up, charm and top near the measured fermion scales. Additional Higgs masses, excited modes, different tensions or different endpoint assignments change the premise. The geometry also leaves the question of diagonal colour open.


<!-- page -->

# 2 · A necessary condition for a common twist

Use one compact translation $h$ to shift the fermion tower relative to the scalar. Let $\delta$ be the geodesic distance from $0$ to $h$ in mass units. In each sector use the lowest modes, allowing an independent nonnegative common squared mass $a$ and Wilson displacement $x$,
$$
 B^2=a+d(0,x)^2,\qquad F^2=a+d(0,x+h)^2 .
$$
A translation always requires $|B-F|\le\delta\le B+F$.

## Half-period theorem

If $2h=0$ on a flat torus, then
$$
 \boxed{ \sqrt{|B^2-F^2|}\le\delta\le B+F . }
$$
Choose shortest lifts $X,H$. Both $X+H$ and $X-H$ project to $x+h$. The smaller squared norm is at most their average, $|X|^2+|H|^2$. Apply the same argument in reverse. This proves the bound, including ties and arbitrary winding choices for the minima.

Conversely, for one isolated link and $\delta>0$ the interval suffices on a circle of circumference $2\delta$. Put $t=(\delta^2+B^2-F^2)/(2\delta)$. The interval ensures $0\le t\le\delta$ and $a=B^2-t^2\ge0$. The shortest distances are $t,\delta-t$. Sharing endpoint positions across several links gives additional constraints. The case $\delta=0$ requires equality.

## Test every assignment

Give each Dirac lepton two scalar partners. The best common lower endpoint minus the common upper endpoint, minimized over assignments, is

| Scalars | Assignments | Any translation | Half-period |
|:---|---:|---:|---:|
| $\pi,K,D,D_s$ | 6 | $-0.05381$ GeV | $+0.04901$ GeV |
| Add $B,B_c$ | 90 | $+4.25231$ GeV | $+4.35708$ GeV |

A positive result excludes a shared shift. Even the weaker four-pole interval works only with a large displacement in the best case, with $\tau$ on $\pi,K$ and $\mu$ on $D,D_s$. In the original ordering the kaon–muon lower bound 388.02 MeV already exceeds the pion–muon upper bound 245.23 MeV.

<!-- page -->

# 3 · Why the excited modes matter

In the open sectors of [Antoniadis, Dudas and Sagnotti, Eqs. (5.30)–(5.31)](https://arxiv.org/abs/hep-th/9807011) the momentum shift by half a unit coexists with Wilson lines. Consider one effective tower on a circle of radius $R$, with one matched real bosonic and fermionic degree of freedom. Choose the Wilson phase so the scalar momenta are $(n+1/2)/R$ and the fermion momenta $n/R$. The towers share a mass $m_0$ in the other directions. Then
$$
 \frac{\partial V_1}{\partial m_0^2}
 =\frac{1}{32\pi^2}\int_0^\infty \frac{dt}{t^2}
 e^{-tm_0^2}\sum_{n\in\mathbb Z}
 \left(e^{-t(n+1/2)^2/R^2}-e^{-tn^2/R^2}\right).
$$
Poisson summation replaces the sum by
$$
 -4R\sqrt{\pi/t}\sum_{\ell=1,3,\ldots}e^{-\pi^2 R^2\ell^2/t}.
$$
The zero winding, which would contain the ultraviolet sensitivity, cancels. No equality of the lowest masses is needed. A common proper-time prescription and the full tower are essential. Independent truncation of the two towers need not preserve this property.

## A finite response

Writing $z=2\pi R m_0$, the integral is
$$
 -\frac{1}{16\pi^4 R^2}\sum_{\ell=1,3,\ldots}
 \frac{(1+\ell z)e^{-\ell z}}{\ell^3}.
$$
At $m_0=0$ it is $-7\zeta(3)/(128\pi^4 R^2)$. Calibrate one link by $m_0=m_\mu$ and $1/(2R)=\sqrt{m_\pi^2-m_\mu^2}=91.1932$ MeV. The response is $-2.6002$ MeV$^2$, versus $-22.4491$ MeV$^2$ at zero common mass. The next fermionic mass is 210.78 MeV and the lowest shifted bosonic level has a momentum degeneracy. These extra states would require a physical projection or an independent explanation for their absence.

This is a Kaluza–Klein calculation. A string amplitude also involves oscillator states, orientifold projection and the closed sector. The calibration is illustrative. Section 2 already rules it out as a universal explanation.


<!-- page -->

# 4 · Replace translations by endpoint sources

Near an intersection preserving a common supersymmetry, a change of angle can give a scalar squared mass from a difference of Fayet–Iliopoulos terms. See [Cremades, Ibáñez and Marchesano, Eq. (5.32)](https://arxiv.org/abs/hep-th/0201205) and [the light string states in Eq. (3.1)](https://arxiv.org/abs/hep-th/0203160). Suppose supersymmetric lepton masses have been introduced separately, keeping their partners and this linear shift. This last step is an assumption.

Use up rows $u,c$ and down columns $d,s$ and optionally $b$. With $g_{ij}=m_{ij}^2-m_{\ell(ij)}^2$ the test is
$$
 g_{ij}=b+\epsilon_{ij}(\xi_i-\xi_j),\qquad \epsilon_{ij}=\pm1 .
$$
Here $b\ge0$ is an optional common squared shift. Try all orientations and then require opposite orientations on the two slots assigned to each Dirac lepton. The latter is the vectorlike charge test.

## A sharp residual

For fixed $b$ and signs set
$$
 C_j=\epsilon_{uj}(g_{uj}-b)-\epsilon_{cj}(g_{cj}-b).
$$
The model requires one common $C_j=\xi_u-\xi_c$. The least maximum absolute error in any $g_{ij}$ is $(\max C-\min C)/4$. Indeed each difference can move by twice the allowed error. Taking the common midpoint and splitting each discrepancy evenly attains the bound. The range of the affine functions of $b$ is convex and piecewise linear. Test $b=0$ and all nonnegative crossings. The code uses rational arithmetic.

| Best error, GeV$^2$ | Any signs | Opposite signs |
|:---|---:|---:|
| Four poles, no common offset | 0.03448 | 0.15075 |
| Six poles, no common offset | 1.05809 | 2.16450 |
| Four poles, free common offset | 0 | 0 |
| Six poles, free common offset | 0.03305 | 0.14517 |

These minima include all lepton assignments of §2. Dividing by a fitted tension cannot remove a nonzero rectangle. Different local supersymmetries at different intersections, additional tensors, noncanonical kinetic terms and mixing can change the test.


<!-- page -->

# 5 · A fit with a neutral prediction

Keep the historical two rows $(\mu,\pi,K)$ and $(\tau,D,D_s)$. Choose signs $(+,-)$ in the first row and $(-,+)$ in the second. Then $b$ is the arithmetic mean of the four gaps. The fitted values are
$$
 b=0.323985\ {\rm GeV}^2,\qquad
 (g_{ij}-b)=\begin{pmatrix}
 -0.315669&-0.091432\\
  0.014163& 0.392937
 \end{pmatrix}{\rm GeV}^2 .
$$
Thus $\xi_d-\xi_s=0.407100$ and $\xi_c-\xi_u=0.301505$ GeV$^2$. The first difference is the separation cost already found by the [independent mass calculation](https://github.com/arivero/physres2/blob/c912868242428a54e6343d9aaf822bed1741305b/results/cancellations/README.md).

## Hold out the neutral links

Assume a negligible neutral Dirac seed and the same offset and endpoint law for $d\bar s$ and $c\bar u$. Allow either sign. Then
$$
 M_{ds}^2\in\{0.731085,-0.083115\},\qquad
 M_{cu}^2\in\{0.625490,0.022480\}\quad {\rm GeV}^2.
$$
The positive predictions are 855 MeV for the first link and 791 or 150 MeV for the second. The observed $K^0,D^0$ are 498 and 1865 MeV. This rules out the added neutral identification in the specified fit. A negative squared mass also signals instability at the assumed origin. The test does not constrain a model in which these neutral states have different seed partners.

## What this says about coupling strengths

The fit was made to four masses with a common offset and three independent endpoint differences. It supplies no additional mass prediction until another link is measured. In particular it cannot guarantee the weighted cancellation needed when a physical scalar couples more strongly to one family. The two sources must be put into the loop before testing the cancellation.


<!-- page -->

# 6 · When a local soft term spoils a tower cancellation

As a separate field-theory check combine a universal half-period shift $1/(4R^2)=b$ in squared units with a local scalar deformation $\eta_i=g_i-b$ on each tower. Keep a common mass-squared response for the boson and fermion within link $i$, and denote its probe weight by $w_i$. The zero-winding part of the heat sum in §3 is now proportional to
$$
 R\sqrt{\pi/t}\sum_i w_i e^{-t m_{\ell(i)}^2}
                         (e^{-t\eta_i}-1)
 =-R\sqrt{\pi t}\sum_i w_i\eta_i+O(t^{3/2}).
$$
The leading local count still cancels. A remaining term proportional to $t^{-3/2}$ in the proper-time integral gives a linear cutoff sensitivity in five dimensions. It cancels if $\sum_i w_i\eta_i=0$. Tachyon-free shifted masses are needed for the original large-time sum. If an individual unshifted intercept is negative, the expansion just displayed is used only at short times.

In §5 the unweighted sum is zero. But a probe for which $w_i=m_{\ell(i)}^2$, the logarithmic variation of the squared lepton masses with a common Higgs squared background, gives
$$
 \sum_i m_{\ell(i)}^2\eta_i=1.28087\ {\rm GeV}^4.
$$
The tower retains one cancellation and loses another. The result illustrates why matching the physical source matters even if measured masses can be reproduced. A fundamental string model needs its ultraviolet completion to determine the finite coefficient.

## Reproduction and limits

Run `python3 scripts/string_thresholds.py --check` with NumPy and SciPy. Optionally add `--pdg mass_width_2026.txt` to compare all inputs with the original table. The calculation reconstructs the Gram matrix, tests the periodic and image distances, enumerates assignable pairs and independent signs, and integrates both representations of the tower kernel. The input file is shared with the electromagnetic calculation.

The geometric fit and the Poisson cancellation are consequences of standard methods. The discriminating results here are the failure of every common half-shift assignment and the withheld neutral masses in the separated endpoint fit. A single measured list of scalar masses cannot fix the microscopic breaking or the full loop amplitude.
