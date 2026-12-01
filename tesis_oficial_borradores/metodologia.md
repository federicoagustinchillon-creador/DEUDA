# 4. Metodología

Este capítulo presenta la estrategia empírica, que combina el SVARX de la sección 1.6 con la identidad de acumulación de la deuda y una simulación de Monte Carlo. El estudio cubre la ventana 1996-2025 y la proyección, 2026-2035.

## 4.1 Arquitectura general

El modelo sigue la arquitectura de Celasun et al. (2006) para economías emergentes: un VAR trimestral sobre los determinantes de la deuda, una función de reacción fiscal y la identidad de acumulación, que separa los tramos en moneda local y extranjera y convierte las proyecciones anualizadas del VAR en abanicos. El marco vigente del FMI (2021, párr. 52) conserva la idea de aplicar al escenario base *shocks* tomados de la historia. Esta tesis agrega dos elementos que justifica la vacancia. Los *shocks* domésticos se identifican estructuralmente, y la tasa de política monetaria de la FED entra como un *shock* externo con nombre propio.

La especificación principal mide la deuda federal bruta, la del gobierno federal, que es el perímetro del análisis de sostenibilidad del FMI (2026, anexo II). Así el punto de partida, el escenario y el horizonte son los del FMI, y H1b compara magnitudes equivalentes cuando la no estabilización se mide con la definición operativa del organismo (sección 4.6). La simulación parte del stock del FMI a fines de 2025, 80,3% del PIB (FMI, 2026, anexo II, cuadro 2, línea 1), que incluye intereses capitalizados, deuda no presentada al canje y reclamos por los cupones atados al PIB; la serie propia da 77,7% (Capítulo 5).

La extensión mide la deuda consolidada con el BCRA en la definición del FMI (2026, anexo II, cuadro 2, línea 5), que parte de 52,1% del PIB con 68,5% en moneda extranjera. Su dinámica se estima con la serie propia de deuda consolidada con el BCRA (Tesoro más BCRA, Letras Intransferibles a valor nominal).

## 4.2 Variables del sistema

El sistema tiene cuatro variables endógenas: el crecimiento real, el resultado primario, el riesgo país, medido por el diferencial del índice EMBI de J.P. Morgan para Argentina, y el tipo de cambio real multilateral. La Tabla 4.1 resume el rol de cada variable.

**Tabla 4.1. Variables del SVARX**

| Variable | Rol | Fundamento |
|------------------------|----------------------|------------------------------------------------------|
| Crecimiento real del PIB | Endógena | Entra en la identidad (Celasun et al., 2006). Serie original; la estacionalidad la absorben variables binarias trimestrales (Lütkepohl, 2005). |
| Resultado primario sin rentas de la propiedad (% del PIB) | Endógena | Entra en la identidad; el coeficiente de la deuda rezagada es la reacción fiscal de Bohn (1998). |
| EMBI | Endógena | Riesgo país, parte de la tasa en dólares. |
| TCRM | Endógena | Valuación de la deuda en moneda extranjera (Calvo et al., 2003); aproxima el tipo de cambio real efectivo de fin de período usado por el FMI (2026, anexo II, cuadro 6, nota 1). |
| Deuda federal bruta (% del PIB) | Predeterminada: entra rezagada y evoluciona por la identidad | Retroalimentación de la deuda (Favero y Giavazzi, 2007). En la extensión la reemplaza la deuda consolidada con el BCRA. |
| Variación de la tasa de la FED | Exógena, con dos rezagos | *Shock* externo de H2. |
| VIX | Exógena | Condiciones financieras globales, la única variable global con efectos robustos en Adler y Sosa (2013). |
| Variables binarias de quiebre | Exógenas | Quiebres en la media de la deuda federal bruta 1996-2025 (Bai y Perron, 2003); entran como escalones. Se recalculan al cambiar de perímetro de deuda. |
| Variables binarias presidenciales | Exógenas | Una por mandato (De la Rúa, Duhalde, N. Kirchner, C. Fernández de Kirchner, Macri, A. Fernández y Milei; Menem es la referencia), para controlar los cambios de orientación de la política económica entre administraciones (sección 3.6). |

