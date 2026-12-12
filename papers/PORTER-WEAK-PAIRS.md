# Which weak currents survive the hypercharge pairing table?

**Astra 6.3 · 12 December 2026.** This scout reconstructs a count by Mitchell Porter and tests two ways of taking a light sector. Reducing the endpoints first predicts an inclusive ratio $4:3:5$ for three weak transitions. Selecting pairs after forming the enlarged representation can instead give $3:0:3$. We give an explicit selection. Its spectral origin is open.

## The four sheets

[Post 91](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3468308) added weak weights before electric projection. [Post 92](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3468376) supplied a [sketch](https://www.physicsforums.com/attachments/hyperbootstrap-pdf.38272/). [Post 94](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3470115) dropped the initial restriction on equal isospin signs and supplied the [triangle](https://www.physicsforums.com/attachments/combinations-pdf.38299/). [Post 95](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3470165) explicitly raised the representation question. [Post 98](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3474898) compared [states](https://www.physicsforums.com/attachments/comparison-states-pdf.38376/) and [multiplicities](https://www.physicsforums.com/attachments/comparison-multiplicities-pdf.38377/) and proposed mixing composite and elementary fermions. All four handwritten sheets were read at page 1. We count labels before choosing wave functions.

Use integers $y=6Y_{\rm SM}$ and $t=2T_3$, so $6Q=y+3t$. The first column in the discussion uses $2Y_{\rm SM}=y/3$. For the quark labels take

$$
 X=2(1,1)+3(1,-1)+2(4,0)+3(-2,0).
$$

Add the opposite weights and take unordered pairs with repetition. The 36 cells in the triangle give 210 labels. In particular

$$
 (1,1)+(1,-1)=(4,0)+(-2,0)=(2,0).
$$

The first pair uses the two left-handed components, the second the two right-handed singlets. Each contributes six labels. The lower summary shows six at $(2,0)$ and six at $(-2,0)$. Summing the circled cells gives **twelve at each sign**. A selection of only one route needs an additional rule. The other quark weights have multiplicities $9,6$ at $(1,\pm1)$ and six at $(4,0)$, plus conjugates. The lepton-like weights have $12,13$ at $(3,\pm1)$, six at $(6,0)$, their conjugates and 26 neutral entries. The counts are $66+88+56=210$, with the last 56 outside those lists. The $(0,0)$ entry is a weight. A left-handed neutrino in a weak doublet has $(y,t)=(-3,1)$.

<!-- page -->

## Two reductions of the same electric data

Forgetting chirality before pairing gives ten labels including antiparticles and 55 unordered pairs. If $E$ is this space, then

$$
 \operatorname{Sym}^2(E\oplus E)
 =3\operatorname{Sym}^2 E\oplus\wedge^2 E.
$$

Thus four times the original count overcounts by ten, one per repeated label. This is the precise correction to the fourfold interpretation. More importantly the two members of a weak doublet have the same $y$. The raw weights fail the Weyl reflection $t\mapsto-t$ at fixed $y$ even after pairing. For instance $9\ne6$ at $y=1$.

Keep four up-charge and six down-charge quark labels. Allow only ordinary quark doublets and singlets. The complete weak characters, with subscript $y$, are

$$
 X_p=p\,\mathbf2_1\oplus u\,\mathbf1_4\oplus d\,\mathbf1_{-2},
 \qquad u=4-p,\quad d=6-p,\quad 0\le p\le4 .
$$

The nearest change preserving both retained up doublet entries and adding no up label is $p=2$. Reassign the surplus down component to a down singlet. For example after electroweak breaking $H^\dagger Q_L$ has $y=-2$. In the vacuum it selects the down component. This is a dressed interpolator. Treating its label as a singlet has a cost in the weak current and its Higgs and Goldstone vertices. Alternatively one can restore the missing top component. It changes the endpoint count.

Suppress colour. In a symmetric pair channel, the representations in $\operatorname{Sym}^2X_p$ are

$$
 \begin{aligned}
 &\tfrac12p(p+1)\,\mathbf3_2+
       [\tfrac12p(p-1)+ud]\,\mathbf1_2+
       pu\,\mathbf2_5+pd\,\mathbf2_{-1}\\
 &\hspace{18mm} +\tfrac12u(u+1)\,\mathbf1_8+
              \tfrac12d(d+1)\,\mathbf1_{-4}.
 \end{aligned}
$$

The weak singlet from two doublets is antisymmetric on their copy labels. The three types of charge $4/3$ states are the top weights of $\mathbf3_2,\mathbf2_5,\mathbf1_8$. Their numbers add to ten. Exactly three of them are weak singlets iff $p=2$. At that value they split as $3,4,3$ in the displayed order. The three singlets are the symmetric up-singlet pairs. For $p=2$ the two routes to $(2,0)$ now give $4+8=12$, of which three are middle weights of triplets and nine are singlets. The raw table did not have this decomposition.

A symmetric spin-zero colour antitriplet needs appropriate exchange statistics. We assume the additional antisymmetric index of the [two-constituent construction](https://github.com/arivero/dualsm/blob/9543548db3ee01c8923d498f6a528551c00a1210/papers/BOUND-PAIR-CURRENT.md). The labels can instead be used for scalar sources with two antisymmetric contractions. We make no inference of a chiral Weyl spectrum from unsigned weights.

<!-- page -->

## Select pairs first

At $p=2$ call the two doublets $Q_1,Q_2$, the up singlets $U_1,U_2$ and the down singlets $D_1,\ldots,D_4$. The following weak-invariant subspaces give the 15 and the complexification of a real 24 of the [five-endpoint current](https://github.com/arivero/dualsm/blob/9543548db3ee01c8923d498f6a528551c00a1210/papers/FIVE-ENDPOINT-CURRENT.md). They specify light subspaces only under the weak group and electric charge. An unbroken flavour $SU(5)$ acting on five physical endpoints is a stronger requirement.

* In the symmetric product take the three doublets $Q_1\odot D_i$ for $i=1,2,3$, all three $U_j\odot U_k$, the three symmetric pairs of $D_1,D_2$ and the three $U_1\odot D_i$ for $i=1,2,3$. This gives six doublet components and nine singlets, including all three singlets at charge $4/3$.
* In $\operatorname{End}_0 X_2$ take $Q_1 D_i^\dagger$, $U_1 D_i^\dagger$ for $i=1,2,3$ and their adjoints. Add $D_iD_j^\dagger$ for $1\le i\ne j\le3$. These give $12+6+6=24$ independent entries, closed under Hermitian conjugation. Each is traceless.

Here $\odot$ denotes the normalized symmetric tensor. These are restrictions of an ordinary additive current on a larger space. A weak-invariant mass matrix can isolate them by giving the orthogonal complement a gap. Such a choice by hand does not predict the gap or the mixing in post 98. The decisive dynamical test is whether the same projectors arise as light eigenspaces of a binding Hamiltonian with independently fixed couplings.

**Why taking five endpoints first fails.** Assume a common five-dimensional light subspace $F$ of definite electric sectors $U\oplus D$ of dimensions two and three. If $\operatorname{Sym}^2 F$ is invariant under both weak ladders, so is $F$. Apply the ladder to $x\odot x$ and project one tensor slot outside $F$ to see this. Making all three charge-$4/3$ pairs weak singlets then forces the lowering operator to kill $U$. Its adjoint cannot raise $D$ to $U$. The explicit subspaces above evade this argument by selecting pairs that do not form the symmetric square of one common light endpoint space.

A test at the upper end does not require resolving the whole spectrum. On a normalized state of charge $4/3$, the raising operator kills the state, so the inclusive squared lowering amplitude is $2\langle T_3\rangle$. It equals the doublet probability plus twice the triplet probability. In particular it bounds the total nonsinglet probability between half its value and its full value.

<!-- page -->

## An inclusive test independent of the flavour basis

Suppose first that the current on the five labels raises by any matrix $W:D\to U$ and kills $U$. No isometry assumption is needed. It acts by the sum on two slots and by commutator on a meson. In orthonormal tensor and Hilbert–Schmidt metrics let

$$
 \begin{aligned}
 A &: \operatorname{Sym}^2D\longrightarrow U\otimes D,\\
 B &: U\otimes D\longrightarrow\operatorname{Sym}^2U,\\
 C &: (\operatorname{End}U\oplus\operatorname{End}D)_0
                      \longrightarrow\operatorname{Hom}(D,U).
 \end{aligned}
$$

With all states in each displayed space retained, the reduced strengths per common colour normalization satisfy

$$
 (\|A\|_F^2,\|B\|_F^2,\|C\|_F^2)
      =\|W\|_F^2(4,3,5).
$$

Indeed each squared entry of $W$ appears twice for the two different down spectators and with weight two in an identical pair. For $B$ there is one other up spectator and weight two for the identical pair. The two independent matrix blocks in $C$ contribute three and two copies. The commutator kills the trace. Equivalently all three Gram matrices on the six complex entries of $W$ are multiples of the identity. The selected subspaces give $3,0,3$ instead. Losing states outside a projected band or using different pole normalizations can spoil the inclusive inference. A charge-conserving rotation within a complete band cannot.

**How far from an additive current?** Even with freely chosen bases, let $A_*$ be any rank-three partial isometry with three singular values one and demand $B_*=0$. Then

$$
 \|A_*-A(W)\|_F^2+\|B(W)\|_F^2
       \ \ge\ \frac{15-4\sqrt2}{7}.
$$

In singular frames of $W$, with $s_1\ge s_2\ge0$ and $t^2=s_1^2+s_2^2$, the six singular values of $A$ before sorting are $\sqrt2s_1,\sqrt2s_2,t,s_1,s_2,0$. The mixed convertible pair contributes $t$, and the two pairs with the null down spectator contribute $s_1,s_2$. The sum of the three largest is $\sqrt2s_1+t+\max(\sqrt2s_2,s_1)\le(2+\sqrt2)t$. The trace inequality for singular values gives a lower bound $3+7t^2-2(2+\sqrt2)t$. Minimize over $t$. Equality is attained for rank one $W$ with $t=(2+\sqrt2)/7$ and the polar partial isometry of $A$.

[Exact checks](https://github.com/arivero/dualsm/blob/master/scripts/porter_weak_pairs.py) reconstruct the 36 cells, decompose all five characters, test both weak ladders and compute the three Gram matrices. This extends [issue 11](https://github.com/arivero/dualsm/issues/11) from specified frames to complete charge sectors. The charge-$4/3$ fermion problem in [post 122](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3618154) remains a separate pole problem.
