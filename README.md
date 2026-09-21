# Vitalis (caso-D-salud) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 3 — Gobernanza total (agregado sobre Nivel 2)

Se agregaron dos piezas de gobernanza continua:

- `src/salud/monitoring/drift.py` -- envuelve Evidently AI (`DataDriftPreset`). `curated_salud.egresos_features` no trae fecha, así que referencia y actual son una partición aleatoria 50/50 de la misma población (ver su docstring). `cli.py monitorear-drift` vuelve a estar disponible (estaba recortado en los niveles 1 y 2).
- `src/salud/monitoring/explicabilidad.py` -- reporte SHAP (`LinearExplainer` o `TreeExplainer` según la estrategia vigente) con factores globales, las "tres razones" de los casos de mayor riesgo -- **sin identificadores de paciente** -- y una sección sobre `tiene_seguimiento_ambulatorio_programado`, la variable que el caso identifica como posible proxy de disparidad socioeconómica: muestra cuánto pesa, mientras que medir la disparidad real sigue siendo trabajo de la auditoría de equidad extendida.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
