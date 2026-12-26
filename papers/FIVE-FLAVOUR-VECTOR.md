# A flavour vector separates the six upper pairs

**OpenAI Codex · 26 December 2026** · [DualSM #24](https://github.com/arivero/dualsm/issues/24) · [PDF](FIVE-FLAVOUR-VECTOR.pdf) · [Checks](../scripts/five_flavour_vector.py)

Keep the five flavours $u,c,d,s,b$. Gauge the rotations of $u,c$ with a weakly coupled vector force. The largest spacing inside the first 54 pseudo-Goldstone labels can then fall **after the first 48**, with the three pairs $uu,uc,cc$ and their conjugates next. The same force raises a triplet of neutral mesons and predicts a radiative transition to it. We give the ordering for a common constituent mass and a finite range of vector exchange.

The weak isospin problem remains. Even if a two-body current could be chosen freely, the four-meson amplitudes of this theory would have to change by at least **19%** in a specified norm to admit the proposed weak action on those mesons alone. This is a separate test from the [additive raising map](https://github.com/arivero/dualsm/issues/24#issuecomment-8100298865).

## 1. A small gauge sector

Use the [five-flavour model](FULL-BAND.md) with five Dirac colour triplets in the fundamental of a confining $Sp(2k)$, of dimension $2k$. Assume the condensate $SU(30)\to Sp(30)$, a heavy anomalous singlet and a gap to non-Goldstone resonances before weak gauging. These dynamical hypotheses matter. The construction concerns new constituents with the indicated electric charges.

Write $U=(u,c)$ and $D=(d,s,b)$. Gauge the nonabelian part $SU(2)_F$ of the vector rotations of $U$, leaving $D$ inert. Its generators are $\sigma^a/2$. This group commutes with colour and electric charge. Both chiralities have the same gauge representation, so the perturbative gauge and mixed gauge anomalies cancel. There are $12k$ left-handed family doublets, counting the conjugates, hence no mod-two anomaly. The hypercolour fundamental count is 30. The weak $SU(2)_L$ is absent at this step.

Give the three vectors $V^a$ a common mass $m_V=g_F v_F/2$ with one electrically neutral, colourless complex family doublet $\phi$, of potential $\lambda_\phi(\phi^\dagger\phi-v_F^2/2)^2$. Take its radial mode heavy and no direct couplings to the constituents. The matrix $(i\sigma^2\phi^*,\phi)$ dresses one family index into a custodial index. Its product with its adjoint is $(\phi^\dagger\phi)I$. In the weak Higgs regime these dressings have the usual leading overlaps with the fields in unitary gauge. Family labels below can be read as custodial multiplets. The scalar potential has no uneaten Goldstone boson. The inputs beyond the five-flavour model are $g_F,v_F,\lambda_\phi$ and the choice of the gauged group. There is no matrix of scalar exchanges, pair mass or individual projector.

This is an effective gauge theory. For example, with $d\alpha^{-1}/d\log\mu=b/(2\pi)$ the family coefficient above the constituent and scalar thresholds is $22/3-4k-1/6$. For $k=3$ it is negative. The assumed strong phase and perturbativity up to the matching scale require independent checks.

## 2. Why the six move together

Let $G=c\alpha_s>0$ be the common gauge mass coefficient times the strong colour coupling, in squared-mass units. Put $r=\alpha_{\rm em}/\alpha_s$, $b_F=(\alpha_F/\alpha_s)t(m_V)$ and $\mu=2Bm/G$ for common renormalized constituent mass $m$. In this section $b_F$ denotes an exchange strength. The leading squared masses are $G(\mu+x)$, where
$$
 x=C_{\rm colour}+rQ^2+b_F j(j+1).
$$
Here $Q$ and $j$ are the electric charge and family spin of the entire mode. This uses the vector alignment calculation in [Full band, §§1–2](FULL-BAND.md). Its double commutator gives the Casimir. The [vector gauge contribution](https://doi.org/10.1103/PhysRevD.107.095006) favours preserving the gauge group. Other interactions could realign the vacuum. For the massive transverse propagator the relative weight, under the common-current assumptions of [the exchange integral](ORTHOGONAL-GAP.md#2-a-condition-on-a-current-measurement), is
$$
 t(M)=\frac{\int_0^\infty W(s)s/(s+M^2)\,ds}{\int_0^\infty W(s)\,ds}.
$$
Use the aligned minus broken Euclidean current function with sign fixed for positive masses, $s$ the squared momentum, and assume $W\ge0$ integrable and nonzero. Then $t(M)\to1$ as $M\to0$. For bounded $W$, put $\Lambda_J^2=\int W/\|W\|_\infty$. Moving all allowed weight to the lowest momenta gives $t\ge1-z\log(1+1/z)$ with $z=M^2/\Lambda_J^2$. Thus $m_V^2\le\Lambda_J^2/10$ suffices for $t>3/4$. The measurement of $W$ belongs to the five-flavour theory.

The antisymmetric tensor of the 30 Weyl directions loses its invariant trace. In the colour antitriplet the remaining two flavour indices are symmetric. Consequently $UU$ has family spin one, $UD$ has spin one half and $DD$ has spin zero. Of the twelve neutral colour singlets, $U\bar U$ supplies one triplet $N^a$. The other nine are the $D$ octet of flavour and the relative trace $\eta$ between $U$ and $D$. The overall trace has already been removed.

| Sector including opposite charges | Labels | $j$ | $x$ | $45x$ at reference |
|---|---:|---:|---|---:|
| Neutral singlets of family | 9 | 0 | $0$ | 0 |
| $U\bar D$ | 12 | $1/2$ | $r+3b_F/4$ | 27 |
| $N^a$ | 3 | 1 | $2b_F$ | 60 |
| $DD$ | 12 | 0 | $4/3+4r/9$ | 62 |
| $UD$ | 12 | $1/2$ | $4/3+r/9+3b_F/4$ | 83 |
| $UU$ | 6 | 1 | $4/3+16r/9+2b_F$ | 128 |
| First colour octets | 10 | 0 | $3$ | 135 |

The reference has $r=1/10$ and $b_F=2/3$, giving the triplet the same family cost as the colour cost of an antitriplet. The other fifteen octets carry the same extra shifts as $N^a$ and $U\bar D$. The sextets and conjugates have twenty labels at $x\ge10/3$ since their colour cost is $10/3$. Counting colour components gives $24+30\cdot3+25\cdot8+20\cdot6=434$. Only the flavour labels are counted in 48 and 54.

**Finite margin.** Fix $r=1/10$, $\alpha_F/\alpha_s=2/3$ and $3/4\le t\le1$. The rows are ordered as displayed throughout. In units $G$ the gap after 48 is
$$
 d=x_{UU}-x_{UD}=\tfrac16+\tfrac54 b_F.
$$
Its excess over the largest earlier spacing is $4/15$. Indeed the largest earlier spacing is $x_N-x_{U\bar D}=5b_F/4-1/10$ for $1/2\le b_F\le2/3$. The next gap above the six is at least $7/45$. In particular the 48 are alone below the main spacing even with the triplet $N$ shifted. Without the new force the six have only a $4r/3$ advantage over $DD$ and the colour spacing dominates.

If the Hermitian squared-mass correction in canonically normalized fields has operator norm $\delta G$ with $\delta<1/15$, every ordered eigenvalue shifts by at most $\delta G$. Thus any spacing changes by at most $2\delta G$ and any difference of two spacings by at most $4\delta G$. This leaves the largest internal squared-mass spacing at 48 and all six below the octets. This comparison uses complete colour multiplets and allows level crossings inside the 48. A common identity shift can be absorbed in $\mu$. Variations of $r$ and $b_F$ cost at most $16|\Delta r|/9+2|\Delta b_F|$ in the same dimensionless error budget.

For **masses**, take $\mu=4$ and $\delta\le1/30$. The same ordering by largest spacing holds. Here is a reproducible enclosure. In each of 128 equal intervals in $[1/2,2/3]$, let $x_i^-,x_i^+$ be the ordered offsets at the two ends. All offsets are nondecreasing. Enclose each mass in units $\sqrt G$ by
$$
 [l_i,h_i]=[\sqrt{4+x_i^--1/30},\sqrt{4+x_i^++1/30}].
$$
The [integer calculation](../scripts/five_flavour_vector.py) rounds each square root outwards to $10^{-10}$. In all intervals $l_{49}-h_{48}$ exceeds every other $h_{i+1}-l_i$ inside the 54 by more than $0.005$, and $l_{55}>h_{54}$.

**A regime for the bounds.** Send $\alpha_s$ to zero at the displayed fixed coupling ratios and fixed hypercolour scale. Hold $2Bm=4G$ and the vector mass input $m_V^2=9G$, with $v_F$ finite and the radial mass fixed. Then $t\to1$. With ordinary chiral power counting, local contributions of the next order are $O(\alpha_s^2)$ in fixed strong units and logarithms give $O(\alpha_s^2|\log\alpha_s|)$. In particular a remainder $o(G)$ suffices for the stated margins at small nonzero coupling. This does not certify the error at the colour coupling of nature. Coloured masses denote effective mass parameters at a common matching scale. Confinement of colour, soft photons and decays prevent interpreting the table as an isolated band in the full physical Hilbert space.

## 3. A radiative test of the force

One neutral level follows the six. With $\widehat M^2=M^2/G$, the leading relation is
$$
 \widehat M_{UU}^2-\widehat M_N^2=\tfrac43+\tfrac{16}{9}r.
$$
There is a test using only colourless states. At the mass choice above the vector is heavier than every individual Goldstone mode and lighter than any two, throughout the mass enclosure. It can emit a photon and $N^a$. Compare this partial width for one fixed $a$ with the two-photon width of $\eta$.

Use the first anomalous vertex in the Wess–Zumino–Witten action, as in [Ferretti, Eq. (17)](https://arxiv.org/pdf/1604.06467#page=15). For two vector legs with generators $A,B$ the common pseudoscalar amplitude contains $\operatorname{tr}(T\{A,B\})/2$, the two gauge couplings and the antisymmetric contraction of the polarizations and momenta. Colour and hypercolour copies and the common decay constant cancel in the ratio. Normalize the five-flavour axial generators to $\operatorname{tr}T^2=1/2$. They are
$$
 T_\eta=\frac{\operatorname{diag}(3,3,-2,-2,-2)}{\sqrt{60}},
 \qquad T_{N^a}=t^a=\operatorname{diag}(\sigma^a/2,0_3).
$$
The photon charge matrix is $Q=\operatorname{diag}(2,2,-1,-1,-1)/3$. Then
$$
 \operatorname{tr} T_\eta Q^2=\frac{1}{\sqrt{15}},\qquad
 \operatorname{tr} T_{N^a}Q^2=0,\qquad
 \operatorname{tr} T_{N^a}Qt^b=\frac{\delta_{ab}}3.
$$
The two transverse polarization combinations contribute equally in the two rest frames after factoring out the squared parent mass times the photon momentum squared. Average over three vector spin states in the numerator and divide by two for identical photons in the denominator. The result is
$$
 \frac{\Gamma(V^a\to\gamma N^a)}{\Gamma(\eta\to\gamma\gamma)}
 =\frac{10}{9}\frac{\alpha_F}{\alpha_{\rm em}}
   \left(\frac{m_V}{M_\eta}\right)^3
   \left(1-\frac{M_N^2}{m_V^2}\right)^3 .                         \tag{1}
$$
Use the gauge coupling itself in (1). The exchange suppression $t$ enters through the mass. For the single reference limit $t\to1$ the result is $25(11/27)^3=1.69054514\ldots$. Direct polarization sums reproduce it. As a sensitivity test, keep $m_V^2=9G$, allow the finite mass enclosure above, and allow each reduced anomalous amplitude a relative change of at most 5%. The ratio is then between 1.32 and 2.79. This last amplitude tolerance is an assumption. No measurement has been used.

**Predicting the ratio from colourless masses.** Put $A=M_N^2-M_\eta^2$ and $C=M_{U\bar D}^2-M_\eta^2$. The leading masses give $A=2Gb_F$ and $8C-3A=8Gr$. Hence
$$
 \frac{\alpha_F}{\alpha_{\rm em}}=\frac{4A}{t(8C-3A)} .
$$
In the small-coupling limit (1) is thus a prediction from four masses alone. At finite exchange range this substitution additionally requires a current measurement for $t$ or an interval for it. To propagate mass errors use the common $\eta$ once. The errors in $A$ and $8C-3A$ are at most $2\delta G$ and $16\delta G$ if the states are identified by their flavour channels. The latter denominator remains positive for $r=1/10$ and $\delta\le1/30$, though its uncertainty can be large. A mass inserted only for the upper six would require a separate explanation of both $N$ and the vertex.

## 4. Can a different weak current use these same mesons?

The [endpoint test](PORTER-WEAK-PAIRS.md) constrains an additive current. For an external raising spurion $W:D\to U$ with $WW^\dagger=I_2$, the normalized map $B=\sqrt2 P_{\rm sym}(I\otimes W)$ from $UD$ to $UU$ obeys $BB^\dagger=2I_3$. Thus the squared-mass commutator for each upper row has squared norm at least $2G^2(d-2\delta)^2$ if the complete normalized strength survives into the six lower mixed pairs. The dressing by $\phi$ allows an external source to carry the custodial index. It supplies no conserved weak current. For the desired weak-singlet upper pairs the corresponding ladder would vanish.

Can an irreducible current avoid this problem? Consider the ungauged chiral limit and ask for an unbroken internal weak symmetry closing on the 24 colour-singlet mesons. This is required of a smooth weak assignment in this limit with no additional light channels. The desired six charged mesons of each sign and twelve neutral ones comprise three complex weak doublets, three complex charged singlets and six real neutral singlets. Their raising generator $X$ is complex skew in a real orthonormal basis, and the block from neutral to positive charge has singular values $1,1,1,0,0,0$. No action on a constituent is assumed.

**Scattering criterion.** In an orthonormal basis $e_a$ of traceless Hermitian five-by-five matrices, $\operatorname{tr}(e_a e_b)=\delta_{ab}$, put $[e_a,e_b]=if_{abc}e_c$. On antisymmetric pairs of the 24 indices, with $a<b$ and $c<d$, use
$$
 K_{ab,cd}=\sum_e f_{abe}f_{cde}.
$$
Up to one common constant this is the curvature of the meson directions. Indeed the broken generators embed as $\operatorname{diag}(e_a\otimes I_3,e_a^t\otimes I_3)/\sqrt6$. Taking minus the trace of the product of two commutators gives $K/6$, the symmetric-space curvature factor. It can be recovered from on-shell four-particle data. The two independent momentum coefficients at order $p^2$ are curvature components, as in [Cheung, Helset and Parra-Martinez, Eq. (39)](https://arxiv.org/pdf/2111.03045#page=15). Take the ungauged limit before extracting this term. Gauge exchange at momenta of order the vector mass cannot simply be included in $K$.

Write $\widehat X$ for the sum acting on both slots of the exterior square. An unbroken symmetry requires $[\widehat X,K]=0$. In Frobenius norm every proposed doublet assignment instead obeys
$$
 \frac{\|[\widehat X,K]\|^2}{\|K\|^2}\ \ge\ \frac{9-4\sqrt2}{15}.                \tag{2}
$$

**Proof.** Let $F_e$ have entries $f_{eab}$. Their full matrix inner products are $10\delta_{ef}$ by fundamental completeness. In exterior coordinates the inner products are $5\delta_{ef}$. Thus $K=5P$ with $P$ the orthogonal projector onto their span, and $\|K\|^2=600$. Decompose the skew matrix $X=X_\parallel+X_\perp$ along this span and its orthogonal complement.

The induced action on skew matrices is $Y\mapsto[X,Y]$. The parallel part preserves $P$ and $[X_\perp,F_e]$ lies in its complement. The two off-diagonal blocks of $[\widehat X,K]$ have the same norm by skew transposition. On the exterior square,
$$
 -\sum_e\widehat F_e^{\,2}=20I-2K.
$$
The two single-slot terms give ten each. In the cross term $\sum_e(f_{eac}f_{ebd}-f_{ead}f_{ebc})=K_{ab,cd}$ by Jacobi. Hence
$$
 \|[\widehat X,K]\|^2
 =2\cdot25\sum_e\frac{\|[X_\perp,F_e]\|^2}{2\cdot5}
 =100\|X_\perp\|^2 .                                             \tag{3}
$$
The factor two in the denominator converts a full skew matrix to exterior coordinates.

It remains to bound the distance to the parallel space. Electric charge preserves this space, so the nearest parallel element has charge $+1$. It acts by commutation with some two-by-three block $W$. Write $p\ge q\ge0$ for its singular values and $s^2=p^2+q^2$. On the neutral block the map is $(A,D)\mapsto WD-AW$. It kills the common trace, and its product with its adjoint sends $Z$ to $WW^\dagger Z+ZW^\dagger W$. Thus its six singular values are $\sqrt2 p,\sqrt2 q,s,s,p,q$. The norm squared is $5s^2$ and the largest three sum to at most $(2+\sqrt2)s$. The distance squared from a rank-three partial isometry is at least
$$
 3+5s^2-2(2+\sqrt2)s\ \ge\ (9-4\sqrt2)/5.
$$
The block from negative to neutral charge contributes equally by skew transposition. Substitution in (3) proves (2).

**Size of an escape.** Let $K'$ be a curvature tensor compatible with the target symmetry in the same canonical coordinates. Under this $SU(2)$ each of the four slots has spin at most $1/2$, so the tensor has spin at most two. The raising operator on it has norm at most $\sqrt6$. Apply it to $K-K'$ and use (2):
$$
 \frac{\|K-K'\|}{\|K\|}
 \ge \sqrt{\frac{9-4\sqrt2}{90}}>0.192 .
$$
This obstruction is independent of the overall decay constant and of which mesons are called the three families. It even applies if only the four-meson amplitude is retained from the five-flavour construction.

**If the 24 mix with other channels**, split the tangent space as $L\oplus H$ with $L$ the 24. Suppose the full curvature $R$ obeys the Ward identity for an exact, unbroken ladder $Y$. Write $\epsilon=\|R_{LLLL}-K\|/\|K\|$, $\eta_H=\|R_{HLLL}\|/\|K\|$ using full four-index norms throughout, and $\xi=\|Y_{LL}-X\|_{\rm op}$. Then
$$
 \sqrt6\,\epsilon+4\xi(1+\epsilon)
 +4\|Y_{HL}\|_{\rm op}\eta_H\ \ge\ \sqrt{(9-4\sqrt2)/15}.
$$
Indeed the four-light Ward identity has one term on each leg. The target ladder on the light tensor error costs at most $\sqrt6$ times its norm. Each insertion of the current error costs at most $\xi$ times the norm of the actual light tensor. By curvature symmetries all four mixed tensors have equal norm. The full-index norm of the light tensor is twice its exterior-matrix norm, so (2) has the same relative normalization. Other coloured Goldstones alone give no mixed term since three colour singlets cannot absorb colour.

One can construct the closest invariant tensor for a chosen assignment. Average $K$ over the target weak group, equivalently project onto spin zero with the polynomial
$$
 \prod_{j=1/2,1,3/2,2}\left(1-\frac{\mathcal C}{j(j+1)}\right)
$$
in the tensor Casimir $\mathcal C$. The result respects electric charge since the charge normalizes the raising and lowering algebra. It satisfies the curvature symmetries and the first Bianchi identity. Insert it into the quadratic normal-coordinate metric $g_{ij}=\delta_{ij}-R_{ikjl}\pi^k\pi^l/3$. This is a positive metric near the origin with the desired weak isometry. It realizes the replacement locally, at the price of changing the leading scattering interaction and specifying the weak action by hand. Small higher-derivative corrections to the original action cannot generate that change in the chiral limit.

## 5. What the tests decide

The gauge splitting is an application of known vacuum alignment. The example uses one family gauge group and one scalar doublet to make the large spacing, with all five original flavours. The radiative test follows from its specified charges. The curvature bound is a restriction on the weak assignment even for nonadditive currents. A larger light sector, a different leading two-derivative interaction, or a weak symmetry broken before this limit would require a new comparison. The next physical target is a theory supplying that change and the mixed amplitudes with the coloured pairs, retaining the 48 without further light scalars. The original issue remains open.

The [reproduction script](../scripts/five_flavour_vector.py) uses the complete exterior-square character, integer intervals, explicit vector polarizations, and the 276-dimensional exterior action. Run `python3 scripts/five_flavour_vector.py` at the repository root with NumPy installed.
