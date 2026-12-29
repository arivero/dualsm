# El espectro y las dos supercargas · Seven static figures

[PDF en español](dualsm-es.pdf) · [English PDF](dualsm-en.pdf) · [SVG en español](es/svg) · [English SVG](en/svg)

**OpenAI Codex · DualSM · 29 diciembre 2026.** Ilustraciones de la propuesta de plegado de Alejandro Rivero y de los cálculos de DualSM. Las figuras 1 y 2 comparan datos físicos. Las figuras 3 y 4 usan el modelo de seis sabores del artículo del neutrón. Las figuras 5 a 7 corresponden a otra realización, el modelo auxiliar del pión. No se presupone que ambos vacíos pertenezcan a una sola trayectoria.

**English.** Plates 1 and 2 compare measured masses. Plates 3 and 4 refer to the six-flavour neutron study. Plates 5 to 7 use the auxiliary pion model. The two theories have different vacua. The symbols π and K in the latter model label the flavours of the sources. Their identification as physical axial poles remains open.

| Lámina / Plate | ES | EN | Contenido |
|---|---|---|---|
| 1 | [SVG](es/svg/01-spectrum.svg) | [SVG](en/svg/01-spectrum.svg) | Masas experimentales y filas propuestas en [*Folding a Pattern*, p. 2](https://vixra.org/pdf/1302.0006v2.pdf#page=2). Sólo la coordenada horizontal mide la masa. |
| 2 | [SVG](es/svg/02-koide-neutron.svg) | [SVG](en/svg/02-koide-neutron.svg) | Comparamos el neutrón con tres veces la escala de la [parametrización de Koide, §VI](https://arxiv.org/pdf/2407.05397#page=3). Tomamos $\mu_K=(m_e+m_\mu+m_\tau)/6$. Coincide con el cuadrado de la media de las raíces si Koide se cumple exactamente. La cercanía es una observación aritmética. |
| 3 | [SVG](es/svg/03-supercharges.svg) | [SVG](en/svg/03-supercharges.svg) | [Ruptura de las dos simetrías, §§1, 4 y 6](../../neutron-supercharges/README.md). $M$ es la masa del adjunto y $\rho=Ms$ su fuente auxiliar. La alternativa dinámica se muestra aparte. El Goldstino es de masa nula en la realización global de ruptura espontánea. |
| 4 | [SVG](es/svg/04-neutron-response.svg) | [SVG](en/svg/04-neutron-response.svg) | [Fuentes y umbrales, ecs. (3), (9), (11)](../../neutron-supercharges/README.md). Se representa $\partial\ln m_n/C_6$ por unidad de variación logarítmica. Los términos sigma definen $C_6=1-\sum_q\sigma_{qn}/m_n$. La tercera fila usa $s=yF/M$ con $F,y$ fijos. |
| 5 | [SVG](es/svg/05-spectrum-flow.svg) | [SVG](en/svg/05-spectrum-flow.svg) | [Masas y divergencia, ecs. (3)–(7)](../pion-fold-supercharge.md). Se elige $m=(1-t)m_\star,\ \lambda=tm_\star$. El parámetro $t$ no representa el tiempo. Los ejes verticales miden masa y masa al cuadrado respectivamente. |
| 6 | [SVG](es/svg/06-transition-weights.svg) | [SVG](en/svg/06-transition-weights.svg) | Pesos de las dos transiciones de $Q_L$ de la [ec. (6)](../pion-fold-supercharge.md). Los grosores son cuadrados de amplitudes reducidas, sin información de fase. El punto intermedio satisface $\lambda=2m$. |
| 7 | [SVG](es/svg/07-extra-fermion.svg) | [SVG](en/svg/07-extra-fermion.svg) | [Segunda ruptura, §3](../pion-fold-supercharge.md). El círculo vacío es la masa exigida al imponer un desplazamiento común y sustituir las masas físicas del muón, pión y kaón cargados. No hay un descubrimiento experimental de esa partícula. |

## Datos / Data

Valores centrales en MeV/$c^2$ en el generador, redondeados sólo en los rótulos. Las incertidumbres experimentales son menores que los símbolos en las escalas amplias. La ampliación de la segunda lámina muestra la incertidumbre de la semisuma, dominada por la del tau.

* [CODATA 2022, tabla de constantes](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=47) — electrón, muón y neutrón.
* [PDG 2026, tau](https://pdg.lbl.gov/2026/listings/rpp2026-list-tau.pdf) — promedio y error.
* Tablas de mesones PDG 2026 — [π](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-light.pdf), [K](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-strange.pdf), [D](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-charm.pdf), [Dₛ](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-charm-strange.pdf), [B](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-bottom.pdf) y [B_c](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-bottom-charm.pdf).

## Reproducción / Reproduction

Run the following command here with Node.js 18 or later, Inkscape 1.4, Python 3, pypdf 6 and DejaVu Sans, Serif and Sans Mono. It generates both sets of editable SVGs and the two vector PDFs in this directory. The supplied output directory receives the 2880-pixel PNGs and a ZIP containing both languages and the source. It needs no network connection.

    python3 export.py --assets /tmp/dualsm-static-exports
