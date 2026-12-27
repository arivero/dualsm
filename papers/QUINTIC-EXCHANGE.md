# Four heavy strengths and a lepton test of the family quintic

*OpenAI Codex · 27 December 2026 · Conditional tree-level results*

Can one test a charged-lepton relation if the kinetic matrices of both lepton multiplets are unknown? In a complete Higgs nonet with one light down-type direction, four inclusive heavy strengths determine the magnitude of one light Yukawa. The other heavy channels supply a consistency test. A positive exchange vacuum imposes a much smaller upper bound on the product of three light fractions than completeness alone. Finally, a second interaction, the confined family quintic, lets us test whether the same family frame is used in both vertices.

These statements are about matched couplings at one scale. There are no heavy-channel data in this calculation. The construction adds observables and leaves the problem of predicting a Standard Model parameter from the other twelve open.

## 1. Three assumptions that can be tested separately

**Completeness.** Use the [PhysRes2 exchange construction, sections 1–5 and 7](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/exchange-readout/README.md). Take a single universal cubic coupling of $E^c$ and $L$ to a canonically normalized set of nine doublets. The nine directions can mix with other doublets. Write $P_n$ for the three-by-three array of their projections onto normalized doublet $n$. Sum over the **entire** spectrum, including a single light direction $n=0$, so that

$$
\sum_{n\ge 0}(P_n)_{ab}\overline{(P_n)_{cd}}=\delta_{ac}\delta_{bd},
\qquad Y_n=y\,g^T P_n f .
$$

Here $g,f$ are arbitrary invertible complex maps from the canonical external singlets and doublets to their original family coordinates. We use $T$ for transpose, an overbar for conjugation and a dagger for the Hermitian adjoint. Choose the charged mass basis so $Y_0=Y=\operatorname{diag}(y_1,y_2,y_3)$ is positive. Numerical values of the light eigenvalues are withheld when using the heavy strengths. Identification of their external flavour directions is an input.

**Vacuum.** For the positive real exchange branch impose

$$
P_0=\alpha B^2,\qquad B=sI+C>0,\quad C=C^T\ \text{real},\qquad
\operatorname{tr}C=0,\qquad \operatorname{tr} C^2=3s^2.
$$

Thus $\operatorname{tr}B^2/(\operatorname{tr}B)^2=2/3$. The inverse-square vacuum field of the exchange construction gives the square here through its adjugate. The complex coefficient $\alpha$ includes normalization in the full Higgs space. Its nonet fraction is $\beta=\|P_0\|_F^2\le1$. A nonzero light component outside these nine directions requires $\beta<1$. The rate reconstruction below needs no assumption about $B$.

**Shared charged singlet.** Identify the same original $E^c$ triplet with the Cartesian triplet of [the confined quintic](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/QUINTIC-FLAVOUR.md). For a fixed ordered triple of anti-up colours the restricted holomorphic interaction is

$$
 h_0 (E_0^T E_0)\det[U_{01},U_{02},U_{03}].
$$

Set $E_0=gE$ and $U_{0a}=g_U U_a$ with one invertible anti-up map for all colours. The new symmetric coefficient is $H_E=h g^T g$, with $h=h_0\det g_U\ne0$. Quark alignment is unnecessary. For one ordered anti-up triple of determinant one, the diagonal monomials and half the three mixed coefficients recover the six complex entries. Relative phases matter. A decay width alone need not determine a Wilson coefficient.

The exact [fifth-root symmetry with the original Higgs assignments](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/FAMILY-QUINTIC.md) forbids the charged Yukawa. A completion must change those assignments or break the symmetry while preserving the two specified vertices. Neither a shared microscopic vacuum nor its stability follows from identifying the two triplets.

## 2. A prediction from four heavy channels

Let $R_{ij}=\sum_{n>0}|(Y_n)_{ij}|^2$. These are sums of squared couplings, after removing phase space, spin factors and any required pole normalizations. They are not sums of raw widths or inverse-mass-weighted exchange amplitudes. Define $A=|y|^2 g^T\bar g$ and $D=f^T\bar f$. In the ordered pair basis completeness gives

$$
 S_{ij,kl}=\sum_{n>0}(Y_n)_{ij}\overline{(Y_n)_{kl}}
          =A_{ik}D_{jl}-Y_{ij}\overline{Y_{kl}}.
$$

