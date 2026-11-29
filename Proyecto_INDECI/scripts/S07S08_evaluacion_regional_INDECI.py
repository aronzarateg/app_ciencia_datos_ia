# -*- coding: utf-8 -*-
"""Analisis exploratorio regional sobre predicciones de prueba ya guardadas.
No reentrena ni selecciona umbrales. Debe usar el MISMO CSV de INDECI y
predicciones del experimento RF 40 arboles (SHA-256 incorporado).
Uso desde raiz del proyecto: python scripts/S07S08_evaluacion_regional_INDECI.py
"""
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BASE = Path(__file__).resolve().parents[1]
EXPECTED_SHA256 = '3ab0c0aa78bae9c45c2951b11d343b8f0b230e451b48f0e83f01cf1ebbe4ca21'
CSV_CANDIDATES = [BASE / 'datos/01_procesados/INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL.csv',
                  BASE / 'datos/01_intermedios/INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL.csv',
                  Path('/mnt/data/INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL.csv')]
PRED_CANDIDATES = [BASE / 'resultados/S07S08_RF/P5_predicciones_prueba.csv',
                   Path('/mnt/data/INDECI_U3_entregable_nuevo/trabajo/resultados/S07S08_RF/P5_predicciones_prueba.csv')]
SALIDA = BASE / 'resultados'
SALIDA.mkdir(exist_ok=True)
(SALIDA/'tablas').mkdir(parents=True,exist_ok=True)
(SALIDA/'figuras').mkdir(parents=True,exist_ok=True)

def localizar(items,override=None):
    if override:
        p=Path(override)
        if not p.exists(): raise FileNotFoundError(p)
        return p
    for x in items:
        if x.exists(): return x
    raise FileNotFoundError('No se encontro: '+', '.join(map(str,items)))

import os
csv_file=localizar(CSV_CANDIDATES,os.getenv('INDECI_CSV'))
pred_file=localizar(PRED_CANDIDATES,os.getenv('INDECI_PREDICCIONES'))
h=hashlib.sha256()
with csv_file.open('rb') as f:
    for chunk in iter(lambda: f.read(1024*1024),b''): h.update(chunk)
actual=h.hexdigest()
if actual != EXPECTED_SHA256:
    raise RuntimeError('CSV no coincide con la version usada en este estudio. SHA256='+actual)
df=pd.read_csv(csv_file,sep=';',encoding='utf-8-sig',low_memory=False)
p=pd.read_csv(pred_file)
segmento=df.loc[pd.to_numeric(df['AÑO'])>=2023].reset_index(drop=True)
if len(segmento)!=len(p) or not np.array_equal(segmento['AÑO'].to_numpy(),p['anio'].to_numpy()) or not np.array_equal((segmento['DAMNIFICADOS']>0).astype(int).to_numpy(),p['real'].to_numpy()):
    raise RuntimeError('La tabla de predicciones NO se alinea por orden y etiqueta con la base. No se realizara el analisis.')
segmento=segmento[['AÑO','REGIÓN NATURAL','DPTO.','PELIGRO']].copy()
segmento['real']=p['real'].to_numpy()
segmento['probabilidad']=p['probabilidad'].to_numpy()
UMBRAL=0.06
segmento['pred']= (segmento['probabilidad']>=UMBRAL).astype(int)

def indicadores(g):
    y=g['real'].to_numpy(); prob=g['probabilidad'].to_numpy(); pred=g['pred'].to_numpy()
    vp=int(((y==1)&(pred==1)).sum());fn=int(((y==1)&(pred==0)).sum())
    fp=int(((y==0)&(pred==1)).sum());vn=int(((y==0)&(pred==0)).sum())
    return pd.Series({'n':len(g),'positivos':int(y.sum()),'prevalencia':float(y.mean()),
                      'AUC':float(roc_auc_score(y,prob)) if np.unique(y).size==2 else np.nan,
                      'PR_AUC':float(average_precision_score(y,prob)) if y.sum()>0 else np.nan,
                      'sensibilidad': vp/(vp+fn) if vp+fn else np.nan,
                      'especificidad': vn/(vn+fp) if vn+fp else np.nan,
                      'VP':vp,'FN':fn,'FP':fp,'VN':vn})