Fuente: elaboración propia.

Toda la tesis usa una sola definición, el resultado primario del Sector Público Nacional sin rentas de la propiedad. El FMI excluye de su resultado primario las transferencias de utilidades del BCRA (FMI, 2026, cuadro 1, nota 4), y la fuente pública no separa esas transferencias del resto de las rentas de la propiedad, así que la serie sin rentas es la que las deja afuera. En el perímetro consolidado con el BCRA esas utilidades son, además, un flujo interno. El resultado primario con rentas de la propiedad se usa como variante de robustez.

Favero y Giavazzi (2007) muestran que un VAR fiscal sin la retroalimentación de la deuda está mal especificado, porque el nivel de deuda condiciona la política fiscal y las tasas. La deuda rezagada entra en las ecuaciones y evoluciona con la identidad, de modo que la acumulación es contablemente exacta.

## 4.3 Variables exógenas

Argentina es una economía pequeña y abierta, y sus variables no afectan la tasa de la FED ni el VIX, que forman un bloque exógeno, el supuesto estándar en estos VAR (Canova, 2005; Cushman y Zha, 1997; Uribe y Yue, 2006). El efecto de la FED es un multiplicador dinámico de la variable exógena y no depende de cómo se identifiquen los *shocks* argentinos.

La serie es la tasa de fondos federales, con la tasa sombra de Wu y Xia (2016) en el límite cero. La serie cambia de tramo en cuatro trimestres. Entra al límite cero en 2009T1 y en 2020T2 y sale de él en 2016T1 y 2022T1. En esas cuatro transiciones la variación se calcula con la tasa efectiva en los dos trimestres, para no confundir el cambio de serie con un cambio de política; dentro de cada tramo se usa la propia serie.

**Tabla 4.2. Canales por los que opera el *shock* de la FED**

| Canal | Variable del modelo | Efecto en la identidad |
|--------------------------------------|----------------------|----------------------------------------|
| Prima de riesgo soberano (Uribe y Yue, 2006) | EMBI | Eleva la tasa en dólares. |
| Depreciación real (Calvo et al., 2003) | TCRM | Aumenta en pesos la deuda en moneda extranjera. |
| Menor crecimiento (Neumeyer y Perri, 2005) | Crecimiento real | Empeora el diferencial entre tasa y crecimiento. |
| Respuesta fiscal | Resultado primario | Cambia el flujo que reduce la deuda. |
| Costo de la deuda en dólares | Tasa de la FED | Entra directamente en la tasa en dólares. |

Fuente: elaboración propia.

Las tres primeras filas son los canales de la literatura que el modelo incluye (sección 3.4); las dos últimas, la respuesta fiscal y el costo directo de la deuda en dólares, que entra por construcción en la identidad, son mecanismos de su estructura.

El canal cuasifiscal solo interviene en la extensión consolidada, a través de su serie de deuda; no se proyecta por separado porque los pasivos remunerados del BCRA son mínimos desde 2024 (FMI, 2025, anexo II).

Se incorporan siete binarias, una por mandato, con Menem (1996T1-1999T3) como categoría de referencia: De la Rúa (1999T4-2001T3), Duhalde (2001T4-2003T1), N. Kirchner (2003T2-2007T3), C. Fernández de Kirchner (2007T4-2015T3), Macri (2015T4-2019T3), A. Fernández (2019T4-2023T3) y Milei (desde 2023T4). Cada trimestre se asigna al presidente en funciones al cierre; la excepción es 2001T4, que terminó con presidentes interinos y se asigna al gobierno de Duhalde, que asumió el 2 de enero de 2002. Las fechas las fija el calendario electoral salvo en los cambios de gobierno de la crisis de 2001-2003; la política económica en sí, que responde a la economía, queda recogida en el resultado primario, que es endógeno. Estas binarias controlan los cambios de régimen entre administraciones, que la sección 3.6 vincula con el endeudamiento. Como la simulación se hace en desvíos respecto del escenario base (sección 4.6, paso 1), las binarias no intervienen en la proyección 2026-2035. Cada una consume grados de libertad en las cuatro ecuaciones, así que se contrasta su significancia conjunta con una prueba de Wald en cada ecuación y una prueba de razón de verosimilitud del sistema con la corrección de Sims (1980); el factor de inflación de la varianza no se usa porque no es estándar en un VAR. La especificación sin ellas se informa como robustez (sección 6.6).

