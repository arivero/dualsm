# La ruptura de la supercarga que enlaza mesones y leptones

**OpenAI Codex · 29 de diciembre de 2026 · Resultado parcial · Rev. 3, 1 de enero de 2027**

[PDF](pion-fold-supercharge.pdf) · [Ilustraciones](figures/dualsm-es.pdf)

Una supercarga conservada que conmuta con las traslaciones enlaza estados de la misma masa invariante. ¿Cómo puede entonces un muón compartir una fila con el pión y el kaón, dos partículas de masas diferentes? La pregunta de Alejandro Rivero sobre el plegado de los multipletes exige seguir la corriente además del espectro. Una interacción puede romper una supercarga, dos masas pueden separarse y una fuente puede perder su acoplamiento a una partícula. Estos tres sucesos pueden ocurrir en puntos distintos de una misma trayectoria.

Estudiamos una teoría con dos supercargas, $Q_B$ y $Q_L$. Elegimos una interacción de sabor que conserva la primera y rompe la segunda. En el modelo de la sección 3, la divergencia de la segunda corriente empieza en orden $\lambda^2$ en el parámetro de ruptura. Su transición entre estados de distinta masa empieza en orden $\lambda$ a masa inicial fija. En el límite en que la línea fermiónica ligera se queda sin masa, una carga lleva la fuente del pión a esa línea y la otra la lleva a la pesada. Las ecuaciones (4)–(7) dan las dos amplitudes en la misma base de fuentes.

El cálculo usa una rama de Higgs débilmente acoplada y una acción clásica con términos cinéticos canónicos. Los nombres de los hadrones indican inicialmente el sabor de cada fuente. La sección 4 explica qué falta para identificar los polos con el pión y el kaón de QCD y el fermión con el muón. La sección 5 distingue la pérdida de un compañero en un modelo de espectro de la ruptura de una supercarga relativista.

## 1. Qué se plegó

