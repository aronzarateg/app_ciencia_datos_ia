# -*- coding: utf-8 -*-
"""Desempeno por anio de la prueba temporal del Random Forest didactico INDECI.
Se limita a reevaluar predicciones previamente almacenadas: no reentrena y no
selecciona umbrales utilizando la prueba. Ejecutar desde la raiz del proyecto:
    python scripts/analisis_temporal_RFU3.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import roc_auc_score, average_precision_score, confusion_matrix

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / 'resultados' / 'S07S08_RF' / 'P5_predicciones_prueba.csv'
SALIDA_TABLAS = RAIZ / 'resultados' / 'tablas'
SALIDA_FIGURAS = RAIZ / 'resultados' / 'figuras'
SALIDA_TABLAS.mkdir(parents=True, exist_ok=True)
SALIDA_FIGURAS.mkdir(parents=True, exist_ok=True)
UMBRAL_VALIDACION = 0.06  # ya seleccionado en validacion F2, no alterarlo con la prueba
if not ENTRADA.exists():
    raise FileNotFoundError(f'Falta: {ENTRADA}. Copia las salidas P5 de sesiones 7-8.')
df = pd.read_csv(ENTRADA)
resultados = []
for anio, grupo in df.groupby('anio', sort=True):
    y = grupo['real'].astype(int).to_numpy()
    p = grupo['probabilidad'].astype(float).to_numpy()
    pred = (p >= UMBRAL_VALIDACION).astype(int)
    vn, fp, fn, vp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    rng = np.random.default_rng(2026 + int(anio))
    pos = np.where(y == 1)[0]
    neg = np.where(y == 0)[0]
    muestras_auc = []
    # Bootstrap estratificado por resultado: independencia de filas es una limitacion.
    for _ in range(450):
        seleccion = np.r_[rng.choice(pos, len(pos), replace=True),
                         rng.choice(neg, len(neg), replace=True)]
        muestras_auc.append(roc_auc_score(y[seleccion], p[seleccion]))
    inf, sup = np.percentile(muestras_auc, [2.5, 97.5])
    resultados.append({
        'anio': int(anio), 'registros': int(len(grupo)), 'positivos': int(y.sum()),
        'prevalencia': float(y.mean()), 'auc': float(roc_auc_score(y,p)),
        'auc_ic95_inf': float(inf), 'auc_ic95_sup': float(sup),
        'pr_auc': float(average_precision_score(y,p)),
        'vp': int(vp), 'fn': int(fn), 'fp': int(fp), 'vn': int(vn),
        'sensibilidad': float(vp/(vp+fn)),
        'especificidad': float(vn/(vn+fp))})
tabla = pd.DataFrame(resultados)
tabla.to_csv(SALIDA_TABLAS/'tabla_temporal_RF_2023_2025.csv', index=False,
             encoding='utf-8-sig')
fig, ax = plt.subplots(figsize=(8.7, 4.7))
ax.errorbar(tabla.anio, tabla.auc,
            yerr=[tabla.auc - tabla.auc_ic95_inf, tabla.auc_ic95_sup - tabla.auc],
            fmt='o-', markersize=7, capsize=5, lw=1.8)
ax.set(ylim=(.59, .76), xticks=tabla.anio, xlabel='Anio de prueba independiente',
       ylabel='AUC-ROC', title='AUC del Random Forest en prueba (2023-2025)')
for _, fila in tabla.iterrows():
    ax.annotate(f'{fila.auc:.3f}', (fila.anio, fila.auc), xytext=(0, 13),
                textcoords='offset points', ha='center', fontsize=10)
ax.grid(True, axis='y', alpha=.2)
fig.tight_layout()
fig.savefig(SALIDA_FIGURAS/'figura_1_AUC_anual_RF.png', dpi=185)
plt.close(fig)
print(tabla.to_string(index=False, float_format=lambda x: f'{x:.4f}'))
print('Los intervalos bootstrap no corrigen la dependencia entre registros vinculados.')
