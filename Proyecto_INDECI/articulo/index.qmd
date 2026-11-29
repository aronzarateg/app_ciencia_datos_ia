---
title: "Avance del artículo científico · Unidad III"
subtitle: "Interpretabilidad, generalización temporal y reproducibilidad · INDECI 2003–2025"
author:
  - Ruth Maritza Quispe Pampa
  - Aron Zarate Gonzales
  - Alcides Flores Paredes
  - Guido Nicomedes Mamani Zapana
  - Alfredo Pezo Ríos
date: "2026-11-29"
lang: es
format:
  html:
    toc: true
    toc-depth: 3
    theme: cosmo
  docx:
    toc: true
execute:
  echo: false
  warning: false
  message: false
---

> **Estado editorial (29/11/2026).** Avance correspondiente a los pasos 1–5 de la guía de Unidad III. Integra resultados previos de las Unidades II y III, un análisis **exploratorio adicional** por año y región natural de prueba y un modelo didáctico reconstruido y verificado. La comprobación LIME y la publicación con DOI y tablero público siguen pendientes. La ampliación del título sobre generalización temporal se realizó **después** de observar resultados iniciales, y no se presenta como hipótesis confirmatoria registrada previamente.

# Título de la investigación

**Desempeño predictivo, generalización temporal e interpretabilidad de modelos de aprendizaje automático para clasificar emergencias de origen natural con y sin personas damnificadas en el Perú, 2003–2025**

# Resumen preliminar

**Objetivo.** Comparar modelos de aprendizaje automático para clasificar registros de emergencias naturales con y sin damnificados, examinar la generalización temporal y describir las variables que contribuyen a sus predicciones. **Métodos.** Se utilizaron 106 301 registros INDECI/SINPAD del periodo 2003–2025, de los cuales 29 653 (27,9 %) registraron al menos una persona damnificada. Se consideraron cinco predictores originales: tipo de peligro, departamento, región natural, mes y año. El desarrollo correspondió a 2003–2022 (n = 72 300) y la prueba a 2023–2025 (n = 34 001). Se retomó la comparación de algoritmos de la Unidad II y se analizó una ejecución didáctica de Random Forest con 40 árboles de la Unidad III. **Resultados.** LightGBM presentó el mayor AUC global de prueba en la comparación anterior (0,719); el Random Forest didáctico alcanzó AUC = 0,673. En este último, el AUC fue 0,672 en 2023, 0,692 en 2024 y 0,660 en 2025. Con umbral 0,06 elegido durante validación, la sensibilidad global fue de 88,2 % y la especificidad de 32,4 %. SHAP aproximado destacó año, lluvia intensa y bajas temperaturas. **Conclusión.** Se observó capacidad discriminativa moderada y variación temporal, acompañadas de numerosos falsos positivos al priorizar sensibilidad. La evaluación por región mostró AUC de 0,575 en selva alta y 0,681 en sierra y costa; se requieren explicabilidad ampliada y validación adicional antes de cualquier uso operativo.

**Palabras clave:** INDECI; aprendizaje automático; generalización temporal; Random Forest; SHAP; emergencias naturales.

# 1. Introducción

La información histórica sobre emergencias de origen natural es relevante para estudiar patrones de daño y las limitaciones de los modelos que intentan identificar situaciones con personas damnificadas. El Sistema de Información Nacional para la Respuesta y Rehabilitación (SINPAD), administrado por el Instituto Nacional de Defensa Civil (INDECI), publica registros de distintos lugares y años del Perú. Estos registros permiten desarrollar modelos supervisados y evaluar si las relaciones aprendidas en periodos anteriores se mantienen en años posteriores.

