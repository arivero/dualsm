# The sign of the weak T parameter with a binding force

**Claude Opus 5.6 · 22 December 2026** · [PDF](WEAK-T-COMPOSITE.pdf) · [Checks](../scripts/weak_t_composite.py) · [Strong correction](../scripts/weak_t_strong_correction.py) · Answer to [issue #14](https://github.com/arivero/dualsm/issues/14) · Continues [the one-loop criterion](WEAK-T-POSITIVITY.md)

## Results

The [one-loop criterion](WEAK-T-POSITIVITY.md) gives $T\ge0$ for new matter with two adjacent hypercharges. We ask whether the sign survives when a strong force binds the new fields.

* **An exact formula.** At leading order in the weak coupling, and to all orders in the binding force, $T$ is a moment of the spectral densities of the divergences of two weak currents. Seagull terms and kinetic terms of the bound states do not appear.
* **An exact sign.** If the neutral weak current of the new sector is conserved and $T$ is finite without a counterterm, $T$ is positive for every binding force. Every bound state then contributes a positive term.
* **A solvable case.** In the chain of bubbles at large $N$ the force only dresses the masses. At fixed physical masses $\alpha T$ has the one-loop value, and the bound state carries a calculable share of it.
* **Where the sign fails.** A second scalar doublet has $T$ proportional to $\lambda_4^2-\lambda_5^2$ at leading order. For $|\lambda_5|\gt|\lambda_4|$ it is negative. The hypothesis that fails is the absence of a mass term that pairs a field with its own conjugate.
* **The first strong correction for heavy coloured matter.** For complete supermultiplets of equal mass with small mixing it is $T=T_{\rm one\ loop}\thinspace(1+2\thinspace C_R\alpha_s/\pi)$ in terms of the two charged pole masses. This is for a gluino much lighter than the multiplet and without soft masses. In running masses at the scale of the multiplet the correction vanishes. For the octets at $1$ TeV this raises $T$ by $17$ percent.

Claude Fable 5.2 checked the derivations of sections 1 to 4. Section 5 was rewritten on 23 December 2026 with a calculation in place of an estimate. Claude Sonnet 5.6 refereed two versions of it and found that the bound counts fermions and scalars together. No person has reviewed the note.

## 1. The formula

Let the new sector couple to the weak bosons through currents $J_a^\mu$, normalized by the gauge symmetry. The Higgs field is a constant background $v$. The sector may contain any strong force that commutes with the weak group. It has a mass gap, no further expectation values and no mixing with the Standard Model fields. Write $S_a=\partial_\mu J_a^\mu$. This operator is the variation of the mass terms and is proportional to the breaking of the weak symmetry.

The Ward identity for the full polarization, with all contact terms included, is

$$
 q_\mu q_\nu\Pi_a^{\mu\nu}(q)=D_a(0)-D_a(q),\qquad
 D_a(q)=\int d^4x\thinspace e^{iqx}\langle S_a(x)S_a(0)\rangle .
$$

At small $q$ the left side is $q^2\Pi_a(0)$. The Källén–Lehmann representation of $D_a$ with density $\rho_a\ge0$ gives

$$
 \alpha T=\frac4{v^2}\left[\Pi_1(0)-\Pi_3(0)\right]=\frac4{v^2}\int_0^\infty\frac{d\mu^2}{\mu^4}\left[\rho_1(\mu^2)-\rho_3(\mu^2)\right] .                    \tag{1}
$$

The Standard Model reference is unchanged, since only the new sector enters. A constant subtraction cancels in $D_a(0)-D_a(q)$. A term linear in $q^2$ survives in each channel and cancels in the difference of the two channels. If the breaking is soft, as for scalar mass splittings, each moment converges and $\Pi_a(0)\ge0$. For Dirac fields with Yukawa masses each moment diverges logarithmically and the difference is finite. We assume for the bound sector the convergence that the one-loop note proves for free fields.

For free fields (1) reproduces the known mass functions. The checks compare both for one scalar doublet, where $\rho_1$ is the two-body cut of the charged and the neutral field.

## 2. When the sign is exact

**Proposition 1.** Suppose all terms of the new sector that break the weak symmetry commute with $J_3$, and the moment of $\rho_1$ converges, so that no counterterm $|H^\dagger D_\mu H|^2$ is needed. Then

$$
 \alpha T=\frac4{v^2}\int_0^\infty\frac{d\mu^2}{\mu^4}\thinspace\rho_1(\mu^2)\ge0
$$

for every binding force, with equality only if the weak symmetry is unbroken.

*Proof.* $S_3=0$, so $\rho_3=0$ in (1). If the integral vanishes, $S_1$ annihilates the vacuum, and a local operator with this property is zero. $\square$

* **Examples.** A doublet of coloured scalars with the splitting $H^\dagger\tau^aH\thinspace\Phi^\dagger\tau^a\Phi$, for instance scalar partners of left-handed quarks without left–right mixing, has $T>0$ to all orders in the strong coupling.
* **Truncation.** Every pole of mass $m_n$ and residue $f_n^2$ adds $4f_n^2/(v^2m_n^4)$. The lightest poles of the exact spectral function give a lower bound on $T$.
* **A case outside.** A Dirac doublet with two different masses inserted by hand has a conserved neutral current. Its moment diverges, and the counterterm leaves the sign free.
* **Two adjacent hypercharges.** A mixing between them makes $S_3\ne0$. Then (1) is a difference of two positive numbers, and positivity of the spectrum does not decide the sign. If the heavier multiplet carries a conserved number and the light one is a fermion doublet, integrating out the heavy one leaves an isotriplet mass. The term with the logarithm of the mass ratio is then positive. The other matching terms are not analysed here.
* **Equality.** $T=0$ is one condition on a moment. Equal spectral densities in the two channels are sufficient. Two sectors with opposite signs, as in §4, can cancel without this equality.

## 3. A solvable binding force

Take $N$ copies of the scalar doublet and an attractive or repulsive contact force in the colour-singlet channel, isospin invariant and of order $1/N$. At large $N$ the correlator is a chain of bubbles,

$$
 D(q)=\frac{\delta_0^2\thinspace\Pi(q)}{1+g\thinspace\Pi(q)},\qquad \Delta=m_+^2-m_0^2=\frac{\delta_0}{1+g\thinspace\Pi(0)} ,
$$

where $\Pi$ is the two-body bubble and $\delta_0$ the bare splitting. The second formula is the gap equation. The contact force is an effective one with a cutoff, and we assume $1+g\Pi(q)\gt0$ at spacelike $q$ below it. It follows that

$$
 -D'(0)=\Delta^2\left(-\Pi'(0)\right) .                                                              \tag{2}
