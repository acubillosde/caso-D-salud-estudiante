"""Entrenamiento de las dos estrategias del plan analítico técnico.

- **Estrategia A:** regresión logística -- baseline explicable (Sprint 1).
- **Estrategia C:** gradient boosting sobre el conjunto completo de
  variables clínicas, con la probabilidad de bajo riesgo usada para
  fijar el umbral de confianza de la vía automática (Sprint 2).

No hay "Estrategia B" en este caso -- a diferencia de banca, el plan
técnico de `caso.md` solo define A y C.

TODO (estudiante): implementa `evaluar` y `entrenar`. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

from salud.data.loader import cargar_egresos
from salud.features.build_features import construir_matriz_features

ESTRATEGIAS_VALIDAS = ("a", "c")


def entrenar_modelo_base(estrategia: str, X_train: pd.DataFrame, y_train: pd.Series, config: dict[str, Any]):
    """Instancia y ajusta el modelo de una estrategia sobre (X_train, y_train).

    - "a": LogisticRegression con los parámetros de `config["modelos"]["estrategia_a"]`.
    - "c": GradientBoostingClassifier con los parámetros de `config["modelos"]["estrategia_c"]`.

    Función pública (no solo un detalle interno de `entrenar`): `cli.py
    validar` también la usa para ajustar el modelo de referencia (Estrategia
    A) con el que audita sesgo por edad/género, sin duplicar esta lógica.
    """
    # TODO: instancia y ajusta LogisticRegression o GradientBoostingClassifier
    # según `estrategia`, con los parámetros de config["modelos"] correspondientes.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar(modelo, X: pd.DataFrame, y: pd.Series) -> dict[str, float]:
    """Debe devolver un diccionario con exactamente las claves `recall` y `roc_auc`."""
    # TODO: usa modelo.predict(X) y modelo.predict_proba(X) junto con
    # recall_score y roc_auc_score.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def entrenar(
    config: dict[str, Any],
    estrategia: str = "c",
    tracking_uri: str | None = None,
    registrar: bool = False,
    engine=None,
) -> dict[str, Any]:
    """Entrena una estrategia, la loguea en MLflow y opcionalmente la registra.

    Para la estrategia "c", además debe calcular y loguear
    `cobertura_via_automatica`: la fracción de casos de holdout cuya
    probabilidad de BAJO riesgo (1 - probabilidad de readmisión) supera
    `config["modelos"]["umbral_confianza_via_automatica"]`.

    Returns
    -------
    Diccionario con, al menos, `run_id`, `estrategia` y `metricas`.
    """
    if estrategia not in ESTRATEGIAS_VALIDAS:
        raise ValueError(f"Estrategia desconocida: {estrategia!r}. Usa una de {ESTRATEGIAS_VALIDAS}.")

    # TODO, en orden:
    # 1. Resuelve tracking_uri desde config si no se dio; configura mlflow
    #    (set_tracking_uri, set_experiment con config["modelos"]["experimento_mlflow"]).
    # 2. Carga los egresos, construye (X, y) con construir_matriz_features,
    #    y divide en train/test (25% test, estratificado, random_state=42).
    # 3. Dentro de un mlflow.start_run(): entrena con entrenar_modelo_base,
    #    evalúa con evaluar(), y loguea las métricas.
    # 4. Si estrategia == "c", calcula y loguea cobertura_via_automatica
    #    (ver docstring) y agrégala a `metricas`.
    # 5. Loguea el modelo con mlflow.sklearn.log_model (registered_model_name
    #    solo si `registrar`). Devuelve el resumen documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
