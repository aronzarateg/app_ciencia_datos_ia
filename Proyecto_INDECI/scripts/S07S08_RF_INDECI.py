# -*- coding: utf-8 -*-
# INDECI 2003-2025 | Random Forest | Laboratorio P1-P8 (29 noviembre)
# Programa Python ESTANDAR: no contiene !pip (exclusivo de Jupyter/Colab).
# Archivo original: NO se modifica.

# %% [markdown]
# # Random Forest aplicado a INDECI (2003-2025)
# Ocho etapas del laboratorio: P1 datos, P2 validacion, P3 ajuste,
# P4 ROC y umbral, P5 prueba, P6 SHAP, P7 SHAP/LIME y P8 what-if.
# Resultado: 1 = registro con damnificados; 0 = sin damnificados.
# Entrenamiento/desarrollo: 2003-2022. Prueba temporal final: 2023-2025.
# En PowerShell instala antes: python -m pip install pandas numpy scikit-learn matplotlib shap lime
# En Google Colab: sube el CSV y ejecuta este cuaderno; no uses el CSV de biopsias.

# %% P0: bibliotecas y configuracion
import os
import time
import warnings
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.base import clone
from sklearn.metrics import (roc_auc_score, roc_curve, confusion_matrix,
                             recall_score, precision_score, fbeta_score,
                             average_precision_score)

warnings.filterwarnings('ignore', category=FutureWarning)
SEMILLA = 2026
# EJECUCION_RAPIDA: 80 arboles para comprobar codigo; False: 300 arboles del laboratorio.
EJECUCION_RAPIDA = os.environ.get('INDECI_RAPIDO', '1') == '1'
ARBOLES = 40 if EJECUCION_RAPIDA else 300
AJUSTAR_GRID = os.environ.get('INDECI_GRID', '1') == '1'
INTERPRETAR = os.environ.get('INDECI_EXPLICAR', '1') == '1'
N_TRABAJOS = int(os.environ.get('INDECI_N_JOBS', '2'))
N_SHAP = 25 if EJECUCION_RAPIDA else 60
SALIDA = Path(os.environ.get('INDECI_SALIDA', 'resultados/S07S08_RF'))
SALIDA.mkdir(parents=True, exist_ok=True)

COLUMNAS_CATEGORICAS = ['PELIGRO', 'DPTO.', 'REGI\u00d3N NATURAL', 'MES']
COLUMNAS_NUMERICAS = ['A\u00d1O']
PREDICTORES = COLUMNAS_CATEGORICAS + COLUMNAS_NUMERICAS
RESPUESTA = 'DAMNIFICADOS'

def buscar_csv():
    indicado = os.environ.get('INDECI_CSV')
    if indicado:
        p = Path(indicado)
        if not p.exists():
            raise FileNotFoundError('INDECI_CSV apunta a archivo inexistente: ' + str(p))
        return p
    nombres = ['INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL.csv',
               'INDECI_2003_2025_LIMPIA_ORIGEN_NATURAL(1).csv']
    carpetas = [Path('.'), Path('datos/01_procesados'), Path('datos/01_intermedios'),
                Path('/content'), Path('/mnt/data')]
    for carpeta in carpetas:
        for nombre in nombres:
            p = carpeta / nombre
            if p.exists():
                return p
    raise FileNotFoundError('No se encuentra el CSV; configura INDECI_CSV o copialo a datos/01_procesados/')

def construir_modelo(max_features='sqrt', min_samples_leaf=1):
    cat_pipe = Pipeline([
        ('imputador', SimpleImputer(strategy='constant', fill_value='NO_REGISTRADO')),
        ('ohe', OneHotEncoder(handle_unknown='ignore', sparse_output=True))
    ])
    num_pipe = Pipeline([('imputador', SimpleImputer(strategy='median'))])
    transformador = ColumnTransformer([
        ('cat', cat_pipe, COLUMNAS_CATEGORICAS),
        ('num', num_pipe, COLUMNAS_NUMERICAS)
    ])
    bosque = RandomForestClassifier(
        n_estimators=ARBOLES, max_features=max_features,
        min_samples_leaf=min_samples_leaf, n_jobs=N_TRABAJOS,
        random_state=SEMILLA)
    return Pipeline([('prep', transformador), ('rf', bosque)])

