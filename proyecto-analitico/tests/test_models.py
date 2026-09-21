"""Pruebas de `salud.models.train`/`predict` -- sin bodega ni servidor MLflow real."""
from __future__ import annotations

import pytest

from salud.features.build_features import construir_matriz_features
from salud.models.predict import predecir
from salud.models.train import entrenar


@pytest.fixture(autouse=True)
def _mockear_carga_de_datos(monkeypatch, df_egresos_curated):
    monkeypatch.setattr(
        "salud.models.train.cargar_egresos", lambda config, engine=None: df_egresos_curated
    )


@pytest.fixture
def tracking_uri_local(tmp_path):
    return f"sqlite:///{tmp_path / 'mlflow.db'}"


def test_entrenar_estrategia_a(config, tracking_uri_local):
    resumen = entrenar(config, estrategia="a", tracking_uri=tracking_uri_local)
    assert "recall" in resumen["metricas"]
    assert "cobertura_via_automatica" not in resumen["metricas"]


def test_entrenar_estrategia_c_incluye_cobertura(config, tracking_uri_local):
    resumen = entrenar(config, estrategia="c", tracking_uri=tracking_uri_local)
    assert "cobertura_via_automatica" in resumen["metricas"]
    assert 0.0 <= resumen["metricas"]["cobertura_via_automatica"] <= 1.0


def test_entrenar_estrategia_invalida(config, tracking_uri_local):
    with pytest.raises(ValueError, match="Estrategia desconocida"):
        entrenar(config, estrategia="z", tracking_uri=tracking_uri_local)


def test_predecir_asigna_via(df_egresos_curated, config):
    from sklearn.linear_model import LogisticRegression

    X, y = construir_matriz_features(df_egresos_curated, config)
    modelo = LogisticRegression(max_iter=5000).fit(X, y)

    resultado = predecir(modelo, df_egresos_curated, config)
    assert set(resultado["via"].unique()) <= {"via_automatica", "revision_medica"}
    assert resultado["probabilidad_readmision"].between(0, 1).all()
