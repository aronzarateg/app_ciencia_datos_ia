# LIME del mismo caso P7 · registro 20247

- Resultado administrativo: con damnificados (1).
- Probabilidad estimada RF: 0.059893. Umbral preseleccionado: 0.06.
- Interpretacion: las reglas positivas aumentan la prediccion local de LIME hacia clase 1, las negativas la reducen.
- ADVERTENCIA: LIME se ajusto sobre columnas one-hot; las perturbaciones pueden representar combinaciones imposibles. No es causal.
- Comparar cada regla con las contribuciones de la cascada SHAP, pero NO afirmar concordancia sin revisar ambos metodos.

## Reglas de LIME

- cat__PELIGRO_EROSION <= 0.00: -0.17452
- cat__DPTO._JUNIN <= 0.00: -0.14326
- cat__PELIGRO_SEQUIA <= 0.00: +0.13750
- cat__PELIGRO_BAJAS TEMPERATURAS <= 0.00: +0.13101
- cat__DPTO._AMAZONAS > 0.00: +0.12248
- cat__PELIGRO_PLAGAS <= 0.00: +0.09479
- cat__DPTO._LIMA METROPOLITANA <= 0.00: -0.08264
- cat__DPTO._LIMA PROVINCIAS <= 0.00: +0.08115
- 0.00 < cat__PELIGRO_LLUVIA INTENSA <= 1.00: +0.07555
- num__AÑO > 2019.00: -0.07451
- cat__DPTO._TACNA <= 0.00: +0.06931
- cat__DPTO._PIURA <= 0.00: -0.06482
