"""Pruebas de `salud.features.build_features`."""
from __future__ import annotations

import pytest

from salud.features.build_features import (
    COLUMNAS_NO_FEATURE,
    columnas_features,
    construir_matriz_features,
    feature_engineering,
)


def test_feature_engineering_codifica_genero(df_egresos_curated, config):
    procesado = feature_engineering(df_egresos_curated, config)
    assert set(procesado["genero_cod"].unique()) <= {0, 1}


def test_nivel_socioeconomico_no_esta_disponible(df_egresos_curated, config):
    """curated_salud.egresos_features no expone nivel_socioeconomico/seguro_medico
    -- el fixture ya simula esa exclusión (ver conftest.py)."""
    assert "nivel_socioeconomico" not in df_egresos_curated.columns
    assert "seguro_medico" not in df_egresos_curated.columns


def test_construir_matriz_features_sin_nulos(df_egresos_curated, config):
    X, y = construir_matriz_features(df_egresos_curated, config)
    assert X.isna().sum().sum() == 0
    assert len(X) == len(y)


def test_ninguna_columna_prohibida_es_feature(config):
    assert not (COLUMNAS_NO_FEATURE & set(columnas_features(config)))


def test_variables_excluidas_del_config_nunca_son_features(config):
    excluidas = set(config["validacion"]["variables_excluidas"])
    assert not (excluidas & set(columnas_features(config)))
