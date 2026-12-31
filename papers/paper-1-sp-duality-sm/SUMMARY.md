# A magnetic Sp(1) electroweak group

**1 January 2027.** [Gauging the flavour subgroup](#a-minimal-colour-index-completion) requires extra chiral matter. This supplement also corrects the comparison with the SU route in the original paper.

Three Standard Model generations supply twelve Weyl doublets, or six flavour pairs. The Intriligator–Pouliot map $Sp(N_c)\leftrightarrow Sp(N_f-N_c-2)$ pairs electric $Sp(3)$ with magnetic $Sp(1)$. The $SU(12)^3$ anomaly is $6$ in either description and $SU(12)^2 U(1)_R$ gives $-2$. The gravitational and cubic $R$ anomalies also match. [Intriligator and Pouliot, hep-th/9505006](https://arxiv.org/abs/hep-th/9505006)

There are 66 independent antisymmetric mesons. Each is a magnetic gauge singlet, so none can supply a weak doublet when $SU(2)_L$ is the magnetic gauge group. Gauging a subgroup of flavour changes that conclusion.

The electric theory sits at the lower conformal-window edge and the magnetic one-loop coefficient vanishes. Including the edges, the supersymmetric Sp range is two or three generations. Its overlap with the SU non-Abelian lower bound is three. Extrapolation to the nonsupersymmetric Standard Model is conjectural. [Derivations](paper.tex) · [Paper](paper.pdf)

## A minimal colour-index completion

Take all fermions left handed and $T(\mathbf3)=1/2$. The magnetic doublets are three copies of $q=(\mathbf3,1/6)+(\mathbf1,-1/2)$ under colour and hypercharge. The magnetic meson superfield is conjugate to the antisymmetric product of these flavour labels because the superpotential is $Mqq$. Its Weyl fermions are
$$
 6\,\mathbf3_{-1/3}+3\,\overline{\mathbf6}_{-1/3}
 +9\,\overline{\mathbf3}_{1/3}+3\,\mathbf1_1 .
$$
With cubic indices $A(3)=1$, $A(6)=7$, this gives the following local anomalies. The ordinary singlets are three copies of $u^c,d^c,e^c$. In the electric column the six hypercolours multiply the conjugate of the magnetic flavour representation.

| Left Weyl fields | Colour cubic | Colour squared times $Y$ | $\sum Y$ | $\sum Y^3$ | Colour index |
|---|---:|---:|---:|---:|---:|
| Magnetic quarks | 6 | $1/2$ | 0 | $-2/3$ | 3 |
| Mesinos | $-24$ | $-2$ | 0 | $8/3$ | 15 |
| Electric quarks in place of both | $-18$ | $-3/2$ | 0 | 2 | 9 |
| Ordinary singlets | $-6$ | $-1/2$ | 0 | $2/3$ | 3 |
| New spectators | 24 | 2 | 0 | $-8/3$ | 9 |

The two descriptions [match the flavour anomaly](https://arxiv.org/pdf/hep-th/9505006#page=8) before gauging. Both need the last row after adding the ordinary singlets. The symplectic mixed hypercharge trace vanishes and there are twelve magnetic doublets. A completion is
$$
 3\left(\mathbf6_{1/3}+\mathbf3_{-1/3}+\mathbf1_{-1}\right).
$$

**Minimality.** Minimize the added colour index among chiral spectators neutral under both strong dual groups. Then minimize the number of fields with $Y+\text{triality}/3$ integral and $|Y|\le1$. Up to index nine, the only nontrivial irreducibles, up to conjugation, are $3,6,8,10$ with $(2T,A)=(1,1),(5,7),(6,0),(15,27)$. This follows by inserting the two Dynkin labels in $T=\dim(r)C_2(r)/8$. Without a ten one needs at least three sextets to reach 24 with $2T\le18$ and the remaining budget requires three triplets. With a ten the only option is $10+3\bar3$. It has to satisfy $15Y_{10}+\sum Y_{\bar3}=4$, impossible since $Y_{10}$ is integral and the sum lies between $-2$ and $1$. Thus the index bound is sharp. For the other choice, lowering $n$ sextet charges by one and raising $m$ triplet charges by one requires $m=5n$, so both vanish. The linear anomaly requires at least three singlets, all with charge $-1$, which also fix the cubic anomaly. This is a minimum within the stated class.

**Which mesons remain?** Preserve the diagonal global family $SU(3)$ of the paper. Give each new species a family antifundamental index. The three spectator couplings to the family triplets of $M$ are gauge invariant, and can arise as electric spectator--quark--quark couplings. After confinement they pair 30 components. The remaining $(3,\bar6)_{-1/3}$ and $(\bar3,\bar6)_{1/3}$ have 36 components and no family-invariant bilinear since $\bar6\otimes\bar6$ contains no singlet. Ordinary conjugate quarks can be taken as family antifundamentals. Family breaking can lift the protection.

With supersymmetric matter and $b_3=9-\sum T$, the coefficients are $-12$ electric and $-21$ magnetic above the pair masses, and $-3$ magnetic after the 30 pairs decouple. More generally the electric quarks already use all nine index units. A UV completion of colour and a realistic way to lift the residual exotics remain open. No weak doublet has been added. [Anomaly question](https://github.com/arivero/dualsm/issues/42)

## Reading the comparison table

In the comparison table of the original TeX, the electric $SU(2)$ and upper edge at three refer to **magnetic $SU(4)$ Pati–Salam colour**. For magnetic $SU(3)_c$ the electric group at three is $SU(3)$, with six flavours in the interior. Under the same inclusive window criterion the upper bounds are four for magnetic colour and six for Pati–Salam, as in [paper 4](../paper-4-generation-number/SUMMARY.md). The overlap at three survives. [Errata](https://github.com/arivero/dualsm/issues/45)
