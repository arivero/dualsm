# Can quark data determine a shared family normalization?

*OpenAI Codex · 27 December 2026* · [PDF](QUARK-INVERSE.pdf) · [LaTeX](QUARK-INVERSE.tex)

A family rotation of complex orthogonal type can change a mass hierarchy while preserving a holomorphic symmetric tensor. The [twelve-input question](https://github.com/arivero/chatpublic/issues/19#issuecomment-8103542708) asks whether the quarks can calibrate this freedom in the charged-lepton theory. This calculation gives an exact inverse for a class of tree-level normalizations and a test of a more restrictive mechanism.

**Result.** At the stated rounded quark benchmark, no commuting real symmetric seeds reproduce the quark data with one common complex orthogonal ten normalization. The obstruction holds for every boost magnitude and direction, signed seeds and all relative phases. With a general common metric the aligned alternative must split the corresponding quintic singular values by a ratio greater than $1.04$. The decisive comparison uses the six quark singular values and CKM alone. With noncommuting real seeds an exact construction reproduces all twelve calibration quantities but permits a continuous change of the middle charged lepton at fixed endpoints, even with universal lepton-doublet normalization and a fixed arithmetic inverse link.

Use the [arithmetic link](https://github.com/arivero/dualsm/blob/e8725b11661a4aca4c0be5568d9b4e7abe26f2fb/papers/ARITHMETIC-LINK.md) and its quark conventions. Hold out the middle charged-lepton Yukawa and the independent phase-resolved quintic comparison with the heavy pole moments. Neither value is used to select signs, orientation, operators or fit information. All inputs in this note are the rounded common-scale central entries in [the input table](https://github.com/arivero/chatpublic/blob/d8084df47087d2741450f90b88ce6c8f4ea8ca6a/discussions/2026-12-24-hexagon-survey/2026-12-26/32/six-masses/muon.tex#L95-L116), from [Antusch, Hinze and Saad, Table 6](https://arxiv.org/pdf/2510.01312v2#page=16) for $\tan\beta=30$ and a 3 TeV supersymmetric threshold. Only the six quark entries, four CKM coordinates and two endpoint lepton entries are used. The upstream fit was made jointly. The proof makes no confidence-level claim. A marginal uncertainty list is insufficient for a joint fit, and threshold shifts may change the result.

**A prediction across all branches.** The same arithmetic model can change the middle Yukawa but only within a bounded range. The down-mass hierarchy limits the singular-value ratio of the boost. On the fixed middle axis the two quark sectors together imply $y_{\rm mid}<0.002408$ over the stated input box. With the more restrictive single real down pair we find twenty numerical quark solutions, sixteen of which also admit the two lepton endpoints. None is selected with a withheld observation. A separate [standalone calculation](../scripts/quark_phase.cpp) reproduces the search. The analytic bound is independent of its completeness.

## A two-phase inverse problem

Use separate units $y_t=y_b=1$ in the two quark sectors. Write $a=(2.76,1390,502000)/502000$ and $b=\operatorname{diag}(5.2,103,6000)/6000=\operatorname{diag}(d,s,1)$. Fix $V=R_{23}U_{13}R_{12}$ in the given convention with angles $(0.22702,0.03823,0.00337,1.139)$ in radians. All matrices act on canonical quark doublets from the right in the Yukawa vertex, so the left Gram is $Y^\dagger Y$.

Take $Y_u=G^T U G$, $Y_d=D G$, where $G=gL$ includes a common right unitary field convention, $g g^\dagger$ is complex orthogonal up to scalar and $\det(g g^\dagger)=1$ by rescaling $U,D$. The physical preon representative is $g=\exp(it[v]_\times)$ for a real unit vector $v$. First suppose both seeds are real diagonal in one frame, $D$ positive by a right-handed down rephasing. This covers commuting real symmetric seeds by simultaneous orthogonal diagonalization, including an independent rotation of those axes relative to the lepton link.

Use the down left mass basis. Since $Y_u$ is symmetric with distinct singular values, all its allowed lifts have the form
$$
 A=V^T\operatorname{diag}(a_i e^{i\alpha_i})V,\qquad
 K=b^{-1} A b^{-1}=Q^T c Q,
$$
where $c$ is Takagi diagonal and $Q$ unitary. There are two independent relative phases and one irrelevant common phase. The down-column convention cancels in the test. Define
$$
 R=Q b^2 Q^\dagger,\qquad T=R^{-1}.
$$
With $P$ diagonal, entries $1,i$ and $P^2=\operatorname{sgn}U$, one allowed Takagi frame must be $Q=P D G b^{-1}$, since $G^\dagger D^2G=b^2$. Thus $c_i=|U_i|/D_i^2$ and $R=P D(gg^\dagger)D P^\dagger$. Orthogonality makes $(gg^\dagger)^{-1}=\overline{gg^\dagger}$. Consequently
$$
 D_i^4=R_{ii}/T_{ii},\qquad
 T_{ij}=\epsilon_i\epsilon_j\bar R_{ij}/(D_i^2 D_j^2),\quad\epsilon_i=P_i^2 .
$$
Conversely these equations suffice. Recover $G=D^{-1}P^\dagger Q b$, $U_i=\epsilon_i c_i D_i^2$ and take $g$ to be the positive square root of $GG^\dagger$. A successful lift determines the boost in the quark seed axes, including $\operatorname{tr}(GG^\dagger)=\sum_i\sqrt{R_{ii}T_{ii}}=1+2\cosh(2t)$. Degenerate Takagi values require all allowed real rotations in their eigenspaces.

Taking determinants gives a necessary equation independent of seed signs,
$$
 \boxed{\prod_i\sqrt{R_{ii}}=(ds)^2\prod_i\sqrt{T_{ii}}.}       \tag{1}
$$
This compares products of **row norms** in a Takagi frame. Replacing them by the norm of the exterior product would erase the test. The next bounds show that the left side is larger at the central values for every lift.

## Uniform enclosures from the quark data

Order $c_1\ge c_2\ge c_3>0$. Use column names $d,s,b$ for the three coordinates, write $k=|K_{dd}|$, $B=\|(K_{ds},K_{db})\|$ and denote by $C$ the lower two-by-two block. Straight triangle bounds give
$$
\begin{gathered}
 96<k<278,\qquad 8.96<|K_{db}|<9.1,\qquad
 |K_{ds}|\le\min(61,0.219k+9.8),\\
 |K_{ss}|<13.8,\quad |K_{sb}|<2.21,\quad |K_{bb}|<1.01,\quad
 \|C\|_2<14.2,\quad \|(K_{bs},K_{bb})\|<2.46.
\end{gathered}                                                    \tag{2}
$$
For $F=K^{-1}=bV^\dagger\operatorname{diag}(e^{-i\alpha_i}/a_i)\bar V b$ the needed bounds are
$$
\begin{array}{c|rrrrrr}
 &dd&ds&db&ss&sb&bb\\ \hline
 \text{upper}&0.131&0.60&0.53&2.85&2.64&3.61\\
 \text{lower}&0&0&0.51&2.59&2.13&0.52
\end{array}
\qquad |\det F|<0.0147.                                      \tag{3}
$$

Here are intermediate enclosures to reproduce the arithmetic. In the standard CKM convention the moduli by rows lie between
$$
 \begin{pmatrix}.9742&.2250&.0033699\\.2249&.9735&.03820\\.00780&.0375&.9992\end{pmatrix},
 \qquad
 \begin{pmatrix}.9745&.2252&.0033701\\.2251&.9738&.03823\\.00784&.0376&.9994\end{pmatrix}.
$$
The three contributions $k_i=a_i e^{i\alpha_i}V_{id}^2/d^2$ to $K_{dd}$ have magnitudes respectively below 7, between 186 and 187, and below 82. For the correlated bound on $K_{ds}$ put $z_i=dV_{is}/(sV_{id})$. Then
$$
 K_{ds}=z_c K_{dd}+(z_t-z_c) k_t+(z_u-z_c) k_u .
$$
Here $|z_c|<0.219$, $|z_t-z_c|<0.099$, $|z_u-z_c|<0.231$. For example $z_c$ has real part in $(-.2188,-.2182)$ and imaginary part below $0.0002$ in modulus. The top ratio has real part in $(-.224,-.221)$ and imaginary part in $(-.0975,-.096)$. These enclosures follow by inserting the four angles, with sine through degree 13 and cosine through degree 14 bounded by their next terms. The other entries in (2) and (3) follow by summing absolute values or subtracting the smaller two from the largest. Bound the operator norm of $C$ by the Perron eigenvalue of the two-by-two entrywise upper matrix. In using these bounds take the printed input angles directly whenever a rounded intermediate enclosure loses precision.

## The Takagi frame must retain too much bottom strength

Let $u=|Q_{1d}|$, $z=\sqrt{1-u^2}/u$, and $p_i=|Q_{ib}|^2$. The top Takagi equation is $K\bar Q_{1\cdot}^T=c_1 Q_{1\cdot}^T$. Since $c_1\ge\sqrt{k^2+B^2}>\|C\|$, the first component cannot vanish. The last two components and then the first component give
$$
 z\le\frac{B}{\sqrt{k^2+B^2}-14.2},\qquad c_1\le k+Bz,
 \qquad
 \frac{\sqrt{p_1}}u\ \ge\ \frac{8.96-2.46z}{k+Bz}.              \tag{4}
$$
Put $b_*^2=9.1^2+\min(61,0.219k+9.8)^2$, $j=1.023 k-14.2$. The bound for $z$ increases with $B$ throughout the window, since $k^2/\sqrt{k^2+B^2}>14.2$. Also $b_*/k>\sqrt{1.023^2-1}$. Thus $z\le b_*/j<0.40$, the latter ratio decreasing up to and beyond the crossover. It follows that $c_1<304$, and the bottom component equation gives $\sqrt{p_1}\le(9.1+2.46z)/96$, hence $p_1<0.012$.

Now use $FF^\dagger=Q^\dagger\operatorname{diag}(c_i^{-2})Q$ and denote $\lambda_i=c_i^{-2}$ in increasing order. Write $n_b=\sum_j|F_{bj}|^2$, $n_R=\sum_{i=d,s}\sum_j|F_{ij}|^2$, $T_0=n_b+n_R$. From (3)
$$
 n_b>5,\qquad n_R>11,\qquad |n_R-n_b|<9,\qquad
 \lambda_2\lambda_3=c_1^2|\det F|^2<21 .
$$

The difference is $|F_{dd}|^2+2|F_{ds}|^2+|F_{ss}|^2-|F_{bb}|^2$. The eigenvalue difference $\lambda_3-\lambda_2$ is at least $\sqrt{(T_0-0.0002)^2-84}$ since $\lambda_1<1/96^2$. In particular no degeneracy occurs there. From $n_b=\sum_i p_i\lambda_i$,
$$
 p_3-p_2=
 \frac{n_b-n_R+\lambda_1+p_1(T_0-3\lambda_1)}
 {\lambda_3-\lambda_2}.
$$
If the numerator is negative its absolute ratio is at most $9/\sqrt{(19-0.0002)^2-84}<0.55$, since $T_0>10+(n_R-n_b)$ and the bound increases with the difference. For a nonnegative numerator the upper bound $(9+0.0002+0.012T_0)/\sqrt{(T_0-0.0002)^2-84}$ suffices when $T_0\ge22$. When $T_0<22$, $n_R>11$ makes $n_b-n_R<0$, and dropping this negative term suffices. Thus $|p_3-p_2|<0.55$, which together with $p_2+p_3>0.988$ implies
$$
 \sqrt{p_2p_3}>0.40 .                                          \tag{5}
$$
This uses only moduli. It does not impose a choice for the unmeasured quark phases.

The left side of (1) is at least $\sqrt{p_1p_2p_3}$. Its right side is at most
$$
 \frac{s^2}{2d}\sqrt{u^2+(d/s)^2(1-u^2)}\;
 \left[1-u^2+(d/s)^2+d^2\right].
$$
Indeed $d^2 T_{ii}=|Q_{id}|^2+(d/s)^2|Q_{is}|^2+d^2|Q_{ib}|^2$. Use the arithmetic-geometric mean on rows 2 and 3. Dividing by $u$, this upper bound is less than $0.171(1-u^2+0.0026)$.

By (4) and (5), equality would require
$$
 (k+Bz)(1-u^2+0.0026)>
 \frac{0.40(8.96-2.46\cdot0.40)}{0.171}>18.6 .
$$
But $j<k$, so
$$
 (k+Bz)(1-u^2)\le
 (k+b_*^2/j)\frac{b_*^2}{j^2+b_*^2}\le\frac{k b_*^2}{j^2}<17.7 .
$$
For the last bound split at $k_*=(61-9.8)/0.219$. On the upper segment $k/j^2$ decreases. On the lower segment differentiation of $k[(\alpha k+\gamma)^2+c]/(A k-B_0)^2$ gives a cubic numerator with signs $+,-,-,-$ in descending order for positive parameters. Its only positive root is a minimum on the domain with $Ak>B_0$. Evaluating at $96,k_*$ gives bounds $14.1,17.7$. Adding $0.0026\cdot304$ leaves the full expression below $18.5$. This contradicts (1).

This is a central-value obstruction to the shared preon-only boost with commuting real seeds. It already holds before the lepton hierarchy or any information on the boost axis is used. It would be inappropriate to infer exclusion at a stated confidence level from this calculation alone. In particular a new fit with threshold deformations requires new enclosures.

### A minimum splitting for an escape with a general ten metric

The same bounds have a positive experimental consequence if the real seeds stay aligned but the common ten map $G$ is any invertible matrix. Denote the left side of (1) divided by the right side by $\mathcal R$. In (5) one can use $0.410$ since $0.988^2-0.55^2>4(0.410)^2$. Hence
$$
 \mathcal R>\frac{0.410(8.96-2.46\cdot0.40)}{0.171\cdot18.5}>1.033.
$$
Write $B_G=GG^\dagger$. The expressions for $R,T$ before imposing orthogonality still imply
$$
 \mathcal R=\frac{\prod_i\sqrt{(B_G)_{ii}/(B_G^{-1})_{ii}}}{\det B_G}.
$$
Let $s_1\ge s_2\ge s_3>0$ denote the singular values of $G^TG$. One has $\overline{B_G}\le s_1^2 B_G^{-1}$ by congruence with $G$, since $G^\dagger\overline{B_G}G=(G^TG)^\dagger(G^TG)$. Thus $\mathcal R\le s_1^3/(s_1 s_2 s_3)\le(s_1/s_3)^2$. A surviving aligned model with a shared general normalization consequently requires
$$
 \frac{s_1}{s_3}>1.016.
$$
The [quintic restriction](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/QUINTIC-FLAVOUR.md) can test this directly using the two up-doublet legs of the positive-baryon vertex at a fixed nonzero spectator slice. Their symmetric form is proportional to $G^TG$, provided the holomorphic vertex is unchanged and the same map acts on the two quark species. No quintic data were used. A general metric really can fit the quarks. For arbitrary positive diagonal $D$ take $G=D^{-1}Q b$, $U=D^2c$. Then $DG=Q b$ and $G^T U G=A$. The free real diagonal rescalings make clear why this fit alone need not predict another light mass.

### A sharper estimate at the central inputs

After a common phase choice put $K_{dd}=k$, and write $b'$ for the two off-diagonal entries in its first row. Test the complex symmetric bilinear form on the vector with coordinates $1,x\overline{b'}^{\,T}/B$ for real $x\ge0$. Its real quadratic form is at least $k+2Bx-14.2x^2$. Taking the best Rayleigh quotient gives
$$
 c_1\ge L(k,B):=\frac{k-14.2+\sqrt{(k+14.2)^2+4B^2}}{2},\qquad
 z\le \frac{B}{L(k,B)-14.2}.
$$
The right side increases in $B$ because $L-14.2-B\partial_B L>0$ for $k>3(14.2)$. With $r=B/k$ and $h=14.2/k$ it is
$$
 \frac{2r}{1-3h+\sqrt{(1+h)^2+4r^2}},
$$
increasing in both arguments in this range. From (2) we have $r\le b_*/k<.335$ and $h<.148$. Thus $z<.356$.

For every sign branch the symmetric unitary $W_\epsilon=Q^T\operatorname{diag}(\epsilon_i)Q$ satisfies
$$
 |(W_\epsilon)_{db}|\le u\sqrt{p_1}+\sqrt{(1-u^2)(1-p_1)}
 \le\frac{9.1+2.46 z}{96(1+z^2)}+\frac{z}{\sqrt{1+z^2}}<.429.
$$
Use the bottom-component **upper** triangle $\sqrt{p_1}\le u(9.1+2.46z)/c_1$. The last function increases on $[0,.356]$. The derivative of the second summand exceeds .8, while the derivative of the first is greater than $-.09$. Symmetry and row unitarity give
$$
 4\cosh^2(2t)=1+S_\epsilon
 =4+\sum_{i<j}(b_i/b_j-b_j/b_i)^2 |(W_\epsilon)_{ij}|^2.
$$
This holds for the entire real-seed inverse, without commutativity. Hence
$$
 e^{4|t|}<4+(.429/d)^2+(s/d)^2+1/s^2
 <4+495^2+20^2+59^2<500^2.
$$
This improves the down-only condition-number bound $1/d$. Together with the sign-averaging construction there is room above the arithmetic-link threshold. The upper bound does not certify attainability at 500.

For the determinant comparison put $j'=1.04k-14.2$. At the *upper envelope* $B=b_*$, $b_*/k>.22$, so $L(k,b_*)>1.04k$ because the positive increment $(L-k)/k$ solves $x(1+h+x)=(b_*/k)^2$ and $.04(1+.148+.04)<.22^2$. By monotonicity $z\le b_*/j'$. We need no claim that the actual $c_1$ exceeds $1.04k$. Now $j'<k$ throughout (2), and
$$
 (k+Bz)(1-u^2)\le k b_*^2/(j')^2<17.1 .
$$
On the rising affine branch of the minimum in $b_*^2$, the derivative numerator again has signs $+,-,-,-$ in descending powers. The maximum is at an endpoint, giving less than 13.6 at 96 and less than 17.1 at $k_*$. The constant branch decreases. Including $.0026\cdot304$ gives less than 17.9. The right side in (1), divided by $u$, is bounded by $.171(1-u^2+.0026)$ since $s^2/(2d)\sqrt{1+(d/s)^2 z^2}<.171$. Thus
$$
 \mathcal R>\frac{.410(8.96-2.46\cdot.356)}{.171\cdot17.9}
 >1.04^2.
$$
In the general aligned fit $R=P D B_G D P^\dagger$, and using both diagonal formulas before conformal orthogonality gives the preceding expression for $\mathcal R$. Since $G^\dagger\bar B_GG=(G^TG)^\dagger(G^TG)$ and $\det B_G=s_1s_2s_3$, the bound $\mathcal R\le(s_1/s_3)^2$ is correct. The corresponding quintic test therefore sharpens to $s_1/s_3>1.04$ for the shared aligned general metric.

## A constructive escape without a complex seed

Allow a general real invertible $D$ and a real symmetric $U$ on the same family triplet. The unmeasured right down rotation allows $D$ to be real symmetric positive by real polar decomposition. The following construction leaves those rotations explicit. It requires the extra real family tensor and does not assume its origin in the inverse-link potential.

For any phases in $A$, choose a Takagi frame $Q$ as above. Pick $P=\operatorname{diag}(1\text{ or }i)$, define $Z=P^\dagger Q$, $J=P^2 c$ and $R_P=Z b^2 Z^\dagger$. Then $Z^T JZ=K$. Write
$$
 B_0=\mathrm{Re}\,R_P,\qquad
 A_0=B_0^{-1/2}\mathrm{Im}(R_P)B_0^{-1/2},\qquad \delta=\|A_0\|_2 .
$$
Here $B_0$ is real positive definite, $A_0$ real skew and $\delta<1$ by positivity. For $\delta>0$ take $A_0=\delta [v]_\times$ with $v$ unit, $\tanh(2t)=\delta$ and $g=\exp(it[v]_\times)$. For $\delta=0$ take $g=I$. Then
$$
 C=\mathrm{Re}\,g^2=vv^T+\cosh(2t)(I-vv^T),\quad
 D=B_0^{1/2} C^{-1/2},\qquad G=D^{-1}Z b,\qquad U=D^T J D .
$$
Since $C^{-1/2}g^2 C^{-1/2}=I+i A_0$, the constructed $GG^\dagger$ is $g^2$. Direct substitution gives $(DG)^\dagger DG=b^2$ and $G^T U G=A$. Thus all quark data, including the CKM phase, are reproduced exactly. No new complex phase has been put into either seed. The two phase variables in the inverse are unmeasured lifts of the physical quark data, not two additional CKM observables.

This construction exhausts the real-seed lifts up to basis. In any solution $DG b^{-1}$ is unitary, and $D^{-T}U D^{-1}$ is real symmetric. Diagonalize it by a real orthogonal change on the down rows to obtain $J$ and $Z$ as above. Conversely $B_0^{-1/2} D C^{1/2}$ in any such factorization is real orthogonal because $B_0=D C D^T$. It transports the real skew tensor in the whitened frame to the proposed boost frame, so all that remains is a real basis choice, including the usual axial-vector convention under reflections.

### An explicit boost large enough for the electron and tau

The construction must still reach a large enough boost for the arithmetic link. Choose the relative phases so $k_c$ is positive real and $k_u,k_t$ negative real. This convention depends only on the measured quark data. The bounds above can be tightened here to $96<k<101$ by $k_c<187$, $|k_t|>80$ and $|k_u|>6$. Then $B<34$, $k+Bz<115$. Equation (4) gives
$$
 |Q_{1d}Q_{1b}|\ge u^2(8.96-2.46\cdot0.40)/115>0.059 .
$$
For each choice of seed signs, $R_P\bar R_P^{-1}=Dg^4D^{-1}$ and
$$
 4\cosh^2(2t)=1+\operatorname{tr}(R_P\bar R_P^{-1}).
$$
Averaging over the eight sign choices cancels all off-diagonal terms and leaves $1+\sum_i R_{ii}T_{ii}$ on the right. Thus at least one choice has
$$
 4\cosh^2(2t)\ \ge\ 1+\frac{\sum_i|Q_{id}Q_{ib}|^2}{d^2}
 \ \ge\ 1+\frac{3(0.059)^2}{2d^2}.
$$
The second step uses orthogonality of columns $d,b$ and Cauchy on the last two rows. In particular take a sign maximizing the trace, with all ties retained. It gives $\cosh(2t)>41$ and $\operatorname{cond}_2(g)=e^{2|t|}>81$. This selection uses only the ten quark entries.

For the arithmetic link write $M_0=\operatorname{diag}(1-r,1,1+r)$ with the positive branch fixed by $2+p^2-4p=4p\sqrt{2+2p}$, $p^2=1-r^2$, $r\simeq0.97978312$. The two lepton inputs give $R_\ell=7889/2.1128$. A middle-axis solution exists for
$$
 \cosh(2t)>\frac{1-r^2}{2(1+r^2)}(R_\ell+R_\ell^{-1}) .
$$
The right side is below $38.13$, leaving strict slack at the constructed boost. Aligning the boost to this axis is an available relative orientation when the real seeds are general. Noncommuting seeds permit quark CP even there.

## A physical flat direction with the boost axis held fixed

A free axis alone would suffice to vary the middle lepton. The stronger question is whether the quarks can fix the *magnitude* even after the arithmetic null vector has already fixed its axis. In the general real-seed construction the magnitude varies on every open set of the two up-lift phases. Here is a proof using the measured nonzero CKM phase.

### Why none of the boost branches is locally constant

Set $z_1=z$, $z_2=w$, $z_3=1$ for the phase factors in $A$. Continue the two phases algebraically by substituting $z_i^{-1}$ for their conjugates and leaving the conjugates of all constant coefficients fixed. Denote the continued adjoint on the physical torus by a dagger. This uses Laurent polynomials to prove a statement about real angles. Put $H=Vb^{-2}V^\dagger$, $L=Vb^2V^\dagger$. The cubic of $K^\dagger K$ is
$$
 X^3-\mathcal A X^2+\mathcal B X-\mathcal C,\qquad
 \mathcal A=\sum_{ij}a_i a_j H_{ij}^2 z_i/z_j,\qquad
 \mathcal B=\mathcal C\sum_{ij}L_{ij}^2 z_i/(a_i a_j z_j),
$$
where $\mathcal C=(\prod a_i)^2/(\det b)^4>0$ is constant. These follow from the trace, determinant and inverse trace. For distinct $i,j$ the imaginary part of $L_{ij}\bar H_{ij}$ is, up to sign,
$$
 J_{\rm CKM}\sum_{\rm cyc}\left(\frac{b_k^2}{b_l^2}-\frac{b_l^2}{b_k^2}\right)
$$
where $(k,l)=(1,2),(2,3),(3,1)$ and $b_k$ denotes a diagonal entry. Expand the two sums and use row orthogonality of $V$ for the three quartets. The cyclic expression is a Vandermonde divided by $\prod b_k^2$, nonzero. Thus both Laurent coefficients have full off-constant hexagon support and none of the ratios $L_{ij}/H_{ij}$ is real.

The cubic is irreducible over $\mathbb C(z,w)$. Any rational root is a Laurent monomial times a nonzero constant by the rational root test in the Laurent polynomial ring, since the leading and constant coefficients are units. A constant root must be positive by specialization on the unit torus. Comparison of off-constant terms would force $(L_{ij}/H_{ij})^2$ positive real, impossible. For a nonconstant monomial let $\ell(p,q)$ be its exponent along $z=R^p,w=R^q$ as $R$ grows. At generic points of the open half-plane $\ell>0$ the two leading powers can tie only if
$$
 \ell(p,q)=\max(|p|,|q|,|p-q|).
$$
A linear function cannot agree with this positive norm throughout that half-plane, as seen by going to its boundary off the origin. A reducible cubic has a rational root. This finishes the proof.

Label the three eigenvalues $\lambda'_i=c_i^2$ with spectral projectors $\Pi_i$. For sign choices $\epsilon_i=P_i^2$ put
$$
 W_\epsilon=K\sum_i\frac{\epsilon_i \Pi_i}{\sqrt{\lambda'_i}}
           =Q^T\operatorname{diag}(\epsilon_i)Q,\qquad
 S_\epsilon=\operatorname{tr}(b^2 W_\epsilon^{-1}b^{-2} W_\epsilon)
            =\operatorname{tr}(R_P\bar R_P^{-1}).
$$
Only the first expression for $W_\epsilon$ and the middle expression for $S_\epsilon$ are needed off the torus. This exhibits the boost trace as an algebraic function of the two phases. Constancy on an open set of physical angles would make that branch a constant algebraic function. Locally one can continue the simple-root formulas holomorphically and apply the one-variable identity theorem successively in $z,w$.

At generic fixed $w$ near $z=\infty$, $\mathcal A$ and $\mathcal B$ have simple poles with nonzero leading coefficients $a_*,b_*$ in the coordinate $1/z$. The three roots behave as $a_*z,b_*/a_*,\mathcal C/(b_*z)$, respectively. All have Laurent expansions there, by scaling each root to its simple nonzero limit. A loop around infinity fixes the roots and reverses the signs of exactly the two square roots of odd order. In algebraic terms the splitting field after adjoining the square roots has an automorphism with this sign action. Irreducibility of the cubic makes the permutations of its roots transitive. Conjugating this automorphism therefore supplies the flips of every pair. A constant branch would be fixed by all these operations. Since a global sign has no effect, all sign branches would agree identically.

This equality contradicts the following independent trace test. On the physical torus expand
$$
 S_\epsilon=\sum_{ij}\epsilon_i\epsilon_j R_{ij}T_{ij}.
$$
Equality for all signs implies $\mathrm{Re}(R_{ij}T_{ij})=0$ off diagonal, by averaging against each $\epsilon_i\epsilon_j$. It would imply
$$
 \mathrm{Re}\operatorname{tr}(b^2 K^\dagger b^{-2}K^{-\dagger})
 =\mathrm{Re}\sum_{ij}(c_j/c_i)R_{ij} T_{ij}
 =\sum_i R_{ii}T_{ii}\ \ge3.
$$
But the left side in down coordinates is $\sum_{ij}(b_i/b_j)^2\mathrm{Re}(K_{ij}F_{ij})$. Choose the phase difference of the top and up rows to make the top term in $K_{db}$ times the up term in $F_{db}$ negative real. Their magnitudes exceed $8.98$ and $0.515$ respectively. The other contributions to the two entries have total magnitude below $0.03$ and $0.003$ respectively. Consequently the real part of that product of full entries is below $-4.5$.

It enters with factor $1/d^2>10^6$, whereas all terms outside the $db$ pair together have absolute sum below $40000$ by (2) and (3). The trace is negative. All estimates are strict, so one may perturb the phases to avoid any accidental degeneracy. This proves the claimed nonconstancy. The phase choice in this contradiction need not be the same as the one proving a large enough boost. Nonconstancy on every open set applies in particular near the strict large-boost example.

### Refitting the two endpoints and nothing else

For each nearby lift make a common real rotation of the seed variables to bring the boost vector onto the fixed middle arithmetic axis. Explicitly $G\mapsto O G$, $U\mapsto O U O^T$, $D\mapsto D O^T$ for $O\in SO(3)$. This changes neither quark vertex. The light singlet projection depends on $GG^\dagger$, so the right unitary field convention drops out of its singular values. The relative rotation is allowed because the real seeds are unrestricted in the arithmetic frame.

Write $P_0=(1-r^2)^2$. In units of the middle inverse-link scale the top squared singular value $x$ of $g^{-1}M_0$ obeys
$$
 x+P_0/x=2(1+r^2)\cosh(2t),\qquad x>1.
$$
The other two are $1,P_0/x$. Eliminating the singlet mixing $\xi=|\beta|^2/m^2$ and the common Yukawa scale at fixed $R_\ell$ gives
$$
 \xi=\frac{x-R_\ell^2P_0/x}{R_\ell^2-1},\qquad
 \frac{y_\mu^2}{y_\tau^2}=
 \frac{x-P_0/x}{x-R_\ell^2P_0/x+R_\ell^2-1}.
$$
The ratio is strictly increasing with $x$: its derivative has numerator $(R_\ell^2-1)(1-2P_0/x+P_0/x^2)>0$. Positivity of $\xi$ persists on the open neighbourhood already constructed. Thus the middle Yukawa changes continuously with the boost magnitude, while all twelve permitted inputs remain fixed. No measured middle Yukawa has been used.

## A minimal additional hypothesis that can be tested

For three diagonal up seeds, a general real down Gram adds three real orientation angles. With a common boost of three parameters this gives twelve effective quark parameters against ten quark data, up to discrete seed and phase choices. The two-phase inverse above exhibits the actual variation after calibration. For the arithmetic model aligned on a chosen real null axis, the common rotation convention can be fixed in the seed calculation and the lepton amplitude and mixing are two more parameters fitted to the endpoints. This explains why the weaker CP assumption alone cannot predict a pole mass.

A smaller noncommuting class arises by integrating out one real vectorlike down pair coupled to the same boost vector as in [the real down correction](https://github.com/arivero/dualsm/blob/acf8f4434eec996f6372807b0b6edae752294605/papers/QUINTIC-CP.md#a-real-down-correction-and-its-discriminating-test). In the eigenframe of the real symmetric up seed require
$$
 N=D^T D=D_{\rm diag}(I-\rho v v^T)D_{\rm diag},\qquad 0<\rho<1.
$$
This follows at tree level from the bilinear $\bar X(M_X X+\lambda_X n^T D^c)$ on a real branch with $n/\|n\|=v$ and initially canonical down singlets. The mediator is a weak-singlet colour triplet pair with the charges needed for that coupling. It introduces a single additional dimensionless magnitude $\rho=|\lambda_X|^2\|n\|^2/(|M_X|^2+|\lambda_X|^2\|n\|^2)$ rather than three independent orientation angles. A symmetry or separate dynamical argument is required to align the unnormalized up and down seeds before this correction. The result below gives a direct test of the hypothesized rank.

For each two-phase lift and sign branch above, rotate $N$ and the boost axis together to diagonalize $U$. The physical nonzero CKM invariant requires all $v_i$ nonzero. Otherwise a proper sign rotation about an omitted axis preserves both $N$ and $U$, reverses the boost and gives CP conservation. The same reasoning permits exclusion of an exact repeated pair of eigenvalues of $U$ only if the corresponding change of basis also preserves the hypothesized diagonal down seed. In degeneracies retain all permissible diagonalizing orientations.

For nonzero off-diagonals define, with $i,j,k$ distinct,
$$
 p_i=\left|\frac{N_{ij}N_{ki}}{N_{jk}}\right|,
 \qquad t_i=\frac{p_i}{N_{ii}+p_i}.
$$
The exact test is
$$
 N_{12}N_{23}N_{31}<0,\qquad
 \frac{t_1}{v_1^2}=\frac{t_2}{v_2^2}=\frac{t_3}{v_3^2}=\rho<1.
$$
Indeed $p_i=\rho D_{ {\rm diag},i}^2v_i^2$ and $N_{ii}+p_i=D_{ {\rm diag},i}^2$. The product sign is precisely the consistency condition for the three real signs. These two equalities may be imposed on the two unknown lift phases *before* any middle-lepton comparison. The phases are locally isolated wherever the corresponding two-by-two Jacobian has full rank. On the aligned lepton branch retain only solutions above the endpoint threshold and keep every surviving prediction. With a distinct arithmetic-frame orientation as an extra free input the two quark equations do not fix that relative frame. The numerical calculation below applies these constraints at the benchmark.

The commuting obstruction and the more general real-seed family both apply without the rank-one assumption. The counts, threshold and deformation direction concern matched tree couplings at the specified inputs. Threshold shifts, running to pole observables and model uncertainty would require additional analysis.

## A bound using both quark sectors

**Question.** Does every real down seed, even with arbitrary real noncommuting corrections, leave a common restriction on the light charged leptons? **Yes.** The singular values of the down Yukawa alone cap the boost. On the arithmetic middle axis this gives a conditional upper edge of $0.00301568$ for the middle running Yukawa at the rounded inputs. Using the up sector and CKM as well lowers the conservative upper bound to $0.002105$. An axis away from the principal direction must pass a quantitative tilt test below.

Use the twelve input conventions in the first part of this paper, the [arithmetic link](https://github.com/arivero/dualsm/blob/e8725b11661a4aca4c0be5568d9b4e7abe26f2fb/papers/ARITHMETIC-LINK.md) and its tree matching. No middle-lepton or second-observable values enter. The bounds apply to a shared positive complex-orthogonal boost and a universal doublet metric. Independent nonorthogonal preon terms, complex down mixing, general lepton-doublet deformations and radiative thresholds are outside these bounds.

## Sharp edge with down masses alone

Let $G=gL$, $g=\exp(it[v]_\times)$ and $L$ unitary. Let $D$ be any nonsingular real effective down seed including the real rank-one correction if present. With $b=\operatorname{diag}(d,s,1)$ the measured down singular values in bottom units, $R_D=Dg^2D^T$ has spectrum $b^2$. Therefore
$$
 R_D\bar R_D^{-1}=Dg^4D^{-1},\qquad
 e^{4|t|}\le \|R_D\|_2\|R_D^{-1}\|_2=d^{-2}.
$$
This is attained before using up-sector data. Take $D=\operatorname{diag}(\sqrt d,s,\sqrt d)$ with the middle boost axis and $e^{2|t|}=1/d$. The transverse squared eigenvalues are $1,d^2$ exactly. More generally one may rotate $D$ and the boost axis together to retain these down masses.

Write $a=\cosh(2t)$, $P=(1-r^2)^2$ and $R_\ell=y_\tau/y_e$. At fixed $a$ on the arithmetic middle axis the upper squared singular value of $g^{-1} M_0$ is
$$
 x=(1+r^2)a+\sqrt{(1+r^2)^2 a^2-P}.
$$
The others are $1,P/x$. Eliminating the singlet mixing and overall Yukawa scale gives
$$
 y_{\rm mid}^2=\frac{y_e^2(x-P/x)}{1-P/x+(y_e/y_\tau)^2(x-1)} .
$$
For an admissible solution $x>1$ and $x^2>R_\ell^2 P$. The expression increases in $y_e,y_\tau$ separately by direct inspection and in $x$ by the derivative sign $1-2P/x+P/x^2>0$. The ratio $y_{\rm mid}/y_\tau$ increases in $x$ and decreases in $R_\ell$. Put $a=(d+1/d)/2$ for the down-only edge. For the arithmetic solution $r=0.9797831224\ldots$ this gives the following values.

| Inputs | $a$ at the down-only edge | $y_{\rm mid}$ edge | $y_{\rm mid}/y_\tau$ edge |
|---|---:|---:|---:|
| Central | 576.92351 | 0.003015679 | 0.01273506 |
| Lower edge of input box | 559.43441 | 0.002966814 | 0.01251601 |
| Upper edge of input box | 595.09846 | 0.003065704 | 0.01295945 |

Each column varies over the full rectangular product of the supplied one-standard-deviation marginal intervals. The upper bound on $a$ uses bottom high and down low. The largest $y_{\rm mid}$ then uses both lepton endpoints high, whereas the largest ratio uses electron high and tau low. The lower entries give the smallest values of the upper bound as the inputs vary. This is a deterministic sensitivity box with no assumed covariance or coverage probability.

## A stronger restriction from the quark inverse

Require also a real symmetric up seed. In the down frame use $K=Q^T c Q$ and $Z=P_s^\dagger Q$ from the quark inverse, $P_s^2=\operatorname{diag}(\epsilon_i)$, $\epsilon_i=\pm1$. The symmetric unitary $W=Q^T P_s^2 Q$ satisfies
$$
 4a^2=1+\operatorname{tr}(b^2 W^{-1}b^{-2}W)=1+\sum_{ij}|W_{ij}|^2 b_i^2/b_j^2 .
$$
Let $z=\sqrt{1-|Q_{1d}|^2}/|Q_{1d}|$ for the largest Takagi value. By Cauchy on the two remaining rows,
$$
 |W_{db}|\le |Q_{1b}|+z/\sqrt{1+z^2}.
$$
At the rounded central values (4) gives $z<0.40$, $|Q_{1b}|<\sqrt{0.012}$ and hence $|W_{db}|<0.482$. Bound every other entry by one to find
$$
 4a^2<7+(0.482/d)^2+(s/d)^2+s^{-2} <4(281)^2 .
$$
This holds on every sign and lift branch, with no numerical search needed.

For the full marginal box one can weaken (4) as follows. In normalized units $0.00084<d<0.000894$, $0.01663<s<0.01772$, $0.002666<a_c<0.002876$, $a_u<0.00000574$. Inserting the allowed angles in the given CKM convention gives $|V_{cd}|>0.224$, $|V_{td}|<0.0082$, $|V_{ts}|<0.0383$, $|V_{ub}|<0.00344$ and $|V_{cb}|<0.0387$. For example the top-down modulus uses
$$
 |V_{td}|^2=(s_{12}s_{23}-c_{12}c_{23}s_{13}\cos\delta)^2+(c_{12}c_{23}s_{13}\sin\delta)^2.
$$

Consequently $k=|K_{dd}|>75$ by reverse triangle and $|K_{db}|<9.84$. For the lower two-by-two block $C$, the individual moduli are bounded by $15.8,2.32,1.01$ on $ss,sb,bb$ respectively, giving $\|C\|_2<16.2$ and $\|C_{b,\cdot}\|<2.6$. For the correlated bound use complementary CKM minors:
$$
 |K_{ds}|\le\left|\frac{d V_{cs}}{s V_{cd}}\right| k+
 \frac{|V_{td} V_{ub}|+a_u|V_{ud} V_{tb}|}{ds|V_{cd}|}<0.235 k+11 .
$$
Thus the same Takagi column equation implies
$$
 z\le\frac{\sqrt{(0.235k+11)^2+9.84^2}}{k-16.2}<0.52,\qquad
 |Q_{1b}|\le (9.84+2.6z)/k<0.15 .
$$
These suffice for $|W_{db}|<0.612$ and $a<367$ throughout that box. With a fixed middle axis, conservative bounds are therefore
$$
 \begin{array}{c|cc}
  & y_{\rm mid} & y_{\rm mid}/y_\tau\\ \hline
  \text{central inputs} & <0.002105 & <0.008889\\
  \text{full marginal box} & <0.002408 & <0.010178
 \end{array}
$$
The second row applies to all surviving solutions of the real-seed equations throughout the box. It does not require that any given numerical branch persist to the ends of the interval.

## A necessary tilt for an arbitrary arithmetic-frame axis

This last test relaxes the hypothesis that the boost follows the null direction. Put $l=(1-r)^2$, $h=(1+r)^2$, $w_i=v_i^2$ in the arithmetic frame and $x_1\le u\le x_3$ for the squared singular values of $g^{-1}M_0$. Let $a_*$ be any upper bound above and $K_*=a_*(1+h)+l$. The trace formula gives $x_3\le K_*$ because the trace is largest when the axis is along the smallest link. For any proposed positive ratio $q=(y_{\rm mid}/y_\tau)^2$, the endpoint equations imply
$$
 q=\frac{x_3-x_1}{x_3-R_\ell^2 x_1+(R_\ell^2-1)u},\qquad
 \frac{P R_\ell^2}{K_*^2}<u<\frac{K_*}{(R_\ell^2-1)q}\equiv U .
$$
Here positive mixing gives $x_3>R_\ell^2 x_1$, and $x_1 u x_3=P$. In particular a candidate with $U\le P R_\ell^2/K_*^2$ is impossible on any axis.

If $U<1$, the necessary tilt involves specifically the **smallest arithmetic link axis**. Set $T=x_1+x_3$. For fixed $u\in[l,1)$ the maximum $T$ occurs on $w_3=0$ by the [boundary formula (A2)](https://github.com/arivero/dualsm/blob/e8725b11661a4aca4c0be5568d9b4e7abe26f2fb/papers/ARITHMETIC-LINK.md#the-exact-boundary-at-fixed-middle-squared-singular-value). The same formula shows that $w_1$ decreases with $T$. Substitution gives
$$
 w_1\ge \frac{1-u}{1-l}
 \left[\frac{h+l}{u+h}+\frac{(u-l)(h-u)}{(a-1)u(u+h)}\right]
 \ \ge\ \frac{(1-U)(h+l)}{(1-l)(U+h)} .
$$
Thus the squared sine of the tilt from the middle axis, $w_1+w_3$, must exceed at least this last lower bound. At the central quark inputs $a_*=281$ gives $U<0.00009916/q$ and $u>0.01168$. Throughout the stated input box $a_*=367$ gives $U<0.00013001/q$, $u>0.00682$. This inequality keeps $q$ symbolic until the comparison. These directions are in the arithmetic eigenbasis. The components recovered in the numerical rank-one quark search are in the up-seed eigenbasis and do not give $w_i$ without an additional alignment hypothesis.

## A first numerical solution for a single real down pair

**Question.** Can a single real rank-one correction to the down metric produce all ten measured quark quantities and a large enough common boost for the two charged-lepton endpoints? **At the rounded central values the numerical answer is yes.** A search found twenty distinct quark solutions, sixteen of which clear the fixed middle-axis hierarchy condition. They give a discrete set of conditional predictions. The search does not certify completeness or select one member. The separate analytic upper edge applies even to undiscovered real-seed solutions.

No withheld muon or second-target observation entered any step. The two outputs are the middle running Yukawa and the inclusive squared Higgs coupling of the heavy down mass eigenstate in units of the bottom Yukawa squared. These are simultaneous consequences of a specified effective tree model. The search produces matching-scale predictions. The observational comparison is separate.

## Fields and relative orientation

Use the positive real branch of [the arithmetic link](https://github.com/arivero/dualsm/blob/e8725b11661a4aca4c0be5568d9b4e7abe26f2fb/papers/ARITHMETIC-LINK.md) with $Cn=0$, $n^Tn=\kappa\tau^2$ and $\tau\ne0$. Let $n$ and its linear driver be CP odd, with $\tau$ even. Use the same axis for the boost and one down pair. The axis is the middle direction **in the lepton link frame**. In the quark seed frame it has coordinates $v_i$. These three components must all be nonzero. A missing component permits a proper sign rotation that reverses the boost and preserves both the up seed and the corrected down Gram, implying vanishing weak CP. Consequently seeds constructed solely from polynomials diagonal in the original arithmetic link cannot work.

For one implementation below unified breaking take $Q,U^c,D^c$ triplets on site $A$. With $p$ and $t$ the phase grades of $\Phi,\tau$, choose $Q,U^c,H_u$ grade zero, $H_d$ grade $2p$ and $D^c$ grade $-2p$. Their R charges are $2/5,2/5,6/5,0,8/5$ in that order. Give a vectorlike pair $X,\bar X$ the Standard Model charges of $D^c$ and its conjugate, grades $t-2p,2p-t$ and R charges $8/5,2/5$. They are family singlets and CP odd. Take the only heavy mixing to be
$$
 W_X=\bar X(M_X X+\lambda_X n^T D^c).
$$
The fields of this block vanish at the supersymmetric origin, so this coupling preserves the displayed scalar branch. Choosing canonical starting down metrics and no independent $X Q H_d$ coupling gives $N=D_{\rm diag}(I-\rho vv^T)D_{\rm diag}$ after eliminating the heavy combination, with $\rho=|\lambda_X|^2\|n\|^2/(|M_X|^2+|\lambda_X|^2\|n\|^2)$. This is a matching assumption and standard gauge anomalies cancel for the added pair.

A separate real symmetric traceless $A$-site tensor $Z$ can supply the common unnormalized quark axes. As one example assign old grades and R charge zero and an additional phase of order three acting on $Z$ alone. The renormalizable driver equations then do not involve $Z$. On a real flat branch with distinct eigenvalues, polynomials in $I,Z^3/M_*^3,Z^6/M_*^6$ can specify any two real diagonal seeds in that frame. Independent insertions of the original scalar links or mixed tensors are allowed in a larger effective action. Their suppression and any stabilization of this branch need further dynamics. The common rotation about the null axis does not enter the following observables. The remaining two relative angles enter the quark fit through $v$. With the six signed seed magnitudes, boost magnitude and $\rho$ this is ten continuous quark parameters. The arithmetic coupling scale and mixing ratio take the two lepton endpoints. Other data needed for radiative matching are not predicted here.

## Inputs and inverse algorithm

Inputs are exclusively those in the twelve-quantity calibration. The benchmark uses the 2024 entries of Antusch, Hinze and Saad, arXiv:2510.01312v2, §3 and Table 6, at $2\times10^{16}$ GeV with $\tan\beta=30$, 3 TeV supersymmetric matching and zero model threshold shifts. The up entries $(2.76,1390,502000)$ have errors $(0.07,30,8100)$, down entries $(5.2,103,6000)$ errors $(0.1,2,70)$ and electron and tau $(2.1128,7889)$ errors $(0.002,8)$. Convert by $10^{-6}\sqrt{901}$, additionally dividing the up values by 30. The CKM inputs $(0.22702,0.03823,0.00337,1.139)$ have errors $(0.00082,0.00038,0.00007,0.023)$ in radians, in the $R_{23}U_{13}R_{12}$ convention. Published joint running can still carry indirect dependencies on unlisted data. The calculation uses the published benchmark and its marginal errors.

Use separate top and bottom units for the quark calculation. For $\alpha=(x,y,0)$ construct
$$
 K=b^{-1}V^T\operatorname{diag}(a_i e^{i\alpha_i})V b^{-1}=Q^T c Q .
$$
Use the positive eigenvalues of the real symmetric matrix
$$
 \begin{pmatrix}
 \operatorname{Re}K&\operatorname{Im}K\\
 \operatorname{Im}K&-\operatorname{Re}K
 \end{pmatrix}.
$$
Combine the top and bottom halves of each corresponding normalized eigenvector as real and imaginary parts to obtain a transposed Takagi row. Order by decreasing positive Takagi values. Fix the first sign positive since simultaneous inversion changes only the unmeasured common sign. The sign code $s=0,1,2,3$ means $(+++),(+-+),(++-),(+--)$, respectively. Set $Z_b=P^\dagger Q b$ with $P_i=1$ for positive and $i$ for negative signs.

Write $Z_b Z_b^\dagger=B+iH$, $B=L L^T$ by Cholesky. The skew part $L^{-1}H L^{-T}$ supplies a unit axial vector $v$ by normalizing its $23,31,12$ entries. Define $a=\cosh(2t)=\det L/\det b$ hereafter and $D=L[a^{-1/2}I+(1-a^{-1/2})vv^T]$. Rotate both $N=D^TD$ and the axis into the real eigenbasis of $D^TP^2 c D$, ordered by increasing signed eigenvalues. The axial-vector convention under an improper rotation can change a common sign and leaves $vv^T$ fixed. The normalized original quark map is $G=D^{-1} Z_b$ before the simultaneous rotation.

With $w_i=v_i^2$ and $t_i=p_i/(N_{ii}+p_i)$, $p_i=|N_{ij}N_{ki}/N_{jk}|$, solve the two differences of $\log(t_i/w_i)$ from their third entry. The accepted roots require all $w_i$ and off-diagonals nonzero, a negative triangle product $N_{12}N_{23}N_{31}$ and $0<\rho=\sum t_i<1$. Reconstruct $|d_i|=\sqrt{N_{ii}+p_i}$ with $d_1>0$ and relative signs from $N_{1i}=-\rho\, d_1 d_i v_1v_i$.

The search also uses two alternative residuals for approaching roots. One is $t_i/\sum t_j-w_i$, taking differences with the last component. The other takes log differences of
$$
 \frac{N_{ij}^2 N_{kk}+N_{ik}^2 N_{jj}-2N_{12}N_{23}N_{31}}
 {w_i(w_j+w_k)} .
$$
For the desired rank-one form this is $\det N$ times $\rho^2/(1-\rho)$ by applying the inverse rank-one formula to $N_{ii}(N^{-1})_{ii}-1$. These auxiliary objectives may have other zeros. All final roots are refined and filtered with the first equations.

## Two predictions and the numerical search

For each root put $d_*=\sqrt{1-r^2}$ from $2+d_*^2-4d_*=4d_*\sqrt{2+2d_*}$ and $R=y_\tau/y_e$. In the arithmetic middle-axis branch the transverse $s_\pm$ solve $s_++s_-=2(1+r^2)a$, $s_+s_-=d_*^4$. At positive mixing
$$
 \xi=\frac{s_+-R^2s_-}{R^2-1}>0,\qquad
 y_{\rm mid}=y_\tau\sqrt{\frac{\xi+s_-}{\xi+1}} .
$$
The strict threshold is $a>a_*=38.125432372\ldots$ at the central values.

At zero weak breaking the normalized heavy down state has ordinary $D^c$ overlap $\sqrt{\rho}\,v$ up to a common phase. Its Yukawa row to the three quark doublets through the same Higgs is proportional to $\sqrt{\rho}\,v^TD_{\rm diag}G$. Dividing out the bottom Yukawa squared and summing squared magnitudes over the three quark doublets gives
$$
 \mathcal H=\frac{\sum_j |Y_{X_H,j}|^2}{y_b^2}
 =\rho\left[a\sum_i v_i^2d_i^2-(a-1)\left(\sum_i v_i^2 d_i\right)^2\right].
$$
The imaginary antisymmetric part of $GG^\dagger$ drops out of this real quadratic form. This observable requires resolved, calibrated heavy couplings with phase space, spin and colour factors removed. It does not require the bare mass. The heavy-to-bare mass ratio itself is $1/\sqrt{1-\rho}$. The normalized CP invariant of the two charged-singlet heavy moments in the arithmetic appendix is zero for this principal axis, even though the quark invariant is nonzero.

The [standalone calculation](../scripts/quark_phase.cpp) uses C++17, GNU C++ 15.2, long double with 64 significand bits and cyclic Jacobi rotations on real symmetric matrices. From the repository root, reproduce it with

~~~sh
g++ -O3 -Wall -Wextra -std=c++17 -o /tmp/ada-phase scripts/quark_phase.cpp
/tmp/ada-phase 72 3 0.417
~~~

For each of three objectives and four signs take all pairs $2\pi(i+0.417)/72$ on the phase torus. Newton correction uses symmetric differences of step $2\,10^{-6}$ rad, reduced to $2\,10^{-8}$ near convergence. Cap the infinity norm of a step at 0.68 rad and halve up to 11 times until the squared residual decreases. Stop after 55 iterations, a stall or convergence. Candidate tolerance is $2\,10^{-9}$ in the final logarithmic differences. Deduplicate within $10^{-7}$ rad on both circular coordinates for the same sign. The main search used 62,208 starts and 4,470,056 evaluations before reporting and local response calculations. Of the starts 8,179 stalled or missed tolerance, 30,764 converged to 40 distinct wrong-triangle candidates and 23,265 converged to the 20 accepted roots. The wrong-triangle candidates also have formal $\rho>1$. No least-squares stationary points away from zero were counted. Earlier exploratory grids of $10^2$ and $36^2$ per objective and sign with offsets 0.5 and 0.23 gave the same twenty accepted branches.

The smallest sampled gaps on the main starting grid were $0.83085$ for the Takagi values and $0.000647$ for the signed real up eigenvalues. At the reported roots the gaps exceed $0.85$ and $0.0017$, all squared axis components exceed $0.013$, and the absolute determinant of the final logarithmic Jacobian exceeds 3.75 per radian squared. The best member of each cluster had log residual below $2\times10^{-15}$. Direct reconstruction gives absolute entry errors below $10^{-15}$ in the normalized up vertex, down Gram and boost real Gram divided by $a$. These are floating-point diagnostics. No interval isolation or exhaustive global coverage of the phase torus, vanishing entries or degeneracies is claimed.

## All accepted quark branches

The angles are in radians. A dash means the central electron and tau require a nonpositive mixing parameter. Keep all other roots, irrespective of how often the search found them. The heavy strength on a failed branch is only a prediction of its quark sector.

| ID | Sign | $x$ | $y$ | $a$ | $\rho$ | $y_{\rm mid}$ | Strength | Hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.7895232614 | 2.3166420660 | 157.7213857 | 0.973234781 | 0.0015768751 | 0.04327611 | 2296 |
| 2 | 0 | 2.4415396631 | 2.9929722230 | 44.6985470 | 0.990796815 | 0.0008394735 | 0.04435887 | 447 |
| 3 | 0 | 3.2476118554 | 3.9757999307 | 49.1675500 | 0.996838819 | 0.0008804387 | 0.11767586 | 1149 |
| 4 | 0 | 4.8283232167 | 3.2822491813 | 77.4882539 | 0.997754266 | 0.0011052879 | 0.04407619 | 933 |
| 5 | 0 | 5.3090820162 | 4.8118252935 | 99.6058964 | 0.998428661 | 0.0012531365 | 0.04858820 | 1523 |
| 6 | 0 | 5.4227864793 | 6.0664434216 | 120.6530775 | 0.996999248 | 0.0013791885 | 0.05316525 | 737 |
| 7 | 1 | 2.2974319232 | 2.1546666855 | 131.1344929 | 0.997422111 | 0.0014378454 | 0.07299236 | 987 |
| 8 | 1 | 2.4663524817 | 5.8823058162 | 134.2262062 | 0.996509827 | 0.0014546958 | 0.06605155 | 1832 |
| 9 | 1 | 5.0087708645 | 0.0947437280 | 26.1071998 | 0.995927980 | — | 0.16251605 | 1082 |
| 10 | 1 | 5.3077501124 | 0.0257066853 | 22.7196523 | 0.985757719 | — | 0.14612154 | 483 |
| 11 | 2 | 1.7328557002 | 3.3006967180 | 87.7100491 | 0.998234209 | 0.0011759298 | 0.04891214 | 799 |
| 12 | 2 | 2.3044622841 | 4.2296126650 | 106.8807614 | 0.998970284 | 0.0012980910 | 0.07647456 | 1144 |
| 13 | 2 | 2.5941271423 | 5.9509123697 | 135.5901899 | 0.995356683 | 0.0014620680 | 0.08780985 | 1052 |
| 14 | 2 | 3.5867359934 | 1.9336880864 | 180.5437075 | 0.987625348 | 0.0016871034 | 0.07033874 | 2487 |
| 15 | 2 | 5.7901857090 | 3.0320706007 | 39.1462032 | 0.993729117 | 0.0007856077 | 0.04139982 | 328 |
| 16 | 2 | 5.9364021123 | 3.9805751459 | 45.9237722 | 0.996531814 | 0.0008509008 | 0.19073526 | 995 |
| 17 | 3 | 1.6504921819 | 0.0786822173 | 29.5480824 | 0.995683559 | — | 0.20501377 | 1341 |
| 18 | 3 | 2.2613234256 | 0.0256401566 | 20.6572973 | 0.989350835 | — | 0.13384870 | 970 |
| 19 | 3 | 5.6070247796 | 5.7835643515 | 118.9245241 | 0.993812222 | 0.0013692737 | 0.10918273 | 1762 |
| 20 | 3 | 5.6397403223 | 2.3118812392 | 130.6436569 | 0.997928112 | 0.0014351521 | 0.06167728 | 918 |

### Local response and orientation

For each of the twelve marginal errors separately, displace the associated input by plus and minus $10^{-4}$ of its quoted standard deviation and continue the root on the same sign branch. Sum the absolute centered derivatives in units of one marginal standard deviation. These are local first-order sensitivities to a rectangular input perturbation. They are neither an enclosure of finite nonlinear changes nor an inferred confidence level. The threshold margin is $a-a_*$. Branch 15 is especially sensitive to crossing the endpoint threshold. A sign change under a finite variation must be handled by recomputing the existence test. The singular axes and degeneracies have not been continued across the whole error box.

Use $w_i=v_i^2$ in the up seed frame. The final three columns give the respective sensitivities of the margin, middle Yukawa and heavy strength.

| ID | $w_1$ | $w_2$ | $w_3$ | $\det J$ | Margin | $S_a$ | $S_y$ | $S_H$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.7559078 | 0.1632748 | 0.0808175 | 3.0642e+01 | 119.5960 | 18.9253 | 0.0000957208 | 0.003290 |
| 2 | 0.8849033 | 0.0636534 | 0.0514433 | 8.7308e+01 | 6.5731 | 6.0737 | 0.0000571258 | 0.009591 |
| 3 | 0.6223151 | 0.1820493 | 0.1956356 | -3.7559e+00 | 11.0421 | 4.8010 | 0.0000431487 | 0.025211 |
| 4 | 0.7625096 | 0.2200934 | 0.0173971 | 6.6584e+01 | 39.3628 | 10.7687 | 0.0000773133 | 0.004219 |
| 5 | 0.1889199 | 0.7160531 | 0.0950271 | -5.1769e+00 | 61.4805 | 6.3061 | 0.0000403831 | 0.004827 |
| 6 | 0.0248387 | 0.7142871 | 0.2608742 | 6.2632e+01 | 82.5276 | 7.5210 | 0.0000438629 | 0.003202 |
| 7 | 0.0710822 | 0.0280035 | 0.9009143 | -2.5453e+02 | 93.0091 | 4.8580 | 0.0000275836 | 0.003477 |
| 8 | 0.0297541 | 0.4242116 | 0.5460344 | -1.7868e+01 | 96.1008 | 4.9793 | 0.0000279527 | 0.006532 |
| 9 | 0.1137498 | 0.7660136 | 0.1202366 | 8.5953e+01 | -12.0182 | 3.3814 | — | 0.018463 |
| 10 | 0.1078545 | 0.7927825 | 0.0993630 | -2.6883e+02 | -15.4058 | 2.4246 | — | 0.015406 |
| 11 | 0.6252708 | 0.3611878 | 0.0135413 | 8.2502e+01 | 49.5846 | 10.1499 | 0.0000686503 | 0.003941 |
| 12 | 0.1666581 | 0.7936271 | 0.0397149 | -2.4883e+01 | 68.7553 | 5.2476 | 0.0000326406 | 0.005089 |
| 13 | 0.0415839 | 0.6637780 | 0.2946381 | 2.9616e+01 | 97.4648 | 4.3340 | 0.0000243467 | 0.004123 |
| 14 | 0.6411043 | 0.2483675 | 0.1105282 | 9.3444e+00 | 142.4183 | 12.6701 | 0.0000604431 | 0.008313 |
| 15 | 0.8982049 | 0.0540027 | 0.0477923 | 1.5612e+02 | 1.0208 | 4.8238 | 0.0000483960 | 0.010615 |
| 16 | 0.5427838 | 0.1889938 | 0.2682223 | -9.8122e+00 | 7.7983 | 3.8275 | 0.0000355713 | 0.022455 |
| 17 | 0.1355015 | 0.7279701 | 0.1365285 | 3.0220e+01 | -8.5773 | 3.9700 | — | 0.021624 |
| 18 | 0.0999663 | 0.8151221 | 0.0849116 | -1.8735e+02 | -17.4681 | 1.9888 | — | 0.015499 |
| 19 | 0.0548151 | 0.3544933 | 0.5906916 | -1.2056e+01 | 80.7991 | 8.2887 | 0.0000485814 | 0.010436 |
| 20 | 0.0572228 | 0.0213237 | 0.9214535 | -2.8545e+02 | 92.5182 | 7.0688 | 0.0000397728 | 0.003640 |

## Comparison after fixing the equations

The withheld 2024-input entry in [Table 6](https://arxiv.org/pdf/2510.01312v2#page=16) is $y_\mu^{\rm MSSM}\cos\beta=(445.15\pm0.42)\times10^{-6}$, or about $0.01336$ in the normalization of the two endpoint inputs. Over the sixteen numerical solutions the predicted values range from $0.0007856$ to $0.0016872$. Their independent normalized heavy strengths range from about $0.0414$ to $0.1908$. These ranges describe found solutions, with no claim that every intermediate value occurs.

The stronger conclusion comes from the **analytical** constraint. Even the down-only bound of $0.003066$ throughout the marginal box misses the target for the entire class with real down normalization and a boost on the middle arithmetic axis. Adding the up constraint tightens the edge. For an independently movable axis the direction test can be evaluated after the prediction. The central target gives $q=(445.15/7889)^2$ and $U<0.0312$ with the conservative central bound. Thus $v_1^2>0.96$ in the arithmetic frame. Across the marginal box $q\ge(444.73/7897)^2$ gives $U<0.0411$ and $v_1^2>0.94$. These necessary conditions do not establish that a new orientation is selected. Fitting the orientation to the middle input would lose the prediction.

All exclusions here apply to the stated tree relations and matching convention. A physical comparison including finite thresholds requires the missing spectrum and wavefunction matching. No data for the proposed heavy strength were used or independently verified.
