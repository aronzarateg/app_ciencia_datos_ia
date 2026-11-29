# -*- coding: utf-8 -*-
"""Recrear Random Forest didactico (40 arboles) y el caso del P7.
Verifica coincidencia contra las probabilidades de la corrida ORIGINAL antes
de exportar el modelo para un tablero. No altera los datos originales.
"""
from pathlib import Path
import os, json, hashlib, platform
import pandas as pd
import numpy as np
import joblib, sklearn
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'tablero'; DEST.mkdir(exist_ok=True,parents=True)
csv=Path(os.getenv('INDECI_CSV',ROOT/'datos/01_procesados/INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL.csv'))
pred=Path(os.getenv('INDECI_PREDICCIONES',ROOT/'resultados/S07S08_RF/P5_predicciones_prueba.csv'))
if not csv.exists():raise FileNotFoundError(csv)
if not pred.exists():raise FileNotFoundError(pred)
expected='3ab0c0aa78bae9c45c2951b11d343b8f0b230e451b48f0e83f01cf1ebbe4ca21'
h=hashlib.sha256();
with csv.open('rb') as f:
 for chunk in iter(lambda:f.read(1<<20),b''):h.update(chunk)
assert h.hexdigest()==expected, 'El CSV no es el mismo que el auditado previamente'
df=pd.read_csv(csv,sep=';',encoding='utf-8-sig',low_memory=False)
cat=['PELIGRO','DPTO.','REGIÓN NATURAL','MES']; num=['AÑO']; predictores=cat+num
for c in cat:df[c]=df[c].astype('string').str.strip().replace('',pd.NA).astype(object)
df['AÑO']=pd.to_numeric(df['AÑO'])
lab=(pd.to_numeric(df['DAMNIFICADOS'])>0).astype(int)
tr=df['AÑO']<=2022; ts=df['AÑO']>=2023
X_train=df.loc[tr,predictores].reset_index(drop=True)
X_test=df.loc[ts,predictores].reset_index(drop=True)
y_train=lab.loc[tr].reset_index(drop=True)
y_test=lab.loc[ts].reset_index(drop=True)
cat_pipe=Pipeline([('imputador',SimpleImputer(strategy='constant',fill_value='NO_REGISTRADO')),
                   ('ohe',OneHotEncoder(handle_unknown='ignore',sparse_output=True))])
num_pipe=Pipeline([('imputador',SimpleImputer(strategy='median'))])
mod=Pipeline([('prep',ColumnTransformer([('cat',cat_pipe,cat),('num',num_pipe,num)])),
              ('rf',RandomForestClassifier(n_estimators=40,max_features='sqrt',
                                           min_samples_leaf=1,n_jobs=2,random_state=2026))])
print('Entrenando 40 arboles con',len(X_train),'registros...')
mod.fit(X_train,y_train)
p=pd.read_csv(pred)
assert len(p)==len(X_test) and np.array_equal(y_test,p['real']) and np.array_equal(X_test['AÑO'],p['anio']), 'Predicciones y CSV desalineados'
# Reproducir probabilidades con precision numerica (version dependiente)
pr=mod.predict_proba(X_test)[:,1];err=float(np.max(np.abs(pr-p['probabilidad'].to_numpy())))
print('Diferencia maxima de probabilidades:',err)
if err>1e-7:
 raise ValueError('La recreacion no coincide con el modelo anterior. NO exportar un modelo distinto.')
casos=np.flatnonzero((y_test.to_numpy()==1)&(pr<0.06))
if not len(casos):raise ValueError('No se localizaron falsos negativos al umbral 0.06')
caso=int(casos[np.argmax(pr[casos])])
meta={'semilla':2026,'arboles':40,'umbral':0.06,'n_train':len(X_train),'n_test':len(X_test),
      'sha256_csv':expected,'sklearn_version':sklearn.__version__,'python_version':platform.python_version(),
      'diferencia_maxima_predicciones':err,'caso_indice_test':caso,
      'caso_probabilidad':float(pr[caso]),'caso_real':int(y_test.iloc[caso]),
      'caso_predictoras':{k:str(v) if pd.notna(v) else None for k,v in X_test.iloc[caso].items()},
      'columnas_categoricas':cat,'columnas_numericas':num}
joblib.dump(mod,DEST/'modelo_RF40_INDECI.joblib',compress=3)
(DEST/'metadatos_modelo.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
print('Coincidencia verificada, caso P7:',caso,meta['caso_predictoras'], 'p=',float(pr[caso]))
print('Modelo exportado:',DEST/'modelo_RF40_INDECI.joblib')
