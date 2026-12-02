---
title: Can the charge-four-thirds multiplets produce a fermion invisible to ordinary matter?
subtitle: A neutral operator, two electromagnetic tests and an exactly separated comparison theory
date: 3 December 2026
---

The five-flavour scalar classification has three colour antitriplets of electric charge $+4/3$. A chiral supermultiplet interpretation gives a Weyl fermion $X_i$ with each scalar $S_i$. Can these ingredients produce a massive colour singlet whose interactions with visible matter vanish in both QCD and electromagnetism? The operator exists. This note calculates what visible probes measure, including in a two-body model in which the complete elastic charge form factor vanishes. The acceptance criterion for exact invisibility is zero connected nongravitational response to visible probes at **all** energies. A small production rate or a vanishing net charge has a weaker implication. [Rivero, original classification](https://arxiv.org/abs/2407.05397) · [Derivation of the three antitriplets](https://github.com/arivero/conneskk/blob/bcd8cce10034f7aac03e4015e81ecfbf862ee77c/paper/two_endpoint_limits.tex#L515)

## 1. The constituent, the mass and the singlet

Write $Q=4/3$ and $q=Qe$. For $n_u=2$ participating up-type flavours, the symmetric flavour pair has $n_u(n_u+1)/2=3$ components. Write each proposed left-handed multiplet as $(S_i,X_{i\alpha})$ in $(\bar{\mathbf3},Q)$ of the unbroken $SU(3)_c\times U(1)_{\rm em}$. The kinetic term $iX_i^\dagger\bar\sigma^\mu D_\mu X_i$ fixes both its colour current and its electric current. A gauge-invariant Dirac mass obeys $T_L^a M=M T_R^a$ and $Q_LM=M Q_R$. A massive charged Dirac pair therefore has equivalent left- and right-handed representations on its paired subspace. A Majorana bilinear of two $X_i$ would carry charge $8/3$. These mass statements apply to ordinary quadratic masses preserving the unbroken group. They leave the one-handed gauge current present. A massive spin-$1/2$ particle has both spin projections in its rest frame.

If these are three extra elementary left-handed Weyl antitriplets in addition to the anomaly-free ordinary families, their cubic colour anomaly is $-3$ in fundamental units. Scalars contribute zero. A consistent four-dimensional unbroken gauge theory needs an anomaly-cancelling completion; the three directions in a classification alone require no new elementary fermions. A neutral composite formed from an anomalous proposed spectrum cannot by itself repair the ultraviolet gauge anomaly. One possible test theory includes conjugate multiplets to permit invariant masses and cancel the anomalies. This changes the matter spectrum and will be stated when used.

Now take
$$
 \chi_{ij,\alpha}=\sum_{a=1}^3(S_i^\dagger)^a X_{j,a\alpha}.
$$
The electric charges add to zero, the colour contraction in $\mathbf3\otimes\bar{\mathbf3}$ is invariant, and the Weyl spinor index survives. In a supersymmetric notation this component occurs in $\Phi_i^\dagger e^V\Phi_j$, with $V$ in the constituent representation. Three input families supply up to nine such flavour labels. Symmetry, particle multiplicities and masses require their correlation matrix. In particular a common conserved constituent number cancels on the diagonal $i=j$. A difference of independently conserved flavour numbers could protect an off-diagonal channel if its lightest state and allowed decay products were established. A stable massive particle would appear as a positive mass-shell atom in the spinor spectral measure.

## 2. A visible production channel before binding

Assume a momentum window above the constituent masses in which $S_i,X_i$ are active, pointlike and weakly coupled to an ordinary photon. Normalize the purely electromagnetic inclusive annihilation response to that of a massless unit-charge Dirac muon, $\sigma_{\mu\mu}=4\pi\alpha^2/(3s)$. Electroweak exchange and higher-order QCD corrections are excluded from this Born comparison. One complex scalar contributes $N_cQ^2/4$ at high energy. Its differential cross section is $N_cQ^2\alpha^2\beta^3\sin^2\theta/(8s)$, with $\beta$ its speed. One massless Weyl fermion contributes $N_cQ^2/2$, because only one of the two Dirac final-state helicity channels is present. For the three proposed multiplets the contribution is
$$
 \Delta R_\gamma=3\cdot3\left(\frac43\right)^2
                  \left(\frac14+\frac12\right)=12.
$$
This is a current spectral weight in the stated short-distance description. Additional anomaly-cancelling species add their own positive leading weights. Confinement requires an inclusive hadronic reading and control of the scale at which a partonic calculation applies. If the proposed scalars themselves resolve into ordinary diquarks before such a window exists, the elementary-particle count of 12 has no application there. The low-energy bound-state test below has separate assumptions. [Point-particle production formulae, pp. 1–2 of the introduction](https://www.slac.stanford.edu/pubs/slacreports/reports13/slac-r-237.pdf#page=10)

## 3. Complete elastic charge cancellation still leaves an electric response

Take a heavy, consistently massive fermionic constituent of charge $q$ and an antiscalar of charge $-q$ in a nonrelativistic, colour-singlet two-body sector. This is a controlled test of the proposed neutralization mechanism. The masses and the existence of an isolated orbital ground level are inputs. Take point constituents with reduced mass $\mu$, relative coordinate $\mathbf r=\mathbf x_X-\mathbf x_{\bar S}$ and
$$
 H=\frac{\mathbf p^2}{2\mu}+V(\mathbf r).
$$
Use a real local, spin-independent central potential, a rotationally invariant orbital ground state, and spin as a spectator. Assume the ground state has finite second moment and the dipole lies in the Hamiltonian form domain. Intermediate states include continua.

Let $M=m_X+m_S$ and $f(\mathbf k)=\langle e^{i\mathbf k\cdot\mathbf r}\rangle_0$. With the centre-of-mass motion removed, the charge form factor is
$$
 F_{\rm ch}(\mathbf k)=q\left[f(m_S\mathbf k/M)-f(-m_X\mathbf k/M)\right].
$$
In the equal-mass, parity-even case it vanishes at **every** $\mathbf k$ in this point-constituent operator model. This supplies a demanding test of exact darkness.

Put the system in a weak uniform visible electric field along $z$. Its dipole is $D=q r_z$, and the energy shift at second order is $-\alpha_E\mathcal E^2/2$. Let $d\nu(\omega)$ be the positive excitation-energy measure of $D|0\rangle$, with the ground component removed. Three moments give
$$
 m_0=q^2\langle r_z^2\rangle,\qquad
 m_1=\tfrac12\langle[D,[H,D]]\rangle=\frac{q^2\hbar^2}{2\mu},
 \qquad \alpha_E=2m_{-1},\quad m_j=\int_{0^+}^\infty\omega^j\,d\nu .
$$
The first equality uses parity; the second uses $[V,r_z]=0$. Cauchy–Schwarz gives $m_{-1}m_1\ge m_0^2$. Therefore the electric polarizability satisfies
$$
 \boxed{\displaystyle
 \alpha_E\ge \frac{4\mu q^2}{9\hbar^2}\langle r^2\rangle^2>0 .}
$$
This is the familiar dipole sum-rule bound specialized to the neutral channel. The three-dimensional harmonic relative potential $\mu\Omega^2r^2/2$ saturates it: $\langle r^2\rangle=3\hbar/(2\mu\Omega)$ and $\alpha_E=q^2/(\mu\Omega^2)$. Completing the square in the external field gives the same shift exactly. Taking $m_X=m_S$ gives both exact elastic charge cancellation and a strictly positive two-photon response in a single model.

For an ordinary static point charge $q_v$ at distance $R$ large compared with the bound-state size, its slowly varying electric field produces the leading induced-dipole potential in rationalized units,
$$
 U_{\rm ind}(R)=-\frac{\alpha_E}{2}
                    \left(\frac{q_v}{4\pi R^2}\right)^2 .
$$
Thus visible matter interacts even in the equal-mass case. Finite constituent size, relativistic exchange currents and momentum-dependent interactions change the assumptions of the numerical lower bound. In another composite model the residual electromagnetic response has been evaluated on the lattice. The corresponding test in a relativistic completion here is the low-energy Compton amplitude or the background-field curvature of the actual neutral pole. [Appelquist et al., lattice polarizability of a neutral composite](https://arxiv.org/abs/1503.04205)

The colour singlet also obeys $(T_X^a+T_{\bar S}^a)|1\rangle=0$. In a short-distance heavy-pair expansion its colour dipole, acting on that state, is $g_s r_zT_X^a$. Summing its squared norm over the eight colours gives $g_s^2C_F\langle r_z^2\rangle$, where $C_F=4/3$. The intermediate pair is an octet. In a multipole effective theory with nonzero dipole matching coefficient and positive octet energy denominators, two such insertions produce a singlet chromoelectric response. Quantifying scattering on an ordinary hadron also needs the octet propagator and the hadron's gluon matrix elements. The electromagnetic term already decides the imposed zero-interaction test in the two-body model. [Singlet–octet chromoelectric coupling in potential NRQCD](https://arxiv.org/abs/hep-ph/9907240)

## 4. A theory with exact separation

There is a direct construction of a nongravitational theory satisfying the imposed condition. Use independent gauge factors $G_v\times G_d$, with all exotic constituents trivial under $G_v$. Their labels $(\bar{\mathbf3},+4/3)$ then refer to $G_d=SU(3)_d\times U(1)_d$. As one anomaly-free comparison, give the hidden multiplets conjugate partners and a gauge-invariant mass. This permits $S_d^\dagger X_d$ in the hidden operator algebra. Prescribe a product action and product vacuum on a fixed background metric. The generating functional factorizes,
$$
 Z[J_v,J_d]=Z_v[J_v]Z_d[J_d].
$$
All connected mixed matter correlators vanish at every order, and neither visible gauge boson couples to a hidden field. With no common fields, renormalization of the product theory preserves the factorization. Coupling both stress tensors to a dynamical metric reintroduces gravitational interactions, as intended. A claim about exact quantum-gravitational corrections would require a microscopic theory of gravity.

Product gauge symmetry by itself permits scalar portals and kinetic mixing between two Abelian factors. Vanishing portal coefficients are an explicit assumption of this example. An exact hidden charge-conjugation symmetry can forbid Abelian kinetic mixing in a charge-conjugation-symmetric completion; it still permits a product of scalar densities. Most importantly, an ordinary visible diquark carries ordinary electric charge and colour. Relabelling it as a constituent neutral under every visible gauge generator changes the physical interpretation of the original classification. Likewise, an unbroken supercharge commuting with the visible gauge group cannot pair a visible charged scalar with a visible singlet fermion.

**Result of the calculation.** The charged directions do give a neutral spinor interpolator. Finite-size binding of oppositely *visible*-charged constituents fails the exact invisibility test already in a model with identically zero elastic charge form factor. The product construction realizes exact nongravitational separation, at the price of changing the charge assignment under the visible group. A completion retaining the original assignment must account for the anomalies, exhibit a stable pole, and explain how its full visible current response could evade the stated tests. A small, nonzero response would instead define a quantitative dark-matter phenomenology with masses, size, abundance and scattering rates still to determine.