def cinco_pliegues_temporales(anios):
    # Solo el conjunto de DESARROLLO; cada validacion usa un anio posterior
    # a todos los datos con los cuales aprende.
    para_cv = []
    a = np.asarray(anios)
    for anio in [2018, 2019, 2020, 2021, 2022]:
        tr = np.flatnonzero(a < anio)
        va = np.flatnonzero(a == anio)
        if not len(tr) or not len(va):
            raise ValueError(f'No hay registros para el pliegue temporal {anio}')
        para_cv.append((anio, tr, va))
    return para_cv

def evaluar_cv(modelo_base, X, y, pliegues, probabilidades=False):
    medidas = []
    oof = np.full(len(X), np.nan, dtype=float)
    for anio, tr, va in pliegues:
        t0 = time.perf_counter()
        mod = clone(modelo_base)
        mod.fit(X.iloc[tr], y.iloc[tr])
        prob = mod.predict_proba(X.iloc[va])[:, 1]
        a = roc_auc_score(y.iloc[va], prob)
        r = recall_score(y.iloc[va], prob >= 0.50, zero_division=0)
        medidas.append({'anio_validacion':anio, 'n_entrenamiento':len(tr),
                        'n_validacion':len(va), 'auc':a, 'sensibilidad_0_50':r})
        oof[va] = prob
        print(f'  {anio}: AUC {a:.4f}; sensibilidad {r:.3f}; {time.perf_counter()-t0:.1f} s', flush=True)
    tabla = pd.DataFrame(medidas)
    if probabilidades:
        return tabla, oof
    return tabla

def conteos(verdad, prob, umbral):
    pred = (np.asarray(prob) >= umbral).astype(int)
    verdad_arr = np.asarray(verdad, dtype=int)
    vp = int(np.count_nonzero((verdad_arr == 1) & (pred == 1)))
    fn = int(np.count_nonzero((verdad_arr == 1) & (pred == 0)))
    fp = int(np.count_nonzero((verdad_arr == 0) & (pred == 1)))
    vn = int(np.count_nonzero((verdad_arr == 0) & (pred == 0)))
    return dict(umbral=round(float(umbral), 3), VN=int(vn), FP=int(fp),
                FN=int(fn), VP=int(vp),
                sensibilidad=float(vp/(vp+fn)) if (vp+fn) else np.nan,
                especificidad=float(vn/(vn+fp)) if (vn+fp) else np.nan,
                precision=float(vp/(vp+fp)) if (vp+fp) else np.nan,
                F2=float((5*vp)/(5*vp+4*fn+fp)) if (5*vp+4*fn+fp) else 0.0)

# %% P1: datos y separar el examen final
ARCHIVO = buscar_csv()
print('P1: leyendo', ARCHIVO, flush=True)
df = pd.read_csv(ARCHIVO, sep=';', encoding='utf-8-sig', low_memory=False)
requeridas = PREDICTORES + [RESPUESTA]
faltantes = sorted(set(requeridas).difference(df.columns))
if faltantes:
    raise ValueError('Faltan columnas obligatorias: '+ repr(faltantes))
assert df['TIPO DE PELIGRO'].eq('ORIGEN NATURAL').all(), 'No todos los registros son de origen natural'
df['A\u00d1O'] = pd.to_numeric(df['A\u00d1O'],errors='coerce')
df['DAMNIFICADOS'] = pd.to_numeric(df['DAMNIFICADOS'],errors='coerce')
if df[requeridas].shape[0] == 0 or df['A\u00d1O'].isna().any() or df['DAMNIFICADOS'].isna().any():
    raise ValueError('Hay anios o valores de damnificados faltantes: revisar antes de entrenar')
if (df['DAMNIFICADOS'] < 0).any():
    raise ValueError('Hay conteos negativos de damnificados: verificar')
if not df['A\u00d1O'].between(2003, 2025).all():
    raise ValueError('Anio fuera del periodo acordado')
for c in COLUMNAS_CATEGORICAS:
    df[c] = df[c].astype('string').str.strip().replace('',pd.NA).astype(object)
