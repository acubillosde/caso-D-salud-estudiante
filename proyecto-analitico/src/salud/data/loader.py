"""Conexión a la bodega y lectura de `curated_salud.egresos_features`.

Dos roles, dos funciones, a propósito:

- `cargar_egresos` se conecta como `data_scientist_salud` y lee
  `curated_salud.egresos_features` -- SIN `nivel_socioeconomico` ni
  `seguro_medico` (excluidas por gobierno de datos, ver
  `infra-curso-mlops/infra/gobernanza-accesos.md`).
- `cargar_variables_sensibles_auditoria` se conecta como
  `data_steward_salud` (que sí tiene lectura completa de
  `staging_salud`) para obtener SOLO esas dos columnas, exclusivamente
  para la auditoría de equidad extendida del Sprint 2 -- nunca para
  features de entrada del modelo. Simula la aprobación puntual del
  Comité de Ética/Calidad que exige el procedimiento documentado en
  `gobernanza-accesos.md`.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

RUTA_ENV_DEFAULT = Path(__file__).resolve().parents[5] / "infra-curso-mlops" / "infra" / "docker" / ".env"


def _cargar_env(ruta_env: str | Path) -> None:
    if Path(ruta_env).exists():
        load_dotenv(ruta_env)


def construir_engine(config: dict[str, Any], ruta_env: str | Path = RUTA_ENV_DEFAULT) -> Engine:
    _cargar_env(ruta_env)
    wh = config["warehouse"]
    host = os.environ.get(wh["host_env"], wh["host_default"])
    port = os.environ.get(wh["port_env"], wh["port_default"])
    db = os.environ.get(wh["db_env"], wh["db_default"])
    password = os.environ.get(wh["password_env"])
    if not password:
        raise RuntimeError(
            f"No se encontró la variable de entorno {wh['password_env']}. "
            f"Revisa que {ruta_env} exista y la defina."
        )
    return create_engine(f"postgresql+psycopg2://{wh['usuario']}:{password}@{host}:{port}/{db}")


def construir_engine_steward(config: dict[str, Any], ruta_env: str | Path = RUTA_ENV_DEFAULT) -> Engine:
    _cargar_env(ruta_env)
    wh = config["warehouse"]
    ae = config["auditoria_equidad"]
    host = os.environ.get(wh["host_env"], wh["host_default"])
    port = os.environ.get(wh["port_env"], wh["port_default"])
    db = os.environ.get(wh["db_env"], wh["db_default"])
    password = os.environ.get(ae["password_env_steward"])
    if not password:
        raise RuntimeError(
            f"No se encontró la variable de entorno {ae['password_env_steward']} -- se necesita "
            "para la auditoría de equidad extendida (acceso aprobado, ver README)."
        )
    return create_engine(f"postgresql+psycopg2://{ae['usuario_steward']}:{password}@{host}:{port}/{db}")


def cargar_egresos(config: dict[str, Any], engine: Engine | None = None) -> pd.DataFrame:
    wh = config["warehouse"]
    engine = engine or construir_engine(config)
    tabla_completa = f"{wh['esquema']}.{wh['tabla']}"
    df = pd.read_sql(f"SELECT * FROM {tabla_completa}", engine)
    if df.empty:
        raise ValueError(
            f"{tabla_completa} está vacía. Revisa que el generador y el ETL de salud "
            "ya hayan corrido (ver README.md de este proyecto)."
        )
    return df


def cargar_variables_sensibles_auditoria(config: dict[str, Any], engine: Engine | None = None) -> pd.DataFrame:
    """Solo para `validation.checks.auditar_equidad_extendida` -- nunca para features."""
    ae = config["auditoria_equidad"]
    engine = engine or construir_engine_steward(config)
    columnas = ", ".join(ae["columnas_sensibles"])
    tabla_completa = f"{ae['esquema_staging']}.{ae['tabla_staging']}"
    return pd.read_sql(f"SELECT {columnas} FROM {tabla_completa}", engine)
