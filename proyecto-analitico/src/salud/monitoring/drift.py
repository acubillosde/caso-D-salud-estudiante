"""Wrapper de Evidently AI para el reporte de drift de `curated_salud.egresos_features`.

A diferencia de banca/fintech, `curated_salud.egresos_features` no trae
una columna de fecha (`fecha_alta` vive solo en `staging_salud`, fuera
del alcance de `data_scientist_salud` -- ver `gobernanza-accesos.md`) ni
el caso define periodos explícitos para comparar. Por eso la "referencia"
y el "actual" aquí deben ser una partición aleatoria de la misma
población (50/50, semilla fija) -- útil para vigilar drift respecto a
una distribución de referencia congelada (ej. la que entrenó el modelo
vigente) una vez que existan egresos nuevos, no para diagnosticar un
shock temporal como en banca.

TODO (estudiante): implementa las cuatro funciones de abajo.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
from evidently.metric_preset import DataDriftPreset
from evidently.report import Report

from salud.features.build_features import columnas_features, feature_engineering


def particionar_referencia_actual(df: pd.DataFrame, semilla: int = 42) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Partición aleatoria 50/50 con semilla fija (reproducible)."""
    # TODO: usa df.sample(frac=0.5, random_state=semilla) para la
    # referencia, y el resto (df.drop(...)) para el actual.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def generar_reporte_drift(
    df_referencia: pd.DataFrame, df_actual: pd.DataFrame, config: dict[str, Any]
) -> Report:
    """Corre `DataDriftPreset` de Evidently sobre las columnas de features del modelo."""
    # TODO: aplica feature_engineering a ambos DataFrames, construye un
    # Report(metrics=[DataDriftPreset()]) y córrelo limitado a las
    # columnas de columnas_features(config).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar_drift(df_referencia: pd.DataFrame, df_actual: pd.DataFrame, config: dict[str, Any]) -> dict[str, Any]:
    """Corre el reporte y lo reduce a lo que el pipeline necesita para decidir.

    Returns
    -------
    Diccionario con `share_of_drifted_columns`, `dataset_drift_detectado`,
    `umbral`, `alerta_disparada` (bool) y `reporte`.
    """
    # TODO: llama generar_reporte_drift, extrae "DatasetDriftMetric" de
    # reporte.as_dict()["metrics"], y compara contra
    # config["monitoreo"]["drift_share_umbral"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def guardar_reporte_html(reporte: Report, ruta_salida: str | Path) -> Path:
    """Guarda el reporte como HTML."""
    # TODO: crea el directorio padre si no existe, guarda con
    # reporte.save_html(...), y devuelve la ruta como Path.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