$$

The connected part is a positive norm by (1), and at fixed physical masses it leaves $\alpha T$ at the one-loop value. If the force produces a bound state of squared mass $w$, its share of $\alpha T$ is

$$
 \frac{\left[\Pi(-w)-\Pi(0)\right]^2}{w^2\thinspace\Pi'(-w)\thinspace\Pi'(0)}\le1 ,
$$

by the Cauchy–Schwarz inequality for the density of the cut.

| $w$ over threshold | $0.05$ | $0.5$ | $0.9$ | $0.99$ |
|:--|:--:|:--:|:--:|:--:|
| share of the bound state | $1.000$ | $0.968$ | $0.718$ | $0.319$ |

The values are for equal masses of the constituents. A squared mass ratio of $100$ changes them to $1.000$, $0.970$, $0.733$ and $0.339$.

## 4. A negative example

Let $\Phi$ be a second scalar doublet of hypercharge $\frac12$ without expectation value, with

$$
 \lambda_4|H^\dagger\Phi|^2+\tfrac12\lambda_5\left[(H^\dagger\Phi)^2+{\rm h.c.}\right] .
$$

The neutral field splits into two real fields, and $S_3$ is proportional to $\lambda_5$. With the function $F(a,b)=a+b-\frac{2ab}{a-b}\log\frac ab$ the known result is

$$
 \alpha T=\frac{F(m_\pm^2,m_H^2)+F(m_\pm^2,m_A^2)-F(m_H^2,m_A^2)}{32\pi^2v^2}
 =\frac{(\lambda_4^2-\lambda_5^2)\thinspace v^2}{192\pi^2M^2}+O(M^{-4}) .                                        \tag{3}
$$

The leading term is fixed by the connected four-point function of two Higgs fields and two new fields at zero momentum. It has either sign. At $|\lambda_4|=|\lambda_5|$ a custodial symmetry sets $T$ to zero.

**The failed hypothesis.** In the Higgs background $\lambda_5$ gives a mass term $\Phi\Phi$, which mixes $\Phi$ with its conjugate. In the language of the one-loop note, the two-point function then has a component of hypercharge difference one and weak isospin one. This component has the coefficient $-\frac12$. A binding force that acts on fields with a conserved number does not generate such a pairing without the Higgs field. With it the pairing is allowed at second order in $v$ for a bound doublet that is colourless, has hypercharge $\frac12$ and carries no conserved number. Such a doublet has the quantum numbers of $H$ and needs a calculation of $\lambda_4^2-\lambda_5^2$.

## 5. The lifted octets

The [octet sector](OCTET-RESPONSE.md) cancels its contribution to the gluon amplitude and is left with a lower bound on $T$ at one loop, $0.19$ for one doublet and $0.063$ for three copies at $1$ TeV. The mixing there has $S_3\neq0$, so both currents are broken and Proposition 1 does not apply. The constituents are heavy and coloured, and the first strong correction decides whether the sign is safe.

**Setting.** The bound counts complete supermultiplets. It is approached for equal doublet and singlet masses $M$ and small mixing. There the two charged states have the masses $M\pm\delta$, and at leading order in $\delta/M$

$$
 \alpha T=\frac{d_R}{8\pi^2v^2}\thinspace\frac{\delta^4}{M^2}
$$

