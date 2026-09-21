"""Chequeos de calidad -- cada uno mapeado a un requisito explícito de `caso.md`.

1. `verificar_sin_leakage` -- ninguna variable sensible o de
   identificación puede ser feature (Sprint 1/2).
2. `auditar_por_banda_edad_y_genero` -- "auditoría obligatoria (no
   opcional)" del Sprint 1: sensibilidad/especificidad por banda de edad
   y por género.
3. `auditar_equidad_extendida` -- Sprint 2: ¿el modelo reproduce la
   disparidad socioeconómica vía `tiene_seguimiento_ambulatorio_programado`,
   aun sin usar `nivel_socioeconomico` como feature? Requiere la
   conexión de auditoría aprobada (ver `data.loader.cargar_variables_sensibles_auditoria`).

TODO (estudiante): implementa las tres funciones de abajo. Corre
`pytest tests/test_validation.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import pandas as pd
from sklearn.metrics import recall_score

from salud.features.build_features import COLUMNAS_NO_FEATURE, columnas_features


def verificar_sin_leakage(columnas_modelo: list[str], config: dict[str, Any]) -> None:
    """Ninguna variable de `config["validacion"]["variables_excluidas"]` (ni de
    `COLUMNAS_NO_FEATURE`) debe aparecer en `columnas_modelo`."""
    # TODO: si la intersección entre las columnas prohibidas
    # (variables_excluidas de config + COLUMNAS_NO_FEATURE) y
    # set(columnas_modelo) no está vacía, levanta AssertionError.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def auditar_por_banda_edad_y_genero(
    df_con_prediccion: pd.DataFrame,
    columna_target: str,
    columna_prediccion: str,
    config: dict[str, Any],
) -> dict[str, Any]:
    """Recall (sensibilidad) por banda de edad y por género -- la tabla que
    el Comité de Ética exigió antes de cualquier aprobación (Sprint 1).

    Returns
    -------
    Diccionario con `recall_por_banda_edad`, `recall_por_genero`,
    `brecha_edad`, `brecha_genero`, `brecha_maxima_aceptable` y
    `brechas_aceptables` (bool).
    """
    # TODO: usa config["validacion"]["bandas_edad"]/"etiquetas_bandas_edad"
    # (pd.cut sobre "edad") y config["validacion"]["columna_sesgo_genero"]
    # para agrupar, calcula recall_score en cada grupo, y compara la
    # brecha (max - min) de cada eje contra
    # config["validacion"]["brecha_recall_maxima_aceptable"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def auditar_equidad_extendida(
    df_con_prediccion: pd.DataFrame,
    variables_sensibles: pd.DataFrame,
    columna_target: str,
    columna_score: str,
) -> dict[str, Any]:
    """Compara la tasa real de readmisión por `nivel_socioeconomico` contra el
    score promedio del modelo por ese mismo grupo -- responde si la
    disparidad persiste aunque la variable nunca entró como feature
    (Sprint 2, mecanismo vía `tiene_seguimiento_ambulatorio_programado`).

    `variables_sensibles` viene de una conexión aparte con acceso
    aprobado (ver `data.loader.cargar_variables_sensibles_auditoria`) --
    esta función solo debe usarlas para auditar, nunca agregarlas a un
    modelo.

    Returns
    -------
    Diccionario con `tasa_real_por_nivel_socioeconomico`,
    `score_promedio_por_nivel_socioeconomico` y `disparidad_persiste`
    (bool -- define tú mismo qué diferencia entre grupos consideras
    significativa y documenta por qué).
    """
    # TODO: une df_con_prediccion con variables_sensibles por paciente_id,
    # agrupa por nivel_socioeconomico, calcula la tasa real de
    # columna_target y el promedio de columna_score en cada grupo, y
    # decide si la disparidad entre grupos es significativa.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