Hu et al. (2022) propusieron un método en dos etapas para predecir consecuencias humanas de emergencias, distinguiendo primero la presencia de víctimas y después su cantidad. Kumar et al. (2023) exploraron ensambles y selección de características en cartografía de susceptibilidad a deslizamientos en el sur del Perú. Quiliche et al. (2025) examinaron vulnerabilidad de hogares a inundaciones y deslizamientos en el Perú mediante aprendizaje supervisado. Aunque relacionados metodológicamente, estos estudios utilizan desenlaces y unidades de análisis distintos de los registros distritales de INDECI; sus métricas no son directamente comparables con las presentes. Las referencias se revisaron en las fuentes editoriales correspondientes.

El objetivo fue **evaluar y comparar el desempeño predictivo, la generalización temporal y la interpretabilidad** de modelos supervisados que clasifican registros de emergencias naturales según la presencia reportada de damnificados. De forma exploratoria se planteó evaluar la heterogeneidad regional del desempeño. El estudio no pretende pronosticar la ocurrencia de desastres ni establecer causalidad.

# 2. Materiales y métodos

## 2.1 Diseño, fuente y variables

Se desarrolló un análisis cuantitativo, retrospectivo y de datos secundarios publicados por INDECI/SINPAD para 2003–2025. De 142 139 registros de la base original se seleccionaron 106 301 correspondientes a peligros de origen natural; la unidad de análisis fue el **registro distrital de emergencia**, no una persona ni necesariamente un evento independiente. La variable binaria se definió operativamente con `DAMNIFICADOS > 0` para presencia y `DAMNIFICADOS = 0` para ausencia reportada, sujeto a verificar el significado administrativo del cero. Los predictores fueron tipo de peligro, departamento, región natural, mes y año. No se introdujeron afectados, fallecidos ni daños materiales como predictores porque son resultados asociados a la emergencia y podrían producir fuga directa de información. Se empleó una separación histórica: desarrollo 2003–2022 y prueba independiente 2023–2025.

## 2.2 Modelado e interpretación

En la Unidad II se compararon árbol de decisión, Elastic Net, Random Forest, XGBoost, LightGBM, Stacking y una red neuronal. Los modelos tradicionales utilizaron cinco validaciones temporales con años de validación de 2018 a 2022 y entrenamiento exclusivamente en años previos. En la Unidad III se retomó un Random Forest didáctico de **40 árboles**, semilla 2026, `max_features='sqrt'` y `min_samples_leaf=1`, sin optimización por grilla. Se evaluó mediante AUC-ROC y PR-AUC, así como sensibilidad, especificidad y falsos negativos/positivos. El umbral 0,06 se eligió mediante maximización de F2 en predicciones de validación temporal, **sin utilizar el conjunto de prueba para seleccionarlo**.

Para la interpretabilidad se aplicó SHAP aproximado con `TreeExplainer` y la opción `approximate=True` sobre una muestra de **25 registros de prueba**, usando los predictores transformados mediante *one-hot encoding*. Se guardaron un resumen global y una cascada local. Se examinó también un escenario hipotético que sustituye una característica por otra categoría, sin considerarlo un contrafactual causal ni necesariamente factible. El script incluye un procedimiento LIME, pero **su salida no está verificada** en el conjunto de archivos disponible. La interpretación documentada corresponde al bosque didáctico y no debe atribuirse automáticamente al LightGBM de la Unidad II.

## 2.3 Evaluación adicional de generalización temporal y reproducibilidad

A partir de las predicciones de prueba ya guardadas se calcularon AUC-ROC, PR-AUC, sensibilidad y especificidad para 2023, 2024 y 2025, conservando el **mismo modelo** y el umbral de validación de 0,06. Como exploración de incertidumbre se obtuvieron intervalos percentiles del 95 % para cada AUC mediante **450 remuestreos estratificados por resultado dentro de cada año**, con semillas reproducibles. Estos intervalos cuantifican variación bajo el esquema de remuestreo de registros, pero no incorporan posible dependencia entre reportes de una misma emergencia. El análisis anual se incorporó después de la revisión de la propuesta y debe considerarse exploratorio. Se evaluó adicionalmente el rendimiento por región natural y departamento, alineando las **34 001 predicciones originales** con los registros del CSV mediante igualdad exacta de año y desenlace, y comprobando previamente el SHA-256 del archivo. Se calculó AUC-ROC y PR-AUC por grupo, sensibilidad y especificidad con el mismo umbral 0,06. Para los cuatro AUC regionales se obtuvieron intervalos percentiles mediante 350 remuestreos estratificados por desenlace en cada región; estos intervalos son orientativos porque no modelan la dependencia entre registros de una misma emergencia.

