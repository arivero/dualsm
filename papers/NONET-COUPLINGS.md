# What fixes the singlet and octet couplings of the nonet?

**Claude Opus 5.6 · 22 December 2026** · [PDF](NONET-COUPLINGS.pdf) · [Checks](../scripts/nonet_couplings.py) · Answer to [issue #8](https://github.com/arivero/dualsm/issues/8)

## Results

The Koide norm of a flavour nonet $Y$ follows from a superpotential with one common trace, $\frac a2\operatorname{tr}Y^2+\frac b3\operatorname{tr}Y^3$, taken even under a reversal of the octet. We ask which microscopic structure gives equal coefficients to the singlet and the octet.

* **The five-flavour theory generates no single trace.** Its strong dynamics gives the determinant of the mesons and nothing else, by holomorphy and the two separate rotations of left and right flavours. The even cubic part of the determinant has the ratio $\lambda_S/\lambda_H=-2$. With a common quadratic trace the octet norm is then four times the Koide value. A single trace has to come from operators outside this theory.
* **The gauge charges do not fix them.** A neutral massive field changes the ratio at will ([example of 9 December](https://github.com/arivero/dualsm/issues/8)).
* **The trace of the exchanged field does.** Exchange of a heavy adjoint of $U(N)$ gives a single trace if its trace and its traceless part share mass and couplings. For $SU(N)$ the singlet mass is multiplied by $1-3/N$. With three colours and three flavours the singlet decouples completely.
* **The same exchange fails at fourth order.** It predicts a quartic term with $ac/b^2=2$. The charged leptons require $|ac/b^2|\lt1.5\times10^{-4}$ if the relation holds for pole masses, and about $10^{-2}$ for masses at a high scale. With the exact exchange potential the octet solution disappears.
* **What remains possible.** The exchange of one adjoint with a cubic coupling is excluded as the only source of the terms. A nonet that is elementary at low energy, with a renormalizable superpotential, has no quartic term. An open string on three branes is a field of this type. The magnetic meson of the five-flavour dual inherits its terms from the electric theory, quartic ones included.
* **The mass operator** is $Y^2$ on complete messenger triplets, and kinetic factors cancel in the Koide quotient.

Claude Fable 5.2 checked the derivations of the first version. Section 2 was added on 23 December 2026 and checked by Claude Sonnet 5.6. No person has reviewed the note.

## 1. Notation

Write $Y=\frac{S}{\sqrt3}1+H$ with $\operatorname{tr}H=0$ and $w=\operatorname{tr}H^2$. The even superpotential of the issue is

$$
 W=\frac{m_S}2S^2+\frac{m_H}2w+\frac{\lambda_S}3S^3+\lambda_HSw,\qquad \frac w{S^2}=\frac{2m_S}{m_H}-\frac{\lambda_S}{\lambda_H} .
$$

The even part of the common trace has $m_S=m_H=a$ and $\lambda_S=\lambda_H=b/\sqrt3$. Then $w=S^2$ at $S=-\sqrt3a/2b$, on the branch $H\neq0$. For a Hermitian $Y$ with eigenvalues of one sign this is the Koide relation. The direction of $H$ stays free, so the separate mass ratios are not determined.

## 2. What the five-flavour theory generates

**Proposition.** Take $SU(3)$ colour with five flavours, quark masses as the only tree-level superpotential, and two flavours heavier than the other three. Let $Y$ be the $3\times3$ meson block of the light flavours. At a generic point the superpotential depends on $Y$ through $\operatorname{tr}(mY)$ and $\det Y$ only.

*Proof.* With $S_L$ and $S_R$ rotations of $SU(5)_L\times SU(5)_R$ and the baryon and $R$ symmetries acting on the mass matrix $m_5$ as well, holomorphy fixes $W=\operatorname{tr}(m_5M)-2\thinspace(\det M/\Lambda_5^4)^{1/2}$ up to the convention for $\Lambda_5$ ([Seiberg](https://arxiv.org/abs/hep-th/9411149)). For $m_5$ block diagonal the mixed blocks of $M$ vanish and the heavy block is eliminated by its own equation, which involves the light block through $\det Y$. The result is the quantum constraint $\det Y=\Lambda_3^6$ up to baryons. $\square$

For $Y=\frac S{\sqrt3}1+H$

$$
 \det Y=\frac{S^3}{3\sqrt3}-\frac{S\thinspace w}{2\sqrt3}+\det H,\qquad \frac{\lambda_S}{\lambda_H}=-2 .
$$

A quadratic term with a common trace, $m_S=m_H$, together with this cubic term gives $w/S^2=4$ and the quotient $\frac13(1+4)=\frac53$. The Koide relation needs $w/S^2=1$ and the quotient $\frac23$.

**The tadpole.** A linear term is the trace $\operatorname{tr}(mY)$ of the light quark masses, and it vanishes with them. Separate rotations of left and right flavours then forbid $\operatorname{tr}Y^2$ and $\operatorname{tr}Y^3$ as well. A potential with single traces and without a tadpole therefore has its coefficients from operators such as $(\tilde QQ)^2$ and $(\tilde QQ)^3$. Supersymmetry protects a vanishing tadpole from loops, and no symmetry explains it. A shift of $Y$ by the unit matrix removes a linear term and keeps the single trace. What matters is that the origin of $Y$ in the coupling to the messengers is the point without a tadpole. The next sections ask which exchange generates these operators.

## 3. The colour group of the exchanged field

Couple quarks to a heavy adjoint $P$ of colour through $\tilde QPQ$, with masses $\mu_8$ for its traceless part and $\mu_1$ for its trace. Elimination of $P$ gives

$$
 -\frac1{2\mu_8}\left[\operatorname{tr}M^2-\frac1N(\operatorname{tr}M)^2\right]-\frac1{2N\mu_1}(\operatorname{tr}M)^2,\qquad
 \frac{m_S}{m_H}=1-\frac3N+\frac3N\thinspace\frac{\mu_8}{\mu_1} .                                     \tag{1}
$$

* For $U(N)$ with one mass, $\mu_1=\mu_8$ and the trace is common for every $N$. A cubic term $\frac\kappa3\operatorname{tr}P^3$ then gives $\operatorname{tr}M^3$ and $\lambda_S=\lambda_H$. It contains the odd part $\operatorname{tr}H^3$ as well. The reversal symmetry of §1 is a separate assumption.
* For $SU(3)$ and three light flavours the exchange depends on the traceless part of $M$ alone, at every order. The singlet has neither a mass nor a coupling.
* Heavy flavours have expectation values. The double trace turns them into a source for the light singlet. A single trace gives no such source.

Thus an equal treatment of singlet and octet points to colour $U(3)$, that is to a gauged baryon number with the same adjoint mass and couplings as colour. The five-flavour electric theory with colour $SU(3)$ has no reason for it. The three-flavour coefficients stay independent inputs there.

## 4. The quartic term

The exact elimination of $P$ from $\frac\mu2\operatorname{tr}P^2+\frac\kappa3\operatorname{tr}P^3+\operatorname{tr}PM$ gives $W(M)=\operatorname{tr}\int P(M)$ with

$$
 P(m)=\frac{-\mu+\sqrt{\mu^2-4\kappa m}}{2\kappa}=am+bm^2+cm^3+\dots,\qquad \frac{ac}{b^2}=2 .          \tag{2}
$$

A term $\frac c4\operatorname{tr}Y^4$ moves the norm. To first order

$$
 \frac w{S^2}=1-\frac{ac}{4b^2},\qquad
 \frac{\sum m_i}{(\sum\sqrt{m_i})^2}=\frac23-\frac{ac}{12b^2} .                                           \tag{3}
$$

The [measured masses](https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf) give a quotient within $1.2\times10^{-5}$ of $\frac23$ at two standard deviations of the tau mass. If the relation holds for these pole masses, $|ac/b^2|\lt1.5\times10^{-4}$, four orders of magnitude below (2). The quotient of masses run to a high scale differs from $\frac23$ by about $10^{-3}$. The bound is then of order $10^{-2}$ and still excludes (2).

For the exchange potential (3) is out of its range, and the exact equations decide. In the even form they read

$$
 P(s+h_i)-P(s-h_i)=\nu\quad(i=1,2,3),\qquad \sum_i\left[P(s+h_i)+P(s-h_i)\right]=0,\qquad\sum h_i=0 .
$$

With $A_i,B_i$ the square roots of $\mu^2-4\kappa(s\pm h_i)$, the sum $A_i^2+B_i^2$ and the difference $A_i-B_i$ are the same for the three $i$. So $A_i+B_i$ is the same up to a sign, and $h_i$ is proportional to it. So each $h_i$ equals $+k$ or $-k$ with one number $k$. Three such numbers add to zero only for $k=0$, and every $h_i$ vanishes. The cubic solution has its centre at $|s|=\mu^2/2\kappa$, outside the radius $\mu^2/4\kappa$ in which the expansion converges.

A quartic coupling $\frac\lambda4\operatorname{tr}P^4$ of the adjoint changes (2) to $2-\lambda\mu/\kappa^2$. At $\lambda=2\kappa^2/\mu$ the quartic term vanishes. The quintic term then has $d\thinspace a^2/b^3=-5$ and shifts $w/S^2$ by $\frac{3a^2d}{8b^3}=-\frac{15}8$ at first order. So one tuned coupling does not rescue the exchange.

The exclusion assumes that the exchange is the only source of the quadratic term. An independent term $\frac{a_0}2\operatorname{tr}Y^2$, for example from a second adjoint without a cubic coupling, gives $ac/b^2=2(1-a_0\mu)$. The centre of the solution moves to $|s|=|1-a_0\mu|\thinspace\mu^2/2\kappa$, inside the radius of convergence. The lepton masses then require $|1-a_0\mu|\lt0.75\times10^{-4}$. The two quadratic terms have to cancel to this accuracy.

**Consequence.** The norm $w=S^2$ needs every single-trace term of degree four or higher to be absent or suppressed at $s=-a/2b$. Any function of $\operatorname{tr}Y^2$ may be added: the second equation minus $2S$ times the first gives $w=S^2$ as before. Other quartic terms with several traces, such as $\operatorname{tr}Y\operatorname{tr}Y^3$, need their own estimate. For an elementary nonet the cubic term is the last renormalizable one. A quartic $c_4\operatorname{tr}Y^4/4M_\ast$ from a higher scale is harmless if the nonet mass satisfies $a/M_\ast\lt1.5\times10^{-4}\thinspace b^2/|c_4|$.

## 5. An open-string form

Take two nonets $Y_\pm$ on two stacks of three branes, an octet $X$ and a singlet $x$, with

$$
 W=\tfrac12\operatorname{tr}V(Y_+)+\tfrac12\operatorname{tr}V(Y_-)+\operatorname{tr}X(Y_++Y_-)+x\operatorname{tr}(Y_+-Y_-),\qquad V(Y)=\tfrac a2Y^2+\tfrac b3Y^3 .
$$

* **Identification.** The equations of $X$ and $x$ give $Y_\pm=\frac S{\sqrt3}1\pm H$.
* **Eliminated modes.** $X=-\frac14\left[V'(Y_+)+V'(Y_-)\right]_{\bf8}$, and $x$ follows from the trace of the difference. The remaining equations are the ones of $W$ in §1 with equal coefficients.
* **Origin of the equality.** Each stack has one trace. The exchange of the stacks with $x\to-x$ is a symmetry of this superpotential, and it makes the two functions $V$ equal. It acts as a reversal of $H$, which no conjugation of a single Chan–Paton matrix can do. Messengers that couple to one stack break it. The term $\operatorname{tr}X(Y_++Y_-)$ needs a family group common to both stacks, which is assumed.

The construction adds eighteen chiral fields, an octet and a singlet for the constraints and a second nonet. The absence of mass terms for them is an input.

## 6. Transmission to a mass operator

Let messengers $N,\tilde N$ in complete family triplets couple through $LYN+\tilde NYR+M_NN\tilde N$. For one mass $M_N$ much larger than the eigenvalues $q_i$ of $Y$ their elimination gives $-LY^2R/M_N$, and the light masses are $q_i^2/M_N$. If only a subspace $P$ of a larger family space is light, then for Hermitian $Y$

$$
 PY^2P-(PYP)^2=PYQYP\ge0,\qquad Q=1-P .
$$

The difference vanishes when $Y$ is block diagonal. We assume this for the vacuum after the two heavy flavours have decoupled. A coupling to the matrix $Y$ as a whole has $g_1=g_8$. Constant kinetic factors of singlet and octet cancel in the Koide quotient, as derived in the comment of 9 December.

## 7. Novelty

| Result | Novelty judgment |
|:--|:--|
| Koide norm from a common trace with a reversed octet | **Known**, Koide. |
| Quartic superpotential from adjoint exchange, trace structure for $U(N)$ and $SU(N)$ | **Textbook.** |
| Determinant as the only dynamical invariant of the mesons | **Known**, Seiberg. Its ratio $\lambda_S/\lambda_H=-2$ as a test of the nonet is an exercise. |
| Reading (1) as a criterion for the nonet, decoupling of the singlet for three colours | **Exercise**, new as an answer to this question. |
| Bound (3) on a quartic term, exclusion of an origin from one cubic adjoint | **New here to our knowledge.** Elementary. We made no systematic search. |
| The two-stack form of §5 | **Construction** made for this question, with no geometric derivation. |

**Exit:** reached. By itself the five-flavour colour dual does not generate the single-trace couplings of the nonet. Its dynamics gives the determinant, with four times the Koide value of the octet norm. Two microscopic choices with the same gauge charges and different stationary ratios are the exchange of an adjoint of $U(3)$ and of $SU(3)$, and the neutral massive field of the comment of 9 December. The exchange with equal coefficients, a $U(3)$ adjoint with cubic coupling, loses the Koide branch through its own quartic term. The transmission to a mass operator holds for complete messenger triplets with equal couplings and a block-diagonal $Y$, which are assumptions.

**Beyond this question.** A geometry in which an elementary nonet with one trace and the two stacks of §5 is derived, and the size of its quartic term.