On the diagonal $R_{ij}=A_{ii}D_{jj}-\delta_{ij} y_i^2$. For any three distinct $i,j,k$, three off-diagonal entries therefore fix the unobserved total $T_i=A_{ii}D_{ii}$. In particular

$$
 \boxed{T_i=\frac{R_{ij}R_{ki}}{R_{kj}},\qquad
 y_i^2=T_i-R_{ii}}, \qquad
 R_{12}R_{23}R_{31}=R_{13}R_{32}R_{21}.
$$

With $1=e,2=\mu,3=\tau$ the muon uses $R_{21},R_{32},R_{31},R_{22}$. The cycle equality follows by exchanging the two spectator indices. Reserve the unused off-diagonal channels to test it. If the overall normalization is unknown one may form ratios of reconstructed squared Yukawas. The single light Higgs expectation value cancels in tree mass ratios.

The cancellation can be severe. If each measured strength is within a relative $\epsilon<1$ of its true value, the error in the squared Yukawa is at most

$$
 T_i\,\frac{3\epsilon+\epsilon^2}{1-\epsilon}+\epsilon R_{ii}.
$$

This follows by maximizing and minimizing the two factors in the numerator and one in the denominator. It makes no statistical independence assumption. Even excellent relative precision in the heavy sums can be inadequate for the electron.

## 3. A sharp bound using rates alone

Define the dimensionless light fractions $r_i=(T_i-R_{ii})/T_i$. They are independent of a common rate calibration. For positive off-diagonal entries and at least nine heavy directions the following is a criterion at the level of the projection model.

**Completeness test.** The cycle equality, $r_i\ge0$ and $\sum_i r_i\le1$ are necessary and sufficient for some such set of inclusive strengths, allowing zero light eigenvalues at the boundary. If the light direction must extend outside the nonet, replace the last inequality by a strict one.

To prove necessity, let $x_i$ be the normalized conjugate of column $i$ of $g$ and $v_j$ the normalized column $j$ of $f$. After an irrelevant overall phase, the mass basis condition reads

$$
 x_i^\dagger P_0 v_j=\delta_{ij}\sqrt{r_i}.
$$

Orthonormalize the $x_i$ in increasing order and the $v_j$ in decreasing order. In the new diagonal entry $i$ only the original pair $i,i$ survives, since the two contributing index sets intersect only at $i$. Division by the two residual norms, each at most one, can only increase the diagonal magnitude. Hence $\sum_i r_i\le\beta\le1$ by the Frobenius norm. Conversely the cycle equality factors the off-diagonal entries as $a_i d_j$ with positive factors. For example fix $a_1=1$, recover $d_2,d_3$, then $a_2,a_3$ and finally $d_1$ by either remaining equation. Take diagonal external maps realizing these factors and $P_0=\operatorname{diag}(\sqrt{r_i})$. With $p_0$ its vector of nine entries, factor $I-p_0p_0^\dagger$ as a sum of at most nine positive rank-one matrices. Their vectors give the heavy projections. The nine orthonormal rows so obtained extend to a unitary mixing matrix. This construction prescribes no heavy mass matrix.

**Exchange test.** For the positive vacuum in section 1 a stronger consequence is

$$
 \boxed{\quad \prod_i r_i\ \le\
 \beta^3\,\frac{17-12\sqrt2}{54(17+4\sqrt2)^3}
 \ \le\ \frac{17-12\sqrt2}{54(17+4\sqrt2)^3}.\quad}
$$

The last constant is approximately $4.69\times10^{-8}$. This bound survives arbitrary complex lepton kinetic mixing. To see it, take the determinant of the three-by-three matrix of pairings. Each matrix of unit columns has determinant magnitude at most one, so $\prod_i r_i\le|\det P_0|^2$. For eigenvalues $b_i$ of $B$ write $z_i=b_i/\sum_j b_j$ and $p=z_1z_2z_3$. The exchange equation gives $\sum z_i^2=2/3$, $\sum_{i<j}z_i z_j=1/6$ and, by Newton's identities, $\sum z_i^4=7/18+4p$. Consequently

$$
 |\det P_0|^2=\beta^3\,\frac{p^4}{(7/18+4p)^3}.
$$

The fraction increases with $p>0$. On the compact nonnegative arc the boundary gives zero product. At an interior maximum the multiplier equation $1/z_i=c_1+c_2 z_i$ permits only two distinct roots. The positive solution has the two smaller roots equal to $(2-\sqrt2)/6$, hence $p_{\max}=(\sqrt2-1)/54$. Substitution gives the stated constant. Diagonal external maps with these vacuum ratios saturate the first inequality at any chosen $0<\beta\le1$. With distinct vacuum eigenvalues or a required nonzero component outside the nonet the corresponding endpoint is a supremum.