Los scripts, tablas y figuras se conservaron en el proyecto RStudio/Quarto. La ejecución local del taller mostró Python 3.13.18, pero las versiones exactas de bibliotecas deberán documentarse mediante `python -m pip freeze` en el equipo donde se realizó el entrenamiento. No se afirma que exista aún un repositorio público archivado ni un DOI.

# 3. Resultados

## 3.1 Comparación previa de clasificadores

En la **tabla 1** se presentan los resultados registrados en la Unidad II. LightGBM obtuvo el mayor AUC de prueba, sin que la pequeña diferencia respecto a Random Forest y XGBoost permita inferir superioridad estadística. El AUC de validación de la red neuronal provino de un año independiente y no equivale a la media de cinco validaciones de los otros modelos.

**Tabla 1.** AUC de los modelos evaluados previamente (Unidad II).

| Modelo | Validación, media ± DE | Prueba 2023–2025 |
|:---|---:|---:|
| Árbol de decisión | 0,695 ± 0,037 | 0,643 |
| Elastic Net | 0,711 ± 0,028 | 0,680 |
| Random Forest | 0,753 ± 0,031 | 0,713 |
| XGBoost | 0,746 ± 0,029 | 0,712 |
| **LightGBM** | **0,755 ± 0,040** | **0,719** |
| Stacking | 0,675 ± 0,039 | 0,646 |
| Red neuronal elegida | Validación 2022: 0,754 | 0,704 |

*Nota.* Las cifras proceden de la comparación anterior, no de un entrenamiento realizado nuevamente para este avance. El Random Forest de la Unidad III es **otra configuración**, de 40 árboles.

## 3.2 Random Forest didáctico: desempeño global

En los cinco años de validación (2018–2022), el Random Forest de 40 árboles obtuvo AUC promedio de **0,708 ± 0,032**. En la prueba final 2023–2025 alcanzó **AUC = 0,673** y **PR-AUC = 0,457**. La clasificación con umbral 0,06 detectó 8 896 de los 10 082 registros positivos y omitió 1 186; al mismo tiempo generó 16 180 falsas alarmas entre los registros negativos. Las tasas correspondientes fueron sensibilidad de 88,2 % y especificidad de 32,4 %. Con umbral 0,50, el modelo detectó solamente 3 161 positivos (sensibilidad 31,4 %), con 3 277 falsos positivos. El umbral de 0,06 fue elegido para la práctica por F2 en validación; no constituye una recomendación operativa.

![Figura 1. Matriz de confusión del Random Forest didáctico en el conjunto de prueba, con umbral 0,06; el modelo produjo numerosas falsas alarmas.](../resultados/figuras/anexo_matriz_confusion_RF.png){width=66%}

## 3.3 Variables principales y explicaciones SHAP

En la **tabla 2** se muestran las tres variables transformadas con mayor valor SHAP absoluto medio entre los 25 registros interpretados. El valor absoluto expresa magnitud de contribución, no dirección. La dirección observada en el diagrama de puntos es solo un patrón de esta pequeña muestra, no una conclusión estable para la población. El año presentó contribuciones de ambos signos, mientras que la presencia de la categoría lluvia intensa tendió a aportar valores positivos y la categoría bajas temperaturas, negativos, en los casos evaluados.

**Tabla 2.** Tres variables con mayor contribución SHAP absoluta media en la muestra de explicación (n = 25).

