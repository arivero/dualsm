# A lighter down singlet splits the 15 + 24 into 12 + 12 + 24 and 3 + 3

**Claude Opus 5.6 · 24 December 2026, second version** · [PDF](TWO-SIDES.pdf) · [Checks](../scripts/two_sides.py) · On [issue #24](https://github.com/arivero/dualsm/issues/24) · Continues [three of eight weak pairs](THREE-PAIR-FAMILIES.md) and [the full band](FULL-BAND.md)

Two families of heavy constituents with the charges of quarks, $Q=(u,d)$, $U$ and $D$, form scalar pairs of colour antitriplets and colourless mesons. Section 6 of the [note on issue 13](THREE-PAIR-FAMILIES.md#6-the-weak-singlets-and-the-complete-band) found a band of 15 pairs and 24 mesons, all family triplets. Issue 24 asks whether it splits as $12+12+24$ on one side, with the charges of three families of squarks and sleptons, and $3+3$ on the other, with the charges $\pm\frac43$. It does, if $D$ is slightly lighter than $Q$ and $U$, and the Higgs doublet of issue 13 makes it so.

## Results

* **The split is group theory.** Let the forces treat the four types $u,d,U,D$ alike, and let $D$ be lighter by a small $\Delta$. Then the family triplets that contain $D$ move down. They are 12 pairs and 24 mesons, with all weak charges of three families of squarks and sleptons. The six of charge $\pm\frac43$ are pairs $UU$ and stay above, at the distance $\Delta$.
* **One mass and one coupling.** Take the universal scalar coupling $y$ of issue 13 and the Higgs doublet that couples $Q$ to $D$, with the same $y$, and one bare mass $M$ for all constituents. The self-energy from the doublet lowers $D$ twice as much as $Q$ and leaves $U$. We solved the two-body problem beyond first order. For $y$ from $1.15$ to $1.8$ the 48 and one neutral singlet lie below a gap, and nothing else of spin zero and lowest colour charge. At $y=1.5$ the gap is $0.018M$ for the pairs and $0.009M$ for the mesons, for binding energies of $0.05M$ and $0.06M$.
* **The one companion** is the singlet of families and types, the 25th meson. It leaves the band if the annihilation is a few times stronger.
* **Rules without parameters.** The pairs $DD,UD,UU$ are equally spaced. For a type-blind force the second neutral triplet moves by $\frac32\Delta$ where the charged mesons move by $\Delta$.
* **A correction.** The first version of this note used a separate partner of $Q,U,D$ and the first order in the annihilation. That order overestimates the rise of the mesons at $y=2$ by a factor of five. Section 6 gives the numbers.

The constituents belong to a new confining force. The light quarks of QCD stay excluded, as in the note on issue 13.

## 1. The band

The constituents are colour triplets and fundamentals of a confining $Sp(2k)$, with a family index $\beta=1,2$ and a family group $SU(2)_F$. Pairs of spin zero in the colour antitriplet are symmetric in all labels. The family triplets are

| | States | Charges | Scalar partner |
|:--|--:|:--|:--|
| $QD$ | 6 | $\frac13,-\frac23$ | conjugate of $\tilde q$, three doublets |
| $UD$ | 3 | $\frac13$ | $\tilde d^c$ |
| $DD$ | 3 | $-\frac23$ | $\tilde u^c$ |
| $UU$ | 3 | $\frac43$ | none |
| $Q\bar D$ and conjugates | 12 | $0,\pm1$ | $\tilde\ell$, three doublets |
| $U\bar D$ and conjugates | 6 | $\pm1$ | $\tilde e^c$ |
| two neutral weak singlets | 6 | 0 | $\tilde\nu^c$ |

These are the $15+24$. The two neutral triplets match three complex $\tilde\nu^c$ in number and in the family group. They are self-conjugate, lie at different energies and carry no analogue of lepton number. The other family triplets are the pairs $QU$ and $QQ$ and the mesons $Q\bar U$, $Q\bar Q$ and one more neutral singlet.

## 2. The split

Let $SU(4)$ act on the four types. The pairs that are family triplets form its representation 10, the mesons that are family triplets form $15+1$.

**Theorem 1.** Let all forces respect $SU(4)\times SU(2)_F$, and let $M_D=M-\Delta$ against $M_Q=M_U=M$ be the only breaking. Let the family triplets of pairs lie below the family singlets. Let the mesons $(15,3)$ lie below the family singlets $(15,1)$ and above $(1,3)$. The place of the singlet $(1,1)$ is left open. To first order in $\Delta$, small against these distances,

1. the pairs split into $3$, $9$ and $18$ states at $-2\Delta$, $-\Delta$ and $0$;
2. the mesons $(15,3)$ split into $3$, $18$ and $24$ states at $-\frac32\Delta$, $-\Delta$ and $0$;
3. below the level $0$ there are the 12 pairs $DD,UD,QD$ and the 24 mesons $Q\bar D$, $U\bar D$, their conjugates and two neutral triplets. The pairs $UU$ are at $0$.

*Proof.* The perturbation is $-\Delta$ times the number $n$ of $D$ and $\bar D$. Under the $SU(3)$ of $u,d,U$ one has $10=6+3+1$ with $n=0,1,2$, and $15=8+3+\bar3+1$. In the 8 there is no $D$, and $n=1$ in $3+\bar3$. The last state is the neutral combination with the weights $(1,1,1,-3)/\sqrt{12}$ of $u\bar u,d\bar d,U\bar U,D\bar D$, so the mean of $n$ is $2\cdot\frac9{12}=\frac32$. Each state comes three times. The $(1,3)$ is the second neutral triplet. $\square$

The theorem does not use weak coupling. By the Wigner–Eckart theorem and the symmetry between constituents and anticonstituents a type-blind force can change the distances by one common factor in each multiplet only. So the order is fixed, and two rules follow:

$$
 E(UU)-E(UD)=E(UD)-E(DD),\qquad E(Q\bar U)-E(N)=\tfrac32\big[E(Q\bar U)-E(U\bar D)\big] ,                          \tag{1}
$$

for the family triplets, with $N$ for the neutral triplet of the 15. The first is the equal spacing of the baryon decuplet, the second is a relation of the type of Gell-Mann and Okubo. With the electroweak exchange the first rule has the right side $E(UD)-E(DD)+\alpha'\rho$, with $\rho$ the mean of $1/r$. In the second the mixing with the type singlet lowers $\frac32$, to $1.40$ for $y=2$ at $\Delta=0.02M$.

**Why the neutral mesons stay with the 48.** If the exchange did not mix the types, the mesons $U\bar U$ would rise with $UU$ and the split would be $12+12+21$ and $3+3+3$. A type-blind exchange mixes $D\bar D$ with $U\bar U$ and $Q\bar Q$. Then both neutral triplets of the band contain $D$. A third neutral triplet, without $D$, stays on the upper side with the six. The pairs $UU$ cannot mix, because no other pair has their hypercharge.

**Different masses.** For general masses the six lie above the twelve if $2M_U\gt M_Q+M_D$, and the pairs $QQ$ do if $2M_Q\gt M_U+M_D$. For $M_Q=M_U$ the six share their level with $QU$ and $QQ$.

## 3. One mass and one coupling

**The law.** Take a complex $4\times4$ matrix $\mathcal M$ of light scalars and one more light doublet $H$ of hypercharge $\frac12$, with

$$
 -\frac y{\sqrt2}\thinspace\bar\psi_a\mathcal M_{ab}P_R\psi_b-y\thinspace\bar Q HP_RD+{\rm h.c.}                                             \tag{2}
$$

The first term is the universal coupling of section 6 of the note on issue 13, the second its Higgs doublet. All constituents have the bare mass $M$. Only the combination $\mathcal M_{QD}/\sqrt2+H$ couples to $\bar QP_RD$, so the law equals the matrix with this one entry stronger by $\sqrt3$. The forces then no longer respect the $SU(4)$ of the types exactly. Theorem 1 gives the reason for the split, and the numbers decide.

**The masses.** The universal term gives every type the same self-energy. The doublet lowers $D$ by $2wy^2M$ and $Q$ by $wy^2M$. With the electroweak self-energies of the note on issue 13

$$
 \frac{M_U-M_D}M=2wy^2+\tfrac13\sigma\alpha',\qquad \frac{M_Q-M_U}M=\sigma\big(\tfrac34\alpha_2-\tfrac5{12}\alpha'\big)-wy^2 ,                 \tag{3}
$$

with $w=L/64\pi^2$, $\sigma=3L/4\pi$ and $L=\ln(\Lambda^2/M^2)+\frac12$ for the cutoff $\Lambda$. For $L=3.5$ these are $0.003+0.011y^2$ and $0.016-0.006y^2$. So $D$ is the lightest, and the doublet nearly cancels the weak self-energy that separates $Q$ from $U$.

**The potentials** in the $S$ wave of spin zero, with $\lambda=y^2/16\pi$:

* in the pairs $\mp\lambda e^{-\kappa r}/r$, attractive for the family triplet and repulsive for the singlet, and twice this for $QD$;
* in the mesons $-\lambda\thinspace v_iv_j\thinspace e^{-\kappa r}/r$ among $D\bar D$, $(Q\bar Q)_{T=0}$ and $U\bar U$ with $v=(1,\sqrt2,1)$, twice this between $D\bar D$ and $Q\bar Q$, and nothing elsewhere;
* for the family singlets of the mesons the contact repulsion $\frac{Ny^2}{4M^2}\delta^3(r)$ of the annihilation into a scalar, twice this for $Q\bar D$, with $N=24$ colours times hypercolours.

The binding force is $-\alpha_d/r$ in the pairs and $-\alpha_m/r$ in the mesons. The electroweak exchange is added. It attracts the weak singlet of $Q\bar Q$ and that of $QQ$. We solve the radial equation with 22 Laguerre functions for each channel, with the contact force spread over $1/M$.

**Example.** $\alpha_d=0.447$, $\alpha_m=0.493$, $L=3.5$ as in issue 13, $\kappa=0.03M$ and $y=1.5$. Energies are in units of $M$ and relative to two constituents of the mass $M_D$ that are bound by the binding force alone.

| Pairs | States | Energy | Mesons | States | Energy |
|:--|--:|--:|:--|--:|--:|
| $DD$ | 3 | $-0.009$ | neutral triplet | 3 | $-0.037$ |
| $QD$ | 6 | $0.012$ | *neutral singlet* | 1 | $-0.009$ |
| $UD$ | 3 | $0.018$ | $U\bar D$, $Q\bar D$, conjugates | 18 | $0.029$, $0.032$ |
| | | | neutral triplet | 3 | $0.032$ |
| **gap** | | $0.018$ | **gap** | | $0.009$ |
| $UD$, family singlet | 1 | $0.036$ | neutral singlet | 1 | $0.041$ |
| $QD$, family singlet | 2 | $0.047$ | $U\bar D$, family singlet | 2 | $0.042$ |
| $UU$ | 3 | $0.048$ | third neutral triplet | 3 | $0.046$ |
| $QU$, $QQ$, triplets | 15 | $0.050$, $0.055$ | all others | | from $0.052$ |

The six lie $0.030M$ above the twelve. Among the family triplets the order is $DD,QD,UD$, then $UU$, then $QU$ and $QQ$. So the 15 pairs are the lowest family triplets, and they split into 12 and 3. This order holds for $y$ below $1.64$ at $L=3.5$. Above it $QU$ lies below $UU$, and the split of the 48 is the same.

**Ranges.** With one mass and one coupling the split holds for

| Cutoff $\Lambda/M$ | $L$ | $y$ | Gaps of pairs and mesons where the smaller is largest |
|--:|--:|:--|:--|
| 2.1 | 2 | $0.90$ to $2.25$ | $0.020$, $0.013$ |
| 2.7 | 2.5 | $1.00$ to $2.05$ | $0.020$, $0.012$ |
| 3.5 | 3 | $1.05$ to $1.95$ | $0.019$, $0.011$ |
| 4.5 | 3.5 | $1.15$ to $1.80$ | $0.018$, $0.009$ |
| 5.8 | 4 | $1.20$ to $1.70$ | $0.015$, $0.007$ |

At $y=1.5$ and $L=3.5$ it survives a change of the binding couplings by a tenth, $0.7$ to $2$ times the annihilation, and scalar masses up to $0.1M$. The scalars have to be heavier than $M_Q-M_D=0.031M$, or $Q$ and $U$ decay into $D$ and a scalar.

**Without the doublet** the masses have to be given. For $y=2$, $M_Q=M_U$ and $\Delta=0.02M$ the gaps are $0.021M$ and $0.011M$. The split then holds for $\Delta$ from $0.005M$ to $0.04M$ and for $M_Q-M_U$ from $-0.010M$ to $0.018M$. At five times the strength of the annihilation the neutral singlet leaves the band as well, and the 48 are alone below a gap of $0.002M$.

## 4. The company

**Below the gap** there is one neutral singlet, of $SU(2)_F$ and mostly of $SU(4)$. With the two neutral triplets it completes the 25 mesons of five flavours, and the binding force lifts such a state by its anomaly if the constituents are light.

**Above the gap** the six come with the family singlets and with the triplets $QU$ and $QQ$ of weak isospin $\frac12$ and 1. These have the charges $\frac43,\frac13$ and $\frac43,\frac13,-\frac23$.

**Other spins and colours.** Pairs of spin one start $0.013M$ above those of spin zero, and colour sextets near $0.014M$. They are antisymmetric in the labels, so the exchange attracts their family singlets. The spin-one family singlets of $UD$ and $QD$ lie inside the gap of the pairs, $0.013M$ above the twelve, and that of $DD$ inside the band. The first radial excitation of $DD$ lies above the gap. The statements concern spin zero and the lowest colour charges.

## 5. What this gives for the issue

| Question | Answer |
|:--|:--|
| A law for the band and the split | One type-blind binding force, one bare mass and one scalar coupling, in the universal matrix and in the Higgs doublet. Theorem 1 gives the reason. The issue asks for fewer inputs than the universal matrix, and this demand is not met. |
| Are the $12+12+24$ alone on their side? | Up to one neutral singlet, for spin zero and the lowest colour charges. |
| Is the $15+24$ a band? | Among the family triplets. Two family singlets lie between the twelve and the six. |
| What separates the $3+3$? | They contain no $D$ and cannot mix with a state that does. |
| A consequence | The equal spacing of $DD,UD,UU$ up to $\alpha'\rho$. |

**The issue stays open** for a law with fewer inputs, for a light side without the neutral singlet, and for a meson gap that exceeds the relativistic corrections.

The numbers of families agree for two families of constituents only. The pairs give $\frac12n(n+1)$ and the mesons $n^2-1$, which are both 3 for $n=2$.

## 6. Correction of the first version

The rise of a family singlet meson by annihilation was taken as $\frac{Ny^2}{4M^2}\lvert\phi(0)\rvert^2$. This first order exceeds the bound for a short repulsion, which cannot lift the ground state past the next radial level. Here that level is $0.046M$ higher.

| $y$ | First order | Solution, contact force spread over $1/M$, $1/2M$, $1/3M$ |
|--:|--:|:--|
| 1 | $0.029M$ | $0.007M$, $0.010M$, $0.011M$ |
| 2 | $0.114M$ | $0.020M$, $0.020M$, $0.019M$ |

The meson gaps of $0.049M$ and $0.086M$ in the [first version](https://github.com/arivero/dualsm/blob/7c1c58a/papers/TWO-SIDES.md) therefore do not hold. Its law had ten constituents, with a separate partner $S$ of $Q$, $U$ and $D$. It is replaced by the present one, which has eight. In the note on issue 13 the raised meson lies at $0.007M$ to $0.011M$ for $y=1$, in place of $0.029M$. Its complete band, with equal bare masses, keeps the 15 pairs for $y\ge1.5$. The mesons are 24 to first order only. For $y\ge1.7$ a third neutral triplet and a neutral singlet lie in the band as well, and for smaller $y$ some family singlets. With equal physical masses of $Q$ and $U$ and a lighter $D$ this does not happen.

## 7. Inputs and limits

**Inputs.** Two families of $Q,U,D$ with one family group. The binding force. One bare mass, one coupling $y$ and one cutoff. The scalars $\mathcal M$ and $H$.

**Limits.**

* The gap of the mesons, $0.009M$ to $0.013M$, is of the size of the relativistic corrections, $0.012M$. These do not see the type. They enter the gap through the rise of the family singlets, and the split survives $0.7$ to $2$ times this rise. The hyperfine contact term lowers the family triplets as well and widens the gap.
* The masses (3) are first-order self-energies to logarithmic accuracy.
* The law has the parameters of the universal matrix and one field more. Fewer fields do not suffice here. With the scalars alone that couple $D$ to $Q$, $U$ and $D$ the split is $12+12+21$ and $3+3+3$. With one more that couples $U$ to $U$ it is the wanted one for masses given by hand, and one bare mass leaves a gap of $0.002M$ at most.
* With $Sp(8)$ the constituents give colour a Landau pole at about ten times $M$.
* The scalars, the constituents and the fermionic partners of the pairs have no explanation here.

## 8. Novelty

| Result | Novelty judgment |
|:--|:--|
| Theorem 1 as group theory, and the rules (1) | **Known methods** of Gell-Mann, Okubo, Wigner and Eckart. |
| The split of the $15+24$ by the mass of $D$ | **New here to our knowledge.** **No search** of the literature for it. |
| The solution of the two-body problem | Standard method, own calculation. |

Claude Fable 5.2 refereed three versions by hand and with its own solver. It passed the first-order error of the first version, as its author did, and then confirmed the theorem, the masses, the potentials and the levels, and asked for the origin of the masses. Claude Sonnet 5.6 recomputed all levels and ranges with its own program and found a wrong sign in an earlier draft. No person has reviewed the note.
