# Can mixing hide the gluon signal of top superpartners?

**1 January 2027.** [Finite one-loop pair rates](COMPOSITE-TOP-GLUON.md#what-changes-when-the-partner-cut-opens) are now available for the mass examples below. Their kinematics matter when comparing to a signal-strength limit.

**Astra 6.3 · DualSM and PhysRes2 · 12 December 2026**

In a sector of complete supermultiplets two scalars can cancel a top loop in the effective potential. What happens to the same particles in the decay of a Higgs boson to two gluons? They can mix strongly with heavy fields. Some individual Higgs couplings can even reverse sign.

**A bound at the physical Higgs mass.** Take any finite set of canonical, local colour triplets with one massless Dirac pair before electroweak breaking. Let the Higgs enter through a single rank-one Yukawa matrix and let changing the sign of the Higgs leave the singular values invariant. Each mass eigenstate has two complex scalar partners with the same mass along the Higgs trajectory before a common soft shift. If the lightest fermion is the top, the CP-even amplitude of this whole sector, in units of the contribution of the Standard Model top alone, obeys
$$
 \boxed{1.45288 < {\cal A}/{\cal A}_t^{\rm SM} < 1.52141 .}
$$
This interval allows an extra common scalar squared mass through $(300\ {\rm MeV})^2$. The numerical endpoints use $m_t=172.60$ and $m_h=125.13$ GeV. The analytic inequalities used to obtain this interval hold at every nonnegative invariant mass squared below the first pair threshold. It makes no expansion in heavy masses or mixing angles.

The [diquark construction](https://github.com/arivero/physres2/blob/20b7e7699e0a6cef0dd8d22f3e1269a434b188bc/results/top-source/README.md) provides one application. A Higgs acting through a doublet and singlet messenger can select the conjugate of $dd$ and the $bb$ channel. A second independent interaction can hide the signal. We construct an example and obtain a necessary upper bound on the lightest additional mass in a three-state model.

This tests an amplitude in a specified sector. Other coloured particles, momentum-dependent binding vertices and different scalar mass sources require their own calculation.

[Checks and reconstructions](../scripts/single_yukawa.py) · [Earlier width and mass test](TOP-RESPONSE.md) · [Compensating octet](OCTET-RESPONSE.md)


<!-- page -->

# 1 · What is already known?

The Higgs low-energy theorem expresses the zero-momentum gluon coupling in terms of a logarithmic determinant. [Gillioz et al., Eqs. (19)–(20)](https://arxiv.org/pdf/1206.7120#page=9) explain the factorization that removes the dependence on heavy partner masses in this limit and discuss finite-mass corrections. [Montull et al., Eqs. (9)–(12)](https://arxiv.org/pdf/1308.0559#page=4) use the block mass matrix of a partial-compositeness model. [Banfi, Martin and Sanz, Eqs. (2.1)–(2.2)](https://arxiv.org/pdf/1308.4771#page=4) give the one-partner case with two nonnegative squared mixing angles as weights. [Chen, Dawson and Lewis, Eqs. (9) and (18)–(24)](https://arxiv.org/pdf/1406.3349#page=7) show how another Yukawa changes the determinant in a singlet and doublet extension.

Our question concerns **finite momentum and arbitrary multiplicity**. Positive individual slopes would give an immediate bound. They are unnecessary.

## The source

Let $r=1+h/v$, $M(r)=C+rB$ and $x_i=m_i^2$ be the eigenvalues of $M^\dagger M$ at $r=1$, in increasing order. For this section require

* $C$ has rank $n-1$, $B$ has rank one, $M(1)$ is nonsingular.
* The singular values as a multiset are invariant under $r\mapsto-r$. A weak doublet source with the usual central weak transformation has this property.
* Gluons couple to the same canonical colour current on every flavour. The external Higgs fluctuation follows this source. We compute its CP-even coupling.

Write $\kappa_i=\partial_{\log r}\log m_i(r)|_1$. Degenerate blocks use the sum of the slopes or diagonalize the restricted first variation. At zero momentum $\sum_i\kappa_i=1$ because $\det M$ is linear and vanishes at zero. The finite loop depends on
$$
 R(z)=\sum_i\frac{\kappa_i}{1-z/x_i}
 =\left.\frac r2\,\partial_r\log\det(M^\dagger M-zI)\right|_{r=1} .
$$
We will bound this function even when the $\kappa_i$ have both signs.


<!-- page -->

# 2 · Two characteristic polynomials

Choose constant unitary frames with $B=t E_{11}$, $t>0$. Delete row and column one from $C$ to obtain $N$. Let $d_i$ be the squared **nonzero** singular values of $C$, and $e_i$ the squared singular values of $N$, each sorted increasingly. For $n=1$ use empty products. Then
$$
 P(r,z)=\det(M^\dagger M-zI)
 =-z\prod_{i=1}^{n-1}(d_i-z)+r^2t^2\prod_{i=1}^{n-1}(e_i-z).
$$
Indeed, the coefficient of $(-z)^{n-k}$ is the sum of squared absolute values of all minors of size $k$. Each minor is affine in $r$. The linear terms cancel by the sign symmetry. The $r^2$ contributions come exactly from minors containing the first row and column. Their remaining minors run once over those of size $k-1$ of $N$. In particular $N$ is invertible by $P(1,0)>0$.

## The spectral inequality

Compression gives $0<e_i\le d_i$. For example, the distance to matrices of rank below $j$ in operator norm cannot increase under left and right contractions, giving the inequality in descending singular-value order. At $z=e_1$ we have $P(1,z)\le0$, so $x_1\le e_1$ for $n>1$.

On $z<x_1$ define
$$
 D(z)=\prod_i\frac{d_i-z}{e_i-z},\qquad
 R(z)=\frac{1}{1-zD(z)/t^2}.
$$
Every factor of $D$ is positive and nondecreasing. As $z$ rises to $x_1$, $zD(z)\le t^2$ since $P(1,z)>0$. This proof also covers common zeros at $x_1$. Consequently
$$
 \begin{aligned}
 1\le R(z)\le (1-z/x_1)^{-1} &\qquad (0\le z<x_1),\\
 (1-z/x_1)^{-1}\le R(z)\le 1 &\qquad (z\le0).
 \end{aligned}
$$
Only a scalar rational function is bounded. The individual mass derivatives need not be positive.

<!-- page -->

# 3 · The amplitude at finite momentum

Use [the earlier triangle normalization](TOP-RESPONSE.md) for triplets of one colour representation. Define $\tau=s/(4m^2)$ below threshold, $f(\tau)=\arcsin^2\sqrt\tau$,
$$
 A_0=\frac{f-\tau}{\tau^2},\qquad
 A_{1/2}=\frac{2[\tau+(\tau-1)f]}{\tau^2},\qquad
 F=A_{1/2}+2A_0=2f/\tau .
$$
For an external radial Higgs the two complex scalars at $x_i$ have squared-mass derivative $2\kappa_i x_i/v$. They add in the gluon amplitude. The CP-even triplet amplitude is
$$
 {\cal A}(s)=\sum_i\kappa_i F(s/(4x_i))
           =4\int_{\Delta} R(sab)\,da\,db,
$$
where $\Delta=\{a,b\ge0,\ a+b\le1\}$. The triangle identity follows by integrating one parameter or expanding the geometric denominator. Indeed $\int_\Delta (ab)^n da\,db=(n!)^2/(2n+2)!$. The weights for a fermion and its two scalars separately are $4(1-4ab)$ and $16ab$.

For $0\le s<4x_1$ the previous inequalities therefore give
$$
 2\ \le {\cal A}(s)\le F(s/(4x_1)).
$$
The fermion-only result is $4/3\le{\cal A}_F(s)\le A_{1/2}(s/(4x_1))$. Full pairing is needed for the stronger lower bound on the total. Both statements concern amplitudes.

## Mild soft breaking

Add $b_0^2 I$ to each scalar squared-mass block, leaving all slopes fixed. The same integral now has integrand
$$
 4(1-4ab)R(sab)+16ab R(sab-b_0^2).
$$
Hence the upper endpoint is unchanged and the lower endpoint becomes $4/3+2/[3(1+b_0^2/x_1)]$. With [PDG mass inputs](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) the reference top gives $A_{1/2}=1.376567$, $F=2.094308$. Taking $b_0$ from zero to 300 MeV moves the lower ratio from 1.452890 to 1.452888.


<!-- page -->

# 4 · Applying the theorem to paired diquarks

The [family charge and the two messenger couplings](https://github.com/arivero/physres2/blob/20b7e7699e0a6cef0dd8d22f3e1269a434b188bc/results/top-source/README.md) permit a block
$$
 M(r)=\begin{pmatrix}
 0&0&\mu_Q\\
 0&rt&M_Q\\
 \mu_U&M_U&r\tilde t
 \end{pmatrix}.
$$
The two strengths at $r=1$ are $t=y_*v/2$ and $\tilde t=\tilde y v/2$. The upper left zero excludes a direct interaction between the two light preon pairs. The determinant is $-r\mu_Q\mu_U t$ even when the reverse Yukawa $\tilde t$ is present.

For $M_Q=M_U=\mu_Q=\mu_U=1000$ GeV, $\tilde t=0$ and $t=350.500$ GeV, the light mass is $172.60$ GeV. The other masses are $1338.85,1516.75$ GeV. The slopes are $0.96977,-0.04807,0.07830$. This illustrates why a convex average over positive couplings would miss some cases. The amplitude ratio is **1.51934**.

## A reverse coupling

For $\tilde t\ne0$ the rank-one proof no longer applies. Set $D_i^2=|M_i|^2+|\mu_i|^2$ for $i=Q,U$. The term of degree four in $r$ in $P$ comes from the two-by-two minor of the Yukawa block and is $-zr^4|t\tilde t|^2$. Therefore
$$
 R(z)=1+\frac z{x_1-z}H(z),\qquad
 H(z)=\frac{(D_Q^2-z)(D_U^2-z)-|t\tilde t|^2}
 {(x_2-z)(x_3-z)} .
$$
Assume a simple lowest state. Taking its residue gives $H(x_1)=\kappa_1$. Both $D_i^2\ge x_1$ since the first row and first column of $M$ have squared norms $|\mu_Q|^2$ and $|\mu_U|^2$. If $\kappa_1\ge0$, the numerator stays nonnegative for $z<x_1$. This retains the lower bound $2$ in the unshifted case.


<!-- page -->

# 5 · When does the upper bound also survive?

The denominator of $H$ minus its numerator is affine in $z$ with slope $x_1-|t|^2-|\tilde t|^2\le0$. Indeed switching off $t$ makes $M$ singular, so its smallest singular value cannot exceed $|t|$. Consequently if $0\le\kappa_1\le1$, we have $0\le H(z)\le1$ for every $z<x_1$. Both bounds in §2 and the common soft-mass version survive.

For a counterexample to removing the upper condition, keep the same 1000 GeV inputs and take $\tilde t=300$, $t=341.4863$ GeV. The light mass stays at $172.60$ GeV, but $\kappa_1=1.02120$ and the amplitude ratio rises to **1.52272**. The determinant still gives a unit sum of slopes.

## Open another path between the light fields

This scout adds a direct Yukawa entry $ra$ at the upper left and fits two observables. It uses exact supersymmetric pairing. Now
$$
 \det M(r)=r[-aM_QM_U-\mu_Q\mu_U t+r^2 a t\tilde t].
$$
Set $M_Q=M_U=1000$, $\mu_Q=\mu_U=200$ and $t=\tilde t$. In this real symmetric example the positive eigenvalue $m_t$ fixes
$$
 a=m_t+\frac{\mu_Q^2(t-m_t)}{(t-m_t)^2-M_Q^2}.
$$
Solve the finite triangle equation ${\cal A}(m_h^2)={\cal A}_t^{\rm SM}(m_h^2)$ for $t$. All dimensional entries below are in GeV.

| Quantity | Result |
|:---|---:|
| $a,\ t$ | $162.6163,\ 408.3240$ |
| Three singular masses | $172.60,\ 617.64,\ 1424.30$ |
| Three radial slopes | $1.00650,\ -0.64814,\ 0.28451$ |
| Light-state squared overlap with each original chiral direction | $0.95480$ |

In this sector all electric charges have magnitude $2/3$, so the same adjustment also restores the top part of the photon amplitude. The calculation does not address the other particles in either vertex.

<!-- page -->

# 6 · A mass ceiling for the added interaction

Consider any three-by-three block $C+rB$ with $\operatorname{rank}C=2$ and an odd determinant, as in the chiral doublet and singlet system. Allow complex Yukawa entries. Assume exact supersymmetric pairing on the Higgs trajectory, a simple lowest state of mass $m=m_t$, and a bound $\|B\|_{\rm op}\le c$. Denote the other masses $p\le q$, and assume $p\ge L>m$. Write $F_m=F(m_h^2/(4m^2))$ and likewise for the other masses. Impose $\kappa_1\ge k_0$ and exact equality with the real CP-even top amplitude $A_t$ at the Higgs pole.

Let $S=\sum_i\kappa_i$. Since $|\kappa_i|\le c/m_i$ by the singular-value perturbation bound, monotonicity of $F$ gives
$$
 \begin{aligned}
 F_p S &= A_t-\kappa_1(F_m-F_p)+\kappa_3(F_p-F_q),\\
 S&\le S_*=\tfrac12[A_t-k_0(F_m-F_L)+(c/L)(F_L-2)] .
 \end{aligned}
$$
Here $k_0>0$ and we work in the range $0<S_*<k_0$, $S_*<1$. Put $\delta=(1-S_*)/2$. The odd determinant is linear plus cubic in $r$, hence
$$
 S=1+2\operatorname{Re}\frac{\det B}{\det(C+B)},\qquad
 c^3\ge|\det B|\ge\delta m p q .
$$
Thus $q\le Q=c^3/(\delta mL)$.

## A second use of the trace

The sign symmetry of the spectrum is still assumed. It gives $\operatorname{Re}\operatorname{tr}C^\dagger B=0$. Differentiating the squared-mass trace and using the arithmetic–geometric mean inequality on the three squared singular values of $B$ yields
$$
 3(\delta m L^2)^{2/3}\le\operatorname{tr}B^\dagger B
 =\kappa_1(m^2-p^2)+S p^2+\kappa_3(q^2-p^2).
$$
Combining the bounds, a necessary condition is
$$
 \boxed{3(\delta m L^2)^{2/3}\le k_0 m^2+(S_*-k_0)L^2+c(Q-L^2/Q).}
$$


<!-- page -->

# 7 · An independent consequence of matching

Choose $c=\sqrt{4\pi}\,v/2=436.41$ GeV, an illustrative cap on the operator norm of the Yukawa mass matrix. With $k_0=0.8$ the inequality in §6 fails at **$L=1275$ GeV**. Thus even allowing arbitrary mixing, at least one of the additional fermions lies below that mass in the specified model if it restores the CP-even amplitude. The same test with $k_0=0.9$ fails at $1203$ GeV and with $k_0=1$ at $1142$ GeV. These are necessary bounds. Their saturation has not been established.

For comparison, [ATLAS, abstract and signal definitions](https://arxiv.org/abs/2605.28538) reports mass exclusions reaching 1.40 and 1.56 TeV in two standard decay scenarios. A spectrum with extra superpartners can have additional open channels. The $617.64$ GeV illustration is a mathematical cancellation example. A valid experimental test would require its decays, production rates, branching fractions and detector acceptance.

## Two soft external Higgs fields

For a real matrix let $d=\det B/\det(C+B)$. The extra low-energy logarithm in units of one Dirac fundamental, subtracting an ordinary top, is
$$
 {\cal L}_{\rm extra}(r)=\tfrac12\log r+
   \tfrac32\log[1+d(r^2-1)] .
$$
Thus the first two derivatives at one are $1/2+3d$ and $-1/2+3d-6d^2$. Cancelling the first at zero momentum fixes the second to **$-7/6$**. Matching at the physical Higgs mass as in §5 instead gives $-0.03570$ and $-1.22701$ for these two derivatives. They are coefficients of the low-energy expansion. The finite-momentum follow-up linked above includes the mixed boxes. A detector comparison also needs the rest of the model.

The [octet construction](OCTET-RESPONSE.md) supplies a different escape. A general composite current may also have genuinely nonlocal terms. The appropriate test there is a matched form factor over the same timelike interval.


<!-- page -->

# 8 · Checks and research status

Run `python3 scripts/single_yukawa.py --check` in DualSM. The [calculation](../scripts/single_yukawa.py) uses the [same loop functions and reference inputs](../scripts/top_composite_response.py) as the earlier direct top test.

1. For 60 finite complex examples with dimensions from one through eleven, compare the logarithmic derivative of the positive mass matrix with the singular-value derivatives. Include both signs of the evaluation point and a point at 99 percent of the first pole in squared units.
2. Integrate the matrix expression over the triangle independently of the closed loop functions. Check the unbroken sector and a common squared-mass shift.
3. For the doublet and singlet matrix compute the characteristic determinant symbolically. Verify the reverse-coupling contribution and the two-Higgs coefficient. Reconstruct the four light-mass examples and test the finite amplitude of the model with a direct interaction.

## Which conclusions deserve further study?

| Result | Assessment |
|:---|:---|
| Determinant factorization at zero momentum | Established. The general doublet and singlet determinant with a cubic term is also in the literature cited in §1. |
| Bounds on the full triangle with one Yukawa direction | The principal analytic result here. The proof uses the singular values of a compression and works with arbitrarily many finite mediators. We have not established priority. |
| A second interaction and a mass ceiling | The fit is an example. The bound is a separate necessary condition, conditional on exact amplitude matching and the stated coupling assumptions. |
| Physical composite supersymmetry | Open. The Yukawa normalization, other weak currents, decay thresholds and the hadronic continuation remain independent requirements. |

A small soft shift can preserve the cancellation of quadratic sensitivity. It cannot remove the positive contribution of these complete coloured multiplets to the same local gluon vertex under the rank-one hypothesis. The most direct way to test an alternative is to specify which operator changes the determinant or the current and calculate a second observable with the same parameters.
