"""DAG de Airflow: data -> features -> train -> validate -> registrar en MLflow.

Mismo principio que los DAGs de banca/fintech: cada tarea debe llamar a
una función de `cli.py`, sin lógica propia.

TODO (estudiante): completa el cuerpo de cada `@task` (la estructura del
DAG -- tasks, dependencias, decoradores -- ya está armada, no la
cambies). Antes de esto, `src/salud/` debe estar completamente
implementado y sus tests deben pasar.
Montaje en el contenedor: el `docker-compose.yml` de `infra-curso-mlops` monta este repositorio en `/opt/airflow/casos/<caso>` (la variante `estudiante`/`solucion` se elige con `CASO_VARIANTE` en su `.env`). Este repo debe estar en la rama `nivel-2-cicd` o posterior.
"""
from __future__ import annotations

import sys
from datetime import datetime

from airflow.decorators import dag, task

RUTA_PROYECTO_EN_CONTENEDOR = "/opt/airflow/casos/caso-D-salud/proyecto-analitico"
if RUTA_PROYECTO_EN_CONTENEDOR not in sys.path:
    sys.path.insert(0, RUTA_PROYECTO_EN_CONTENEDOR)

TRACKING_URI = "http://mlflow:5000"
ESTRATEGIA = "c"


@dag(
    dag_id="reentrenamiento_readmision_salud",
    description=(
        "Nivel 2/3: entrena la Estrategia C, corre la auditoría por edad/género y la "
        "auditoría de equidad extendida, y solo registra el modelo si ambas son "
        "aceptables. Cada tarea llama a la misma función que cli.py expone para uso manual."
    ),
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["caso-D-salud", "proyecto-analitico"],
)
def reentrenamiento_readmision_salud():

    @task
    def validar_datos_disponibles() -> str:
        """Reusa `cli.cargar`."""
        # TODO: importa cargar (cli) y llámalo; devuelve "OK".
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def entrenar_challenger(_: str) -> dict:
        """Reusa `cli.entrenar` sin `--registrar`."""
        # TODO: importa entrenar (cli) y llámalo con ESTRATEGIA,
        # TRACKING_URI y registrar=False.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def validar_modelo(_: dict) -> dict:
        """Reusa `cli.validar`."""
        # TODO: importa validar (cli) y llámalo.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def registrar_si_pasa_validacion(resultado_challenger: dict, resultado_validacion: dict) -> str:
        """Solo si `resultado_validacion` tiene brechas de edad/género aceptables
        Y la disparidad socioeconómica NO persiste, vuelve a entrenar con
        `--registrar`. Si la disparidad persiste, el mensaje debe indicar
        que requiere revisión del Comité de Ética -- no debe promoverse
        automáticamente."""
        # TODO: revisa las claves de resultado_validacion que devuelve
        # cli.validar (brechas_edad_genero_aceptables,
        # disparidad_socioeconomica_persiste). Si alguna condición falla,
        # devuelve un mensaje "NO PROMOVIDO" con la razón; si ambas pasan,
        # vuelve a llamar cli.entrenar con registrar=True y devuelve un
        # mensaje "PROMOVIDO" con el run_id.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    datos_ok = validar_datos_disponibles()
    resultado_challenger = entrenar_challenger(datos_ok)
    resultado_validacion = validar_modelo(resultado_challenger)
    registrar_si_pasa_validacion(resultado_challenger, resultado_validacion)


reentrenamiento_readmision_salud()
