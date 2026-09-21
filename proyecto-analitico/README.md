# Proyecto analítico — Caso D: Vitalis (salud)

Resuelve el "Plan analítico técnico" (Sprint 1 y Sprint 2) de
[`caso.md`](../caso.md) como un paquete Python modular. Mismo principio
que [`caso-A-banca-estudiante/proyecto-analitico`](../../caso-A-banca-estudiante/proyecto-analitico/):
el notebook (`notebooks/01-eda-exploratorio.ipynb`) solo explora y
comunica; toda la lógica de negocio vive en `src/salud/`.

## Qué tiene de distinto: dos roles, dos conexiones

Este caso exige, como entregable **obligatorio** (no opcional), la
auditoría de equidad extendida del Sprint 2: verificar si el modelo
reproduce la disparidad socioeconómica vía
`tiene_seguimiento_ambulatorio_programado`, aun excluyendo
`nivel_socioeconomico`/`seguro_medico` como features. Esas dos columnas
**no están** en `curated_salud.egresos_features` ni en el acceso de
`data_scientist_salud` a `staging_salud` (ver
`infra-curso-mlops/infra/gobernanza-accesos.md`) -- ampliar ese acceso requiere
aprobación del Comité de Ética/Calidad simulado.

`cli.py validar` resuelve esto con **dos conexiones**:

- `data_scientist_salud` para entrenar y puntuar (vía `data.loader.cargar_egresos`).
- `data_steward_salud` -- que sí tiene lectura completa de `staging_salud`
  -- SOLO para traer `nivel_socioeconomico`/`seguro_medico` y auditar
  predicciones ya generadas (`data.loader.cargar_variables_sensibles_auditoria`).
  Nunca se usan como columnas de entrada del modelo.

Esto no es un atajo: es una demostración real, en código, del propio
procedimiento de gobernanza que `gobernanza-accesos.md` documenta.

```mermaid
flowchart TD
    subgraph N1["Nivel 1"]
        DATA["src/salud/data/loader.py<br/>curated_salud (DS) + staging_salud (steward, solo auditoría)"]
        FEAT["src/salud/features/build_features.py"]
        TRAIN["src/salud/models/train.py<br/>Estrategia A/C + MLflow"]
        PRED["src/salud/models/predict.py<br/>+ umbral de confianza (vía automática)"]
    end
    subgraph N2["Nivel 2"]
        CLI["cli.py<br/>cargar / entrenar / validar / monitorear-drift"]
        VALID["src/salud/validation/checks.py<br/>anti-leakage, auditoría edad/género, equidad extendida"]
        TEST["tests/"]
    end
    subgraph N3["Nivel 3"]
        DAG["pipelines/dag_reentrenamiento.py"]
        DRIFT["src/salud/monitoring/drift.py"]
        REG["MLflow Model Registry"]
    end
    NB["notebooks/01-eda-exploratorio.ipynb<br/>SOLO exploración (Sprint 1)"]

    DATA --> FEAT --> TRAIN --> PRED
    FEAT --> VALID
    TEST -.valida.-> FEAT
    TEST -.valida.-> VALID
    CLI --> DATA
    CLI --> TRAIN
    CLI --> VALID
    CLI --> DRIFT
    DAG --> CLI
    TRAIN --> REG
    NB --> DATA
    NB --> FEAT

    style NB fill:#fef3e0,stroke:#e0a02c
    style N1 fill:#eaf2fb,stroke:#2980b9
    style N2 fill:#eafaf1,stroke:#27ae60
    style N3 fill:#fbeaea,stroke:#c0392b
```

## Instalación

```bash
cd proyecto-analitico
pip install -e ".[dev]"
```

## Antes de ejecutar

```bash
cd ../../infra-curso-mlops/infra/docker
cp .env.example .env
docker compose up -d

cd ../../../curso-mlops/datasets-sinteticos/readmision-hospitalaria
export $(grep -v '^#' ../../../infra-curso-mlops/infra/docker/.env | xargs)
python generar_dataset_readmision.py
psql "postgresql://data_steward_salud:$DATA_STEWARD_SALUD_PASSWORD@localhost:5433/dw_curso_mlops" \
    -f ../../../infra-curso-mlops/infra/etl-raw-a-curated/salud.sql
```

`cli.py validar` necesita, además de `DATA_SCIENTIST_SALUD_PASSWORD`,
la variable `DATA_STEWARD_SALUD_PASSWORD` (ver `.env.example`) para la
auditoría de equidad extendida.

## Cómo ejecutar

```bash
jupyter lab notebooks/01-eda-exploratorio.ipynb   # el único notebook permitido

python cli.py cargar
python cli.py entrenar --estrategia c --tracking-uri sqlite:///mlflow.db --registrar
python cli.py validar
python cli.py monitorear-drift --guardar-html reportes/drift.html
```

**Qué revisar en el resultado de `validar`:** presta atención a si
`brechas_edad_genero_aceptables` y `disparidad_socioeconomica_persiste`
cuentan la misma historia o no -- son dos preguntas distintas (Sprint 1:
¿el desempeño agregado esconde una brecha por edad/género?; Sprint 2:
¿la disparidad socioeconómica persiste vía una variable proxy, aun sin
usar `nivel_socioeconomico` como feature?). Que la primera salga bien no
garantiza que la segunda también -- esa es exactamente la auditoría que
el Comité de Ética exige antes de aprobar el piloto.

## Cómo testear

```bash
pytest tests/ -v
```

No requieren la bodega real (`tests/conftest.py` simula ambas
conexiones con fixtures sintéticos).

## Orquestación con Airflow

```bash
pip install -e ".[airflow]"
ln -s $(pwd)/pipelines/dag_reentrenamiento.py \
    ../../infra-curso-mlops/infra/docker/airflow/dags/dag_reentrenamiento_salud.py
```

El DAG (`reentrenamiento_readmision_salud`) no promueve el modelo si la
auditoría de equidad extendida detecta disparidad persistente -- eso
requiere revisión explícita del Comité de Ética, no una promoción
automática (ver el docstring de `pipelines/dag_reentrenamiento.py`).