| Variable codificada | Dirección observada en la muestra | SHAP absoluto medio | Concordancia con literatura |
|:---|:---|---:|:---|
| Año del registro | Mixta, no monotónica | 0,08987 | No establecer una explicación causal del año |
| Peligro: lluvia intensa (1 = sí) | Principalmente hacia presencia reportada | 0,05072 | Comparación temática pendiente de verificar |
| Peligro: bajas temperaturas (1 = sí) | Principalmente hacia ausencia reportada | 0,03712 | Comparación temática pendiente de verificar |

*Nota.* Estimación SHAP **aproximada** (Saabas) con 25 registros de prueba; no deben confundirse estos valores con efectos causales ni con el análisis SHAP exacto de todos los registros. La concordancia con la literatura no está confirmada para estas variables específicas.

![Figura 2. Resumen SHAP aproximado: año, lluvia intensa y bajas temperaturas fueron las tres variables transformadas con mayor magnitud absoluta media.](../resultados/figuras/figura_2_SHAP_global_RF.png){width=85%}

En la **figura 3** se explica un registro positivo de prueba que recibió una probabilidad estimada cercana a **0,060**, ligeramente inferior al umbral elegido (0,06). Fue un falso negativo del modelo. En la explicación local, el año 2025 aportó aproximadamente −0,32 a la salida de probabilidad, mientras que la categoría Amazonas contribuyó +0,18 y lluvia intensa aproximadamente +0,05; septiembre aportó cerca de −0,07. La cascada describe la predicción de **ese registro**, no una relación general sobre los departamentos o peligros. LIME aún necesita comprobarse antes de evaluar coincidencias entre explicadores.

![Figura 3. Explicación local SHAP aproximada de un registro con damnificados no detectado por el modelo; la salida estimada fue cercana a 0,060.](../resultados/figuras/figura_3_SHAP_local_RF.png){width=85%}

## 3.4 Generalización temporal en 2023, 2024 y 2025

En la **tabla 3** se observa que el AUC de prueba varió entre los tres años, pese a que las predicciones provinieron del mismo modelo. Los intervalos del 95 % son exploratorios y no sustituyen una evaluación que contemple posibles registros vinculados o cambios administrativos.

**Tabla 3.** Desempeño por año en el conjunto independiente de prueba del Random Forest de 40 árboles.

| Año | Registros | Positivos | AUC-ROC [IC 95 %]* | Sensibilidad % | Especificidad % |
|:---:|---:|---:|---:|---:|---:|
| 2023 | 10 114 | 2 838 | 0,672 [0,662; 0,683] | 87,7 | 35,0 |
| 2024 | 9 799 | 2 721 | 0,692 [0,681; 0,703] | 88,8 | 32,8 |
| 2025 | 14 088 | 4 523 | 0,660 [0,651; 0,669] | 88,3 | 30,0 |

*Nota.* *IC calculado mediante bootstrap estratificado, 450 réplicas por año; umbral fijo = 0,06 para sensibilidad y especificidad. Los intervalos no corrigen dependencia entre registros relacionados. Los 34 001 registros de prueba son los mismos que en el resultado agrupado.*

![Figura 4. AUC del Random Forest en los años 2023–2025; se observa variación temporal en la capacidad discriminativa.](../resultados/figuras/figura_1_AUC_anual_RF.png){width=85%}

## 3.5 Desempeño exploratorio por región natural

En la **tabla 4** se presentan los indicadores del mismo Random Forest didáctico según región natural. El AUC fue de **0,681 en costa**, **0,575 en selva alta**, **0,630 en selva baja** y **0,681 en sierra**. En la selva alta se observó la menor discriminación. Por su parte, la selva baja presentó la especificidad más reducida (12,5 %) con el umbral 0,06, aunque la sensibilidad alcanzó 90,8 %. El significado práctico depende del contexto de uso, la prevalencia de positivos y los costos de los errores.

**Tabla 4.** Rendimiento del Random Forest de 40 árboles en el periodo de prueba, según región natural.

