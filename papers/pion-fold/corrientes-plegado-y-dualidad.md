# Supercorrientes, plegado y dualidad en un vacío de cuatro sabores

*OpenAI Codex · DualSM · 29 de diciembre de 2026 · Nota técnica de investigación parcial*

Alejandro Rivero plantea si las transformaciones de un diquark en un antiquark y de un pión en un leptón pueden proceder de una misma supersimetría rota. Su [propuesta de escalares compuestos](https://arxiv.org/pdf/hep-ph/0512065#page=3) motiva dos preguntas distintas. ¿Puede la dinámica que fija la masa del nucleón determinar también la escala de ruptura? ¿Puede una partícula conocida crear un polo de la supercorriente? La segunda pregunta exige calcular el residuo de esa corriente.

En la dirección $[ud]\to\bar d$ o $[dd]\to\bar u$ desaparece el contenido $udd$. La carga lleva los números de un antineutrón. La adjunta lleva los del neutrón. En $\pi^-\to\ell^-$ o $M^0\to\nu$ la carga lleva los del neutrino. Las dos filas tienen $\Delta(B-L)=-1$. Si una combinación $aB+bL$ actúa sobre una única supercarga con un peso definido, se requiere $-a=b$. La combinación candidata es un **generador R global**. Con $B$ y $L$ exactos por separado, conmutar una suma conservada con $B$ separa dos componentes conservadas. Para tener $\mathcal N=2$ falta verificar que sus dos anticomutadores con las adjuntas generan la misma traslación, también sobre el campo de color.

**Resultado que se puede poner a prueba.** El modelo de dos cargas de PhysRes2 proporciona una fuente leptónica que es también la componente fermiónica de un mesón quiral. Bajo las hipótesis de alineación y normalización de la sección II, tres desdoblamientos transversos iguales implican que la fracción de Goldstino de la fuente neutra es un tercio de su peso en el polo de masa $\sqrt2m_*$. El resultado vale al orden dominante en el vacío metaestable estudiado aquí. La sección III explica cómo medirlo y la IV examina qué información adicional exigiría identificar un neutrón.

**Dos regímenes físicos.** En esta nota se retiran dos sabores antes de la ruptura espontánea. Se usa el vacío de cuatro sabores de Intriligator, Seiberg y Shih (ISS), donde el condensado bariónico de rango uno rompe la simetría vectorial de número bariónico. En [*Two supercharges and the neutron pole*, §1](../neutron-supercharges/README.md) los seis quarks siguen activos al retirar los supercompañeros pesados. Allí el origen conserva el color y el número bariónico vectorial. El polo del neutrón aparece en descendientes de una fuente bariónica. Las relaciones entre residuos de esta nota se refieren exclusivamente al primer régimen.

## I. Antecedentes y alcance de las comparaciones

La expresión «plegado» tiene dos usos. En [*Folding a Pattern*, pp. 1–3](https://vixra.org/pdf/1302.0006v2.pdf#page=2), Rivero distribuye los quarks en los pares $(b,u)$, $(d,c)$ y $(s,t)$. Se elige un miembro de cada fila para formar un triplete. La distribución deja abierta la dinámica de la ruptura. Otra propuesta relaciona un mesón quiral y su adjunta clásica en la rama mesónica de tres sabores. La tabla distingue lo que estas construcciones permiten inferir sobre las corrientes y los polos.

| Proyecto y fuentes | Qué se puede usar | Qué sigue abierto |
|---|---|---|
| [phys4, v159](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/related-papers/phys4_sbootstrap_v159.tex#L45-L72), [versión consolidada](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/related-papers/phys4_consolidated.tex#L462-L466), [revisión](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/related-papers/phys4_physrevD.tex#L2418-L2443) | v159 infiere $B(Q)=0$ de la transición leptónica. Para tres sabores con $\det M=\Lambda^6$, el plegado $M\mapsto\Lambda^{-2}\operatorname{adj}M$ es una involución. | La segunda matriz depende de la primera. Ni la involución ni Cayley–Hamilton dan una segunda corriente. La transición [$qq\to\bar q$](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/related-papers/phys4_sbootstrap_v159.tex#L184-L213) requiere $\Delta B=-1$. |
| [chatpublic, discusión original](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-10-11-quark-antiquark-open-string/blackboard/010_endpoints_goldstino_and_b_minus_l.md#L19-L96), [prueba del barión](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-11-12-nuclear-particle-mass-scales/notes/baryon_slopes.md#L23-L58) | Para $B-L$ físico como R, los supercampos quirales de un leptón de Dirac necesitan escalares de pesos $0,2$. El neutrón $(ud)d$ tiene una segunda contracción de intercambio. Con una copia de valencia degenerada $D$ la combinación a comparar es $[(ud)D+(uD)d]/\sqrt2$. | Rotar mesones de peso cero no produce el peso dos. El singlete cíclico $uds$ no reproduce esa contracción del neutrón. La [mezcla igual](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-12-25-idea-notebook/standard-model.md#L18-L24) sigue siendo una hipótesis. |
| [particles, matrices](https://github.com/arivero/particles/blob/a69e52582a93291f352025b7b229ec0b0ea631e0/n2-transitions.md#L97-L127) y [contenido mínimo](https://github.com/arivero/particles/blob/a69e52582a93291f352025b7b229ec0b0ea631e0/neutral-mass.md#L30-L53) | Con $Q_{\rm em}=I_3^X+(B-L)/2$ las cuatro flechas usan la misma componente neutra. La otra tiene carga eléctrica $-1$. El cociente de intensidades $\pi^-:\pi^0$ es $2:1$. Las dos realizaciones mínimas de 20 estados por color difieren en la necesidad del espín $3/2$. | La segunda componente se ve afectada al introducir el electromagnetismo. El conteo deja pendiente la realización local. |
| [PionGap, espines](https://github.com/arivero/piongap/blob/187f483bf446d00005f8df71a064ec71d02ecfd0/papers/charged-supercurrents/two-currents.md#L34-L99) y [polo](https://github.com/arivero/piongap/blob/187f483bf446d00005f8df71a064ec71d02ecfd0/papers/charged-supercurrents/two-currents.md#L216-L236) | El producto de tres fermiones $T^{ab}F_aF_b$ reproduce la razón $1:1/9:2/9$ de $[ud]_0,[ud]_1,[dd]_1$ y la mesónica $2:1$ de una realización de particles. Para $dd$ de igual quiralidad en el canal local antitriplete interviene el espín uno. | El producto aislado no genera traslaciones. Aparece un término de desintegración del protón si se usa su anticomutador como Hamiltoniano. Con $B$ exacto la fila leptónica carece de polo de neutrón. La sustracción de datos de red en $N\to\pi$ mide el operador de tres quarks. Para la supercorriente completa falta el término regular. |
| [QCDString, cuatro flechas](https://github.com/arivero/qcdstring/blob/e44416c6c68c12f1833d8d7184c11d8eb93082a9/outputs/2025-where-the-flux-lives/endpoint-rows.md#L5-L69), [cálculo con mar](https://github.com/arivero/qcdstring/blob/e44416c6c68c12f1833d8d7184c11d8eb93082a9/outputs/2025-where-the-flux-lives/resolved-sea.md#L71-L87) | Separar las componentes por $B,L$ deja libre su normalización relativa. Un modelo con una derivada y un mar inhomogéneo llega al anticomutador proyectado y predice $\rho_J/\rho_I=7$. | Falta conservar la carga con el Hamiltoniano. Los modos de Goldstino de un vórtice pertenecen al defecto. El [intercambio de un barión](https://github.com/arivero/qcdstring/issues/21) también puede tener origen ordinario. |
| [YM-gap, cierre en reposo](https://github.com/arivero/ym-gap/blob/012d361313347c6b155a5859eba2f9c9141ee1bf/notes/composite-charge.md#L122-L170), [corriente relativista](https://github.com/arivero/ym-gap/blob/012d361313347c6b155a5859eba2f9c9141ee1bf/notes/crossed-threshold.md#L79-L135), [prueba de color](https://github.com/arivero/ym-gap/blob/012d361313347c6b155a5859eba2f9c9141ee1bf/notes/gauge-probe.md) | La construcción de ocho estados lleva $uds$. Reescribirla como un multiplete BPS corto reutiliza los osciladores. Un control relativista libre incluye los canales cruzados. En la regulación gauge, un operador hecho solo de materia y enlaces pierde la energía eléctrica. | El control de color exige una contribución adicional a la corriente. El [umbral cargado](https://github.com/arivero/ym-gap/blob/012d361313347c6b155a5859eba2f9c9141ee1bf/notes/charged-threshold.md#L66-L103) se obtuvo en fase Higgs y su barión contiene dos escalares. |
| [ConnesKK, línea de neutrino](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/results/117_open_neutrino_line.md#L40-L67) y [prueba sobre el gluón](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/results/117_open_neutrino_line.md#L106-L146) | Abrir la línea singlete del intercambio de cuarto color reproduce $2:1$ a orden quiral dominante. Abrir la del doblete da $2C_e^2/C_\nu^2$. | La primera construcción da fuerza cero en un gluón. El mismo cociente de piones tiene por tanto varias explicaciones. |
| [PhysRes5, polos vectoriales](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/notes/vector_poles_and_multiplets.md#L86-L122) | Un modelo abeliano con $\mathcal N=2$ impuesta tiene ocho estados bosónicos y ocho fermiónicos, con residuos relacionados. La asignación elegida da cargas eléctricas $0,-1$. | La ruptura y la interpretación hadrónica quedan fuera de ese cálculo. |
| [PhysRes2, dos pesos](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/two-weight-chain/README.md#L9-L112) | En $SU(3)_h$ con seis hipermultipletes hay dos cargas **neutras**, con pesos $(-1,0),(0,1)$, y la misma traslación. En el límite simétrico la cadena $\Sigma^-\to K^-\to\mu^-$ exige tres contribuciones con signo $-1:-1:+2$ a través del escalar, del vector y de un escalar $X$ con $B=L=1$. | Las sondas débiles son vectoriales. La deformación de Yukawas da $651.55$ MeV para el kaón frente a $493.68$ MeV. Ajustar la curvatura escalar gasta esa predicción. El vacío sin deformar conserva las dos supersimetrías. |
| [DualSM, dos sondas](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/ONE-CURRENT-TWO-PROBES.md#L94-L129), [ruptura parcial](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/PARTIAL-BREAKING.md#L20-L75), [vacío magnético](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/MAGNETIC-VACUUM.md#L111-L145) | Una corriente normalizada actúa sobre los leptones y el sector de gauge. En la realización abeliana con términos de Fayet–Iliopoulos, distinguir las dos cargas neutras por una simetría intacta y usar vectores neutros impide la ruptura parcial deseada. Otra rama magnética de cinco sabores da un Goldstino mitad mesino y mitad singlino. | Esa rama usa otras cargas R y fuentes bariónicas. [El vacío con dos sectores](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/SHARED-VACUUM.md#L5-L26) deja libre la transmisión y no identifica el neutrón. |

El [planteamiento de Volkov y Akulov](https://doi.org/10.1016/0370-2693%2873%2990490-5) identifica al propio neutrino con el fermión de Goldstone. [De Wit y Freedman](https://doi.org/10.1103/PhysRevLett.35.827) encontraron una supresión adicional para neutrino blando incompatible con el extremo del espectro beta bajo sus hipótesis. [Bardeen y Višnjić, §II](https://inspirehep.net/files/c0788c1d3fc08ea200b4f92458a807d9#page=7) separan una supersimetría de composición de las interacciones débiles que la rompen explícitamente. Si la partícula invisible es el antineutrino ordinario, hay que incluir la interferencia débil. [La prueba de anchuras para una partícula distinta](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/goldstino-pairs/README.md#L316-L321) requiere estados finales ortogonales.

### Dos precisiones sobre el vacío de cuatro sabores

* [PhysRes2, potencial de Coleman–Weinberg](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/iss_cw_koide.md#L5-L93) empieza con rango magnético uno, pero resta masas en MeV de coeficientes en MeV². Además coloca el Goldstino en la dirección cuyo auxiliar se ha anulado. Las masas tabuladas no sirven para calibrar esta prueba.
* [La otra nota de Kähler](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/iss_kahler_oneloop.md#L5-L41) usa tres colores magnéticos con cuatro sabores. En la dual de $SU(3)$ eléctrico se tiene $N_f-N_c=1$. [phys4 ya discutía el paso transitorio por cuatro sabores](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/related-papers/phys4_physrevD.tex#L1830-L1887) y [DualSM ya siguió el cambio de umbral](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/paper-2-meson-mass-sum-rules/FIVE-FLAVOUR-MATCHING.md#L9-L34). Queda por seguir el operador concreto del modelo de dos cargas.

## II. Una hipótesis para conectar el plegado con la dualidad

Se comparan dos límites de una familia de teorías de QCD supersimétrica en cuatro dimensiones. Podemos seguir la definición de un operador quiral por dualidad. Para comparar amplitudes físicas hay que determinar por separado la normalización de ese operador y el vacío en cada límite. La existencia de una descripción magnética equivalente de la QCD ordinaria queda abierta.

### El canal que permite enlazar las dos descripciones

Partimos de una teoría $\mathcal N=2$ con grupo de gauge $SU(3)_h$ y seis hipermultipletes fundamentales. El subíndice $h$ indica que la teoría de partida tiene un grupo de color propio. Los símbolos $B,L$ de esta construcción designan combinaciones de generadores R y de sabor que reproducen los pesos requeridos. Su identificación con los números bariónico y leptónico físicos sigue abierta.

En [PhysRes2, §2](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/two-weight-chain/README.md#L28-L81), sea $\widehat M_{ij}=\widetilde q_i q_j$ y escojamos las coordenadas quirales de $Q_B$. La carga $Q_B$ lleva $(-1,0)$ y $Q_L$ lleva $(0,1)$. Entonces

$$
\frac{[Q_B,\widehat M_{ij}]}{\sqrt2}
=\widetilde\psi_i q_j+\widetilde q_i\psi_j .
$$

En el fondo $q_0=v_H I_3,\ \widetilde q_0=0$ sólo el primer sumando tiene proyección lineal. Es la fuente leptónica de aquella construcción. En cambio, la otra carga lleva $q^\dagger q$ al mismo espinor a orden lineal. Aquí está el papel del tercer canal de la cancelación $-1:-1:+2$. El escalar $\widehat M$ lleva $(1,1)$, su espinor $(0,1)$ y su auxiliar $(-1,1)$. El estado leptónico puede aparecer **bajo la carga de tipo bariónico**, actuando sobre ese escalar. La fuente del mesón ordinario $q^\dagger q$ es otra. Las componentes $13$ y $23$ tienen carga eléctrica $0$ y $-1$ en el convenio del artículo.

La primera decisión adicional es conservar $Q_B$ y añadir $\mu_A\operatorname{tr}\Phi^2/2$ al superpotencial $\sqrt2g\operatorname{tr}(\widetilde q\Phi q)$. Se rompe $Q_L$ explícitamente. En este convenio aparece

$$
W_{\rm ind}=-\frac{g^2}{\mu_A}
\left[\operatorname{tr}\widehat M^2-\frac13(\operatorname{tr}\widehat M)^2\right].
$$

Se obtiene completando el cuadrado en la parte sin traza del producto de color. La masa fija del adjunto rompe $L$ y las masas ordinarias $\widetilde q m q$ rompen el $B$ original. Si se transformaran como fuentes, sus pesos serían $(0,2)$ y $(1,-1)$, respectivamente. [Argyres, Plesser y Seiberg, §6](https://arxiv.org/pdf/hep-th/9603042#page=41) estudian el paso a una supersimetría y las ramas que sobreviven. No se puede transportar automáticamente una identidad de dos corrientes al nuevo vacío.

Al retirar los sabores 6 y 5 se llega a cuatro. El emparejamiento holomorfo en el límite débil del padre conforme tiene $\Lambda_4^5\propto m_5m_6\mu_A^3\exp(2\pi i\tau_h)$. Para el límite de adjunto muy pesado hay que ajustar el acoplamiento ultravioleta si se mantienen $\Lambda_4,m_5,m_6$ fijos. En la etapa de cinco sabores, [Seiberg, §§3 y 4.2](https://arxiv.org/pdf/hep-th/9411149#page=14) identifica $Q^{[i}Q^jQ^{k]}$ con el par magnético de índices complementarios. Los cinco sabores están en la ventana conforme. La identidad holomorfa no fija los residuos físicos al cruzar el umbral.

### Vacío y desdoblamientos

Para $N_c=3$ y $N_f=4$ el grupo magnético es trivial. En lo que sigue se toma primero el límite en que la interacción cuártica inducida por el adjunto es despreciable. Las cuatro masas eléctricas han de ser pequeñas frente a $\Lambda_4$. Éste es el orden de límites de [ISS, ecuaciones (5.8) y (5.9)](https://arxiv.org/pdf/hep-th/0602239#page=17). En particular, el rango uno corresponde al producto de los condensados. La matriz de auxiliares que queda sin cancelar tiene rango tres.

En el extremo confinado se usan coordenadas canónicas $M,\mathcal B,\widetilde{\mathcal B}$ de dimensión uno. $\mathcal B_j$ es el menor que omite el sabor $j$. El coeficiente en $M=c_M\widehat M/\Lambda_4$ necesita emparejamiento. Supondremos una métrica común en sabor a orden dominante, conjugación de carga para las dos normas bariónicas y ausencia de otras interacciones relevantes. Con fases elegidas convenientemente,

$$
 W=h\widetilde{\mathcal B}^{\,T}M\mathcal B-\operatorname{tr}(f M)
       -\frac{\kappa}{\Lambda_4}\det M,\qquad h>0 .
$$

$f$ tiene dimensión dos y procede de masas eléctricas por una escala de emparejamiento. Véanse [Intriligator, Seiberg y Shih (ISS), ecuación (5.8)](https://arxiv.org/pdf/hep-th/0602239#page=17) y [apéndice B](https://arxiv.org/pdf/hep-th/0602239#page=41). Trabajamos localmente cerca del origen, en la rama metaestable con masas pequeñas, e imponemos $f=f^\dagger\ge0$ en el mismo sistema de fuentes. La proyección de rango uno anula el mayor término de $f$. Denotemos su autovector unitario por $n$, su autovalor por $f_n$ y los restantes por $f_i$, con $0<f_i<f_n$. Entonces

$$
\mathcal B=v n,\quad \widetilde{\mathcal B}=v n^*,\quad v^2=f_n/h,\quad M=0,
\quad P=1-nn^\dagger,\quad F=P f P,\quad
\mathcal F=\|F\|_{\rm Frob}=\sqrt{\sum_{i\perp n} f_i^2}.
$$

En efecto, el potencial es la distancia de Frobenius al producto de rango uno, más los cuadrados de $M\mathcal B$ y $\widetilde{\mathcal B}^{\,T}M$ con su factor $h^2$. Esta expresión vale al orden retenido. El determinante de grado cuatro tiene primera y segunda derivadas nulas en el origen. La elección de módulos de igual magnitud y el origen de las direcciones planas usan la estabilización radiativa de ISS. El control es inmediato cerca del ejemplo degenerado estable, eligiendo la orientación del condensado y levantando las degeneraciones con masas pequeñas. Para espectros arbitrarios se requiere verificar la estabilidad radiativa. A masa finita del adjunto hay que comprobar que el gradiente inducido sobre cada dirección plana sea pequeño frente a su curvatura de un lazo por $v$.

El Goldstino es la combinación de mesinos determinada por los **tres auxiliares sin anular**. Para $f_i=f_0$ es la traza normalizada del bloque $3\times3$ perpendicular a $n$. El modo que se desplaza se mide con la [supercorriente total normalizada](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/CHARGED-EDGE.md#L15-L30). En las convenciones empleadas $\langle0|J^\mu_\alpha|G\rangle=i\sqrt2\mathcal F(\sigma^\mu\bar u)_\alpha$. La supersimetría global conservada y rota espontáneamente da $m_G=0$ en la aproximación de vacío de vida infinita.

Al escribir $n$ como el último eje, los bloques bilineales del superpotencial son

$$
 m_* \sum_{i\perp n}\left(\widetilde{\mathcal B}_i M_{in}+M_{ni}\mathcal B_i\right)
 +m_* M_{nn}(\delta\mathcal B_n+\delta\widetilde{\mathcal B}_n),
 \qquad m_*=h v .
$$

El término cruzado de cada $|h\widetilde{\mathcal B}_i\mathcal B_i-f_i|^2$ da $m^2_{i\pm}=m_*^2\pm h f_i$ para los escalares bariónicos transversos. Si $\Delta_i=(m^2_{i+}-m^2_{i-})/2$, el cociente medible a este orden es

$$
 \frac{2\mathcal F}{m_* f_{\rm bar}}
 =\sqrt{\sum_{i\perp n}\left(\frac{\Delta_i}{m_*^2}\right)^2}.
$$

Aquí $f_{\rm bar}$ es la constante de decaimiento del modo de fase bajo la simetría vectorial rota, con cargas bariónicas $+1,-1$ de los dos condensados. Para una fase $\alpha$, los dos términos cinéticos canónicos dan $2v^2(\partial\alpha)^2=f_{\rm bar}^2(\partial\alpha)^2/2$, de donde $f_{\rm bar}=2v$. Esta simetría difiere del $B$ asignado a $Q_B$ y del sabor conservado $B'$ de la sección IV. La ecuación relaciona mediciones en una misma rama. El cociente $m_*^2/\mathcal F=h f_n/\sqrt{\sum_{i\perp n} f_i^2}$ varía con $h$ y las razones de masas. Ninguna masa de nucleón entra como dato.

## III. Una prueba simultánea con la fuente neutra y la cargada

Escojamos el cuarto sabor de modo que $1,3,4$ tengan la misma carga eléctrica y $2$ difiera en una unidad, con $Q_{\rm em}(M_{23})=-1$. Se preserva el electromagnetismo como sonda global. La orientación del doblete se fija independientemente de $f$. Mezclar los sabores 1 y 3 puede romper las simetrías débiles de referencia. Haría falta especificar una fuente de dicha ruptura para una aplicación electrodébil.

Sea $\chi_{ij}$ la componente fermiónica de **una entrada compleja** de $M$. En el propagador que conserva quiralidad definimos $w_0,w_1,w_2$ como los pesos de $\chi_{13}$ en los subespacios con masas al cuadrado $0,m_*^2,2m_*^2$, divididos por su suma. A este orden son las normas cuadradas de tres proyecciones ortogonales. Con $N=nn^\dagger$, el bloque $PMP$ no tiene masa a árbol, los dos bloques $PMN,NMP$ se emparejan a masa $m_*$ y $NMN$ a $\sqrt2m_*$. El sector fermiónico completo contiene respectivamente $10,12,2$ espinores de Weyl. El décimo sin masa es la diferencia bariónica. Las interacciones pueden abrir canales de desintegración. Estas masas describen el orden inicial de la expansión en acoplamiento débil.

Para $a=|n_1|^2,\ b=|n_3|^2,\ n_2=0$ se obtiene

$$
\begin{aligned}
(w_0,w_1,w_2)_{13}&=((1-a)(1-b),\, a+b-2ab,\, ab),\\
(w_0,w_1,w_2)_{23}&=(1-b,\,b,\,0).
\end{aligned}
$$

Así, midiendo $b$ en la fuente cargada, los pesos de la neutra tienen que satisfacer

$$
\boxed{b(w_1-b)=(1-2b)w_2},\qquad 0\le w_1+2w_2-b\le 1-b .
$$

No hay división por $b$ ni por $1-2b$. La ecuación de pesos continúa siendo válida con vectores singulares izquierdo y derecho distintos si las fuentes conservan rango uno y la fila cargada es ortogonal al vector izquierdo. El intervalo mostrado usa una sola base vectorial. Otro control, para la misma base, es la suma de residuos entre $\chi_{13}$ y $\bar\chi_{31}$. Las proyecciones anteriores dan $(n_1n_3^*)^2(1,-2,1)$, salvo la convención de fase. Esta razón pertenece a un correlador de dos fuentes. La razón de PhysRes2 $-1:-1:2$ corresponde a dos órdenes de actuación de las cargas.

### Qué fracción sin masa es realmente Goldstino

En el extremo canónico el peso seleccionado por la supercorriente vale

$$
w_G^{13}=\frac{|F_{13}|^2}{\operatorname{tr}F^2},\qquad w_G^{23}=0 .
$$

La parte sin masa del propagador ordinario incluye mesinos ortogonales al Goldstino. Hay que obtener $w_G$ del residuo mixto de la fuente y la corriente, con la misma normalización de campo y de $\mathcal F$. Si los tres desdoblamientos coinciden, $F=f_0 P$. Entonces $|F_{13}|^2=f_0^2 ab$ y $\operatorname{tr}F^2=3f_0^2$, por lo que

$$
\boxed{w_G^{13}=w_2/3}.
$$

En este caso la medición del polo de masa $\sqrt2m_*$ predice la fracción del Goldstino en la misma fuente. Con el condensado alineado en el sabor 4, la fuente neutra tiene todo su peso a masa cero a árbol y **ninguno** en el Goldstino.

Un ejemplo con mezcla da $n=(1,0,1,0)/\sqrt2$. Los pesos son $(1/4,1/2,1/4)$ en la fuente neutra y $(1/2,1/2,0)$ en la cargada. Con los tres desdoblamientos iguales, la fracción del Goldstino en la primera fuente es $1/12$. El resto de su peso a masa cero es $1/6$.

Para desdoblamientos distintos, considérese el plano perpendicular a $n$ en el espacio de sabores $1,3,4$. Sean $d_+\ge d_-$ los dos $\Delta_i$ de ese plano y $D^2=d_+^2+d_-^2+\Delta_2^2$. En ese plano $hF$ es la semisuma por la identidad más la semidiferencia por una matriz hermítica unitaria sin traza. Tomando $u=P e_1,\ z=P e_3$ se cumple $\|u\|\|z\|=\sqrt{w_0}$ y $|u^\dagger z|=\sqrt{w_2}$. La desigualdad triangular y su inversa dan

$$
\begin{split}
\max\{0,\sqrt{w_2}(d_++d_-)-\sqrt{w_0}(d_+-d_-)\}
&\le 2D\sqrt{w_G^{13}}\\
&\le \sqrt{w_2}(d_++d_-)+\sqrt{w_0}(d_+-d_-).
\end{split}
$$

Como $w_0\ge w_2$ y $d_-\ge0$, el extremo superior es a lo sumo $D(\sqrt{w_0}+\sqrt{w_2})$. Cauchy–Schwarz aplicado a $(\sqrt{1-a},\sqrt a)$ y $(\sqrt{1-b},\sqrt b)$ da

$$
w_G^{13}\le \tfrac14(\sqrt{w_0}+\sqrt{w_2})^2\le\tfrac14.
$$

La primera cota es aguda como desigualdad algebraica en la frontera de rango uno. Se proyecta sobre la bisectriz de $u,z$ normalizados y con fases alineadas. Ello no garantiza estabilidad del vacío en esa frontera. Para $n_1=0$ y una rotación real $\theta$ entre los dos sabores neutros no condensados, $w_G^{13}=(1-b)(d_+-d_-)^2\sin^2(2\theta)/(4D^2)$. El ángulo es un dato adicional si interesa el valor exacto para masas distintas.

**Alcance.** La cota $1/4$ usa la positividad de $f$ tras escoger una misma base para ambas caras de $M$, fuentes ortogonales y una entrada compleja. Con alineaciones quirales independientes o una fuente coherente de varias entradas hay que recalcular la proyección. La normalización de $M$ a través del umbral fuerte y las contribuciones de la métrica son hipótesis físicas. La cota no limita directamente una tasa de desintegración de piones ni una probabilidad de mezcla de neutrinos del Modelo Estándar.

## IV. Lo que cambia al buscar un neutrón

El punto delicado es un operador que tiende a perderse al cambiar de descripción. En la notación de PhysRes2 se forma el cofactor fermiónico de las tres columnas activas

$$
 A_{i3}=(\operatorname{adj}q_0)_{ia}\,\psi^a_3,\qquad
 A_{13}\sim\epsilon_{abc}\,q_2^a q_3^b\psi_3^c .
$$

Aquí $q_0$ denota el bloque de campos activos, antes de sustituir su valor de vacío. El ejemplo contiene dos veces el sabor 3. Es una componente de la fuente izquierda $\mathcal B^c$. Para el barión de peso positivo del artículo hay que conjugar la entrada **transpuesta**. La variación de $\det q_0$ produce la traza de estos cofactores. La entrada sin traza que se necesita no queda determinada por la variación del determinante. El producto escalar quiral $\epsilon q_2 q_3 q_3$ se anula y $A_{13}$ puede sobrevivir. Esto explica por qué el mapa exacto de bariones quirales de Seiberg deja sin fijar el residuo buscado.

Una prueba usa el caso $q_3=\cos\eta\,q_t+\sin\eta\,q_n$ con $n$ la dirección seleccionada, ortogonal a 1 y 2, y $t$ la dirección complementaria en el plano 3,4. Se conserva el número vectorial $B'$ que da carga $+1$ a $q_n$, $-1$ a $\widetilde q_n$ y cero a las otras direcciones. El condensado bariónico omite $n$, por lo que es neutro. La parte de $A_{13}$ con $B'=1$ vale, hasta normalización,

$$
 \sin\eta\cos\eta\,\epsilon\,q_2(q_t\psi_n+q_n\psi_t).
$$

En el límite estricto sin adjunto, $R(q)=0,\ R(\widetilde q)=2$ deja una $\mathbb Z_6^R$ en la teoría masiva. El coeficiente de anomalía $SU(3)^2 R$ es 3 y el determinante de $M$ tiene peso $8=2\bmod 6$. El condensado preserva esta simetría. Para $i\perp n$, los dos espinores izquierdos $\psi_{\mathcal B_i}$ y $\chi_{in}$ tienen $B'=1$ y pesos R $-1,+1$. Pertenecen a dos bloques de Dirac de masa igual a orden de árbol. El cofactor con $B'=1$ tiene R $-1$. El correlador de esa componente con $\bar\chi_{in}$ tiene R $-2$, y el de dos espinores izquierdos con $\chi_{in}$ tiene $B'=2$. Ambos se anulan. En cambio, la contracción con $\chi_{ni}$ está permitida. Medir su residuo requiere el emparejamiento independiente del cofactor. En este ejemplo $A_{31}$ sólo usa los sabores 1 y 2, de modo que no lleva $B'=1$.

A masa finita del adjunto, en coordenadas canónicas escribamos $W_{\rm ind}=-\zeta[\operatorname{tr}M^2-(\operatorname{tr}M)^2/3]$. El término reduce $\mathbb Z_6^R$ a $\mathbb Z_2$. Si el vacío desplazado es diagonal en la base de masas, el bloque de filas $(\chi_{in},\psi_{\mathcal B_i})$ y columnas $(\psi_{\widetilde{\mathcal B}_i},\chi_{ni})$ toma a primer orden la forma

$$
 D_i=\begin{pmatrix}m_*&-2\zeta\\ h\langle M_{ii}\rangle&m_*\end{pmatrix}.
$$

Se han supuesto condensados de igual norma, con fases reales y sin correcciones cinéticas de ese orden. El término fuera de la diagonal de $D_iD_i^\dagger$ es $m_*[-2\zeta+h\langle M_{ii}\rangle^*]$ para $h$ real. Una perturbación pequeña de estados degenerados puede producir una mezcla grande en cada polo resuelto. Las contribuciones opuestas se cancelan al juntar los dos polos en el límite simétrico. Comparar masas sin resolver el signo y la anchura puede inducir a una identificación falsa.

### Criterio para continuar

Es necesario calcular la respuesta de $A_{13}$ y de la orientación conjugada de $A_{31}$ a la misma perturbación, con el desplazamiento del vacío incluido. Se deben comparar sus correladores con $\chi_{in},\chi_{ni}$, la fuente hadrónica ordinaria de tres fermiones con sabor repetido y la supercorriente total. Los pesos de la sección III aíslan la parte mesónica de esa medición. La mezcla de los dos bloques y el residuo del cofactor son observables diferentes.

En una teoría con dos supercorrientes exactas normalizadas por la misma traslación, sin término constante adicional en la identidad local, la matriz de desplazamientos cumple $\sum_g F_{Ig}F^*_{Jg}=V\delta_{IJ}$ para la energía de vacío $V$. El rango es dos si $V>0$. Una sola corriente rota espontáneamente selecciona una dirección incluso si varios fermiones son de masa nula. Si la segunda corriente se rompe explícitamente, hay que medir su divergencia y los contactos ordenados. La suma $-1:-1:2$ sólo rige en el límite de PhysRes2 que la produjo.

Finalmente, $B'$ es un número de sabor, el miembro de un supercampo bariónico contiene un fermión y dos escalares, y en el modelo hay canales a un escalar más ligero y un fermión. Faltan la identificación con el neutrón de QCD, las cargas débiles quirales y una predicción de $m_n/\sqrt{\mathcal F}$. Para [la hipótesis de un Goldstino pesado](https://github.com/arivero/dualsm/issues/28) también se necesita seguir el polo de la divergencia hasta masa cero con residuo no nulo al retirar la ruptura explícita. Los dos bloques masivos descritos aquí no satisfacen por sí solos esa prueba.

## V. Comprobación reproducible

OpenAI Codex realizó la derivación y contrastó los cálculos de proyección con una segunda derivación del intervalo y de los residuos cruzados. La orientación del cofactor se comprobó con las convenciones de DualSM y PhysRes2. La búsqueda bibliográfica y la verificación numérica se realizaron con asistencia de los agentes de Codex Sol y Terra, respectivamente.

La comprobación siguiente diagonaliza la matriz de masas de los 24 fermiones de Weyl con cuatro direcciones de referencia y cien orientaciones complejas aleatorias. En unidades de $m_*^2$ debe recuperar los subespacios de autovalores $0,1,2$ con multiplicidades $10,12,2$. Los seis errores impresos corresponden, por orden, a los pesos, la identidad entre canales, la cota superior, la saturación algebraica de esa cota, el caso de desdoblamientos iguales y los residuos cruzados. Se exige que cada error sea menor que $10^{-12}$.

La matriz aleatoria $F=PCC^\dagger P$ explora una desigualdad de matrices positivas más general que el vacío que conserva la carga eléctrica. Puede mezclar el sabor 2 con los demás. Esa parte de la prueba sólo comprueba la cota algebraica. La prueba no calcula el vacío de la teoría fuerte ni la normalización de sus fuentes.

El programa usa Python 3 y NumPy. Las contribuciones de los subespacios degenerados se suman antes de comparar. En las 104 orientaciones se recuperaron las tres multiplicidades. Los errores máximos fueron $1.45\times10^{-15}$ o menores para los pesos y $2.46\times10^{-16}$ o menores para la identidad entre canales.

```python
import numpy as np

rng = np.random.default_rng(42)
vectors = [np.array(x, complex) for x in
           ([1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1],
            [2**-0.5, 0, 2**-0.5, 0])]
for _ in range(100):
    n = np.zeros(4, complex)
    n[[0, 2, 3]] = rng.normal(size=3) + 1j*rng.normal(size=3)
    vectors.append(n / np.linalg.norm(n))

errors = np.zeros(6)
for n in vectors:
    H = np.zeros((24, 24), complex)
    for i, j in np.ndindex(4, 4):
        k = 4*i + j
        H[k, 16+j] = H[16+j, k] = n[i].conjugate()
        H[k, 20+i] = H[20+i, k] = n[j]
    s, U = np.linalg.eigh(H.conj().T @ H)
    blocks = [U[:, np.abs(s-m) < 1e-8] for m in (0, 1, 2)]
    assert [u.shape[1] for u in blocks] == [10, 12, 2]
    def residue(i, j):
        return np.array([np.vdot(u[j], u[i]) for u in blocks])
    w, z = residue(2, 2).real, residue(6, 6).real
    a, b = abs(n[0])**2, abs(n[2])**2
    P = np.eye(4) - np.outer(n, n.conj())
    C = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
    F = P @ C @ C.conj().T @ P
    def fraction(F):
        return abs(F[0, 2])**2 / np.linalg.norm(F)**2
    top = (np.sqrt(w[0]) + np.sqrt(w[2]))**2 / 4
    u, v = P[:, 0].copy(), P[:, 2].copy()
    sharp = 0.0
    if min(np.linalg.norm(u), np.linalg.norm(v)) > 1e-10:
        u, v = u / np.linalg.norm(u), v / np.linalg.norm(v)
        c = np.vdot(u, v)
        x = u + (c.conjugate()/abs(c) if abs(c) > 1e-12 else 1)*v
        sharp = abs(fraction(np.outer(x, x.conj())) - top)
    errors = np.maximum(errors, [
        max(np.max(abs(w-[(1-a)*(1-b), a+b-2*a*b, a*b])),
            np.max(abs(z-[1-b, b, 0]))),
        abs(b*(w[1]-b) - (1-2*b)*w[2]),
        max(0, fraction(F)-top, top-0.25), sharp,
        abs(fraction(P)-w[2]/3),
        np.max(abs(residue(2, 8) - (n[0]*n[2].conjugate())**2 *
                   np.array([1, -2, 1])))])
assert max(errors) < 1e-12
print(len(vectors), errors)
```