y = (df[RESPUESTA] > 0).astype(int)
ind_dev = df['A\u00d1O'] <= 2022
ind_test = df['A\u00d1O'] >= 2023
X_dev = df.loc[ind_dev, PREDICTORES].reset_index(drop=True)
y_dev = y.loc[ind_dev].reset_index(drop=True)
X_test = df.loc[ind_test, PREDICTORES].reset_index(drop=True)
y_test = y.loc[ind_test].reset_index(drop=True)
pliegues = cinco_pliegues_temporales(X_dev['A\u00d1O'])
print(f'Total: {len(df):,}; con damnificados: {int(y.sum()):,} ({y.mean():.1%})')
print(f'Desarrollo 2003-2022: {len(X_dev):,}; prueba FINAL 2023-2025: {len(X_test):,}')
print('Predictores:', PREDICTORES)
pd.DataFrame({'grupo':['desarrollo_2003_2022','prueba_2023_2025'],
              'n':[len(X_dev),len(X_test)],
              'positivos':[int(y_dev.sum()),int(y_test.sum())]}).to_csv(SALIDA/'P1_particion.csv',index=False)

# %% P2: bosque y cinco pliegues temporales
print('\nP2: validacion temporal del bosque base',flush=True)
modelo_base = construir_modelo()
validacion_base, oof_base = evaluar_cv(modelo_base,X_dev,y_dev,pliegues,True)
validacion_base.to_csv(SALIDA/'P2_validacion_base.csv',index=False)
print('AUC medio',round(validacion_base.auc.mean(),4),'DE pliegues',round(validacion_base.auc.std(ddof=0),4),flush=True)

# %% P3: ajuste de hiperparametros sin mirar prueba final
print('\nP3: ajuste de hiperparametros en el conjunto de desarrollo',flush=True)
mejor_parametros = {'max_features':'sqrt','min_samples_leaf':1}
resumen_grid = pd.DataFrame()
if AJUSTAR_GRID:
    filas_grid = []
    for mf in ['sqrt',0.5]:
        for leaf in [1,5,20]:
            print(f'  probando max_features={mf}, min_samples_leaf={leaf}',flush=True)
            tabla = evaluar_cv(construir_modelo(mf,leaf),X_dev,y_dev,pliegues)
            filas_grid.append({'max_features':mf,'min_samples_leaf':leaf,
                               'auc_media':tabla.auc.mean(), 'auc_de':tabla.auc.std(ddof=0)})
    resumen_grid = pd.DataFrame(filas_grid).sort_values('auc_media',ascending=False)
    resumen_grid.to_csv(SALIDA/'P3_grid.csv',index=False)
    primero = resumen_grid.iloc[0]
    mejor_parametros = {'max_features':primero.max_features,
                        'min_samples_leaf':int(primero.min_samples_leaf)}
    print('Configuracion con mayor AUC CV:',mejor_parametros,flush=True)
else:
    print('Grid desactivado: se conserva la configuracion base.',flush=True)
modelo_elegido = construir_modelo(**mejor_parametros)
if mejor_parametros != {'max_features':'sqrt','min_samples_leaf':1}:
    print('Calculando probabilidades OOF de la configuracion elegida',flush=True)
    validacion_elegida, oof = evaluar_cv(modelo_elegido,X_dev,y_dev,pliegues,True)
else:
    validacion_elegida, oof = validacion_base, oof_base
validacion_elegida.to_csv(SALIDA/'P3_validacion_modelo_elegido.csv',index=False)

# %% P4: curva ROC y simulador de umbral sobre validacion temporal
print('\nP4: curva ROC y umbral seleccionado SOLO con la validacion',flush=True)
mask = ~np.isnan(oof)
y_oof = y_dev.iloc[np.flatnonzero(mask)].to_numpy()
p_oof = oof[mask]
auc_oof = roc_auc_score(y_oof,p_oof)
fpr, tpr, _ = roc_curve(y_oof,p_oof)
candidatos = np.round(np.arange(0.05,0.801,0.01),2)
resumen_umbral = pd.DataFrame([conteos(y_oof,p_oof,u) for u in candidatos])
# Se maximiza F2 en validacion: da mas peso a sensibilidad que a precision.
filas_f2 = resumen_umbral.sort_values(['F2','umbral'],ascending=[False,False])
UMBRAL = float(filas_f2.iloc[0]['umbral'])
resumen_umbral.to_csv(SALIDA/'P4_umbrales_validacion.csv',index=False)
print('AUC OOF total:',round(auc_oof,4),'umbral F2 elegido:',UMBRAL)
print(pd.DataFrame([conteos(y_oof,p_oof,u) for u in [0.5,0.3,0.2,UMBRAL]]).to_string(index=False))
fig,ax=plt.subplots(figsize=(7.3,5.7))
ax.plot(fpr,tpr,lw=2,label=f'RF AUC OOF = {auc_oof:.3f}')
ax.plot([0,1],[0,1],'--',color='gray',lw=1)
cm0=conteos(y_oof,p_oof,UMBRAL)
ax.scatter(1-cm0['especificidad'],cm0['sensibilidad'],s=65,zorder=3,
           label=f'Umbral elegido = {UMBRAL:.2f}')