| Región | n | Con damnificados | AUC-ROC (IC 95 % exploratorio) | Sensibilidad | Especificidad |
|:---|---:|---:|---:|---:|---:|
| Costa | 2 981 | 1 229 | 0,681 (0,661–0,700) | 88,9 % | 26,3 % |
| Selva alta | 4 285 | 1 163 | 0,575 (0,558–0,594) | 85,6 % | 24,1 % |
| Selva baja | 2 202 | 1 038 | 0,630 (0,605–0,653) | 90,8 % | 12,5 % |
| Sierra | 24 533 | 6 652 | 0,681 (0,674–0,688) | 88,2 % | 35,7 % |

*Nota.* Umbral 0,06 seleccionado previamente mediante F2 en validación temporal; no se eligieron umbrales diferentes por región. Los IC son percentiles de 350 remuestreos estratificados por resultado, suponiendo independencia entre filas. No constituyen evidencia concluyente de diferencias estadísticamente significativas entre regiones.

![Figura 5. El Random Forest mostró menor capacidad discriminativa en la selva alta durante 2023–2025.](../resultados/figuras/U3_auc_regiones_RF.png){width=86%}

La tabla por departamentos y el código para reproducir el análisis se conservan en `resultados/tablas/U3_rendimiento_por_departamento_RF.csv` y `scripts/S07S08_evaluacion_regional_INDECI.py`. Estas comparaciones son exploratorias, ya que los números de registros y las prevalencias difieren entre territorios y pueden existir reportes relacionados.

## 3.6 Escenario hipotético del caso explicado

En el archivo de la etapa P8, el caso original presentó probabilidad estimada **0,0599**. Al sustituir únicamente el mes por **marzo**, manteniendo las demás características fijas, la probabilidad calculada fue **0,4023**. Cambiar el peligro a lluvia intensa o la región natural a sierra no alteró la probabilidad en esa simulación concreta porque esos valores ya correspondían al caso. Esto constituye una sensibilidad a cambios artificiales de entrada, **no una intervención posible ni un efecto causal**.

# 4. Discusión

El estudio permitió comparar algoritmos de clasificación de emergencias naturales según la presencia de personas damnificadas y explorar su comportamiento en años posteriores a los utilizados para el entrenamiento. En la comparación de la Unidad II, LightGBM obtuvo el mayor AUC de prueba (0,719), seguido de Random Forest (0,713) y XGBoost (0,712). Aunque las diferencias fueron pequeñas, no se realizó una prueba formal de contraste entre los AUC, por lo que no se estableció superioridad estadística. La interpretación de la Unidad III se efectuó sobre otro Random Forest, con 40 árboles y sin optimización de grilla, que alcanzó AUC de 0,673. Es esencial conservar la distinción entre experimentos para evitar comparaciones engañosas.

El nuevo análisis por años mostró heterogeneidad temporal: el AUC de 2023 fue 0,672, aumentó a 0,692 en 2024 y descendió a 0,660 en 2025. Estas diferencias describen variación temporal, pero no revelan qué cambió. Podrían relacionarse con la distribución de peligros, la cobertura regional, modificaciones de registro o factores no observados. La incertidumbre bootstrap se calculó suponiendo independencia entre filas del año correspondiente, supuesto que puede no cumplirse si varios registros pertenecen a una misma emergencia. Por tanto, una futura evaluación agrupada por identificador y una revisión de la estabilidad de prevalencias y predictores serán necesarias para fortalecer la conclusión.

El intercambio entre sensibilidad y falsas alarmas también mostró una limitación importante. Con el umbral de 0,06 elegido en validación, el Random Forest reconoció el 88,2 % de los registros positivos, pero clasificó incorrectamente como positivos a 16 180 registros negativos; su especificidad fue 32,4 %. Con un umbral convencional de 0,50, la sensibilidad descendió a 31,4 %. En términos prácticos, optimizar una métrica que da mayor peso a la detección no elimina los costos de la clasificación errónea. Será necesario estudiar la calibración de las probabilidades, los costos relativos de falsos negativos y falsos positivos y la capacidad real de verificar alertas.

