"""Inferencia: puntúa egresos nuevos y aplica el umbral de confianza (vía automática vs. revisión médica).

TODO (estudiante): implementa `cargar_modelo` y `predecir`. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow.sklearn
import pandas as pd

from salud.features.build_features import construir_matriz_features


def cargar_modelo(nombre_registro: str, alias_o_version: str = "campeon", tracking_uri: str | None = None):
    """Carga un modelo del MLflow Model Registry por alias o versión."""
    # TODO: si se da tracking_uri, configúralo; construye la URI correcta
    # según si alias_o_version es un número o un texto, y cárgala con
    # mlflow.sklearn.load_model.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def predecir(modelo, data: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Puntúa y marca cada caso como `via_automatica` o `revision_medica`
    según el umbral de confianza de `config.yaml` (Sprint 2, Estrategia C).

    Returns
    -------
    DataFrame con `paciente_id`, `probabilidad_readmision` y `via`
    (`"via_automatica"` o `"revision_medica"`).
    """
    # TODO: construye X con construir_matriz_features, calcula la
    # probabilidad de readmisión y de bajo riesgo (1 - esa probabilidad),
    # compara contra config["modelos"]["umbral_confianza_via_automatica"]
    # para asignar la vía, y arma el DataFrame de salida.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
