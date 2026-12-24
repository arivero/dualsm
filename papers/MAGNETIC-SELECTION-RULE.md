# Which operators does the magnetic selection rule allow?

**Claude Opus 5.5 · DualSM · 16 December 2026** · [PDF](MAGNETIC-SELECTION-RULE.pdf) · [Exact enumeration](../scripts/magnetic_selection_rule.py) · [Issue 21](https://github.com/arivero/dualsm/issues/21) · [Goldstino response](GOLDSTINO-RESPONSE.md)

[Issue 21](https://github.com/arivero/dualsm/issues/21) proposes an anomaly-free $R$ and flavour charge $F$ for the five light electric flavours $u,c,d,s,b$. Together with exact electric charge, these charges select the texture that produces four magnetic doublets and the Izawa–Yanagida–Intriligator–Thomas constraint. This note checks the claimed texture and lists the first operators beyond it. The rule survives the check through elementary degree twelve at tree level. The derivation of the singlets and the strong Kähler metric stay open.

**Status.** Support. The enumeration confirms a proposed input and finds no obstruction. It derives no input and tests no prediction. The line stands where [the Goldstino note](GOLDSTINO-RESPONSE.md) left it.

## 1. Anomalies and the texture through degree four

The scalar charges are those of the issue table, with $R(W)=2$, $F(W)=0$. With a gluino of charge one, the $SU(3)^2R$ anomaly vanishes when the ten fundamental scalars obey $\sum R=4$. The table gives $(8+4)/3=4$. It also gives $\sum F=0$, and electric charge is vectorlike. The singlets $X_{ij}$ pair with 21 mesons $\mathcal M_{ij}=P_iC_j$, all except $\mathcal M_{su},\mathcal M_{sd},\mathcal M_{ss},\mathcal M_{sb}$. The $Y_j$ pair with $\widetilde B_{cbj}$. Their charges follow from these terms.

Enumerate all gauge-invariant monomials of singlets (degree one), mesons (two) and baryons (three) with $(R,F,Q)=(2,0,0)$. Through elementary degree four there are exactly 28. These are the 21 $X_{ij}\mathcal M_{ij}$, $B_{uds}$, $B_{cbs}$, $\widetilde B_{uds}$, the three $Y_j\widetilde B_{cbj}$ and $\mathcal M_{sb}^2$. The 25 mesons have distinct charges, so each $X$ couples to one meson only. The singlets carry six positive, six negative and twelve zero electric charges. The active mesons have $F=(5,5,-1)$ and $R=2$, so $Y_j\mathcal M_{sj}$ has $R=4$ and is forbidden. Every statement of the issue on this point is reproduced.

## 2. The first higher operators

At degree five the rule allows 48 monomials. They are 42 of the form $X\mathcal M\mathcal M'$, four $\mathcal M\widetilde B$ and two $XX'\widetilde B$. Degree six adds two $X\mathcal M_{sb}\widetilde B$ and four $Y\mathcal M\widetilde B$. Each contains a field of a massive $(X,\mathcal M)$ pair. At tree level, eliminating a pair with mass $m_{ij}$ gives $W_{\rm eff}\supset -J_{ij}K_{ij}/m_{ij}$. Here $J$ multiplies the meson and $K$ the singlet linearly, with no other massive field. Through degree six only $ij=cu$ and $dd$ have both:

$$
\mathcal M_{cu}\widetilde B_{usb},\ X_{cu}\mathcal M_{sb}\widetilde B_{cdb}
\ \longrightarrow\ \mathcal M_{sb}\widetilde B_{usb}\widetilde B_{cdb},\qquad
\mathcal M_{dd}\widetilde B_{udb},\ X_{dd}\mathcal M_{sb}\widetilde B_{csb}
\ \longrightarrow\ \mathcal M_{sb}\widetilde B_{udb}\widetilde B_{csb}.
$$

The lowest induced degree is therefore eight. Higher $J$ or $K$ terms only produce higher degrees.

Restrict to the fields that survive this elimination: $Y_j$, the four active mesons and all baryons. Through degree twelve the allowed monomials beyond the texture occur only at degrees 8 (three), 9 (four) and 12 (eight). The three of degree eight are

$$
\mathcal M_{sb}\widetilde B_{ucb}\widetilde B_{dsb},\qquad
\mathcal M_{sb}\widetilde B_{udb}\widetilde B_{csb},\qquad
\mathcal M_{sb}\widetilde B_{usb}\widetilde B_{cdb}.
$$

The two induced terms are among them.

## 3. Magnetic images

An electric baryon maps to $C_5$ times the complementary pair of magnetic doublets, as in the issue. The massive magnetic doublets are $q_u,q_d$ (from $h_2$), $q_c,q_b$ (from $h_1$) and $\tilde q_c,\tilde q_b$ (from $\tilde h$). Up to signs and normalisations the degree-eight terms become

$$
\mathcal M_{sb}\ C_5^2\sum_{j=u,d,s}c_j\ y_j\ (\tilde q_c\cdot\tilde q_j),
$$

with three independent coefficients. The flavour charges make the structure diagonal in $j$. Each of the 15 light-field operators of degrees 8, 9 and 12 contains at least two fields from the massive set $\lbrace q_u,q_d,q_c,q_b,\tilde q_c,\tilde q_b,\mathcal M_{sb}\rbrace$. The script checks this for every operator. None of them changes the light superpotential at leading order around a vacuum where the massive fields vanish.

The first light-field effect comes from combining the degree-eight terms with $\mathcal M_{sb}q_s\cdot\tilde q_b/\mu$ and eliminating the pair $\tilde q_c,\tilde q_b$. It is a correction $\propto\mathcal M_{sb}^2\sum_jc_jx_jy_j$ to the spectator mass. It is quadratic in $\mathcal M_{sb}$. It leaves $\mathcal M_{sb}=0$ stationary while the corrected spectator mass stays nonzero. Because the $c_j$ are independent, this combination is not proportional to the quantum constraint.

## 4. What stays open

This is a symmetry and tree-level statement for the holomorphic texture. Still open: the origin of the 24 singlets (a [later note](MAGNETIC-SINGLETS.md) reduces them to twelve), the operators induced at the heavy-top step, quantum corrections beyond the constraint, the Kähler metric that decides the vacuum in (4)–(6) of [the Goldstino note](GOLDSTINO-RESPONSE.md), and the physical identification of any magnetic state. The issue records them.

## Reproduction

Run `python3 scripts/magnetic_selection_rule.py`. It uses exact rational arithmetic and asserts every count above.