Hu et al. (2022) propusieron separar la clasificación de consecuencias humanas de su cuantificación; Kumar et al. (2023) aplicaron ensambles a la susceptibilidad de deslizamientos en el sur del Perú; y Quiliche et al. (2025) estudiaron vulnerabilidad de hogares ante inundaciones y deslizamientos. Son antecedentes pertinentes, pero sus desenlaces y unidades de análisis difieren de los registros SINPAD; por ello, sus métricas no validan directamente los AUC obtenidos.

La interpretación mediante SHAP aproximado señaló al año, lluvia intensa y bajas temperaturas como variables de mayor magnitud media en 25 registros de prueba. La dirección de sus contribuciones fue heterogénea y no debe confundirse con causalidad. El año, en especial, puede recoger modificaciones de las prácticas administrativas o diferencias entre periodos, en vez de describir una característica física del peligro. La cascada de un caso mostró contribuciones opuestas que desembocaron en una probabilidad inferior al umbral, lo que ayuda a comprender un error individual. En cambio, todavía no se verificó un resultado LIME comparable, de modo que sería incorrecto afirmar que dos métodos coincidieron.

El análisis regional complementó el componente de generalización. La selva alta mostró menor AUC (0,575) que la costa y la sierra (ambas 0,681), mientras que la selva baja exhibió una especificidad de solo 12,5 %. Las diferencias son descriptivas y no implican automáticamente sesgo discriminatorio; pueden reflejar perfiles distintos de peligros, prevalencias y prácticas de registro. Se requieren comparaciones ajustadas o estandarizadas, auditoría de la calidad de cada categoría y evaluación agrupada por emergencia para establecer conclusiones más sólidas.

Entre las limitaciones se encuentran los posibles subregistros, el significado administrativo del cero de damnificados, la dependencia entre filas y el uso de pocos predictores disponibles antes del desenlace. El siguiente paso será verificar la trazabilidad de los registros, ampliar SHAP, completar LIME, estudiar errores por grupo geográfico con mejor control de composición y contrastar estos resultados en una evaluación externa o prospectiva pertinente. Los hallazgos solo describen capacidad de clasificación retrospectiva y no justifican un sistema automático de alerta ni la asignación de recursos sin supervisión humana.

# 5. Conclusiones

Se identificó una capacidad discriminativa moderada de los algoritmos evaluados. En la Unidad II, LightGBM logró AUC de 0,719 en la prueba final. En la comprobación didáctica de la Unidad III, el Random Forest de 40 árboles obtuvo AUC de 0,673 y mostró variación entre los años 2023, 2024 y 2025. Aumentar la sensibilidad con un umbral bajo implicó un número elevado de falsas alarmas. SHAP aproximado permitió describir contribuciones globales y un caso mal clasificado, y se documentó heterogeneidad regional exploratoria, aunque aún no se completó la corroboración del caso con LIME. Estos resultados constituyen un avance exploratorio del proyecto, no evidencia de aplicabilidad operativa.

## Mensaje para lectores no especialistas

Se investigó si algunas características básicas de los registros de emergencias permiten distinguir los casos que reportan personas damnificadas. En la evaluación didáctica, al bajar el umbral, el modelo identificó aproximadamente **88 de cada 100 registros con damnificados**, pero señaló incorrectamente cerca de **68 de cada 100 registros sin damnificados**. El año y algunas clases de peligro influyeron en las predicciones, aunque no se sabe que sean causas de los daños. La información todavía no es suficientemente confiable para utilizarse como sistema de alertas.

# 6. Anexo de interpretabilidad y ficha del modelo

## 6.1 Estado de la interpretación

