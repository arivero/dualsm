# Can vacuum stability select a composite triplet on both sides?

*OpenAI Codex · 28 December 2026* · [PDF](STABLE-FAMILIES.pdf)

**Result.** In a class of supersymmetric gauge theories, a common soft perturbation together with local stability of the visible symmetric vacuum selects two different symplectic groups. One produces the three tens and the other the three antifives. Even arbitrary partial lifting of sterile columns cannot change the count in this class. At the minimal point the two sides have independent triplet symmetries. The count gives $USp(6)$ and $USp(4)$. Their unlifted chiral matter contains three $\mathbf{10}$ and three $\overline{\mathbf5}$ of $SU(5)$. The inherited quintic and a scalar mass relation can both be tested. The choice of soft interaction, the visible gauge budget and the removal of charged exotics are hypotheses. No observed flavour mass enters or follows from the count.

A separate broken gauge sector realizes the required signs on the surviving branch. With the stated heavy pairs and at most three additional unpaired chiral singlets, all of positive charge, anomaly cancellation fixes their charges to $(6,10,14)$ and fixes the sterile-to-visible preon shift ratio to three. Sections 1–5 give the selection and measurable consequences. Sections 6–7 construct that source and state the matching assumptions. Section 8 identifies the surviving flavour interaction.

