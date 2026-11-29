# Adaptacion del Laboratorio de Random Forest (29 de noviembre)

Se utiliza el CSV `INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL.csv` (106 301 emergencias naturales) y el objetivo binario **DAMNIFICADOS > 0**.

## Archivos principales

- `scripts/S07S08_RF_INDECI.py`: codigo Python estandar y reproducible, dividido en P0-P8. No contiene `!pip`.
- `notebooks/S07S08_RF_INDECI_Colab.ipynb`: notebook autoconclusivo para Google Colab con las mismas etapas.
- `resultados/S07S08_RF/`: tablas CSV, graficos PNG y resumen de la primera ejecucion de comprobacion.
- `sesiones/S07S08_RF_INDECI.qmd`: pagina Quarto para tu sitio de investigacion.

## Usarlo en RStudio / Windows (terminal PowerShell)

1. Copiar `scripts/S07S08_RF_INDECI.py` en `Proyecto_INDECI/scripts/`.
2. Copiar el CSV a `Proyecto_INDECI/datos/01_procesados/` sin tocar la base original de `datos/00_original/`.
3. Ejecutar en **Terminal**, no en Consola R:

```powershell
python -m pip install pandas numpy matplotlib scikit-learn shap lime
$env:INDECI_RAPIDO="1"
$env:INDECI_GRID="0"
$env:INDECI_EXPLICAR="1"
python scripts/S07S08_RF_INDECI.py
```

Este modo de prueba usa 40 arboles y omite la busqueda exhaustiva de hiperparametros. Para ejecutar el experimento con 300 arboles y las seis combinaciones de P3:

```powershell
$env:INDECI_RAPIDO="0"
$env:INDECI_GRID="1"
$env:INDECI_EXPLICAR="1"
python scripts/S07S08_RF_INDECI.py
```

Esta segunda ejecucion es mucho mas costosa; la duracion depende del equipo. Si el CSV no esta en `datos/01_procesados`, establece su ruta exacta con `$env:INDECI_CSV="C:/carpeta/archivo.csv"`.

### Sobre `SyntaxError: !pip install`

El archivo `.py` original exportado de Colab incluye `!pip install`, que solo es valido dentro de celdas de notebook. En un `.py` normal debe instalarse desde la Terminal como se muestra arriba. La version adaptada no incluye esa sintaxis.

## Usarlo en Colab

1. Abrir `notebooks/S07S08_RF_INDECI_Colab.ipynb` en Google Colab.
2. Subir el CSV al panel **Archivos** de Colab. No es necesario convertirlo a Excel: es un CSV delimitado por `;`.
3. Ejecutar las celdas P0-P8 en orden. La instalacion `%pip` esta dentro del notebook, no del archivo `.py`.
4. P3 se puede desactivar temporalmente cambiando `INDECI_GRID` a 0 dentro de P0 si el equipo no tiene suficiente memoria o capacidad.
5. Los resultados se guardan en `resultados/S07S08_RF/` dentro del entorno de Colab. Descargarlos antes de que termine la sesion.

## Correspondencia con el laboratorio original

| Etapa | Adaptacion a INDECI |
|---|---|
| P1 | Lectura de CSV con `sep=';'`, variable `DAMNIFICADOS > 0`, particion temporal. |
| P2 | Cinco validaciones por ano (2018-2022), no pliegues aleatorios. |
| P3 | Seis combinaciones de hiperparametros, solo con datos de desarrollo (opcional en modo de prueba). |
| P4 | Curva ROC y exploracion de umbrales. |
| P5 | Examen final con 2023-2025. Se elige umbral antes, priorizando F2 en validacion. |
| P6 | SHAP sobre una muestra de prueba y atributos codificados. |
| P7 | Explicacion local con SHAP y LIME (cuando este instalado). |
| P8 | Escenarios what-if exploratorios y conclusion automatica con los numeros del modelo. |

## Reglas metodologicas

- No se usan como predictores los conteos de damnificados, afectados, fallecidos, viviendas destruidas ni ayudas entregadas, pues serian consecuencias del evento y provocarian fuga de informacion.
- Las categorias se codifican con one-hot y los valores faltantes se tratan dentro del pipeline entrenado en datos pasados.
- **40 arboles, grilla desactivada:** modo de comprobacion, no es el modelo optimizado del curso. Los resultados difieren por diseno de los de las sesiones anteriores.
- Un AUC no equivale a accuracy. El umbral elegido por F2 es solo metodologico y debe evaluarse frente a costos reales, sensibilidad y especificidad antes de cualquier uso practico.
- SHAP y LIME describen razones del modelo; no deben interpretarse como inferencia causal.
- Los cambios hipoteticos P8 pueden generar combinaciones geograficas/temporales irreales. No representan intervenciones posibles.

## Integracion con Quarto

Al terminar de copiar los archivos al proyecto, incluir en el menu de `_quarto.yml`:

```yaml
- text: "S07-S08 - Random Forest INDECI"
  href: sesiones/S07S08_RF_INDECI.qmd
```

Luego desde la raiz del proyecto, `quarto render`. Es conveniente excluir de GitHub las predicciones por registro si no son necesarias y publicar tablas agregadas y codigo reproducible.
