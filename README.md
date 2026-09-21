# Vitalis (caso-D-salud) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 1 — Semi-automatizado (agregado sobre Nivel 0)

La lógica se migró a un paquete modular (`proyecto-analitico/src/salud/{features,models,validation}/`), instalable e importable. `models/train.py` ya registra cada corrida en MLflow (`cli.py entrenar --registrar`) -- eso viene incluido en el proyecto analítico. Lo genuinamente nuevo en este nivel es **DVC**: `nivel1-versionado-dvc.ipynb` versiona el dataset de egresos con el mismo comando que usarías en la raíz de este repo.

**Versionar es una decisión de gobernanza:** si el Comité de Ética pregunta con qué datos y qué variables se entrenó el modelo que hoy prioriza el seguimiento post-alta, un experimento trackeado y un dataset versionado pueden responder. Además, el proyecto lee de `curated_salud.egresos_features`, que ya no expone `nivel_socioeconomico` ni `seguro_medico` al rol de ciencia de datos -- el control que en el Nivel 0 dependía de la buena voluntad de quien escribía el notebook.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
