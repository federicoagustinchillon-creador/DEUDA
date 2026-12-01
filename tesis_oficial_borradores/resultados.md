# 6. Resultados

Todos los resultados de este capítulo provienen de la ventana 1996-2025, con la muestra de estimación descripta en la sección 4.5, y del escenario base del análisis de sostenibilidad más reciente del FMI (2026) para 2026-2035. La especificación principal mide la deuda federal bruta, que parte de 80,3% del PIB a fines de 2025, como en el FMI, y usa el resultado primario sin rentas de la propiedad (sección 4.2). Los intervalos son de 90% y salen del *bootstrap* descripto en la sección 4.5. Los *shocks* domésticos se identifican con restricciones de impacto en la línea de Blanchard y Perotti (2002) para el bloque fiscal y de actividad, con un bloque cambiario y de riesgo (EMBI y TCRM) identificado en conjunto (sección 4.4).

## 6.1 El SVARX estimado

### Propiedades de las series

El resultado primario y el nivel de la tasa de la FED se comportan como series con raíz unitaria, el VIX como estacionaria, y en el resto ADF y KPSS no coinciden (Apéndice, sección A.3), lo esperable en series cortas con cambios de régimen (Perron, 1989). El procedimiento de Bai y Perron (2003) encuentra tres quiebres en la deuda federal bruta, en 2001T4, 2006T2 y 2018T1; el de 2001T4 coincide con el inicio del gobierno de Duhalde y lo reemplazan las binarias presidenciales (Apéndice, sección A.3), y el modelo conserva los de 2006T2 y 2018T1. Zivot y Andrews (1992) ubican uno en 2005T1, sin rechazar la raíz unitaria.

### Rezagos y diagnósticos

Con dos rezagos (sección 4.5), el sistema es estable, con un autovalor máximo de 0,776 y una mediana entre las réplicas del *bootstrap*, 0,773. El criterio de Schwarz elige un rezago, pero con ese orden el Portmanteau rechaza la ausencia de autocorrelación; como ningún orden estable pasa la prueba al 5%, se adopta el orden del criterio de Hannan-Quinn, que es dos (Portmanteau, p = 0,031; sección 4.5 y Apéndice, sección A.4). Esa autocorrelación residual leve es una limitación (sección 7.6). Los residuos no muestran heterocedasticidad condicional al 5% en tres de las cuatro ecuaciones (prueba ARCH-LM, de multiplicadores de Lagrange para la heterocedasticidad condicional autorregresiva; Engle, 1982); en la del TCRM sí (p < 0,001). Rechazan la normalidad multivariada (Jarque y Bera, 1987; p < 0,001), lo que justifica remuestrear *shocks* históricos (Apéndice, sección A.5).

### Binarias presidenciales

Las binarias de mandato entran como exógenas (sección 4.3). Los contrastes de Wald rechazan su nulidad conjunta en las ecuaciones del resultado primario (p = 0,014), del EMBI (p < 0,001) y del TCRM (p = 0,005), no en la del crecimiento (p = 0,127), y la razón de verosimilitud del sistema completo rechaza también la hipótesis nula conjunta (p < 0,001; Apéndice, sección A.3). Pesan en los resultados y modifican varias cifras de las secciones 6.3 y 6.5, por lo que la variante sin ellas se informa en la Tabla 6.6.

### Reacción fiscal

El coeficiente de la deuda rezagada en la ecuación del resultado primario es el efecto de impacto de la deuda del trimestre anterior sobre el resultado primario trimestral. Como el resultado primario depende también de sus propios rezagos, el multiplicador de largo plazo es mayor (Tabla 6.1; Apéndice, sección A.8). Los dos son positivos, con intervalos que excluyen el cero, en los dos perímetros.

**Tabla 6.1. Reacción fiscal según el perímetro de la deuda**

| Perímetro | Impacto | Intervalo de 90% | Largo plazo | Intervalo de 90% |
|----------------------------------|------------|--------------------|--------------|--------------------|
| Deuda federal bruta (principal) | 0,0466 | [0,0231; 0,0835] | 0,079 | [0,062; 0,147] |
| Deuda consolidada con el BCRA (extensión) | 0,0481 | [0,0106; 0,0887] | 0,062 | [0,019; 0,117] |

Fuente: elaboración propia.

El signo coincide con el que encuentran Celasun et al. (2006) en su panel de economías emergentes. Una reacción positiva es condición suficiente para la solvencia en el sentido de Bohn (1998, 2005), pero no dice si alcanza para estabilizar la deuda frente a los *shocks* que enfrenta. El coeficiente de largo plazo de la deuda federal, 0,079, es del orden de los 0,05 que se asocian a Bohn (1998) y, en el sentido de la sección 3.2, estabilizaría la deuda solo si el diferencial entre la tasa efectiva y el crecimiento, (r − g)/(1 + g), se mantuviera por debajo de unos ocho puntos; el límite inferior del intervalo, 0,062, lo baja a seis. Como los años de estrés de la historia argentina superan esos valores, el coeficiente positivo no equivale a suficiencia, que es lo que H1a pone a prueba.

