"""Pruebas de `salud.validation.checks`."""
from __future__ import annotations

import numpy as np
import pytest

from salud.features.build_features import columnas_features
from salud.validation.checks import (
    auditar_equidad_extendida,
    auditar_por_banda_edad_y_genero,
    verificar_sin_leakage,
)


def test_verificar_sin_leakage_pasa_con_columnas_correctas(config):
    verificar_sin_leakage(columnas_features(config), config)  # no debe lanzar


@pytest.mark.parametrize("colada", ["nivel_socioeconomico", "seguro_medico", "paciente_id", "readmision_30_dias"])
def test_verificar_sin_leakage_falla_por_variable_prohibida(colada, config):
    with pytest.raises(AssertionError, match="VIOLACIÓN"):
        verificar_sin_leakage(columnas_features(config) + [colada], config)


def test_auditar_por_banda_edad_y_genero_detecta_brecha(df_egresos_curated, config):
    df = df_egresos_curated.copy()
    # "modelo" de prueba: solo detecta bien en menores de 40.
    df["prediccion"] = np.where(df["edad"] < 40, df["readmision_30_dias"], 0)

    resultado = auditar_por_banda_edad_y_genero(df, "readmision_30_dias", "prediccion", config)
    assert resultado["brecha_edad"] > 0
    assert not resultado["brechas_aceptables"]


def test_auditar_equidad_extendida_detecta_disparidad(df_egresos_curated, df_variables_sensibles, config):
    df = df_egresos_curated.copy()
    # score correlacionado con tiene_seguimiento (el mecanismo del caso) --
    # debe verse reflejado indirectamente por nivel_socioeconomico.
    df["score_predicho"] = 0.5 - 0.3 * df["tiene_seguimiento_ambulatorio_programado"]

    resultado = auditar_equidad_extendida(
        df, df_variables_sensibles, "readmision_30_dias", "score_predicho"
    )
    assert resultado["disparidad_persiste"]
    assert "bajo" in resultado["score_promedio_por_nivel_socioeconomico"].index