regional=segmento.groupby('REGIÓN NATURAL',dropna=False).apply(indicadores,include_groups=False).reset_index()
dpto=segmento.groupby('DPTO.',dropna=False).apply(indicadores,include_groups=False).reset_index().sort_values('n',ascending=False)
regional.to_csv(SALIDA/'tablas/U3_rendimiento_por_region_RF.csv',index=False,encoding='utf-8-sig')
dpto.to_csv(SALIDA/'tablas/U3_rendimiento_por_departamento_RF.csv',index=False,encoding='utf-8-sig')
# bootstrap estratificado SOLO para precision exploratoria del AUC de 4 regiones
rng=np.random.default_rng(2026)
filas=[]
for reg, g in segmento.groupby('REGIÓN NATURAL'):
    y=g.real.to_numpy(); prob=g.probabilidad.to_numpy()
    a=np.flatnonzero(y==1);b=np.flatnonzero(y==0); boots=[]
    if len(a)>=2 and len(b)>=2:
        for _ in range(350):
            ix=np.r_[rng.choice(a,len(a),replace=True),rng.choice(b,len(b),replace=True)]
            boots.append(roc_auc_score(y[ix],prob[ix]))
    filas.append({'REGIÓN NATURAL':reg,'AUC_IC95_inf':float(np.quantile(boots,.025)) if boots else np.nan,
                  'AUC_IC95_sup':float(np.quantile(boots,.975)) if boots else np.nan,
                  'B_bootstrap':len(boots)})
intervalos=pd.DataFrame(filas)
regional=regional.merge(intervalos,on='REGIÓN NATURAL')
regional.to_csv(SALIDA/'tablas/U3_rendimiento_por_region_RF.csv',index=False,encoding='utf-8-sig')

fig,ax=plt.subplots(figsize=(9,5.2))
g=regional.sort_values('AUC'); x=np.arange(len(g)); auc=g.AUC.to_numpy()
ax.barh(x,auc,color='#2f698e');ax.set_yticks(x,[f'{r} (n={int(n):,})' for r,n in zip(g['REGIÓN NATURAL'],g['n'])]);
ax.errorbar(auc,x,xerr=[auc-g.AUC_IC95_inf.to_numpy(),g.AUC_IC95_sup.to_numpy()-auc],fmt='none',ecolor='#2a2a2a',capsize=3)
ax.axvline(.5,color='gray',ls='--',lw=1)
ax.set_xlim(.45,.85);ax.set_xlabel('AUC-ROC (intervalo percentil bootstrap 95 %)');
ax.set_title('Discriminación de Random Forest en 2023–2025 por región natural')
for i,v in enumerate(auc):ax.text(min(v+.009,.84),i,f'{v:.3f}',va='center',fontsize=9)
fig.tight_layout(); fig.savefig(SALIDA/'figuras/U3_auc_regiones_RF.png',dpi=170,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(8.5,5.2)); g=regional.sort_values('sensibilidad');x=np.arange(len(g))
ax.barh(x,g['sensibilidad'].to_numpy()*100,label='Sensibilidad',color='#28769a');
ax.barh(x,g['especificidad'].to_numpy()*100,left=g['sensibilidad'].to_numpy()*0,label='Especificidad',alpha=.0)
ax.scatter(g['especificidad'].to_numpy()*100,x,marker='D',color='#c38a23',s=64,label='Especificidad')
ax.set_yticks(x,g['REGIÓN NATURAL']);ax.set_xlim(0,105);ax.set_xlabel('Porcentaje');
ax.set_title('Sensibilidad y especificidad por región (umbral 0,06)');ax.legend()
fig.tight_layout();fig.savefig(SALIDA/'figuras/U3_sensibilidad_regional_RF.png',dpi=170,bbox_inches='tight');plt.close(fig)
print('Verificacion SHA-256 y alineacion: OK')
print(regional.to_string(index=False,float_format=lambda v:f'{v:.4f}'))
print('Departamentos',len(dpto),'archivos en',SALIDA)