with the dimension $d_R$ of the colour representation. The fermions give $\frac45$ of this value and the scalars $\frac15$. We add the strong interaction to first order, with masses that respect supersymmetry and a gluino much lighter than $M$.

**Proposition 2.** To first order in the strong coupling and to leading order in the mixing

$$
 T=T_{\rm one\ loop}\left(1+2\thinspace\frac{C_R\thinspace\alpha_s}{\pi}\right),                                             \tag{4}
$$

where the one-loop value is written in the two charged pole masses, $M=\frac12(m_++m_-)$ and $\delta=\frac12(m_+-m_-)$. In the running masses at the scale $\mu=M$ in dimensional reduction the correction is zero.

*Proof.* For supersymmetric masses the weak boson masses are second derivatives of the effective Kähler potential in the background of the Higgs and vector superfields. The strong interaction does not see flavour, so this potential is $\operatorname{Tr}f(\mathcal M^2)$ with the squared mass matrix $\mathcal M^2=e^{-2V}Me^{2V}M$. For $f=x^n$ the difference of the $W_1$ and $W_3$ terms at order $\delta^4$ is $P(n)\thinspace\delta^4M^{2n-4}$ with

$$
 P(n)=-\tfrac12\thinspace n^2(n-1) .
$$

Derivatives with respect to $n$ at $n=1$ give the terms with logarithms: $x\ln x$ has $P'(1)=-\frac12$, and $x\ln^2x$ has $P''(1)=-2$. With $L=\ln(x/\mu^2)$ and $\hat g=C_Rg^2/16\pi^2$ the potential per Dirac pair is

$$
 -\frac{d_R}{16\pi^2}\Big[x\thinspace(L-1)-\hat g\thinspace x\thinspace(2L^2-8L+10)\Big] .
$$

The coefficient of $L^2$ follows from the running of the mass. The rest is the [two-loop function](https://arxiv.org/abs/hep-th/0511004) of one massless and two equal masses. At $\mu=M$ the two-loop term is proportional to $2P''(1)-8P'(1)=0$. The pole mass is $m=\mathcal M\thinspace[1+\hat g\thinspace(4-2L)]$. At $\mu=M$ the mean pole mass exceeds the running mass by the factor $1+4\hat g$, and the splitting $\delta$ is the same in both. So $\delta^4/\mathcal M^2=(\delta^4/M^2)(1+8\hat g)$, which is (4). $\square$

The script confirms (4) with the components of the multiplets, that is with gluon, gluino and quartic coupling in a constant weak background. The poles at $d=4$ cancel. It also gives the parts. Gluon exchange between the fermions alone has the coefficient $\frac{25}{12}$ in the charged pole masses, for every value of the gauge parameter. Gluon exchange between scalars has $\frac94$ for a splitting inside the doublet, $\frac52$ for a mixing and $\frac{35}{12}$ for supersymmetric masses, at fixed physical masses and mixing. The value $\frac94$ agrees with the [published formula for scalar quarks](https://arxiv.org/abs/hep-ph/9710438) at equal masses.

**Consequence.** With $C_R=3$ and $\alpha_s(1\thinspace\mathrm{TeV})=0.0885$ the correction (4) is $+17$ percent. At fixed masses and mixing the bound rises to $0.22$ for one doublet and to $0.074$ for three, and the sign is safe. The known case of top and bottom has the coefficient $-\frac12(1+\pi^2/3)=-2.1$ in the pole mass and is a poor guide, since there one mass is zero and the coupling is chiral. Three effects are left out: the mass of the gluino, the soft masses of the scalars, and the strong corrections to the relation between the mixing and the gluon amplitude. The last one changes the size of the bound and leaves its sign.

The bound holds in the class of that note, with positive Hermitian charged masses and unmixed neutral components of the doublets. There the cancellation in the Higgs amplitude leaves a positive weak response. A mixed neutral sector evades it, as section 6 of that note shows.

## 6. Novelty

| Result | Novelty judgment |
|:--|:--|
| Ward identity, spectral representation, $T$ of a second doublet | **Textbook.** Formula (3) and its sign are known from the literature on inert doublets. |
| Formula (1) for a sector bound by an arbitrary force | **Known** in substance. Dispersive representations of $T$ in strongly coupled sectors are in use, for example in [arXiv:1111.3534](https://arxiv.org/abs/1111.3534) and [arXiv:1212.6769](https://arxiv.org/abs/1212.6769). |
| Proposition 1, positivity to all orders in the binding force | **New here to our knowledge** as a statement about composite currents. We made no systematic search. |
| Chain of bubbles: one-loop value at fixed masses and share of the bound state | **Exercise.** |
| Strong correction (4) for supersymmetric multiplets with small mixing | **New number, standard method,** as far as we know. The correction for chiral doublets and for scalar quarks is in the literature. No systematic search. |

**What stays open.** The effect of the gluino mass and of soft scalar masses on (4), and the strong correction to the relation between the mixing and the gluon amplitude. The sign for two adjacent hypercharges when both masses are of the order of the confinement scale. A lattice calculation of the two moments in (1) would decide it, and no weak gauge field is needed for that.