Las binarias presidenciales y las de quiebre pueden ser colineales cuando un quiebre coincide con un cambio de gobierno. El Apéndice (sección A.3) ubica cada quiebre de Bai y Perron respecto de los cambios de gobierno. Cuando coinciden, como el de 2001T4 con el inicio del gobierno de Duhalde, las binarias presidenciales reemplazan a la de quiebre; los quiebres dentro de un mandato (2006T2 y 2018T1) se conservan. Los quiebres se recalculan al cambiar de perímetro de deuda (federal frente a consolidada); al recortar el inicio de la muestra se conservan los quiebres que caen dentro del tramo estimado.

## 4.4 Identificación de los *shocks* domésticos

Los residuos del VAR, u, se relacionan con cuatro *shocks* estructurales, ε, mediante u = S ε. La identificación usa restricciones de impacto en la línea de Blanchard y Perotti (2002) para el bloque fiscal y de actividad, con un bloque cambiario y de riesgo (EMBI y TCRM) identificado en conjunto. La matriz S impone estas restricciones en el trimestre del impacto (Tabla 4.3):

En el bloque fiscal, al resultado primario se le descuenta su respuesta automática al ciclo, con una elasticidad de 0,25 respecto del crecimiento, un valor que se justifica más abajo; separar así el componente automático del discrecional es la idea de Blanchard y Perotti (2002); el resto es el *shock* discrecional, que tarda más de un trimestre en reaccionar a la actividad. En el de actividad, el crecimiento puede responder al *shock* fiscal en el trimestre; su *shock* es la parte del residuo que el fiscal no explica.

En el bloque cambiario y de riesgo, el EMBI y el TCRM responden en el trimestre a los otros dos *shocks*, pero el resultado primario y el crecimiento no responden en el trimestre a los de este bloque, por los rezagos de decisión de Blanchard y Perotti (2002) y la rigidez del producto de los VAR monetarios (Christiano et al., 1999). En el caso del resultado primario hay un argumento en contra, ya que los derechos de exportación dependen del tipo de cambio. El efecto contemporáneo debería ser pequeño porque la recaudación se liquida con rezago respecto de la depreciación y el gasto se fija en el presupuesto, pero no se descarta; por eso la identificación con el resultado primario último, que lo deja responder en el trimestre, se presenta como una alternativa de igual peso (Apéndice, sección A.7). Dentro del bloque se usa una ortonormalización arbitraria y solo se informa la contribución conjunta, que no depende de ella.

**Tabla 4.3. Restricciones de impacto (S)**

| Variable | *Shock* fiscal | *Shock* de actividad | Bloque cambiario y de riesgo |
|---|---|---|---|
| Resultado primario | libre | 0,25 × respuesta del crecimiento | 0 |
| Crecimiento | libre | libre | 0 |
| EMBI | libre | libre | libre |
| TCRM | libre | libre | libre |

Fuente: elaboración propia sobre la base de Blanchard y Perotti (2002).

