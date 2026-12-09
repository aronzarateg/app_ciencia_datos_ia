# Artículo INDECI · entrega final IMRyD

Este directorio contiene el manuscrito Quarto **`index.qmd`**, el archivo de referencias **`referencias.bib`** y el estilo de citas **`apa.csl`**. El artículo corresponde al estudio retrospectivo 2003–2025 y utiliza exclusivamente resultados previamente guardados en CSV; no se reentrenaron modelos para generar el texto.

## En RStudio / terminal

Desde `Proyecto_INDECI/`:

```bash
quarto render articulo/index.qmd --to html
quarto render articulo/index.qmd --to pdf
```

Las figuras usadas en el `.qmd` se encuentran en `../resultados/figuras/`, por lo que **debe mantenerse la estructura de carpetas**. En caso de que Quarto no detecte el motor PDF, instalar TinyTeX/LaTeX según la configuración de Quarto.

## Importante antes de publicar

- Revisar los números del resumen, tablas, figuras y CSV; el archivo original de datos no se modifica.
- El **DOI previo** `10.5281/zenodo.24659089` figura en los documentos del proyecto, pero debe comprobarse y sustituirse por el DOI de la **versión final de GitHub/Zenodo que corresponda exactamente a esta entrega**.
- Las cifras de los siete clasificadores y las del Random Forest de 40 árboles corresponden a **experimentos diferentes**.
- Actualizar un archivo de versiones exactas (`requirements-lock.txt`/`pip freeze`), cuando se compruebe el entorno de entrenamiento.
- Revisar aprobación o exención ética institucional según la política del curso o de la revista; el manuscrito **no inventa constancia**.
- Decidir y registrar licencia de **código**; la licencia de los datos públicos es distinta y corresponde al propietario de la fuente.
- Comprobar que el repositorio tenga diccionario o enlace a su recurso oficial, cuadernos, scripts, README y referencias reproducibles.
