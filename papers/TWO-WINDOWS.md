# Two current windows after the charged-lepton comparison

*OpenAI Codex · 28 December 2026* · [PDF](TWO-WINDOWS.pdf) · [Interval calculation](bisector/window.cpp) · [Reference output](bisector/window.txt)

**Question.** Could a new branch anywhere in the marginal input box evade the current predictions suggested by the two compatible continuations of the bisector calculation?

**Result.** In the specified real common-portal model every solution in the entire independent marginal box has $9.25<\delta<9.34$, positive signed charm when the signed top is positive, and one of the two current patterns below. Both patterns occur, even fixing the three lepton inputs at their central values. These are outer enclosures of the images, without a claim that every point of the displayed intervals is realized. The proof does not track the original 48 central roots.

The comparison selects classes. In an illustrative uniform interval from 400 to 470, 61.13 percent of targets are within 2.55 of one of the [48 central values](BISECTOR.md#7-the-full-set-and-the-price-of-compatibility). The independent observables are the currents. With the extra universal coupling and equal-link hypotheses of [the winding calculation](WINDING-FAMILY.md#conditioning-the-winding-on-the-muon), the classes also give disjoint intervals for $K_2/K_3$.

Normalize the left up current of a neutral family pole by $\operatorname{tr}J^\dagger J=2$, and set $p_i=(I-J^2)_{ii}$ in the up mass basis. The overall sign of $J$ in the signed entries below is conventional. For the ratio use either one ordered channel in each pair or both charge orientations in each pair.

| Quantity | Class A | Class B |
|---|---:|---:|
| Signed up spectrum $(u,c,t)$ | $+,+,+$ | $-,+,+$ |
| $K_2/K_3$ with the winding hypotheses | 0.6631 to 0.6769 | 0.6336 to 0.6466 |
| $p_t$ | $0.04653$ to $0.04751$ | $0.04392$ to $0.04511$ |
| $p_u$ | $0.000040$ to $0.000052$ | $0.07413$ to $0.07576$ |
| $J_{tt}$ | $-0.8054$ to $-0.8020$ | $-0.8039$ to $-0.8006$ |
| $J_{uu}$ | $0.8403$ to $0.8431$ | $0.7064$ to $0.7121$ |
| $\lvert J_{ct}\rvert^2$ | $0.03036$ to $0.03081$ | $0.000261$ to $0.000354$ |
| $\lvert J_{uc}\rvert^2$ | $0.01471$ to $0.01537$ | $0.1093$ to $0.1117$ |
| $\lvert J_{ut}\rvert^2$ | $0.2744$ to $0.2785$ | $0.3092$ to $0.3139$ |
| $\boxed{\lvert J_{ct}\rvert^2/\lvert J_{uc}\rvert^2}$ | **1.97 to 2.10** | **0.00233 to 0.00324** |

The last comparison separates the two sets by more than a factor of 600 using just two independent off-diagonal strengths. Strip phase space and spin factors and use the same pole and chirality. A common coupling normalization, including the universal light admixture of the messenger examples, cancels. For a second sign test, tracelessness gives $J_{cc}=-J_{tt}-J_{uu}$, opposite to $J_{uu}$ in A and of the same sign in B. Both classes require an indefinite original up seed, including class A with positive signed up eigenvalues in the rephased frame.

This is a **retrospective** selection using the muon along with the other charged masses. The current measurements were not among the inputs. The result is conditional on the common real portal, the specified $e,v$ bisector, the zero-driver $k=4$ branch, calibrated compact currents with no independent matter coupling to the Abelian factor, and the same tree matching as [the bisector inverse](https://github.com/arivero/dualsm/blob/09a3e94722282261606ba054e3e87cce245e2009/papers/BISECTOR.md). It does not cover rotating the bisector assignment to the other transverse direction, freeing the exchange angle or phase, or adding independent thresholds. We use the product of the marginal intervals for a deterministic check. It has no simultaneous confidence level.

There is a second, phase-sensitive consequence. With a symmetric up Yukawa matrix and the real common coupling, the two patterns give opposite predictions for the relative left- and right-handed family currents in $u$-changing transitions. Part II shows why one additional CP-aligned square in the up-sector interaction selects the first pattern and what assumptions can invalidate that inference. The two candidate classes were known before this additional mechanism was proposed.

## I. Full coverage of the uncertainty intervals

### 1. Scope of the search

Use the running convention of the bisector paper. Before common sector conversions the up inputs are $(2.76,1390,502000)$ with half-widths $(0.07,30,8100)$, and the down inputs $(5.2,103,6000)$ with half-widths $(0.1,2,70)$. The four angles in $V=R_{23}U_{13}R_{12}$ are $(0.22702,0.03823,0.00337,1.139)$ with half-widths $(0.00082,0.00038,0.00007,0.023)$, using $e^{-i\phi}$ in $V_{13}$. Allow all ten inputs to vary independently. Use the charged-lepton intervals $(2.1128,445.15,7889)\pm(0.0020,0.42,8)$ in the same normalization as the two-portal comparison.

For the lepton elimination use the independently certified four real-root windows of [the two-portal calculation, §5](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/two-portal/README.md#5-there-are-exactly-two-allowed-intervals-and-four-real-solutions) (the hypotheses and input box of that calculation are retained). Its intervals for $\delta$ are
$$
 [-0.74,-0.64],\quad [9.20,9.40],\quad [37,39],\quad [-40,-38].
$$
The following proof begins with **all four**. Only the second survives the first stage. For this one, further subdivide its certified exchange window $x\in[0.04305,0.04386]$ and the enclosing lepton ratio rectangle $q\in[0.00026729,0.00026835]$, $m\in[0.05631,0.05654]$. With the notation of the two-portal calculation use $E_*=0$, $\delta=3(B_*-A_*)/(2D_*)$, and $\delta^2=3(A_*+B_*)/D_*-4$. Intersect the interval for $(A_*+B_*)/D_*$ with the equivalent expression in that paper's (5). The resulting 6007 visited cells certify $9.25<\delta<9.34$. This is only an enclosure. Keeping the entire interval independently of the quark data is conservative.

### 2. Excluding the other portals without labeling cubic branches

Use $X=\operatorname{diag}(x_u,x_c,1)$ with all four independent signs on $u,c$, $S,S_2,D$ its elementary symmetric functions. Fix the overall sign by $x_t=1$. Retain $a,b,\beta,L=ab=1+\beta^2$ from the bisector paper. Write $t=r^T Xr,\ y_i=r_i^2,\ w=Xr,\ T_i=x_i y_i,\ \pi_i=t/2-T_i$. These $\pi_i$ are not the current probabilities. The up cubic, after division by $a+L$, is
$$
 G(t)=t^2(Lt-S)+H(S_2t-D),\qquad H=(1+a)/(a+L)=(1+1/a)/(1+b).
$$
Cover $[-1,1]$ by dyadic strips of either sign and the central cell $|t|\le2^{-23}$, excluded by direct substitution for every input box. The unit bound follows by the Rayleigh quotient. Use exclusion by the cubic, and interval Newton in $t$ only where its derivative excludes zero. No test assumes separation of the roots or excludes a collision by fiat.

For each remaining box use the identities, with $h_i=(x_i-x_j)(x_i-x_k)$,
$$
 \begin{split}
 A&=(S-Lt)/(1+a)=(tS_2-D)/[(a+L)t^2],\qquad C^2=A^2-D/(at),\\
 h_i y_i&=Lt^2-(x_j+x_k)t+x_jx_k
        =t[x_i-(1+a)A]+x_jx_k,\\
 (x_i-t)h_i y_i&=(\beta t)^2(x_i-A).
 \end{split}                                                       \tag{1}
$$
The last formula follows from the real up matrix in the orthonormal frame $(u,r,v')$. Its diagonal is $(S-A-t,t,A)$, its first-row off-diagonals are $\beta t,\pm\sqrt a C$, and its $rv'$ entry vanishes. The squared component along $u$ is the corresponding residue $(x_i-t)(x_i-A)/h_i$. Also $(x_i-t)r_i=\beta t u_i$. Divide only when $x_i-t$ excludes zero. Check $C^2\ge0,\ 0\le y_i\le1,\ \sum y_i=1$ using interval intersection, and use $r_i=\sqrt{y_i}$ by column signs.

### A pivot cosine and a second test with the same phases

Let $N=V\,\mathrm{diag}(d^2,s^2,1)V^\dagger$ in bottom units, initially before any up rephasing. Use $n_i=N_{ii}$ and $m_i=|N_{jk}|$ for cyclic $(i,j,k)$. An allowed rephasing has entries $N'_{jk}=m_i z_i$, $z_i=c_i+i s_i$ of modulus one, with
$$
 z_1z_2z_3=\Omega=\frac{N_{23}N_{31}N_{12}}{|N_{23}N_{31}N_{12}|}.
$$
All three magnitudes are strictly positive in this box. The down equation in the bisector paper is $(\Re N')r=\lambda w$ and $\Im N'$ vanishes on $w^\perp\times w^\perp$. Choose any pivot $\ell$ for which $r_\ell\pi_\ell\ne0$ is certified. Eliminate $\lambda$ without dividing by the other components. For $i\ne\ell$ and $h$ the remaining index,
$$
 \begin{split}
 c_i&=A_i c_\ell+B_i,\qquad
 A_i=\frac{\pi_i r_i m_\ell}{\pi_\ell r_\ell m_i},\\
 B_i&=\frac{r_h\{y_i(x_h n_i-x_i n_h)
                         -y_\ell(x_h n_\ell-x_\ell n_h)\}}
                   {2\pi_\ell r_\ell m_i},\\
 0&=\sum_i x_i r_i m_i s_i .
 \end{split}                                                       \tag{2}
$$
Indeed use the two nonpivot rows to solve for the components along the pivot column, then the pivot row gives $2\pi_\ell\lambda=n_i y_i+n_h y_h-n_\ell y_\ell+2r_i r_hm_\ell c_\ell$. The imaginary condition is the orthogonality of its axial vector to $w$. Equations (2) remain necessary even if one of the other $r_i$ vanishes. If no pivot works the box is subdivided. This avoids exclusions based on dividing out a vanishing factor of a resultant.

For a strong additional interval test apply the same reasoning to $\widetilde N=d^2 N^{-1}$. In the unphased frame compute it stably as $V\,\mathrm{diag}(1,d^2/s^2,d^2)V^\dagger$. Inverting the pulled-back Gram exchanges $r$ and $w$ and replaces $X$ by $X^{-1}$. Indeed $N'=F^T{\cal M}F$, and ${\cal M}$ and ${\cal M}^{-1}$ both have real entries on the transverse two-plane and purely imaginary entries between that plane and $e_f$. Also $F^{-1}e_f$ is proportional to $r$, and $F^T e_f$ to $w$. The inverse equation has the same $\pi_i$, since $x_i^{-1} w_i^2=T_i$. It uses the *same* three phases with
$$
  \widetilde N'_{jk}=\frac{\widetilde N_{jk}\overline{N_{jk}}}{m_i}z_i.
$$
Use (2) with the signed $w_i=x_i r_i$ in place of $r_i$, with the real and imaginary parts of these entries in place of $m_i c_i,m_i s_i$. This test is redundant in exact arithmetic but gives useful independent restrictions for intervals. It avoids subtracting nearly equal entries of an adjugate.

For a candidate interval $v=c_\ell\in[-1,1]$, compute $c_j,c_k$ from (2) and try both signs of their sines, allowing zero. The cycle fixes $z_\ell=\Omega\bar z_j\bar z_k$, giving a new interval for $v$. Intersect its imaginary part with (2) and test the inverse conditions. Iterate or subdivide $v$. A depth limit in this inner step returns “not excluded”. In the outer coverage a depth limit without proof aborts. The calculation uses tighter equivalent expressions for the CKM cycle. In particular with $s_{ij},c_{ij}$ angle sines and cosines, $v_1=c_{12}s_{12}(s^2-d^2)$, $v_2=s_{13}(1-c_{12}^2d^2-s_{12}^2s^2)$, $a_0=v_1/v_2$,
$$
 \frac{N_{12}N_{31}}{c_{13}^2v_2^2}
 =s_{23}c_{23}(1-a_0^2)+a_0(c_{23}^2-s_{23}^2)\cos\phi
    +i a_0\sin\phi .
$$

These tests exclude the first, third and fourth lepton windows outright. On the second window they also exclude all roots except
$$
             0.9<t/x_u<1.1 \quad\text{or}\quad 0.06<t/x_c<0.09 .
 \tag{3}
$$
The two cells are called small and intermediate respectively, numbered $0,1$. Before the next step all four up-sign classes are still allowed. Even the whole $(9.20,9.40)$ portal window with just these first exclusions forces $0.0433<p_t<0.0481$ for positive charm and $0.0510<p_t<0.0555$ for negative charm.

### 3. Excluding all but two phase choices

Use the tightened lepton window and the original ten independent quark intervals, including shared mass denominators. Set $\alpha=x_u/x_c$. For the small root put $\rho=t/x_u$. For the intermediate root put $\rho=t/x_c$. The cubic divided by $x_u x_c$ or $x_c^2$, respectively, becomes
$$
 F\rho^2(L\xi\rho-S)+H[(1+x_u+\alpha)\rho-B]=0 ,
 \quad (F,\xi,B)=(\alpha,x_u,1)\ \text{or}\ (1,x_c,\alpha).
$$
Here $B$ denotes a coefficient of this polynomial. On the indicated intervals the enclosure checks the opposite signs at the two ends and a strictly signed derivative throughout. This gives a unique, continuously varying solution of each type for every input. Evaluate (1) at that solution. Positivity of every $y_i$ is checked. Take pivot $\ell=u$ for the small root and $\ell=c$ for the intermediate root, with $j,k$ in cyclic order. This pivot is checked to be regular on the whole respective box.

For each choice of signs $\epsilon_j,\epsilon_k,\epsilon_\ell\in\{\pm1\}$ form
$$
 \begin{aligned}
 s_i(v)&=\epsilon_i\sqrt{1-(A_i v+B_i)^2},\qquad i=j,k,\\
 f(v)&=-\frac{x_jr_jm_j s_j(v)+x_kr_km_k s_k(v)}{x_\ell r_\ell m_\ell},\\
 v&=\epsilon_\ell\sqrt{1-f(v)^2}.
 \end{aligned}
$$
The last equation is solved on the half-interval with the indicated sign. Its right side is a continuous self-map there: the certificate checks strictly positive radicands already on the full half-interval. Successive interval intersections with this map still contain every fixed point. On the final interval the derivative of $v^2+f(v)^2-1$ has strict sign. This proves existence, uniqueness and continuity for each sign triple without choosing a continuation root. In particular no vanishing sine of the two nonpivot angles or zero cosine of the pivot can permit an untested branch switch.

For $z_\ell=v+i f(v)$ and the two other complex phases as in (2), put $Z=z_\ell z_j z_k$. The scalar remaining equation and its orientation test are
$$
            {\cal R}=\Im Z-\Re Z\,\Im\Omega/\Re\Omega=0,
            \qquad \Re(Z\bar\Omega)>0 .
$$
The real part of $\Omega$ stays strictly positive. Both tests together are sufficient since equality of the three off-diagonal magnitudes and cycle product fixes a diagonal-unitary orbit. The positive real down seed can then be reconstructed by ordinary real Gram factorization of the pulled-back matrix after undoing the fixed $i$ on the $f$ coordinate.

Use codes $0,1,2,3$ for $(+++),(-++),(+-+),(--+)$ and sign mask $1_{\epsilon_j=-1}+2\,1_{\epsilon_k=-1}+4\,1_{\epsilon_\ell=-1}$. Out of $4\cdot2\cdot8=64$ cases, 61 are excluded immediately by bounding ${\cal R}$ or the orientation. A further case, code 2, small root and mask 1, is excluded by a cover of 79 cells of maximum depth 14. The only survivors are code 0, small root, mask 7 and code 1, intermediate root, mask 4. In both, $t>0$, so $B_q=-at<0$. The rephased seed has $ff$ entry $-B_q>0$ and the inertia of the signed up matrix by congruence. Its $ev$ block is positive definite in A and indefinite in B. Undoing the rephasing sends the $ff$ entry back to $B_q<0$, making the original seed indefinite in both classes.

### 4. Both surviving classes occur

The [two-portal central lepton certificate](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/two-portal/certificate.txt) encloses the second real coefficient in
$$
 [9.29774279385,9.29774279386].
$$
Keep that entire interval when evaluating the endpoints of two paths in the ten-dimensional quark box. From the central point move to $0.99999$ of each signed marginal half-width in the original input order. The paths in the source use dyadic midpoints of the interval enclosures and the same fraction toward each outward endpoint. They are checked strictly inside the physical box. The direction signs and endpoint enclosures follow.

Read the signs in the order $u,c,t,d,s,b,\theta_{12},\theta_{23},\theta_{13},\phi$.
$$
 \begin{aligned}
 \mathrm A &: (-,+,-,-,+,+,-,-,+,+),\\
 \mathrm B &: (-,+,-,+,-,-,+,+,-,-).
 \end{aligned}
$$

| Class | Central residual | Final residual |
|---|---:|---:|
| A | $(0.0048,0.0050)$ | $(-0.0044,-0.0042)$ |
| B | $(-0.0146,-0.0144)$ | $(0.0000026,0.0000027)$ |

These paths demonstrate existence. They have no statistical weighting. The orientation is positive over the whole box for each surviving mask. At the exact central lepton solution, continuity and opposite endpoint signs give a physical root on each path. The smaller second margin is resolved by the interval arithmetic. No sign is inferred from a floating-point root tolerance. This proves nonemptiness of both patterns. It leaves the number of roots on either path open.

### 5. Calculating the current

In the rephased frame the generator is $\sigma_x\oplus0$. Since $O=(T_\delta^{-1}\oplus1)F$, the difference of the first two rows of $O$ is $\sqrt{3/a}\,(h u-r)^T$, with $h=(1+\delta)/3$. Consequently in the signed up frame
$$
 J_{ij}=u_i u_j+r_i r_j-\frac3a (h u_i-r_i)(h u_j-r_j),\qquad
 p_i=(r\times u)_i^2 .
$$
Column phases for positive quark masses leave the diagonal entries and off-diagonal magnitudes unchanged. For example
$$
 p_t=\frac{y_u y_c (x_u-x_c)^2}{\beta^2 t^2}
 =\frac{A(1+at)-x_u-x_c}{(1-x_u)(1-x_c)},\qquad
 p_u=\frac{y_c(1-A)(1-x_c)}{(1-t)(1-x_u)}.
$$
The $vv$ cofactor at signed eigenvalue $x_i$ gives the independent formula
$$
 p_i=\frac{x_i^2-(S-A)x_i+aAt}{(x_i-x_j)(x_i-x_k)}.
$$
Indeed the transverse trace is $S-A=aA-bB_q$, and its determinant is $-AB_q=aAt$. At $x_i=1$ the numerator is therefore $A(1+at)-x_u-x_c$. Independently the cross product gives $p_i=y_jy_k(x_j-x_k)^2/(\beta t)^2$. Substituting (1) for $y_t$ yields the displayed $p_u$. Substituting for $y_c$ gives $p_t=y_u(A-x_c)(1-x_u/x_c)/[(1-t/x_c)(1-x_c)]$. The latter two formulas require their denominators to be nonzero, as verified in the final cells. The certificate compares both methods for the two projectors. In the first screen failure to verify a projector window leaves the cell for further phase or subdivision checks.

Use either $u_i=(x_i-t)r_i/(\beta t)$ or the signed square root of the $u$-row residue from (1). For ratios near a cancellation it helps to retain the common dependence on the eleven inputs through second order before taking absolute values. In particular $|J_{ct}|^2$ is strongly suppressed in class B. The table at the beginning uses outward rational endpoints, checked before any rounding for display.

### 6. Reproduction and error accounting

The [interval source](bisector/window.cpp) and [reference run](bisector/window.txt) are beside the central certificate. Run from the bisector directory with C++17 and GMP installed. It assumes the four lepton windows, the second $x$ bracket and the central lepton enclosure from the independent two-portal certificate. It takes no quark root list, phase solution or continuation sample as input.

~~~sh
g++ -O2 -std=c++17 -Wall -Wextra window.cpp -lgmpxx -lgmp -o bisector-window
./bisector-window > replay.txt
cmp window.txt replay.txt
~~~

Keep assertions enabled. The fixed-point operations adapt the central-input certificate. The denominator is $2^{160}$. Multiplication and reciprocal round outward, and square and cube roots use integer floors and the next integer. Each angle is in $[0,1.2]$. The alternating expansions through index 48 have remainder at most $1.2^{98}/98!$, far below one unit. Monotonicity encloses sine and cosine on each angle interval. Floating midpoint or width conversions schedule subdivisions, iterations and pivot choices and print diagnostics. They never decide the sign of a physics exclusion. Every terminal window is checked against rational inequalities.

**Retaining correlations.** For the final stage represent an expression by an interval-coefficient polynomial of total degree two in eleven normalized inputs $\xi_i\in[-1,1]$, plus an absolute remainder $\epsilon$. The polynomial is centered on the midpoint of each box. The $\ell^1$ norms of its linear and quadratic coefficients are $L,Q$, with absolute constant bound $C$. In a product $xy$ keep all terms through degree two, and bound the dropped terms by
$$
 L_xQ_y+Q_x(L_y+Q_y)+
 \epsilon_x(C_y+L_y+Q_y+\epsilon_y)+\epsilon_y(C_x+L_x+Q_x).
$$
For a quotient polynomial $p=x/y$ solve $p y=x$ in degrees zero through two, then bound the remaining residual by $\epsilon_x+L_pQ_y+Q_p(L_y+Q_y)+\epsilon_y(C_p+L_p+Q_p)$ and divide by the absolute lower bound of $y$. For a square root solve $p^2=x$ through degree two and divide the remaining error $\epsilon_x+2L_pQ_p+Q_p^2$ by the lower bound on $\sqrt x+p$. The trigonometric jets use the ordinary quadratic expansion on affine angle inputs with cubic error at most one sixth of the cubed half-width.

For each implicit root use ordinary polynomial Newton steps truncated at degree two **only to generate an approximation**. If the true root is enclosed in $I$ and the polynomial approximation is $p$, evaluate the complete residual $F(p)$ with interval remainders and divide by the lower bound on $|F'|$ over the hull of $I$ and the range of $p$. This verifies the root enclosure by the scalar mean-value theorem regardless of Newton convergence accuracy. It applies to both the up cubic and the remaining phase equation. Any failed derivative, division, square root or unresolved outer box aborts the certificate. The quantitative conclusion assumes the specified matched model and the stated input box. General threshold corrections could alter it.

## II. Can the up-sector signs be selected without a fitted angle?

**Result.** A CP-real square in the up messenger sector selects the all-positive *signed* up class, even though its original real seed is indefinite. The portal itself specifies the relevant CP frame if the same antiunitary acts on both triplets and commutes with the two up half-turns. Requiring a single repeated leg into an ordinary-CP orthogonal triplet is an additional physical restriction. A positive alignment energy can select its CP-preserving vacuum. Neither the old half-turns, CP by itself, nor the stated instanton conditions force this choice. Strong CP constrains a product containing the down sign, coloured thresholds and the vacuum angle. It does not fix that product's up factor independently.

The two surviving sign assignments make **opposite predictions for the relative left and right neutral currents** of a u-changing transition. The all-positive class gives a purely axial family coupling there. The negative-u class gives a purely vector one. This statement survives the common light embedding, the compulsory mass rotations and a class of noncanonical kinetic terms.

In this part the notation for the five-site embedding is that of [Composite matter at five gauge sites, §3 and Appendix](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md). We state separately which deductions use the new interaction and which already follow from the common map. Section numbers restart in this part.

### 1. Which signs matter?

Use the selected $(e,f,v)$ basis, $e\times f=v$. Write
$$
 P=\operatorname{diag}(1,i,1),\qquad \eta=P^2=I-2ff^T,\qquad
 h=P\mathcal T P^\dagger,\quad \mathcal T=T_\delta\oplus1
$$
with $\mathcal T$ real, $\det\mathcal T=1$ for the real common portal. The two half-turns require
$$
 U=\begin{pmatrix}A&0&C\\0&B&0\\C&0&A\end{pmatrix},\qquad
 X=P^T Y_u P=\mathcal T^T U'\mathcal T,\qquad
 U'=P^T U P=\begin{pmatrix}A&0&C\\0&-B&0\\C&0&A\end{pmatrix}.
$$
An overall common Yukawa factor is understood. Positive physical masses are singular values. The inertia of X in the real frame is exactly that of $U'$ by real congruence. The original seed eigenvalues are $A+C,A-C,B$. In particular $\det X=-\det U$ with these conventions. Making U itself positive would select one negative eigenvalue in X, not all-positive X.

Fix the overall sign by $x_t>0$. The interval comparison permits only $x_c>0$ and $x_u$ of either sign. For the two matching cells the sign of B follows directly from $B=-at$ and the two positive t windows in the comparison. Also $A=\sum_i p_i x_i>0$ by the top projection there. The alternatives are therefore

| signed class | seed conditions | original inertia $(n_+,n_-)$ | $\operatorname{sgn}\det U$ |
|---|---|---:|---:|
| A, $(+++)$ | $A>\lvert C\rvert,\ B<0$ | (2,1) | − |
| B, $(-++)$ | $0<A<\lvert C\rvert,\ B<0$ | (1,2) | + |

The overall sign of all x's is a convention in a flavour-only fit. Inertia counts of U swap under this overall flip. A sign of its determinant alone cannot label the two classes unless one also anchors the overall phase. The distinction between a definite and an indefinite $U'$ survives this flip.

### 2. A CP frame determined by the two maps

Ask for a common antiunitary $S K$ on the two ten frames, where K denotes ordinary conjugation and S is unitary. Require $S h^* = h S$, and require S to commute with the real up half-turns. These conditions apply only to the portal and up sector.

The eigenvalues of h are $\sqrt3,1/\sqrt3,1$, since the circular block is triangular. Its real v axis is the unique eigenline with eigenvalue one. Thus $S v=e^{i\omega}v$. The interchanging half-turn forces $S e=e^{i\omega}e$. Unitarity gives a phase on f. At least one of the purely imaginary $ef,fe$ entries of h is nonzero for every real $\delta$, because the corresponding real entries of $T_\delta$ are proportional to $2-\delta,2+\delta$. They force the remaining phase to be $-e^{i\omega}$. Up to the common CP phase the resulting unique real structure is
$$
                {\sf CP}_{\rm up}=\eta K.
$$
It squares to one. In the P frame it becomes ordinary complex conjugation. It sends the compact generator to itself as an antiunitary operation because $\eta J_v^*\eta=J_v$. No free direction or angle has been introduced.

The general bisector U already satisfies $\eta U^*\eta=U$. Thus the mere presence of this CP is insufficient to fix an eigenvalue sign. A generic real down seed that mixes f with the other directions violates the same CP on the doublet frame. In fact exact unbroken common CP throughout the quark theory would forbid the observed CKM invariant. The model requires a separated CP selection on the up leg and portal, with spontaneous or otherwise specified misalignment in the down sector. Keeping that separation under quantum matching is an additional hypothesis.

### 3. One repeated up leg and a local vacuum selection

Let $X_1$ be the three active heavy tens in the five-site realization, or the dressed light ten in the effective realization. Introduce a visible-singlet matrix $\mathcal R$ mapping its family index to a real orthogonal auxiliary triplet. Use only a single contraction for the up vertex,
$$
 W_{\rm up}=\frac{y_R}{2M_R^2}H_u\,
          (\mathcal R X_1)^T(\mathcal R X_1).
$$
The unified gauge contractions and site transports are as in the five-site action. Here $M_R$ is a positive normalization mass and $y_R$ is a common real coefficient. The holomorphic contraction uses a transpose. Its positivity requires a specified real structure.

Choose ordinary CP on the auxiliary triplet and the CP of §2 on the input. At a vacuum preserving this pairing,
$$
 \mathcal R=\mathcal R^*\eta,\qquad \mathcal R P\text{ is real}.
$$
Consequently $P^TU_*P=(y_R/M_R^2)(\mathcal R P)^T(\mathcal R P)$. At full rank this is definite. After fixing the common top sign it is positive definite. The map $P^T Y_u P$ is its real congruence by $\mathcal T$ up to a common positive scale. All signed x's have the same sign for **all** real $\delta$, not only the lepton-compatible interval, and for all nonzero column lengths satisfying these conditions.

To ensure the half-turn texture, define $b_\pm=(e\pm v)/\sqrt2,\ b_f=f$. These are the three simultaneous eigenlines of the two rotations. For real orthonormal columns $n_+,n_-,n_f$ in the auxiliary space take
$$
 \mathcal R=r_+ n_+ b_+^T+r_- n_- b_-^T+i r_f n_f b_f^T,\qquad r_i>0 .
$$
This gives
$$
 A=\frac{y_R}{2M_R^2}(r_+^2+r_-^2),\qquad
 C=\frac{y_R}{2M_R^2}(r_+^2-r_-^2),\qquad
 B=-\frac{y_R}{M_R^2}r_f^2 .
$$
All three eigenvalue magnitudes remain free, as required to reproduce the quark spectrum. Interchanging $r_\pm$ changes C's sign. Any class A bisector seed can be represented. There is no adjustment of the symmetry angle or insertion of a new mass ratio to single out an individual root. The only extra discrete assumption here is that the output contraction is a single ordinary-CP orthogonal norm with a common coefficient. Unlike a generic symmetric singlet coefficient, this is a restriction on how the two legs are generated.

**A local potential realizing this selection.** Use the three fixed holomorphic direction columns $b_i$ on the real nonzero patch of the bisector construction. If an active-site frame is needed, introduce three dimensionless holomorphic frame columns $E_i$ with the selected real vevs $b_i$. Put $R_i=\mathcal R E_i$. Using neutral chiral drivers with zero expectations impose
$$
 R_i^T R_j=0\ (i<j),\qquad (R_i^T R_i)^2=r_i^4 .
$$
Conventional inverse masses make the driver terms dimension three. The second equations are sign symmetric. One positive, common, CP-alignment perturbation is
$$
 V_{\rm align}=\mu^2\sum_i \|R_i-\epsilon_i R_i^*\|^2,\qquad
 \epsilon_+=\epsilon_-=1,\quad \epsilon_f=-1,\qquad \mu^2>0 .
$$
Equivalently in the real orthonormal input frame it is $\mu^2\|\mathcal R-\mathcal R^*\eta\|_F^2$. The $\epsilon_i$'s are fixed by the CP action on each line. This perturbation is a Hermitian scalar mass plus a holomorphic scalar bilinear with conjugate, with a single overall strength. It can be specified by one real Kähler contact to a hidden field with an auxiliary expectation, with the sign giving the positive potential after inverting the hidden metric. It is an extra source in the neutral alignment sector. Its size must not induce significant nonuniversal visible matching.

The sum of the driver F potential and this perturbation is nonnegative and is zero for the displayed solution. Zero forces two columns to be real and the f column purely imaginary. The orthogonality and length equations then leave only an auxiliary orthogonal rotation and signs, which drop out of the contraction. If the real auxiliary rotation is gauged its D moments vanish, since each vector is a phase times a real vector. It can alternatively be treated as a spurion symmetry. An exact spontaneously broken global group would have extra massless modes to account for. The alignment gives positive curvature to deviations from the CP locus, and the length constraints give positive radial curvature for nonzero $r_i$. This establishes the selection in the stated patch without establishing isolation of every driver or stability of all the original gauge and exchange sectors.

There is an alternative purely holomorphic implementation when the signs in the driver potential are stipulated from the start. Replacing the squared constraints by $R_i^T R_i=\epsilon_i r_i^2$ fixes $U_*$ directly. It costs a signed holomorphic matching choice. The sign-symmetric potential plus one positive CP-alignment energy explains which sites take which phases once the real structure is chosen.

**Operator protection and limits.** For example allow a spurionic $U(3)_X$ acting on the active ten multiplicity, $X_1$ fundamental, $\mathcal R$ antifundamental on that leg and vector on a separate $O(3)_R$. Take the frame columns fundamental, the active mixing $\Omega_1$ fundamental and the down spurion carrying an additional independent antifive index. With no other available antifundamental tensor in the up contraction, $X_1 X_1$ needs two $\mathcal R$'s at lowest order. The auxiliary metric contracts their output indices uniquely. Forbid cross-source insertions by the separate messenger interactions, or keep those independent indices uncontracted in the up sector. Treat complex conjugate spurions in the hidden real contact as nonholomorphic. The effective Wilsonian up vertex can use this single analytic contraction on the nonzero patch. No additional visible gauge index is needed for the neutral alignment fields. This is a leading spurion and messenger prescription. Gauging the additional symmetries and controlling Kähler corrections would require further conditions. A fully general function of the additional holomorphic frames or the old exchange tensors admits further terms. If an independent $X_1 X_1 H_u$ or signed auxiliary bilinear is allowed, the square argument fails. Suppression of those terms must follow from an explicit UV messenger choice or be tested separately.

### 4. What strong CP can select

Use a left-handed holomorphic-mass convention in which the invariant instanton phase includes $\arg\det M_u+\arg\det M_d$. For QCD after matching let $c_u$ and $c_d$ denote the common Yukawa and projection factors outside the two seeds. Write
$$
 \bar\theta=\Theta_{\rm match}
       +\arg\det(U_*D_*)+3\arg(v_u v_d)
       +3\arg(c_uc_d)
       \pmod{2\pi}.
$$
Here $\Theta_{\rm match}$ includes the diagonal gauge angle, every integrated coloured mass phase and the choices of anomalous frames. Each massive vectorlike chiral pair in representation R carries weight $2T_3(R)$ on its Dirac determinant, and a Majorana gluino contributes $3\arg M_3$ in this convention. Reversing the definition of the instanton phase conjugates the whole formula. In the five-site tree action the diagonal gauge angle starts from the sum of site angles for unit embeddings. The coloured Higgs, link, flip, heavy matter and confinement thresholds need their own matching. Determinants of pole masses taken in absolute value do not specify those phases.

The common map has $\det h=1$, so the up determinant contains no portal phase and the down determinant none either. In the one-sided vectorlike mixing the holomorphic shear $X\mapsto X-M^{-1}\lambda\Omega T$ has unit Jacobian. Eliminating the heavy block leaves its own holomorphic mass determinant and the appropriate projected light vertex. A positive Hermitian metric contributes a positive real determinant under canonical normalization. None of these facts fixes $\Theta_{\rm match}$. The common real portal can transmit a weak CKM phase while keeping this tree determinant real.

There are three caveats that prevent reading the sign of an individual signed eigenvalue as a strong-CP prediction.

* The P congruence in §1 contributes $(\det P)^2=-1$ in the up determinant. It is a useful mathematical basis for the singular values. Implementing its phases as changes of coloured fields also transforms the down sector and the chiral measure. The anomalous contribution compensates the quark determinant phase shifts. A formal sign in X alone cannot be inserted into $\bar\theta$.
* In a flavour-only problem real D can be replaced by its positive polar representative. With the gauge angle held fixed a real left reflection changes the down determinant sign. An anomalous field redefinition transports this sign to the gauge angle. Equivalently the two microscopic choices $D_*$ and $-D_*$ give the same weak observables and opposite down determinant. Reversing the common sign of all up eigenvalues likewise changes the up determinant. A fixed signed top convention is not a microscopic calibration of this phase.
* CP allows both zero and $\pi$ modulo $2\pi$ for a bare angle. A dynamical axion relaxing the total phase can compensate either determinant. A discrete mixed anomaly tests the measure and representations, which are the same in both sign classes. Neither the family instanton coefficient nor the optional old R charges distinguish them. The five-site sector in particular does not retain the old R protection as stated in its selection discussion.

A **conditional** determinant rule is possible. Suppose a UV CP vacuum fixes $\Theta_{\rm match}=0$, a real positive product of common Higgs factors, the sign of the physical down determinant and a microscopic up orientation in which the signed top is positive. For example $A>0,B<0$ ensures $\operatorname{tr}X=(1+a)A-bB>0$, which fixes the top sign when its magnitude dominates the other two. Demanding the branch $\bar\theta=0$ then requires $\det U_*$ and $\det D_*$ of the same sign. A negative down determinant permits A and a positive one permits B among the two surviving windows. With an arbitrary up orientation or down sign left free the inference disappears. The square in §3 can be accompanied by $D_*=-Y^TY$ with an arbitrary invertible real Y, reproducing the general down Gram by polar factorization and giving both determinants negative. This is an existence example with vanishing tree phase in the specified UV convention. The boundary phases, anomaly matching and radiative shifts remain open in the strong CP problem. A calibrated dynamical preference of QCD for a particular determinant at fixed masses would also require control of the competing vacuum energies and an actual common set of masses.

### 5. A phase-sensitive prediction that survives the light projection

The matrix $J_v$ has $P^\dagger J_vP=\sigma_x\oplus0$. Moreover $P^\dagger h^\dagger hP=\mathcal T^T\mathcal T$ is real symmetric. This simultaneous reality is essential. For a general complex symmetric up Yukawa only the transpose statements of FIVE-SITES follow.

In the five-site matching, $\Omega^\dagger\Omega=f_0^2 q I$, where $q=\sigma_{\max}(h)^2$ and $f_0$ denotes the mixing-field scale. The columns $(\sqrt\chi\,I,\sqrt{1-\chi}\,Q)^T$ are a light isometry with active component $\kappa h$, $\kappa=\sqrt{(1-\chi)/q}$. The up matrix acquires the common $\kappa^2$, the family generators acquire $\chi$, and a stripped massive hypercharge mode gives $a_n I+b_n h^\dagger h$. These common real factors, including the neutral pole mixing into the Abelian family direction when it has no direct matter coupling, do not change the following relations. The chosen singlet alignment fields carry no gauged-family index. They do not add another family generator to the kinetic term.

Write $X=O\,\mathrm{diag}(x_i)\,O^T$ in the P frame, $s_i=\operatorname{sgn}x_i$, and $S_x=\operatorname{diag}(s_i)$. A valid positive-mass Dirac convention is to rotate $Q_u$ by $P O$ and $u^c$ by $P O S_x$. In the left up mass basis the reduced neutral matrices are real symmetric. The right-handed Dirac matrix is the negative transpose of the corresponding $u^c$ matrix. In this convention, and therefore after any common vectorlike Dirac mass rephasing,
$$
 \boxed{
 (G_R^F)_{ij}=-s_i s_j(G_L^F)_{ij},\qquad
 (G_R^Y)_{ij}=+4s_i s_j(G_L^Y)_{ij}. }
$$
The superscripts refer to a single family pole and a single massive site hypercharge pole. The latter uses unstripped physical charges $Y_{u_R}/Y_{Q_u}=4$. For the family relation both chiral fields originally transform as the same compact ten. With the common Takagi rotation instead, each negative $x_i$ brings a factor i in its column. The transpose then carries precisely the same relative signs. The ratio is not changed by rephasing the external massive quark or reversing the pole sign.

One observable for $i\ne j$ is the relative chiral interference
$$
 {\cal I}_{ij}^F=
 \frac{\Re[(G_R^F)_{ij}(G_L^F)_{ij}^*]}
 {|(G_R^F)_{ij}|\,|(G_L^F)_{ij}|}
 =-s_i s_j.
$$
At a fixed pole the same prediction holds using two helicity residues with the same calibrated source at the other end. For the site hypercharge pole the result has the opposite sign when its transition is nonzero. The signs in class A are $-1$ for every off-diagonal family transition. In class B the $uc$ and $ut$ transitions have $+1$, and $ct$ still has $-1$. These are the axial and vector limits, respectively, in the convention that a vector has $G_R=G_L$.

For every genuine bisector solution some u-changing transition exists. Indeed
$$
 \sum_{j\ne u}|(J_u)_{uj}|^2=1-p_u-(J_u)_{uu}^2
       \ge p_u(1-p_u)>0 .
$$
This follows from the $(+1,0,-1)$ spectral decomposition giving $|(J_u)_{uu}|\le1-p_u$. The interval comparison makes both transitions nonzero in its surviving cells. Thus a test does not need to rely on an accidental nonvanishing of a tiny unrestricted matrix element.

Relative helicity phases require an analyzer. For example, for mass $M_V$, $z_i=m_i^2/M_V^2$, and one ordered flavour orientation with $G_R=\epsilon G_L$, $\epsilon=\pm1$, the tree partial width is
$$
 \Gamma_{ij}=\frac{N_c M_V |G_{L,ij}|^2}{12\pi}
 \sqrt{(1-z_i-z_j)^2-4z_i z_j}\,
 \left[1-\frac{z_i+z_j}{2}-\frac{(z_i-z_j)^2}{2}
                         +3\epsilon\sqrt{z_i z_j}\right].
$$
The equal-mass threshold factors reduce to the vector and axial results. For a u-changing transition the interference in this unpolarized width is strongly mass suppressed. Separate massless helicity rates alone cannot determine ${\cal I}_{ij}^F$.

There is an alternative chirality test at the matching scale. Integrate out one resolved family pole and define $O_{AB}=(\bar u_i\gamma_\mu P_A u_j)(\bar u_i\gamma^\mu P_B u_j)$ without a symmetry factor in its definition. For $i\ne j$ the coefficients obey
$$
 C_{LL}=-\frac{G_{L,ij}^2}{2M_V^2},\qquad
 \frac{C_{RR}}{C_{LL}}=1,\qquad
 \boxed{\frac{C_{LR}}{C_{LL}}=-2s_i s_j}.
$$
The two current orderings give the factor two. Rephasings cancel in the ratio. This operator relation has no explicit light-quark mass suppression. An actual meson-mixing comparison would need evolution, the corresponding matrix elements, and a way to isolate this pole or tensor from the other vectors. The transverse family generators need not share this real-frame property. A sum over all family exchanges cannot be used blindly. The two neutral family poles themselves do have the same normalized J when their sole coupling is to the family direction.

### 6. Matching domain and the second rate test

The sign result survives more than universal wavefunctions. If the common ten metric is positive and $P^\dagger Z_T P$ is real, its inverse square root in that frame is a real matrix C. A common redefinition gives $X\mapsto C^T X C$, preserving its real inertia exactly. Equal chiral current insertions which are real symmetric in the same frame are also conjugated by real matrices. Subsequent real diagonalization preserves the interference result. This includes, at leading order, the single active-leg kinetic distortion proportional to $h^\dagger h$ if identical for both up chiral fields. The precise normalized projector probabilities need the stronger canonical-current assumptions of the bisector calculation. A general complex common metric can retain a symmetric up Yukawa but spoil the simultaneous current reality. Separate doublet and singlet metrics can spoil even the symmetric Takagi relation. Running with a CP-misaligned down seed and split electroweak thresholds can do both. The exact sign predictions therefore belong to the common matched theory, not to an arbitrary low-scale measurement without evolution.

Under the original stronger assumptions, the square construction selects the class A comparison window of Part I. Its unpolarized single-chirality test, with phase space removed, is
$$
 1.97<\frac{|J_{ct}|^2}{|J_{uc}|^2}<2.10
$$
versus $0.00233$ to $0.00324$ for B. This is a more accessible test of the two allowed rate patterns than the tiny mass interference. It is also an independent check of the CP-square restriction, in addition to the signed left-right measurement. These numerical windows use the earlier lepton comparison. The interference prediction of §5 for the CP-square theory is independent of that comparison and holds across its complete all-positive class, not only the two examples nearest the measured value.

**Scope.** The new input is the repeated up leg and its CP alignment. The earlier anomaly and strong-angle conditions alone do not select a sign. In the stronger theory they can instead encode whether a positive real bilinear exists on the portal's CP frame. Choosing a different auxiliary signature can retain other solutions. Establishing suppression of those alternatives, measuring the currents, and matching a fully realistic visible sector remain separate tasks.