### Retroalimentación de la deuda

La deuda rezagada entra en las cuatro ecuaciones del sistema (Favero y Giavazzi, 2007). Fuera de la ecuación fiscal, el efecto sobre el EMBI es distinguible del cero. La estimación puntual es de unos 35 puntos básicos por punto de deuda, con un intervalo de 90% de [13,9; 47,6] (36,7 [13,1; 52,4] en la deuda consolidada). Sin las binarias presidenciales el intervalo incluye el cero (15,3 [-5,3; 30,4]), así que el resultado depende de controlar por los mandatos y se lo trata como una estimación sujeta a esa especificación. El efecto sobre el crecimiento, 0,07 con un intervalo de [-0,001; 0,126], roza el cero y es de signo positivo, y con el TCRM no hay relación.

### Respuesta a la tasa de la FED

Un aumento de un desvío estándar en la variación de la tasa de política monetaria de la FED, de 0,501 puntos, no produce respuestas sistemáticas de las variables domésticas (Figura 6.1). De las 84 respuestas estimadas (cuatro variables en 21 horizontes), 11 tienen un intervalo que excluye el cero: la del resultado primario en el impacto (+0,32) y de cinco a nueve trimestres después (negativas, de -0,05 a -0,11), las del EMBI a cuatro, cinco y seis trimestres (de +43 a +63 puntos básicos) y las del TCRM a dos y tres trimestres, con signo de apreciación real. Con intervalos de 90% y 84 respuestas, el azar produciría unas ocho exclusiones aunque la FED no tuviera efecto, así que 11 es poco más de lo esperable; el EMBI y el resultado primario muestran un patrón coherente en el tiempo (tasa más alta, mayor riesgo país algunos trimestres después), aunque ninguna respuesta aislada resiste una corrección por comparaciones múltiples. El modelo no distingue con claridad los efectos indirectos de la FED del ruido.

![Figura 6.1. Respuestas al impulso ante una suba de la tasa de la FED. Aumento de un desvío estándar (0,501 puntos porcentuales) en la variación trimestral de la tasa; deuda federal bruta, dos rezagos, parámetros de mínimos cuadrados e intervalos de 90% del *bootstrap*. Fuente: elaboración propia.](../tesis/figuras/fig6_1_respuesta_fed.png)

## 6.2 El gráfico de abanico

La Tabla 6.2 y la Figura 6.2 muestran la distribución de la deuda simulada. La mediana baja de 80,3% del PIB en 2025 a 52,9% en 2031 y a 41,4% en 2035, cerca de la senda determinista de la identidad con el escenario base (53,9% y 42,7%; el FMI publica 53,9% y 42,8%). La caída la determina el escenario del FMI (2026, anexo II, cuadro 6), con superávit primario sostenido y una tasa de interés efectiva menor que la inflación. La distribución es asimétrica hacia arriba. En 2035 la deuda media es 45,0%, por encima de la mediana, y el percentil 95 supera el punto de partida.

**Tabla 6.2. Deuda federal bruta simulada (% del PIB), percentiles**

| Año | p5 | p25 | Mediana | p75 | p95 |
|---|---|---|---|---|---|
| 2026 | 67,2 | 70,3 | 72,5 | 74,9 | 87,7 |
| 2028 | 54,1 | 60,4 | 64,8 | 70,2 | 80,4 |
| 2031 | 36,0 | 45,7 | 52,9 | 61,4 | 76,5 |
| 2033 | 26,7 | 38,1 | 47,4 | 58,6 | 78,9 |
| 2035 | 17,7 | 30,4 | 41,4 | 55,9 | 84,3 |

Fuente: elaboración propia. Estimación central, 20.000 trayectorias.

![Figura 6.2. Gráfico de abanico de la deuda federal bruta simulada, 2025-2035 (% del PIB). Escenario base del FMI (2026) con *shocks* estructurales del SVARX y variables externas simuladas; estimación central con parámetros de mínimos cuadrados y 20.000 trayectorias. La línea discontinua es la senda base del FMI. Fuente: elaboración propia.](../tesis/figuras/fig6_2_abanico_deuda.png)

El ancho del abanico entre los percentiles 5 y 95 es de 40,5 puntos en 2031, con un intervalo de [32,4; 54,5]. El del FMI para la misma deuda es 71,5 (FMI, 2026, anexo II, cuadro 7). El Capítulo 7 analiza por qué un abanico más angosto convive, con la métrica anual, con una probabilidad de no estabilización mayor.

## 6.3 Contraste de H1a