ax.set(xlabel='1 - especificidad',ylabel='Sensibilidad',title='P4 - ROC: validacion temporal 2018-2022')
ax.legend(loc='lower right'); fig.tight_layout()
fig.savefig(SALIDA/'P4_ROC_validacion.png',dpi=150); plt.close(fig)

# %% P5: prueba final 2023-2025 (nunca usada para elegir modelo/umbral)
print('\nP5: entrenamiento total 2003-2022 y PRUEBA FINAL 2023-2025',flush=True)
modelo_final = clone(modelo_elegido).fit(X_dev,y_dev)
p_test = modelo_final.predict_proba(X_test)[:,1]
auc_test = roc_auc_score(y_test,p_test)
auprc_test = average_precision_score(y_test,p_test)
final_elegido = conteos(y_test,p_test,UMBRAL)
final_05 = conteos(y_test,p_test,0.5)
print('AUC final',round(auc_test,4),'PR-AUC final',round(auprc_test,4))
print('Con umbral seleccionado en validacion:',final_elegido)
print('Con umbral 0.50:',final_05)
pd.DataFrame([dict(**d,comparacion=label,auc=auc_test,pr_auc=auprc_test)
 for label,d in [('umbral_validacion',final_elegido),('umbral_0_50',final_05)]]).to_csv(
     SALIDA/'P5_prueba_final.csv',index=False)
pd.DataFrame({'anio':X_test['A\u00d1O'], 'real':y_test, 'probabilidad':p_test}).to_csv(
    SALIDA/'P5_predicciones_prueba.csv',index=False)
cm=confusion_matrix(y_test, (p_test>=UMBRAL).astype(int), labels=[0,1])
fig,ax=plt.subplots(figsize=(6.2,5.1))
ax.imshow(cm,cmap='Blues')
for (i,j),v in np.ndenumerate(cm):
    ax.text(j,i,format(int(v),','),ha='center',va='center',fontsize=13,color='black')
ax.set(xticks=[0,1],yticks=[0,1],xticklabels=['Sin damnificados','Con damnificados'],
       yticklabels=['Sin damnificados','Con damnificados'],
       xlabel='Prediccion',ylabel='Resultado observado',
       title=f'P5 - Matriz de confusion | umbral {UMBRAL:.2f}')
fig.tight_layout(); fig.savefig(SALIDA/'P5_matriz_confusion.png',dpi=150); plt.close(fig)

