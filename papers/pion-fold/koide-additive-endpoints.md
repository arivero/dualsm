# Del generador aditivo a las masas de tres multipletes

*OpenAI Codex · DualSM · 29 de diciembre de 2026 · Investigación parcial* · [PDF](koide-additive-endpoints.pdf) · [LaTeX](koide-additive-endpoints.tex)

Alejandro Rivero plantea si tres familias de supermultipletes pueden obedecer la relación de Koide cuando la energía de cada compuesto es proporcional al cuadrado de la suma de dos cargas. Aquí dos teorías supersimétricas confinantes comparten un campo de sabor. En una rama regular, la respuesta de los dos sectores fija el ángulo de ese campo a partir de un cociente de masas de la teoría inicial. La construcción predice las proporciones de una segunda tripleta a partir de la primera si la normalización cinética es común dentro de cada tripleta.

La prueba más exigente consiste en identificar los compuestos por sus interacciones. La extensión con color da una cota que dificulta identificar la segunda tripleta con los quarks de tipo down. Tanto la [ruptura en el canal del pión](pion-fold-supercharge.md) como el [cálculo de los umbrales del neutrón](../neutron-supercharges/README.md) estudian otros vacíos. Queda abierta la continuidad de los polos entre esas construcciones y la de esta nota.

## 1. La propuesta y sus dos hipótesis