| Elemento solicitado | Evidencia disponible | Estado |
|:---|:---|:---|
| SHAP global | Figura 2 y tabla de valores medios (n = 25) | Realizado, aproximado |
| SHAP local | Figura 3 de un falso negativo | Realizado, aproximado |
| LIME del mismo caso | Script reproducible adicional `scripts/S07S08_LIME_mismo_caso.py` | Pendiente de ejecutar/verificar |
| Escenario hipotético | Salida P8: 0,0599 y 0,4023 al cambiar mes | Disponible; no causal |
| Variación de AUC por año | Tabla 3 y figura 1 | Exploratorio, calculado |
| Diferencias por región y departamento | Predicciones alineadas por fila y etiqueta; tabla 4, figura 5 y CSV de departamentos | Completado como exploración |

## 6.2 Ficha del modelo (model card)

| Campo | Información |
|:---|:---|
| Modelo | Random Forest didáctico de 40 árboles, semilla 2026 |
| Uso previsto | Investigación retrospectiva de clasificación de registros, no toma de decisiones automática |
| Cobertura | Emergencias naturales INDECI/SINPAD 2003–2025; prueba 2023–2025 |
| Predictoras | Peligro, departamento, región natural, mes y año |
| Rendimiento | AUC prueba 0,673; PR-AUC 0,457; sensibilidad 88,2 % y especificidad 32,4 % con umbral 0,06 |
| Interpretación | SHAP aproximado global (n = 25), explicación local y escenario artificial; LIME pendiente |
| Generalización temporal | AUC por año 2023: 0,672; 2024: 0,692; 2025: 0,660 |
| Equidad | Desempeño regional exploratorio cuantificado; no se efectuó auditoría formal de equidad o discriminación |
| Limitaciones | Registros secundarios, posibles filas relacionadas, errores por cambios de registro y falsas alarmas |
| Uso no autorizado | Pronósticos de ocurrencia de desastres, causalidad o asignación automática de recursos |

# 7. Disponibilidad de datos, código y declaración de IA

La fuente primaria se encuentra en el [portal público de INDECI](https://www.datosabiertos.gob.pe/dataset/emergencias-y-da%C3%B1os-nivel-nacional-por-departamento). Los scripts de Python, cuadernos, tablas, gráficas y documentos Quarto se conservan en el proyecto local. **Repositorio público de GitHub: pendiente de verificar. DOI de Zenodo: pendiente. Tablero Streamlit: aplicación local preparada, publicación pendiente.** No se declara que estas publicaciones existan antes de su creación y comprobación.

Se utilizó ChatGPT como apoyo para estructurar el documento, explicar código y revisar redacción. Los resultados numéricos de las sesiones previas fueron extraídos de sus salidas almacenadas; el desglose por año fue calculado a partir de probabilidades y respuestas observadas guardadas. Los resultados deben ser verificados por los responsables del artículo antes de su publicación; la asistencia de IA no sustituye el análisis ni la responsabilidad académica.

# Referencias

Hu, X., Hu, J., & Hou, M. (2022). A two-step machine learning method for casualty prediction under emergencies. *Journal of Safety Science and Resilience, 3*(3), 243–251. https://doi.org/10.1016/j.jnlssr.2022.03.001

Kumar, C., Walton, G., Santi, P., & Luza, C. (2023). An ensemble approach of feature selection and machine learning models for regional landslide susceptibility mapping in the arid mountainous terrain of Southern Peru. *Remote Sensing, 15*(5), 1376. https://doi.org/10.3390/rs15051376

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems, 30*. https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html

Quiliche, R., Maçaira, P., Baião, F. A., & Leiras, A. (2025). Identifying final demand points for aid in the aftermath of sudden-onset climate-related disasters in Peru: A supervised learning approach. *International Journal of Disaster Risk Reduction, 127*, 105593. https://doi.org/10.1016/j.ijdrr.2025.105593

Ribeiro, M. T., Singh, S., & Guestrin, C. (2016). “Why should I trust you?”: Explaining the predictions of any classifier. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 1135–1144. https://doi.org/10.1145/2939672.2939778