# %% P6: importancia global con SHAP (muestra manejable)
print('\nP6: interpretacion global',flush=True)
modelo_rf=modelo_final.named_steps['rf']
transformador=modelo_final.named_steps['prep']
features=transformador.get_feature_names_out()
from scipy import sparse
X_tra=transformador.transform(X_dev)
X_tes=transformador.transform(X_test)
# Se evalua una muestra de prueba para reducir el consumo de memoria.
rg=np.random.default_rng(SEMILLA)
n=min(N_SHAP,len(X_test))
idx_shap=rg.choice(len(X_test),size=n,replace=False)
x_shap=X_tes[idx_shap]
x_shap=x_shap.toarray() if sparse.issparse(x_shap) else np.asarray(x_shap)
explicador=None
valores_shap=None
if INTERPRETAR:
    try:
        import shap
        explicador=shap.TreeExplainer(modelo_rf)
        valores=explicador.shap_values(x_shap,approximate=True,check_additivity=False)
        if isinstance(valores,list):
            valores_shap=np.asarray(valores[1])
        elif np.asarray(valores).ndim==3:
            valores_shap=np.asarray(valores)[:,:,1]
        else:
            valores_shap=np.asarray(valores)
        importancias=pd.DataFrame({'variable_codificada':features,
                                   'SHAP_abs_medio':np.abs(valores_shap).mean(axis=0)})
        importancias=importancias.sort_values('SHAP_abs_medio',ascending=False)
        importancias.to_csv(SALIDA/'P6_SHAP_global.csv',index=False)
        shap.summary_plot(valores_shap,x_shap,feature_names=features,
                          max_display=15,show=False)
        plt.title('P6 - SHAP global (muestra de prueba)')
        plt.tight_layout(); plt.savefig(SALIDA/'P6_SHAP_resumen.png',dpi=140,bbox_inches='tight')
        plt.close('all')
        print('SHAP aproximado (metodo Saabas): estimacion explicativa, no causal.')
        print('Variables codificadas con mayor efecto absoluto medio:')
        print(importancias.head(8).to_string(index=False))
    except Exception as exc:
        print('No se pudo completar SHAP:',repr(exc))
        explicador=None
else:
    print('SHAP desactivado por configuracion')

# %% P7: caso individual, SHAP y LIME (opcional, no es una inferencia causal)
print('\nP7: explicar un caso con damnificados mal clasificado',flush=True)
# Identificar caso con damnificados que el umbral seleccionado no detecta.
casos_fn = np.flatnonzero((y_test.to_numpy()==1)&(p_test<UMBRAL))
if len(casos_fn)==0:
    casos_fn=np.flatnonzero(y_test.to_numpy()==1)
    print('No hay falsos negativos a este umbral; mostrando positivo menos probable')
caso=int(casos_fn[np.argmax(p_test[casos_fn])]) if len(casos_fn)>0 else None
if caso is not None:
    print('Posicion en el conjunto de prueba:',caso,'real:',y_test.iloc[caso],
          'probabilidad:',round(float(p_test[caso]),4))
    if explicador is not None:
        try:
            import shap
            una=X_tes[caso]
            una=una.toarray() if sparse.issparse(una) else np.asarray(una)
            vs=explicador.shap_values(una,approximate=True,check_additivity=False)
            vs=vs[1] if isinstance(vs,list) else (vs[:,:,1] if np.asarray(vs).ndim==3 else vs)
            bas=explicador.expected_value
            bas=bas[1] if np.ndim(bas)>0 else bas
            shap.plots.waterfall(shap.Explanation(values=np.asarray(vs)[0],
              base_values=float(bas),data=una[0],feature_names=list(features)),
              max_display=12,show=False)
            plt.tight_layout();plt.savefig(SALIDA/'P7_SHAP_caso.png',dpi=140,bbox_inches='tight');plt.close('all')
        except Exception as exc:
            print('SHAP local no disponible:',repr(exc))
    if INTERPRETAR:
        try:
            from lime.lime_tabular import LimeTabularExplainer
            id_lime=rg.choice(len(X_dev), size=min(1500,len(X_dev)),replace=False)
            train_lime=X_tra[id_lime]
            train_lime=train_lime.toarray() if sparse.issparse(train_lime) else np.asarray(train_lime)
            fila=X_tes[caso]
            fila=fila.toarray().ravel() if sparse.issparse(fila) else np.asarray(fila).ravel()
            lime=LimeTabularExplainer(train_lime,feature_names=list(features),
                                    class_names=['Sin damnificados','Con damnificados'],
                                    mode='classification',random_state=SEMILLA)
            exp=lime.explain_instance(fila,modelo_rf.predict_proba,
                                      num_features=10,num_samples=1200)
            with open(SALIDA/'P7_LIME_caso.txt','w',encoding='utf-8') as f:
                f.write('ATENCION: LIME en columnas one-hot es una aproximacion local y puede generar combinaciones imposibles.\n')
                for condicion,efecto in exp.as_list():
                    f.write(f'{condicion}: {efecto:+.5f}\n')
            print('LIME completado; ver P7_LIME_caso.txt')
        except ImportError:
            print('LIME no instalado. En terminal: python -m pip install lime')
        except Exception as exc:
            print('LIME no disponible:',repr(exc))

