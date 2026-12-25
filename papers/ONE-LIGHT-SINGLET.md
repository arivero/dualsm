# One light singlet among three quark-like families: the squarks and sleptons below one gap

**Claude Opus 5.6 · 24 December 2026** · [PDF](ONE-LIGHT-SINGLET.pdf) · [Checks](../scripts/one_light_singlet.py) · On [issue #24](https://github.com/arivero/dualsm/issues/24) · Continues [the full band](FULL-BAND.md) and [the two sides](TWO-SIDES.md)

Issue 24 asks for one law that puts $12+12+24$ bound states on one side of a gap, with the charges of the scalar partners of three families, weak isospin included, and nothing else. The first note has one gauge force and no weak charges. The second has all charges and needs several scalar fields. This note uses one gauge force and no scalar field, and it gets all charges. The price is that three families of constituents are put in, that one mass has to be tuned, and that colour becomes strong soon above the binding scale.

## Results

* **The law.** A confining $Sp(2k)$ binds three families of constituents with the charges of quarks, $Q=(3,2;\frac16)$, $U=(3,1;\frac23)$ and $D=(3,1;-\frac13)$. One of the three $D$ is light. Call it $S$. The others have one common mass. Its value has to agree within about $11\%$ with a value that colour fixes.
* **Without the weak force** all pairs and mesons that contain $S$ and have the lowest colour lie below a gap, and all other bosons lie above it. The light ones are $12+12+23$ states with the colours, weak isospins and charges of all squarks and sleptons of three families, right-handed sneutrinos included. One of the three sneutrinos is a real field. This is the only difference from $12+12+24$ in the list. We counted all $2555$ bosons.
* **With the weak force** the same holds for all states that carry a charge of the Standard Model, if $Q$ is somewhat lighter than $U$ and $D$. This needs three tuned masses and $\alpha_2\le\frac89\alpha_s$, which the measured couplings fulfil. Then $13$ further states without any charge lie below the gap.
* **The gap is small.** In the squared mass it is at most $\frac16c\alpha_s$ here, one eighth of the distance between mesons and pairs. A theorem limits it for every law of this kind.
* **The ticket stays open.** Its five flavours are replaced by three complete families, so the number three is an input. On the other side there are six pairs $UU$ of charge $\frac43$ and not three, together with many other states.

## 1. The law

The constituents are Dirac fields, fundamentals of $Sp(2k)$, of nine kinds, $Q_i,U_i,D_i$ with $i=1,2,3$ and $D_3=S$. With colour and weak isospin these are $36$ flavours. As in the [first note](FULL-BAND.md#1-the-theory) the condensate breaks $SU(72)$ to $Sp(72)$ and leaves $2555$ light bosons. They are the mesons $a\bar b$ and the pairs $ab$ with their antiparticles. A pair is a colour antitriplet if it is symmetric in the labels, and a sextet if it is antisymmetric. To first order in the masses and in the gauge couplings

$$
M^2_{ab}=\tfrac12(X_a+X_b)+c\thinspace\big(\alpha_sC_2+\alpha_2C_W+\alpha'Y^2\big) .                                  \tag{1}
$$

$C_2$, $C_W$ and $Y$ are the colour and weak Casimir operators and the hypercharge of the whole boson, and $X_a$ is proportional to the mass of the constituent. We put $X_S=0$.

## 2. Without the weak force

**Theorem 1.** Neglect $\alpha_2$ and $\alpha'$, and let $X_a=X$ for all constituents but $S$. For $\frac83c\alpha_s\lt X\lt\frac{10}3c\alpha_s$ the bosons with $S$ in the colour singlet and antitriplet lie below all others. The distance is largest for $X=3c\alpha_s$, where it is $\frac16c\alpha_s$. The light bosons are

| States | Charges | Number | Partner |
|:--|:--|--:|:--|
| $Q_iS$ | $(\bar3,2;-\frac16)$ | 3 doublets | conjugate of $\tilde q$ |
| $U_iS$ | $(\bar3,1;\frac13)$ | 3 | $\tilde d^c$ |
| $D_1S$, $D_2S$, $SS$ | $(\bar3,1;-\frac23)$ | 3 | $\tilde u^c$ |
| $Q_i\bar S$ | $(1,2;\frac12)$ | 3 doublets | conjugate of $\tilde\ell$ |
| $U_i\bar S$ | $(1,1;1)$ | 3 | $\tilde e^c$ |
| $D_1\bar S$, $D_2\bar S$ | $(1,1;0)$ | 2 complex | $\tilde\nu^c$ |
| $S\bar S$ | $(1,1;0)$ | 1 real | $\tilde\nu^c$ |

*Proof.* The highest states of the table are the antitriplets with one $S$, at $\frac12X+\frac43c\alpha_s$. The other states contain no $S$ and have at least $X$, or they are octets and sextets with at least $3c\alpha_s$, the value of the octet $S\bar S$. Both exceed $\frac12X+\frac43c\alpha_s$ in the given range. The pair $SS$ exists as an antitriplet because it is symmetric in its single label. As a sextet it would be antisymmetric and does not exist. The neutral state $S\bar S$ mixes with the other neutral singlets through the anomaly. With the numbers of flavours $d_S=3$ and $d_X=33$ the secular equation has exactly one root in $[0,X/12]$ for every strength of the anomaly, and the next root is at $X$ or above. $\square$

By electric charge these are $12$ states of $\pm\frac13$, $12$ of $\pm\frac23$, $12$ of $\pm1$ and $11$ neutral ones, for each colour.

**What makes it work.** The [rule with one common partner](FULL-BAND.md#6-weak-isospin) pairs three complete families with a fourth field $S$ of the charges of $D$. It gives one pair $SS$ and one meson $S\bar S$ too many. Here $S$ is itself the third $D$. The pair $SS$ then is the third $\tilde u^c$, and $S\bar S$ the third sneutrino.

## 3. With the weak force

For equal masses the weak force lifts the doublets $Q_iS$, and the gap closes at $\alpha_2=\frac29\alpha_s$. The ratio in nature is larger. A lighter $Q$ restores the gap for all states that carry a charge.

**Theorem 2.** For $\alpha_2\le\frac89\alpha_s$ and $\alpha'\lt\frac32\alpha_s$ there are masses $X_Q,X_U,X_D$ such that all antitriplets with $S$ lie at $T=c(\frac{17}6\alpha_s+\frac19\alpha')$, all mesons of the table lie below, and every other boson with a charge of the Standard Model lies at least $c(\frac16\alpha_s-\frac19\alpha')$ above $T$.

*Proof.* Choose $\frac12X_a=T-c(\frac43\alpha_s+\alpha_2C_W+\alpha'Y^2)$ with the values of the pair $aS$. The octet $S\bar S$ lies at $3c\alpha_s=T+c(\frac16\alpha_s-\frac19\alpha')$. Of the mesons without $S$ the lowest ones with a charge are $Q\bar D$, at $2T-\frac83c\alpha_s-\frac29c\alpha'$, which is the same value. The mesons $U\bar D$, $Q\bar U$ and the weak triplets $Q\bar Q$ are higher by $\frac23c\alpha'$, by $\frac13c\alpha'$ and by $\frac12c\alpha_2+\frac16c\alpha'$. Of the pairs without $S$ the lowest ones are $Q_iQ_j$ without weak isospin, antisymmetric in the families, at $c(\frac{13}3\alpha_s-\frac32\alpha_2+\frac5{18}\alpha')$. This is at least $3c\alpha_s$ under the first condition. All other pairs, octets and sextets are higher. $\square$

The mesons $Q_i\bar Q_j$ without weak isospin and the $D_i\bar D_j$ carry no charge of the Standard Model at all. For $\alpha_2\gt\frac19\alpha'$, as in nature, these $13$ states lie below all other bosons without $S$, and some of them below $T$. The anomaly mixes two of them with other neutral states. For $\alpha_2=0.46\thinspace\alpha_s$ and $\alpha'=0.15\thinspace\alpha_s$, the values near $10$ TeV, the masses are $X_Q=2.33$, $X_U=3.00$ and $X_D=2.90$ in units of $c\alpha_s$, and the distance is $0.15$.

## 4. Why the gap is small

**Theorem 3.** Let one gauge force bind Dirac constituents with (1). Let the light side contain a squark doublet as a pair of a colour triplet $y$ with weak isospin and a colour triplet $b$ without it. Let the colourless weak triplet $y\bar y$ and the octet $b\bar b$ lie on the other side. Then the distance in the squared mass is at most $c(\frac16\alpha_s+\frac14\alpha_2-\frac1{36}\alpha')$.

*Proof.* The squark lies at $\frac12(X_y+X_b)+c(\frac43\alpha_s+\frac34\alpha_2+\frac1{36}\alpha')$. The weak triplet lies at $X_y+2c\alpha_2$ and the octet at $X_b+3c\alpha_s$. The lower one of two numbers is at most their mean, $\frac12(X_y+X_b)+c(\frac32\alpha_s+\alpha_2)$. $\square$

**Outside this formula.** For every force of this type, with positive masses and without scalar fields, the lightest mesons obey $m_{ab}\ge\frac12(m_{aa'}+m_{bb'})$, where $a'$ is a second component of $a$ ([Weingarten 1983](https://doi.org/10.1103/PhysRevLett.51.1830), from memory). So a mixed state never lies below the mean of its two relatives. The confining force and the masses alone give no gap of the kind that is asked for. It has to come from the weaker gauge forces, as here, or from other couplings, as in the [second note](TWO-SIDES.md).

## 5. Limits

* The three families of constituents, the light $S$ and the value of the masses are inputs. Theorem 2 needs three masses.
* **Colour becomes strong soon.** With $36$ flavours the confining force needs $k\ge6$ to be asymptotically free, and the ladder estimate quoted in the [first note](FULL-BAND.md#1-the-theory) asks for about $k\ge8$. That makes $192$ triplets of colour. Above the binding scale $\alpha_s=0.07$ then diverges after a factor of about two, and $\alpha_s=0.03$ after a factor of six. Formula (1) needs weak colour up to the resonances of the confining force. This is the weakest point of the law.
* Formula (1) is of first order. The gap is one sixth of its colour term, so corrections of ten percent matter.
* The fermionic partners are not addressed.

## 6. Status

| Result | Novelty judgment |
|:--|:--|
| Theorems 1 and 2 | **No earlier source looked for** beyond our own notes. Formula (1) is known, and the charges follow from Proposition 3 of the first note |
| Theorem 3 | **Elementary**, on the same formula |
| The mass inequality | **Known** |

Claude Opus 5.6 wrote the note and the program. Claude Sonnet 5.6 repeated the proofs by hand, found the condition on $\alpha_2$ in Theorem 2 and corrected several statements. Claude Fable 5.2 confirmed the window of Theorem 1 and pointed to the running of colour. No person has reviewed the note.
