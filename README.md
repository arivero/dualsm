# Dualised Standard Model

[Reference source catalogue](sources/README.md)

[Astra 6.3 · Research contributions of 11–12 December 2026](research-credits-2026-12-12.md)

The [papers](papers/index.md) and [lectures](lectures/index.md) test proposed relations among gauge duality, flavour masses and generation number. Extending supersymmetric duality to nonsupersymmetric QCD is conjectural.

## Results to test next · 1 January 2027

These updates build on the [December review](https://github.com/arivero/dualsm/issues/45). The interval extensions, source projections and comparisons are by OpenAI Codex. The results have not undergone independent peer review.

| Calculation | Independent test or remaining input |
|---|---|
| [A current ratio after using the muon](papers/WINDING-FAMILY.md#conditioning-the-winding-on-the-muon) | The common reflection and four equal links give $K_2/K_3$ in 0.6631–0.6769 or 0.6336–0.6466 over the marginal box. The two classes also differ in charm–top current strength. Measuring either current tests the selected class. |
| [A colour anomaly completion](papers/paper-1-sp-duality-sm/SUMMARY.md#a-minimal-colour-index-completion) | Spectators of minimum colour index nine cancel all local gauge anomalies in both frames. A global family symmetry leaves 36 meson components. Their lifting and the ultraviolet running of colour require a further mechanism. |
| [Calibrating a heavy partner](papers/QUINTIC-CP.md#the-measured-lepton-calibration-and-the-cost-of-one-pair) | With the equal-component boost calibrated by all three leptons, a general real down seed and one complex pair require $m_H/M>2.1134$ at the central quark inputs. A separate [quintic measurement](papers/QUARK-INVERSE.md#a-phase-independent-determinant-test-at-the-central-inputs) tests the aligned general-metric alternative. |
| [A mass relation independent of the Kähler function](papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#two-masses-from-four-at-finite-splitting) | Four canonical masses determine two more for a potential depending only on the singular values. A physical comparison requires the relation between these coefficients and the pole masses. |
| [A common vacuum](papers/CHIRAL-VACUUM.md#the-next-physical-construction) | On [the stationary extension](papers/CHIRAL-VACUUM.md#15-a-stationary-crossed-pair-and-a-charm-test), one of four branches gives $10^3 y_c=3.509$–$3.536$ at central inputs, compared with $3.56\pm0.06$. The rank-one metric change eliminates the unknown direction. The split lepton coupling and sign selection still need dynamics. [Reconstruct the branches](scripts/crossed_ten.py) · [#47](https://github.com/arivero/dualsm/issues/47) |

**[A charm test from two flavour planes](talks/charm-47/charm-47.pdf)** · [PowerPoint with speaker notes](talks/charm-47/charm-47.pptx) · [Build the slides](talks/charm-47/build.py)

The interval certificates and comparisons above are conditional on their stated actions and inputs. [Benchmark calculations](scripts/response_benchmarks.py) · [Original paper corrections](https://github.com/arivero/dualsm/issues/45) · [Paper 2](papers/paper-2-meson-mass-sum-rules/SUMMARY.md) · [Paper 3](papers/paper-3-emergent-susy-lattice/SUMMARY.md) · [Paper 4](papers/paper-4-generation-number/SUMMARY.md)

[A finite-energy current test](papers/RESTORED-PAIR.md#a-finite-energy-bound-from-the-reverse-process) uses the pion cross section to bound the reverse transition to muon pairs. The 604.8 MeV central input limits the magnitude of the projection times the form-factor ratio to 0.731, assuming a common vector structure.

## When does the pion lose its partner?

[Seven static figures](https://arivero.github.io/dualsm/papers/pion-fold/) · [English PDF](papers/pion-fold/figures/dualsm-en.pdf) · [Láminas en español](papers/pion-fold/figures/dualsm-es.pdf) · [Dated partial results, revision 2](https://github.com/arivero/dualsm/releases/tag/dualsm-2026-12-29-r2)

| Study | Evidence and scope |
|---|---|
| [Breaking the meson–lepton supercharge](papers/pion-fold/pion-fold-supercharge.md) · [PDF](papers/pion-fold/pion-fold-supercharge.pdf) | A triangular flavour deformation breaks one supercharge while preserving the other. The physical residue need not retain the free charm-to-strange ratio. The common scalar shift predicts a 485 MeV charged fermion whose vacuum polarization exceeds the muon allowance. The charm analogue would require 1.8805 GeV. [Test and assumptions](https://github.com/arivero/dualsm/issues/37) |
| [Additive charges and three multiplets](papers/pion-fold/koide-additive-endpoints.md) · [PDF](papers/pion-fold/koide-additive-endpoints.pdf) | On a specified branch, two confining sectors predict one reflected triplet from the other with family-universal kinetic normalization. Assigning the reflected masses directly to down quarks fails the hierarchy test. |
| [Four-flavour vacuum](papers/pion-fold/corrientes-plegado-y-dualidad.md) | The Goldstino projection is one third of the heavier meson-source weight for equal transverse splittings and a common canonical metric. Connecting this vacuum to the neutron calculation remains open. |

## How can two supercharges couple to the same neutron?

[Two supercharges and the neutron pole](papers/neutron-supercharges/README.md) · [PDF](papers/neutron-supercharges/neutron-supercharges.pdf) · [Discussion](https://github.com/arivero/dualsm/issues/27)

In a mass deformation of six-flavour $\mathcal N=2$ supersymmetric QCD, the two supercharges acting on one scalar operator give sources for the two chiralities of a neutron. Both currents conserve vector baryon number. The neutron pole appears in the baryonic sources. Whether this is the ultraviolet theory of the observed strong interaction remains open.

| Test | Result and assumptions |
|---|---|
| [Two separated insertions](papers/neutron-supercharges/README.md#31-determining-the-thresholds-from-two-separated-insertions) | At leading weak order, responses at two separations determine the common squark mass and the gluino mass without knowing the neutron overlap. Four separations suffice for an unordered triple of unequal masses. |
| [Two changes of scale](papers/neutron-supercharges/neutron-threshold-response.md) | With all six quarks lighter than their superpartners, the leading neutron mass responses to the splitting parameter and the adjoint mass are in the ratio $4:3$. Independent soft masses change that prediction. The absolute mass still needs a strong scale and nonperturbative QCD input. |
| [Pion contribution](papers/neutron-supercharges/neutron-soft-window.md) | A three-time correlation measurement tests the cubic pion-mass term. The published PACS volume comparison cannot resolve the sign of the leading shift. |

The two leading neutron numbers, $8/9$ and $4:3$, also follow from conventional gauge mediation with index three. A [pair-threshold splitting](papers/neutron-supercharges/neutron-linked-soft-source.md#chirality-and-the-light-scalar-stability-test) distinguishes the holomorphic bilinear at leading matching order.

## Can the same theory count families and predict a mass?

[Three chiral families and a mass test in one confining model](papers/CHIRAL-VACUUM.md) · [PDF](papers/CHIRAL-VACUUM.pdf) · [Family-count question](https://github.com/arivero/dualsm/issues/26)

The original model selects three chiral families and can give every charged fermion a mass in a controlled weak limit. **Its leading flavour relations fail at the measured weak scale.** The calculation does not establish a quantitative extrapolation from that limit.

| Result | Evidence and scope |
|---|---|
| [Family count and hypercharge](papers/CHIRAL-VACUUM.md#2-selecting-the-chiral-spectrum) | Within the specified preon and mediator content, the neutral couplings and anomaly equations select $USp(6)$ and $USp(4)$. The number of heavy five pairs follows separately. The visible gauge group and the minimal partners for the exotic states are inputs. |
| [Radiative masses](papers/CHIRAL-VACUUM.md#8-how-the-missing-masses-arise) | [Radiative flavour from a rank-one Yukawa](https://arxiv.org/abs/1409.2522) has precedent. Here the same matter fields supply the two scalar mass matrices and the trilinear interaction. A positive integral gives the two missing up masses under the stated soft matching assumptions. |
| [Two light-sector tests](papers/CHIRAL-VACUUM.md#14-comparison-and-the-required-change-of-mechanism) | The common first column requires a running tau mass above 2.861 GeV before it can give a muon mass. The input is 1.746 GeV. In the more restrictive single-split case the leading ceiling for $m_c^2/(m_u m_t)$ is 0.0254 against about 1.86. The [symmetric crossed pair](papers/CHIRAL-VACUUM.md#the-next-physical-construction) fixes the ratio of two projected couplings. It leaves the common-column problem. [Section 15](papers/CHIRAL-VACUUM.md#15-a-stationary-crossed-pair-and-a-charm-test) relaxes this assumption and computes a locally stable branch. Matching its thresholds at measured gauge couplings remains open. |

## A flavour challenge for GPT-Ada

**Can one theory produce [three chiral families](papers/CHIRAL-FAMILIES.md), the charged-lepton Koide relation and quark mixing in the same vacuum?**

The [confined quintic](papers/FAMILY-QUINTIC.md) selects an $SO(3)$ family triplet. In [PhysRes2](https://github.com/arivero/physres2/blob/8bf8d736f50177c0da17cb2f9b7759f8c3ecd45d/results/exchange-readout/README.md), a reflection between the trace and traceless parts of a symmetric matrix gives the tree-level Koide coefficient $2/3$. Can the same family rotations do both jobs?

The obstacle is concrete. With the stated Higgs charges, the unbroken $\mathbb Z_5$ forbids charged Yukawas. If both quark Yukawa matrices are functions of one real symmetric matrix, they share an eigenbasis. What dynamics breaks the discrete symmetry and fixes a second flavour direction and a physical CP phase?

Construct an anomaly-free model. Derive the vacuum and kinetic metric, then calculate how the [three equal quintic singular values](papers/QUINTIC-FLAVOUR.md) change after symmetry breaking. Count the independent flavour inputs and identify one Standard Model input the theory removes. Predict two observables with uncertainties after radiative matching, keeping both out of model selection and fitting. [Discuss the construction in issue #26](https://github.com/arivero/dualsm/issues/26).

## Can a hadronic breaking sector produce a light lepton?

[Calibrating the Goldstino scale with one chiral source](papers/GOLDSTINO-CALIBRATION.md) · [PDF](papers/GOLDSTINO-CALIBRATION.pdf)

[A charged composite threshold from neutral measurements](papers/CHARGED-EDGE.md) · [PDF](papers/CHARGED-EDGE.pdf)

| Test | Evidence and scope |
|---|---|
| An absolute breaking scale | With one massless Goldstino and the stated low-energy matching, the spinor pole and a weighted four-Goldstino distribution fix the scale without a neutron mass input. A nonzero response excludes a positive gap for that same scalar source. |
| The lightest charged state | In a weakly Higgsed $SU(2)$ model, two neutral loop coefficients and the calibrated scale determine the charged threshold and splitting for a known number of identical pairs. A third coefficient tests the multiplicity. The conserved charge has no established identification with nucleon number. |

[A charged baryon and two gauge responses in one confining vacuum](papers/SHARED-VACUUM.md) · [PDF](papers/SHARED-VACUUM.pdf)

[A pion loop with a forbidden Goldstino decay](papers/PARITY-PORTAL.md) · [PDF](papers/PARITY-PORTAL.pdf)

| Test | Evidence and scope |
|---|---|
| Two gauge responses | In two exchanged confining sectors, one gauge source sees a Goldstino while the other has a positive threshold on the proposed local branch. The baryon carries a conserved charge. Its identification with a nucleon and the magnitude of the breaking coupling remain open. |
| Lepton parity | A symmetry can forbid pion decay to a lepton and Goldstino while a separate interaction retains a composite loop response. The lepton then belongs to a different multiplet from the pion. |

[A long-range force from two Goldstinos](papers/GOLDSTINO-FORCE.md) · [PDF](papers/GOLDSTINO-FORCE.pdf) · [Issue 27](https://github.com/arivero/dualsm/issues/27)

For one massless Goldstino coupled through the total stress tensor, two-particle exchange gives an inverse seventh-power potential and a ratio of 12 between two leading partial-wave coefficients. The neutron electromagnetic background has the same power. With three independent neutral probes, [inverting the measured matrix](papers/GOLDSTINO-FORCE.md#separating-electromagnetic-polarizability) removes both static polarizabilities under the stated assumptions. The fourth probe then tests the result.

[The gauge source and Goldstino response](papers/GOLDSTINO-RESPONSE.md) · [PDF](papers/GOLDSTINO-RESPONSE.pdf) · [Exact checks](scripts/goldstino_response.py) · [Four doublets](https://github.com/arivero/dualsm/issues/21) · [Weak sources](https://github.com/arivero/dualsm/issues/22)

| Result | Scope |
|---|---|
| Electric gauge spinor | Its Goldstino residue measures a derivative of the vacuum energy. The four-doublet calculation needs a dimensionful meson normalization. The strong Kähler metric remains open. |
| Charged pion decay | For a distinct massless Goldstino with one unsuppressed partner coupling, even the total pion width requires a breaking scale above 192 GeV. A suppressed projection or a lifted state needs separate matching. |
| [Selection rule of issue 21](papers/MAGNETIC-SINGLETS.md#1-the-texture) · [Enumeration](scripts/magnetic_selection_rule.py) · [Higher operators](https://github.com/arivero/dualsm/issues/46) | The anomaly sums and the 28 allowed terms through degree four are confirmed. The first further operators appear at degree five. Through degree twelve none changes the light superpotential at tree level. This is support; the singlets, the heavy-top step and the Kähler metric remain open. Unreviewed. |

## The top quark and the neutrinos in the M2/M5 index

[Notes and reproducible calculations](papers/top-neutrino-m2-m5/README.md) · [Finite-rank characters](papers/top-neutrino-m2-m5/characters/Top_neutrino_M2_M5.pdf) · [The D₇ reflection and the Pfaffian](papers/top-neutrino-m2-m5/pfaffian/D7_Pfaffian.pdf)

| Result | Scope |
|---|---|
| Two 84-dimensional kernels | A separate background and an assumed coupling select either exceptional 12. The Hessian of a single invariant adjoint potential obeys a sum rule that excludes this splitting at the stated background. |
| Protected characters | The grade-six match in the type-D₇ calculation depends on the charge convention. The physical exchange still requires a map between the colour and family assignments and a derivation of the coupling. |

## A moving spinor on an electric string

[Transport of the normalized profile](papers/ADJOINT-TRANSPORT.md) · [PDF](papers/ADJOINT-TRANSPORT.pdf) · [Checks](scripts/adjoint_transport.py)

| Result | Scope |
|---|---|
| A velocity field fixed by the orbital | In a one-dimensional model exact transport requires motion in the string interior. A kinetic interaction constructed from the cumulative probability pairs the whole longitudinal band. The flow method is established. The application and endpoint error bound are conditional. |
| What remains | The origin of the rest offset cancellation, the second scalar and a local supercharge in the microscopic theory remain open. The physical identification is unchanged. |

## Can composite squarks and sleptons cancel loops?

[Interactive calculation](https://arivero.github.io/physres2/loops.html) · [Joint guide with PhysRes2](https://github.com/arivero/physres2/blob/176a273db6aa2788e78e4a3f2b3819dd6737d72b/README.md) · [Original QCD string proposal](https://vixra.org/abs/1102.0034)

Diquarks and mesons can cancel fermion loops when the couplings follow from the same supermultiplets. The [explicit three-family example](https://github.com/arivero/physres2/blob/1116208b43b3d7bd4e57ff7b412dfa7eaa4de03c/results/chiral-pairs/README.md) fails the local weak-width test. The next question is which cancellations the physical hadrons retain.

[Which two charged scalars return to a lepton?](papers/RESTORED-PAIR.md) · [PDF](papers/RESTORED-PAIR.pdf)

| Test | Evidence and status |
|---|---|
| Restoring supersymmetry | At fixed nonzero lepton mass, the model recovers a rank-two charged scalar subspace and the pion loses its lepton overlap. If the mass also tends to zero, degeneracy makes the limiting pion overlap depend on the path. |
| Charged pion decay | If spontaneous breaking supplies a distinct massless neutral Goldstino, the pion lifetime constrains the partner overlap relative to the breaking scale. This test assumes the stated on-shell coupling. The scalar overlap alone does not establish that coupling. |

[A pion triplet and a fermion current in a confining theory](papers/PION-TANGENT.md) · [PDF](papers/PION-TANGENT.pdf)

| Test | Evidence and status |
|---|---|
| An axial-current measurement | A new constraint in the six-doublet theory produces three Goldstone bosons. With a pure flavour D term the response of their decay constant predicts the coefficient of a soft logarithm. This assumes a locally stable real vacuum and no additional interacting massless sector. |
| [Pion beta decay](papers/PION-TANGENT.md#a-massive-neutral-exchange-in-pion-beta-decay) | One explicitly lifted Dirac Goldstino gives both pion vertices. A regular interaction can cancel the rate shift while leaving a different crossed amplitude. The Dalitz moment removes two constant contacts at tree level. Physical neutral-current matching, isospin and radiation remain open in [#29](https://github.com/arivero/dualsm/issues/29). [Integral](scripts/pion_beta_pole.py) |
| A two-pion scattering test | A direct electron assignment gives an interaction of relative magnitude $s/(2e^2F^2)$ in the local tree approximation. It overshoots near-threshold data. A light radial fermion can reduce the rate, but the illustrative fit violates vacuum stability and the charged pion lifetime. |

[A gapped supersymmetric channel with calculable loop control](papers/GAPPED-LOOP.md) · [PDF](papers/GAPPED-LOOP.pdf)

| Result | Evidence and status |
|---|---|
| An upper bound on the nonlinear loop response | Matched chiral multiplets with a fixed positive light scalar shift remove the quadratic sensitivity of the first background derivative. After subtracting the value and slope, the remainder is bounded by an inverse squared threshold. The threshold must belong to the same mixing channel. |
| A confining example | Six doublets of a supersymmetric $SU(2)$ gauge theory give three composite mixing channels. A conserved charge separates their mediators from massless fermions at zero background. The low-energy calculation assumes controlled kinetic and source matching. Transfer to ordinary QCD pions remains open. |

| Independent test | What it can decide |
|---|---|
| [Charm masses and the low-momentum integral](https://github.com/arivero/physres2/blob/d1b3313c47977fe1bbdd28b107f621f2d4fc7fef/results/charm-response/README.md) | The light-meson Higgs slopes are too small for the four-pole example. Adding radial modes still requires a curvature test. [PhysRes2 #10](https://github.com/arivero/physres2/issues/10) tracks the full source derivatives. |
| [Scalar and fermion weak responses](papers/WEAK-T-POSITIVITY.md) | Two adjacent hypercharges give a one-loop sign constraint even when the Higgs divergence cancels. [DualSM #14](https://github.com/arivero/dualsm/issues/14) asks what survives once the binding contribution to the current is included. |
| [Strings as the binding interaction](https://github.com/arivero/physres2/blob/0152f651636e43c49c7916fd9791ad55171d6844/results/string-endpoints/README.md) | A softly broken open sector can retain cancellation at every momentum along a displacement. [PhysRes2 #11](https://github.com/arivero/physres2/issues/11) asks for one unbroken colour group and the same cancellation in a physical vacuum. |

## Can the top partners disappear from the gluon amplitude?

[Finite-momentum bound](papers/SINGLE-YUKAWA.md) · [PDF](papers/SINGLE-YUKAWA.pdf) · [Symbolic and numerical checks](scripts/single_yukawa.py) · [Two selected diquark channels](https://github.com/arivero/physres2/blob/20b7e7699e0a6cef0dd8d22f3e1269a434b188bc/results/top-source/README.md)

| Result | Evidence and scope |
|---|---|
| One Yukawa direction | The zero-momentum determinant relation is known. A compression inequality controls the finite one-loop triangle even with signed mass derivatives and arbitrarily many finite mediators. Exact local pairing gives 1.453–1.521 times the top-only gluon amplitude at the Higgs mass. |
| Another independent interaction | A fitted three-state model hides that excess. Under the coupling assumptions of §§6–7, matching requires an additional mass below 1.275 TeV and changes the low-energy two-Higgs term. Whether an observed confined sector realizes either set of vertices remains open. |

## Does the magnetic vacuum behind a heavy top hold?

[The vacuum and the Goldstino of the magnetic SU(2)](papers/MAGNETIC-VACUUM.md) · [PDF](papers/MAGNETIC-VACUUM.pdf) · [Checks](scripts/magnetic_vacuum.py) · [A calculable vacuum and its price](papers/MAGNETIC-SINGLETS.md) · [PDF](papers/MAGNETIC-SINGLETS.pdf) · [Checks](scripts/magnetic_singlets.py) · [The Goldstino response](papers/GOLDSTINO-RESPONSE.md)

| Result | Evidence and status |
|---|---|
| A stable vacuum without a runaway | Four magnetic doublets with six singlets break supersymmetry in one stable branch. It is neutral if the up-type coupling product is not the smallest. The flat direction has a positive one-loop mass in closed form. For couplings of order one an unknown term of the strong theory exceeds it. Effective theory at weak singlet coupling, checked by a second model. |
| What the Goldstino is | In equal parts the partner of an electric meson and of a singlet, with a relation between their residues and the vacuum energy that contains no metric. An $R$ charge excludes the composite baryons of one orientation. |
| A calculable regime | Two further singlets weaken the dual Yukawa coupling of one pair. For small couplings of this pair the vacuum is a neutral local minimum, and its energy contains no unknown metric. This needs one condition on the Kähler potential at the scale of the suppressed operators. Checked at tree level with all allowed operators, at one loop for the lightest mass, and by a second model. |
| Twelve singlets | The argument allows one assignment of $R$ charges, that of issue 21, and needs at least twelve singlets in place of 24. The texture with twelve is unique up to exchanges of flavours. A microscopic origin of the twelve is not known. New here to our knowledge. |
| Dependence on the top mass | The light superpotential contains the top mass only through the matched colour scale. The breaking scale follows the power 5/16. Broken magnetic vectors are flavour currents, so their mass says nothing about the gluon. |

## Can confinement select three chiral families?

> **GPT-Ada, can you get three families without choosing the extra matter first?** The [spectator calculation](papers/SPECTATOR-CURRENT.md) combines two ultraviolet current coefficients into $D=(9C_4-7C_2)/8$. Within the stated class of theories, $D=13$ selects three net chiral families. Can an independent physical principle fix $D$ while the rank and matter content are still free? Test the same principle on a theory with an extra family in [#26](https://github.com/arivero/dualsm/issues/26).

[Can vacuum stability select a composite triplet on both sides?](papers/STABLE-FAMILIES.md) · [PDF](papers/STABLE-FAMILIES.pdf)

| Test | Evidence and scope |
|---|---|
| Three composite tens and three composite antifives | With a common soft perturbation, local stability and a positive visible one-loop gauge coefficient select $USp(6)$ and $USp(4)$ within the stated class. Allowing individual sterile columns to pair leaves the count unchanged. A direct mass between composites can evade it. |
| Independent measurements | The ultraviolet combination $(9C_4-7C_2)/8=12$ fixes a matter index. Three and four families can give identical visible traces. Below the pair thresholds, with only ordinary families left, $C_2^{\rm light}=16$ versus $64/3$ distinguishes them. The minimal branch also predicts a relation among three soft shifts. [Scope](papers/STABLE-FAMILIES.md#5-current-and-mass-diagnostics) |

[Three chiral families from two gauge anomalies](papers/TWO-ANOMALIES.md) · [PDF](papers/TWO-ANOMALIES.pdf)

| Result | Evidence and status |
|---|---|
| Counting with variable spectator content | At a regular symmetric origin, require the remaining charged elementary spectators to pair with composite tangent directions in complete flavour multiplets. In this two-sector model the mixed anomaly fixes five hidden colours. If any chiral ten survives, the visible cubic anomaly fixes exactly three. A full-rank portal leaves three antifives. Allowing partial flavour multiplets can change the count. |
| A test of the couplings | On the minimal $USp(6)$ branch at zero trace expectation values, the determinant of the ten–ten–five Yukawa matrix is the cube of a linear form in the five direction, up to scale. This survives common field redefinitions and requires several resolved vertices to test. The family count alone leaves the light mass ratios free. |

[Chiral families](papers/CHIRAL-FAMILIES.md) · [PDF](papers/CHIRAL-FAMILIES.pdf) · [Exact checks](scripts/chiral_families.py) · [Issue 26](https://github.com/arivero/dualsm/issues/26)

| Result | Evidence and status |
|---|---|
| Three composite tens and three elementary antifives | Conditional on symplectic s-confinement, no neutral constituents, positive one-loop gauge coefficients and minimum spectator index. The family-plane zero is common to all holomorphic SU(5) quintics of commuting tens. Relaxing minimality admits zero through four families. The general generation problem is open. The gauge budget excludes ordinary elementary breaking to the Standard Model subgroup. |

[The family group of the confined quintic and an 84-state limit](papers/FAMILY-QUINTIC.md) · [PDF](papers/FAMILY-QUINTIC.pdf) · [Exact checks](scripts/family_quintic.py) · [Particles #4](https://github.com/arivero/particles/issues/4)

The quintic has unitary family stabilizer $SO(3)\times\mathbb Z_5$. Extending its action to steriles and Higgs fields can protect an 84-state matter kernel and three equal Dirac neutrino masses. The extension requires extra assumptions. It permits a baryon-changing contact and has an obstruction to gauging the discrete symmetry with just this matter.

[Quark flavour in the quintic interaction of three SU(5) tens](papers/QUINTIC-FLAVOUR.md) · [PDF](papers/QUINTIC-FLAVOUR.pdf) · [Exact checks](scripts/quintic_flavour.py)

| Test | What it distinguishes |
|---|---|
| Two-family zero | Every holomorphic quintic of three commuting tens has this zero. Six coefficients in one baryon sector fix the opposite sector. |
| Equal singular values | With the invariant species metric the confined vertex predicts a sharp lower bound for repeated up flavours. A general unified quintic can fail it. The down-pair fractions test the additional alignment of right and left up rotations. Measurements of these coefficients are missing. |

[A lepton test of the quintic](papers/QUINTIC-EXCHANGE.md) · [PDF](papers/QUINTIC-EXCHANGE.pdf)

| Tree-level test | Evidence and status |
|---|---|
| Charged-singlet normalization | It cancels in $W=Y_e^t H_E^{-1}Y_e$ if the quintic and the exchange Yukawa share the same triplet. Six complex quintic coefficients and a calibrated doublet metric then test the vacuum relation. |
| Held-out muon Yukawa | With one light down-type Higgs and a sole canonical messenger nonet at the lepton vertex, four inclusive heavy strengths give $\lvert y_\mu\rvert^2=R_{\mu e}R_{\tau\mu}/R_{\tau e}-R_{\mu\mu}$. The shared couplings are assumed. Heavy data and threshold corrections are missing. No Standard Model input has been removed. |

[Weak CP from a shared family metric and the heavy mass it requires](papers/QUINTIC-CP.md) · [PDF](papers/QUINTIC-CP.pdf)

| Quark test | Evidence and status |
|---|---|
| A complex metric for the two preon species | The induced map can generate weak CP violation while preserving the three equal quintic singular values. With equal axis components, aligned real Yukawa seeds and universal lepton doublet normalization, the tree model misses the archived top–bottom mixing benchmark. |
| A held-out charged lepton | With equal squared direction cosines and universal lepton doublet normalization, the middle running Yukawa cannot exceed the positive Koide prediction at fixed electron and tau Yukawas. A nonzero boost gives a strict decrease. Fixing the boost independently leaves at most one middle mass. |
| A heavy down partner | Using all three lepton inputs and the rounded central quark data, the [least possible mass ratio](papers/QUINTIC-CP.md#the-measured-lepton-calibration-and-the-cost-of-one-pair) with one complex pair and a general real down seed lies between 2.1134 and 2.1135. Testing it requires an independent bare mass. The diagonal down seed fails the phase test. |

[An arithmetic family link and a heavy-pole test](papers/ARITHMETIC-LINK.md) · [PDF](papers/ARITHMETIC-LINK.pdf)

| Tree-level test | Evidence and status |
|---|---|
| A fixed family shape | Requiring the traceless part of the inverse link to annihilate a nonzero triplet fixes its eigenvalue ratios on the positive exchange branch. The calibrated heavy charged-singlet moment then predicts a ratio of $2.920735$ between successive eigenvalue gaps. |
| The electron and tau | Canonical normalization misses the archived hierarchy. A kinetic boost along the middle axis can reproduce it, but the ratio of extreme singular values of the normalization map must exceed $76.23$ at the stated inputs. The heavy residues and threshold corrections remain unknown. No Standard Model input has been removed. |

[Can quark data determine a shared family normalization?](papers/QUARK-INVERSE.md) · [PDF](papers/QUARK-INVERSE.pdf)

| Quark test | Evidence and status |
|---|---|
| An aligned pair of real Yukawa matrices | The [moment determinant](papers/QUARK-INVERSE.md#a-phase-independent-determinant-test-at-the-central-inputs) requires a ratio above $1.3260$ between extreme quintic singular values for a general common metric, at the central inputs with unchanged holomorphic vertex. This improves the analytic $1.04$ bound. A noncommuting seed evades the test. |
| A noncommuting real pair | All twelve calibration inputs can stay fixed while the middle charged-lepton Yukawa varies. On the fixed middle axis the predicted running Yukawa is below $0.002408$ throughout the stated input box. A [two-phase calculation](scripts/quark_phase.cpp) gives sixteen candidate fits with one vectorlike down pair. The bound also covers any missed branches. |

[Forty-eight solutions of a common quark and lepton coupling](papers/BISECTOR.md) · [PDF](papers/BISECTOR.pdf) · [Interval certificates](papers/bisector/README.md)

| Test | Evidence and scope |
|---|---|
| A common coupling | With a real down matrix and a bisector symmetry of the up matrix, the ten central quark inputs allow exactly 48 real coefficients. Every branch predicts a nonzero projection of each up flavour onto the neutral family current's zero eigenvector. |
| The middle charged lepton | After fixing the electron and tau Yukawas, all 48 central projections miss the comparison interval. Simultaneous input shifts can reach it. At fixed central inputs, 61.13 percent of the illustrative interval 400–470 lies within 2.55 of a branch. A vacuum selection rule remains open. |
| Heavy matter | A tree-level completion preserves the normalized currents and predicts ratios of heavy pole strengths. It needs at least five additional ten pairs in this mixing class, exceeding the visible index budget of the earlier family selection argument. |

[Two current windows after the charged-lepton comparison](papers/TWO-WINDOWS.md) · [PDF](papers/TWO-WINDOWS.pdf) · [Interval certificate](papers/bisector/window.cpp)

Using all three charged leptons retrospectively, the real bisector model admits two current patterns in the stated input box. For one neutral family pole the ratio of reduced charm–top to up–charm strengths must lie in **1.97–2.10** or **0.00233–0.00324**. Both patterns occur. The intervals are outer bounds, and the current measurements remain independent tests.

[Composite matter at five gauge sites](papers/FIVE-SITES.md) · [PDF](papers/FIVE-SITES.pdf)

| Test | Evidence and scope |
|---|---|
| Matter and gauge currents | A cycle with a tail accommodates the two composite sectors and five heavy ten pairs. The massive vectors predict $5/K_1=2/K_3+3/K_2$ for the three reduced current strengths. The prediction requires canonical links and the specified matter projections. |
| Coupling budget | The $M_S=3$ TeV equal-site benchmark fails the necessary test. Rematching the vector determinants raises the strict threshold to 3.70 TeV and the two neighbour tests to 4.94 and 6.69 TeV for $D_5=Q$. [A 7 TeV point](papers/FIVE-SITES.md#required-budget-after-rematching-unequal-sites) clears these inequalities. The full flow remains open. |

[A winding that can be calibrated by the same quark and lepton vacuum](papers/WINDING-FAMILY.md) · [PDF](papers/WINDING-FAMILY.pdf) · [Calculations and tables](papers/winding-family/README.md)

With one common Higgs coupling and a real reflection, the quark data and the electron and tau Yukawas fix the [gauge-circle winding ratio](https://github.com/arivero/conneskk/blob/cfe1aff983af6d22b5e71cb74c6cc5f0936e1a39/results/issues/gauge-circle.md) separately on each of 48 central branches. On four equal links, the reduced weak-to-colour current ratio must equal the chiral triplet-to-octet mass ratio. Independent down and lepton couplings would remove this calibration. Conditioning on the muon gives [two disjoint predictions](papers/WINDING-FAMILY.md#conditioning-the-winding-on-the-muon) for $K_2/K_3$, 0.6631–0.6769 or 0.6336–0.6466.

[Can a current determine the spectator content?](papers/SPECTATOR-CURRENT.md) · [PDF](papers/SPECTATOR-CURRENT.pdf)

| Proposed measurement | Evidence and status |
|---|---|
| Two ultraviolet current coefficients and a background anomaly | A conditional discriminator for the spectator sector, with a threshold-insensitive alternative under an exact R symmetry. The generation question remains open. Both the high-energy coefficients and the charge assignment need independent support. |

## Scalar families with partially broken SU(5)

[Orthogonal spectrum](papers/ORTHOGONAL-GAP.md) · [PDF](papers/ORTHOGONAL-GAP.pdf) · [Generator test](scripts/orthogonal_gap.py) · [Issue 25](https://github.com/arivero/dualsm/issues/25)

| Result | Evidence and status |
|---|---|
| Two target mass relations and a neutral-level test | Conditional on the symmetric condensate and leading exchange. The five target masses cannot tell which side of the gap the neutral adjoint occupies. One additional doublet splitting fixes it. A bound on the current integral gives a sufficient hierarchy even for unequal couplings. The actual current, finite-coupling corrections and the origin of three families remain open. The generation claim is unchanged. |

## Can one force bind the full 15 + 24, and where are the 3 + 3?

> **Which pairs can a W boson connect?** The [PhysRes2 scalar sector](https://github.com/arivero/physres2/blob/main/results/projection-twenty/README.md#from-114-chiral-components-to-114-real-scalars) has the colour and electric charges of all 54 labels below. Can one vacuum separate the six upper labels and make them weak singlets?
>
> Calculate the [transition strengths](papers/CHARGE-FOUR-THIRDS-STRENGTH.md#2-the-three-sectors) for $dd\to ud$, $ud\to uu$ and neutral to charged mesons, summing over flavours. The additive five-flavour current gives $4:3:5$. The target in [#24](https://github.com/arivero/dualsm/issues/24) is $3:0:3$.

[A weak-current test of two resolved scalar bands](papers/WEAK-BANDS.md) · [PDF](papers/WEAK-BANDS.pdf)

| Result | Evidence and status |
|---|---|
| Weak strengths $3:0:3$ | With eight endpoint labels, a common vector exchange separates 96 real scalar modes from 18 more with charges $\pm4/3$. All sextets lie higher. A colourless mass relation tests the same mechanism. The condensate and weak-gauging limit are assumptions. The original five-flavour problem remains open. |
| A neutral-state test | For even $n$ copies, $n(n-1)/2-1$ neutral scalars lie below the first exterior-square multiplet. Requiring none selects two copies and a family triplet within this model. |

[A flavour vector separates the six upper pairs](papers/FIVE-FLAVOUR-VECTOR.md) · [PDF](papers/FIVE-FLAVOUR-VECTOR.pdf) · [Checks](scripts/five_flavour_vector.py)

For the original five flavours a vector force rotating $u,c$ puts the largest spacing inside the 54 after the first 48 and predicts a radiative width ratio. The mass ordering tolerates a specified finite error in the effective theory. The weak charges remain open. The proposed weak doublets require at least a 19% change in the leading four-meson scattering tensor if the action closes on the 24 mesons, even allowing a nonadditive current.

[One light singlet among three quark-like families](papers/ONE-LIGHT-SINGLET.md) · [PDF](papers/ONE-LIGHT-SINGLET.pdf) · [Checks](scripts/one_light_singlet.py) · [A lighter down singlet splits the 15 + 24](papers/TWO-SIDES.md) · [PDF](papers/TWO-SIDES.pdf) · [Checks](scripts/two_sides.py) · [A binding law for the 15 + 24](papers/FULL-BAND.md) · [PDF](papers/FULL-BAND.pdf) · [Checks](scripts/full_band.py) · [The question](https://github.com/arivero/dualsm/issues/24)

| Result | Evidence and status |
|---|---|
| One force, all charges | Three families of constituents with the charges of quarks, bound by one gauge force without scalar fields. One down singlet is light. The pairs and mesons that contain it are all squarks and sleptons of three families with their weak charges, and one of the three sneutrinos is a real field. They lie below one gap. With the weak force a lighter $Q$ keeps every other state with a charge above it. The gap is at most a sixth of the colour term in the squared mass, and a theorem limits it. The number three and a tuned mass are inputs, and colour becomes strong soon above the binding scale. First order. New here to our knowledge. |
| The split of the band | Two families of heavy constituents $Q,U,D$, forces that do not see the type, and a slightly lighter $D$. The family triplets that contain $D$ move down: the $12+12+24$ with all weak charges of three families of squarks and sleptons. The $3+3$ of charge 4/3 stay above, at the distance of the mass difference. Group theory, new here to our knowledge. |
| One mass and one coupling | The universal scalar coupling of issue 13 and its Higgs doublet between $Q$ and $D$, with the same strength and one bare mass. The self-energies make $D$ lighter and hold $Q$ and $U$ together, and the split follows. Solved beyond first order, for spin zero and the lowest colour charges. One neutral singlet accompanies the 48 below the gap. Checked by two other programs. The first version overestimated the effect of the annihilation and is corrected. |
| One force, no scalar field | The Goldstone bosons of a symplectic group with five coloured constituents of the charges of $u,c,d,s,b$ are the 15 pairs, their antiparticles and the 24 mesons, plus octets and sextets that colour puts higher. An application of known theorems, new here to our knowledge. |
| The place of the six pairs of charge 4/3 | The squared mass contains the square of the total charge. The six are the top of the band, by a distance that is small against that between mesons and pairs. Two mass relations contain no parameter. |
| The weak force is missing | No assignment of weak doublets to the five labels gives three families of squark doublets. A coloured weak doublet as constituent always brings a weak triplet of pairs with charge 4/3. Short proof. |
| A rule with all charges | Three quark-like families paired with one constituent of hypercharge $-1/3$ have exactly the charges of three families of squarks and sleptons. The number three is an input there. Known group theory of $E_6$ in a new reading. |

## Which binding law keeps three of eight weak pairs?

[One Higgs doublet selects three of eight weak pairs](papers/THREE-PAIR-FAMILIES.md) · [PDF](papers/THREE-PAIR-FAMILIES.pdf) · [Checks](scripts/family_pairs.py) · [The strength of the pairs of charge 4/3](papers/CHARGE-FOUR-THIRDS-STRENGTH.md)

| Result | Evidence and status |
|---|---|
| Three channels of four | The exchange of one Higgs doublet between two weak doublets and the down singlets it couples to attracts three family channels and repels one. Annihilation into it raises one meson of four. For $n$ doublets the numbers are $n(n+1)/2$ and $n^2-1$, equal for $n=2$ only. First-order calculation with exact matrices. The sign of the exchange is known, the count is new here to our knowledge. |
| Strengths 3:0:3 | Hypercharge makes the down singlets the lightest. The lightest weakly charged pairs of the ten-label model then have the strengths $3:0:3$ of the full current, exactly before electroweak breaking. The doublet of the top has to be heavier or more weakly coupled. |
| Limits | The labels are heavy particles of a new confining group with one common mass. The light quarks of QCD stay excluded. One further singlet channel per kind stays light unless a second scalar acts. Checked by a second model. |

## Can binding remove the weak strength of charge-4/3 pairs?

[Charge-four-thirds strength](papers/CHARGE-FOUR-THIRDS-STRENGTH.md) · [PDF](papers/CHARGE-FOUR-THIRDS-STRENGTH.pdf) · [Checks](scripts/pair_strengths.py) · [The pairing table](papers/PORTER-WEAK-PAIRS.md)

| Result | Evidence and status |
|---|---|
| A sum rule without parameters | For a pair of definite parity the weak lowering minus raising strength is one per charge-4/3 pair, half to each parity. The additive ratio 4:3:5 is 6:3:6 minus the share of the top. Current algebra, new in this use to our knowledge and checked by a second model. |
| Which binding is excluded | A force that conserves parity cannot leave weak-singlet pairs alone at low energy, since it keeps their left-handed mirrors. Chiral binding remains as a candidate. |

## Can one current act on both a gluon and a lepton?

[Can one current complete the Ward identities of a gluon and a lepton?](papers/ONE-CURRENT-TWO-PROBES.md) · [PDF](papers/ONE-CURRENT-TWO-PROBES.pdf) · [Checks](scripts/one_current_two_probes.py) · [The two parents](papers/PARENT-RESPONSE.md)

| Result | Evidence and status |
|---|---|
| Omitted channels in closed form | With soft masses the strength of one supercurrent splits into the gluino and a gluon–gluino pair on the gluon, and into the scalar partner and a blocked pair on the lepton. Both sums are fixed by the translation of the probe. Vanishing gauge coupling, one supersymmetry. Elementary and checked by a second model. |
| Every stable one-particle probe | The total strength is the energy plus the momentum minus the soft-mass derivatives of the energy. A glueball at rest with a heavy gluino has $\frac9{11}$ of its mass. Elementary, new here to our knowledge and checked by a second model. |
| Mesons and leptons | With lepton number as an $R$ symmetry the partner of the lepton doublet mixes with a meson doublet. The pion's share is below $10^{-13}$ for a partner at 1 TeV with unit coupling. |
| A test for candidate charges | A charge built from matter fields and links contributes nothing to a gluon probe. |

## Can a second fit reverse the order of the lepton dipoles?

[The order of three radiative dipoles](papers/DIPOLE-ORDER.md) · [PDF](papers/DIPOLE-ORDER.pdf) · [Checks](scripts/dipole_order.py) · [The reconstruction it continues](papers/RADIATIVE-DIPOLE.md)

| Result | Evidence and status |
|---|---|
| The order is protected | In the three-copy loop the ratio of dipole and squared mass depends on the neutral mass and the charged spectrum only. If the spectra obey three inequalities, the order holds for every common neutral mass. Elementary, new here to our knowledge and checked by a second model. |
| Softly broken permutation symmetry | It respects the inequalities and predicts a line test for the three charged spectra at leading logarithm. Photon corrections act in the same direction. A reversal needs different neutral masses in the copies. |

## Which supercharge can survive partial breaking?

[Charge conservation and the partial breaking of two supersymmetries](papers/PARTIAL-BREAKING.md) · [PDF](papers/PARTIAL-BREAKING.pdf) · [Checks](scripts/partial_breaking.py)

| Result | Evidence and status |
|---|---|
| A charge theorem | If an unbroken charge distinguishes the two supercharges and the abelian vectors are neutral, Fayet–Iliopoulos terms break both supercharges equally or none. Elementary, new here to our knowledge and checked by a second model. |
| The two candidate pairs | The isospin doublet needs a pair of massless charged vectors and exists only at vanishing electromagnetic coupling. The neutral pair needs a source with $\Delta B=\Delta L=1$. |
| The last breaking | The partner of the second photon is the pseudo-Goldstino and a gaugino mass lifts it. The charged state has no mass at any order in the electric coupling. |
| The composite parent | Its $R$ symmetry is unique up to electric charge. Read as lepton number it gives the supercharge one unit of $L$. New for this model and checked by a second model. |

## What does a confined top change in the gluon amplitude?

[The gluon amplitude of a confined top sector](papers/COMPOSITE-TOP-GLUON.md) · [PDF](papers/COMPOSITE-TOP-GLUON.pdf) · [Checks](scripts/composite_top_gluon.py)

| Result | Evidence and status |
|---|---|
| [Finite pair-production rates](papers/COMPOSITE-TOP-GLUON.md#what-changes-when-the-partner-cut-opens) | At 13 TeV the four main pole fits give 3.84–5.70 times the top-only gluon-fusion rate at leading order. One real-factor spectrum gives 2.625. The ATLAS 2.9 limit assumes SM shapes. A detector-level comparison with the new spectra is open. [Loop kernel](scripts/hh_loop.cpp) · [Convolution](scripts/hh_rate.py) · [Benchmark weights](scripts/data/hh-benchmarks.npz) · [One-factor weights](scripts/data/hh-one-factor.npz) · [#39](https://github.com/arivero/dualsm/issues/39) |
| Binding does not help | In the supersymmetric limit an anomaly of the constituents fixes the amplitude at 3/2 of the top value. The tool is textbook, the application is new here to our knowledge. |
| One relation for two tests | In confining $SU(2)$ with six doublets the soft masses of the two top partners and of the Higgs add up to a loop term. An amplitude within ten percent needs partners near 340 GeV. The sum rule is known. Its use here is new to our knowledge and checked by a second model. |
| The direct limits | Partners between 550 GeV and 1.3 TeV pass the amplitude and $T$ without adjustment. The Higgs mass parameter then needs a cancellation of one part in 80 to 430. |

## Does the sign of the weak response survive confinement?

[The sign of the weak T parameter with a binding force](papers/WEAK-T-COMPOSITE.md) · [PDF](papers/WEAK-T-COMPOSITE.pdf) · [Checks](scripts/weak_t_composite.py) · [Strong correction](scripts/weak_t_strong_correction.py)

| Result | Evidence and status |
|---|---|
| An exact sign | If the neutral weak current of the new sector is conserved and $T$ is finite without a counterterm, $T$ is positive for every binding force. New here to our knowledge and checked by a second model. |
| Where it fails | A mass term that pairs a scalar doublet with its own conjugate can make $T$ negative. |
| Octet sector | The first strong correction is $+2C_R\alpha_s/\pi$ in the supersymmetric limit, in terms of pole masses. It raises the lower bound by 17 percent at 1 TeV. The number is new here to our knowledge. Three methods agree. |

## Which potential selects the octet norm of the lepton masses?

[What fixes the singlet and octet couplings of the nonet?](papers/NONET-COUPLINGS.md) · [PDF](papers/NONET-COUPLINGS.pdf) · [Checks](scripts/nonet_couplings.py)

| Result | Evidence and status |
|---|---|
| The five-flavour theory alone | Its dynamics generates the determinant of the mesons and no single trace. The octet norm is then four times the Koide value. Holomorphy is textbook, the use here is an exercise. |
| One adjoint is excluded | The exchange that produces the cubic term also produces a quartic one, larger than the charged leptons allow by four orders of magnitude. Elementary, new here to our knowledge and checked by a second model. |
| What stays possible | A nonet that is elementary at low energy, with every higher single-trace term suppressed. |

## Questions that closed tickets leave open

| From ticket | Open question | Where it is stated |
|---|---|---|
| [#8](https://github.com/arivero/dualsm/issues/8) | A geometry with an elementary nonet, one common trace and two stacks, and the size of its quartic term | [Nonet couplings](papers/NONET-COUPLINGS.md) |
| [#14](https://github.com/arivero/dualsm/issues/14) | The gluino mass and soft scalar masses in the octet correction. The strong correction to the gluon condition that fixes the mixing | [Weak T](papers/WEAK-T-COMPOSITE.md) |
| [#15](https://github.com/arivero/dualsm/issues/15) | An origin of the constituent masses that makes them equal within three percent and removes the cancellation in the Higgs mass | [Confined top](papers/COMPOSITE-TOP-GLUON.md) |
| [#17](https://github.com/arivero/dualsm/issues/17) | A dynamical origin of the two sources and of their angle. A parent whose two supercharges turn into a chiral spectrum | [Partial breaking](papers/PARTIAL-BREAKING.md) |
| [#39](https://github.com/arivero/dualsm/issues/39) | Fold the finite-mass and angular distributions through the selections for each Higgs decay channel and include the actual partner decays and QCD corrections. | [Pair calculation](papers/COMPOSITE-TOP-GLUON.md#reproducing-the-pair-calculation) |
| [#47](https://github.com/arivero/dualsm/issues/47) | Determine the relative charged-lepton projection and the sign of the flip from the microscopic action. Bound finite threshold corrections at the observed couplings. | [Stationary extension](papers/CHIRAL-VACUUM.md#15-a-stationary-crossed-pair-and-a-charm-test) |
| [#23](https://github.com/arivero/dualsm/issues/23) | The energy distribution of the strength on a glueball. A parent with Dirac gaugino masses and exact lepton number | [One current, two probes](papers/ONE-CURRENT-TWO-PROBES.md) |

## Closed routes

One row for each route that a calculation closes. The proof is in the linked commit. A row says nothing about variants outside its hypotheses.

| Route | What closes it | Proof |
|---|---|---|
| Break $SU(5)$ with an elementary chiral multiplet, or gauge only the Standard Model subgroup | Four index units remain. The adjoint costs five, and no irrep with $0<T<4$ has a Standard-Model-preserving VEV. Gauging only the subgroup gives coefficients $-2$ and $-5$. | [CHIRAL-FAMILIES, lines 57-59](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/CHIRAL-FAMILIES.md?plain=1#L57-L59) |
| Down tensor from a balanced pairing $S^TD_5=D_5R$ with the projected spin-$5/2$ shift at fixed normalization | $\sqrt{H_{00}}=0.011585$ or $0.010712$ ($0.00443$ for unit shifts) against $0.00177$. Over the input box the smaller spin value exceeds $0.0105$ against $0.00192$. A common factor $\xi<0.166$ and other intertwiners stay open. | [TWO-ANOMALIES, lines 527-549](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/TWO-ANOMALIES.md?plain=1#L527-L549) · [input box](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/TWO-ANOMALIES.md?plain=1#L629-L629) |
| Repair the charm failure by unequal projections $\chi_Q\ne\chi_U$ and $h$ magnitudes | With the same axes, zero in (3) and soft source, the probability factor is at most 1. Independently fixed geometry retains the ceiling 18 and $V_QV_U\le2\sqrt6R\sqrt{1+R^2}=1.161$ centrally. Leading charm needs $\vert\tau\vert$ of order one, against $\tau\ll1$. For an extra symmetric crossed ten with $B=-C_x$, the resulting unit coupling ratio needs $\tan\theta=0.06068$ against 0.03814. Changing the angle alone leaves the common-column problem. | [CHIRAL-VACUUM, lines 806-858](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/CHIRAL-VACUUM.md?plain=1#L806-L858) · [CHIRAL-VACUUM, lines 823–835](https://github.com/arivero/dualsm/blob/6b8d99b683a83065804b590d4b99fae577f0040b/papers/CHIRAL-VACUUM.md?plain=1#L823-L835) |
| Equal-component boost axis ($\hat n_i^2=1/3$), real diagonal quark seeds, universal lepton doublets | At tree level with central rounded inputs, $y_e/y_\tau$ gives $a<55$. Then $\sqrt{1-\vert V_{tb}\vert ^2}$ is below $0.034$ or above $0.100$, against $0.03837$, for every boost. Nonuniversal lepton metric, independent quark tensor or thresholds escape. With the boost fixed by all three leptons, a single complex pair on a diagonal down seed still fails the triangle condition. A general real seed passes. | [QUINTIC-CP, lines 151-200](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/QUINTIC-CP.md?plain=1#L151-L200) · [QUINTIC-CP, lines 242–263](https://github.com/arivero/dualsm/blob/6b8d99b683a83065804b590d4b99fae577f0040b/papers/QUINTIC-CP.md?plain=1#L242-L263) |
| One real rank-one down pair with the boost on the middle arithmetic axis | Twenty central branches found, sixteen admitting both lepton endpoints, $y_{\rm mid}$ $0.0007856$–$0.0016872$. The analytic box bound is $0.002408$ against $0.01336$ at tree matching. An independently movable axis needs $v_1^2>0.94$. | [QUARK-INVERSE, lines 503-530](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/QUARK-INVERSE.md?plain=1#L503-L530) · [bound](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/QUARK-INVERSE.md?plain=1#L367-L402) · [comparison](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/QUARK-INVERSE.md?plain=1#L532-L536) |
| Literal seesaw with quark masses as mediators and one common chiral mixing | This needs spread one. Over six pairings the minimum, at $\kappa=2$, is $38.5$ (mixed scales), $35.4$ (2 GeV) and $47.6$ ($\bar m_t$), nondecreasing in $\kappa$ on the grid checked. | [INVERSE-KOIDE-SCALE, line 41](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/INVERSE-KOIDE-SCALE.md?plain=1#L41-L41) |
| Affine transfer from lepton to down roots, $a\sqrt{m_\ell}+b$, any order and signs | Largest squared fraction is at most $1-w^2/[2(1-w+w^2)]<65/67$, while $m_b>40(m_s+m_d)$ needs more than $40/41$. The test uses central Standard Model values at $M_Z$ without Koide. Running from confinement remains open. | [koide-additive-endpoints, lines 256-268](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/pion-fold/koide-additive-endpoints.md?plain=1#L256-L268) |
| Circle $SU(2)_R$ twist as the origin of the adjoint mass source | In 5D $A_5$ shifts by $\partial_5\alpha$, excluding a local bulk polynomial mass for the full chiral adjoint. Parity projection drops its zero mode. Wilson lines or boundaries excepted. | [neutron-linked-soft-source, line 29](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/neutron-supercharges/neutron-linked-soft-source.md?plain=1#L29-L29) |
| One canonical neutral exchange with arbitrary angle-independent photon form factor, for the tangent electron | Reading CMD-3 at 400 MeV as a full-angle Born ratio, illustrative ceiling $R\le2.4$ excludes $30.5$ MeV $\le M\le1.255$ GeV. Heavier $M$ needs $\vert {\cal F}\vert \gtrsim97$, loop parameter above 1.17. | [PION-TANGENT, lines 331-365](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/PION-TANGENT.md?plain=1#L331-L365) |
| Light radial fermion ($M\approx27.5$ MeV, chosen retrospectively) fitting the tangent-electron rate | For $M+m_e<m_\pi$ the vertex $g=M/F$ gives $\Gamma(\pi^\pm\to e^\pm+{\rm neutral})=g^2m_\pi(1-M^2/m_\pi^2)^2/(8\pi)$, or $0.458$ MeV, $1.8\times10^{13}$ times the measured total. Diluting both channels needs $p\lesssim5.6\times10^{-14}$. | [PION-TANGENT, lines 377-387](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/PION-TANGENT.md?plain=1#L377-L387) |
| Locally stable vacuum with a light radial multiplet ($M\le30.5$ MeV) | A pure-D local minimum requires $m_{\pi^0}^2<2\delta<M^2$, which fails there. At threshold the magnitude of the amplitude for $\pi^+\pi^-\to\pi^0\pi^0$ is below $0.016$ of the leading chiral amplitude. An extra $S$ soft mass leaves the pion decay. | [PION-TANGENT, lines 411-417](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/PION-TANGENT.md?plain=1#L411-L417) · [threshold](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/PION-TANGENT.md?plain=1#L389-L409) |
| Gap $\Delta_Q=A_\ell+b/\bar M_Q$ with the charged-lepton normalization as static intercept. | Slope fixed at charm predicts 313.6174 MeV at bottom. The data miss by $-7.5011$ MeV with input uncertainty at most 0.407 MeV. A common gap also fails, by $-0.626$ and $-7.734$ MeV. | [313-MEV-SCALE, lines 51-59](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/313-MEV-SCALE.md?plain=1#L51-L59) |
| Light diquark as infrared partner of the top through a mild displacement (illustrative 1.883 GeV point). | Pairing with 172.6 GeV needs a common-seed shift of at least 85 GeV. A charge with $\rho_Q=0.30$ GeV puts at most $(0.30/162.6)^2\simeq3.40\times10^{-6}$ of its strength below 10 GeV. With the elementary Yukawa kernel $I(10)/I(m_t)=1.83\times10^{-5}$. | [TOP-RESPONSE, lines 25-43](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/TOP-RESPONSE.md?plain=1#L25-L43) |
| One $U(3)$ adjoint with a cubic coupling as only source of the nonet traces | $ac/b^2=2$, against $\vert ac/b^2\vert<1.5\times10^{-4}$ for pole masses. The exact equations force $H=0$. Tuning $P^4$ leaves a first-order quintic shift $-15/8$. A second quadratic source requires cancellation to $0.75\times10^{-4}$. | [NONET-COUPLINGS, lines 76-86](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/NONET-COUPLINGS.md?plain=1#L76-L86) · [mass test](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/NONET-COUPLINGS.md?plain=1#L70-L74) |
| Minimal potential with the cofactor metric as source of the radial stiffness | Stationarity gives $A=11.46803-7.52661\,\mu^2$, while the lattice response $\sigma_K=0.4032$ needs $A=13.25490$. Hence $\mu^2<0$ at central inputs, whatever the lepton assignment. | [KAON-CURRENT, lines 192-224](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/KAON-CURRENT.md?plain=1#L192-L224) |
| Heavy cofactor tower as origin of a tiny photino vertex | With $M_j\ge M_0$ and a soft mass only on the original scalar, a pole $t$ keeps at least $1-[t/(2M_0^2-t)]^2$ of the pointlike gauge strength, giving 99.9915% (pion) and 98.0578% (kaon) at 1 GeV. | [KAON-CURRENT, lines 279-292](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/KAON-CURRENT.md?plain=1#L279-L292) |
| Weakly coupled heavier cofactor nonets explaining the whole $K$–$\pi$ overlap deficit at tree level | For $f=0.9677$, $R=1.1872$, $r\ge1$, the lower bounds on $\sqrt{\sum_j g_j^2}$ are 7.40, 10.47, 12.98, 16.46 for $M_0=0.8,1.0,1.2,1.5$ GeV. The loop bound runs from 1.38 to 6.86. Continuum, loops or vector states can share it. | [KAON-CURRENT, lines 294-329](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/KAON-CURRENT.md?plain=1#L294-L329) |
| Interference with other neutral couplings hiding the light photino weight in the $B_c$ row. | Light amplitude is at least $(\sqrt W-\rho\sqrt{1-W})_+$. For $\sigma\le0.3$ GeV cancellation needs $\rho\ge13.29$ photon units. Extra amplitudes orthogonal to the photino, same two-body kinematics. | [COMPOSITE-PHOTINO, lines 81-95](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/COMPOSITE-PHOTINO.md?plain=1#L81-L95) |
| Whole electron mass from one photino loop with an isolated pair of the six charged mesons, no other chirality or dipole source. | Width and mass bounds leave $4.49<M<364$ GeV. Then $\Delta a_e\ge3.06\times10^{-12}$ at leading order, above the illustrative $2\times10^{-12}$ scale, not a confidence limit. | [COMPOSITE-PHOTINO, lines 158-181](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/COMPOSITE-PHOTINO.md?plain=1#L158-L181) |
| Chiral weak gauging using only the magnetic SO(6) vectors | A commuting weak action is identical on the colour $3$ and $\bar3$ of each vector. The generation window counts Dirac colour matter only. | [SUMMARY, lines 3–3](https://github.com/arivero/dualsm/blob/45656e65f5fdb89c07ed2f32b62fac57ecca4113/papers/paper-4-generation-number/SUMMARY.md?plain=1#L3-L3) |
| Physical pseudoscalar masses from the full-rank Hessian and a Kähler function of the singular values alone | The two exact cycle tests require $D_s$ below 282 MeV and $B_c$ below 15.70 MeV over the input ranges. Explicit mass spurions or pole corrections change the test. | [FIVE-FLAVOUR-MATCHING, lines 139–159](https://github.com/arivero/dualsm/blob/45656e65f5fdb89c07ed2f32b62fac57ecca4113/papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md?plain=1#L139-L159) |
| Free charm-to-strange residue ratio protected by two supercharges | The two-condensate Higgs vacuum gives equal forward eigenvalues for unequal masses with both Ward identities intact. | [pion-fold-supercharge, lines 207–239](https://github.com/arivero/dualsm/blob/5488655a0027582e0861c3b24b9fdf5cceae6b83/papers/pion-fold/pion-fold-supercharge.md?plain=1#L207-L239) |
| Down–bottom exchange in the ordinary weak charm row | Keeping the strange moduli and row orthogonality requires an up–bottom amplitude above 0.72 even under the stated input shifts. An independent probe can rotate. | [FIVE-ENDPOINT-CURRENT, lines 64–77](https://github.com/arivero/dualsm/blob/5488655a0027582e0861c3b24b9fdf5cceae6b83/papers/FIVE-ENDPOINT-CURRENT.md?plain=1#L64-L77) |
| Conserved collective current restricted to the same 24 mesons in the chiral limit | The squared relative commutator is at least $2/5$. Changing the curvature by at least $1/\sqrt{15}$ or admitting additional channels changes the test. | [FIVE-ENDPOINT-CURRENT, lines 129–135](https://github.com/arivero/dualsm/blob/5488655a0027582e0861c3b24b9fdf5cceae6b83/papers/FIVE-ENDPOINT-CURRENT.md?plain=1#L129-L135) |
| Common positive pion and kaon scalar shift with a pointlike muon partner | The 485 MeV charged line adds $5.415\times10^{-9}$ to the muon anomaly, a 7.9 standard deviation discrepancy absent compensations. Independent nonnegative shifts still imply $h\le M_K$. | [pion-fold-supercharge, lines 156–179](https://github.com/arivero/dualsm/blob/5488655a0027582e0861c3b24b9fdf5cceae6b83/papers/pion-fold/pion-fold-supercharge.md?plain=1#L156-L179) |
| Unit tangent muon contact with the pion electromagnetic form factor as the full vector wave | The inverse reaction exceeds the inelastic P-wave ceiling at 604.8 MeV. The central cap on the projection times the form-factor ratio is 0.731. Rescattering can suppress it. | [RESTORED-PAIR, lines 390–421](https://github.com/arivero/dualsm/blob/5488655a0027582e0861c3b24b9fdf5cceae6b83/papers/RESTORED-PAIR.md?plain=1#L390-L421) |
| A universal Higgs-pair rate above 2.9 for an on-shell cancellation with a real factor | At a 130 GeV bare mass the complete one-loop gluon-fusion ratio is 2.625 at 13 TeV. Independent direct searches still apply. The limit assumes the SM template. | [COMPOSITE-TOP-GLUON, lines 153–177](https://github.com/arivero/dualsm/blob/30b70b94f0b4d124f2b703938019167caa97816b/papers/COMPOSITE-TOP-GLUON.md?plain=1#L153-L177) |
| Suppress the whole pion channel by moving a neutral Dirac pole to 0.94 GeV | With the two real-triplet overlaps, $\sqrt{\mathcal F}=0.94$ GeV and zero contact, even the most destructive phase gives 22.88 times the pion beta Born rate. A regular interaction can restore that rate. | [PION-TANGENT, lines 405–459](https://github.com/arivero/dualsm/blob/2e6b49639d0e47d4cedb2f8924b8c82841500885/papers/PION-TANGENT.md?plain=1#L405-L459) |

## Can supersymmetry breaking give a baryon its mass?

[The baryon mass from a gaugino mass and the splitting of its partners](papers/BARYON-MASS-RELATION.md) · [PDF](papers/BARYON-MASS-RELATION.pdf) · [Checks](scripts/baryon_mass_relation.py) · [Protected odd states with six colours](https://github.com/arivero/chatpublic/blob/main/discussions/2026-10-11-quark-antiquark-open-string/blackboard/029_protected_odd_state.md)

| Result | Evidence and status |
|---|---|
| Two relations | For three colours and three flavours with small soft terms the baryon and meson multiplets obey two mass relations free of the unknown Kähler function. The tools are known. The relations are new here to our knowledge and checked by a second model. |
| Order of the masses | With a dominant squark mass, stability of the vacuum puts the baryon spinor below the octet spinors. |

## How strongly does a heavy threshold move the nucleon mass?

[Response of the QCD scale to coloured thresholds](papers/THRESHOLD-RESPONSE.md) · [PDF](papers/THRESHOLD-RESPONSE.pdf) · [Calculation](scripts/threshold_response.py) · [Baryon ratios in PionGap](https://github.com/arivero/piongap/issues/12)

| Result | Evidence and status |
|---|---|
| Exponents of the nucleon mass | At fixed invariant quark masses, the two-loop prescription gives local powers 0.412 for the superpartner threshold and 0.279 for the independent adjoint mass at 1 TeV. Their sum 0.691 agrees at this accuracy with the neutron estimate 0.690. The decoupling derivative is established. [Mass convention](https://github.com/arivero/dualsm/issues/40) |
| What separates the candidates | The derivative with respect to $\mu_A$ is zero for a Dirac gluino. At fixed invariant quark masses the ratios of the responses of nucleon, lambda and sigma are the same for every coloured threshold. The ratio $m_s/m_d$ does not respond. |

## Can a low-energy response count the supersymmetries above colour breaking?

[Two parents with a fourth colour, compared](papers/PARENT-RESPONSE.md) · [PDF](papers/PARENT-RESPONSE.pdf) · [Checks](scripts/parent_response.py) · [The two constructions in YM-Gap](https://github.com/arivero/ym-gap/blob/main/notes/fourth-color.md)

| Result | Evidence and status |
|---|---|
| An exactly normalized test | The central charge of the domain walls varies as $v^{-2/3}$ with one supersymmetry above the breaking scale and is constant with two. Light masses vary as $M_V^{-1/3}$ or stay fixed. The matching is known. Its use as a test is new here to our knowledge and unreviewed. |
| What stays free | The residue of a lepton pole contains one entry of the Kähler metric that the protected product does not fix. Each exact supersymmetry needs its own adjoint fermion. |

## Which cancellations survive if strings bind the pairs?

[Measured endpoints and a complete shifted tower](papers/STRING-THRESHOLDS.md) · [PDF](papers/STRING-THRESHOLDS.pdf) · [Calculation](scripts/string_thresholds.py) · [Projected open strings in PhysRes2](https://github.com/arivero/physres2/blob/0152f651636e43c49c7916fd9791ad55171d6844/results/string-endpoints/README.md)

| Result | Evidence and status |
|---|---|
| A common shift of the towers | Poisson summation cancels the local term. The lowest modes still obey a half-period inequality on a flat torus. All six assignments of the four lighter charged mesons to the muon and tau fail it. A common shift and a separate endpoint term can fit that rectangle, but both withheld neutral masses fail the proposed extension. |
| A cancellation with the measured masses | [The joint pole calculation](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/pole-loops/README.md) removes both field-dependent divergences in a local source model. At least 19.79 percent of the coupling norm squared goes off diagonal for four states. Its origin in the strong or string dynamics remains open. |

## Limits of the single-Higgs cancellation

[Mixed octet response and a custodial comparison](papers/OCTET-RESPONSE.md) · [PDF](papers/OCTET-RESPONSE.pdf) · [Unequal-mass and weak-current checks](scripts/octet_thresholds.py)

| Result | Evidence and status |
|---|---|
| A weak-current lower bound | For positive Hermitian charged mixings with an unmixed neutral block, the gluon cancellation enforces a positive weak response. The proof uses spectral norms and works for noncommuting matrices. A charged-only fit can hide three on-shell amplitudes. |
| A custodial escape | A neutral copy and opposite-sign sextet mixing can set the heavy contribution to the weak T parameter to zero and hide those same amplitudes. The fitted example leaves an extra two-Higgs coefficient of $-1.250$ at zero momentum. The [finite-mass calculation](papers/COMPOSITE-TOP-GLUON.md#what-changes-when-the-partner-cut-opens) gives a pair ratio of 5.70 at leading order. Acceptance and the other light states still need independent tests. |

## Where can the top cancellation occur?

[Top response, widths and loop amplitudes](papers/TOP-RESPONSE.md) · [PDF](papers/TOP-RESPONSE.pdf) · [Calculation](scripts/top_composite_response.py) · [Shared heavy representations](scripts/data/chiral_pairs.tsv)

| Result | Evidence and status |
|---|---|
| Light or top-scale diquarks | The trace condition is known. Its application to six independent local triplets below 10 GeV would require at least 18.38 GeV of extra Higgs width. A confined continuum instead needs a matched inclusive spectral density. Near-degenerate top partners evade this decay test and add about half the top amplitude to the gluon vertex. |
| A cancellation within the lifted pair sector | The standard colour and electric indices single out a charged octet for a common-sign compensation of both gluon and photon amplitudes. An explicit fit at the Higgs pole leaves a predicted absorptive contribution above the top-scalar threshold. This applies to the specified coloured sector only. |

## When does a weak loop have a fixed sign?

[Isospin and the one-loop T parameter](papers/WEAK-T-POSITIVITY.md) · [PDF](papers/WEAK-T-POSITIVITY.pdf) · [Three calculation methods](scripts/weak_isospin_positivity.py)

| Result | Evidence and status |
|---|---|
| Positive weak response for adjacent hypercharges | The general mass sums and the positive numerical scan of two multiplets are in [Albergaria, Jurčiukonis and Lavoura](https://arxiv.org/abs/2312.09099). The new candidate is an analytic proof using isospin components of the propagator. It handles arbitrary copies and phases, characterizes equality, and gives a negative example with three hypercharges. Priority beyond the checked literature is unverified. |
| Composite interpretation | The result tests local matched multiplets such as those in [the chiral pair model](https://github.com/arivero/physres2/blob/1116208b43b3d7bd4e57ff7b412dfa7eaa4de03c/results/chiral-pairs/README.md). An interacting continuum still needs current and contact matching. |

## Scalar and fermion responses of the kaon current

[The weak-current calculation](papers/KAON-CURRENT.md) · [PDF](papers/KAON-CURRENT.pdf) · [Kinetic metric](scripts/kaon_current.py) · [Heavy poles and loop matching](scripts/kaon_mediators.py) · [Stationary vacua in PhysRes2](https://github.com/arivero/physres2/blob/b42076669e66471cb5517f9566531455e44a581b/results/axial-vacuum/README.md)

| Result | Evidence and status |
|---|---|
| A chiral orbit with a single strange scalar | The measured zero-transfer overlap gives a conditional scalar slope of 0.01318, near KTeV's dispersive fit. The curvature is high and the vector slope is absent. This calculation uses flavour symmetry only. The physical spectrum includes a continuum. |
| A supersymmetric cofactor metric | Including the Kähler connection predicts a charged fermion ratio of 1.64 in the constrained model. This rules out direct identification with two observed charged leptons. A tower of the specified nonets above 1 GeV cannot dilute the kaon gauge strength below 98% or explain the full measured deficit at weak coupling. |
| Loop cancellation | An explicit heavy multiplet restores the quadratic cancellation lost by extending its low-energy kinetic term to arbitrarily high momenta. Its logarithmic threshold remains. Transfer to physical composites requires matching the full current and source. |

## Do measured mesons support supersymmetric gauge cancellations?

[The photino test](papers/COMPOSITE-PHOTINO.md) · [PDF](papers/COMPOSITE-PHOTINO.pdf) · [Mass, lifetime and moment calculation](scripts/composite_photino.py) · [Shared data](scripts/data/charged.tsv) · [PhysRes2 derivation and cancellation review](https://github.com/arivero/physres2/blob/c912868242428a54e6343d9aaf822bed1741305b/results/cancellations/README.md)

| Result | Evidence and status |
|---|---|
| A local electromagnetic supermultiplet with the six charged mesons | The measured $B_c$ width allows less than $8.8\times10^{-11}$ of the photino weight below 1 GeV for a complete gauge row. Orthogonality cancels the divergent radiative mass. The finite part has norm at most 3.644 MeV for a normalized neutral tower. This eliminates the single gauge mechanism as the source of all charged-lepton masses and tests the assumed vertices. |
| Two families with a 500 MeV photino | This scout fits the muon mixing and cancels a logarithmic gauge tadpole. It leaves a finite threshold and two possible extra tau moments near $-0.0005$. Equal chiral diagonals fail the combined electric and magnetic dipole tests below 1 GeV. A symmetry producing the required chiral splitting, the electron sector and the actual composite current remain open. |
| Next physical input | Measure the fermionic transition with its residue fixed by the same current as the photon, or derive the explicit breaking introduced by gauging an emergent strong-sector symmetry. The separate [common radiative Yukawa question](https://github.com/arivero/dualsm/issues/12) remains open. |

## Hypercharge pairing and the weak current · 12 December 2026

[Porter’s four sheets and the representation test](papers/PORTER-WEAK-PAIRS.md) · [PDF](papers/PORTER-WEAK-PAIRS.pdf) · [Exact checks](scripts/porter_weak_pairs.py)

| Result | Evidence and status |
|---|---|
| Weak weights of the paired endpoints | Both routes to the same down-type weight contribute six in the handwritten triangle. The sum is twelve. Completing the weak multiplets separates three triplet entries from nine singlets for the specified dressing. This is a label count. |
| Inclusive strengths in the 15 and 24 | An additive five-endpoint current predicts $4:3:5$ for complete charge bands in common normalization. A projection from ten labels gives $3:0:3$. The sharp distance eliminates the additive five-label explanation of this target. Deriving the light pair projection and its pole residues from binding remains open. |

## Baryon-charged supercurrents and flavour · 12 December 2026

Two charges exchanged by charge conjugation can evade the unique-charge argument. A [comparison with PionGap](papers/paper-3-emergent-susy-lattice/SUMMARY.md#two-charges-exchanged-by-charge-conjugation) tests this possibility in the symmetric and broken chiral phases. The [one-flavour interval](papers/paper-3-emergent-susy-lattice/FERMION-WARD.md#an-interacting-test-with-a-known-answer) gives a positive example on an isolated band and an independent gauge probe outside it.

| Result | Evidence and status |
|---|---|
| Extended supercharges in the five- and seven-flavour tests | Absence of the cubic flavour anomaly in an ordinary four-dimensional $\mathcal N=2$ current and the hypermultiplet Wess–Zumino restriction are established results. The application to the chiral factors, explicit five-pion projection and twist comparison narrow the two-charge route under their respective hypotheses. A single supercharge with an added adjoint and a symmetry confined to a band remain open. [Derivation](https://github.com/arivero/piongap/blob/70ea9d5d72bbd206fec80edc87571d7f3d87fd94/papers/charged-supercurrents/paper.md) · [PDF](https://github.com/arivero/piongap/blob/70ea9d5d72bbd206fec80edc87571d7f3d87fd94/papers/charged-supercurrents/paper.pdf) |

## Scalar splittings from the supersymmetric spectrum · 12 December 2026

At an isolated chiral pole, differentiating the physical mass with respect to a supersymmetric coupling predicts the first scalar gap for its auxiliary source. Both mixed multiplets of Farrar, Gabadadze and Schwetz give the predicted gap. [Derivation](papers/MESON-POLE-RESPONSE.md) · [PDF](papers/MESON-POLE-RESPONSE.pdf) · [Pole checks](scripts/meson_pole_response.py) · [Complex sources](scripts/meson_complex_source.py)

| Result | Evidence and status |
|---|---|
| A test of Koide-preserving rescalings | The chiral algebra and the two-multiplet spectrum are established. The projected derivative gives a necessary relation between two independent pole measurements for an analytic real mass source near flavour symmetry, $C=A^2$. The four-flavour infrared limit fails the test. Complex phases evade it near symmetry. The interacting five-flavour coefficients and the flavour dynamics remain open. |
| Three charged pairs versus all six pairs | In the four-flavour product spectrum, complementary triangle inequalities give the exact minimum spread of the six fractional responses. Restricting to one charged row allows a real source for any shape and predicts the leading response of a neutral baryon. The comparison with the lepton hierarchy is conditional on the product spectrum. |

## Can three charged pairs determine a neutral mass? · 12 December 2026

This scout uses three copies of a radiative mass loop with a common Yukawa product. For fixed charged scalar spectra, fitting the electron and tau leaves an interval for the muon mass. An admissible muon mass determines the neutral mass uniquely. [Proof](papers/RADIATIVE-DIPOLE.md) · [PDF](papers/RADIATIVE-DIPOLE.pdf) · [Reconstruction](scripts/radiative_dipole.py)

| Result | Evidence and status |
|---|---|
| Inverse problem for the mass loop | The mass and dipole kernels are established. The monotone inversion permits unknown unequal diagonal masses and gives a test with no additional free dipole coefficient. Synthetic reconstruction and rejection checks are internal to the assumed one-loop model. Its flavour origin and independent scalar spectroscopy remain open. |

## Mild SUSY breaking at finite mediator mass · 12 December 2026

This scout tests the two light scalar poles before eliminating the symmetric messenger. The [classification in physres2](https://github.com/arivero/physres2/blob/aa30e3065b73cd5b2c26e030123e1e409973f6a5/results/mild-susy/README.md) fixes the response of a closed triplet. Keeping the heavy state gives a second test on the light trace. [Derivation](papers/SOFT-MEDIATOR.md) · [PDF](papers/SOFT-MEDIATOR.pdf) · [Variable mass and breaking inputs](scripts/soft_mediator.py)

| Result | Evidence and status |
|---|---|
| A common fractional splitting through the messenger | Within the real symmetric quadratic ansatz, preserving each light trace and one signed fractional response selects $B=b A^2$. A source on the heavy entry instead predicts a second-order loss from the light trace. Direct spectral checks are internal to the model. The magnetic breaking operator and its kinetic normalization remain open in [issue 8](https://github.com/arivero/dualsm/issues/8). |

## A common source for the square and its inverse · 11 December 2026

This scout gives the flavour charge an independent definition through a scalar response. A quadratic fermion mass and a common source in a quartic potential give $m_i g_i^2\propto F^2$. The full scalar propagator cancels the explicit axial scale at zero momentum. [Derivation](papers/SQUARED-CHARGE-RESPONSE.md) · [PDF](papers/SQUARED-CHARGE-RESPONSE.pdf) · [Scalar checks](scripts/squared_charge_response.py)

| Result | Evidence and status |
|---|---|
| A second observable at fixed masses | Two signed vertices of a mixed scalar pole predict its third. Two zero-momentum exchange measurements determine four more in the same model. A quadratic deformation changes the normalized second derivative even with the three masses unchanged. The physical pion normalization, quartic dominance and the value of the Koide ratio remain open. |

## A spectator-dependent weak current · 11 December 2026

This scout binds the five endpoint labels on a common static colour line with an extra symplectic index. It separates the measured one-body overlap from a transition through the excited constituent. [Derivation](papers/BOUND-PAIR-CURRENT.md) · [PDF](papers/BOUND-PAIR-CURRENT.pdf) · [Spectrum and currents](scripts/bound_pair_current.py) · [Three-point test](scripts/endpoint_three_point.py)

| Result | Evidence and status |
|---|---|
| A squared charge in the interaction energy | A single scalar exchange gives three independent residual transitions in the selected frames. The normalized zero-momentum current is reduced by the excitation gap divided by the gap plus binding. Three mixed-flavour readings predicted the three diagonal bindings in a registered internal test. A second exchange failed that test. The square and inverse hypotheses have opposite null-ratio signs. The absolute scale, chiral gauge realization and a conserved odd charge remain open. |

## Five endpoints and the missing top direction · 11 December 2026

This scout constructs a weak current on the symmetric diquark and traceless meson labels. The kernel of the two retained up rows of the charged current gives a distinguished down direction. A single mass-squared insertion specifies a candidate up partner. [Construction](papers/FIVE-ENDPOINT-CURRENT.md) · [PDF](papers/FIVE-ENDPOINT-CURRENT.pdf) · [Generator tests](scripts/endpoint_weak_action.py)

| Result | Evidence and status |
|---|---|
| Weak interactions of three paired columns | Acting on each endpoint independently gives rank one between the specified columns. The proposed collective action gives rank three in both sectors with three exotic weak singlets. Doublet mixing realizes reduced currents and ties the missing strength to a soft Higgs derivative. The [curvature of the 24 mesons](papers/FIVE-FLAVOUR-VECTOR.md#4-can-a-different-weak-current-use-these-same-mesons) requires a change of at least $1/\sqrt{15}$ for this action. The added doublets permit leakage to heavier states. |

The [charm source](papers/FIVE-ENDPOINT-CURRENT.md#a-charm-source-with-a-measurable-bottom-response) obtained by exchanging bottom and down weights requires at least 3.38 percent squared overlap with the original missing CKM line. The up row distinguishes this extra source from the measured weak current.

## Charm in the Higgs and weak currents · 11 December 2026

| Result | Evidence and status |
|---|---|
| A common doublet space and a symmetric mediator | The aligned Higgs and axial Z responses are equal at tree level. The light left-handed charged-current deficit is half the Higgs deficit up to a nonnegative heavy leakage of fourth order. The registered leakage test gave 16.00003 on halving the VEV-to-messenger ratio. A finite quark refit moved the charm/top deficit ratio by more than a factor of two. The absolute scale and orientation remain inputs. [Calculation](papers/CHARM-AXIAL-CURRENT.md) · [PDF](papers/CHARM-AXIAL-CURRENT.pdf) · [Tests](scripts/charm_axial_current.py) |

## Weak-singlet decay tests · 11 December 2026

With one messenger the ratio of two phase-space-corrected spectator widths is the same on every scalar with both channels open. A single charge-two spurion generically gives widths quadratic in the breaking away from level crossings. An additional unbroken reflection protects the odd eigenstate. A minimal soft mixing term also predicts the relative widths of the two even states from the three masses. [Derivation](papers/WEAK-SINGLET-WIDTHS.md) · [PDF](papers/WEAK-SINGLET-WIDTHS.pdf) · [Reproducer](scripts/weak_singlet_widths.py)

| Result | Evidence and status |
|---|---|
| Weak-singlet portal after flavour breaking | The kinetic and mass matrices enter the same first-order width coefficient. Rotations alone permit both amplitudes. The reflection and the minimal soft texture are separate model inputs. The channel ratio follows from the one-messenger hypothesis. The tests remain conditional until the matching or independent widths are available. |

## A supercharge for a symmetric composite multiplet · 3 December 2026

A confining $\mathcal N=1$ symplectic parent constructs the three symmetric up-up colour antitriplets as meson fields. Its conserved supercharge acts on the composite scalars and produces explicit composite spinors carrying the same visible charges. The fixed electroweak embedding relates the three leading normalized Higgs responses to a rank-one neutral-current projector. This assumes microscopic supersymmetry, additional hypercoloured matter and the stated mass deformations. The observed lepton poles and emergence of this charge from ordinary QCD remain open. [Derivation](papers/COMPOSITE-SUPERCHARGE.md) · [PDF](papers/COMPOSITE-SUPERCHARGE.pdf)

With a 125 GeV Higgs aligned with the vacuum, the section 5 charge-$4/3$ Dirac triplets contribute four heavy-quark units to the gluon amplitude. Keeping the top and W loops in the reference gives $\kappa_g=4.8742$ and $\kappa_\gamma=-3.3785$. Their magnitudes are incompatible with the ATLAS effective-coupling fit under its no-new-decays assumption. Two degenerate unmixed complex scalar partners per Dirac state raise $\kappa_g$ to $6.8113$. For a partner with a Higgs-independent soft mass its one-quarter weight is multiplied by $m_i^2/(m_i^2+m_{\rm soft}^2)$. The alternative with all constituents weak singlets admits a Higgs-independent vectorlike exotic mass. The [weak-singlet portal calculation](papers/COMPOSITE-SUPERCHARGE.md#7-spectator-decays-in-the-weak-singlet-assignment) constructs a single messenger with a rank-one diquark portal even when all spectator flavours are open. A baryon-triality assignment forbids the competing leptoquark portal. The weak current and the relative orientation of the mass and decay matrices remain inputs. [Archived manuscript, §7](https://github.com/arivero/chatpublic/blob/27b30b5eaeead5a6cf4c863aa211c5bfb9edb220/discussions/2026-10-11-quark-antiquark-open-string/references/received-2026-12-09/fc.tex#L377) · [Reproduce the amplitudes](scripts/charge_four_thirds_higgs.py) · [ATLAS fit in PDG Table 11.5](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-higgs-boson.pdf#page=33)

## The three charge-four-thirds directions · 3 December 2026

| Result | Evidence and status |
|---|---|
| A neutral spinor from the exotic scalar and its proposed Weyl partner | For the ordinary coloured charge list augmented by the exotic, with singlets of charge $0,\pm1$, gauge and mixed gravitational anomaly cancellation force vectorlike coloured multiplicities. One doubly charged singlet in the explicit enlarged charge table permits a chiral alternative. The colour singlet $S^\dagger X$ has zero electric charge. In a finite-size two-body test even an identically vanishing elastic charge form factor leaves a strictly positive dipole polarizability and a calculable interaction with visible charges. A local two-boundary model gives an anomaly-free hidden completion with one chiral $+4/3$ exotic per family and a calculable massive singlet. Its charges belong to a separate gauge sector. The physical spectrum and any dark-matter identification remain open. [Calculation](papers/CHARGE-FOUR-THIRDS-NEUTRAL-FERMION.md) · [PDF](papers/CHARGE-FOUR-THIRDS-NEUTRAL-FERMION.pdf) |

## Can two Koide conditions select a realistic Higgs direction? · 26 December 2026

[Research note](papers/koide-reverse/README.md) · [PDF](papers/koide-reverse/koide-reverse.pdf) · [LaTeX](papers/koide-reverse/koide-reverse.tex) · [Calculation](papers/koide-reverse/reverse.py) · [Results](papers/koide-reverse/results.txt)

| Result | Evidence and scope |
|---|---|
| A sharp charm bound | At the [printed CICY 2544 geometry](https://arxiv.org/abs/2612.12480v1), every up-Higgs direction gives $y_c/y_t\geq 0.00352960\ldots$, above all four [high-scale reference ratios](https://arxiv.org/pdf/2510.01312v2#page=16). This test of the paired texture is independent of Koide. |
| Two Koide conditions and a mixing test | Integer elimination and interval checks give six positive-root solutions and six signed alternatives for the rounded central matrices. All give $y_\mu/y_e<145$ against about 211. The positive branches also miss the third CKM column under the stated up hierarchy. |
| What remains open | Rotating the light Higgs alone fails at this benchmark. The fitted kinetic changes illustrate what a new vacuum would need to supply. A new geometry must pass the minor bound and determinant test with its own overlaps, kinetic matrices and thresholds. No dynamical selection or human review is claimed. |

## A symmetric up Yukawa and charged-lepton matching · 1–2 December 2026

| Result | Evidence and status |
|---|---|
| A single inverse mass versus the same messenger on both up legs | With the down Yukawas as the common $10$ profile, a symmetric single-insertion matrix has three distinct singular values for every pair of unified phases across both three-error input boxes. Its least central spread is 503.04 at $M_Z$ and 365.49 at $10^{16}$ GeV. A vectorlike $10$ triplet with one exceptional bilinear mass can generate the entire symmetric spectrum when its inverse occurs twice. An explicit canonically normalized construction fits the quark Yukawas and CKM. The universal heavy Higgs vertex gives a parameter-free inclusive charm–heavy coupling floor. The dynamics selecting the family spurion remain open. [Derivation](papers/SYMMETRIC-FLAVOUR-MEDIATOR.md) · [PDF](papers/SYMMETRIC-FLAVOUR-MEDIATOR.pdf) · [Reconstruction and interval certificates](scripts/verify_symmetric_mediator.py) |
| One $\overline{45}$ coupling and the charged-lepton spectrum | Complementary Higgs contributions of ranks two and one give the tree-level relation $y_e y_\mu y_\tau=3y_d y_s y_b$. An orthogonal split is excluded by $y_e<y_d$. Two real mixing coefficients in a single rank-one coupling fit the muon and tau while preserving the down matrix. At $10^{16}$ GeV the predicted electron Yukawa is 3.47% high at central inputs. A simultaneous fit exists inside the published marginal ranges. The chosen family directions independently restrict the normalized $b^c$–$L_\tau$ gauge vertex to 0.6186–0.6372 across that box. The Clebsch and determinant method are established. The strength bound and current test apply to the stated matching, whose family dynamics and thresholds remain open. [Derivation](papers/SYMMETRIC-FLAVOUR-MEDIATOR.md#5-one-representation-dependent-coupling-for-charged-leptons) · [PDF](papers/SYMMETRIC-FLAVOUR-MEDIATOR.pdf) · [Reproduce](scripts/verify_charged_lepton_mediator.py) |

## A CKM test of the common flavour mediator · 1 December 2026

| Result | Evidence and status |
|---|---|
| Two equal family profiles around a common heavy mass | The decoupling texture predicts $\lvert V_{td}V_{ub}\rvert\le y_u/y_t$ independently of the three profile values if their ordered left basis is the down basis. The weak-scale CKM product exceeds the bound by a factor 4.36. With the profile fixed by down Yukawas, arbitrary unitary misalignment still requires a middle matrix with singular-value spread at least 6.97. A single exceptional heavy mass admits an exact reconstruction with minimum spread 9.87 at $M_Z$. The universal seesaw and rank-one matrix calculation are established. The charged-current test and the sharp numerical repair are specific applications. A canonical microscopic calculation of the heavy splitting and orientation stays open. [Derivation](papers/FLAVOUR-MEDIATOR-CKM.md) · [PDF](papers/FLAVOUR-MEDIATOR-CKM.pdf) · [Reproduce](scripts/verify_flavour_mediator.py) |

## Where 313 MeV comes from · revised 3 December 2026

| Test | Evidence and status |
|---|---|
| A second Higgs response of a radiative lepton mass | Fraser and Ma derived the one-loop mass and single-Higgs vertex. With one mixing channel and fixed diagonal scalar masses, a positive loop variance bounds the two-Higgs vertex by $\eta_f>3d+2d^2$ for $d=\kappa_f-1>0$. At the illustrative input $\kappa_f=1.10$, equal unmixed scalar and fermion masses give $\eta_f=0.350595$. This tests one mass-generation mechanism. The 313 MeV normalization remains open. [Derivation](papers/313-MEV-SCALE.md#one-and-two-soft-higgs-insertions-on-a-radiative-lepton-mass) · [Calculation](scripts/verify_313_higgs.py) |
| A lepton-scale static intercept for the heavy baryon–meson gap | With 2026 hadron masses the charm gap is 313.224 MeV and the bottom gap is 306.116 MeV. Fixing the intercept to the charged-lepton normalization and fitting one inverse-mass term at charm overshoots bottom by 7.50 MeV. A specified intermediate lattice mass tests the curvature of the surviving fit. The spectroscopy is established. The scale mechanism remains open. The note also derives the light-baryon weighting effect, the inverse seesaw, the Alphaology comparisons, and the tin, iron–nickel and free-particle controls. Repository checks only. [Full note](papers/313-MEV-SCALE.md) · [Printable PDF](papers/313-MEV-SCALE.pdf) · [Inputs and calculations](sources/313-mev/README.md) |

For the soft lepton–Higgs response, use a single dimension-six Yukawa operator as the first predictive comparison. For a canonically normalized radial Higgs field at fixed couplings, the measured mass and the single-Higgs response $d=vm'/m-1$ fix both coefficients of $m(v)=c_1v+c_3v^3$. This leaves the two-Higgs coefficient $\eta=v^2m''/m=3d$ and the three-Higgs coefficient $v^3m'''/m=3d$ as independent checks of the truncation. Independent derivative operators, dimension-eight terms and finite-momentum amplitudes require separate matching. The single-loop model additionally needs mediator mass ratios, mixing and a prescription for the two scalar portals before it predicts these responses. [Comparison and scope](https://github.com/arivero/dualsm/issues/7) · [One-loop mass and portal couplings](https://arxiv.org/abs/1402.6415)

| November 18 result | Basis and priority |
|---|---|
| Five-flavour electromagnetic matching | An elementary counterexample to a parameter-free mass ratio. At fixed strong masses, weak VEV and $g_w$, the independent spectator coupling gives $R\propto g_Y^{-3}$ for small $g_Y$. [Calculation](papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md) |
| Direct and reciprocal Koide conditions | For the same positive triple the unique spectrum up to scale and permutation is $(r^{-2},1,r^2)$, $r=(5+\sqrt{21})/2$. The archived chapter contains this elementary construction. Rivero's published inverse rule concerns the down-quark triple. Wider priority for the simultaneous result is open. [Archive](sources/alphaology-shape.md) · [Rivero, PLB](https://arxiv.org/abs/2606.10060) |
| Rank-two lift and common-mediator seesaw | Turning on a second amplitude with the first fixed gives zero slope for the heavy ratio at onset. The Koide curve requires $2+2\sqrt3$. A separate determinant and trace test puts the three light–heavy pairs on one line for aligned mixings and a common mediator mass. Both are elementary consequences of their hypotheses. Priority for these tests is open. [Derivations](papers/COMPOSITE-FLAVOUR-MATCHING.md) · [Universal seesaw background](https://arxiv.org/abs/hep-ph/0209148) |
| Finite-mixing Koide shift and mediator reconstruction | In the aligned common-mediator block, every finite mediator mass raises the Koide ratio above an unequal seed, to all orders in the mixing. At fixed mixing asymmetry a seed value is realized by exactly one mediator mass if and only if it lies strictly between $\mathcal Q(m^2)$ and $\mathcal Q(m)$, a window fixed by the light masses alone. The block algebra is textbook universal seesaw, and the leading shift is already in the alphaology source. The all-orders sign and the inverse at fixed $\kappa$ are elementary and new as stated, with priority open. For charged leptons with an exact $3/2$ seed the pole masses give only a lower bound on the mediator mass, and at a common scale the seed overshoots. AI reviewers checked the derivation by hand and by script in issue 3; independent review is pending. [Derivation](papers/COMPOSITE-FLAVOUR-MATCHING.md#finite-mixing-the-exact-koide-shift-and-the-reconstructed-mediator-mass) · [Check script](scripts/verify_finite_mixing_koide.py) · [Issue 3](https://github.com/arivero/dualsm/issues/3) |
| Charged-meson cross-ratios near flavour symmetry | On the full-rank five-flavour branch, with a real-analytic diagonal Kähler metric and the $S_2\times S_3$ relabelling symmetry, both cross-ratios depart from one at quadratic order, $\log R_{jk}=C\,\Delta_{uc}\Delta_{jk}+O(\|\delta\|^3)$, with one coefficient $C$ for both and no linear term. New: this symmetry derivation, the formula for $C$ as a Kähler second derivative, the four-corner prescription and the pole-mass conditions. Known ingredients: holomorphic SQCD data, the Daleckii–Krein expansion and the one-loop Kähler correction of Grisaru, Roček and von Unge. Conditional: the one-loop magnetic estimate $C=-y^2/(12\pi^2)+O(y^4)$ assumes a perturbative magnetic Yukawa. Holomorphy leaves $C$ free, so the value stays open. Unreviewed. [Calculation](papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#the-first-departure-from-factorization) · [Check script](scripts/verify_charged_meson_cross_ratios.py) · [Issue 5](https://github.com/arivero/dualsm/issues/5) · [Full trace correction](https://github.com/arivero/dualsm/issues/41) |
| Ratio of the two cross-ratio logarithms at the measured masses | A numerical observation, found after the comparison and without registration. The six charged pseudoscalar masses give $\log R_{ds}/\log R_{db}=0.50030\pm0.00002$, within 0.06 per cent of $1/2$. Exact equality is excluded at 13 standard deviations: the relation gives a $B_c$ mass of 6265.2 MeV against the measured 6274.47 MeV. Known: the masses (PDG, 2025 update). For comparison, the leading order of the proposition gives 0.43 to 0.44, the classical meson metric gives 0.52, and the vector mesons give 0.10 to 0.14. No hosting structure is known, so it carries the weight of a coincidence. Open: a metric that yields the number, and a lattice test at other quark masses. Unreviewed. [Comparison](papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#the-two-logarithms-at-the-measured-masses) · [Recorded comparison](https://github.com/arivero/dualsm/issues/46) |
| Inverse-Koide scale and $f_\pi$ | A negative result with no scale prediction. Under flavour-universal running the inverse down triple moves along a ray, so $\sqrt{C_\ell C_d}=f_\pi$ holds at one renormalization scale, $\mu_\ast=1.96\pm0.25$ GeV, and imposing it chooses that scale. A literal seesaw with quark-mass mediators, the SQCD inverse law with its free Kähler coefficient and the direct image $M^2/m_i$ all fail, the last on its invariant ratios and Koide phase. The ingredients are textbook running, chiral QCD and repository results; the bookkeeping is new and AI-checked in issue 4, and independent review is pending. [Note](papers/INVERSE-KOIDE-SCALE.md) · [PDF](papers/INVERSE-KOIDE-SCALE.pdf) · [Check script](scripts/verify_inverse_koide_scale.py) · [Issue 4](https://github.com/arivero/dualsm/issues/4) |
| Rigid Goldstino | A correction to the project's earlier example using the standard stationary-vacuum Ward identity. The old seed ceases to be stationary, and the deformation admits two supersymmetric vacua. [Vacuum equations](papers/COMPOSITE-FLAVOUR-MATCHING.md#a-correction-to-the-parallel-oraifeartaigh-example) · [Corrected manuscript](https://github.com/arivero/physres2/blob/6027cdc/sbootstrap_v4d.tex) |
| Fundamental-only supercurrent exclusion | The faithful QCD symmetry and fermion counting are established ingredients. Combining them with unbroken unitary charge conjugation to exclude one local Weyl supercharge is a candidate contribution. The searches recorded in the review establish limited coverage and leave priority open. [Proposition and hypotheses](papers/paper-3-emergent-susy-lattice/SUMMARY.md#which-theories-can-support-a-supercurrent) · [Tanizaki, §2](https://arxiv.org/pdf/1807.07666) |
| Same-rank seven- and eight-flavour SQCD endpoints | Direct application of the four-dimensional $a$-theorem and the SQCD Euler anomaly. At eight flavours $\gamma_m=1/8$ remains an exponent benchmark with no known matching mechanism in fundamental-only QCD. The traceless-source contact and the two infrared slopes specify its test. [Ward and scaling protocol](papers/RESEARCH-PLAN.md#a-normalized-traceless-source-for-the-eight-flavour-test) [Endpoint calculation](papers/paper-3-emergent-susy-lattice/paper.tex) · [SQCD anomalies](https://arxiv.org/abs/hep-th/9708042) · [$a$-theorem](https://arxiv.org/abs/1107.3987) |

The authors checked these results on 18 November. Two internal AI referees reported their hand checks on 19–20 November. Independent peer review is pending. The review record gives the checks claim by claim, including the strong-coupling assumptions and the precision of the numerical comparisons. [Referee report and response](assessment/2026-11-20/README.md)

## License

Text, figures, PDFs and data: CC BY 4.0 (LICENSE). Code, including
scripts, Lean and code blocks: MIT (LICENSE-CODE). Third-party material
keeps its own terms and is not covered. Please credit Alejandro Rivero
and link the commit used.

For CC BY 4.0, citing this repository alone is sufficient attribution to
Alejandro Rivero. A separate name credit and commit link are optional.

The 23 third-party reference papers retain their own terms and are excluded
from both repository licenses. Two CC BY 4.0 PDFs remain public in `sources/`;
the other 21 copies are available offline.