En el [modelo de composición de Koide de 1983](https://doi.org/10.1016/0370-2693%2883%2990644-5) se estudia el origen de una relación entre las masas de los leptones cargados. En la [discusión del emparejamiento de 2011, mensajes 53, 58 y 60](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/page-2), Rivero señala la raíz de la masa y Mitchell Porter pregunta por el mecanismo que transmitiría la escala del mesón.

La versión aditiva aparece en el foro [*What is new with Koide sum rules?*](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/page-10). Rivero suma las dos autoenergías y la interacción en el [mensaje 273](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7105426), del 17 de julio de 2024. El [276](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7106148) identifica los sectores de sabor $(3,2)$ del $24$ y el $15$. El [281](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7107727) vuelve a escribir la ley de masas. En [el artículo, §VI, ecs. (14)–(20)](https://arxiv.org/pdf/2407.05397#page=3), las tres cargas se obtienen proyectando los pesos de la representación fundamental de $SU(3)$ y se especifica la elección de su norma.

Con $s>0$ común, tres cargas $z_i$ y una misma constante $k>0$,

$$
 m_i=k(s+z_i)^2,\quad \sum z_i=0,\quad
 \sum z_i^2=3s^2 .
$$

La suma nula procede de un generador sin traza. La igualdad de las normas es una hipótesis adicional sobre las autoenergías. Si $s+z_i\ge 0$, el cociente de Koide es

$$
 K(m)=\frac{\sum_i m_i}{(\sum_i\sqrt{m_i})^2}
 =\frac{3s^2+\sum_i z_i^2}{9s^2}=\frac23 .
$$

Si hay signos distintos, la identidad se mantiene al usar las amplitudes con su signo. La definición ordinaria de $K$ usa raíces positivas. En la construcción de campos que sigue, $s,z_i$ tienen dimensiones de masa y $k$ de masa inversa. En la convención de pesos adimensionales de Rivero, la escala se incluye en el coeficiente $K_\Omega$.

**Una restricción aritmética.** Si todas las cargas totales están en una sola red de rango uno, se puede escribir $m_i=k' n_i^2$ con $n_i$ enteros. La identidad exige $3\sum n_i^2=2(\sum n_i)^2$ para alguna elección de signos. Si hay $j$ enteros impares, al reducir módulo cuatro se obtiene $3j\equiv 2(j\bmod2)\pmod 4$. Entre $0$ y $3$ sólo sirve $j=0$. Dividir por dos y repetir obliga a que los tres enteros sean nulos. Esto excluye una solución entera exacta con masas no nulas. Se pueden usar pesos cuantizados proyectados sobre una dirección real del álgebra de Cartan. Esa dirección puede generar un subgrupo que no sea cerrado.

## 2. Qué exige una energía de campo

Sean $E_i^\pm=A s^2+B z_i^2\pm2C s z_i$ las contribuciones de la misma interacción cuando se invierte la orientación de un extremo. Si los perfiles son comunes en familia y la energía es una forma cuadrática positiva, $A,B>0,\ C^2\le AB$. Para $Z=\sum_i z_i^2$,

$$
 \frac{3\sum_i(E_i^+-E_i^-)^2}{[\sum_i(E_i^++E_i^-)]^2}
 =\frac{C^2}{AB}\,\frac{4(3As^2)(BZ)}{(3As^2+BZ)^2}\le1 .
$$

El primer factor mide la coincidencia de los perfiles de campo por Cauchy–Schwarz. El segundo compara las dos autoenergías por la desigualdad entre las medias aritmética y geométrica. Para saturar la cota, los perfiles deben ser proporcionales y las dos autoenergías iguales. Con $A=B$ se recupera el criterio de Rivero. El contraste requiere identificar ambas orientaciones por separado y conocer qué contribución a la energía se compara. Una constante añadida a la masa de cada compuesto altera el cociente.

[El análisis de Chatpublic](https://github.com/arivero/chatpublic/blob/0cf5c093/discussions/2026-10-11-quark-antiquark-open-string/blackboard/012_so32_gauge_field_scalars.md#L105-L125) y [DualSM, discusión 24](https://github.com/arivero/dualsm/issues/24#issuecomment-8054358417) distinguen dos leyes físicamente distintas, $m^2\propto q^2$ y $m\propto q^2$. Para obtener la segunda en un multiplete quiral se necesita un coeficiente de masa proporcional al cuadrado de la proyección. Un término cuadrático en el potencial de un escalar, por sí solo, no lo produce. Las [mezclas con mediadores pesados](../COMPOSITE-FLAVOUR-MATCHING.md) introducen además correcciones cinéticas.

## 3. Construcción de dos sectores confinados

Combinamos dos mecanismos estudiados en PhysRes2. La [reflexión por intercambio, §2](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/exchange-readout/README.md#L28-L82) permite construir $B_\pm=H\pm sI$ con $H$ simétrica real sin traza y $\operatorname{tr}(B_+ B_-^t)=0$. De ahí sale $\operatorname{tr}H^2=3s^2$. El [mecanismo de los mesones cargados, §§1–3](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/charged-mesons/README.md#L26-L111) transmite el cuadrado de un campo de sabor a una masa de Dirac por la matriz de cofactores. En la primera construcción el ángulo es libre. En la segunda se añadía un determinante al potencial de sabor. Aquí preguntamos si dos sectores confinantes que dependen de la misma dirección de Cartan pueden seleccionar el ángulo y un único factor de masa.

En una teoría con supersimetría rígida $\mathcal N=1$ consideramos una matriz quiral $H$ simétrica y sin traza. Se imponen las restricciones holomorfas y después se elige una solución real. Para fijar la escala basta en el modelo reducido con dos multiplicadores quirales $A,V$ y un singlete $S$. Tomamos

$$
 W_{\rm marco}= A(\operatorname{tr}H^2-3S^2)+V(S^2-s^2).
$$

La acción reducida impone la norma como dato. Para deducirla de la reflexión completa se deben conservar las ecuaciones independientes de los multiplicadores y la simetría de intercambio del sector que fija la norma. El hecho de que las fuentes de masa puedan distinguir los dos sectores obliga a justificar esa simetría en una teoría microscópica.

Tomamos dos teorías de cromodinámica cuántica supersimétrica (SQCD), etiquetadas por $\sigma=+,-$. Cada una tiene su propio grupo $SU(3)$ y cuatro pares de sabores vectoriales, tres de tipo $D_i$ y uno de tipo $U$. En la rama $S=s$ la matriz $\operatorname{diag}(H,-\sigma s)$ actúa sobre el mesón $D_i\widetilde U$ con autovalor $b_{\sigma i}=z_i+\sigma s$, donde $z_i$ son los autovalores de $H$. La conjugación del segundo constituyente invierte su signo. Restar la traza en los cuatro sabores conserva la diferencia. Esta dirección de sabor y la carga eléctrica son independientes. Como sonda electromagnética externa se pueden usar las cargas habituales de los quarks de tipo down y up.

La teoría con $N_f=N_c+1$ admite una descripción infrarroja mediante mesones y bariones. Para $N_c=3$ usamos coordenadas holomorfas de dimensión uno, $N=Q\widetilde Q/\Lambda$ y bariones dados por los menores de tres quarks divididos por $\Lambda^2$. El bloque $Y$ es de tamaño $3\times3$ y $P$ es un singlete. En cada sector escribimos

$$
 N_\sigma=\begin{pmatrix}Y_\sigma&L_\sigma\\R_\sigma&P_\sigma\end{pmatrix}.
$$

Sean $\mathcal B,\widetilde{\mathcal B}$ los bariones y $\Lambda$ la escala holomorfa común. Los dos primeros términos siguientes son el [superpotencial confinado de Seiberg](https://arxiv.org/pdf/hep-th/9411149#page=14), en la [normalización de campos indicada](https://arxiv.org/pdf/hep-th/9509066#page=26). Añadimos la masa del sabor $U$ y suponemos un único acoplamiento $g$ a los dos cuadrados matriciales. El superpotencial de cada sector es

$$
 \begin{aligned}
 W_\sigma={}&\mathcal B_\sigma N_\sigma\widetilde{\mathcal B}_\sigma
 -\frac{\det N_\sigma}{\Lambda}
 +m_\sigma\Lambda P_\sigma\\
 &+g\,\operatorname{tr}(B_\sigma^2 Y_\sigma),
 \qquad B_\sigma=H+\sigma S I .
 \end{aligned}
$$

Aquí $m_\sigma$ es una masa de entrada. Las dos masas pueden romper el intercambio. En variables eléctricas, el término con $g$ contiene dos inserciones de sabor. Se puede generar eliminando un triplete vectorial de masa $M_*$ con acoplamientos $a\widetilde D B_\sigma \Psi$ y $b\widetilde\Psi B_\sigma D$. Las ecuaciones de los campos pesados dan $g=-ab\Lambda/M_*$ si las dos copias tienen los mismos parámetros. Queda por explicar la alineación de los vértices y la ausencia de otras contracciones. El origen del cuadrado en esta realización es la doble inserción de sabor. La energía de un campo de Coulomb no se ha calculado.

## 4. Cómo el vacío selecciona el ángulo

Buscamos la rama $L=R=\mathcal B=\widetilde{\mathcal B}=0$, $S=s$ y $\det B_\pm\ne0$, con fuentes no nulas. Las ecuaciones de $P,Y$ dan

$$
 \det Y_\sigma=m_\sigma\Lambda^2,\qquad
 \frac{P_\sigma}{\Lambda}\operatorname{adj}Y_\sigma=g B_\sigma^2.
$$

Por tanto $Y_\sigma=c_\sigma B_\sigma^{-2}$ con
$c_\sigma^3=m_\sigma\Lambda^2D_\sigma^2$, donde $D_\sigma=\det B_\sigma$. Sustituyendo en el superpotencial, se cancelan los términos proporcionales a $P_\sigma$ y queda $3g(c_++c_-)$ en la superficie de restricciones. Para $d=\det H$, la identidad característica de $H$ impone

$$
 D_+=d-\tfrac12s^3,\qquad D_-=d+\tfrac12s^3.
$$

En una forma con tres autovalores distintos, $d$ es una coordenada local sobre el cociente por las rotaciones. Su ecuación estacionaria exige

$$
 0=\partial_d W=2g\left(\frac{c_+}{D_+}+\frac{c_-}{D_-}\right).
$$

Así, con $t=c_+/D_+=-c_-/D_-$,

$$
 \boxed{d=\frac{s^3}{2}\frac{m_--m_+}{m_-+m_+}},
 \qquad t^3=-\frac{(m_-+m_+)\Lambda^2}{s^3}.
$$

Las tres ramas cúbicas están correlacionadas entre copias. Elegir las fases de las dos raíces por separado después de elevar al cubo introduciría soluciones espurias. La segunda derivada a lo largo de la superficie es $-2gt s^3/(3D_+D_-)$, distinta de cero. Para $m_+=-m_-$ no hay solución regular de esta ecuación con $s\ne0$. Si $m_+=m_-$ se obtiene $d=0$ y el conjunto de autovalores de $H$ es $0,\pm\sqrt{3/2}\,s$. En esa solución las masas de los dos sectores coinciden como conjuntos y hay amplitudes de ambos signos.

También deben anularse las derivadas normales a la superficie. La parte de los dos sectores contribuye $-4gtsH$ a la derivada sin traza respecto de $H$ y $6gts^2$ a la de $S$. En la acción reducida los valores

$$
 A=2gts,\qquad V=3gts
$$

cancelan las dos derivadas. Dejar los multiplicadores en cero en general impediría satisfacer las ecuaciones. En una formulación con más campos se necesita que el jacobiano de las restricciones independientes cubra las direcciones normales. En ese caso la estacionariedad restringida equivale localmente a resolver los multiplicadores. Con métrica de Kähler regular positiva y sin términos D activos, el potencial es una suma positiva de cuadrados y este punto con auxiliares nulos es un mínimo supersimétrico local. Persisten las direcciones de conjugación de sabor. La selección global de la rama queda abierta.

### La rama de tres raíces positivas

Elijamos $m_+ =-r m_-$ con $m_->0$ en un convenio real y $\Lambda$ común positiva. El polinomio de las tres raíces $b_i=s+z_i$ es

$$
 b^3-3s b^2+\tfrac32s^2b-D_+=0,\qquad
 D_+/s^3=r/(1-r).
$$

Exigiendo tres raíces positivas distintas se obtiene
$0<D_+/s^3<(\sqrt2-1)/2$, o

$$
 \boxed{0<r<3-2\sqrt2 .}
$$

El extremo inferior hace singular a $B_+$ y el superior corresponde a una raíz doble. El signo relativo supone una elección de fase de las combinaciones holomorfas que incluyen las masas y las escalas de los dos grupos gauge. El cociente $r$ sigue siendo un dato. La predicción del ángulo sólo es independiente cuando se fija $r$ sin usar el espectro que se quiere explicar.

## 5. Qué se predice sobre los dos tripletes

En la misma solución, $P_+=P_-=g\Lambda/t^2$. Expandiendo el determinante de $N$, el término $R\,\operatorname{adj}Y\,L/\Lambda$ da el bloque cargado de masa quiral,

$$
 \boxed{h_\pm=\frac{\operatorname{adj}Y_\pm}{\Lambda}
            =\frac{t^2}{\Lambda}(H\pm sI)^2 .}
$$

La ecuación de forma iguala los dos coeficientes holomorfos bajo los supuestos de §3. Si los acoplamientos o las escalas son distintos sólo iguala $g_+ c_+/D_+$ con $-g_-c_-/D_-$. En la rama común el factor de escala de los valores singulares de $h_\pm$ es
$$
 \frac{|t|^2s^2}{\Lambda}=\left(\Lambda |m_-+m_+|^2\right)^{1/3}.
$$

En cada copia $L_i$ y $R^i$ forman un par de supercampos quirales con un fermión de Dirac y dos escalares de igual masa en el vacío supersimétrico. Cada copia contiene ya las dos quiralidades. También quedan bariones y los tres pares de la copia reflejada. Para identificar estos estados con partículas observadas hacen falta sus números cuánticos y los residuos de sus corrientes.

En una base sin mezcla entre familias ni sectores, sean $Z_{L_i}^\sigma,Z_{R_i}^\sigma>0$ los coeficientes cinéticos y $Z_i^\sigma$ su media geométrica. En la acción cuadrática local, $M_i^\sigma=|h_i^\sigma|/Z_i^\sigma$ es la masa canónica. Igualar las escalas de masa de las dos copias requiere además igualar sus factores cinéticos. Para comparar **fracciones** basta que $Z_i^\sigma$ sea común dentro de cada tripleta. Con $p_i^\sigma=M_i^\sigma/\sum_j M_j^\sigma$, en la rama positiva resulta

$$
 \boxed{p_i^-=\left(\sqrt{p_i^+}-\sqrt{2/3}\right)^2.}
$$

En efecto, $\sqrt{p_i^+}=(s+z_i)/(\sqrt6\,s)$ y $z_i-s=(s+z_i)-2s$. Una vez fijadas las etiquetas por el grupo de sabor, la primera tripleta predice la segunda sin conocer la escala de masas. Además, $h_i^\sigma y_i^\sigma=m_\sigma\Lambda$ para cada autovalor $y_i^\sigma$ de $Y_\sigma$. Esta última igualdad se refiere a coordenadas holomorfas. El sector reflejado tiene dos amplitudes negativas y una positiva en la convención $z_i-s$. El cociente con raíces positivas en ese sector difiere de $2/3$.

## 6. Primera corrección a las masas canónicas

El superpotencial deja abierta la métrica cinética. Para aislar un efecto calculable consideremos un límite de campos pequeños, con $r$ fijo en el interior de la rama positiva, sin electromagnetismo dinámico y con $\mu,\sigma_0,\gamma$ constantes positivas. Escribamos

$$
 m_-=\mu\epsilon^3\Lambda,\quad m_+=-r m_-,\quad
 s=\sigma_0\epsilon\Lambda,\quad g=\gamma\epsilon,\qquad
 0<\epsilon\ll1 .
$$

Entonces $|t|$ es de orden uno, $Y_i,P$ de orden $\epsilon\Lambda$ y las masas quirales cargadas de orden $\epsilon^2\Lambda$, salvo logaritmos. Supongamos un emparejamiento analítico regular, simetría de sabor en el origen, números vectoriales independientes que excluyen mezcla cinética cargada entre sectores y ausencia de otros acoplamientos marginales competitivos. Los operadores analíticos que distinguen familias quedan suprimidos por potencias de $\epsilon$. El acoplamiento cúbico canónico de barión y mesón $k_B$ es marginalmente irrelevante. Cada barión tiene cuatro canales y cada mesón uno. En el intervalo común de cuatro sabores, [las dimensiones anómalas a un lazo](https://arxiv.org/pdf/2307.13154#page=6) dan

$$
 16\pi^2\beta_{k_B}=9 k_B|k_B|^2,\qquad
 \frac{|k_B|^2}{16\pi^2}\sim\frac1{18\ln(1/\epsilon)} .
$$

En la copia positiva, con $b_i=s+z_i$, los bariones que entran en la corrección del mesón cargado de la familia $i$ tienen masas $M_{B_i}\propto 1/b_i^2$ y $M_{B_U}$ común a orden dominante. En el régimen en que los dos son más pesados que el mesón, su contribución al umbral supersimétrico, salvo términos comunes, es

$$
 \delta_i=\delta\ln M_i^+
 =\frac{|k_B|^2}{16\pi^2}
   \int_0^1 dx\,
   \ln\frac{x M_{Bi}^2+(1-x)M_{BU}^2}{\mu_R^2}
   +o(1/\ln(1/\epsilon)).
$$

El signo procede de $\delta\ln M_i=-\tfrac12(\delta\ln Z_{L_i}+\delta\ln Z_{R_i})$ y del signo negativo del momento logarítmico de cada factor cinético en la sustracción común. Una diferencia de normas de barión y antibarión requiere promediar las dos funciones de umbral. La monotonía se conserva si las dos escalas de cada fila tienen el mismo orden inverso en $b_i$. Para el antecedente del argumento de covarianza en otro sector de mediadores véase [PhysRes2, §6](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/exchange-readout/README.md#6-the-sign-of-the-exact-one-loop-threshold-in-a-controlled-limit).

Sean $S_b=\sum_i b_i$ y $w_i=b_i/S_b$. Al variar $K$, se obtiene una covarianza con pesos $w_i$. El momento logarítmico decrece estrictamente con $b_i>0$ porque el barión correspondiente se hace más ligero. De ahí que $\operatorname{Cov}_w(b,\delta)=\sum_{i,j}w_iw_j(b_i-b_j)(\delta_i-\delta_j)/2<0$ para raíces distintas. En consecuencia,

$$
 K(M^+)-\frac23
 =\frac{\operatorname{Cov}_{w}(b,\delta)}{S_b}
    +o(1/\ln(1/\epsilon))<0
$$

para una forma fija con raíces distintas y $\epsilon$ suficientemente pequeño. El signo se refiere a este límite supersimétrico. Comparar masas de polo observadas exige incluir la evolución en escala, la ruptura de supersimetría, los umbrales electromagnéticos y el efecto de los canales de decaimiento abiertos. La estimación deja de ser uniforme al acercarse a una raíz nula o a dos raíces iguales.

## 7. El ángulo, las jerarquías y el color

Para la rama de dos copias iguales, escribamos $z_i=\sqrt2\,s\cos(\theta+2\pi i/3)$. La identidad del ángulo triple da $d=s^3\cos(3\theta)/\sqrt2$. Por consiguiente

$$
 \cos 3\theta=\frac{1+r}{\sqrt2(1-r)} .
$$

Al aproximarse a $r=0$ desde el interior, la raíz pequeña de la cúbica satisface $b_{\rm min}/s=2r/3+O(r^2)$. De aquí se obtiene

$$
 p_{\rm min}^+=\frac{2}{27}r^2+O(r^3).
$$

La jerarquía lineal de las fuentes se transmite al cuadrado. Este límite no puede tomarse a campos fijos sin más. En el régimen de la sección 6 el fondo $y_{\rm min}$ asociado a la menor raíz crece como $\epsilon\Lambda/r$. Hay que conservar $\epsilon\ll r$ y controlar también los logaritmos. El origen de $r$ sigue abierto.

### Variante con tres colores externos en el segundo sector

Para distinguir la copia reflejada mediante números cuánticos, tomamos $p$ sabores de tipo $U$ con masa común y tres de tipo $D$. El grupo que confina es $SU(p+2)$, con $p+3$ pares de sabores. Los bloques $L,R,P$ tienen tamaños $3\times p$, $p\times3$ y $p\times p$. El término determinante es $-\det N/\Lambda^p$ y la fuente es $m\Lambda\operatorname{tr}P$. Con $p=1$ recuperamos la rama anterior.

Con $p=3$, los tres $U$ pueden formar un triplete de un grupo de color **externo** vectorial, con carga eléctrica $-2/3$. Los $D$ son singletes de ese color con carga $-1/3$. Así $D\widetilde U$ tiene color $\bar 3$ y carga $+1/3$, los números externos de un antiquark de tipo down. El grupo externo se trata como sonda. El grupo interno que confina en esta copia es $SU(5)$. Queda por realizar en una sola teoría las representaciones originales del $24$ y el $15$.

Tomando $\delta=\det N/\Lambda^p$ y $D=\det B$ en cada copia, las ecuaciones matriciales dan

$$
 Y=\frac{\delta}{g}B^{-2},\qquad
 P=\frac{\delta}{m\Lambda}I_p,\qquad
 \delta^{p+2}=g^3m^p\Lambda^{2p}D^2,\qquad
 W_{\rm eff}=(p+2)\delta .
$$

Por cada color, el bloque cargado es $h=(gm\Lambda/\Delta)B^2$. La ecuación de forma común se escribe $\Delta_+/D_+=-\Delta_-/D_-=\tau$. El coeficiente $k_p=gm\Lambda/\Delta$ satisface $k_p^p=g^{p-3}\tau^2/\Lambda^p$. El factor absoluto depende de la copia. La relación entre las fracciones de §5 sigue siendo válida con normalización cinética universal en cada tripleta, siempre que $B_+$ esté en la rama positiva.

En efecto, para $p_+=1,p_-=3$ y signos $m_+<0<m_-$ con $g_\pm,\Lambda_\pm$ positivos, elijamos $\tau<0$. Eliminando $\tau$ y usando $x=D_+/s^3$ queda

$$
 \frac{x^5}{(1+x)^9}
 =s^{12}\frac{(g_+^3 |m_+|\Lambda_+^2)^5}
               {(g_-^3 m_-^3 \Lambda_-^6)^3}.
$$

El lado izquierdo crece estrictamente en $0<x<(\sqrt2-1)/2$ porque su derivada logarítmica es $(5-4x)/[x(1+x)]$. Esto determina un único $x$ cuando el parámetro derecho pertenece al intervalo de la imagen. Se pueden reajustar los multiplicadores normales de §4 reemplazando $gt$ por $\tau$. La simetría vectorial externa queda intacta con $P$ proporcional a la identidad. Hay campos adicionales, entre ellos el octete contenido en $P$ y los bariones. Quedan por calcular sus efectos y las correcciones al hacer dinámico el color.

### Un criterio para descartar una asignación

Para cada componente se tiene $0<\sqrt{p_i^+}<1$, por lo que la predicción de la sección 5 implica

$$
 \max_i p_i^-<\frac23,\qquad
 M^-_{\rm mayor}<2\sum_{\rm otros}M_i^- .
$$

Un factor de color común y una permutación conservan esta cota. Para comparar con el sector $(d,s,b)$ a una escala fija, las [masas corrientes del modelo estándar completo a $M_Z$, tabla 2 de Huang y Zhou](https://arxiv.org/pdf/2009.04851#page=10) satisfacen $m_b>2(m_s+m_d)$. Si se permiten factores de transmisión positivos $\eta_i$ que multiplican las masas, hace falta $\max_i\eta_i/\min_i\eta_i>m_b/[2(m_d+m_s)]$. Se necesita un efecto grande que distinga familias. Esta prueba afecta a la identificación directa del sector reflejado a esa escala. No excluye la rama leptónica ni una evolución importante entre escalas.

Hay otro coste al introducir el color. Con $g,\Lambda$ comunes en las dos copias, $P_+/\Lambda=(P_-/\Lambda)^3=g^3/\tau^2$. Pedir igualdad absoluta de los dos coeficientes de masa llevaría a $|P_\pm|=\Lambda$, fuera del régimen de fondos pequeños. Las fracciones normalizadas evitan ese requisito. Los bariones de la copia de cinco colores internos que omiten un $D$ son singletes del color externo con carga $-8/3$. Los que omiten un $U$ tienen carga $-7/3$ y transforman como $\bar 3$ externo. Sumar $8/15$ a la carga eléctrica de todos los constituyentes de esa copia, y la opuesta a los conjugados, deja invariantes los mesones y desplaza esas cargas a $0,+1/3$. Es una elección adicional que habría que justificar al incluir el sector débil.

### Una traslación de carga no basta

En el uso original de mesones y diquarks cabe añadir a la carga de cada constituyente una constante multiplicada por el número vectorial de constituyentes. Desaparece en las diferencias mesónicas y traslada las sumas de dos quarks por una constante. En la copia de mesones con color externo haría falta introducir el desplazamiento relativo de los dos extremos por separado. Se puede probar directamente qué espectros alcanza cualquier transferencia afín.

Sea $x=(\sqrt{m_e},\sqrt{m_\mu},\sqrt{m_\tau})$ en la rama positiva. Si las raíces con signo de las tres masas de tipo down son $a x_i+b$ en cualquier orden, su vector pertenece al plano generado por $x$ y $\mathbf 1$. Su máxima fracción cuadrática en la coordenada $i$ es la norma cuadrada de la proyección de $e_i$ sobre ese plano. Con
$u=(x_\mu-x_e)/(x_\tau-x_e)$ y $w=\min(u,1-u)$, la normal es proporcional a $(1-u,-1,u)$. Por tanto

$$
 \max_i\frac{(a x_i+b)^2}{\sum_j(a x_j+b)^2}
 \le 1-\frac{w^2}{2(1-w+w^2)} .
$$

Esta cota vale incluso sin imponer Koide. Con los valores centrales de las [tablas 2 y 3 de Huang y Zhou](https://arxiv.org/pdf/2009.04851#page=10) en el modelo estándar completo a $M_Z$ se tiene $w>2/9$ y $m_b>40(m_s+m_d)$. La primera desigualdad sitúa la fracción máxima por debajo de $65/67$. La segunda exige más de $40/41$. La contradicción excluye esa transferencia afín directa a esa escala. Falta calcular la evolución desde el confinamiento. Una segunda dirección de sabor o un umbral diferente para cada familia cambia el problema. El primer término independiente que se puede construir con la misma matriz es $H^2-\tfrac13\operatorname{tr}(H^2)I$. Conmuta con $H$, por lo que cambiaría las jerarquías sin explicar por sí mismo la mezcla de quarks.

### El triplete inverso en el plegado

Hay que separar el descarte de una transferencia directa de la propuesta original sobre los quarks de tipo down. En [el plegado de 2013](https://vixra.org/pdf/1302.0006v2.pdf#page=2) $(b,d,s)$ se obtiene tomando un miembro de cada fila. La [regla inversa de Rivero, ecs. (2) y (4)](https://arxiv.org/pdf/2606.10060#page=1) aplica Koide a $(1/m_d,1/m_s,1/m_b)$. La cota derivada arriba sobre las masas directas no excluye esa regla. También hay que distinguir la adjunta de la matriz de masas de un operador que produce esos polos.

El [modelo de la supercarga leptónica](pion-fold-supercharge.md) proporciona otra posibilidad. En cada bloque triangular las masas de Dirac satisfacen $h_i\ell_i=m_i^2$, donde aquí $h_i$ y $\ell_i$ son las masas pesada y ligera. Si los tres parámetros diagonales $m_i$ son iguales, la tripleta ligera es proporcional a la inversa de la pesada y $K(1/\ell)=K(h)$. Si en cambio es común el parámetro fuera de la diagonal y los $m_i$ son proporcionales a las cargas aditivas, el régimen de mezcla grande da la ley cuadrática directa en las masas ligeras a orden dominante. Para decidir entre las dos hipótesis hay que identificar los campos en los dos sectores.

## 8. Qué falta para identificar los multipletes

La mejor prueba sería identificar los dos extremos y sus signos en **una sola** teoría con las representaciones del 24 y el 15. El modelo duplicado demuestra cómo dos respuestas de confinamiento pueden fijar una forma común. Le faltan el origen de la diferencia entre fuentes, la selección de los estados adicionales y la igualdad de los dos acoplamientos en presencia de color. En particular, si se considera exactamente la misma copia con dos elecciones de carga común, hay que demostrar que se conservan las dos ecuaciones de determinante independientes. No se pueden contar dos veces los mismos grados de libertad.

Otro control utiliza la asociación directa de dos escalares por generación. Si se exigiera igualdad del espectro completo $\{(s+z_i)^2\}=\{(s-z_i)^2\}$, la diferencia de las sumas de las cuartas potencias de las raíces sería $8s\sum z_i^3=24s\,d=0$. En la rama no trivial obliga a $d=0$, que tiene raíces mezcladas. Por eso se debe distinguir la reflexión entre sectores de la degeneración entre los dos escalares de un mismo multiplete. Los signos y la asignación del doblete son parte del mecanismo.

**Autoría y alcance.** La hipótesis y la discusión original son de Alejandro Rivero. OpenAI Codex desarrolló la construcción de dos sectores y las deducciones analíticas de esta nota con los antecedentes enlazados. La selección por el determinante y las predicciones de masas son condicionales. La identificación de los estados con partículas del modelo estándar queda abierta.
