# Publicación de reproducibilidad y tablero (pasos 6 y 7 de la guía)

## Paso 6: GitHub y Zenodo

1. Revisa los archivos con tu equipo. En GitHub publica el código, Quarto, `requirements.txt`, `README` y los archivos que puedan compartirse según las condiciones de la fuente. La base original permanece en `datos/00_original/` sin alteraciones; no hay que duplicarla públicamente si está enlazada a la fuente oficial.
2. Crea un repositorio público de GitHub para el proyecto científico. Añade un `README.md` con fuente oficial INDECI, método de reproducción, semilla 2026, versión Python y bibliotecas, ruta de datos y declaración de limitaciones.
3. Vincula tu cuenta de GitHub a Zenodo y en Zenodo **habilita/sincroniza el repositorio antes de hacer el primer release**. Guía oficial: https://help.zenodo.org/docs/github/enable-repository/
4. En GitHub crea una versión `v1.0.0` mediante Releases; verifica que Zenodo archive el release y otorgue un DOI. Copia ese DOI real al README y al artículo. No inventes ni utilices un DOI de ejemplo como definitivo.
5. Documenta el enlace público definitivo en el apartado **Disponibilidad de datos y código**.

## Paso 7: tablero Streamlit

1. Revisa `tablero/app.py`, `tablero/requirements.txt` y los archivos `modelo_RF40_INDECI.joblib`, JSON y CSV. El conjunto de probabilidades no contiene nombres ni ubicación individual, pero **debe revisarse su redistribución antes de publicar**.
2. Prueba localmente: `python -m pip install -r tablero/requirements.txt` y `python -m streamlit run tablero/app.py`.
3. Crea otro repositorio público, por ejemplo `indeci-tablero`, y coloca **el contenido** de la carpeta `tablero/` en la raíz de ese repositorio (de forma que `app.py` sea visible en la raíz).
4. En https://share.streamlit.io/ crea una app vinculada a ese repositorio, rama y archivo `app.py`. En configuración avanzada elige una versión de Python compatible con scikit-learn 1.8.0, preferentemente 3.12. Consulta: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
5. Tras publicarlo, comprueba el enlace y los controles. Solo entonces agrégalo al README y al artículo. La interfaz no debe presentarse como herramienta operativa de gestión del riesgo.

## Precauciones

- El Random Forest del tablero es de 40 árboles, didáctico, **no** el LightGBM con AUC 0,719 de la Unidad II.
- Los valores predichos de un registro hipotético no equivalen a un riesgo causal ni a una predicción prospectiva validada.
- No publicar tokens, credenciales, archivos sensibles ni datos individuales no autorizados.
- El archivo `joblib` solo debe cargarse desde el paquete original de confianza; nunca desde archivos ajenos.
