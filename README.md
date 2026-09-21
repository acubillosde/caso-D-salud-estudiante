# Vitalis (caso-D-salud) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 0 — Manual

Este es el **Nivel 0** del modelo de madurez de MLOps. Todo vive en un solo notebook: `proyecto-analitico/notebooks/00-analisis-manual.ipynb` entrena una regresión logística de riesgo de readmisión, la "despliega" guardando un `.pkl`, y muestra dos cosas incómodas: la `accuracy` del modelo es idéntica a la de un modelo trivial que predice "nadie se readmite", y la auditoría por nivel socioeconómico solo es posible porque el CSV trae columnas sensibles a las que -- en un flujo manual -- nada restringe el acceso. Sin tracking, sin versionado, sin controles, deliberadamente.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