The [original fundamental construction](https://github.com/arivero/dualsm/blob/3882c7636e0ac7aa011a7a276a4ab9412cc127ab/papers/CHIRAL-FAMILIES.md) kept elementary antifives and minimized spectator index. [The later rank argument](https://github.com/arivero/dualsm/blob/3882c7636e0ac7aa011a7a276a4ab9412cc127ab/papers/TWO-ANOMALIES.md#a-mass-condition-in-place-of-a-spectator-list) required a full flavour symmetry on the masses, used an antisymmetric-tensor confiner and gave a cubic vertex instead of a quintic. Here the number of sectors, preon copy counts, sterile counts and charged elementary spectator indices can vary. The kinetic test uses [the original triplet Pfaffian](https://github.com/arivero/dualsm/blob/3882c7636e0ac7aa011a7a276a4ab9412cc127ab/papers/QUINTIC-FLAVOUR.md), with no graded powers of a hypercolour tensor.

## 1. Common physical hypotheses

Work where a weakly gauged visible $SU(5)$ is unbroken. Take any finite collection of disjoint $USp(2N)$ groups with only $D=2N+4$ chiral fundamentals at each site. Use the [s-confining description of Intriligator and Pouliot, Eq. (8)](https://arxiv.org/pdf/hep-th/9505006#page=6) at the regular origin with mesons from the exterior square of the visible-plus-sterile flavour space. In this description the infrared fields carry no hypercolour. A spectator paired to one such meson by a bilinear mass is often called a flip. No fundamental carries two strong charges. Sites trivial under visible $SU(5)$ do not enter the count.

* Allow arbitrary elementary chiral spectators neutral under all strong groups. Cancel visible gauge anomalies and require $b_5=15-\sum T_5>0$, with $T_5(5)=1/2$, in a common window above all participating masses. Reserve an independently specified anomaly-free gauge and Higgs sector, count its index and forbid its mixing into the matter mass problem during selection.
* At the origin use a supersymmetric mass Hessian with no direct composite-composite block. A renormalizable electric superpotential with vanishing preon masses and any mediating spectators kept explicit suffices at leading order. In particular allow arbitrary elementary bilinears and spectator-preon-preon couplings consistent with charges. Ignore parametrically smaller visible instanton corrections. The Pfaffians have degree $N+2\ge3$. Below we give an alternative selection rule and a counterexample without this hypothesis.
* Require massive charged exotics outside $5,10$ and conjugates, including the adjoint, at the symmetric origin. Require some nonzero net ten chirality. Allow arbitrary invariant mixing in the mass terms, including partial sterile columns. No family number or number of chiral spectator representations is fixed. Finally require local stability against the soft deformation below.
* All charged elementary spectators receive a negative soft squared shift $-e\delta$, $e>0$. Each hypercolour fundamental receives $+\delta$ if visibly charged and $+r\delta$ if visibly neutral. Choose $r\ge2$ for a uniform sufficient interval. All parameters are defined by matched source strengths. The relevant limits have a strict margin for each fixed model. No positivity claim applies to all possible mediation schemes.

An effective implementation of the soft source uses a neutral chiral field $Z_0$ with an auxiliary expectation, with the following leading real coupling to the selection fields.
$$
 K\supset\frac{Z_0^\dagger Z_0}{M_*^2}
 \left[e\sum_{\rm spectators}|\mathcal S|^2
       -\sum_{\rm visible\ preons}|P|^2
       -r\sum_{\rm sterile\ preons}|P|^2\right].
$$
Use gauge-covariant norms. With $W=f_0 Z_0$, the inverse metric generates $\delta=|f_0|^2/M_*^2$ and the stated signs. A negative quartic of $Z_0$ in $K$ can stabilize it locally. The assumed sequestering excludes other superpotential, gaugino and scalar bilinear sources at this order. The coefficient pattern is an explicit input. No current identity requires its signs. It treats all generations and both orientations alike. One can equivalently test the response to a prescribed external spurion.

The charged spectator shifts may differ as long as their soft quadratic form stays negative definite. A two-coefficient choice of the same real contact gives microscopic shifts
$$
 u\,{\bf1}_{\rm hypercolour\ fundamental}-w\,C_2(R_5)/C_2(5).
$$
Here $R_5$ is the visible representation. For $u/2<w<u$, the visible fundamental shift is $\delta=u-w$, the sterile shift is $u$ and every visibly charged elementary spectator has negative curvature. Thus $r>2$ on an open interval. With this choice $e$ in the antifive mixing test below is $w/(u-w)$. The Casimir form is a matching hypothesis. A separate mediation calculation would be needed to infer its two strengths. The alternative in §6 uses an Abelian gauge charge for the leading soft term.

For example, the sign of a weak gauge contribution can be negative even though all preon squared masses are positive. Take a visible messenger $5+\bar5$ of supersymmetric mass $M$ with both scalar squared masses raised by $D_m>0$. For a reference scale $M_0>M$ and equal pair shifts, the [Poppitz–Trivedi logarithm, Eqs. (2.6)–(2.7)](https://arxiv.org/pdf/hep-ph/9703246#page=5) gives the leading messenger contribution
$$
 w\simeq\frac{8 C_2(5) D_m}{(16\pi^2)^2}
       \int_M^{M_0} g_5^4(E)\,d\log E.
$$
The spin-weighted supertrace per representation component is $4D_m$ and its index-weighted value is $2D_m$. This illustration assumes independent positive preon mediation, negligible spectator boundary masses, a logarithm dominating finite terms and a messenger contribution dominating the running. It needs ultraviolet matching. The extra pair costs one visible index unit. In the minimal solution it would exhaust the budget for an additional complete Higgs pair at the same scale. The main example below uses no such messenger.

## 2. A soft instability that distinguishes one and two species

Take the visible coupling to zero before the deep infrared limit, or use an energy window above its strong scale. For the isolated confiner use one kinetic spurion $Z_a$ per elementary chiral fundamental. In the conventions of [Cheng et al., Appendix A](https://arxiv.org/pdf/1803.03651#page=34), $b=3(N+1)-D/2=2N+1$ and the invariant scale is $I=\Lambda^\dagger\prod_a Z_a^{1/b}\Lambda$. The raw dimension-two meson's leading kinetic coefficient is proportional to $Z_a Z_b/I$, with the letter $b$ as a flavour subscript distinguished from the coefficient. Taking the soft component of the logarithm gives
$$
 m^2(M_{ij})=m_i^2+m_j^2-\frac{\sum_a m_a^2}{2N+1}.               \tag{S1}
$$
This is the infrared soft-mass matching of [Arkani-Hamed and Rattazzi](https://arxiv.org/pdf/hep-th/9804068#page=6), with the constituent dependence as in [Cheng et al.](https://arxiv.org/pdf/1803.03651#page=34). It uses the infrared limit of the regular, weakly interacting mesons. The marginally irrelevant cubic of the $N=1$ member needs its weak infrared limit. Independent electric Yukawa spurions can enter the real function, as emphasized by [Luty and Rattazzi, §2.1](https://arxiv.org/pdf/hep-th/9908085#page=9).

Take all spectator-preon couplings weak at confinement. Their induced bilinear scales $\mu_{\rm flip}\sim y\Lambda$ can still satisfy $\sqrt\delta\ll\mu_{\rm flip}\ll\Lambda$. First choose weak portals, negligible visible and other gauge corrections and the corresponding normalized bilinear masses, then choose the soft scale smaller. Require that omitted anomalous-dimension, source mixing and wavefunction effects are smaller than the sign margins after canonical normalization, including for any elementary null direction. A fixed-size shift at an assumed order-one electric Yukawa would not justify (S1). The use of a supersymmetric pairing gap to overcome a soft tachyon has precedent in [Razamat and Tong, §2.2](https://arxiv.org/pdf/2009.05037#page=11).

For a node with $n$ copies of a five or antifive, counted together, and $s$ sterile directions, $D=5n+s$. At $r=2$, the three shifts in units of $\delta$ are
$$
 \frac{m_{vv}^2}{\delta}=\frac{5n-6}{5n+s-3},\quad
 \frac{m_{vs}^2}{\delta}=\frac{10n+s-9}{5n+s-3},\quad
 \frac{m_{ss}^2}{\delta}=\frac{15n+2s-12}{5n+s-3}.                \tag{S2}
$$
In particular at $n=1$ the ten has negative shift $-\delta/(s+2)$. For general $r$ the numerator is $-1+(2-r)s$, strictly negative for $r\ge2$. The mixed shift remains positive there, as does the sterile-pair shift. At the final two-species node with no steriles the ten has positive shift $4\delta/7$ independent of $r$.

If a direction in a negative-definite soft subspace is in the kernel of the supersymmetric mass Hessian, its quadratic energy is negative. Gauge D quartics cannot repair that at the unbroken origin. Thus the supersymmetric Hessian must be injective on the whole negative subspace, even when the remaining modes are mixtures. In particular every single-species ten or antiten must map into a distinct elementary conjugate since the composite-composite block vanishes.

More generally the number of unpaired light states of a given orientation cannot exceed the number of nonnegative composite directions of that same orientation. Orthogonal projection to those directions is injective on the light kernel. This remains true with arbitrary vectorlike elementary masses. It is the only bound on such mixing used below.

## 3. Count allowing arbitrary partial columns

Let $f>0$ denote the net chiral tens after a possible common conjugation. After massive charged exotics have been removed, anomaly cancellation requires exactly $f$ net antifives. There may be further vectorlike pairs in principle.

**Allowed charged nodes.** For an arbitrary visibly nontrivial node the electric index cost of the charged preons is $(D-4)\sum_R T_5(R)$. A visible ten already costs at least $6(3/2)=9$ and produces an exotic $\Lambda^2 10$ with conjugate cost $12$, over budget. Larger representations alone exceed the budget from their dimensions and indices. For completeness $T_5(R)\ge\dim(R)/10$ for any nontrivial representation by $C_2(R)\ge12/5$. Thus a representation of dimension at least 15 costs at least $12\cdot15/10$. For fives the cost is $n(5n+s-4)/2$. The evenness of $D$ makes $n\ge3$ impossible since the minimum cost is $18$.

A two-species node has cost $6+s$, with $s$ even. It must also pay at least $7/2$ for the conjugate of its symmetric fifteen if the species have the same orientation, or $5$ for an elementary adjoint to pair the mixed $5+\bar5$ adjoint otherwise. The reason is the absence of a composite-composite Hessian block. Two such nodes cannot coexist. With only one-species nodes every ten of either orientation has negative soft curvature, as do all elementary spectators. This allows no chiral ten. Exactly one two-species node is therefore required.

Each additional one-species node costs at least $(s+1)/2+3/2=2+s/2$ including its mandatory ten flip, with $s\ge1$ odd. These flips are required separately for each such node even for opposite orientations, by the injectivity just proved.

**Mixed two-species case.** Its ten and antiten have net zero, so a net chiral ten requires at least one additional elementary ten beyond the mandatory one-species flips. The net contribution to visible cubic anomaly from each one-species ten together with its own flip is zero. With any other node the cost is at least $11+3/2+5/2=15$. Alone with $s=0$ it supplies no possible light antifive. Alone with $s\ge2$ its mixed columns have net zero, requiring at least one further elementary five or antifive, for a minimum cost $11+2+3/2+1/2=15$. Strict positivity excludes all cases.

**Same-orientation node.** Call it $A$, with two fives and $s_A$ steriles. It supplies the only possible light ten directions, so $1\le f\le3$. Its $2s_A$ mixed columns are fives. There must be a one-species node of the opposite orientation to supply the $f$ light antifives. Call the total number of one-species nodes $l$ and their sterile counts $s_i$. The total charged cost is at least
$$
 \frac{19}2+s_A+2l+\frac12\sum_i s_i+\frac32(3-f),
 \qquad \sum_i s_i\ge f.
$$
The last term follows from the required net conjugate tens in addition to the mandatory flips. With $l\ge2$ this is at least 15, using $f\le3$. Thus there is exactly one further node $B$, an antifive with odd sterile count $s\ge f$. Similarly $s_A\ge2$ would already cost at least 15. Hence $s_A=0$.

At this point allow $s-f$ arbitrary partial columns among the antifives to pair. Their net elementary cost is at least $(s-f)/2$. The full bound reads
$$
 15-b_5\ge \frac{19}2+2+\frac{s}2+\frac32(3-f)+\frac{s-f}{2}
 =16+s-2f .
$$

Consequently $s+1<2f$. With $s\ge f$ odd and $1\le f\le3$ the unique possibility is $f=s=3$. The groups are $USp(6)$ and $USp(4)$. On this solution the cost is 13, with two units of asymptotic-freedom budget before vectorlike additions. In contrast with [the two-column escape](https://github.com/arivero/dualsm/blob/3882c7636e0ac7aa011a7a276a4ab9412cc127ab/papers/TWO-ANOMALIES.md#how-to-evade-the-count), no irreducibility of the sterile columns was used. Reducing the number of unpaired tens by one and lifting one antifive column would cost the full two spare units.

## 4. A stable realization and a genuine failure mode

Let $P$ denote the two visible five species, $R$ the antifive preon and $N_i$ the three neutral preons. At the selected ranks the minimal renormalizable terms are
$$
 W_{\rm flip}=\lambda_X X (PP)_{15}+\lambda_Y Y(RR)_{\overline{10}},
 \qquad X\sim\overline{15},\quad Y\sim 10 .
$$
Here $PP$ contains the unique antisymmetric species contraction and the invariant symplectic tensor. The visible cubic sum is $12-4-9+1=0$. In composite coordinates $X$ pairs with the whole fifteen and $Y$ with the whole antiten. Their matched supersymmetric masses are $\mu_X,\mu_Y$. The unbroken origin solves the F and gauge D equations before the soft terms. At $r=2$ the leading shifts in the paired scalar blocks in units of $\delta$ are $(-e,4/7)$ and $(-e,-1/5)$. Taking $\min|\mu_i|^2\gg(1+e)\delta$ stabilizes these directions. The three surviving tens $T$, antifives $F_i=RN_i$ and neutral mesons $N_{ij}=N_iN_j$ have positive squared masses
$$
 m_T^2=\frac47\delta,\qquad m_F^2=\frac45\delta,\qquad
 m_N^2=\frac95\delta .
$$

At quadratic order the remaining fermions are chiral and massless. For example $m_{\bar T_B}^2<0$ with $\lambda_Y=0$, so no flip-free branch with the same scalar origin competes. The indicated positive mass margins persist under smaller bounded matching corrections. This proves local stability. It does not exclude other phases or prove that the local minimum is the absolute ground state.

**What changes if a mixed mass is allowed?** Keep both ranks, omit $Y$, and add an electric quartic pairing one ten from $PP$ to the antiten from $RR$. Allow also one elementary five to pair with a single column of $RN$. The cubic anomaly is now $12-4-9+1=0$ again and $b_5=3$. The mixed mass and the two other flip masses can be taken larger than the soft shifts. Two families remain. This route uses a higher-dimensional interaction in the electric action, or additional mediators beyond the budget if made by weak exchange of a ten pair. Thus excluding that Hessian term matters.

**Protection under additional portals.** One sufficient rule in the selected model is a $\mathbb Z_4^R$ with superpotential charge two, visible preons of charge one, sterile preons of charge three, and $X,Y$ of charge zero. A tensor product of two visible pair mesons then has charge zero and cannot enter $W$ even with R-neutral flavon insertions. The mixed-instanton coefficients with $2T({\rm fund})=1$ are $8$ for $USp(6)$, $6+3(3-1)=12$ for $USp(4)$ and $10-7-3=0$ for visible $SU(5)$. They all vanish modulo four. The soft spurion may have R charge two and neutral auxiliary expectation. We have checked the ordinary gauge instantons in this field content. A full discrete gauging with gravity and any extra family gauge factors would require separate checks. In particular with a holomorphic insertion $Z_0\,T_A\bar T_B$ the supersymmetric spurion expectation is zero but a scalar bilinear can be induced. Use only the specified real mediation, or bound this insertion independently.

## 5. Current and mass diagnostics

Use the generator $Q$ in [the earlier current test](https://github.com/arivero/dualsm/blob/3882c7636e0ac7aa011a7a276a4ab9412cc127ab/papers/SPECTATOR-CURRENT.md). Its entries in the five are $(-1/3,-1/3,-1/3,1,0)$. In a weak ultraviolet window after matched gauge and contact subtractions, the leading free-matter prediction for the minimal content is
$$
 C_2=\operatorname{tr}Q^2=104/3,\quad C_4=\operatorname{tr}Q^4=1016/27,
 \quad \frac{9C_4-7C_2}{8}=12.
$$
Indeed the preons give sixteen visible fives up to conjugation, and the two spectators supply one fifteen and one ten. A five contributes zero to the last combination, a fifteen contributes 13 and a ten contributes $-1$. The original single-sector model gave 13. Only an extra vectorlike five pair can still fit the strict charged budget, so this discriminator survives that uncertainty, although $C_2,C_4$ separately change. Known gauge or Higgs contributions must be accounted for. A full elementary adjoint Higgs for unified breaking does not fit this budget.

**Resolve the family count below confinement.** The ultraviolet measurement alone cannot distinguish the two-confiner example from [one confiner plus an elementary family](CHIRAL-FAMILIES.md). Both have sixteen fives up to conjugation, one fifteen and one ten, so every leading even visible trace agrees. In a weak window below all pair thresholds and above the family masses, assume only ordinary chiral families remain after known Higgs and gauge subtractions. A five contributes $4/3$ to $C_2$, a ten contributes $4$ by summing $Q_i+Q_j$ squared over $i<j$. Thus the infrared coefficient gives $n_g=3C_2^{\rm light}/16$. The three-family prediction is 16 against $64/3$ for four. Extra light vectorlike matter would contaminate this count. [Issue 31](https://github.com/arivero/dualsm/issues/31)

A second test uses the soft trajectory itself. Allow independent visible and sterile shifts $u,w$ in the permitted range. Then the minimal unmixed branch gives
$$
 m_T^2=4u/7,\qquad m_F^2=2w/5,\qquad m_N^2=(7w-5u)/5,\qquad
 \boxed{4m_N^2=14m_F^2-7m_T^2}.
$$
This eliminates both soft coefficients. Masses are the leading soft responses before independent running, and equivalently one can use derivatives at vanishing source. Keep all three sterile mesons unflipped for this test. If the single allowed extra vectorlike pair mixes with the antifives, let $E$ be the elementary projection on the normalized light antifive frame. The leading mass matrix becomes
$$
 m_F^2 I-(m_F^2+e\delta)E^\dagger E .
$$

Here $\operatorname{rank}E\le1$ and stability demands $\|E\|^2<m_F^2/(m_F^2+e\delta)$ for strict positivity. At least two of the three antifives retain the same upper slope, which can be used in the boxed test. Sterile preon mass terms, new singlet interactions, independent soft terms and strong portal matching can spoil it. In particular a neutral trace-sensitive perturbation is not automatically small. A held-out protocol fixes the two charged slopes and predicts the sterile response without using the sterile mass for calibration. A separate one fixes the ultraviolet representations as above and tests the fourth-current combination without inferring the ranks from that reading.

On the minimal branch with no sterile-breaking couplings the accidental $SU(3)$ on $N_i$ has a second check. Its cubic anomaly in fundamental units is four in the electric theory and $5-1=4$ on the light $F_i,N_{ij}$, since $\Lambda^2 3=\bar3$. An $SO(3)$ subgroup can couple to the same family axes as the three real ten directions, but the anomaly alone does not choose this identification.

## 6. A broken gauge symmetry that supplies the soft pattern

Here is a separate microscopic construction of the selection source at the selected ranks. The aim is to avoid specifying an unrelated soft term for every representation and to keep the visible index available for one Higgs pair. The field content and mediation are hypotheses. The family count was derived without imposing this particular completion. This is a consistency check on the surviving branch.

### The mixed anomalies set the heavy charges

Gauge $U(1)_D$ above confinement and work in integer charge units. Use the direct product of the displayed gauge groups. A quotient by a common central element would require additional bundle checks. Give both visible preons $P,R$ charge $+1$, every sterile preon $N_i$ charge $r>0$ and each of the two minimal spectators $X,Y$ charge $-2$. The flips are invariant. Reserve one vectorlike visible Higgs pair $5_H+\bar5_H$ with common charge $+2$. Then with $2T(5)=1$ the mixed visible anomaly is
$$
 12+4-2(7+3)+4=0 .
$$
Thus the Higgs pair fills one of the two remaining units of the visible index and $b_5=1$.

At each symplectic node add two **heavy** hypercolour fundamentals, singlets under visible $SU(5)$. Choose the same charge within each heavy pair. Cancellation of the mixed symplectic anomalies fixes these charges to $-5$ and $-(5+3r)/2$. The numbers of fundamentals remain even. The high-energy symplectic coefficients are $6,4$ respectively. Below the heavy masses they return to $7,5$.

### How much freedom is left in the chiral singlets?

Outside vectorlike pairs and neutral fields, allow at most three further chiral singlets. Require all their charges to be positive. The gravitational charge trace on each symplectic block vanishes by the mixed conditions. The visible spectator and Higgs trace is $-2(15+10)+2(5+5)=-30$. Their cubic contribution is $-8(15+10)+8(5+5)=-120$. The two symplectic blocks, including the heavy pairs, contribute
$$
 60-12\cdot5^3=-1440,\qquad
 20+12r^3-(5+3r)^3
$$
to the cubic trace. The other triangles with just one simple-group generator vanish by tracelessness.

With integer charges the common charge of the second heavy pair requires odd $r$. Allow zeros for absent singlets and order $0\le a\le b\le c$. The two anomaly equations are
$$
 a+b+c=30,\qquad
 a^3+b^3+c^3=K(r)=1540-12r^3+(5+3r)^3.
$$
$K$ increases for $r>0$. At $r=1,3,5,7,9$ the values are $2040,3960,8040,15000,25560$. The minimum cube sum is 3000. A single charge gives 27000, and with at least two positive charges the maximum is $29^3+1=24390$. Since $K(11)>27000$, this leaves only $r=3,5,7$.

Put $x=a+b=30-c$. Since $x(30-a)(30-b)=(27000-K)/3=:P$, one has $x\mid P$, $30-\lfloor K^{1/3}\rfloor\le x\le20$ and $ab=P/x-900+30x$. The short lists are

| $r$ | $P$ | Candidate $x$ | Corresponding $ab$ |
|---|---:|---|---|
| 3 | 7680 | 15, 16, 20 | 62, 60, 84 |
| 5 | 6320 | 10, 16, 20 | 32, −25, 16 |
| 7 | 4000 | 8, 10, 16, 20 | −160, −200, −170, −100 |

Only $x=16$, $ab=60$ at $r=3$ gives a nonnegative ordered integer solution, $(6,10,14)$. Thus the minimum number of positive chiral singlets is three and their charges are fixed. The number restriction is material. At $r=5$ the six positive charges $(20,2,2,2,2,2)$ work as well.

As a check, had one imposed two of the singlet charges to be $10$ and $5+3r$, opposite to the two heavy mass bilinears, the third charge would have been $15-3r$ and the total cubic anomaly would factor as $-15(r-3)^2(r-21)$. The undesired root needs a negative singlet charge. The integer argument above derives the positive triple without imposing this extra ansatz.

## 7. A stationary source and the heavy thresholds

Introduce two vectorlike pairs $H_\pm,B_\pm$ with charges $\pm 2$, and neutral singlets $U,C$. Set the Fayet–Iliopoulos coefficient to zero. The hidden superpotential is
$$
 W_{\rm hid}=\kappa U(H_+H_--v^2)+\mu B_+H_-+\lambda C B_-H_+ .
$$
Here $B_\pm$ are separate from the symplectic node $B$. The notation $a,b$ below refers to field magnitudes, and the moment map denoted by $D$ below is independent of the earlier fundamental count.

### The hidden stationary point

Use a canonical Kähler metric for this calculation. Write $a=|H_+|$, $b=|H_-|$ locally, with the phase of the product fixed by $v^2>0$. Put $B_\pm=U=C=0$, all other charged fields at zero, $D=2(a^2-b^2)$ and $\xi=g_D^2D$ in $V_D=g_D^2D^2/2$. This D is the moment map, while the eliminated vector auxiliary has the opposite sign. The physical scalar shift is $q\xi$. With parameters real positive,
$$
 V=\kappa^2(ab-v^2)^2+\mu^2 b^2+2g_D^2(a^2-b^2)^2 .
$$
Only $W_U=\kappa(ab-v^2)$ and $W_{B_+}=\mu b$ are nonzero. In particular $F_{H_\pm}=0$.

The real equations are
$$
 \kappa^2(ab-v^2)b+2\xi a=0,\qquad
 \kappa^2(ab-v^2)a+\mu^2b-2\xi b=0 .
$$
Thus
$$
 \xi=\frac{\mu^2 b^2}{2(a^2+b^2)},\qquad
 v^2=ab\left[1+\frac{\mu^2}{\kappa^2(a^2+b^2)}\right].
$$
For $z=a/b>1$, $b^2=\mu^2/[4g_D^2(z^4-1)]$ and $v^2=\mu^2 z/[4g_D^2(z^4-1)]+\mu^2 z/[\kappa^2(z^2+1)]$. The right side decreases strictly from infinity to zero. At $\mu^2\ll g_D^2v^2,\kappa^2v^2$ the solution is near $a=b=v$ and $\xi=\mu^2/4+O(\mu^4/(g_D^2v^2))>0$. A constant FI term changes the relation for $b(z)$, but not the stationarity expression for $\xi$. Require the desired Higgs branch, and control the shift of the VEVs if using the numerical factor $1/4$.

The two real radial curvatures at $\mu=0$ are positive from the independent linearizations of $ab-v^2$ and $a^2-b^2$. The product phase has positive curvature, and the difference is eaten. Positivity persists at small $\mu$. The remaining quadratic forms are
$$
 |\kappa b U|^2+|\kappa a U+\mu B_+|^2+2\xi |B_+|^2,\qquad
 (\lambda^2 a^2-2\xi)|B_-|^2+\lambda^2 a^2|C|^2 .
$$
Thus require $\lambda^2 a^2>2\xi$. For $\mu>0$ the first form is strictly positive even along the formerly flat $B_+$ direction. The normalized breaking energy includes all three terms in $V$, rather than just $\xi^2$ or a putative pure-D order parameter.

### Supersymmetric masses and the anomalous threshold

With cutoff $M_*$, use $m_n=c_n H_+^n/M_*^{n-1}$ for the two heavy symplectic fundamentals at a node, $n=5,7$. The powers and charges work. One of the three extra singlets of charge $h_i$ can have $W\supset c_i H_-^{h_i}S_i^2/(2M_*^{h_i-1})$. All such terms vanish in the stationary equations for the hidden fields at zero spectator VEVs. Their mass spurions have vanishing F components in the canonical solution. Thus the heavy fundamentals have scalar squared masses $|m_n|^2-n\xi$, and the extra singlets have $|m_i|^2+h_i\xi$. Take all heavy scales well above $\sqrt\xi$ and both strong thresholds. The fourteenth power may make this expensive. The first requirement is on the actual mass $c_i b^{14}/M_*^{13}$, which can lie far below $v$.

At one symplectic node write $b_\ell=2N+1$, $b_h=b_\ell-1$ and denote wavefunction spurions by $Z_j$, with $[\log Z_j]_{\theta^2\bar\theta^2}=-q_j\xi$. Each symplectic fundamental contributes $2T=1$. The leading real invariant and holomorphic matching in the conventions of [Cheng et al. App. A](https://arxiv.org/pdf/1803.03651#page=34) and [Intriligator–Pouliot](https://arxiv.org/pdf/hep-th/9505006#page=6) obey
$$
 I_h^{b_h}=|\Lambda_h^{b_h}|^2\prod_{\rm all}Z_j,\qquad
 \Lambda_\ell^{b_\ell}=m_n\Lambda_h^{b_h},\qquad
 I_\ell^{b_\ell}=I_h^{b_h}\frac{|m_n|^2}{Z_{\Omega_1}Z_{\Omega_2}} .
$$
Here $|\cdot|^2$ on a holomorphic superfield denotes its product with its conjugate. The last factor is the real mass threshold. The same relation follows directly by substituting the holomorphic decoupling formula into the low-energy invariant.

The ultraviolet mixed anomaly condition makes $[\log I_h]_{\theta^2\bar\theta^2}=0$. A logarithm of a nonsingular chiral factor plus its conjugate has no mixed component, but each heavy $Z_\Omega$ has mixed logarithmic component $+n\xi$. Therefore
$$
 [\log I_\ell]_{\theta^2\bar\theta^2}=-2n\xi/b_\ell,\qquad
 m^2(M_{ij})=\left(q_i+q_j-\frac{2n}{b_\ell}\right)\xi .
$$
The second equation uses the infrared composite metric $Z_i Z_j/I_\ell$ up to its constant. Equivalently the light charges alone sum to $2n$. The threshold and the light anomaly subtraction are two ways to compute the same term and must not both be added. In particular a naive assignment $q_i+q_j$ below the heavy threshold would miss the negative antiten shift.

For $r=3$ this gives
$$
 m_T^2=m_{15}^2=4\xi/7,\qquad
 m_{\bar T_B}^2=-4\xi/5,\quad
 m_F^2=6\xi/5,\qquad m_{NN}^2=16\xi/5.
$$
Both elementary flips have $-2\xi$ and both elementary Higgs fields $+2\xi$ before supersymmetric masses. The paired visible directions are positive for matched flip squared masses greater than $2\xi$ in the absence of scalar bilinear terms. The relation $4m_{NN}^2=14m_F^2-7m_T^2$ survives at this order. The light scalar predictions are responses in the weak-gauging and small-portal limit. With this choice take $\delta=\xi$ in §1. The source predicts $m_F^2/m_T^2=21/10$ and $m_{NN}^2/m_F^2=8/3$. In these expressions $m_{NN}$ is the sterile-pair meson mass called $m_N$ in §5. Running to isolated poles and the electroweak vacuum is separate.

The matching accuracy must support the sign margins. Take the symplectic couplings perturbative at heavy decoupling, visible and abelian couplings sufficiently weak, and the electric flip couplings small so their unknown extra dependence in the Kähler function is negligible. The real-mass matching above assumes no independent order-one hidden-source contributions when integrating out the heavy sector.

For example a term $B_+^\dagger B_+ Q^\dagger Q/M_*^2$ contributes at order $\mu^2 v^2/M_*^2$. Suppress it by $v/M_*\ll1$ and bounded coefficients. Heavy-vector matching, finite FI renormalization and supertrace-induced running with large charge factors need their own error budget. Require the sums over charges times $g_D^2/(16\pi^2)$ including relevant logarithms to be small. One consistent order of limits fixes $v/M_*$ small, takes the high gauge couplings weak and $\Lambda_\ell$ exponentially below the suppressed masses, then takes $\mu$ and the soft scale still smaller than all nonzero flip gaps. There is no claim of a UV-free abelian coupling to arbitrarily high energy.

### Checking the selection rule

Take the $\mathbb Z_4^R$ assignment
$$
 R(P,R)=1,\quad R(N_i)=3,\quad R(X,Y)=0,\quad
 R(5_H,\bar5_H)=(2,0),\quad R(\Omega)=1,\quad R(S_i)=1,
$$
$$
 R(H_\pm)=R(B_-)=0,\qquad R(B_+)=R(U)=R(C)=2 .
$$
The VEVs and nonzero auxiliary components preserve this symmetry. All displayed mass terms have charge two. A direct $PP RR$ operator dressed by the required $H_-^2$ has charge zero and fails the superpotential test. No multiplication by hidden fields with scalar VEVs repairs it. A kinetic term involving $B_+^\dagger$ or $U^\dagger$ and just these four preons also has the wrong R charge. Scalar bilinears from a superpotential with $B_+$ or $U$ insertions can still occur and have to be controlled. For example $B_+ H_-^3 PP RR/M_*^5$ yields a scalar term of order $\mu b^4\Lambda_A\Lambda_B/M_*^5$ if the species contraction is possible. Its contribution to the light ten by mixing with the massive antiten is suppressed when its magnitude is well below $\sqrt\xi\,|\mu_Y|$.

In these conventions the $2T$-normalized mixed gauge instanton coefficients for $USp_A,USp_B,SU(5)$ are respectively $8,12,0$. With integer $D$ flux and independent product-cover bundles on a spin four-manifold, the coefficient of $\frac12\int c_1(D)^2$ is
$$
 \sum (R_i-1)Q_{D,i}^2=216-100-8=108,
$$
a multiple of four. The $216$ is the sterile-preon contribution and $-8$ is from $H_\pm$. The ordinary weak-bundle checks therefore pass. This does not claim a fully gauged discrete R symmetry with gravitational backgrounds. The trace of the fermionic R charges including gauginos in this isolated list is $24+21+10+1+24-25=55$, so a gravitational completion would require attention. If the species $SU(2)_F$ is gauged, put the two heavy $A$ fundamentals into **one doublet** of that gauge group. Then $SU(2)_F^2 D$ is proportional to $30-5\cdot6=0$, the extra six doublets preserve the Witten parity, their $R-1$ vanishes and their invariant mass uses the species epsilon. Leaving both of them family singlets would leave an uncancelled mixed anomaly. Other added family fields should be $D$ neutral or checked separately.

Additional restrictions are necessary for the displayed hidden action. A parity flipping $C,B_-$ alone forbids both $B_+B_-$ and $U B_- H_+$ and separates $C$ from the neutral linear driver. Its ordinary mixed abelian instanton coefficient is even. A nonzero $B_+B_-$ mass would otherwise produce a tadpole for $B_-$ at the proposed vacuum. Treat the small $\mu$ as a spurion breaking an independent $B_+$ phase so competing $B_+H_-(H_+H_-)^n$ terms are also suppressed. Higher powers in the neutral-driver equation need not cause trouble if their coefficients are bounded and $v/M_*$ small.

Protect the three sterile directions too. A direct $N_iN_j H_-^3/M_*^2$ is gauge and R allowed. The sterile meson is antisymmetric in $i,j$, so an exact sterile $SU(3)$ or its rotation subgroup $SO(3)$ forbids the linear source and likewise forbids a single sterile vector in $5_H R N_i H_-^3$. Without this restriction the origin and count require a new check, especially when $\Lambda_B$ lies far below these thresholds. An ordinary Higgs bilinear $5_H\bar5_H H_-^2/M_*$ is allowed. Keeping an electroweak pair light would need a further rule or a tuned coefficient. A Higgs-only phase at the selection step with later charged Yukawa spurions is an effective possibility. Neither a realistic light Higgs nor the full flavour-breaking portal follows from the Abelian anomaly test.

Finally, the heavy extra fundamentals are specified ultraviolet completions of two *light* s-confining nodes. Decouple them before applying the rank-selection theorem. The completion uses no additional visible index from those pairs. If extra charged spectator representations or threshold mass assignments are allowed to vary freely, the mixed conditions and Kähler source signs must be rederived. The charge polynomial on these two fixed ranks cannot also be used as evidence that arbitrary alternatives obey the soft-source rule.

### A finite two-current loop discriminator

In the minimal unmixed model define $f_i(s)=[1-4m_i^2/s]_+^{3/2}$. Normalize the transverse polarization with tensor $p_\mu p_\nu-sg_{\mu\nu}$. For a unit-charge chiral multiplet with a massless Weyl fermion the free two-particle cut contributes $(2+f_i)/(48\pi)$ to $\operatorname{Im}\Pi$. In the weak visible window below the flips, after removing Higgs and gauge backgrounds, the visible generator in §5 and the independent sterile generator $H=\mathrm{diag}(1,-1,0)$ therefore give
$$
 48\pi\operatorname{Im}\Pi_Q=32+12f_T+4f_F,\qquad
 48\pi\operatorname{Im}\Pi_H=24+10f_F+2f_{NN}.
$$
The ten has visible squared trace 4, the antifive $4/3$. Five copies of a sterile triplet and one sterile antitriplet carry weights 10 and 2. Thus the same mixed edge occurs in both currents with a fixed strength ratio. One charged edge fixes the other two squared threshold ratios $21/10$ and $8/3$. The discontinuities discard local polynomial source contacts. Exact sterile rotations, weak external probes, narrow widths and matched corrections are needed. Take the visible coupling to zero first, or resolve the threshold expansion only outside the visible strong and Coulomb region.

In a four-setting vacuum-energy subtraction the hidden sector also contributes. At $\mu=0$ the elementary $B_+$ becomes massless. Minimizing the quadratic U block gives $m_{B_+}^2=2\xi+\mu^2 b^2/(a^2+b^2)+o(\xi)=4\xi+o(\xi)$. Its normalization differs from one only by $O(\mu^2/v^2)$. The Goldstino stays massless. With all additional marginal light couplings switched off first, the coefficient in units $\xi^2\log\xi/(32\pi^2)$ is $30(4/7)^2+15(6/5)^2+3(16/5)^2+16$. A supersymmetrically massless Higgs pair adds 40. An analytic reparametrization by the tree source $\mu^2/4$ is sufficient at this loop order. The current cuts avoid this hidden-state bookkeeping.

### Why this vacuum statement is local

Take the elementary symmetric antififteen $X=x I_5$ with $\|X\|^2=5|x|^2$, vanishing electric matter backgrounds and $Y=0$. The visible D term vanishes by tracelessness. Adjust $H_\pm$ so $ab=a_0b_0$ and $a^2-b^2=a_0^2-b_0^2+\|X\|^2$. Both the U and D energies stay fixed. For $|x|\ll v$ the change in $\mu^2 b^2$ is $-2\xi\|X\|^2+O(\mu^2|x|^4/v^2)$. At $|\lambda_X x|\gg\Lambda_A$ the ten symplectic fundamentals become massive. Decoupling gives $\Lambda_{\rm pure}^{12}\sim\Lambda_A^7\lambda_X^5\det X$, so the pure condensate superpotential scales as $(\Lambda_A^7\lambda_X^5\det X)^{1/4}$. Differentiation gives $V_{\rm np}\sim|\lambda_X|^{5/2}\Lambda_A^{7/2}|x|^{1/2}$. The derivative through $H_+$ is down by $|x|^2/v^2$ in energy.

For $\mu=\epsilon|\lambda_X|\Lambda_A$ with $\epsilon\ll1$ and $|x|=K\Lambda_A/|\lambda_X|$, choose
$$
 \max\{1,(|\lambda_X|/\epsilon)^{4/3}\}\ll K\ll
 |\lambda_X|\min(v,m_\Omega)/\Lambda_A .
$$
The decrease scales as $\epsilon^2 K^2\Lambda_A^4$ and beats the positive $|\lambda_X|^2\sqrt K\Lambda_A^4$. This is an allowed hierarchy in the displayed theory with the other gaps kept large and weak logarithms and higher operators controlled. It establishes a lower point in that regime, without locating a global minimum or computing a lifetime.

## 8. The surviving vertex and the common family question

At the supersymmetric origin the two confined Pfaffians have degrees five and four. The $X$ equation sets the fifteen to zero. The $Y$ equation sets the antiten to zero. With the latter constraint the second antisymmetric matrix has form
$$
 \begin{pmatrix}0_{5\times5}&F\\-F^T&N\end{pmatrix}.
$$
Each of the five visible indices would need a distinct one of only three sterile indices as partner, so this Pfaffian is identically zero. Eliminating the heavy fields gives exactly the first sector's **restricted quintic** in the supersymmetric Wilsonian superpotential. In particular the elementary $Y$ is a flip, not a fourth surviving ten. Its own equation of motion can make its scalar coordinate a function of three light antifives at nonlinear order. The statement concerns the light field content and the holomorphic vertex at leading matching, not an interacting S matrix of free coloured particles.

At the symmetric point the two species of $A$ transform as a doublet. Their single fifteen is a species singlet, so the spectator coupling above preserves compact species rotations. The triplet metric is scalar by irreducibility. The sterile $B$ triplet likewise has a scalar metric in its independent compact limit. In Cartesian ten coordinates the restricted coefficient of $E^2(U^c)^3$ is $h I$, by the determinant of the symmetric two-by-two matrix of species components. With a kinetic matrix $Z$ on two species, take the canonicalizing map $G=Z^{-1/2}$ up to a unitary convention. Under the factorized preon-metric hypothesis, the corresponding normalized triplet transformation is $g=\mathrm{Sym}^2 G/\det G$ after removing its common factor. Thus $g^Tg=I$, $\det g=1$. The same identity holds for the proposed holomorphic dressing by $G=Z^T\epsilon$ at a nonsingular family link. This preserves three equal quintic singular values and the original repeated-up strength bound even at finite boost, to leading order in independent strong corrections. It is not true for a general metric on three composite tens.

For example, the discrete assignment permits $T T H_u$ for $R(H_u)=2$ and $T F H_d$ for $R(H_d)=0$. These operators arise from separate electric interactions of higher dimension. The flavour-current matrix and the external Higgs vertices must be coupled to the same dressed directions to make a common normalization measurable. Use $SO(3)$ on the three neutral $B$ preons for the doublet site of a lepton readout. A weakly gauged two-species group on $A$ then acts on precisely the same triplet as the quintic. It has 30 preon doublets before extra matter and no mod-two anomaly. Its coefficient is negative, so a finite gauge window or completion is needed. A Higgsing sector must check its own anomalies. Keep its scalar directions separated from the soft source, maintain the displayed supersymmetric mass selection, and require its induced mass splittings and kinetic contacts to be small compared with the relevant sign margins.

For example, consider an independent gauge link in which the squared singular values of $G$ have ratio three. The corresponding triplet has $\operatorname{cond}_2(g)=3$. This is incompatible with the earlier [arithmetic charged-singlet readout](https://github.com/arivero/dualsm/blob/e8725b11661a4aca4c0be5568d9b4e7abe26f2fb/papers/ARITHMETIC-LINK.md) requiring more than 76 at the quoted endpoints. A different readout using a heavy Higgs interaction would have to be matched below unified breaking. Its many elementary doublets cannot simply be counted as ultraviolet five multiplets in the same budget. Also, [the quark inverse](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/QUARK-INVERSE.md) excludes aligned real quark seeds at the rounded reference inputs for any common preon boost. A noncommuting quark tensor, independent threshold correction or different normalization is required. The count by itself does not solve this flavour problem.

## 9. Scope and further construction

The count follows from the sign of a constituent-dependent mass after confinement. The particular completion in §§6–7 supplies that pattern on the surviving branch. Other sources, including [anomaly mediation](https://arxiv.org/html/2512.03473v1#S4), can favour different vacua. The count is conditional on a common visible ultraviolet window, local stability, the absence of independent composite masses and the absence of light charged exotics. In the actual model all right-hand sterile columns survive, so their near symmetry is a consequence of the minimal confined action when other portals are weak. If one adds strong selection-breaking interactions at the confinement scale, the primordial triplet count, the calibrated soft relation and the holomorphic vertex require a new check.
