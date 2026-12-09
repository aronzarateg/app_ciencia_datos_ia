# Proyecto INDECI | Ciencia de Datos e IA Aplicada (2003–2025)

Investigación: **Desempeño predictivo, generalización temporal e interpretabilidad de modelos de aprendizaje automático para clasificar emergencias de origen natural con y sin personas damnificadas en el Perú, 2003–2025**.

Autores: Ruth Maritza Quispe Pampa; Aron Zarate Gonzales; Alcides Flores Paredes; Guido Nicomedes Mamani Zapana; Alfredo Pezo Ríos.

## Artículo

- Manuscrito Quarto: [`articulo/index.qmd`](articulo/index.qmd).
- Referencias: [`articulo/referencias.bib`](articulo/referencias.bib).
- Instrucciones de compilación: [`articulo/README.md`](articulo/README.md).

## Estructura del repositorio

- `articulo/`: artículo IMRyD, bibliografía, estilo APA.
- `sesiones/`: sesiones del taller (se conservan del repositorio original).
- `scripts/`, `notebooks/`: procedimientos reproducibles (se conservan del repositorio original).
- `resultados/`: tablas CSV y figuras de los modelos.
- `documentacion/`: decisiones metodológicas y control de entrega.
- `datos/`: bases originales y procesadas **locales**, sujetas a exclusión de Git según tamaño y políticas de datos.

## Fuente de datos

INDECI/SINPAD, *Emergencias y daños a nivel nacional por departamento*, recurso histórico 2003–2025:
https://www.datosabiertos.gob.pe/dataset/emergencias-y-da%C3%B1os-nivel-nacional-por-departamento

La plataforma proporciona el diccionario y las fichas de metadatos. Licencia del **conjunto de datos**: Open Data Commons Attribution; no implica licencia automática para el código generado por los autores.

## Código, DOI y aplicación

Repositorio: https://github.com/aronzarateg/app_ciencia_datos_ia
DOI previo registrado: https://doi.org/10.5281/zenodo.24659089 (**se debe comprobar y enlazar la release final correspondiente al artículo**).
Tablero exploratorio: https://indeci-random-forest-peru.streamlit.app/

## Reproducción

El artículo contiene resultados **documentados**, no recalculados al renderizar. Los scripts y datos del proyecto original son necesarios para volver a entrenar los modelos. Se incluye un `requirements.txt` de dependencias generales, pero las versiones exactas deben capturarse del entorno original para garantizar reproducción computacional estricta.

## Restricciones del modelo

Estudio retrospectivo de clasificación administrativa; no pronostica la ocurrencia de desastres ni acredita utilidad como sistema de alertas. La evaluación de equidad y SHAP es exploratoria.