Para la OCDE, la semielasticidad del saldo fiscal, como porcentaje del PIB, respecto de la brecha del producto es de 0,44 en promedio (Girouard y André, 2005), con datos anuales; en el esquema de Blanchard y Perotti (2002), este parámetro no puede estimarse de manera endógena dentro del mismo trimestre sin imponer una restricción externa, porque el efecto contemporáneo de la actividad sobre el saldo fiscal no está identificado a la vez que el multiplicador fiscal. Aquí se aplica a un crecimiento trimestral sin desestacionalizar frente a un resultado primario anualizado. Las unidades son compatibles en el trimestre del impacto. Las variables binarias trimestrales absorben la estacionalidad, y entonces la innovación del crecimiento es una sorpresa en el nivel del producto del trimestre, que mueve la brecha en la misma proporción si el producto potencial no cambia, y el resultado primario anualizado se mide, como el saldo de la OCDE, en puntos del PIB. La equivalencia es aproximada, porque la recaudación argentina depende más del comercio exterior y de la inflación que la de los países de la OCDE. Por esas diferencias, la tesis toma 0,25, un valor intermedio entre la ausencia de respuesta automática y el promedio de la OCDE, como cota plausible del ajuste automático y no como una magnitud calibrada; por eso la simulación se repite con elasticidades de 0 y 0,5.

La robustez incluye también dos ordenamientos de Cholesky (resultado primario primero y resultado primario último), cuyas matrices de impacto se muestran en el Apéndice (sección A.7) con el mismo formato que la matriz estructural y el orden de las variables.

Las variables externas no requieren identificación. Forman un cuarto bloque, externo, medido con las innovaciones históricas de la FED y del VIX (sección 4.6).

## 4.5 Ventana, niveles, rezagos e inferencia

Los datos cubren 1996-2025. Las ecuaciones se estiman con los trimestres 1998T2-2025T4 (111 observaciones) en todas las especificaciones. El límite lo fija la deuda federal bruta trimestral del MECON, que empieza en 1998T1 y entra rezagada; los trimestres anteriores de la ventana sirven como condiciones iniciales de los demás rezagos, y los órdenes del VAR se comparan, hasta seis, sobre esas mismas observaciones (Lütkepohl, 2005, sec. 4.3).

Dos series no tienen dato publicado en toda la ventana. La serie diaria del EMBI para Argentina empieza en diciembre de 1998; para 1996T1-1998T3 se reconstruye con su relación con el diferencial entre la tasa de préstamos interfinancieros en dólares del BCRA y la tasa de fondos federales, estimada en la superposición 1998T4-2001T3. El índice del TCRM del BCRA empieza en enero de 1997; el de 1996 se encadena hacia atrás con las variaciones del tipo de cambio real efectivo amplio del Banco de Pagos Internacionales (BIS). Con dos rezagos, ninguno de los dos empalmes pesa mucho en la estimación. El TCRM de 1996 no entra en ella y el EMBI reconstruido solo aparece en 1998T2-1998T3 y como rezago en 1997T4-1998T1. La construcción está en el Capítulo 5 y la validación, en el Apéndice, sección A.2. Con datos desde 1999, sin el empalme del EMBI, los resultados casi no cambian (sección 6.6).

Los quiebres de Bai y Perron (2003) se estiman sobre la media de la deuda, una serie muy persistente en la que el procedimiento tiende a detectar quiebres espurios, y se aplican como cambios de nivel en las cuatro ecuaciones aunque se hayan detectado solo en la deuda. Se aceptan así porque la deuda argentina tuvo cambios de nivel discretos y de origen conocido (el canje y el default de 2001-2005, la reestructuración de 2020) que afectan a las demás variables, y la especificación sin ellos se informa como robustez (sección 6.6). Los quiebres se recalculan al cambiar de perímetro de deuda, y el Apéndice, sección A.3, los contrasta con los cambios de gobierno.

Un VAR en niveles es consistente aunque haya raíces unitarias, sin imponer cointegración, pero algunos estimadores no tienen distribución estándar (Sims et al., 1990); por eso la inferencia usa *bootstrap*. Las pruebas de Dickey y Fuller aumentada (ADF; Dickey y Fuller, 1979) y de Kwiatkowski, Phillips, Schmidt y Shin (KPSS; Kwiatkowski et al., 1992) no clasifican con claridad la mayoría de las series (Apéndice, sección A.3). La sección 6.6 compara los resultados con especificaciones en que el resultado primario, el EMBI y el TCRM entran en variación.