H1a sostiene que el superávit primario, por sí solo, no basta para estabilizar la deuda, porque la condicionan también el crecimiento, el TCRM y el riesgo país. La Tabla 6.3 descompone la varianza de la deuda simulada en 2035 según el bloque de *shocks*. El bloque externo explica 59,4% y el cambiario y de riesgo 28,3%; el de actividad, 10,7%, y el fiscal, 1,6%. La diferencia entre los *shocks* no fiscales y el fiscal es de 96,8 puntos, con un intervalo de [90,8; 99,8] que excluye el cero. Con el criterio de la Tabla 4.4, la condición de varianza se cumple. Dos cautelas acompañan esa conclusión. Primera, la participación fiscal es tan baja en parte porque las binarias presidenciales absorben variación del resultado primario que, sin ellas, recogería el *shock* fiscal, y sin ellas la diferencia es de 77,9 puntos [67,3; 99,4] (Tabla 6.6), todavía a favor de la condición (i). Segunda, la participación del bloque fiscal no mide la importancia de la política fiscal, sino cuánta incertidumbre de la deuda proviene de *shocks* no anticipados del resultado primario respecto del escenario del FMI.

**Tabla 6.3. Participación de cada bloque de *shocks* en la varianza de la deuda en 2035**

| Bloque de *shocks* | Participación | Intervalo de 90% |
|----------------------------------------------------|--------------------|----------------------------|
| Fiscal | 1,6% | [0,1; 4,6] |
| Actividad | 10,7% | [1,6; 24,1] |
| Cambiario y de riesgo (EMBI y TCRM) | 28,3% | [7,8; 42,6] |
| Externo (FED y VIX) | 59,4% | [40,3; 88,3] |
| &nbsp;&nbsp;VIX solo | 113,2% | [51,6; 222,5] |
| &nbsp;&nbsp;Tasa de la FED sola | 13,3% | [2,9; 55,6] |
| &nbsp;&nbsp;Tasa de la FED, solo efecto directo en la identidad | 7,6% | [3,7; 29,1] |
| No fiscal menos fiscal (diferencia) | 96,8 puntos | [90,8; 99,8] |

Fuente: elaboración propia. Los intervalos son percentiles 5 y 95 de las réplicas, sin corrección de sesgo, porque las participaciones están acotadas. Las tres filas del VIX y la FED abren el bloque externo; no son aditivas y su base es la suma de las varianzas de los cuatro bloques (sección 4.6), por lo que el VIX solo puede superar 100%.

El VIX solo explica más que el bloque externo completo (113,2% contra 59,4%) porque sus efectos se compensan en parte con los de la tasa de la FED. Como los *shocks* se remuestrean por fecha, los picos del VIX coinciden con los recortes de la tasa de la FED de 2008 y de 2020, y la deuda que generan uno y otro por separado se mueve en sentidos opuestos. Por eso las aperturas no suman, y lo que importa es el orden de magnitud. Dentro del bloque externo, el costo directo de la tasa de la FED aporta 7,6% [3,7; 29,1] y el efecto indirecto, la diferencia entre 13,3% y 7,6%, 5,7 puntos con un intervalo de [-6,9; 36,6]. La estimación central es chica, pero el intervalo incluye el cero y valores altos, y no permite decir si ese efecto indirecto es pequeño.

En la descomposición (Figura 6.3), los intervalos de los bloques externo y cambiario y de riesgo se superponen y no permiten ordenarlos entre sí.

![Figura 6.3. Varianza de la deuda en 2035 por bloque de *shocks*. Participación de los bloques fiscal, de actividad, cambiario y de riesgo, y externo en la varianza de la deuda federal bruta simulada en 2035; estimación central e intervalos de 90%. Fuente: elaboración propia.](../tesis/figuras/fig6_3_varianza_por_bloque.png)

El resultado se sostiene en las 20 especificaciones en que se informa el reparto de la varianza (sección 6.6; en la consolidada no se informa). El menor límite inferior, 67,3 puntos, aparece en la variante sin binarias presidenciales; entre las variantes de identificación, el ordenamiento de Cholesky con el resultado primario primero y la elasticidad cíclica de cero dan 85,6 [72,3; 99,5].

### Suficiencia del superávit

La segunda condición de H1a (Tabla 4.4) se evalúa desplazando en la misma magnitud el resultado primario de todos los años del escenario base (Figura 6.4). El máximo anual de 1996-2025 es 3,29% del PIB, en 2004, con la definición de la tesis (sin rentas de la propiedad); con rentas de la propiedad es 3,58%, el mismo año. Con un desplazamiento uniforme que lleva el resultado primario de 2031 a ese máximo, la probabilidad de no estabilización en 2031 con la métrica anual es 23,0% (el de 2026 queda en 2,39%, porque el escenario base del FMI parte de 1,40% en 2026 y de 2,30% en 2031); con el máximo de la variante con rentas es 21,6%. Para llevarla al 1% que estima el FMI para Argentina hay que sumar 7,25 puntos al resultado primario del escenario en todos los años, lo que lleva el superávit a 8,65% del PIB en 2026 y a 9,55% en 2031, casi el triple del máximo observado.

