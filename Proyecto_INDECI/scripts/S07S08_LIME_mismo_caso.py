# -*- coding: utf-8 -*-
"""Completar LIME del MISMO caso SHAP-P7 en INDECI, sin recalibrar ni reentrenar.
Requiere pip install lime. Ejecutar desde raiz del proyecto:
  python scripts/S07S08_LIME_mismo_caso.py
Verifica el SHA-256 del CSV y la probabilidad del caso antes de explicar.
"""
from pathlib import Path
import os, json, hashlib
import numpy as np
import pandas as pd
import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import sparse
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'resultados/S07S08_RF';OUT.mkdir(parents=True,exist_ok=True)
model_path=ROOT/'tablero/modelo_RF40_INDECI.joblib'
meta_path=ROOT/'tablero/metadatos_modelo.json'
base=Path(os.getenv('INDECI_CSV',ROOT/'datos/01_procesados/INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL.csv'))
if not model_path.exists() or not meta_path.exists():
 raise FileNotFoundError('Primero incorpora el modelo y metadatos de la carpeta tablero/')
if not base.exists():raise FileNotFoundError(base)
try:
 from lime.lime_tabular import LimeTabularExplainer
except ImportError as e:
 raise SystemExit('Falta LIME. En tu terminal ejecuta: python -m pip install lime\nLuego vuelve a ejecutar este script.') from e
meta=json.loads(meta_path.read_text(encoding='utf-8'))
h=hashlib.sha256()
with base.open('rb') as f:
 for part in iter(lambda:f.read(1<<20),b''):h.update(part)
assert h.hexdigest()==meta['sha256_csv'], 'CSV distinto de la version para la que se entreno el modelo'
df=pd.read_csv(base,sep=';',encoding='utf-8-sig',low_memory=False)
cat=meta['columnas_categoricas'];num=meta['columnas_numericas'];cols=cat+num
for c in cat:df[c]=df[c].astype('string').str.strip().replace('',pd.NA).astype(object)
df['AÑO']=pd.to_numeric(df['AÑO'])
train=df.loc[df['AÑO']<=2022,cols].reset_index(drop=True)
prueba=df.loc[df['AÑO']>=2023,cols].reset_index(drop=True)
caso=int(meta['caso_indice_test']); fila=prueba.iloc[[caso]]
modelo=joblib.load(model_path)
p=float(modelo.predict_proba(fila)[0,1]);assert abs(p-meta['caso_probabilidad'])<1e-8,'El caso no coincide con el guardado'
transformador=modelo.named_steps['prep'];bosque=modelo.named_steps['rf']
rg=np.random.default_rng(2026)
inds=rg.choice(len(train),size=min(1500,len(train)),replace=False)
Xtr=transformador.transform(train.iloc[inds]);Xcaso=transformador.transform(fila)
Xtr=Xtr.toarray() if sparse.issparse(Xtr) else np.asarray(Xtr)
Xcaso=Xcaso.toarray() if sparse.issparse(Xcaso) else np.asarray(Xcaso)
features=transformador.get_feature_names_out()
# Misma tecnica y representacion que el laboratorio P7 (LIME sobre columnas one-hot)
explicador=LimeTabularExplainer(Xtr,feature_names=list(features),
              class_names=['Sin damnificados','Con damnificados'],mode='classification',
              random_state=2026)
exp=explicador.explain_instance(Xcaso[0],bosque.predict_proba,num_features=12,num_samples=1800,labels=[1])
filas=[{'regla':str(regla),'contribucion_LIME_clase_1':float(coef)} for regla,coef in exp.as_list(label=1)]
tabla=pd.DataFrame(filas)
tabla.to_csv(OUT/'P7_LIME_caso.csv',index=False,encoding='utf-8-sig')
exp.save_to_file(str(OUT/'P7_LIME_caso.html'))
fig,ax=plt.subplots(figsize=(10,6))
v=tabla.iloc[::-1]
ax.barh(v['regla'],v['contribucion_LIME_clase_1'],color=['#13736d' if x>0 else '#bd7d30' for x in v['contribucion_LIME_clase_1']]);ax.axvline(0,color='black',lw=.8)
ax.set_xlabel('Contribucion local de LIME hacia presencia de damnificados')
ax.set_title(f'Explicacion LIME del mismo caso P7 (indice {caso}, p={p:.4f})')
fig.tight_layout();fig.savefig(OUT/'P7_LIME_caso.png',dpi=175,bbox_inches='tight');plt.close(fig)
texto=[f'# LIME del mismo caso P7 · registro {caso}', '',
        f'- Resultado administrativo: con damnificados (1).',
        f'- Probabilidad estimada RF: {p:.6f}. Umbral preseleccionado: 0.06.',
        '- Interpretacion: las reglas positivas aumentan la prediccion local de LIME hacia clase 1, las negativas la reducen.',
        '- ADVERTENCIA: LIME se ajusto sobre columnas one-hot; las perturbaciones pueden representar combinaciones imposibles. No es causal.',
        '- Comparar cada regla con las contribuciones de la cascada SHAP, pero NO afirmar concordancia sin revisar ambos metodos.', '',
        '## Reglas de LIME', '']
texto.extend([f'- {r.regla}: {r.contribucion_LIME_clase_1:+.5f}' for r in tabla.itertuples(index=False)])
(OUT/'P7_LIME_lectura.md').write_text('\n'.join(texto)+'\n',encoding='utf-8')
print(f'LIME completado: misma fila {caso}, probabilidad {p:.6f}')
print(tabla.to_string(index=False));print('Archivos guardados en',OUT)