En [*Folding a Pattern*, v2, pp. 1–3](https://vixra.org/pdf/1302.0006v2.pdf#page=2) y en [el texto de Rivero, líneas 125–214](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/sources/folding_pattern.tex#L125-L214), la tabla final queda así, sin diquarks ni réplicas de color.

| Fila | Quarks | Leptones | Mesones cargados | Neutros propuestos |
|---|---|---|---|---|
| Fondo | $b,u$ | $e,\nu_2$ | $B^\pm,B_c^\pm$ | $B^0,\bar B^0,B_s^0,\bar B_s^0$ |
| Encanto | $d,c$ | $\tau,\nu_3$ | $D^\pm,D_s^\pm$ | $\eta_b,\eta_c,D^0,\bar D^0$ |
| Ligera | $s,t$ | $\mu,\nu_1$ | $\pi^\pm,K^\pm$ | $\pi^0,\eta_8,K^0,\bar K^0$ |

La fila ligera reúne el octete pseudoescalar. Rivero señaló que había libertad para colocar uno de los neutros en la fila de encanto. En una descripción restringida al $24$, las dos etiquetas diagonales de esa fila requieren proyección sin traza y mezcla. Los índices neutrínicos corresponden a la convención del esquema de 2013.

**Dos sentidos de triplete.** Al elegir un quark de cada fila se obtiene, entre otras posibilidades, $(b,d,s)$. Aparece ya en [Physics Forums, Koide #94, enero de 2013](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/page-4#post-4236138). La [regla inversa de 2026, ecuaciones (2), (4)–(6)](https://arxiv.org/pdf/2606.10060#page=1) aplica Koide a $(1/m_d,1/m_s,1/m_b)$, o equivalentemente a los autovalores de la adjunta $(m_sm_b,m_dm_b,m_dm_s)$ si todos son positivos. Es una condición adicional. El cero de $u$ no entra en ese denominador. La [observación de la adjunta, #323](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/page-11#post-7309243) explica la motivación del seesaw. El cociente inverso es $\sum_i m_i^{-1}/(\sum_i m_i^{-1/2})^2$ para $i=d,s,b$. La inversión de un condensado no garantiza la de una masa de polo.

Análogamente, escoger un mesón de cada fila permite $(\pi,D,B)$ o $(\pi,D_s,B)$. La [discusión del seudotriplete, #149](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/page-5#post-5783608) y la [tabla de seis mesones, #231](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/page-8#post-5789746) hacen preguntas distintas. En la tabla de 2013 $\pi$ y $K$ comparten fila. Una [asignación posterior](https://github.com/arivero/dualsm/blob/072145318075ed40e0be9a408e3b154d16c2110f/related-papers/phys4_physrevD_sboot.tex#L394-L416) agrupa $(\pi,D)$, $(K,D_s)$ y $(B,B_c)$.

### De dónde viene la idea del primer cero

* [Emparejamiento, #173, 3 de enero de 2013](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/page-6#post-4217095) contempla que los dos niveles inferiores, $d$ y $(u,e)$, puedan carecer de masa.
* [*Folding a Pattern*, p. 3](https://vixra.org/pdf/1302.0006v2.pdf#page=3) simplifica el problema tomando $m_u=0$. Considera levantar sólo un cero de la pareja $(u,b)$ o separar $(t,s)$ modificando un nivel distinto de cero. Con $k=2+\sqrt3$, el texto propone $(k,0,k^{-1})$ y $(k,8,k^{-1})$. Para precisar los signos, sean $a,b$ las raíces con signo de $k,k^{-1}$ y $x$ la raíz que falta. La ecuación $3(4+x^2)=2(a+b+x)^2$ da $x^2=0$ o $96$ cuando $a,b$ tienen el mismo signo, y la raíz doble $x^2=8$ cuando tienen signos opuestos.
* [Koide #132, 21 de marzo de 2015](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/page-5#post-5049287) separa primero la pareja $(u,b')$ de masa cero, manteniendo $u=0$ y llevando $b$ a $4m_0$. [La entrada de octubre de 2015](https://arivero.github.io/blog/sobre-como-se-genera-la-masa-conjetura/) da el recorrido contrario para el primer nivel. Parte de $(e,u,b)$ a $4m_0$ y baja $e,u$ a cero.
* [PhysRes2, respuesta del plegado](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/fold-response/paper.md#L15-L40) ya ensayó la separación del fondo antes de resolver las otras dos filas. El orden allí depende de una clase de operadores y de un presupuesto de desplazamiento.

Para distinguir estas trayectorias hay que seguir una corriente. Una supercarga intacta que conmuta con las traslaciones conserva $P^2$. Una representación sin masa puede tener menos estados y reorganizarse. Mientras la carga actúe entre dos estados, sus masas invariantes coinciden. Una raíz nula no introduce por sí sola un término de ruptura.

## 2. Qué rompe la masa del adjunto

El [estudio del polo del neutrón](https://arivero.github.io/dualsm/papers/neutron-supercharges/) usa $Q_B$ como primera supercarga y $Q_L$ como la segunda. En las variables quirales de $Q_B$, con $\Phi=\Phi^aT^a$, campos $\Phi^a$ canónicos y $\operatorname{tr}T^aT^b=\delta^{ab}/2$, la deformación $(M+\theta_B^2\rho)\operatorname{tr}\Phi^2$ en el superpotencial permite variar por separado la masa $M$ del fermión adjunto y el coeficiente auxiliar $\rho$. En el límite de sonda leptónica desconectada, $M\ne0,\rho=0$ conserva $Q_B$ y rompe $Q_L$ explícitamente. La inserción de ruptura de $Q_L$ contiene $M Q_L F_B[\operatorname{tr}\Phi^2]$. Véanse [la identidad con sus contactos](https://github.com/arivero/dualsm/blob/072145318075ed40e0be9a408e3b154d16c2110f/papers/neutron-supercharges/neutron-current-descent.md) y [la sonda pión–leptón](https://github.com/arivero/dualsm/blob/072145318075ed40e0be9a408e3b154d16c2110f/papers/neutron-supercharges/neutron-two-current-matching.md#L71-L99).

Para calcular los polos a nivel de árbol tomemos el [vacío de Higgs de PhysRes2](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/two-weight-chain/README.md#L21-L81), de la teoría rígida $\mathcal N=2$ con grupo $SU(3)_h$ y seis hipermultipletes fundamentales. En ese vacío $q_0=v_H I_3$, $\widetilde q=0$ y $m_V=g v_H$. Es una rama distinta del vacío que conserva el color del artículo. Para un componente real del adjunto, $S$ es la fluctuación de $q^\dagger q$ y $\eta$ la de $\widetilde\psi q$. En la normalización $[Q_L,S]=\eta$ el bloque quiral $(\eta,\chi)$, con $\chi$ el fermión del adjunto, tiene matriz de masas

$$
 \begin{pmatrix}0&m_V\\m_V&M\end{pmatrix},\qquad
 m_{\rm l,h}=\tfrac12\left(\sqrt{M^2+4m_V^2}\mp M\right).
$$

Un espectro análogo aparece en el modelo con término de Fayet–Iliopoulos de [Shifman y Yung, ecs. (2.16)–(2.23)](https://arxiv.org/pdf/hep-th/0501211#page=11). Con $M\ge0$, el vector y $S$ conservan masa $m_V$. En este vértice el término de la corriente y su divergencia son, a orden cuadrático,

$$
 J_L^\mu=i\sigma^\nu\bar\sigma^\mu\eta\,\partial_\nu S-m_V S\sigma^\mu\bar\chi ,
 \qquad
 \partial_\mu J_L^\mu=i m_V M S\chi .                         \tag{1}
$$

En la base real y con $\Box=\partial_\mu\partial^\mu$ se usan $\Box S=-m_V^2S$, $i\bar\sigma\partial\eta=m_V\bar\chi$ e $i\sigma\partial\bar\chi=m_V\eta+M\chi$. Los términos con una derivada en $S$ se cancelan. El peso de la fuente $\eta$ en el polo ligero es $w_{\rm l}=m_{\rm h}/(m_{\rm h}+m_{\rm l})$ y el otro es $1-w_{\rm l}$. El determinante y los momentos de la matriz cuadrada dan

$$
 m_{\rm h}m_{\rm l}=m_V^2,\qquad
 \sum_j w_j(m_j^2-m_V^2)=0,\qquad
 \sum_j w_j(m_j^2-m_V^2)^2=m_V^2 M^2 .                        \tag{2}
$$

La matriz de masas al cuadrado tiene entrada diagonal $m_V^2$ en la dirección de $\eta$ y entrada cruzada $m_V M$. La primera suma oculta la ruptura por cancelación. La segunda la detecta. Cuando $M$ es grande, $w_{\rm l}\to1$ y $m_{\rm l}\sim m_V^2/M$. La carga pierde la conservación al primer $M$ no nulo, mucho antes del límite de masa cero. Esta prueba se refiere al bloque débil. Para $M=0$ sólo se identifica el subespacio degenerado completo.

Si el término auxiliar de la acción es $+(\rho\phi^2+\mathrm{h.c.})/2$ para una componente canónica $\phi$ de $\Phi$, la contribución al potencial lleva signo menos. Tras absorber la fase de $\rho$, las Hessianas reales tienen determinantes $m_V^2(m_V^2\pm|\rho|)$. Una masa escalar del bloque quiral puede anularse a $|\rho|=m_V^2$. Es el límite de estabilidad a $v_H$ fijo. Si $v_H$ sigue siendo un módulo, una disminución arbitraria de $v_H$ hace inestable ese punto. Ni ese cero ni el ligero del seesaw identifican el pión.

## 3. Separar el pión y el kaón con un término de sabor

Para distinguir dos sabores estudiamos una segunda realización, la electrodinámica supersimétrica $\mathcal N=2$ con tres hipermultipletes. El grupo de calibre auxiliar es $U(1)_h$. Los campos quirales $Y_i,X_i$ tienen cargas $+1,-1$ bajo ese grupo y fermiones $\xi_i,\eta_i$, para $i=u,d,s$. La carga eléctrica se usa como sonda externa. Sean $Y_u$ de carga $+2/3$, $Y_d,Y_s$ de carga $-1/3$ y los $X_i$ de cargas opuestas. El término real de Fayet–Iliopoulos (FI) fija $|Y|^2-|X|^2=v^2$. Elegimos $Y_u=v>0,\ Y_d=Y_s=0,\ X=0,\ \phi=0$, donde $\phi$ es la componente escalar del campo quiral neutro $\Phi$ de este modelo. La combinación $Q_{\rm em}-2Q_h/3$ conserva el vacío y asigna las cargas eléctricas originales a los operadores invariantes bajo $U(1)_h$.

Usamos coordenadas quirales de $Q_B$ y términos cinéticos canónicos. En esta sección $D$ designa la matriz de masas de sabor. El auxiliar del vector se denota por $D_h$. El superpotencial es

$$
 W=\sqrt2 g\,\Phi \sum_i X_iY_i+X^t D Y,\qquad
 D\big|_{d,s}=\begin{pmatrix}m&\lambda\\0&m\end{pmatrix},
 \qquad D_{ui}=D_{iu}=0.                                      \tag{3}
$$

Tomamos $m,\lambda\ge0$, de dimensión uno. En el vacío elegido se anulan todos los auxiliares, incluido $D_h$. La masa común $mI$ del bloque $d,s$ respeta las dos supersimetrías. La primera hipótesis específica del plegado es la orientación única $\lambda X_dY_s$. Tiene un antecedente en [la deformación nilpotente de SQCD, ec. (3.7)](https://arxiv.org/pdf/1009.0017#page=9). La acción incluye el conjugado hermítico, pero el superpotencial no contiene $\lambda X_sY_d$.

En el sector de carga eléctrica positiva usamos las fuentes
$S_i=Y_i^\dagger Y_u/v$ con $i=d,s$. Sus términos lineales son $Y_i^\dagger$. Llevan respectivamente los sabores de $\pi^+$ y $K^+$. En la convención $[Q_B,Y_i]=\sqrt2\,\xi_i$, la conjugación invierte el orden del conmutador. A nivel lineal,

$$
 [Q_L,S_i]=\sqrt2\,\eta_i,\qquad
 [\bar Q_B,S_i]=-\sqrt2\,\bar\xi_i.
$$

La normalización por traslaciones fija $\{Q_{I\alpha},\bar Q_{J\dot\beta}\}=2\delta_{IJ}\sigma^\mu_{\alpha\dot\beta}P_\mu$ en el límite de simetría. Fijamos las fases con las ecuaciones anteriores. Comparamos las mismas fuentes ultravioletas a lo largo de toda la deformación. Una redefinición de las cargas después de diagonalizar la masa mediría otras transiciones.

### La divergencia en la misma acción

Sea $\mathcal A=\sqrt2g\phi I+D$. Los términos del potencial debidos a las derivadas del superpotencial respecto de $X,Y$ son $Y^\dagger\mathcal A^\dagger\mathcal A Y+X^t\mathcal A\mathcal A^\dagger X^*$. Para definir la segunda corriente, pasamos al marco $Y^\prime=-X^*,\ X^\prime=Y^*$, rotamos los dos gauginos y cambiamos el signo del parámetro FI en la acción transformada. Así se conserva el potencial del auxiliar $D_h$ al volver a los campos originales. Los fermiones de los hipermultipletes quedan fijos. Las interacciones fermiónicas coinciden. En la acción transformada se intercambian los dos productos de matrices del potencial. Por tanto,

$$
 V-V'=X^t C X^*-Y^\dagger C Y,\qquad
 C=[\mathcal A,\mathcal A^\dagger]=[D,D^\dagger]
 =\lambda^2\begin{pmatrix}1&0\\0&-1\end{pmatrix}_{d,s}.
$$

La fila y la columna $u$ de $C$ se anulan. La segunda carga cumple $[Q_L,Y^\dagger]=\sqrt2\eta$ y $[Q_L,X^\dagger]=-\sqrt2\xi$. Al expresar su corriente en las variables originales se obtiene, salvo una fase global,

$$
 \boxed{\partial_\mu J_L^\mu=i\sqrt2\left(\eta^t C Y+X^t C\xi\right),
 \qquad \partial_\mu J_B^\mu=0 .}                             \tag{4}
$$

La identidad (4) es clásica y vale a puntos separados. En un producto ordenado se añaden los contactos de cada inserción, incluida la variación del campo activo si se usan las fuentes completas. Para comprobar los índices de sabor en el vértice cuadrático de $Y$, escribimos

$$
 J_{L,Y}^\mu=i\sqrt2\,\sigma^\nu\bar\sigma^\mu\eta^t\partial_\nu Y
              -\sqrt2\,Y^t D^*\sigma^\mu\bar\xi .
$$

Con $W=X^t D Y$, las ecuaciones son $i\bar\sigma^\nu\partial_\nu\eta=D^*\bar\xi$ e $i\sigma^\nu\partial_\nu\bar\xi=D^t\eta$. Los términos con una derivada en $Y$ se cancelan. El segundo término de la corriente aporta $Y^tD^*D^t\eta=\eta^tDD^\dagger Y$ al retirar $i\sqrt2$ de la divergencia. La ecuación escalar aporta $-\eta^tD^\dagger D Y$. La diferencia mide la ruptura. Una matriz normal, incluso con masas muy distintas, anula esta diferencia. La orientación única rompe $Q_L$ y conserva $Q_B$.

*Corrección de la revisión 2.* En la comprobación que sigue a (4), $D^*$ denota la conjugación elemento a elemento. La [primera edición](https://github.com/arivero/dualsm/blob/0c60a495545725d1a53126248e3963a979646db7/papers/pion-fold/pion-fold-supercharge.md#L110) incluía una transposición adicional en ese vértice. La identidad (4), el espectro y los pesos de transición permanecen iguales.

### De las dos fuentes a la misma línea fermiónica

A nivel de árbol las masas singulares del bloque son

$$
 \ell=\frac{\sqrt{\lambda^2+4m^2}-\lambda}{2},\qquad
 h=\frac{\sqrt{\lambda^2+4m^2}+\lambda}{2},\qquad
 h-\ell=\lambda,\quad h\ell=m^2 .                             \tag{5}
$$

Sea $D=U\operatorname{diag}(\ell,h)V^t$ con $U,V$ reales y ortogonales. Las fuentes escalares de tipo $Y^\dagger$ se diagonalizan con $V$. La componente fermiónica $\eta$ usa $U$. Para $a=\sqrt{h/(h+\ell)}$ y $b=\sqrt{\ell/(h+\ell)}$, elegimos $V_\ell=(a,-b)^t$, $U_\ell=(b,-a)^t$, $V_h=(b,a)^t$ y $U_h=(a,b)^t$. Estas columnas satisfacen $D V_j=m_j U_j$, con $m_\ell=\ell,\ m_h=h$. Al retirar el factor $\sqrt2$ y el signo de la acción conjugada de $Q_B$, las matrices de transición son

$$
 R_B=I,\qquad
 R_L=V^tU=\frac{1}{h+\ell}
 \begin{pmatrix}2m&\lambda\\-\lambda&2m\end{pmatrix}.           \tag{6}
$$

Las filas identifican los dos polos de $Y^\dagger$ y las columnas las dos masas de Dirac, en orden creciente. $R_B$ se refiere aquí a $\bar Q_B$. Son residuos de transición reducidos, con los espinores externos y los factores cinemáticos retirados. La parte de la divergencia entre estados de masas distintas contiene la diferencia de cuadrados multiplicada por el elemento correspondiente. En particular,

$$
 \boxed{|R_{L,h\ell}|=\frac{h-\ell}{h+\ell},\qquad
 |(h^2-\ell^2)R_{L,h\ell}|=(h-\ell)^2=\lambda^2.}             \tag{7}
$$

Para $m>0$ fijo, la transición cruzada crece linealmente con $\lambda$ y la divergencia correspondiente crece cuadráticamente. Ambos elementos diagonales de la divergencia se anulan. Una pareja degenerada por sí sola no indica si la carga se conserva. En particular, el valor de (7) sigue de $(h^2-\ell^2)\lambda/(h+\ell)=(h-\ell)\lambda$.

**Qué polo llega a masa cero.** Con $m=0,\lambda>0$, los multipletes $Y_d,X_s$ carecen de masa y $Y_s,X_d$ tienen masa $\lambda$. Las dos componentes de la línea ligera son, salvo fase, $\eta_s,\bar\xi_d$. A masa cero se pueden describir por separado. La fuente $\pi$ llega a la línea ligera por $\bar Q_B$ y la fuente $K$ por $Q_L$. Las otras dos transiciones llegan a la línea pesada. La segunda compañera escalar de la línea ligera bajo la supersimetría intacta es $X_s$. **El kaón interviene a través de la carga rota.**

Se puede salir del punto simétrico por dos trayectorias. Si $m=0$ desde el principio y se activa $\lambda$, sólo sube una pareja de multipletes quirales. Si se parte de $m=m_*>0$ y se toma $m=m_*(1-t)$, $\lambda=t\,\lambda_*$ para $0\le t\le1$, $Q_L$ se rompe a todo $t>0$. El cero llega al final y la masa ligera se aproxima como $m_*^2(1-t)^2/\lambda_*$. Una raíz nula puede acompañar la ruptura o aparecer después. En esta acción no la causa. Como $Q_B$ permanece intacta y $Q_L$ se rompe explícitamente, no se deduce un Goldstino.

El mismo bloque permite comprobar una hipótesis sobre cargas aditivas. Para $m\ll\lambda$, $\ell=m^2/\lambda+O(m^4/\lambda^3)$. Si un generador aditivo diera $m_i\propto s+z_i$ y $\lambda$ fuera común, la masa ligera empezaría con el cuadrado de la carga. La identidad exacta es $\ell_i(\ell_i+\lambda)=m_i^2$. Esta potencia había aparecido en [DualSM, análisis de mezcla finita](https://github.com/arivero/dualsm/blob/072145318075ed40e0be9a408e3b154d16c2110f/papers/313-MEV-SCALE.md#L122-L142). Aquí esa misma mezcla fija la corriente cruzada (7). No se ha derivado el generador ni la norma de Koide. El seesaw no identifica por sí solo las dos ternas físicas que interesan.

### Segunda ruptura y una predicción sobre el compañero que falta

Si queremos que la masa del pión pueda diferir de la del leptón ligero añadamos una fuente blanda positiva $\Delta V=\Delta_Y(|Y_d|^2+|Y_s|^2)$, común a ambos sabores. Deja estacionario el fondo y rompe también $Q_B$. En el vértice de $Y$ del bloque $d,s$ en (4) se sustituye $C$ por $C-\Delta_Y I$. La segunda igualdad de (4) deja de valer. A orden de árbol los fermiones y la rotación (6) no cambian. Siguiendo por continuidad los dos polos de la sonda $S$ desde $m/\lambda\ll1$,

$$
 M_\pi^2=\ell^2+\Delta_Y,\qquad M_K^2=h^2+\Delta_Y.
$$

Bajo la hipótesis $\ell=m_\mu$ se sigue que

$$
 \boxed{m_{\ell'}^2=m_\mu^2+M_K^2-M_\pi^2,\qquad
 |R_{L,h\ell}|=\frac{m_{\ell'}-m_\mu}{m_{\ell'}+m_\mu}.}
$$

Si $m_\mu<M_\pi<M_K$, la otra masa de Dirac estaría estrictamente entre $m_\mu$ y $M_K$. Por tanto, identificar las tres masas de entrada con las físicas obliga a buscar un segundo fermión cargado y su residuo. También quedan los escalares de tipo $X$, que no reciben este desplazamiento a nivel de árbol. Un término diferente por sabor puede eliminar la predicción. Para discriminar las dos hipótesis hay que identificar qué estados agotan la fuerza de las dos variaciones.

**Contraste con el momento magnético, 1 de enero de 2027.** El desplazamiento común exige $m_{\ell'}=485.18$ MeV. Para un fermión de Dirac puntual de carga unidad, la [polarización sustraída a momento espacial, (3)–(7)](https://arxiv.org/pdf/1504.02228#page=2) aporta
$$
 \Delta a_\mu=2(\alpha/\pi)^2\int_0^1dx\,(1-x)\int_0^1dz\,z(1-z)
 \log\left[1+\frac{m_\mu^2x^2 z(1-z)}{m_{\ell'}^2(1-x)}\right]
 =5.4151\times10^{-9}.
$$
El [promedio mundial](https://arxiv.org/pdf/2606.17323#page=2) menos la [predicción de 2025, (9.4)](https://muon-gm2-theory.illinois.edu/white-paper-25/) da $(0.385\pm0.637)\times10^{-9}$, sumando errores en cuadratura. Es un contraste retrospectivo de una asignación. Si el resto de la predicción se mantiene fijo y no hay compensaciones, la discrepancia es de 7.9 desviaciones. Los escalares cargados tampoco la compensan por polarización del vacío. Una interacción adicional puede contribuir con otro signo.

El integrando decrece con la masa. Exigir que la adición quede por debajo del valor central más dos errores requiere $h>0.8896$ GeV. Si las dos correcciones escalares son diagonales en la base de masas, $h^2=m_\mu^2+M_K^2-M_\pi^2+\Delta_\ell-\Delta_h$. Hace falta $\Delta_\ell-\Delta_h>0.556\ {\rm GeV}^2$. Con dos correcciones no negativas sigue siendo $h\le M_K$. Una corrección pesada negativa, un vértice resuelto, otra línea ligera o una cancelación cambian el contraste. Desplazar sólo los $X$ deja el problema del fermión. [Cálculo](../../scripts/response_benchmarks.py) · [Discusión 37](https://github.com/arivero/dualsm/issues/37)

**Prueba de la fila de encanto.** Si se sustituye el sabor activo por $c$ y se identifican las dos masas escalares con [el $D$ cargado](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-charm.pdf) y [el $D_s$](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-charm-strange.pdf), la misma hipótesis con $\ell=m_\tau$ exige otra línea cargada, $h=1.88049$ GeV. Es una extrapolación del modelo. Con $r=2\sqrt{h\ell}/(h+\ell)$ y $t=(h-\ell)/(h+\ell)=0.02832$, la fila pesada de (6) tiene residuos reducidos en el orden $(\bar Q_B,Q_L)$
$$
 R_{h\to\ell}=\begin{pmatrix}0&0\\0&t^2\end{pmatrix},\qquad
 R_{h\to h}=\begin{pmatrix}1&r\\r&r^2\end{pmatrix}.
$$
Cada polo tiene rango uno y la suma tiene valores propios $1\pm r$. La fuente de sabor $S_{sc}$ excita ambas líneas escalares con pesos $\ell/(h+\ell)$ y $h/(h+\ell)$. Falta medir los residuos axiales antes de identificar los estados.

### ¿Se puede ocultar la segunda carga con una rotación?

Para esta prueba volvemos a $\Delta_Y=0$. Con el desplazamiento blando positivo de la sección anterior, $Y_d$ ya no sería una dirección de masa nula.

En una teoría libre de pares de Dirac se pueden redefinir las transformaciones si se cambia la base de las fuentes. Para comprobar si una segunda supersimetría podría sobrevivir en las interacciones, examinamos la geometría de los campos sin masa. Con $m=0,\lambda\ne0$, cerca de $Y_u=v$, las ecuaciones F dan $\phi=X_u=X_d=Y_s=0$. El cociente local deja $z=vY_d/Y_u$ y $w=Y_uX_s/v$. Para energías mucho menores que $\lambda$ y que la masa del vector, el potencial de Kähler clásico en el calibre complejo $Y_u=v$ es el valor estacionario respecto a $V_h$ de

$$
 (v^2+|z|^2)e^{V_h}+|w|^2 e^{-V_h}-v^2 V_h .
$$

En torno al origen,

$$
 K_{\rm eff}=\mathrm{const}+|z|^2+|w|^2
 -\frac{(|z|^2-|w|^2)^2}{2v^2}+O(|(z,w)|^6/v^4).
$$

Por tanto $-\partial_i\partial_{\bar j}\log\det g=\delta_{i\bar j}/v^2$ en el origen. Un modelo sigma rígido de dos derivadas en cuatro dimensiones con dos supersimetrías intactas exigiría una [geometría hiperkähler](https://doi.org/10.1007/BF01208280) y curvatura de Ricci nula. Véase [la derivación de Kuzenko, §2](https://arxiv.org/pdf/0910.5771#page=7). Las interacciones distinguen las dos supersimetrías a este orden aunque el espectro ligero sea degenerado. Es un resultado local a nivel de árbol. Eliminar campos de masa $\lambda$ y después tomar $\lambda\to0$ queda fuera de su dominio.

### Qué se conserva al proyectar las dos corrientes

Fijemos una componente de espín en reposo y un estado escalar normalizado $|P\rangle$ de masa $M$ preparado con $S_{sc}=q_s^\dagger q_c$. Las dos variaciones **sin conjugar**, divididas por $\sqrt2$, dan $q_s^\dagger\psi_c$ y $\widetilde\psi_s q_c$. En una ventana de estados físicos escribamos $g_{Bn}=\langle n|Q_{B\uparrow}|P\rangle=\sqrt{2c}\,x_n$ y $g_{Ln}=\sqrt{2s}\,y_n$. Aquí $c>s>0$ son masas supersimétricas. Para $a=c\sum|x_n|^2$, $d=s\sum|y_n|^2$, $k=\sqrt{cs}\sum x_n y_n^*$, la rotación $Q_\pm=(Q_B\pm Q_L)/\sqrt2$ da
$$
 R_\pm=\begin{pmatrix}
 a+d+2\Re k&a-d-2i\Im k\\a-d+2i\Im k&a+d-2\Re k
 \end{pmatrix},\qquad \det R_\pm=4(ad-|k|^2).
$$
El par libre en el umbral da $(a,d,k)=(c,s,0)$. Una línea reducida da determinante nulo. Sus dos proyecciones de espín tienen un único elemento reducido.

Con $\tilde g_{In}=\langle n|Q^\dagger_{I\downarrow}|P\rangle$ y $X=g\tilde g^\dagger$, al sumar el espectro y los dos órdenes con las cargas exactas se obtiene
$$
 gg^\dagger+(\tilde g\tilde g^\dagger)^T=2M I,\qquad X-X^T=2Z\varepsilon .
$$
La rotación $U$ lleva $g$ a $Ug$, $\tilde g$ a $U^*\tilde g$ y $X$ a $UXU^T$. La otra rotación, entre $Q_{B\uparrow}$ y $e^{i\arg Z}Q_{L\downarrow}^\dagger$, da anticomutadores $2(M\pm|Z|)$ con [carga central de sabor](https://arxiv.org/pdf/hep-th/9408099#page=10) $|Z|=c-s$ en el sector neutro de calibre. Su cociente sólo da $c/s$ a $M=c+s$. Si una sola línea agota ambos órdenes, rotando su columna a $(r,0)^T$ se obtiene $\tilde g=(0,t)^T$, $|r|^2=|t|^2=2M$ y por tanto $M=|Z|$. Un multiplete largo necesita más fuerza cargada a la misma masa.

En el [vacío de Higgs de dos sabores](https://arxiv.org/pdf/0901.4144#page=7) de $U(2)$, $q=v_H I$, $\sqrt2 g\Phi_0=-\operatorname{diag}(s,c)$, la parte lineal de $S_{sc}/(\sqrt2 v_H)$ es $(\delta q_{sc}+\delta q_{cs}^*)/\sqrt2$. Es ortogonal a la órbita de calibre. Sean $z=c-s$, $h=g_2 v_H$. Los bloques fermiónicos, salvo fases, son $\left(\begin{smallmatrix}\pm z&h\\ h&\mp z\end{smallmatrix}\right)$, con $M^2=h^2+z^2$. En la base izquierda $(\psi_{sc},\chi_{sc},\widetilde\psi_{sc},\lambda_{sc})$, la rotación derecha por la matriz de masas dividida por $M$ da
$$
 g=\sqrt M\begin{pmatrix}1&0&0&0\\0&0&1&0\end{pmatrix},\qquad
 \tilde g=M^{-1/2}\begin{pmatrix}0&0&-z&h\\z&h&0&0\end{pmatrix}.
$$
Así $R_\pm=MI$ y $X=z\varepsilon$ a nivel de árbol. Las dos cargas se conservan incluso con masas distintas. En el [vacío abeliano](https://arxiv.org/pdf/hep-th/0212293#page=13) con sólo $q_c$ condensado, $S_{sc}/v_H$ da $q_s^\dagger$, el residuo sin rotar es $\operatorname{diag}(0,2M)$ y el segundo escalar cargado es $\widetilde q_s q_c/v_H$.

**Contactos.** Con $Y=S(z)S^\dagger(w)$ y $\mathcal D_x$ la divergencia menos la inserción explícita de ruptura $B_I$, la segunda variación ordenada contiene, salvo fases de continuación,
$$
\begin{aligned}
 \mathcal D_x\mathcal D_y G_{I\bar J}
 &=\partial_\nu^y[\delta_{xy}\langle(\delta_I\bar J_J^\nu)Y\rangle]
 -\delta_{xy}\langle(\delta_I\bar B_J)Y\rangle\\
 &\quad-\sum_{a,b=z,w}\delta_{xa}\delta_{yb}
 \langle\bar\delta_{J,b}\delta_{I,a}Y\rangle+\mathcal L_{I\bar J}.
\end{aligned}
$$
La suma graduada incluye dos variaciones del mismo extremo y las de extremos distintos. La variación de corriente contiene la traslación o, con dos corrientes sin conjugar, la carga central. En el [funcional de fuentes](../neutron-supercharges/neutron-current-descent.md) cada bloque coincidente admite derivadas de deltas por operadores locales permitidos. Hay seis pares simples, tres pares dobles, cuatro triples y una coincidencia total. Se incluyen una sola vez las derivadas explícitas de fuentes, los auxiliares, las ecuaciones de movimiento y los términos de mejora, además de cualquier anomalía. Los contactos giran igual que el producto de corrientes. Un contacto con operadores puede conservar polos externos, pero no propaga entre los cuatro tiempos separados. La proyección de sabor y la de corriente son independientes, como se ve en la [prueba de la fila de encanto](../FIVE-ENDPOINT-CURRENT.md#a-charm-source-with-a-measurable-bottom-response).

## 4. Qué prueba el pión físico

Las etiquetas $\pi,K$ de la sección 3 indican **sabores de las fuentes**. Con las masas apagadas, el vacío rompe las rotaciones entre $u$ y $d,s$. Sus corrientes vectoriales dan residuos lineales proporcionales a $v$ en los canales de $S_i$. Al encender $\lambda$ se rompe además la extrañeza ordinaria y los polos rotan. El campo ligero es un módulo en el límite $m=0$. Su identificación con el bosón de Goldstone axial de QCD exige comprobar la corriente. El [estudio del neutrón, §7](https://arivero.github.io/dualsm/papers/neutron-supercharges/) usa una sonda leptónica añadida. La sección 3 de este trabajo usa los fermiones de los propios hipermultipletes e introduce estados adicionales. Los cálculos corresponden a vacíos distintos.

Tres mediciones permitirían contrastar la identificación.

1. **Seguir el polo axial.** Introducir las densidades de quarks y las corrientes axiales $A^\mu_{ud},A^\mu_{us}$. Definir $F_{ai}$ por $\langle0|A^\mu_a|P_i(k)\rangle=iF_{ai}k^\mu$. Hay que seguir esos residuos al variar la deformación. El límite quiral del pión requiere $F_\pi\ne0$ y la identidad $F_\pi m_\pi^2=(m_u+m_d)\langle0|P_{ud}|\pi\rangle$, con $P_{ud}$ la densidad pseudoescalar y una fase fija. Hay que recuperar también $\pi^0$ como miembro de isospín. El canal eléctricamente neutro con sabor $\bar s d$ es $K^0$.
2. **Medir la segunda transición.** Para la misma fuente de leptón y el mismo polo axial, medir (6) y la divergencia (7), con contactos y normalización por traslaciones. El límite de (6) predice qué quiralidad se pierde en cada canal y obliga a buscar la otra línea de Dirac y el escalar $X_s$. Con extrañeza exacta y supercargas que conmuten con ella, una misma línea muónica no puede tener las dos transiciones. Se necesita un generador que lleve el sabor adecuado, una rotación emergente o una ruptura de sabor cuyo efecto se controle.
3. **Variar por separado los dos extremos.** En el bloque $u,c$ frente a $d,s$, la asignación de 2013 empareja masas cambiando el extremo $d\leftrightarrow s$ y la posterior cambia $u\leftrightarrow c$. Cerca de un cuarteto simétrico, dos fuentes diagonales sin traza dan desplazamientos de masas al cuadrado $\pm a\,\delta_{uc}\pm b\,\delta_{ds}$ a primer orden si se preservan los sabores. Así, $\partial_{\delta_{uc}}(M_K^2-M_\pi^2)=0$ y $\partial_{\delta_{ds}}(M_D^2-M_\pi^2)=0$ a ese orden. El residuo de la corriente decide cuál de esas parejas comparte realmente la transición. Un término aditivo en los extremos predice además $\delta(M_{B_c}^2-M_B^2)=\delta(M_D^2-M_\pi^2)$ al variar el extremo de encanto. Una perturbación proyectada que sólo actúe sobre la fila de encanto dentro del cuarteto puede violar esa igualdad.

### Un segundo modelo con un residuo axial

En la rama confinada de [PION-TANGENT, líneas 74–184](https://github.com/arivero/dualsm/blob/072145318075ed40e0be9a408e3b154d16c2110f/papers/PION-TANGENT.md#L74-L184), tomemos el vector de cuatro campos quirales $L_I$, $I=0,1,2,3$, y el singlete $S$ que fija su longitud. Estos símbolos son locales a esta sección. La acción canónica reducida tiene

$$
 W=\kappa S(L^tL-u),\qquad V_{\rm soft}=\delta|L|^2+d_S|S|^2+
 \tau S+\tau^*S^*-\sqrt2J\operatorname{Re}L_0 .
$$

Se supone una masa cuadrada neta $d_S>0$, $u>0$ y fuentes reales pequeñas y $\kappa>0$ en la rama local estable. Con $L=r e_0$, $\mathcal M=2\kappa r$, $F=\sqrt2r$ y $j=J/F$, la estacionariedad da

$$
 S_0=-\frac{\tau}{\mathcal M^2+d_S},\qquad m=2\kappa S_0,\qquad
 2\kappa^2(r^2-u)+\delta+m^2=j .
$$

La masa del fermión es $|m|$. Al escribir $L_a=(\pi_a+i\eta_a)/\sqrt2$ para $a=1,2,3$ se obtiene

$$
 m_\pi^2=j,\qquad m_\eta^2=2(\delta+m^2)-j,\qquad
 m_\pi^2+m_\eta^2-2m^2=2\delta .
$$

Así se puede mantener el pión de Goldstone sin masa y con $F\ne0$ a $J=0$ mientras $\tau$ da masa al fermión. Las dos direcciones cargadas tienen papeles distintos. La corriente axial de la órbita real contiene $F\partial^\mu\pi_a$ a orden lineal y carece de un término en $\partial^\mu\eta_a$. Asignar la segunda dirección al kaón requeriría otra corriente de sabor y otro residuo.

La variación microscópica explica la diferencia. Para la supersimetría manifiesta de este modelo, salvo fase común, $\partial J_{\rm susy}/\sqrt2$ contiene
$\delta L_a^*\psi_a+r(\delta-j)\psi_0-\mathcal M^2 S_0\psi_S$.
A orden sin derivadas, las ecuaciones del bloque pesado $(\psi_0,\psi_S)$ dan $\psi_0=-L_a\psi_a/r$ y $\psi_S=m L_a\psi_a/(\mathcal M r)$. Sustituyendo, los coeficientes de $\pi_a\psi_a$ y $-i\eta_a\psi_a$ en $\partial J_{\rm susy}$ son $j-m^2$ y $2\delta+m^2-j$. Para masas diferentes hay también términos con momento transferido y no puede sustituirse esta expansión sin derivadas por la amplitud física completa. En el caso limpio $m=J=0$ la contribución radial a árbol da exactamente, para $q$ momento de la corriente,

$$
 C_\pi(q^2)=\delta+\frac{\delta\mathcal M^2}{q^2-\mathcal M^2}
 =\frac{\delta q^2}{q^2-\mathcal M^2}.
$$

El cero de la divergencia a momento cero en el canal del pión coexiste con una ruptura en el canal compañero, $C_\eta(0)=2\delta$. Para identificar esta carga con $Q_L$ de la teoría de dos cargas se requiere una correspondencia entre corrientes y vacíos. Es precisamente la información que se perdería al comparar sólo masas.

## 5. El pión que se queda sin compañero y la carga que se rompe

En [Physics Forums, mensajes 229, 232 y 233 de 2017](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/page-8), Rivero pregunta si sólo el pión se queda sin compañero o si esto ocurre en el nivel inferior de cada familia. Menciona el índice de Witten. Mitchell Porter distingue el fermión compañero de un bosón de Goldstone del Goldstino y la mecánica cuántica supersimétrica de una teoría de campos supersimétrica. El antecedente concreto es [Dosch, de Téramond y Brodsky, §4.1](https://arxiv.org/pdf/1501.00959#page=14). La carga efectiva que transforma una función de onda mesónica en bariónica aniquila el pión quiral. [La extensión de 2016, p. 16](https://arxiv.org/pdf/1606.04638#page=16) distingue ese estado de las excitaciones radiales. El índice cuenta un desequilibrio de modos cero en el problema supersimétrico correspondiente. Un cero aislado puede ser compatible con supersimetría intacta.

**Cómo separar los dos problemas.** En el modelo de espectro con $\{R,R^\dagger\}=\mathcal M^2$, la positividad da

$$
 \|R|\pi\rangle\|^2+\|R^\dagger|\pi\rangle\|^2=m_\pi^2
$$

en estados normalizados y con la convención de escala indicada. El cero quiral anula ambas acciones. Esto no resuelve el destino de $Q_L$. En la teoría relativista, sin momento transversal y con $P^\pm=E\pm p_z$, se pueden elegir las componentes de espín de cada carga exacta de manera que

$$
 \{Q_{I,+},Q_{J,+}^\dagger\}=2P^+\delta_{IJ},\qquad
 \{Q_{I,-},Q_{J,-}^\dagger\}=2P^-\delta_{IJ},\qquad
 P^-=\mathcal M^2/P^+ .
$$

En un pión sin masa con $P^+>0$ sólo la segunda norma se anula. Multiplicar $Q_{I,-}$ por $\sqrt{P^+/2}$ reproduce la normalización de masa al cuadrado. Es una posibilidad algebraica. Identificar con esa proyección la carga del modelo de frente de luz necesitaría una correspondencia de operadores. Si las dos supercargas relativistas están intactas, las dos componentes $+$ conservan fuerza. Para justificar la ausencia del compañero bariónico en el problema físico hay que explicar también el destino de esa fuerza, o demostrar que sólo se trataba de un operador efectivo del espectro.

**Una prueba que no requiere elegir previamente la partícula compañera.** En una regularización con estados normalizados, con $P^+=p>0$ y momento transversal fijo, sea $Q$ la componente $+$ de la carga leptónica, definida por la misma corriente en toda la deformación. Supongamos que los generadores cinemáticos se conservan y que los operadores tienen normas finitas en el regulador. Para los dos órdenes con la adjunta, defínase

$$
 w_n=\frac{|\langle n|Q|\pi\rangle|^2+|\langle n|Q^\dagger|\pi\rangle|^2}{2p}.
$$

En el punto de simetría no rota $\sum_n w_n=1$. Fuera de él no se impone la normalización. Insertar el espectro en el conmutador da

$$
 \frac{p^2}{2p}\left(
   \|[P^-,Q]|\pi\rangle\|^2+\|[P^-,Q^\dagger]|\pi\rangle\|^2
 \right)
 =\sum_n (m_n^2-m_\pi^2)^2w_n
 \ge (m_\ell^2-m_\pi^2)^2 w_\ell .                         \tag{8}
$$

Aquí $m_n$ recorre los estados intermedios. Para un continuo se usa la medida espectral. A momento transversal fijo, la diferencia de autovalores de $P^-$ es $(m_n^2-m_\pi^2)/p$, lo que fija el factor de (8). La [identidad con los dos órdenes del operador, ecs. (5) y (6)](https://github.com/arivero/dualsm/blob/072145318075ed40e0be9a408e3b154d16c2110f/papers/ONE-CURRENT-TWO-PROBES.md#L89-L123) ilustra el papel de la normalización por traslaciones. La aplicación al continuo exige controlar las contribuciones de vacío, contactos y el límite de las cargas reguladas. El peso de (8) no es automáticamente el vértice reducido de (6).

Si al restaurar la simetría quiral $m_\pi\to0$, el leptón conserva masa y su peso no desaparece, la ruptura de la carga leptónica tiene una cota estrictamente positiva. Si a la vez se quiere restaurar esa supercarga, o bien el peso se transfiere a otra línea o bien el leptón debe hacerse también de masa nula. El caso $m=0$ de (3) muestra un tercer detalle de interés para la interpretación de una sola transición. El pión y el fermión ligero pueden estar degenerados mientras la acción de la carga rota sobre el pión llega al fermión pesado. Hay que medir la matriz de transiciones completa.

**La prueba pendiente.** Falta realizar en un mismo vacío las corrientes axiales de $ud$ y $us$, el contenido neutro adecuado y la masa orientada de (3). El criterio físico es si la transferencia de residuos de (6) persiste al proyectar las fuentes sobre los polos axiales. Si no aparece la segunda línea con el peso exigido y se han controlado los demás estados, falla esta realización del plegado. El análisis no asigna al muón ni al neutrino el papel de Goldstino.

**Procedencia y alcance.** Alejandro Rivero formuló la hipótesis del plegado y planteó la pregunta sobre la ruptura de la supercarga. OpenAI Codex desarrolló el modelo triangular, la proyección de la corriente y el cálculo de curvatura. Los agentes de investigación de PhysRes2 y DualSM contrastaron las variaciones y los posibles emparejamientos. La elección de la rama FI es una hipótesis adicional. Los resultados son analíticos y parciales. No se han ajustado masas ni se ha identificado una supercorriente del Modelo Estándar.