Con la definición operativa del FMI, que es la medida del contraste (sección 4.6), la segunda condición de H1a no se cumple. Ya sin desplazamiento, el intervalo de la probabilidad de 2031, 3,1% [0,0; 6,3], incluye la cifra del FMI, y con el resultado primario de 2031 en el máximo histórico la estimación central baja a 0,9%; alcanza un desplazamiento de 1,00 punto.

Con la métrica anual, en cambio, aun con el resultado primario de 2031 en el máximo histórico la probabilidad queda más de veinte veces por encima de la cifra del FMI.

H1a no queda respaldada al cumplirse la condición (i), que no depende de la métrica, pero no la (ii). La lectura es que, medido como lo mide el FMI, un superávit cercano al máximo histórico alcanza para llevar la probabilidad a la cifra del organismo; lo que no controla es el riesgo cambiario de cada año, que solo capta la métrica anual.

Con la métrica anual, la relación en 2035 no es monótona. La probabilidad baja hasta 0,13% con un desplazamiento de 6,25 puntos y vuelve a subir, a 1,99% con 10,00 puntos. Con superávits tan altos la deuda queda cerca de cero, y la métrica, que compara el resultado primario necesario con el previsto año por año, se activa con *shocks* pequeños.

![Figura 6.4. Suficiencia del superávit primario. Probabilidad de no estabilización en 2031, con la métrica anual y con la definición operativa del FMI, según el resultado primario de 2031, con el resultado primario de todos los años del escenario base del FMI (2026) desplazado en la misma magnitud; las líneas verticales marcan el escenario base del FMI (2,3%) y el máximo anual de 1996-2025 (3,3%). Estimación central. Fuente: elaboración propia.](../tesis/figuras/fig6_4_suficiencia_superavit.png)

## 6.4 Contraste de H1b

El FMI (2026) estima una probabilidad de no estabilización de 1% en su abanico de mediano plazo (anexo II, cuadro 7) y menor que 3% en su abanico de diez años, que termina en 2035. Con la deuda federal bruta, el mismo punto de partida y el mismo escenario, cada horizonte se contrasta contra la cifra del FMI correspondiente con la definición operativa del organismo, y se informa al lado la métrica anual (sección 4.6; Tabla 6.4).

**Tabla 6.4. Contraste de H1b**

| Horizonte | Métrica | Probabilidad de no estabilización | Intervalo de 90% | Cifra del FMI | Criterio |
|----------------|----------------------------|----------------|--------------|------------|--------------|
| 2031 (mediano plazo) | Definición operativa del FMI (contraste) | 3,1% | [0,0; 6,3] | 1% | No se cumple |
| 2031 (mediano plazo) | Anual (complemento) | 27,7% | [20,6; 34,7] | 1% | Lo supera |
| 2035 (diez años) | Definición operativa del FMI (contraste) | 5,1% | [0,0; 10,2] | menos de 3% | No se cumple |
| 2035 (diez años) | Anual (complemento) | 29,0% | [25,0; 36,1] | menos de 3% | Lo supera |

Fuente: elaboración propia. Error de Monte Carlo de la estimación central con la métrica anual: 0,32 puntos. Los límites inferiores de Hall que caen por debajo de cero se informan como cero.

Con la definición operativa del FMI, la estimación central triplica la cifra del FMI en 2031 (3,1% contra 1%) y la supera en 2035 (5,1% contra menos de 3%), pero los intervalos incluyen esas cifras y no se distinguen de ellas. Esto no depende del método de los intervalos. Con percentiles simples de las réplicas en lugar de los de Hall, los intervalos son [0,0; 8,3] en 2031 y [0,0; 13,4] en 2035, y en 30% y 48% de las réplicas la probabilidad es igual o menor que la cifra del FMI. El límite inferior supera la cifra del FMI, en los dos horizontes, solo en 2 de las 21 especificaciones, la deuda consolidada (11,0% [2,7; 20,2] en 2031) y el canal de tasas en pesos (9,0% [2,7; 17,0]). Con la lectura literal del recuadro 3, que promedia también el escenario, la probabilidad es 0,0% en 2031 y 0,9% en 2035. En el SVARX, la diferencia entre las dos métricas es la volatilidad de un solo año. La anual se activa con que la deuda suba un año por una depreciación real o un crecimiento bajo, mientras que la definición operativa promedia los *shocks* de toda la trayectoria y deja afuera el tipo de cambio real, y por eso solo se activa con un deterioro persistente de la tasa o del crecimiento (sección 7.2).

Con la métrica anual, el resultado es otro. En los dos horizontes el intervalo queda entero muy por encima de la cifra del FMI, y la conclusión se mantiene con la corrección de Bonferroni (límites inferiores de 19,0% y 24,1%). Las medidas alternativas van en la misma dirección. Con el resultado primario simulado en lugar del previsto, la probabilidad en 2031 es 29,7% [23,5; 37,3], y la probabilidad de que la deuda de 2031 supere a la de 2029 es 20,0% [17,3; 26,7]. En las 21 especificaciones el límite inferior supera las cifras del FMI; el menor, 16,3% en 2031, corresponde a la variante de tres rezagos, y en 2035 es 18,0% (la variante sin ajuste *stock*-flujo y la del escenario de 2025).

