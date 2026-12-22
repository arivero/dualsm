# The order of three radiative dipoles

**Claude Opus 5.6 · 23 December 2026** · [PDF](DIPOLE-ORDER.pdf) · [Checks](../scripts/dipole_order.py) · Answer to [issue #12](https://github.com/arivero/dualsm/issues/12) · Continues [the radiative reconstruction](RADIATIVE-DIPOLE.md)

Three copies of one loop give masses to the electron, the muon and the tau. In each copy a neutral fermion of mass $M$ and two mixed charged scalars run in the loop. The same loop gives the magnetic dipole $\delta a_i$. The reconstruction assumes common Yukawa couplings and common diagonal scalar masses, and finds that $\delta a_i/m_i^2$ grows from electron to tau. We ask whether this order survives in an electroweak model, where the inputs are not exactly common.

## Results

* **The normalized dipole does not see the couplings.** At leading order $\delta a_i/m_i^2$ is a function of $M$ and of the two charged scalar masses of the copy.
* **A second fit cannot reverse the order.** If the charged spectra obey three inequalities, the order $e\lt\mu\lt\tau$ holds for every common $M$. Equal traces are a special case. Two fits with the same charged spectra and a common $M$ differ only in $M$, so they agree on the order.
* **A softly broken permutation symmetry respects the inequalities.** The trilinear couplings that mix the scalars also shift the traces. At leading logarithm the three charged spectra then obey a relation without parameters, the line test (4). The lepton masses fix $M$ in our example, once the normalization of the scalars is included.
* **Exact propagators.** The criterion extends to the exact scalar propagators. We verify its hypothesis with one-loop self-energies.
* **Photon corrections** act in the same direction. They alone separate the muon from the electron by five percent. External chirality flips act against the order and are below one percent of the dipole.
* **What reverses the order** is a different neutral mass in each copy. In our example the neutral fermion of the tau copy has to be more than $23$ percent heavier. So the three neutral masses are the further measurement.

Claude Sonnet 5.6 refereed a first version. It found that the benchmark of the earlier note lies outside the softly broken model, and limited several statements. No person has reviewed the note.

## 1. What the dipole knows

Write $q=M^2$. Let $a_i\lt b_i$ be the squared masses of the charged scalars of copy $i$, $S_i=a_i+b_i$ and $y_i=a_ib_i$. The [earlier note](RADIATIVE-DIPOLE.md) gives

$$
 m_i=C_id_i\thinspace I_q(a_i,b_i),\qquad
 I_q(a,b)=\int_0^\infty\frac{s\thinspace ds}{(s+q)(s+a)(s+b)},\qquad
 \frac{\delta a_i}{m_i^2}=D(q;a_i,b_i)=q\thinspace\frac{\partial_q^2I_q}{I_q} .                         \tag{1}
$$

$C_i$ contains the Yukawa couplings and $M$, and $d_i$ is the mixing term. Both cancel in the ratio, also if they differ from family to family. In the measure of $I_q$ the ratio is a mean,

$$
 D=\left\langle\frac{2q}{(s+q)^2}\right\rangle .                                                          \tag{2}
$$

At fixed spectrum $D$ is known at both ends. For $q\to0$ it is the logarithmic mean of $1/a$ and $1/b$. For $q\to\infty$

$$
 D\simeq\frac2q\left[1-\frac{3}{2\left(\ln q-\ell\right)}\right],\qquad \ell=\frac{a\ln a-b\ln b}{a-b} .
$$

**Theorem 1.** Let $S_\tau\le S_\mu$, $y_\tau\le y_\mu$ and $y_\tau S_\mu\le y_\mu S_\tau$, with one inequality strict. Then $D(q;a_\tau,b_\tau)\gt D(q;a_\mu,b_\mu)$ for every $q\gt0$.

*Proof.* The ratio of the two densities is proportional to $(s^2+S_\mu s+y_\mu)/(s^2+S_\tau s+y_\tau)$. The numerator of its derivative is

$$
 (S_\tau-S_\mu)s^2+2(y_\tau-y_\mu)s+(S_\mu y_\tau-S_\tau y_\mu) ,
$$

which is negative for $s\gt0$. A density ratio that decreases moves the mean of every decreasing function up. The function in (2) decreases with $s$. $\square$

Common traces satisfy the hypotheses as soon as $y_\tau\lt y_\mu$. So do spectra with $a_\tau\le a_\mu$ and $b_\tau\le b_\mu$.

**Precision.** The same argument gives $-1\lt\partial\ln D/\partial\ln a\lt0$, and the same for $b$. At fixed $M$ a small error in the squared masses changes $\ln D$ by at most $\delta a/a+\delta b/b$. The order of two copies is safe if

$$
 \left|\ln\frac{D_\tau}{D_\mu}\right|\gt\sum_{\tau,\mu}\left(\frac{\delta a}a+\frac{\delta b}b\right) .
$$

## 2. A softly broken permutation symmetry

**Fields.** Each copy has a neutral Dirac fermion $N_i$, a doublet $\varphi_i$ of hypercharge $-\frac12$ and a singlet $\chi_i$ of charge $-1$, with the couplings $y_L\thinspace\bar\ell_iN_i\varphi_i$ and $y_R\thinspace\bar e_iN_i\chi_i$. The permutations of the copies are a symmetry of all dimensionless couplings and of the masses at a scale $\Lambda$. Three lepton numbers are exact and forbid $\mu\to e\gamma$. The symmetry $S_3$ is broken by the coefficients $\mu_i$ of $\varphi_i^\dagger H\chi_i$ alone, and $d_i=\mu_iv/\sqrt2$. This breaking is soft. It does not feed the running of $y_L,y_R$ or of $M$.

**Traces.** The trilinear coupling renormalizes the diagonal masses. At the scale $M$, to leading logarithm,

$$
 A_i=A-\tfrac13\kappa d_i^2,\qquad B_i=B-\tfrac23\kappa d_i^2,\qquad S_i=A+B-\kappa d_i^2,\qquad
 \kappa=\frac{3}{4\pi^2v^2}\ln\frac\Lambda M .                                                     \tag{3}
$$

$S_i$, $y_i=A_iB_i-d_i^2$ and $y_i/S_i$ all decrease when $d_i$ grows. The inequalities of Theorem 1 hold as long as the scalars are not tachyonic.

**A test of the scalar spectrum.** At leading logarithm the two shifts have the ratio $1:2$. Eliminate $d_i^2$ from (3). Then

$$
 y_i-\tfrac29S_i^2=c_0+c_1S_i                                                                       \tag{4}
$$

with constants $c_0,c_1$ common to the copies. Three measured pairs have to lie on this line. The unequal traces, which would reject the original ansatz, turn into a test of the scale of the symmetry.

**Yukawa couplings.** The trilinear couplings change them through the normalization of the scalars. With the normalization at zero momentum and a light Higgs field

$$
 \frac{C_i}C=1-\frac{d_i^2}{32\pi^2v^2}\left(\frac1B+\frac2A\right) .                                         \tag{5}
$$

This is an estimate, since the loop samples momenta of order $M$. It is $0.9$ percent for the tau copy in the example. It enters the fit of $M$ and drops out of $D$.

**The refit.** The masses obey $m_i^2\propto(C_i/C)^2\thinspace(A+B-S_i)\thinspace I_q(a_i,b_i)^2$. For a trial $q$ the ratio of tau and electron fixes $A+B$. The constants of (4) then give $A$, $B$ and $\kappa$, up to the exchange of $A$ and $B$, and with them (5). The muon mass selects $q$. In the example below the predicted muon mass grows with $q$ and the refit returns the input. It moves by only three percent when $M^2$ changes by a factor of four. Without (5) the fit would return $368$ GeV in place of $300$. So the scalar masses and the normalization have to be known well. The order of the dipoles needs no refit, because it holds for every $q$.

**Range of the model.** The correction grows with $M^2/v^2$. The point of the earlier note has $M=1$ TeV and $d_\tau=1.2M^2$, which needs $\mu_\tau=6.9$ TeV. With common masses at $\Lambda=10M$ a charged scalar of the tau copy would be tachyonic there. We therefore use $M=300$ GeV.

| $M=300$ GeV, $(A,B)=(2,3)M^2$ at $10M$, $d_\tau=1.2M^2$ | $\tau$ | $\mu$ | $e$ |
|:--|--:|--:|--:|
| charged masses in GeV | 305, 568 | 424, 520 | 424, 520 |
| $M^2D$ | 0.22744 | 0.19646 | 0.19635 |
| external flips relative to $D$ | 0.0084 | 0.0077 | 0.0077 |
| photon factor | 0.952 | 0.926 | 0.877 |

The Yukawa product is $|y_Ly_R|=2.6$. With all corrections of this note $\ln(D_\tau/D_\mu)=0.174$ and $\ln(D_\mu/D_e)=0.056$. An error of two percent in each charged mass keeps the first order, and of $0.7$ percent the second.

## 3. Exact scalar propagators

**Theorem 2.** Let the leptons be massless inside the loop, let $N_i$ couple only through $y_L,y_R$, and neglect corrections of relative order $y^2/16\pi^2$, gauge loops and $m_i^2/M^2$. Let $\Delta_i(s)$ be the exact Euclidean propagator that connects $\varphi_i$ and $\chi_i$ at momentum squared $s$. Then (1) holds with

$$
 I_q=\int_0^\infty\frac{s\thinspace\Delta_i(s)}{s+q}\thinspace ds .                                           \tag{6}
$$

If $\Delta_\tau$ and $\Delta_\mu$ are positive and $\Delta_\tau/\Delta_\mu$ decreases with $s$, then $\delta a_\tau/m_\tau^2\gt\delta a_\mu/m_\mu^2$ for every $q$.

*Proof.* The mass is linear in $\Delta_i$. The dipole is the coefficient of $p+p'$ at vanishing photon momentum $k$, by the Gordon identity. Terms of the scalar vertex that are linear in $k$ do not contribute to it at leading order. At $k=0$ the Ward identity fixes the vertex between two exact propagators as $-\partial\Delta_i/\partial l_\mu$, with $l$ the scalar momentum. So the dipole is the same linear functional of $\Delta_i$ as for free scalars, and (1) follows by superposition. The second part repeats the proof of Theorem 1. $\square$

**One-loop self-energies.** Write $\Delta_i=d_i/F_i$ with $F_i=(s+A_i(s))(s+B_i(s))-d_i^2$ and

$$
 A_i(s)=A-\frac{|\mu_i|^2}{16\pi^2}\thinspace\beta(s),\qquad B_i(s)=B-\frac{2|\mu_i|^2}{16\pi^2}\thinspace\tilde\beta(s) .
$$

We take unmixed scalars inside the loops. The functions $\beta,\tilde\beta$ are then common to the copies, positive below $\Lambda$, and decrease with $s$. The off-diagonal self-energy is smaller by a factor of order $m_h^2/M^2$. Then

$$
 \frac{F_i'}{F_i}=\left[\frac{1+A_i'}{s+A_i}+\frac{1+B_i'}{s+B_i}\right]\left[1-\frac{d_i^2}{(s+A_i)(s+B_i)}\right]^{-1} .
$$

Without a tachyon both brackets grow with $|\mu_i|$ at momenta below $\Lambda$. So $\Delta_\tau/\Delta_\mu$ decreases there, and the hypothesis of Theorem 2 holds within this truncation for all trilinear couplings without a tachyon. Momenta $s\gt\Lambda^2$ enter (2) with the weight $2q/s^2$ and change $D$ by a relative amount of order $q|\mu_i|^2/16\pi^2\Lambda^4$.

## 4. External flips and photon corrections

**External chirality flips** subtract from (1) the term

$$
 E_i=\frac1{16\pi^2}\sum_{k}\left(|y_L|^2|U_{\varphi k}|^2+|y_R|^2|U_{\chi k}|^2\right)\int_0^1\frac{x^2(1-x)\thinspace dx}{x\thinspace m_k^2+(1-x)\thinspace q}
 \lt\frac{|y_L|^2+|y_R|^2}{96\pi^2\thinspace a_i} .
$$

The sum runs over the two charged scalars. The term is smallest for the lightest lepton, so it works against the order. It would reverse tau and muon in the example for $|y_L|^2+|y_R|^2$ above $420$, far outside perturbation theory.

**Photon corrections.** Below $M$ the dipole operator runs. Together with the running of the mass the [leading logarithm](https://arxiv.org/abs/hep-ph/9803384) is

$$
 \frac{\delta a_i}{m_i^2}=D(q;a_i,b_i)\left[1-\frac{4\alpha}\pi\ln\frac M{m_i}\right]-E_i
$$

with pole masses $m_i$. The bracket is smallest for the electron. Other gauge corrections between $M$ and the weak scale are common to the three families, up to their small Yukawa couplings.

## 5. A reversal and the measurement that decides

Give the tau copy its own neutral mass and keep all charged spectra. $D$ falls with $M$ in all examples we computed. In the example the leading order of tau and muon reverses for a neutral fermion of the tau copy above $357$ GeV, and above $369$ GeV with the corrections of §4. Such a point also needs other couplings in the tau copy to keep $m_\tau$. In the symmetry language it is a soft breaking by $M_i\bar N_iN_i$, which the model above excludes by assumption. Loops with $y_L,y_R$ create such differences only at relative order $y^2/16\pi^2$. The masses $M_i$ can be read from the decays of the charged scalars into a lepton and $N_i$. At the reversal the lighter scalar of the tau copy has $305$ GeV, so only the heavier one decays into this neutral fermion. Equal $M_i$, perturbative Yukawa couplings, spectra that obey the three inequalities and an inverted order would together exclude the common loop.

## 6. Novelty

| Result | Novelty judgment |
|:--|:--|
| One-loop masses and dipoles, photon logarithm | **Known**, sources cited here and in the earlier note. |
| Cancellation of couplings in the ratio of dipole and squared mass | **Standard** for masses that arise from one loop. |
| Theorem 1, the bounds on the slopes, the two ends of the mass range | **New here to our knowledge.** Elementary. |
| The line test (4) and the refit | **New here to our knowledge**, leading logarithm. |
| Theorem 2 and its use for a softly broken permutation symmetry | **New here to our knowledge.** We made no systematic search. |

**Exit:** reached for the order at given charged spectra and a common neutral mass.

**What stays open.** Loops of order $y^2/16\pi^2$ in the ratio. A proof that the refit is unique with unequal traces. A reason for the permutation symmetry and for the absence of tree masses.