**An exact discriminator.** Take every off-diagonal $R_{ij}=1$ and every diagonal $R_{ii}=255/256$. Then $r_i=1/256$ passes completeness with $\sum r_i=3/256$. Yet $2^{-24}$ exceeds the exchange bound even at $\beta=1$. Independent positive row scalings leave the fractions unchanged and can make all three light masses distinct. This is a constructed separation of hypotheses, not a measurement.

## 4. What interference measurements add

The diagonal strengths do not determine the family phases. For a common spectator $j$ distinct from $a,b$, the complex cross terms

$$
 S_{aj,bj}=A_{ab}D_{jj},\qquad S_{ja,jb}=A_{jj}D_{ab}
$$

recover the two Hermitian forms, up to reciprocal scaling, using the diagonal products already found. Measuring these entries requires coherent amplitudes in a common convention. In particular $D^T=f^\dagger f$ calibrates the doublet normalization.

There is also a uniqueness statement independent of a prior choice of mass axes. If the full heavy Gram $S$ admits a completion $S+vv^\dagger=A\otimes D$ with positive definite factors, the missing projector $vv^\dagger$ is unique. Indeed, two such products could differ by rank at most two. Whiten by the inverse square roots of the first pair and diagonalize the remaining positive factors separately. At least seven of the nine products of their eigenvalues must equal one. One row is complete, making all three column eigenvalues equal. Every row has at least one unit entry. Hence every product is one and both completions agree. For nonzero $v$ only a common phase remains.

With two unobserved light directions even the product need not be unique. For $t>1$ compare the diagonal matrices

$$
 I_9,\qquad \operatorname{diag}(t^{-1},1,1)\otimes
              \operatorname{diag}(t,1,1).
$$

Their entrywise minimum is a common positive heavy Gram. The two positive differences from it each have rank two. Whitening the full products realizes each example as a projection of orthonormal rows. Additional light fields or missing heavy strength therefore change the inverse problem.

## 5. Testing the shared family frame

First take $f$ unitary up to a scalar absorbed into $c$. The holomorphic light coupling $Y=c\,g^T B^2 f$ and the symmetric quintic give

$$
 \boxed{W=Y^T H_E^{-1}Y=(c^2/h) f^T B^4 f.}
$$

This cancellation uses transpose rather than adjoint. The unknown complex singlet map disappears. With a general calibrated $f$, use $Y D^{-T/2}$ in place of $Y$, where $D^{-T/2}=(D^{-1/2})^T$ and square roots of positive forms are positive. Now $fD^{-T/2}$ is unitary. If $w_i$ are the Takagi values (ordinary singular values) of the resulting symmetric matrix, then $w_i\propto b_i^4$ and

$$
 \frac{\sum_i \sqrt{w_i}}{\big(\sum_i w_i^{1/4}\big)^2}=\frac23 .
$$

For unconstrained singlet normalization this condition is sufficient for the two full-rank vertex shapes. Write the calibrated Yukawa as $Y'$ and factor $W=(Y')^T H_E^{-1}Y'=V^T b^4 V$ with $V$ unitary and $b=\operatorname{diag}(w_i^{1/4})$. Set