H1b no queda respaldada. Con la medida del contraste, la probabilidad de no estabilización no se distingue de la que informa el FMI. Con la métrica anual la supera con holgura, pero el 1% y el menos de 3% son cifras calculadas con otra definición. Esa comparación no prueba que el organismo subestime el riesgo. Muestra cuánto pesa la valuación anual de la deuda en moneda extranjera, que la definición del FMI excluye (sección 7.1).

## 6.5 Contraste de H2

La Tabla 6.5 muestra el efecto de los dos escenarios de la FED sobre la deuda federal bruta.

**Tabla 6.5. Efecto de la FED sobre la deuda federal bruta**

| Escenario | Probabilidad en 2031 (pp) | Probabilidad en 2035 (pp) | Deuda media 2035 (pp del PIB) |
|----------------------------------|----------------------|----------------------|----------------------|
| Nivel 0,501 pp más alto desde 2026T1 | +1,0 [-0,3; 1,6] | +1,9 [0,3; 3,2] | +2,0 [0,4; 3,2] |
| Senda de 2022-2025 repetida en 2026-2029 | +6,7 [0,6; 12,8] | +18,4 [6,3; 29,1] | +19,3 [-0,3; 31,3] |

Fuente: elaboración propia. Diferencias respecto del escenario base; entre corchetes, intervalos de 90%.

Con el criterio de la Tabla 4.4, que pide que el intervalo excluya el cero en la probabilidad y en la deuda esperada de 2035, el resultado es mixto. El escenario de un desvío estándar lo cumple en las dos medidas, con un efecto pequeño de 1,9 puntos de probabilidad y 2,0 de deuda. El de la senda de 2022-2025 lo cumple en la probabilidad (+18,4 puntos [6,3; 29,1]) pero no en la deuda esperada, cuyo intervalo [-0,3; 31,3] incluye el cero por un margen mínimo.

El efecto en 2031, que se acumula menos, tiene un límite inferior negativo en el escenario de un desvío estándar.

La evidencia más sólida es la del efecto de la senda de 2022-2025 sobre la probabilidad. Con la corrección de Bonferroni, ese efecto sigue excluyendo el cero, con un intervalo de 95% de [4,1; 30,8]. El del escenario de un desvío estándar sobre la probabilidad ([-0,1; 3,3]) y los dos efectos sobre la deuda esperada ([-0,4; 3,4] y [-8,4; 32,8]) no lo excluyen. Entre las especificaciones de robustez, el efecto de la senda sobre la probabilidad excluye el cero en 20 de 21; la excepción son los datos desde 2004.

El efecto sobre la deuda esperada lo incluye en 8 de las 21 especificaciones (una de ellas, sin los *shocks* de 2001T4-2005T3, con un límite inferior de -0,004 que redondea a 0,00), lo excluye en 11 (en cinco de ellas con un límite inferior menor que 0,1 punto antes de redondear) y no se informa en dos. En el escenario de un desvío estándar, el efecto sobre la probabilidad incluye el cero en 2 de 21 (datos desde 2004 y sin binarias presidenciales), y el efecto sobre la deuda, en 4, y no se informa en 2.

Con la definición operativa del FMI, el efecto de la senda de 2022-2025 sobre la probabilidad de 2035 es parecido, 17,1 puntos [0,6; 32,6], y también excluye el cero, aunque no resiste la corrección de Bonferroni ([-3,6; 33,6]); el del escenario de un desvío estándar, 1,1 [-0,5; 2,2], lo incluye. Las medidas de la deuda esperada no dependen de la métrica.

Para saber por qué canal pasa el efecto, el escenario de 2022-2025 se repitió anulando la respuesta de las variables domésticas a la FED, para que solo actúe el mayor costo de la deuda en dólares. Ese costo directo, que la identidad incorpora, explica 14,8 de los 19,3 puntos de aumento de la deuda en 2035 (77%); el resto, 4,5 puntos, corresponde a la respuesta del EMBI, el TCRM y el crecimiento, que individualmente no se distinguen con claridad del azar (sección 6.1).

El resultado sobre H2 depende de la especificación con binarias presidenciales. Sin ellas, el efecto de la senda de 2022-2025 es de +9,7 puntos de probabilidad y +9,2 de deuda [-0,2; 17,1], es decir, la mitad (Tabla 6.6).

