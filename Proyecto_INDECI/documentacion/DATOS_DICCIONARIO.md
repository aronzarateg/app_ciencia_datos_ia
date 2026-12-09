# Fuente oficial y diccionario de datos INDECI/SINPAD

Fuente: [Emergencias y daños a nivel nacional por departamento](https://www.datosabiertos.gob.pe/dataset/emergencias-y-da%C3%B1os-nivel-nacional-por-departamento).

La ficha oficial informa cuatro recursos: metadatos de emergencias, **Diccionario de Datos de Emergencias.xlsx**, **Dataset de Emergencias y Evaluación de Daños - SINPAD-2003-2025.csv**, y un conjunto posterior de 2026. El estudio utiliza **solo 2003–2025**.

## Cómo reproducir la obtención

1. Abrir la ficha del conjunto de datos oficial.
2. Descargar el recurso CSV histórico 2003–2025 y el diccionario XLSX.
3. Guardar una copia intacta del CSV en `datos/00_original/` y registrar fecha, nombre y hash.
4. Ejecutar en orden los scripts del repositorio (`scripts/`) para las versiones derivadas y resultados.
5. Evitar subir duplicados de grandes archivos de datos si la licencia, peso o restricciones del repositorio lo desaconsejan: documentar la descarga oficial en lugar de inventar un archivo nuevo.

La licencia declarada por la plataforma para el conjunto oficial es **Open Data Commons Attribution**. El diccionario debe consultarse para verificar las categorías de peligro y el significado del valor cero en `DAMNIFICADOS`; este trabajo reconoce la limitación si la auditoría no está concluida.