Un VAR es estable si todos los autovalores de su matriz compañera tienen módulo menor que uno, condición para las respuestas al impulso y la simulación (Lütkepohl, 2005, cap. 2). Entre los órdenes estables se toma el del criterio de Schwarz, que Ivanov y Kilian (2005) recomiendan para datos trimestrales con menos de 120 observaciones (la muestra efectiva es de 111); si sus residuos rechazan la ausencia de autocorrelación en la prueba Portmanteau multivariada asintótica con 12 rezagos al 5% (Lütkepohl, 2005, sec. 4.4), se toma el menor orden mayor que la elimine. Si ninguno la elimina, se usa el orden del criterio de Hannan-Quinn. En la especificación principal, Schwarz elige uno, con residuos autocorrelacionados (p < 0,001), y ningún orden estable pasa la prueba al 5%. El criterio de Hannan-Quinn elige dos rezagos (p = 0,031 en la prueba Portmanteau; con tres, p = 0,014), con un autovalor máximo de 0,776. La autocorrelación residual leve que queda se informa como una limitación (sección 7.6), y los resultados se presentan también con uno y con tres rezagos (sección 6.6 y Apéndice, sección A.10). Akaike elige seis, un orden inestable (raíz máxima 1,008) (Apéndice, sección A.4).

La estimación central usa los parámetros de mínimos cuadrados ordinarios (MCO). Los intervalos de 90% salen de un *bootstrap* de bloques móviles de cuatro trimestres sobre los residuos, de diseño recursivo (Brüggemann et al., 2016), adaptado para regenerar también la serie de deuda mediante un sistema auxiliar. Brüggemann et al. (2016) muestran que en VAR estables con heterocedasticidad condicional de forma desconocida e innovaciones sin autocorrelación serial el *bootstrap* salvaje no reproduce la estructura de cuarto orden de las innovaciones, de la que dependen las respuestas estructurales, y por eso no se usa. Los intervalos son percentiles de Hall (1992), que corrigen el sesgo de la distribución *bootstrap* respecto de la estimación puntual. Como el remuestreo es en bloques, preserva la heterocedasticidad condicional de forma desconocida, que aparece en la ecuación del TCRM (Apéndice, sección A.5). Para las varianzas y las participaciones de la descomposición, que son cantidades acotadas, los intervalos son percentiles simples de las réplicas y no de Hall. La corrección de sesgo de Kilian (1998) se informa como robustez. Se usan 1.000 réplicas. Con 200, cada cola de un intervalo de 95%, que es el que se emplea para la corrección de Bonferroni, quedaba definida por unas cinco observaciones y su precisión empírica era insuficiente.

## 4.6 Simulación de Monte Carlo

### Escenario base

El escenario base es el del FMI (2026, anexo II, cuadro 6), de mayo de 2026: crecimiento real $g$, deflactor $\pi$, tasa efectiva $i$, resultado primario $pb$, ajuste *stock*-flujo $sf$ e inflación relativa $ri$ (efecto de la depreciación nominal sobre la deuda en moneda extranjera). Aplicada al stock del FMI, la identidad reproduce su senda con un desvío máximo de 0,12 puntos del PIB. La robustez usa el escenario de 2025 (FMI, 2025, anexo II).

### Identidad de la deuda

Para cada año $t$ de 2026 a 2035:

$$d_t = d_{t-1} M_t - pb_t + sf_t \frac{a\, d_{t-1}}{a^{FMI} d^{FMI}_{t-1}} + ri_t \frac{(1-a)\, d_{t-1}}{(1-a^{FMI})\, d^{FMI}_{t-1}}$$

