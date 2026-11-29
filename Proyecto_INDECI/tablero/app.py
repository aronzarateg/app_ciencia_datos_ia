# -*- coding: utf-8 -*-
"""Tablero educativo de Random Forest con INDECI, sin reentrenamiento en la web.
Esta aplicacion NO es un sistema de alerta ni herramienta de decisiones operativas.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import joblib
import streamlit as st
import plotly.express as px
from sklearn.metrics import roc_auc_score, confusion_matrix
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title='INDECI | Explorador de Random Forest',layout='wide',page_icon='📊')
@st.cache_resource
def modelo_y_meta():
 modelo=joblib.load(ROOT/'modelo_RF40_INDECI.joblib')
 meta=json.loads((ROOT/'metadatos_modelo.json').read_text(encoding='utf-8'))
 return modelo,meta
@st.cache_data
def datos():
 p=pd.read_csv(ROOT/'probabilidades_prueba_anonimas.csv')
 r=pd.read_csv(ROOT/'U3_rendimiento_por_region_RF.csv')
 s=pd.read_csv(ROOT/'U3_importancia_SHAP_25.csv')
 return p,r,s
modelo,meta=modelo_y_meta();prob,region,shap=datos()
st.title('INDECI 2003–2025 | Explorador de Random Forest')
st.caption('Demostración académica retrospectiva: 40 árboles, desarrollo 2003–2022 y prueba independiente 2023–2025. No usar para alertas ni asignación de recursos.')
with st.expander('Metodología y precauciones',expanded=True):
 st.write('El modelo usa cinco predictores: peligro, departamento, región natural, mes y año. Un registro representa un reporte distrital, no necesariamente una emergencia independiente.')
 st.write('Umbral preseleccionado en validación histórica mediante F2: **0,06**. Mover el umbral aquí es exploratorio y NO equivale a revalidarlo ni autoriza cambiar la cifra del artículo.')
 st.write('SHAP global es aproximado y procede de solo 25 registros de prueba; el AUC por regiones es exploratorio.')
prob['real']=prob['real'].astype(int)
AUC=roc_auc_score(prob['real'],prob['probabilidad'])
umbral=st.slider('Umbral exploratorio de clasificación',0.01,0.99,float(meta['umbral']),0.01)
pred=(prob['probabilidad'].to_numpy()>=umbral).astype(int)
vn,fp,fn,vp=confusion_matrix(prob['real'],pred,labels=[0,1]).ravel()
cols=st.columns(5)
cols[0].metric('AUC-ROC en prueba',f'{AUC:.3f}')
cols[1].metric('Sensibilidad',f'{vp/(vp+fn):.1%}')
cols[2].metric('Especificidad',f'{vn/(vn+fp):.1%}')
cols[3].metric('Falsos negativos',f'{fn:,}')
cols[4].metric('Falsas alarmas',f'{fp:,}')
cm=pd.DataFrame([[vn,fp],[fn,vp]],index=['Sin damnificados (real)','Con damnificados (real)'],columns=['Predice no','Predice sí'])
st.subheader('Matriz de confusión');st.dataframe(cm,width='stretch')
st.subheader('Evaluación por región natural (umbral validado 0,06)')
st.dataframe(region[['REGIÓN NATURAL','n','positivos','AUC','sensibilidad','especificidad']].round(3),width='stretch')
fig=px.bar(region,x='REGIÓN NATURAL',y='AUC',title='AUC por región: evidencia exploratoria',range_y=[0.45,0.8],labels={'AUC':'AUC-ROC'})
st.plotly_chart(fig,width='stretch')
st.subheader('Importancia global aproximada (25 registros)')
fig2=px.bar(shap.head(10).iloc[::-1],y='variable_codificada',x='SHAP_abs_medio',orientation='h',
            labels={'SHAP_abs_medio':'SHAP absoluto medio','variable_codificada':'Variable codificada'},
            title='Contribución absoluta SHAP, muestra limitada')
st.plotly_chart(fig2,width='stretch')
st.subheader('Explorar un registro hipotético')
st.caption('Esta sección ilustra el comportamiento del modelo ante una combinación hipotética; no describe un riesgo causal ni una emergencia futura.')
catinfo=json.loads((ROOT/'categorias_modelo.json').read_text(encoding='utf-8'))
with st.form('caso'):
 c1,c2=st.columns(2)
 peligro=c1.selectbox('Peligro',catinfo['PELIGRO'],index=catinfo['PELIGRO'].index('LLUVIA INTENSA') if 'LLUVIA INTENSA' in catinfo['PELIGRO'] else 0)
 depto=c2.selectbox('Departamento',catinfo['DPTO.'])
 region_e=c1.selectbox('Región natural',catinfo['REGIÓN NATURAL'])
 mes=c2.selectbox('Mes',catinfo['MES'])
 anio=st.number_input('Año del registro (demostración)',min_value=2003,max_value=2025,value=2025,step=1)
 ver=st.form_submit_button('Calcular probabilidad ilustrativa')
if ver:
 fila=pd.DataFrame([{'PELIGRO':peligro,'DPTO.':depto,'REGIÓN NATURAL':region_e,'MES':mes,'AÑO':anio}])
 p=float(modelo.predict_proba(fila)[0,1])
 st.metric('Probabilidad estimada de registro con damnificados',f'{p:.1%}')
 st.write(f'Con el umbral de validación 0,06, la clasificación sería: **{"Sí" if p>=0.06 else "No"}**.')
 st.warning('Algunas combinaciones de ubicación y región podrían ser inconsistentes; no interpretes esta prueba como pronóstico operativo.')
st.caption('Fuente: INDECI/SINPAD. Modelo de demostración independiente del LightGBM seleccionado en la comparación de la Unidad II.')
