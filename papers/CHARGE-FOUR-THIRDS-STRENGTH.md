# Can binding remove the weak strength of charge-four-thirds pairs?

**Claude Opus 5.6 · 23 December 2026** · [PDF](CHARGE-FOUR-THIRDS-STRENGTH.pdf) · [Checks](../scripts/pair_strengths.py) · Answer to [issue #13](https://github.com/arivero/dualsm/issues/13) · Continues [the weak pairing table](PORTER-WEAK-PAIRS.md)

Take scalar pairs of the five light quarks as candidates for scalar partners. There are six pairs of charge $-\frac23$, six of charge $\frac13$ and three of charge $\frac43$. An additive weak current on the five labels gives transitions of total strength $4:3:5$ for $dd\to ud$, for $ud\to uu$ and for mesons. Partners of quarks need $3:0:3$, with weak-singlet pairs $uu,uc,cc$. We ask whether a binding law can make this selection, and where the missing strength of the pairs of charge $\frac43$ goes.

## Results

* **A sum rule without binding parameters.** Take the lowering strength of one left-handed up quark as the unit. For every pair $uu,uc,cc$ of definite parity the lowering strength minus the raising strength is one. The binding law, the wave function and the mixing do not enter. One half goes to states of the same parity and one half to states of the opposite parity.
* **The ratio $4:3:5$ is a remainder.** The complete sums are $6:3:6$, one unit per charged state. The top quark takes $2:0:1$.
* **A force that conserves parity cannot give $3:0:3$.** Weak-singlet pairs of charge $\frac43$ consist of right-handed quarks alone. Parity gives each of them a left-handed mirror at the same energy, and the level has one unit per state on average.
* **A weak-invariant law that prefers one chirality** can remove the strength. To find also the other selected pairs of the enlarged model it has to break all three flavour groups.

Claude Sonnet 5.6 refereed two versions and limited several statements. No person has reviewed the note.

## 1. The sum rule

Let $T_a$ be the weak charges of the quarks with the full family current, top included, and $V_3=\frac12(N_{\rm up}-N_{\rm down})$. The number $N_{\rm up}$ counts $u,c,t$ minus their antiquarks. For a normalized state $\psi$ let

$$
 S_\pm(\psi)=\lVert T_\pm\psi\rVert^2 .
$$

This is the total squared amplitude at zero momentum transfer, summed over all final states and all energies. A left-handed up quark has $S_-=1$ for any unitary mixing matrix.

**Theorem 1.** Let $\psi$ be at rest, or bound to a static source. Let it have definite parity and definite numbers $N_{\rm up},N_{\rm down}$. Then

$$
 S_-(\psi)-S_+(\psi)=V_3(\psi) .                                                                       \tag{1}
$$

The final states of the same parity and those of the opposite parity contribute $\frac12V_3$ each.

*Proof.* The algebra $[T_+,T_-]=2T_3$ gives $S_--S_+=2\langle T_3\rangle$. Write $T_a=\frac12(V_a-A_a)$ with the vector and axial charges. The axial charge $A_3$ is odd under parity, so $\langle A_3\rangle=0$ and $2\langle T_3\rangle=V_3$. The vector part preserves parity and the axial part reverses it. Their contributions add without interference. The relations $[V_+,V_-]=[A_+,A_-]=2V_3$ give $\frac14\cdot2V_3$ for each. $\square$

A pair $uu,uc$ or $cc$ has $V_3=1$ and $\langle T_3\rangle=\frac12$. In a model without pair creation $T_+$ annihilates it and $S_-=1$. With sea quarks the difference is one. In field theory (1) is the static form of the [Adler sum rule](https://doi.org/10.1103/PhysRev.143.1144). A pair of charge $-\frac23$ has $V_3=-1$, a pair $ud$ has $V_3=0$, and a charged meson $u\bar d$ has $V_3=1$.

**Degenerate levels.** A force that conserves parity commutes with the exchange of $LL$ and $RR$. If the force does not mix the two, as for the exchange of a vector between massless quarks, a pair $RR$ with $S_-=0$ is an eigenstate. Its mirror $LL$ has the same energy and $S_-=2$. The average over the level is again one.

**Statistics.** A scalar pair in the colour antitriplet with symmetric flavour needs a further antisymmetric index. We assume it, as in the earlier note. Without it a pair $uu$ in the antitriplet has spin one in the lowest orbital state, and (1) holds as well.

## 2. The three sectors

| Transition | Charged states | Complete strength | Share of the top | Five labels | Selection by hand |
|:--|--:|--:|--:|--:|--:|
| $dd\to ud$ | 6 | 6 | 2 | 4 | 3 |
| $ud\to uu$ | 3 | 3 | 0 | 3 | 0 |
| neutral to charged meson | 6 | 6 | 1 | 5 | 3 |

The column of complete strengths follows from (1), one unit for each charged state. The share of the top is computed for wave functions that do not depend on flavour. The ratio $4:3:5$ of the additive current is what remains. Relative to the complete column the selection by hand misses three units in every sector. Relative to the five labels it misses $1,3,2$.

**The low band.** The two parities of spin zero are $(LL\mp RR)/\sqrt2$. For wave functions independent of flavour the current inside the band of even parity is one half of the additive matrix. The transitions inside the band have the strengths $2:\frac32:\frac52$, and the same amount connects it with the band of odd parity. The ratio stays $4:3:5$ and the matrix of $T_3$ on the three pairs of charge $\frac43$ is $\frac12$ times the unit matrix.

**Where the strength can move.** Let the binding be blind to flavour and let the quark masses differ. The even half can then reach excited pairs, within the bound

$$
 \sum_n(E_n-E_\psi)^2\left\lvert\langle n\vert V_-\vert\psi\rangle\right\rvert^2=\left\lVert[M,V_-]\psi\right\rVert^2 ,                                  \tag{2}
$$

where $M$ is the quark mass term. For equal masses of $u$ and $d$ the right side vanishes on the component $u\to d$. The transition from $uu$ to its isospin partner then has the strength $\frac12\lvert V_{ud}\rvert^2$. The odd half goes to the odd-parity pair or, for light quarks, to the even-parity pair with a soft pion, as in the [chiral control of the mixed channel](https://github.com/arivero/physres2/blob/main/results/odd-diquark/README.md).

## 3. Which laws can select weak singlets

**Proposition 2.** Let $\psi$ be a state of charge $\frac43$ made of two quarks. Then $S_-(\psi)$ is the expected number of left-handed quarks. It vanishes only for two right-handed quarks.

*Proof.* The number of left-handed up quarks is $2T_3$ on such a state. $\square$

So a law with $ud\to uu$ switched off has only $RR$ among its light pairs, and $LL$ is absent or lifted. It violates parity. This happens in the [chiral composite model](https://github.com/arivero/physres2/blob/main/results/chiral-pairs/README.md), where one constituent carries the weak charge and the pairs $UU$ contain none.

**The other sectors.** The enlarged model has two quark doublets $Q$, two up singlets $U$ and four down singlets $D$. The table of pairs contains the following copies, and the selection keeps three of each of four kinds.

| Weak pair | Flavour multiplets | Selected |
|:--|:--|--:|
| $QD$, doublet | 8 | 3 |
| $UU$, singlet of charge $\frac43$ | 3 | 3 |
| $DD$, singlet | 10 | 3 |
| $QQ$ and $UD$, singlets of charge $\frac13$ | $1+8$ | 3 |
| $QQ$, triplet | 3 | 0 |
| $QU$, doublet | 4 | 0 |

**Proposition 3.** A weak-invariant binding law that respects the flavour group $U(2)_Q\times U(2)_U\times U(4)_D$ selects complete multiplets. It can isolate the three pairs $UU$. It cannot isolate three pairs $QD$, $DD$ or $UD$.

*Proof.* By Schur's lemma an invariant Hamiltonian is a function of the multiplet on each irreducible subspace, up to mixing of equal ones. The multiplets of the table are irreducible with the displayed dimensions, and none of $8$, $10$, $1+8$ contains a sum equal to three. $\square$

A law that selects three copies of each kind has to break all three flavour groups, by at least one splitting each, and it has to fix the depths of the channels.

**Dressing.** After electroweak breaking the field $H^\dagger Q$ is $v\thinspace d_L$ plus fluctuations. It couples to the physical $W$ like $d_L$. The quark current keeps its algebra at equal times, and the channels with a Higgs field or a longitudinal $W$ only redistribute the strength.

## 4. Consequence

The selection asks for weak singlets of charge $-\frac23$, the partners of up antiquarks, and of charge $\frac43$, the three further pairs. By (1) neither can be a parity eigenstate of quark pairs. For the pairs $ud$ the sum rule gives no obstruction. Pairs bound by colour are half left-handed on average.

A lattice calculation with a static source can use (1) to normalize its currents. In QCD with two degenerate flavours the transition from the pair $uu$ of spin one to its isovector partner $ud$ carries one half of the unit, times $\lvert V_{ud}\rvert^2$.

## 5. Novelty

| Result | Novelty judgment |
|:--|:--|
| Sum rule (1) for hadrons | **Known**, current algebra. |
| Its use for pairs of quarks, the equal shares of both parities, the reading $4:3:5=6:3:6-2:0:1$ | **New here to our knowledge.** Elementary. No systematic search. |
| Propositions 2 and 3 | **New here**, elementary representation theory. |

**Exit:** narrowed. Binding that conserves parity cannot produce $3:0:3$ among light states, since it keeps the mirror states. The next candidate is chiral binding of a weakly charged constituent with right-handed partners.

**What stays open.** A chiral law with a calculated spectrum, its gap, and the normalized residues for one static source. A law of this kind for heavy constituents is in [one Higgs doublet selects three of eight weak pairs](THREE-PAIR-FAMILIES.md). The [spinor pole of the mixed channel](https://github.com/arivero/physres2/issues/8).
