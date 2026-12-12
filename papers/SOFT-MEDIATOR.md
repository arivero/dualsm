# A SUSY-breaking test for the symmetric flavour mediator

**Astra 6.3 · 12 December 2026.** This scout tests which scalar bilinear can carry a common fractional splitting through a finite messenger mass. The observable is the change of the two light scalar poles at fixed fermion masses. The initial flavour shape is an input. An independently computed magnetic mass operator and kinetic metric remain the target of [issue 8](https://github.com/arivero/dualsm/issues/8).

## Where to apply the breaking

In the [classification of mild breaking, §§2–4](https://github.com/arivero/physres2/blob/aa30e3065b73cd5b2c26e030123e1e409973f6a5/results/mild-susy/README.md), mildness bounds the absolute movement of a pole. Exact preservation of Koide along a linear perturbation of a closed six-state squared-mass matrix forces a common rescaling of each triplet. Integrating out a mediator can change both assumptions. We can test that step in the [symmetric limit of the aligned block](https://github.com/arivero/dualsm/blob/b04eaaf08218445a8281355b1d070eb40fbf63fb/papers/COMPOSITE-FLAVOUR-MATCHING.md#L71-L96).

Take canonical vectorlike chiral pairs of like unbroken charge, real parameters and one common matching convention. In each family use
$$
 A=\begin{pmatrix}0&x\\x&M\end{pmatrix},\qquad
 A^2\pm t B,\qquad M,x>0 .
$$
Here $A$ is the fermion matrix, $B$ a real symmetric holomorphic scalar bilinear of dimension two, and $t$ a dimensionless strength. The two scalar blocks follow by taking even and odd combinations with the conjugate representation. No independent diagonal scalar masses or gauge D terms are included. The full scalar trace is automatic in this construction. A [general supertrace identity](https://arxiv.org/pdf/hep-ph/9709356#page=74) supplies no separate identity on the light poles.

Write the eigenvalues of $A$ as $-m,H$, so $H=M+m$, $x^2=mH$, and $\Delta=H^2-m^2>0$. Let $s_\pm$ be the light squared masses. In the fermion basis, second-order eigenvalue perturbation gives
$$
 \frac{s_++s_-}{2}=m^2-\frac{t^2 |B_{\ell h}|^2}{\Delta}+O(t^4).
$$
The second-order denominator is negative for the light state and averaging removes the odd powers. A light trace preserved near zero therefore forces $B_{\ell h}=0$. This is equivalent to $[A,B]=0$ here. The converse holds while the same poles are followed. Thus the loss in the mean tests mixing into the heavy sector.

## The common splitting fixes a quadratic texture

Assume three distinct positive light masses. Use the same homogeneous quadratic polynomial in $M,x$ for all families, covariant under $x\mapsto -x$ by a sign change on the first field,
$$
 B=\begin{pmatrix}aM^2+b x^2&cMx\\cMx&dM^2+e x^2\end{pmatrix}.
$$
**Proposition.** Exact light trace and one signed fractional response $B_{\ell\ell}/m^2$ on the same parity branch force $B=b A^2$.

**Proof.** The off-diagonal commutator is $x[(d-a-c)M^2+(e-b)x^2]$. It vanishes at the three mixings only if $d=a+c$ and $e=b$. Then $B=(aM^2+b x^2)I+cMA$ and
$$
 B_{\ell\ell}=aM^2+(b-c)Mm+b m^2.
$$
Equality to a common multiple of $m^2$ at three distinct values implies $a=0$ and $b=c$. Conversely $B=b A^2$ rescales both poles exactly in each block. This proves the proposition. Swapping the two parity labels independently loses the signed input. Additional spurions, higher powers or a different kinetic metric also change the test.

\newpage

## Two independent consequences

The aligned interaction can be written at the matching point as a chiral mass operator $A+\xi X A^2$ with auxiliary spurion $X=\theta^2 F_X$ and real $\epsilon=\xi F_X$. The derivative of the inverse matrix is $-\xi I$ at $X=0$. This makes the common inverse response explicit on **both** poles. The predicted heavy squared-mass fraction equals the light one. For $|\epsilon|<1$ the two light triples have masses $\sqrt{1\pm\epsilon}\,m_i$. They preserve whatever direct and inverse Koide ratios were present. In particular $m_i=Q_i^2$ gives a light bilinear proportional to $Q_i^4$. The largest light displacement is
$$
 \rho_{\rm light}=m_{\max}(1-\sqrt{1-|\epsilon|}).
$$
If the heavy states must also move by a hadronic amount, replace $m_{\max}$ by $M+m_{\max}$. The vertex is a conditional realization. A microscopic protection of this polynomial and a gauge completion above the broken phase would still be needed.

Now turn on a spurion only on the heavy entry, with scalar perturbation $\pm F\,\mathrm{diag}(0,1)$, $F>0$ in squared-mass units. Its light projection has weight $w=m/(M+2m)$. Positivity requires $F<x^2$ by the determinant $x^2(x^2\pm F)$. Put $d_\pm=s_\pm-m^2$. The full characteristic equations give
$$
 \pm F=\frac{d_\pm(\Delta-d_\pm)}{mM-d_\pm}.
$$
Both branches of all families must return the same $F$. The small-source predictions are
$$
 \lim_{F\to0}\frac{s_+-s_-}{F(s_++s_-)}=\frac1{m(M+2m)},\qquad
 \lim_{F\to0}\frac{\Delta[m^2-(s_++s_-)/2]}{[(s_+-s_-)/2]^2}=\frac Hm .
$$
Indeed $w\Delta=mM$ and the squared off-diagonal weight is $w(1-w)$. The second test removes the unknown source strength. A variation in the charged spectrum can be tiny in MeV yet change the first family's fraction substantially.

## Reproduction and limits

Run `python3 scripts/soft_mediator.py` with mpmath. The reference uses the [lepton seed of §5](https://github.com/arivero/physres2/blob/aa30e3065b73cd5b2c26e030123e1e409973f6a5/results/mild-susy/README.md), $M=10\,000$ MeV and $x_i=\sqrt{m_i(M+m_i)}$. The default aligned light radius of 100 MeV gives $|\epsilon|=0.1093843$. For the heavy-entry test choose half the first instability strength, $F=2555.1253$ MeV$^2$. These are two controls with different source conventions.

| Heavy-entry test | First | Second | Third |
|:---|---:|---:|---:|
| Fractional squared split | 0.499981 | 0.00236824 | 0.00010609 |
| Limiting trace-loss coefficient | 19570.5 | 95.6447 | 6.62756 |

The largest light movement is 0.14966 MeV. With $K(m)=\sum m/(\sum\sqrt m)^2$, the two positive-root scalar values are 0.669580 and 0.664696 around the seed $2/3$. The code also accepts `--masses`, `--mediator`, `--radius` and `--source-fraction`. This is a tree-level calculation with assigned canonical masses. The [Landau test](https://github.com/arivero/conneskk/blob/2b43198b58d0f7c2cf52a881e87cfec2d502bc91/results/issues/08.md#a-shape-test-on-the-three-magnetic-eigenlines) distinguishes a phase rotation at fixed norm. The mediator test instead keeps the flavour data fixed and varies the breaking.
