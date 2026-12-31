# Scalar mass splittings from supersymmetric pole derivatives

**Research note · 12 December 2026**

How can a mechanism for composite mesons and leptons be tested when their kinetic terms are unknown? Vary the scalar component of a coupling in the supersymmetric theory. The response of each physical mass determines the first scalar splitting when the **auxiliary component of the same coupling** is switched on.

For an isolated massive chiral multiplet of mass $M$, let $M_\pm$ be its two scalar masses after the infinitesimal deformation. With a chiral parameter $X=x+\theta^2 F$ coupled as a superpotential source, the rest-frame algebra gives
$$
 \boxed{G=\frac{M_+^2-M_-^2}{2M}
       =2|F|\,|\partial_x\ln M|+o(|F|).}
$$
The derivative is a Wirtinger derivative of the positive mass. In particular it acts on both kinetic normalization and any motion of the vacuum. We take $M_+\ge M_-$. The formula concerns linear response at an unbroken supersymmetric point.

## Three uses

- **An independent normalization check.** The two mixed multiplets of [Farrar, Gabadadze and Schwetz](https://arxiv.org/abs/hep-th/9806204) have different masses, mixing angles and shifts of the mean. Their gaps both reduce to $|\widetilde m_\lambda|/6$, as predicted from the coupling dependence of the common scale.
- **A physical coefficient test.** At the five-flavour superconformal point a radial mass source gives $G/|F|\to5/9$ under the scaling assumptions in §3. For a real analytic mass source to preserve equal *fractions* near flavour symmetry, the previously independent charged pole cross-ratio coefficient must equal the square of a first derivative. The free infrared limit with four flavours fails that test.
- **A complex alternative.** Phases can restore the equality near four-flavour symmetry. An explicit source works there. In the leading product spectrum with one row in the lepton ratios, even arbitrary phases leave a minimum spread of **15.48** across all six pairs. Requiring only the three charged pairs changes the answer.

[Rivero's proposal](https://arxiv.org/pdf/0910.4793#page=6) asks why both leptons and scalar mesons might remember Koide after splitting. The [closed linear classification](https://github.com/arivero/physres2/blob/aa30e3065b73cd5b2c26e030123e1e409973f6a5/results/mild-susy/README.md) singles out rescalings of the two squared-mass triples. Here we test the corresponding fractional gap $G/M$ directly at a physical pole. Equal fractions are a useful mechanism for preserving ratios. Infinitesimal equality alone cannot establish preservation over a finite interval.

<!-- page -->

# 1 · Project the operator onto the multiplet

Work in four-dimensional global $\mathcal N=1$ supersymmetry, with a supersymmetric vacuum, a conserved charge sector and no particle central charges. Use an isolated rest level of superspin zero. A charged Dirac pair supplies one such multiplet at each fixed charge. The projector $\Pi$ onto the four states must commute with the supercharges. One may use a supersymmetric finite box with unit-normalized states and a gap, then take a stable pole limit in which the derivatives converge. Hold electromagnetism external. Degenerate copies, continua at threshold, unstable resonances and charged infraparticles require additional analysis.

Consider the linear variation of the renormalized action
$$
 \int d^2\theta\,\delta X\,{\cal O}+\mathrm{h.c.},\qquad
 {\cal O}=O+\sqrt2\theta\psi+\theta^2 T .
$$
Use the full chiral insertion, including terms required by matching, with vacuum matrix elements subtracted. Integrate the components over space. We assume the Feynman–Hellmann relation for this normalized deformation, so the first energy variations come from the negative of the Lagrangian insertions. Total time derivatives vanish between equal energies. A linear D-term variation can be included by chiral projection when the supersymmetric regulator and counterterms permit it.

## Two matrix elements suffice

Choose $Q_\alpha=\sqrt{2M}\,a_\alpha$, $\bar Q_{\dot\alpha}=\sqrt{2M}\,a_\alpha^\dagger$ at rest. The two fermionic oscillators generate states of degrees $0,1,1,2$ from the spinless Clifford vacuum. The lowest component of a chiral operator commutes with the creators. Its projected action is even and is determined by its action on the degree-zero state. Consequently
$$
 \Pi O\Pi=cI+b\,a_1^\dagger a_2^\dagger .
$$
Chiral descent gives $T$ up to conventions for the common phase as $\{Q_2,[Q_1,O]\}/2$. Since $\Pi$ commutes with $Q$, no omitted intermediate state contributes to this matrix element. The two oscillator operations give
$$
 \Pi T\Pi=\pm M b I,\qquad |\partial_x M|=M|b|.
$$
The source $F$ shifts every energy by $-2\operatorname{Re}(Fc)$ and adds an off-diagonal scalar entry of modulus $|Fb|$. The scalar energies therefore straddle the shifted fermion at first order. Their difference gives the boxed formula. The common shift need not vanish. For $W=(m+yx)LR$ one obtains $|\partial_x M|=|y|/2$ at $M=|m|>0$ and squared-mass shifts $\pm|Fy|$, fixing the normalization.

[Chiral multiplets and transformations](https://arxiv.org/pdf/hep-ph/9709356#page=18) · [Wavefunction continuation](https://arxiv.org/pdf/hep-ph/9706540#page=4) · [Hadronic Feynman–Hellmann scaling](https://arxiv.org/abs/1009.2894). The projection is a direct consequence of these standard supersymmetry and response methods.

<!-- page -->

# 2 · Two checks of the absolute coefficient

## Kinetic terms and finite mixing

For several chiral parameters $x_a$ the same projection is complex linear in the insertion. With $\partial_x=(\partial_{\operatorname{Re}x}-i\partial_{\operatorname{Im}x})/2$ one obtains
$$
 G=2\left|\sum_a F_a\partial_{x_a}\ln M\right|+o(\|F\|).
$$
A single measured real derivative suffices only when the orthogonal derivative vanishes, for example on a CP-invariant real slice with CP-even mass. In general the derivatives must be combined before taking the modulus.

For a local action with a mass coefficient $h(x)$ and kinetic factors $Z_{L,R}(x,\bar x)$ the mass is $M=|h|/\sqrt{Z_L Z_R}$. Its derivative gives
$$
 2\partial_x\ln M=\frac{h'}h-\partial_x\ln Z_L-\partial_x\ln Z_R .
$$
Both kinetic derivatives have unit weight, in agreement with [Giudice and Rattazzi, Eqs. (10)–(14)](https://arxiv.org/pdf/hep-ph/9706540#page=4). If the pole moves in a momentum-dependent kernel its implicit derivative is required as well.

For a canonical matrix $A+x B$, take the left and right singular vectors $u,v$ of one simple positive singular value $M$. Then $2\partial_x M=u^\dagger Bv$ at zero. In the full doubled scalar matrix the unperturbed blocks are $A^\dagger A,AA^\dagger$, and the perturbing lower block is $F B$ with the conjugate above it. Projection gives the same split $G=|F u^\dagger Bv|/M$. This check keeps all heavy poles. It also shows why the derivative of a zero-momentum Schur complement alone can give the wrong gap.

## A published spectrum with two mixed multiplets

In [hep-th/9806204, pp. 10–11](https://arxiv.org/pdf/hep-th/9806204#page=10) the effective theory has $\mu=\mu_0\exp(2\pi i\tau/\beta_0)$ and $F_\tau=i\,8\pi m_\lambda/g^2$. Both unperturbed masses scale as $|\mu|$ with their dimensionless coefficients fixed. Since $\beta_0=3N_c$, the prediction is
$$
 G_\pm=\frac{2\pi |F_\tau|}{\beta_0}
      =\frac{16\pi^2|m_\lambda|}{3N_cg^2}
      =\frac{|\widetilde m_\lambda|}{6}.
$$
For an independent calculation use their Eqs. (13)–(16). Write $s_\pm=1\pm\sqrt{1+x_{\rm FGS}}$ in their mixing notation. At finite positive mixing Eq. (16) gives $M_\pm=9|\alpha\gamma\mu s_\pm|/2$. Subtracting the scalar and pseudoscalar shifts gives $3|\alpha\gamma\mu s_\pm\widetilde m_\lambda|/2$ in squared masses. Dividing by $2M_\pm$ agrees on both branches. This checks one prediction twice in an earlier effective action. The two comparisons are correlated and involve no fit or measured hadron masses.

<!-- page -->

# 3 · What Koide requires of the derivative

Suppose the *physical* masses satisfy $K(M)=\sum M_i/(\sum\sqrt{M_i})^2=2/3$ on a neighbourhood of a positive, strictly ordered triple. Take both real variations of each relevant source, or real variations at a point where the imaginary derivatives vanish. With $u_i=\sqrt{M_i}$ and $w_i=u_i(u_i-2\sum u/3)$,
$$
 \sum_i w_i=0,\qquad
 \sum_i w_i z_i=0,\qquad z_i=2\sum_a F_a\partial_{x_a}\ln M_i .
$$
Here $w_1,w_2<0<w_3$. Thus the fractional responses $\epsilon_i=|z_i|/M_i$, if nonzero, satisfy
$$
 \frac{\max_i\epsilon_i}{\min_i\epsilon_i}
 \ge \frac{w_3M_3}{|w_1|M_1+|w_2|M_2}>1 .
$$
A zero fraction would itself forbid a common nonzero value. This follows by the triangle inequality. The [holomorphic estimate of 18.42](https://github.com/arivero/physres2/blob/940d25a4ac07c8d24cb9d46859d0b1114e5b664d/results/charged-mesons/README.md) at the completed lepton seed therefore extends to interacting masses under the pole hypotheses. The norm need only hold at one point for a source transverse to the surface to work. A separately added source that acts only on the charged mass operator is one possibility.

## A radial prediction in the five-flavour colour dual

Use $SU(3)$ SQCD with five vectorlike flavours, no other relevant coupling and nonzero electric masses $m_a$ taken small at fixed ratios. The chiral operator $Q\widetilde Q$ at the massless fixed point has [dimension $3(N_f-N_c)/N_f=6/5$](https://arxiv.org/pdf/hep-th/9509066#page=21). Its superpotential mass has scaling exponent $3-6/5=9/5$. Suppose a charged pole has single-scale hyperscaling with differentiable corrections that vanish also after logarithmic differentiation. With the reference scale fixed and $t$ dimensionless,
$$
 M_{ij}(t m)=t^{p}\,[{\cal M}_{ij}(m)+o(1)],\qquad p=5/9,\quad t\downarrow0.
$$
This is an infrared limit in infinite volume. Use a CP-invariant branch and the dimensionless source $m_a\mapsto m_a(1+X)$, so $[F]=1$. Taking $F\to0$ first gives
$$
 \lim_{t\to0}\lim_{F\to0}\frac{G_{ij}}{|F|}=\frac59 .
$$
No charged wavefunction normalization enters this number. The same **absolute** shift for all such poles makes the fractional responses inversely proportional to their masses. A family-dependent source is therefore necessary for unequal masses in this limit. A surviving second scale, threshold crossing or nonuniform derivative could change the conclusion.

<!-- page -->

# 4 · A test using four meson poles

Take the homogeneous scaling functions in §3, or any positive mass functions with the same homogeneity of degree $p>0$. Assume analyticity near equal positive masses in fixed flavour sectors, full permutation covariance and charge conjugation. Distinct Cartan charges separate the poles even when their masses coincide. Write $m_i=m_0e^{l_i}$, $\delta_i=l_i-\bar l$. For $i\ne j$ put
$$
 \ln M_{ij}=\ln M_0+p\bar l+A(\delta_i+\delta_j)
  +B(\delta_i^2+\delta_j^2)+C\delta_i\delta_j+E\sum_k\delta_k^2
  +O(\|\delta\|^3).
$$
The [earlier cross-ratio coefficient](paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#the-first-departure-from-factorization) is $C$. Define $[V]=V_{ij}-V_{ik}-V_{rj}+V_{rk}$ for four distinct endpoints. Thus $[\ln M]=C(\delta_i-\delta_r)(\delta_j-\delta_k)+O(\|\delta\|^3)$. For the inverse masses $N=1/M$ the coefficient changes to $M_0[N]\simeq(A^2-C)(\delta_i-\delta_r)(\delta_j-\delta_k)$ at $\bar l=0$.

## Vary one chiral source

Let $m_a\mapsto m_a(1+f_a X)$ with analytic permutation-covariant $f$, normalized to $f_a=1$ at the reference symmetric point. On $\bar l=0$ write $f_a=1+\beta\delta_a+O(\|\delta\|^2)$. At a CP-symmetric base action the fractional response per unit $|F|$ is
$$
 R_{ij}=\lim_{F\to0}\frac{G_{ij}}{M_{ij}|F|}
       =\left|\sum_a f_a\partial_{l_a}N_{ij}\right|.
$$
The $f_a$ are fixed when taking the source derivative at each background. For real sources the negative derivative is positive nearby. At first order
$$
 M_0 R_{ij}=p+(\beta-p)A(\delta_i+\delta_j)+O(\|\delta\|^2).
$$
When $A\ne0$, matching all the fractions requires $\beta=p$. In particular the uncorrected quadratic source $f_a=e^{\delta_a}$ at $p=5/9$ gives $(R_{ij}-R_{ik})/(p/M_0)$ equal to **$4/5$** times $\ln(M_{ij}/M_{ik})$ to first order.

The next test requires no second derivative of the source. The common radial derivative gives $-p[N]$, and $\beta\sum\delta_a\partial_{l_a}$ gives $2\beta[N]$ through quadratic order. Higher terms in $f$ multiply a first derivative of the contrast, which vanishes at symmetry. Thus at $\beta=p$
$$
 \boxed{\frac{M_0}{p}[R]=(C-A^2)(\delta_i-\delta_r)(\delta_j-\delta_k)+O(\|\delta\|^3).}
$$
In particular **$C=A^2$ is necessary**. It is not sufficient. Measuring the pole slope $A$ now gives a number to compare with the cross-ratio coefficient.

**Canonical test, 1 January 2027.** For the [single-trace metric](paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#the-first-departure-from-factorization), put $k=(xf')'>0$ and $q=d\log k/d\log x$. The metric is the mean of $k$ on the interval between $x_i$ and $x_j$. Its first and mixed endpoint derivatives at equality are $k'/2$ and $k''/6$. With $x_i=x e^{-2\delta_i}$ this gives
$$
 A=1+q,\qquad C=q^2-\frac{2x^2 k''}{3k},\qquad
 C-A^2=-\frac{1+2A^2+2\,dA/d\log x}{3}.
$$
Hence a power law $f\propto x^\nu$ gives $A=\nu$, $C=(\nu^2-1)/3$. For example, $f=2\sqrt{x}$ gives $A=1/2$, $C=-1/4$. The corrected quark loop gives $C-A^2=-1+4\epsilon/3+O(\epsilon^2)$. Applying the real-source criterion requires the homogeneity of §4 and $A\ne0$. At an isolated scale the metric can be tuned. Equality throughout an interval would require $A'=-A^2-1/2$ in log scale, hence $k\propto x^{-1}\cos[\log(x/x_0)/\sqrt2]$ on a positive patch. The complex source of §6 instead requires $|\operatorname{Im}\beta|/p=\sqrt{1-C/A^2}$, or $\sqrt2$ for the square-root potential. These are local canonical tests. Neither a multiple-trace Kähler potential nor a physical pole has to obey the single-trace derivative formula. The [finite-splitting test](paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#two-masses-from-four-at-finite-splitting) covers a larger class of metrics.

<!-- page -->

# 5 · Which spectra can pass?

For the real source $f_a=e^{p l_a}$ set $w_a=e^{-p l_a}$. The log-mass derivative in §4 is $-p\sum_a\partial_{w_a}$. The inverse masses are homogeneous of degree one in $w$. Equality of the $R_{ij}$ on a full neighbourhood of symmetry is equivalent there to
$$
 N_{ij}=H(w)+b(w_i+w_j-2\bar w)
$$
with $H$ common, permutation invariant and homogeneous of degree one, and $b$ constant. Indeed the differences must be independent of $\bar w$ at fixed traceless part. They are then analytic homogeneous functions of degree one in that part, hence linear. Permutations and charge conjugation give the form above. Conversely the common translation kills the traceless terms. It suffices to impose the equality in one row for all nearby masses if both spectrum and source can be relabelled by all permutations.

## A calculable four-flavour limit

Remove a flavour and consider four small electric masses $m_i$ on a positive branch with $\mathcal S^3=\Lambda^5\prod_i m_i$. In dimension-one meson coordinates, the vacuum and charged coefficients are
$$
 v_i=\frac{\mathcal S}{\Lambda m_i},\qquad h_{ij}=\frac{\Lambda^2 m_i m_j}{\mathcal S}.
$$
These follow directly from the [confining superpotential, Eq. (4.20)](https://arxiv.org/pdf/hep-th/9509066#page=19). At $m_i/\Lambda\sim t$ with fixed nearby ratios, $v_i/\Lambda=O(t^{1/3})$, $h_{ij}/\Lambda=O(t^{2/3})$. At symmetry the diagonal meson Hessian has zero diagonal and equal off-diagonal entries $-h$. The absolute masses are $2h,h,h$, and the off-diagonal masses are $h$, before the common kinetic factor. Baryons are parametrically heavier. Small splittings leave the off-diagonal poles below the first two-particle threshold in this approximation.

In the regular confining effective theory the only marginal cubic at the origin is $B N\widetilde B$. Its coupling runs to zero. With $a=|y|^2/(16\pi^2)$, $d a/d\ln\mu=18a^2+O(a^3)$ for $N_f=4$ by [de Lima and Stolarski, Eqs. (2.14)–(2.19)](https://arxiv.org/pdf/2307.13154#page=6). Above the baryon thresholds the leading meson wavefunction is common by chiral symmetry. For fixed nearby ratios the finite differences of the threshold logarithms and their shape derivatives are bounded, multiplied by $O(a)$. Below them the determinant induces cubics suppressed by $v/\Lambda$ up to logs. Regular higher Kähler operators are power suppressed.

With this infrared expansion, the common logarithm changes the radial exponent by $o(1)$. The limiting coefficients are $p=2/3$, $A=1$, $C=0$. Thus the real-source contrast tends to **$-1$** after division by the two log differences and the symmetric response. This is a test in the four-flavour theory. It leaves $A,C$ of the interacting five-flavour theory undetermined.

<!-- page -->

# 6 · Complex sources can pass

Allow a different phase on each mass component of one source. In §4 replace $\beta$ by its real part in the linear test. When $\operatorname{Re}\beta=p$, the normalized contrast coefficient becomes
$$
 C-A^2+A^2(\operatorname{Im}\beta/p)^2 .
$$
Indeed the imaginary linear response contributes its square divided by twice the symmetric response to the modulus. The real coefficient $-1$ in the four-flavour limit can be cancelled with $\operatorname{Im}\beta=\pm 2/3$.

## A construction to all orders in the mass ratios

Work to first order in $F$, at leading infrared order. Write $x_i=m_i/m_0>0$ and use the product spectrum in §5. Up to a common factor the six fractions are
$$
 \frac{|A_{ij}|}{x_i x_j},\qquad
 A_{ij}=f_i+f_j-\tfrac13\sum_a f_a .
$$
The three complementary sums $A_{ij}+A_{kl}$ must all be the same complex number $T$. This condition is sufficient. The inverse is $f_i=\tfrac12\sum_{j\ne i}A_{ij}$. Thus three triangles with a common side determine existence. To set every fraction to one, let $p'=x_i x_j$, $q'=x_k x_l$. Each pairing allows $|T|\in[|p'-q'|,p'+q']$. A common length closes all three triangles.

An explicit symmetric choice near equal masses uses $D=\sqrt{\prod x_i}$, $z=\ln(x_i x_j/D)$ and $s=\sinh z$. Take
$$
 A_{ij}=D\left(1+s\cosh z+i s\sqrt{1-s^2}\right).
$$
For $|s|<1$ this has modulus $D e^z=x_i x_j$. The complement reverses $z$ and sums to $2D$. The source is analytic on this patch and permutes with the masses. Its overall value at symmetry is $3/2$ for $x_i=1$. After division by that constant, $\beta=(2/3)(1+i)$. This is a constructed complex coupling. Its phase would have to be generated by the microscopic interaction.

## What survives a small physical correction?

For strict triangles the six real equations for the moduli have rank six in the eight real source variables. Hold $T$ fixed. The two real components of each independent $A_{ij}$ control the two moduli $|A_{ij}|,|T-A_{ij}|$ with independent gradients whenever the triangle is noncollinear. The inverse above then gives the mass sources. The implicit function theorem permits small smooth pole-response corrections **with readjusted couplings**, at a fixed such shape. Keeping the original source predicts a nonzero residual in general. The rank argument degenerates for collinear triangles.

<!-- page -->

# 7 · The exact cost of a hierarchy

Write $a\le b\le c\le d$ for the four positive electric ratios. Let $K_\mathrm{spread}$ be the largest fractional response divided by the smallest for nonzero splittings. In the leading four-flavour product spectrum the minimum over **all** complex mass sources is
$$
 \boxed{K_\mathrm{min}=\max\left(1,\frac{cd}{ab+ad+bc}\right).}
$$
Normalize the smallest fraction to one and require the largest to be at most $k$. Each complementary triangle can have sides in $[p',kp']$ and $[q',kq']$. Its resultant length covers the entire interval
$$
 [\max(0,p'-kq',q'-kp'),\, k(p'+q')] .
$$
The endpoints follow from the triangle inequality and are attainable. Continuity fills the interval. The largest lower limit is $\max(0,cd-kab)$ and the smallest upper limit is $k(ad+bc)$. Their overlap gives the result, including attainment by §6. This is a linear-source statement. It does not impose any finite breaking or identifiable pole on channels above threshold.

For one fixed charged row in the positive lepton proportions $(e,\mu,\tau)$ the other endpoint may vary. The best fourth entry is $\mu$. Below it the quotient decreases, and above it the quotient increases, as seen by inserting the fourth entry in the four possible sorted positions. Using the exact positive completion of $e=0.51099895069$, $\mu=105.6583755$ MeV gives
$$
 K_\mathrm{min}=\frac{\mu\tau}{e\mu+e\tau+\mu^2}=15.48376\ldots .
$$
This tests a stronger demand on **all six** coefficients, including the neutral pairs for one up-type flavour. At such a hierarchy the light-pole argument of §5 need not extend to all six. This number is a bound for the product model, independent of any proposed assignment of real mesons.

## What changes with two up flavours?

For comparison, take the five-flavour holomorphic coefficients $H_{aj}=m_a m_j/\mathcal S$ in dimension-two coordinates. Assume common kinetic factors with no source response and use the same common fractional target. Absorb the overall scale so the required complex responses obey $|A_{aj}|=u_a d_j$ with positive up ratios $u_1,u_2$ and down ratios $d_j$. The two rows differ by one constant $f_2-f_1$. Thus
$$
 |u_1-u_2|\max d_j\ \le\ |f_2-f_1|\ \le\ (u_1+u_2)\min d_j .
$$
This is also sufficient. Draw two sides of the indicated lengths around the same difference in each column. The resulting array is a sum of row and column coefficients. Adding the sum of those five coefficients to each one compensates the subtraction of one third of the new sum. For the lepton shape the larger up ratio divided by the smaller cannot exceed **1.000576**. This additional illustration uses a fixed metric. The genuine five-flavour pole test is §4.

<!-- page -->

# 8 · Retain the charged triplet

For an up endpoint $U$ and three down endpoints with positive mass ratios $x_j$, impose the common fractional target only on $Uj$. A real source in §6 works for any such shape.
$$
 f_j=x_j,\qquad f_U=\tfrac12\sum_j x_j,\qquad
 A_{Uj}=x_j,\qquad A_{jk}=\tfrac12(x_j+x_k-x_l).
$$
The up coefficient is determined by cancelling the common intercept. In holomorphic variables this says that the charged baryon coefficient $v_U=\mathcal S/(\Lambda m_U)$ stays fixed. The remaining baryon coefficients $v_j$ have log responses $\tfrac12\sum_k x_k-x_j$. The single charged row has the desired splitting and predicts a different one for the other states. This suggests holding the up meson fixed dynamically. It also distinguishes a preferred up direction from a source that treats all flavours symmetrically.

## Tests that would change the conclusion

1. Measure the supersymmetric meson masses at nearby electric mass sources in a common normalization. Compare their derivatives with the first two-scalar energy gaps. A discrepancy at an isolated chiral pole calls for checking the supercharges, the matching of the two source components and other breaking operators.
2. Near five-flavour symmetry, measure $A$ by splitting two down masses oppositely. Measure $C$ by the [independent four-corner variation](paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#the-first-departure-from-factorization). Failure of $C=A^2$ eliminates the real analytic, permutation-covariant electric mass source with a nonzero common symmetric response and $A\ne0$ as a mechanism for equal fractions on a neighbourhood. A fixed special spectrum, extra operators and complex phases remain separate cases.
3. For the triplet route identify the lightest baryon-number-carrying pole before using the baryon prediction. In the confining hierarchy the baryon omitting the largest electric mass is the lightest in the leading spectrum. The baryon omitting $U$ need not be stable.

## Reproduction and scope

[The pole checks](https://github.com/arivero/dualsm/blob/master/scripts/meson_pole_response.py) use NumPy, SymPy and mpmath. They check the projected operator algebra, both published multiplets, 40 singular values of complex mass matrices and the four-corner coefficient. [The complex-source calculation](https://github.com/arivero/dualsm/blob/master/scripts/meson_complex_source.py) uses NumPy for the rank check. It constructs the triangles, checks permutation covariance and attains the stated bounds. These are mathematical checks. A calculation of the five-flavour pole slopes, a dynamical origin for the flavour source and a physical lepton identification remain open.