$$M_t = \frac{\left(1 + i_t + (1-a)\, x_t\right)\left(1 + (1-a)\, e_t\right)}{(1+\pi_t)(1+g_t)},$$

donde $a$ es la proporción de la deuda en pesos (0,422 para la federal bruta y 0,315 para la consolidada con el BCRA), $a^{FMI}$ y $d^{FMI}$ son la proporción y el stock del FMI, $e_t$ es el desvío de la depreciación real que simula el SVARX, $x_t$ es el desvío de la tasa en dólares (EMBI y nivel de la tasa de la FED), y $g_t$ y $pb_t$ combinan los valores del escenario base con los desvíos simulados de crecimiento y resultado primario del SVARX. El ajuste *stock*-flujo, sobre todo capitalización de deuda indexada en 2026 y 2027, se escala por la deuda en pesos respecto de la del FMI, y la inflación relativa, por la deuda en moneda extranjera. La proporción en pesos queda fija, como supone el FMI (2021, anexo VI, párr. 6). La tasa en dólares se reprecia a medida que vence la deuda, y cada año se refinancia la fracción $\lambda = 0{,}282$, cociente entre las necesidades brutas de financiamiento y la deuda promedio de los seis primeros años del escenario. Como incluye letras en pesos de corto plazo, se informa la sensibilidad a $\lambda = 0{,}15$ y $0{,}40$.

### Algoritmo

La simulación sigue cuatro pasos. Primero, el SVARX se simula durante 40 trimestres en desvíos respecto del escenario base, de modo que la constante y las variables binarias no intervienen. Segundo, el VIX y el nivel de la tasa de la FED siguen procesos autorregresivos de orden uno, AR(1), estimados en la muestra (coeficientes de 0,703 y 0,972). Sus innovaciones históricas se remuestrean junto con los *shocks* estructurales, por fecha, en bloques de ocho trimestres, como los bloques de dos años del FMI (2021, anexo VI). Se conservan así las colas gordas, la correlación entre variables y la autocorrelación remanente. Tercero, al final de cada año los desvíos se anualizan: el del crecimiento es la variación del promedio anual del nivel del PIB; los del resultado primario y el EMBI, promedios del año; el del nivel de la tasa de la FED, el valor del cuarto trimestre; y el del TCRM, la variación de fin de año dividida por el nivel del TCRM de fines de 2025. Cuarto, la retroalimentación se actualiza al cierre de cada año, porque la identidad del FMI es anual. Dentro del año, las ecuaciones usan el desvío de la deuda del cierre anterior respecto de la senda base.

### Métrica de no estabilización

La no estabilización se mide de dos maneras. La medida principal, con la que se contrastan H1b y la condición (ii) de H1a, es la definición operativa del FMI, porque las cifras con que se compara H1b surgen de ella y la hipótesis exige comparar magnitudes equivalentes. La medida complementaria es una métrica anual, que la tesis agrega porque capta un riesgo que la definición del FMI deja afuera por construcción, el de la valuación de la deuda en moneda extranjera año por año. Se define primero la métrica anual, porque la del FMI se obtiene de ella como caso particular.

La métrica anual aplica la definición del FMI (2021, párr. 53) año por año: la deuda no se estabiliza en el año $T$ si el resultado primario del escenario base es menor que el que la estabilizaría ese año en la trayectoria simulada,

$$pb^*_T = d_{T-1}\,(M_T - 1) + sf_T + ri_T,$$

con $sf$ y $ri$ escalados como en la identidad. Equivale a que la deuda de $T$, con el resultado primario del escenario, supere a la de $T-1$, e incluye así la valuación de la deuda en moneda extranjera y el ajuste *stock*-flujo de ese año.

La medida principal es una reconstrucción de la definición operativa del FMI, la que el organismo usa para las cifras con que se compara H1b; como el FMI no publica el cálculo, la tesis la reconstruye a partir de su guía. El resultado primario que estabiliza la deuda se calcula sin variación del tipo de cambio real ni ajuste *stock*-flujo, combinando los impulsores del escenario en el año final con el desvío promedio de la trayectoria (FMI, 2022, recuadro 3 y párr. 63). La tesis usa los impulsores del escenario en el año $T$ más el desvío promedio de la trayectoria desde 2026,