H2 queda parcialmente respaldada. El efecto sobre la probabilidad de no estabilización en el escenario de la senda de 2022-2025 excluye el cero con las dos métricas, con Bonferroni en la anual y en 20 de las 21 especificaciones, aunque su magnitud depende de las binarias presidenciales y de la velocidad de refinanciamiento (de 11,2 puntos con λ = 0,15 a 23,0 con λ = 0,40); el efecto sobre la deuda esperada es positivo en la especificación principal y en casi todas las variantes, pero su intervalo incluye el cero en el escenario de mayor impacto, y el escenario de un desvío estándar es estadísticamente distinguible pero de magnitud pequeña. El mecanismo principal es el costo directo de la deuda en dólares; la transmisión por los canales domésticos de la sección 4.3 solo se verifica en parte, con las respuestas del EMBI.

## 6.6 Robustez

La Tabla 6.6 resume las especificaciones alternativas más relevantes, y la Figura 6.5 muestra la probabilidad de no estabilización de cada una con la métrica anual. La primera columna usa la definición operativa del FMI, que es la del contraste; las demás probabilidades, la métrica anual. La tabla completa, con las 21 especificaciones del SVARX, las dos filas a la manera del FMI y la cifra del FMI, está en el Apéndice, sección A.10.

**Tabla 6.6. Robustez (selección)**

| Especificación | No estabilización 2031, definición del FMI | No estabilización 2031, anual | No estabilización 2035, anual | Ancho en 2031 (pp del PIB) | No fiscal menos fiscal (puntos) | Senda de la FED: probabilidad 2035 (pp) | Senda de la FED: deuda 2035 (pp del PIB) |
|--------------------------|-------------|------------|------------|---------|----------|---------|---------|
| Principal (deuda federal bruta) | 3,1% [0,0; 6,3] | 27,7% [20,6; 34,7] | 29,0% [25,0; 36,1] | 40,5 | 96,8 [90,8; 99,8] | 18,4 [6,3; 29,1] | 19,3 [-0,3; 31,3] |
| Sin binarias presidenciales | 6,2% [0,2; 12,0] | 31,8% [25,2; 36,3] | 31,1% [26,9; 35,9] | 47,1 | 77,9 [67,3; 99,4] | 9,7 [3,2; 16,5] | 9,2 [-0,2; 17,1] |
| Deuda consolidada con el BCRA | 11,0% [2,7; 20,2] | 31,1% [27,6; 41,5] | 35,0% [32,3; 49,8] | 55,2 | no se informa | 19,2 [3,2; 33,8] | no se informa |
| Resultado primario con rentas de la propiedad | 2,9% [0,0; 5,8] | 28,5% [22,3; 36,0] | 29,3% [25,8; 36,6] | 40,1 | 99,5 [92,0; 99,8] | 20,0 [9,6; 31,6] | 21,3 [3,5; 34,7] |
| Sin retroalimentación de la deuda | 1,3% [0,0; 2,7] | 27,2% [22,0; 34,1] | 25,6% [20,6; 31,7] | 38,1 | 95,1 [88,1; 99,6] | 8,4 [5,6; 10,9] | 13,0 [7,8; 18,4] |
| Tres rezagos | 2,5% [0,0; 5,1] | 25,9% [16,3; 32,5] | 27,5% [22,7; 34,6] | 38,1 | 91,6 [80,2; 99,6] | 17,5 [8,6; 28,6] | 17,3 [8,1; 28,4] |
| Solo EMBI observado (datos desde 1999, sin empalme) | 3,6% [0,0; 7,2] | 29,5% [22,5; 36,7] | 30,7% [27,4; 38,2] | 42,1 | 95,7 [88,9; 99,8] | 18,0 [5,6; 28,3] | 19,7 [-1,9; 32,6] |
| Datos desde 2004 | 6,3% [0,0; 12,5] | 31,1% [26,8; 39,3] | 32,2% [23,8; 42,0] | 48,4 | 90,3 [83,4; 100,0] | 17,5 [-1,9; 31,5] | no se informa |
| Parámetros corregidos por sesgo (Kilian, 1998) | 6,0% [0,0; 11,5] | 29,1% [20,8; 35,0] | 31,4% [26,5; 38,4] | 50,0 | 93,6 [78,1; 99,8] | 18,8 [5,1; 32,5] | 25,0 [-11,6; 45,4] |
| *Shocks* a la manera del FMI, deuda federal bruta | 29,1% | 24,1% | 20,6% | 148,4 | no aplica | no aplica | no aplica |
| FMI (2026), deuda federal bruta | 1% | no aplica | no aplica | 71,5 | no aplica | no aplica | no aplica |

Fuente: elaboración propia y FMI (2026, anexo II). Entre corchetes, intervalos de 90%. El FMI no calcula la métrica anual; con su definición operativa, la probabilidad a diez años (2035) es menor que 3%. La fila a la manera del FMI no tiene intervalo porque ese procedimiento no estima parámetros. "No se informa": la media de la deuda en 2035 es inestable en esas especificaciones, porque trayectorias explosivas dominan el promedio en una parte de las réplicas (368 de 1.000 con la deuda consolidada y 32 con los datos desde 2004). Las probabilidades no dependen de la media, pero sus intervalos salen de las mismas réplicas, de modo que en la deuda consolidada también son menos confiables. En la deuda consolidada tampoco se informa el reparto de la varianza, que esas trayectorias dominan.

