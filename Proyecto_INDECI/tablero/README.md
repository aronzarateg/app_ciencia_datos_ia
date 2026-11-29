# Tablero INDECI · Random Forest didáctico

Este tablero de Streamlit usa un modelo de 40 árboles reproducido con el mismo conjunto de desarrollo 2003–2022. Sus probabilidades coincidieron numéricamente con el experimento del laboratorio. La prueba final corresponde a 2023–2025.

La interfaz permite explorar el umbral, matriz de confusión, AUC por región, importancia SHAP aproximada y caso hipotético. No es un sistema de alertas de emergencias ni permite tomar decisiones operativas.

## Ejecución

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Para publicar: revise permiso de redistribución del modelo y las probabilidades; suba el contenido de esta carpeta a un repositorio nuevo y use Streamlit Community Cloud (archivo `app.py`). El despliegue público no se ha realizado.