$$pb^{*FMI}_T = d_{T-1}\left(\frac{1 + i_T + (1-a)\,\bar{x}_T}{(1+\pi_T)(1+g_T+\bar{g}_T)} - 1\right) + ri_T,$$

donde $\bar{x}_T$ y $\bar{g}_T$ son los desvíos promedio de la tasa en dólares y del crecimiento entre 2026 y $T$ (en la variante del canal de tasas en pesos se suma el desvío de la tasa en pesos). El término $ri_T$ es la inflación relativa del escenario base escalada por $d_{T-1}$ como en la identidad, sin desvío cambiario simulado. La definición excluye los desvíos del tipo de cambio real, no la valuación prevista en el escenario, que el recuadro 3 incluye a través de la inflación relativa. Se informa también una lectura literal del recuadro que promedia además $i$, $g$, $\pi$ y el resultado primario del escenario, manteniendo $ri_T$ del año final.

Las dos métricas se miden en 2031 y en 2035, los últimos años de los abanicos de mediano plazo y de diez años del FMI. Como medidas alternativas se usan la métrica anual con el resultado primario simulado y la probabilidad de que la deuda de 2031 supere a la de 2029.

### Estimación

La estimación central usa 20.000 trayectorias; los intervalos, 1.000 réplicas de parámetros con 1.000 trayectorias cada una. Todas las especificaciones comparten los números aleatorios, y sus diferencias no provienen del sorteo.

### Descomposición de la varianza

La simulación es no lineal, y los *shocks* domésticos y los externos se remuestrean juntos por fecha, de modo que las contribuciones por bloque no suman 100% de manera automática. Para cada bloque (fiscal, actividad, cambiario y de riesgo, externo) se simula la deuda de 2035 con las trayectorias de *shocks* de ese bloque solamente, con los demás en cero, y se calcula la varianza entre trayectorias. La participación de cada bloque es su varianza sobre la suma de las varianzas de los cuatro bloques; el denominador no es la varianza de la simulación completa, por la no linealidad y porque los bloques están correlacionados. Esa suma y la varianza total se informan en el Apéndice, sección A.9. El bloque externo se abre en tres partes con el mismo denominador: el VIX solo, la tasa de la FED sola y la tasa de la FED con solo su efecto directo en la identidad (el costo de la deuda en dólares), sin la respuesta de las variables del sistema. La diferencia entre la tasa de la FED completa y la directa es el efecto indirecto. Estas aperturas no son aditivas.

### Escenarios de la FED

En el primero, el nivel de la tasa queda 0,501 puntos por encima del base en forma permanente desde 2026T1, un desvío estándar de su variación trimestral en la muestra. El segundo repite en 2026-2029 la senda trimestral de 2022-2025, que llevó la tasa de 0,08% a un máximo de 5,33% y a 3,90% a fines de 2025. El nivel sube 5,25 puntos, baja 1,43 y desde 2030 queda 3,82 puntos por encima del base hasta 2035.

### Variantes

En el canal de tasas domésticas, el desvío del EMBI reprecia también la deuda en pesos como ejercicio de sensibilidad que traslada al tramo en moneda local la prima de riesgo soberano documentada para deuda en dólares (Neumeyer y Perri, 2005; Uribe y Yue, 2006). La variante a la manera del FMI aplica su procedimiento (FMI, 2021, anexo VI; FMI, 2023): desvíos respecto de la media de los cuatro impulsores anuales de la ventana 1996-2025 (tasa real efectiva, crecimiento, depreciación real y resultado primario; el primer año con los cuatro impulsores es 1997), remuestreados en bloques de dos años, con la misma identidad y punto de partida, y con las dos métricas. Las demás variantes quitan la retroalimentación, usan el resultado primario con rentas de la propiedad, usan uno o tres rezagos, omiten los quiebres, las binarias presidenciales o los *shocks* de 2001T4-2005T3, usan solo el EMBI observado (datos desde 1999, sin empalme), empiezan en 2004, anulan el ajuste *stock*-flujo, corrigen el sesgo o usan el escenario de 2025. Con la principal suman 21 especificaciones del SVARX. Dos de ellas son equivalentes y dan los mismos resultados. Con una elasticidad cíclica de cero, el *shock* fiscal absorbe toda la covarianza con el crecimiento, igual que en el ordenamiento de Cholesky con el resultado primario primero.