# %% P8: cambios hipoteticos y conclusiones reproducibles
print('\nP8: sensibilidad a cambios hipoteticos (NO causal)',flush=True)
resultados_que_pasa=[]
if caso is not None:
    base=X_test.iloc[[caso]].copy()
    resultados_que_pasa.append({'cambio':'Original','probabilidad':float(modelo_final.predict_proba(base)[0,1])})
    # En cada fila se modifica UNA categoria por la moda entre positivos del conjunto de desarrollo.
    # No representa un cambio posible en una emergencia real ni una recomendacion operativa.
    for col in ['PELIGRO','MES','REGI\u00d3N NATURAL']:
        moda=X_dev.loc[y_dev==1,col].mode(dropna=True)
        if len(moda)==0: continue
        escenario=base.copy()
        escenario[col]=moda.iloc[0]
        prob=float(modelo_final.predict_proba(escenario)[0,1])
        resultados_que_pasa.append({'cambio':f'{col} = {moda.iloc[0]}','probabilidad':prob})
    pd.DataFrame(resultados_que_pasa).to_csv(SALIDA/'P8_escenarios_hipoteticos.csv',index=False)
    print(pd.DataFrame(resultados_que_pasa).to_string(index=False))

resumen=f'''# Random Forest aplicado a INDECI - Sesiones 7 y 8

## Procedimiento
- Archivo: `{ARCHIVO.name}`; {len(df):,} emergencias naturales.
- Resultado: DAMNIFICADOS > 0; {int(y.sum()):,} positivos ({y.mean():.1%}).
- Predictores previos/administrativos: {', '.join(PREDICTORES)}.
- Desarrollo: 2003-2022 ({len(X_dev):,}); prueba temporal: 2023-2025 ({len(X_test):,}).
- 5 validaciones por anio: 2018-2022; nunca se entreno con anios posteriores al de validacion.
- Bosque: {ARBOLES} arboles; parametros seleccionados: {mejor_parametros}.
- Ajuste con grilla: {'si' if AJUSTAR_GRID else 'no'}.

## Hallazgos del experimento
- AUC medio por pliegue del bosque base: {validacion_base.auc.mean():.4f} +/- {validacion_base.auc.std(ddof=0):.4f}.
- AUC medio por pliegue de la configuracion elegida: {validacion_elegida.auc.mean():.4f} +/- {validacion_elegida.auc.std(ddof=0):.4f}.
- Umbral seleccionado en validacion (F2): {UMBRAL:.2f}. Este umbral no es un umbral de uso operativo.
- AUC en prueba 2023-2025: {auc_test:.4f}; PR-AUC: {auprc_test:.4f}.
- Con umbral {UMBRAL:.2f}: VP={final_elegido['VP']:,}; FN={final_elegido['FN']:,}; FP={final_elegido['FP']:,}; VN={final_elegido['VN']:,}; sensibilidad={final_elegido['sensibilidad']:.1%}; especificidad={final_elegido['especificidad']:.1%}.
- Con umbral 0.50: VP={final_05['VP']:,}; FN={final_05['FN']:,}; FP={final_05['FP']:,}; VN={final_05['VN']:,}; sensibilidad={final_05['sensibilidad']:.1%}.

## Precauciones
- Se utiliza un registro distrital de emergencia, no una persona, como unidad de analisis.
- La presencia de damnificados se determina a partir del registro administrativo; no prueba causalidad ni anticipa automaticamente el impacto real de una emergencia futura.
- No se usan fallecidos, afectados, viviendas danadas ni otras consecuencias como predictores; se evita fuga directa de informacion del desenlace.
- El umbral se selecciono con validaciones historicas, no con la prueba final; las clases pueden cambiar de prevalencia con los anios.
- SHAP y LIME describen al modelo, NO factores causales. El ejercicio what-if de P8 puede describir combinaciones no observables.
- Si se usa modo rapido (40 arboles), es una demostracion reproducible y NO equivale a la corrida completa con 300 arboles del docente.
'''
(SALIDA/'S07S08_resumen_resultados.md').write_text(resumen,encoding='utf-8')
print('\nARCHIVOS GUARDADOS EN',SALIDA.resolve(),flush=True)
print(resumen,flush=True)