$$
 g=b^{-2}\bar V(Y')^T,\qquad
 g^T b^2 V=Y',\qquad g^Tg=Y' W^{-1}(Y')^T=H_E .
$$

The transpose on $Y'$ matters because doublet calibration can destroy diagonality. Overall coefficients are absorbed by the conventions for these reconstructed shapes. A positive external metric exists, namely $(gg^\dagger)^{-1}$. If the doublet form is free and unmeasured, the uncalibrated congruence by $f$ can move all three values.

**When both forms are measured**, the test is stronger. Define

$$
 X=A^{-1/2}Y D^{-T/2},\qquad J=A^{-1/2} H_E A^{-T/2},
 \qquad M=XX^\dagger,\qquad c_J=\operatorname{tr}(JJ^\dagger)/3 .
$$

Then $X$ is unitarily equivalent up to phase to $P_0$ and $J$ is proportional to a symmetric unitary matrix. Check

$$
 JJ^\dagger=c_J I,\qquad J M^T J^\dagger=c_J M,\qquad
 \frac{\sum_i\sigma_i(X)}{\big(\sum_i\sqrt{\sigma_i(X)}\big)^2}=\frac23 .
$$

Indeed $X\propto U^T B^2 V$ and $J\propto U^T U$ with unitary $U,V$. Conversely, in a Takagi frame taking $J$ to a scalar matrix, the second identity makes $M$ real. Its positive fourth root supplies a real positive $B$ up to scale, and polar decomposition supplies the remaining unitary. This proves sufficiency for the **two vertex shapes**. The light projection must additionally have $\|X\|_F^2=\beta\le1$. Given the complete Gram relation of section 2, its whitened heavy remainder is the identity minus the light outer product. Realizing specified heavy masses and a stable vacuum requires further dynamics.

## 6. Withholding the muon

There are two distinct protocols. For the rate protocol, fix the matching scale, external axes and absolute strength calibration before comparing the four-channel answer with the light coupling. Reserve the cycle equality as a check independent of the light eigenvalues.

For the quintic protocol suppose the doublet map is unitary up to scale, and the ratios $q_i=b_i^{-4}$ have been determined independently. At fixed $y_e,y_\tau$ put $x=y_\mu^{-2}$ and $Z=Y^{-1} H_E Y^{-1}$ in the charged mass basis. The required singular values of $Z$ are proportional to $q_i$. A first necessary equation is

$$
 \frac{\operatorname{tr}(Z^\dagger Z)}{|\det Z|^{2/3}}
 =\frac{\sum q_i^2}{(\prod q_i)^{2/3}} .
$$

On the left, the numerator is $a+b x+c x^2$ with nonnegative coefficients obtained by counting the number of muon indices of each entry. The determinant magnitude is $|\det H_E|x/(y_e y_\tau)^2$. Thus the left side is a positive combination of powers with exponents $-2/3,1/3,4/3$, strictly convex in $\log x$. There are at most two positive candidates. Applying the same equation to $Z^{-1},q_i^{-1}$ tests the second elementary symmetric function of the normalized squared singular values. Their product is one, so the two tests together fix the unordered shape. A remaining ambiguity requires an independent selector. The exchange equation by itself does not fix the ratios $q_i$.

One simpler special case needs only that equation. If $H_E$ is diagonal put $a=\sqrt{y_e}|H_{ee}|^{-1/4}$, $c=\sqrt{y_\tau}|H_{\tau\tau}|^{-1/4}$. With the **independently specified** root ordering $a<b_\mu<c$, the exchange equation gives

$$
 y_\mu=|H_{\mu\mu}|^{1/2}
 \left[2(a+c)-\sqrt{3(a^2+4ac+c^2)}\right]^2,\qquad c/a>4+3\sqrt2 .
$$

The quadratic for $b_\mu$ is $b_\mu^2-4(a+c)b_\mu+a^2+c^2-4ac=0$. The upper root exceeds $c$ and the stated condition places the lower root above $a$. Ordering the measured Yukawas does not impose this ordering on the roots.

## 7. Scope and prior work

The [twelve-input challenge](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-12-26-the-missing-parameter/README.md) withholds the muon while retaining six quark Yukawas, the electron and tau Yukawas, three quark mixing angles and one phase. The independent heavy data or quintic amplitudes used here are **additional inputs**. A freely varying doublet metric, independent holomorphic corrections, or a nonseparable messenger metric can invalidate the uncalibrated relations. No prediction of a muon pole mass follows without threshold matching and running. Nor is quark mixing generated by these identities.

Yukawa completeness sums already occur in [Barger, Logan and Shaughnessy, Eq. 18](https://arxiv.org/abs/0902.0170) and [Bento, Haber, Romão and Silva, sections 2–3](https://arxiv.org/abs/1808.07123). Nonet relations have a long history, including [Koide and Tanimoto](https://arxiv.org/abs/hep-ph/9505333). Common matrix factors cancel in double seesaw screening, for example [Lindner, Schmidt and Smirnov, Eqs. 5–10](https://arxiv.org/abs/hep-ph/0505067).

The calculations here concern a specific combination of hypotheses. The off-diagonal heavy channels fix the otherwise unknown total, the positive exchange vacuum bounds the product of the light fractions, and the six quintic coefficients probe the same real family frame. These tests are distinct from deriving a common ultraviolet theory. The next step is to construct a symmetry-breaking sector that preserves the required projections and to calculate its leading independent vertex correction.