El procedimiento del FMI genera *shocks* en forma reducida, sin separar el fiscal del cambiario ni aislar la FED, y no permite descomponer la incertidumbre ni contrastar H2; por eso la especificación principal es el SVARX. Su identificación reparte la varianza entre bloques sin alterar la probabilidad central, porque los *shocks* estructurales reconstruyen los mismos residuos con cualquier S. Los intervalos sí difieren de una identificación a otra. En cada réplica la matriz S se reestima, mientras que los *shocks* históricos se calculan con la S de la estimación central, y por eso el residuo reconstruido en las réplicas depende de la identificación.

## 4.7 Contraste de las hipótesis

La Tabla 4.4 resume la medida y el criterio con que se contrasta cada hipótesis.

**Tabla 4.4. Medidas y criterios de contraste**

| Hipótesis | Medida | Criterio |
|------------|----------------------------|--------------------------------------------------------------|
| H1a | Contribución de cada bloque de *shocks* a la varianza de la deuda simulada en 2035; y suficiencia del superávit | (i) La contribución de los bloques no fiscales supera a la del fiscal, con un intervalo de 90% de la diferencia que excluye el cero. (ii) Con el resultado primario de todos los años desplazado en la misma magnitud hasta que el de 2031 alcanza su máximo anual de 1996-2025, la probabilidad de no estabilización en 2031 sigue superando la cifra del FMI (1%). H1a se respalda si se cumplen las dos condiciones. La condición (ii) se evalúa con la definición operativa del FMI; la métrica anual se informa como complemento. |
| H1b | Probabilidad de no estabilización con el escenario base del FMI, en 2031 y en 2035, con la definición operativa del FMI (la métrica anual se informa como complemento) | El límite inferior del intervalo de 90% supera la cifra del FMI para el mismo horizonte (contraste unilateral al 5%): 1% a mediano plazo y menos de 3% a diez años (FMI, 2026). |
| H2 | Diferencia en esa probabilidad y en la deuda esperada en 2035 entre cada escenario de la FED y el base | El intervalo de 90% de la diferencia excluye el cero en las dos medidas. Si lo cumple en una medida o en un escenario y no en los otros, H2 se declara parcialmente respaldada y se informa cuál. |

Fuente: elaboración propia.

Como las cuatro participaciones de la condición (i) suman 100, esa condición equivale a que el bloque fiscal explique menos de la mitad de la varianza; la que contrasta que el superávit no baste es la condición (ii). El veredicto de H1a (ii) y de H1b se establece con la definición operativa del FMI. Como la métrica anual puede llevar a un resultado distinto, también se informa, pero no decide el contraste.

H2 se evalúa al final del horizonte porque el efecto de una tasa más alta se acumula; la diferencia en 2031 se informa. Como H1b se contrasta en dos horizontes y H2 en dos escenarios, se informa también si cada conclusión resiste la corrección de Bonferroni, con intervalos de 95%.

La condición (ii) de H1a se evalúa con un análisis de la suficiencia del superávit. Se desplaza en la misma magnitud el resultado primario de todos los años y se informan la probabilidad cuando el de 2031 alcanza el máximo anual de 1996-2025 y el desplazamiento que lleva la de 2031 al 1% que estima el FMI para Argentina, cifra que es una estimación para el país y no un umbral de riesgo.