### Efecto sobre las hipótesis

Con la definición operativa del FMI, el criterio de H1b se cumple solo en 2 de las 21 especificaciones, la deuda consolidada y el canal de tasas en pesos, de modo que el veredicto no depende de la especificación. Con la métrica anual, el límite inferior supera las cifras del FMI en todas, con valores de entre 16,3% (tres rezagos) y 27,7% (un rezago) en 2031 y de entre 18,0% y 32,3% en 2035. La condición (i) de H1a también se sostiene, con una diferencia entre los *shocks* no fiscales y el fiscal que excluye el cero en las 20 en que se informa, con un menor límite inferior de 67,3 puntos. El efecto de la senda de la FED sobre la probabilidad excluye el cero en todas menos la de los datos desde 2004, la especificación con menos observaciones; el efecto sobre la deuda esperada lo incluye en 8 de las 21 (una con límite inferior de -0,004, que redondea a 0,00), lo excluye en 11 (cinco de ellas con un límite inferior menor que 0,1 punto antes de redondear) y no se informa en dos.

Las variantes de identificación, con dos ordenamientos de Cholesky (resultado primario primero y resultado primario último) y elasticidades cíclicas de 0 y 0,5, no modifican la estimación central de la probabilidad, porque todas las especificaciones comparten el sorteo y los *shocks* estructurales reconstruyen los mismos residuos (sección 4.6); cambian el reparto de la varianza entre bloques y, levemente, los intervalos, porque en cada réplica la matriz de identificación se reestima (sección 4.6).

### Resultado primario con rentas de la propiedad

Con la serie que incluye las rentas de la propiedad, que contienen las utilidades del BCRA en los años en que el Tesoro las registró como ingreso, la probabilidad de no estabilización en 2031 es 28,5% [22,3; 36,0], contra 27,7% con la definición de la tesis. H1a y H1b no cambian; H2 se respalda en las dos medidas, porque el efecto de la senda de la FED sobre la deuda esperada, 21,3 [3,5; 34,7], excluye el cero.

### Empalme del EMBI

Con datos desde 1999, que usan solo el EMBI observado, la probabilidad de no estabilización es 29,5% [22,5; 36,7] en 2031, contra 27,7% [20,6; 34,7] con la ventana completa, y en 2035 es 30,7%, contra 29,0%. La diferencia entre los *shocks* no fiscales y el fiscal y el efecto de la senda de la FED sobre la probabilidad siguen excluyendo el cero. Los resultados no dependen del empalme del EMBI, que en la especificación principal solo afecta a 1997T4-1998T3. La calidad del empalme del EMBI con la tasa interbancaria en dólares, que se apoya en 12 observaciones superpuestas, se discute en la sección 5.4.

### Extensión consolidada

Con la deuda consolidada con el BCRA, que parte de 52,1% del PIB y se estima desde 2002, la senda base llega a 31,9% en 2031 y a 21,8% en 2035, pero el abanico es más ancho que el federal (55,2 contra 40,5 puntos en 2031). La probabilidad de no estabilización, 31,1% [27,6; 41,5] en 2031 y 35,0% [32,3; 49,8] en 2035, supera con holgura las cifras del FMI, y la senda de la FED eleva la probabilidad en 19,2 puntos [3,2; 33,8]. No se informan el reparto de la varianza ni el efecto sobre la deuda esperada, porque trayectorias explosivas dominan las varianzas y las medias en más de un tercio de las réplicas (368 de 1.000), y con 90 trimestres la estimación es poco estable. Por eso esta extensión se presenta como exploratoria. Confirma el orden de magnitud de la probabilidad de no estabilización, pero no sirve para contrastar H1a ni la parte de H2 sobre la deuda esperada.

### Variables en diferencias

El VAR en niveles puede objetarse porque la teoría habitual pide variables estacionarias, y las pruebas del Apéndice, sección A.3, no clasifican con claridad la mayoría de las series. La sección 4.5 justifica los niveles (Sims et al., 1990); para medir cuánto importa esa decisión se reestimó el sistema con la misma muestra efectiva, 1998T3-2025T4 (110 trimestres, porque la diferencia consume un trimestre), en tres especificaciones: en niveles; mixta, con el resultado primario en variación; y en diferencias, con el resultado primario, el EMBI y el TCRM en variación (el crecimiento ya es una variación). En la simulación, las variables diferenciadas se acumulan para obtener el desvío en nivel que entra en la identidad de la deuda. La Tabla 6.7 informa los resultados con dos rezagos en niveles y en diferencias y tres en la mixta (los órdenes estables con menor autocorrelación residual); debajo de la tabla se informan también los veredictos con los órdenes de Hannan-Quinn (un rezago en la mixta y cuatro en diferencias).

**Tabla 6.7. Veredictos con variables en niveles y en diferencias**

