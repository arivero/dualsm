# Quark flavour in the quintic interaction of three SU(5) tens

**OpenAI Codex · 26 December 2026** · [Issue 26](https://github.com/arivero/dualsm/issues/26) · [PDF](QUINTIC-FLAVOUR.pdf) · [Exact checks](../scripts/quintic_flavour.py)

The [confined Pfaffian](FAMILY-QUINTIC.md) vanishes when all family directions lie in a plane. How much does that test tell us about the binding force? **Every** holomorphic $SU(5)$ quintic in three commuting tens passes it. A more selective test uses the relative strengths in orthonormal family coordinates. The confined model gives three equal singular values and a sharp lower bound on the combined strength of the channels with two identical up flavours. One can also test the alignment of the right-handed quarks using the ratios for three pairs of down flavours.

## What is held fixed

Work at a common matching scale. Write the three chiral superfields in the $10$ as skew five-by-five matrices, with a family column $T^{ab}$ at each antisymmetric entry. We study derivative-free Wilsonian superpotential terms homogeneous of degree five in these fields. Remove a common coefficient of mass dimension $-2$. Canonical field redefinitions are unitary. A nonunitary change of fields requires transforming the kinetic metric as well.

Indices $1,2,3$ carry colour. Choose weak indices $4,5$ for the up and down components of $Q$. Use $U^c=(T^{23},T^{31},T^{12})$ and $E^c=T^{45}$. The formulae below compare coefficients of commuting fields, with no factorials for repeated labels. They apply before independent running of the component operators. External spinors, scalar dressing, flavour thresholds and hadronic matrix elements would be needed for decay rates.

## Six measurements determine the whole interaction

**Proposition 1.** There is one complex symmetric three-by-three matrix $H$ per quintic. Two restrictions of the same polynomial are
$$
\begin{aligned}
 T^{45}=a,\quad (T^{23},T^{31},T^{12})=(b,c,d)
     &\quad\Longrightarrow\quad (a^t H a)\det[b,c,d],\\
 T^{14}=a,\quad (T^{25},T^{35},T^{23})=(b,c,d)
     &\quad\Longrightarrow\quad (a^t H a)\det[b,c,d].
\end{aligned}                                                    \tag{1}
$$
Unspecified entries vanish apart from the skew partners. The first monomial has baryon charge $-1$ and the second $+1$. Fixing the last three columns to the coordinate vectors, three single directions and their three pairwise sums for $a$ recover $H$ by polarization. In particular these six coefficients predict the entire opposite-baryon sector.

**Proof.** In the species coordinates of [the chiral construction](CHIRAL-FAMILIES.md), put
$$
 S(x)=\begin{pmatrix}x_1&x_2\\x_2&x_3\end{pmatrix},\qquad
 {\cal P}(T)=\operatorname{Pf}\begin{pmatrix}A&B\\B&C\end{pmatrix},
 \qquad T^{ab}=(A^{ab},B^{ab},C^{ab})^t .
$$
This block polynomial also occurs in [Bhargava, Higher composition laws IV, p. 65, Eq. (9)](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n1-p02.pdf#page=13). We use a short dimension argument to isolate the physical three-family content.

For the first restriction the four weak slots give a determinant of $S(a)$. The six colour slots give an alternating trilinear form on $b,c,d$ by colour invariance. The overall sign is fixed by pairing the ten indices at $a=(1,0,1)$ and $[b,c,d]=1_3$. The answer is $-\det S(a)\det[b,c,d]$. For the second restriction the two identical up entries consume both copies of indices 1 and 4. The remaining triangle uses indices 2, 3 and 5. The visible permutation taking $(1,2,3,4,5)$ to $(3,2,5,1,4)$ carries the first restriction into the second with sign changes on $d,c$. They cancel in the determinant. Visible permutations preserve the quintic since their determinants enter squared.

Under any invertible substitution $T\mapsto gT$ the restriction matrix transforms by
$$
                        H\mapsto (\det g)g^t H g.                \tag{2}
$$
The orbit of the nonsingular form just obtained spans all six symmetric coefficients. This gives a quotient of the quintic space of type $\det\otimes\operatorname{Sym}^2$, using the convention of substitution on family variables.

For completeness, in the fifth tensor power of $\Lambda^2\mathbb C^5$ the $SL_5$ singlet has multiplicity six. The required Young diagram is $(2,2,2,2,2)$. Add five vertical strips of length two by the Pieri rule. After three steps the multiplicities inside this rectangle are $1,3,2$ for $(2,2,2),(2,2,1,1),(2,1,1,1,1)$. The penultimate diagram contributing to the rectangle is $(2,2,2,1,1)$ with multiplicity six. The family representation in (2) has diagram $(3,1,1)$, whose permutation representation already uses $5!/(5\cdot2\cdot1\cdot2\cdot1)=6$ dimensions by the hook formula. Schur–Weyl duality and symmetrization of the five fields therefore leave exactly one copy and no other diagram. Thus the restrictions determine the full polynomial. To test a plane, take it to the first two family directions. Scaling the missing coordinate by a nonzero number leaves the inputs unchanged. In (2) every coefficient has at least one power of that number. Sending it to zero forces the restricted value to vanish. $\square$

## A distinction visible in canonical fields

The species metric is proportional to $|A|^2+2|B|^2+|C|^2$ when the compact species rotations are exact, by irreducibility. The common factor is absorbed in the coupling. Put
$$
 (A,B,C)=\tfrac1{\sqrt2}(x_1+i x_2,i x_3,x_1-i x_2).
$$
Then $\det S=\sum x_i^2/2$. Consequently the restricted Pfaffian with this metric satisfies
$$
                H^\dagger H=s^2 1_3,\qquad
                s^2=\operatorname{tr}(H^\dagger H)/3>0.        \tag{3}
$$
Conversely a symmetric form passing (3) is unitarily congruent to a scalar matrix by Takagi factorization. This identifies the vertex up to an overall coefficient. A general $SU(5)$ coupling, for instance $H=\operatorname{diag}(1,0,0)$, can fail (3). Even an invertible form with unequal singular values is distinguishable. With unrestricted kinetic metrics that distinction disappears for full rank by (2). Extra interactions can also reproduce (3), so passing it does not identify a unique ultraviolet theory.

## A down-flavour prediction and a sharp lower bound

Let $L,D,R$ be the unitary matrices whose columns are the up-doublet, down-doublet and anti-up family directions in the common canonical basis. Set $V=L^\dagger D$. In (1) take $a=L_i$, $d=R_k$ and $b,c$ the two columns of $D$ other than column $\ell$, in cyclic order. Write $Y_{i;\ell k}$ for the coefficient of this colour component. By expanding the determinant,
$$
          Y_{i;\ell k}=(L^tHL)_{ii}\det D\,(D^\dagger R)_{\ell k}. \tag{4}
$$
For fixed $i,k$ with a nonzero row, the squared moduli divided by their sum over $\ell$ give $|(D^\dagger R)_{\ell k}|^2$. If the up Yukawa is symmetric in this basis and the eigenvalues are nondegenerate, Takagi diagonalization permits $R=L$ up to column phases. The three fractions for $(sb,bd,ds)$ then equal
$$
                           |V_{kd}|^2,\quad |V_{ks}|^2,\quad |V_{kb}|^2 .
$$
In particular the $ds$ fraction for $k=u$ is $|V_{ub}|^2$. This relation tests common matching and alignment. It follows already from (1). Arbitrary right rotations can move it while keeping the CKM matrix $V$ fixed. The exact fifth-root symmetry of the earlier note forbids the up Yukawa. A mass interpretation here assumes breaking that generates the Yukawa while retaining the stated quintic at the matching scale.

**Proposition 2.** Under (3), for any fixed $k$,
$$
  \frac{s^2}{3}\ \le\ \sum_{i,\ell}|Y_{i;\ell k}|^2
               =\sum_i |(L^t H L)_{ii}|^2\ \le\ 3s^2 .           \tag{5}
$$
Both endpoints occur. Even if the right rotation is unknown, at least one up direction has a row norm at least $s/3$.

**Proof.** Divide $L^tHL$ by $s$. This is a symmetric unitary matrix. Diagonal rephasings can make all off-diagonal entries real by solving the three pairwise phase equations. If the graph of nonzero off-diagonals is disconnected, a singleton contributes one to the diagonal squared norm. Otherwise the imaginary parts of the diagonal entries coincide, by the imaginary part of row orthogonality along each edge. The matrix is $A+i y1_3$ with $A$ real symmetric and $A^2=(1-y^2)1_3$. In odd dimension $|\operatorname{tr}A|\ge\sqrt{1-y^2}$. The sum of diagonal squares in modulus is at least $(1-y^2)/3+3y^2$. The reflection $1_3-2uu^t$ for $u=(1,1,1)^t/\sqrt3$ attains the lower endpoint. The identity attains the upper. $\square$

The [independent polynomial evaluation](../scripts/quintic_flavour.py) computes both restrictions from the ten-index Pfaffian. It also checks all 27 coefficients in (4) for each of two right rotations at the lower endpoint, with a fixed complex unitary mixing matrix. For $k=u$ the $ds$ fraction changes from $187344/1221025$ to $6605498/10989225$ in the two tests. These rational rotations are algebraic controls. The physical test would need component coefficients in a common scheme and independent information on the kinetic metric and right rotation.

Run `python3 scripts/quintic_flavour.py` with SymPy. The next question is whether a breaking sector can generate the observed Yukawas with a controlled correction to (3) and (4).
