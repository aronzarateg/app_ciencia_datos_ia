# Propuesta de investigación actualizada · INDECI

**Autores:** Ruth Maritza Quispe Pampa; Aron Zarate Gonzales; Alcides Flores Paredes; Guido Nicomedes Mamani Zapana; Alfredo Pezo Ríos.

**Actualizada:** 29 de noviembre de 2026.

**Curso:** Análisis de Datos con Inteligencia Artificial Aplicada  
**Fuente de información:** Instituto Nacional de Defensa Civil (INDECI), SINPAD.  
**Versión:** 1.1, revisión del 29 de noviembre de 2026.  
**Documento de origen:** propuesta inicial de la sesión 01, fechada el 22 de noviembre de 2026.

> **Nota de transparencia metodológica.** Esta es una **actualización posterior a los primeros análisis del curso**, no una propuesta registrada antes de observar resultados. Se conserva el problema original (clasificar registros con y sin damnificados) y se explicita el estudio de generalización temporal y de variaciones de desempeño por ámbito geográfico. Las ampliaciones se reportarán como análisis de desarrollo y exploratorios, sin presentarlas como hipótesis confirmatorias preespecificadas.

# 1. Título provisional y contexto

**Título provisional actualizado:** *Desempeño predictivo, generalización temporal e interpretabilidad de modelos de aprendizaje automático para clasificar emergencias de origen natural con y sin personas damnificadas en el Perú, 2003–2025*.

El Perú presenta exposición a lluvias intensas, inundaciones, deslizamientos, huaicos, sismos, bajas temperaturas y otros fenómenos de origen natural. Estos eventos pueden afectar viviendas, infraestructura y condiciones de vida. Los registros históricos permiten examinar cómo se distribuyen los daños reportados y estudiar si ciertas características de las emergencias aportan información útil para su clasificación.

El Instituto Nacional de Defensa Civil (INDECI), por medio del Sistema de Información Nacional para la Respuesta y Rehabilitación (SINPAD), reúne información sobre emergencias y daños en el territorio peruano. La disponibilidad de registros de diversos años y departamentos ofrece la oportunidad de comparar algoritmos y, además, evaluar si el desempeño observado en periodos anteriores se mantiene en años posteriores.

La investigación busca comparar modelos supervisados para discriminar entre **registros que reportan al menos una persona damnificada y registros con valor cero**, examinar qué variables contribuyen a las predicciones y analizar la variación del rendimiento entre periodos y ámbitos geográficos. No se propone predecir la ocurrencia de un desastre ni demostrar efectos causales. La utilidad potencial del análisis debe juzgarse considerando la oportunidad real de los predictores, la calidad de los registros y los errores de clasificación.

# 2. Dataset propuesto

**Nombre:** *Emergencias y daños a nivel nacional por departamento – SINPAD (2003–2025)*.

**Fuente:** Instituto Nacional de Defensa Civil (INDECI), Plataforma Nacional de Datos Abiertos del Estado Peruano.

**Enlace de acceso:** <https://www.datosabiertos.gob.pe/dataset/emergencias-y-da%C3%B1os-nivel-nacional-por-departamento>

La revisión de la base utilizada en el proyecto identifica **142 139 registros y 49 variables en el archivo original** y **106 301 registros clasificados como de origen natural** en la versión filtrada. Estos conteos corresponden a la versión de trabajo revisada; se conservarán la fecha de descarga, los archivos y el procedimiento de filtrado para que sean reproducibles.

**Unidad de análisis:** registro distrital de emergencia. Un registro no equivale a una persona, y varios registros pueden corresponder a una misma emergencia. La posible dependencia entre registros relacionados debe evaluarse para evitar una validación demasiado optimista.

## Variables previstas

| Función | Variables | Uso y precaución |
|---|---|---|
| Resultado | `DAMNIFICADOS` | Derivar una clasificación binaria según el valor registrado, después de validar qué representa el cero. |
| Predictora | Tipo de peligro | Clasificar el fenómeno registrado. |
| Predictoras geográficas | Departamento y región natural | Caracterizar la ubicación; provincia y distrito se reservan para exploración o extensiones justificadas. |
| Predictoras temporales | Año y mes de emergencia | Representar la temporalidad sin utilizar información futura para entrenar. |
| Variables descriptivas | Afectados, fallecidos, viviendas dañadas y otros daños | Caracterizar impactos; se excluirán del conjunto predictor inicial por ser resultados contemporáneos o posteriores. |

Si la documentación del dato confirma que el valor cero significa ausencia reportada de damnificados, la respuesta binaria se definirá así:

$$
Y = \begin{cases}
1, & \text{si el registro reporta una o más personas damnificadas}; \\
0, & \text{si el registro reporta cero personas damnificadas}.
\end{cases}
$$

No se asumirán automáticamente como equivalentes **cero**, **valor perdido** y **dato aún no registrado**. La revisión de estas categorías es necesaria porque un error en la definición de la respuesta afectaría la validez de los resultados de clasificación. En los análisis preliminares se han tratado como positivos los registros con al menos una persona damnificada, pero esa decisión requiere documentación explícita.

