# Avance INDECI, Unidad III (29/11/2026)

**Integración:** descomprimir el ZIP en la carpeta raíz de `Proyecto_INDECI/`, combinando carpetas y conservando el proyecto original.

Archivos nuevos: `articulo/avance_unidad_III_INDECI_actualizado.qmd`, `.docx` en `articulo/`, figuras en `resultados/figuras/`, tablas CSV en `resultados/tablas/` y este documento en `documentacion/`.

Para renderizar desde la raíz, ejecutar `quarto render articulo/avance_unidad_III_INDECI_actualizado.qmd --to html`.

Para incluirlo en el menú del sitio, añadir a `_quarto.yml` bajo `website.navbar.left` o en el menú que corresponda:

```yaml
- text: "Unidad III - Avance del artículo"
  href: articulo/avance_unidad_III_INDECI_actualizado.qmd
```

**No agregar enlaces `.md` al menú si Quarto los excluye del renderizado.**

## Estado real
- AUC y métricas Random Forest de 40 árboles: resultados del laboratorio P2–P5 previamente ejecutado.
- Tabla SHAP: valores exactos del archivo P6_SHAP_global.csv; método aproximado, n = 25.
- Caso local SHAP: figura P7_SHAP_caso.png disponible.
- Escenario hipotético: números P8 disponibles. No demuestra causalidad.
- Serie AUC 2023–2025: análisis derivado de P5_predicciones_prueba.csv, script reproducible `scripts/analisis_temporal_RFU3.py`.
- LIME: salida no comprobada, se mantiene como pendiente.
- DOI GitHub/Zenodo y tablero Streamlit: pendientes de publicación real.
- Comparación regional: pendiente, porque P5_predicciones_prueba.csv no incluye departamento ni región.

**No reemplazar la propuesta de investigación anterior**: esta es una actualización editorial y un avance del artículo posterior a los resultados exploratorios.
