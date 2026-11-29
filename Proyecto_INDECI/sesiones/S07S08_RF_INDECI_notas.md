# Sesiones 7 y 8 - Random Forest aplicado a INDECI

Se adapto el laboratorio docente de P1 a P8 para el conjunto de datos de emergencias naturales de INDECI 2003-2025.

Para ver la pagina navegable del proyecto, abre `S07S08_RF_INDECI.qmd`. Para ejecutar el modelo, abre `S07S08_RF_INDECI.py` (RStudio Terminal) o `S07S08_RF_INDECI_Colab.ipynb` (Google Colab).

# Random Forest aplicado a INDECI - Sesiones 7 y 8

## Procedimiento
- Archivo: `INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL(1).csv`; 106,301 emergencias naturales.
- Resultado: DAMNIFICADOS > 0; 29,653 positivos (27.9%).
- Predictores previos/administrativos: PELIGRO, DPTO., REGIÓN NATURAL, MES, AÑO.
- Desarrollo: 2003-2022 (72,300); prueba temporal: 2023-2025 (34,001).
- 5 validaciones por anio: 2018-2022; nunca se entreno con anios posteriores al de validacion.
- Bosque: 40 arboles; parametros seleccionados: {'max_features': 'sqrt', 'min_samples_leaf': 1}.
- Ajuste con grilla: no.

## Hallazgos del experimento
- AUC medio por pliegue del bosque base: 0.7081 +/- 0.0317.
- AUC medio por pliegue de la configuracion elegida: 0.7081 +/- 0.0317.
- Umbral seleccionado en validacion (F2): 0.06. Este umbral no es un umbral de uso operativo.
- AUC en prueba 2023-2025: 0.6730; PR-AUC: 0.4568.
- Con umbral 0.06: VP=8,896; FN=1,186; FP=16,180; VN=7,739; sensibilidad=88.2%; especificidad=32.4%.
- Con umbral 0.50: VP=3,161; FN=6,921; FP=3,277; VN=20,642; sensibilidad=31.4%.

## Precauciones
- Se utiliza un registro distrital de emergencia, no una persona, como unidad de analisis.
- La presencia de damnificados se determina a partir del registro administrativo; no prueba causalidad ni anticipa automaticamente el impacto real de una emergencia futura.
- No se usan fallecidos, afectados, viviendas danadas ni otras consecuencias como predictores; se evita fuga directa de informacion del desenlace.
- El umbral se selecciono con validaciones historicas, no con la prueba final; las clases pueden cambiar de prevalencia con los anios.
- SHAP y LIME describen al modelo, NO factores causales. El ejercicio what-if de P8 puede describir combinaciones no observables.
- Si se usa modo rapido (40 arboles), es una demostracion reproducible y NO equivale a la corrida completa con 300 arboles del docente.