**Acceso y uso:** la información está publicada en el portal oficial de datos abiertos. Se mantendrá la atribución a INDECI y se revisarán las condiciones de licencia, privacidad y reutilización antes de redistribuir archivos derivados.

# 3. Pregunta de investigación y objetivos

## Pregunta principal actualizada

**¿Cuál es el desempeño predictivo y la capacidad de generalización temporal de los modelos de aprendizaje automático para clasificar registros de emergencias de origen natural con y sin personas damnificadas en el Perú durante 2003–2025, y qué características contribuyen a sus predicciones?**

Como análisis complementario se examinará **si la sensibilidad, la especificidad y otros indicadores cambian entre regiones naturales y departamentos** con suficientes observaciones. Estas comparaciones se interpretarán con cautela por la posible heterogeneidad de tipos de peligro, periodos y prácticas de registro.

## Objetivo general

**Evaluar y comparar el desempeño predictivo, la generalización temporal y la interpretabilidad de modelos de aprendizaje automático para clasificar los registros de emergencias de origen natural del Perú, 2003–2025, según la presencia o ausencia reportada de personas damnificadas.**

## Objetivos específicos

1. **Caracterizar y auditar** los registros de emergencias de origen natural y verificar la definición del resultado, la calidad de las variables, las fechas, los datos faltantes y los posibles registros relacionados.
2. **Entrenar y comparar** modelos supervisados de clasificación utilizando validaciones temporales y métricas como AUC-ROC, sensibilidad, especificidad, precisión, F1 y matrices de confusión.
3. **Examinar la generalización temporal** de los modelos en un periodo posterior reservado para prueba, distinguiendo los resultados de validación y evaluación final.
4. **Identificar e interpretar** las variables que contribuyen a las predicciones de los modelos seleccionados, mediante importancia de variables, SHAP y, cuando corresponda, LIME y explicaciones locales.
5. **Explorar diferencias de desempeño** entre regiones naturales y departamentos con suficiente representación; documentar decisiones, limitaciones y código para favorecer la reproducibilidad.

El propósito del análisis regional será **examinar heterogeneidad del error**, no atribuir automáticamente discriminación algorítmica a cualquier diferencia observada.

# 4. Alcance inicial actualizado

**Enfoque:** cuantitativo.  
**Propósito:** predictivo, comparativo, interpretativo y de evaluación de generalización.  
**Diseño:** no experimental, retrospectivo, basado en datos secundarios.  
**Ámbito:** Perú, con exploración por regiones naturales y departamentos.  
**Periodo de observación:** 2003–2025.  
**Unidad de análisis:** registro distrital de emergencia de origen natural.

Se utilizará como marco de desarrollo el periodo **2003–2022**, y como evaluación temporal posterior el periodo **2023–2025**, de acuerdo con el flujo analítico ya iniciado en el curso. Dentro del desarrollo se emplearán validaciones cronológicas, con años de validación posteriores a los de entrenamiento. Este esquema deberá documentarse junto con cualquier ajuste posterior y no confundirse con una validación prospectiva de un sistema operativo.

Las métricas de clasificación se calcularán con probabilidades y con umbrales definidos a partir de información de desarrollo, **nunca seleccionados por el desempeño del conjunto de prueba**. Se examinarán los falsos negativos, puesto que un modelo que omite registros con damnificados puede tener escasa utilidad práctica aun con un AUC relativamente favorable. Las tasas por región se acompañarán de denominadores y de advertencias sobre tamaños pequeños.

**Principales limitaciones:** cambios históricos en el registro, diferencias geográficas de cobertura, ausencia de variables sobre exposición y vulnerabilidad, posible dependencia entre registros de una misma emergencia, heterogeneidad temporal y dudas potenciales sobre el significado de ceros. La amplitud muestral no elimina estos problemas. Los resultados se limitarán a las emergencias notificadas por el sistema, sin inferir que todas las emergencias del país estén incluidas.

# 5. Etapa de aplicación de inteligencia artificial

La IA se aplicará principalmente en el **modelado supervisado** y en la **interpretabilidad**, integrada en un proceso reproducible de ciencia de datos:

1. **Comprensión y documentación:** inspeccionar estructura, diccionario, cobertura temporal y geográfica; conservar una copia intacta del archivo original.
2. **Auditoría de calidad:** revisar fechas, duplicados, registros vinculados, datos ausentes, categorías y la semántica de `DAMNIFICADOS`.
3. **Definición del escenario predictivo:** identificar qué variables están disponibles antes de conocerse el resultado y excluir consecuencias del evento que constituyan fuga de información.
4. **Separación temporal:** desarrollar con 2003–2022 y reservar 2023–2025 para una evaluación histórica fuera de periodo; prevenir que registros vinculados queden indebidamente separados.
5. **Preprocesamiento:** ajustar imputación, codificación y escalamiento únicamente dentro del conjunto de entrenamiento de cada partición.
6. **Comparación de modelos:** evaluar árbol de decisión, regresión logística penalizada con Elastic Net, Random Forest, XGBoost, LightGBM, Stacking y redes neuronales, según disponibilidad de herramientas y consistencia del protocolo.
7. **Validación y errores:** informar AUC-ROC y métricas dependientes del umbral; seleccionar umbrales con validación y estudiar sensibilidad, especificidad, falsos negativos, falsos positivos y, cuando sea pertinente, calibración.
8. **Interpretabilidad y análisis por grupos:** obtener explicaciones globales y locales del modelo seleccionado, distinguir asociación de causalidad y comparar indicadores por región y departamento con denominadores adecuados.
9. **Comunicación y reproducibilidad:** conservar scripts, semillas, versiones de bibliotecas, tablas y figuras; preparar el artículo científico con estructura IMRyD y publicar la documentación permitida.