| Medida | Niveles | Mixta | Diferencias |
|----------------------------------------|----------------|----------------|----------------|
| H1a (i): límite inferior de la diferencia no fiscal menos fiscal (puntos) | 91,3 | 58,5 | 64,3 |
| H1a (ii): probabilidad en 2031 con el resultado primario en su máximo histórico | 0,87% | 1,44% | 1,08% |
| Veredicto sobre H1a | No respaldada | Respaldada | Respaldada |
| H1b: probabilidad en 2031, definición del FMI | 3,0% [0,0; 5,9] | 3,8% [0,0; 7,5] | 3,6% [0,0; 6,9] |
| H1b: probabilidad en 2035, definición del FMI | 4,9% [0,0; 9,7] | 5,6% [0,0; 11,3] | 3,8% [0,0; 7,3] |
| Veredicto sobre H1b | No respaldada | No respaldada | No respaldada |
| H2: senda de 2022-2025, probabilidad en 2035, definición del FMI (pp) | 16,3 [1,1; 31,3] | 8,5 [0,3; 17,0] | -0,4 [-5,2; 3,6] |
| H2: senda de 2022-2025, deuda en 2035 (pp del PIB) | 19,1 [-2,2; 30,2] | 5,3 [-3,5; 11,0] | 1,1 [-0,1; 3,9] |
| Veredicto sobre H2 | Parcial | Parcial | No respaldada |

Fuente: elaboración propia. Intervalos de 90%. Las tres columnas usan la misma muestra (110 trimestres), por lo que las cifras en niveles difieren levemente de las tablas anteriores; la fila de H2 sobre la probabilidad usa la definición operativa del FMI (con la métrica anual es 18,0 [5,8; 27,7], 10,1 [2,3; 18,0] y -2,7 [-9,2; 5,3], con los mismos veredictos).

H1b no cambia. En las tres especificaciones la probabilidad con la definición del FMI es del orden de la del organismo y los intervalos incluyen su cifra. Con los órdenes de Hannan-Quinn, un rezago en la mixta y cuatro en diferencias, tampoco cambia; H1a se respalda en la mixta y no en diferencias, y H2 queda parcialmente respaldada en las dos. La condición (i) de H1a se cumple siempre. La condición (ii), en cambio, depende de si la probabilidad con el superávit en su máximo histórico queda por debajo del 1% del FMI. Esa probabilidad es 0,87% en niveles contra 1,08% y 1,44% en las alternativas, valores muy cercanos al umbral, y por eso el veredicto de H1a es frágil frente a la especificación. El efecto de la senda de la FED sobre la probabilidad se reduce a la mitad con la mixta y desaparece con diferencias, una lectura compatible con que el efecto estimado opere por la persistencia de los niveles del EMBI y del TCRM, que la diferenciación elimina.

Diferenciar tampoco elimina la autocorrelación residual, ya que el p-valor del Portmanteau es 0,033 en niveles, 0,004 en la mixta y 0,041 en diferencias. Para elegir entre las especificaciones se comparó su pronóstico fuera de muestra del resultado primario, con origen recursivo desde 2015T4. El error cuadrático medio es menor en niveles, con 3,05 contra 3,41 en la mixta y 3,50 en diferencias a un trimestre, y 5,99 contra 8,61 y 9,38 a ocho. La prueba de Diebold y Mariano (1995), con la corrección de Harvey et al. (1997), rechaza la igualdad al 10% a ocho trimestres (p = 0,075 y 0,095). En las otras variables ninguna especificación pronostica mejor de manera sistemática. Por eso la tesis mantiene los niveles, e informa que la condición (ii) de H1a y el efecto de la FED dependen de esa decisión (sección 7.6).

### Procedimiento del FMI

Con *shocks* generados a la manera del FMI sobre la historia argentina de la ventana 1996-2025, la probabilidad en 2031 es 24,1% con la métrica anual, cerca de nueve décimas de la del SVARX (27,7%) y muy superior a la del FMI, con un abanico más de dos veces más ancho que el del organismo (148,4 contra 71,5 puntos; Capítulo 7). Con la definición operativa del FMI, ese procedimiento da 29,1% en 2031 y 19,1% en 2035, muy por encima del SVARX con la misma definición (3,1% y 5,1%). Con la historia argentina, el procedimiento del propio FMI no reproduce el 1%, y la diferencia con el SVARX está en los *shocks*, que en el SVARX son sorpresas y en ese procedimiento, desvíos respecto de una media de largo plazo.

![Figura 6.5. Probabilidad de no estabilización por especificación, con la métrica anual. Estimaciones centrales en 2031 y 2035 con intervalos de 90%, y cifras del FMI (2026): 1% a mediano plazo y menos de 3% a diez años. La variante a la manera del FMI no tiene intervalo porque no estima parámetros. Fuente: elaboración propia.](../tesis/figuras/fig6_5_probabilidad_no_estabilizacion.png)
