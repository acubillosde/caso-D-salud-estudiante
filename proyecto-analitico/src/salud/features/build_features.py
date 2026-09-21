"""Feature engineering de `curated_salud.egresos_features`.

Única definición de `feature_engineering`/`construir_matriz_features`
del proyecto -- la usan `models.train`, `models.predict`,
`validation.checks` y el notebook de EDA.

TODO (estudiante): implementa las tres funciones de abajo siguiendo el
Sprint 1 de `caso.md` ("comorbilidades, num_hospitalizaciones_previas_12m,
num_visitas_urgencias_12m, tiene_seguimiento_ambulatorio_programado;
excluir nivel_socioeconomico y seguro_medico como features directas") y
`config/config.yaml`. Corre `pytest tests/test_features.py -v` para
autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import pandas as pd

TARGET = "readmision_30_dias"

COLUMNAS_NO_FEATURE = {"paciente_id", TARGET}


def feature_engineering(data: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Codifica `genero`. `nivel_socioeconomico`/`seguro_medico` ni siquiera
    llegan hasta aquí -- `curated_salud.egresos_features` no las expone.
    """
    # TODO: usa config["features"]["columnas_categoricas"]["genero"] para
    # mapear la columna genero a genero_cod.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def columnas_features(config: dict[str, Any]) -> list[str]:
    """genero_cod + variables clínicas de config.yaml -- ver Sprint 1 de caso.md."""
    # TODO: combina "genero_cod" con la lista de
    # config["features"]["variables_clinicas"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def construir_matriz_features(
    data: pd.DataFrame, config: dict[str, Any]
) -> tuple[pd.DataFrame, pd.Series]:
    """Devuelve (X, y) a partir del dataset curado.

    Debe fallar con `ValueError` si, después de `feature_engineering`,
    alguna columna de `columnas_features` tiene valores nulos.
    """
    # TODO: llama feature_engineering, verifica nulos en las columnas de
    # columnas_features (ValueError si los hay), y devuelve (X, y) -- y
    # vacía si TARGET no está en `data`.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