**Estado de avance al actualizar esta propuesta:** en las sesiones del curso ya se realizaron ejercicios de limpieza, análisis exploratorio, comparación de algoritmos y una práctica posterior de Random Forest con SHAP. Los resultados pertenecen a los archivos de esas sesiones y no se presentan aquí como pruebas confirmatorias de esta revisión. La importancia regional y la estabilidad temporal se mantienen como preguntas que requieren análisis específico y documentación.

# 6. Consideraciones iniciales sobre los datos

El proyecto continuará siguiendo los principios **FAIR**: encontrables (*Findable*), accesibles (*Accessible*), interoperables (*Interoperable*) y reutilizables (*Reusable*).

Se adoptarán las siguientes medidas:

- Conservar la base original sin alterar y registrar la fuente, la descarga, la versión y el procedimiento de filtrado.
- Documentar en scripts las transformaciones, variables derivadas y exclusiones, sin imputaciones o correcciones arbitrarias.
- Mantener separados datos originales, datos procesados, sesiones, resultados y manuscrito.
- Registrar divisiones temporales, semillas, paquetes, versiones, configuraciones y decisiones de selección de modelos.
- Evitar incluir en GitHub archivos sensibles, credenciales o redistribuciones no autorizadas; enlazar el repositorio de datos oficial.
- Informar diferencias por grupos sin atribuir causalidad, negligencia institucional o sesgo discriminatorio sin un análisis apropiado.
- Registrar de manera transparente el uso de herramientas de IA y verificar salidas, citas y fuentes.

Los registros son secundarios y provienen de una fuente pública; esto no sustituye revisar la licencia, el contenido de las columnas y las disposiciones institucionales de ética o privacidad. Se documentará expresamente si el modelo puede utilizarse solo como investigación retrospectiva y cuáles serían los requisitos adicionales antes de cualquier uso operativo.

# Organización del proyecto en RStudio, Quarto y GitHub

La propuesta actualizada se incorpora como **archivo nuevo** en `sesiones/`, preservando el documento original de la sesión 01. Los resultados de las sesiones y el avance del artículo se mantienen separados:

```text
Proyecto_INDECI/
├── Proyecto_INDECI.Rproj
├── _quarto.yml
├── index.qmd
├── README.md
├── datos/
│   ├── 00_original/
│   │   └── BD_2003-2025_EMERGENCIAS.csv
│   └── 01_procesados/
├── sesiones/
│   ├── S01_propuesta_inicial.qmd
│   ├── S01_propuesta_actualizada_INDECI.qmd
│   └── S01_propuesta_actualizada_INDECI.md
├── scripts/
├── notebooks/
├── resultados/
├── articulo/
└── documentacion/
```

El archivo `README.md` describe las convenciones generales. En `sesiones/` se conservarán los ejercicios del curso; en `scripts/` y `notebooks/` estará el código, en `resultados/` las tablas y figuras y en `articulo/` el manuscrito. El archivo original no debe sobrescribirse.

# Registro de cambios de la propuesta

| Aspecto | Propuesta original (22/11/2026) | Actualización (29/11/2026) |
|---|---|---|
| Variable respuesta | Presencia/ausencia de damnificados | Sin cambios |
| Fuente y periodo | INDECI, 2003–2025 | Sin cambios |
| Comparación de modelos | Desempeño e interpretabilidad | Se explicita generalización temporal |
| Ámbito geográfico | Exploración preliminar por grupos | Se formaliza un objetivo exploratorio de evaluación por regiones y departamentos |
| Diseño de validación | Temporal o agrupado cuando corresponda | Se documenta el esquema de desarrollo 2003–2022 y prueba 2023–2025 ya utilizado |
| Interpretación | SHAP y LIME previstos | Se enfatiza que las explicaciones describen el modelo, no relaciones causales |

*Nota:* Esta revisión es una **ampliación metodológica posterior a resultados iniciales**. En el manuscrito deberá identificarse su carácter exploratorio y no presentarse como si hubiera sido fijada antes de analizar los datos.

# Fuente de los datos

Instituto Nacional de Defensa Civil (INDECI). (s. f.). *Emergencias y daños a nivel nacional por departamento* [Conjunto de datos]. Plataforma Nacional de Datos Abiertos del Estado Peruano. <https://www.datosabiertos.gob.pe/dataset/emergencias-y-da%C3%B1os-nivel-nacional-por-departamento>
