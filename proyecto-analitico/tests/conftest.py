"""Fixtures compartidas: config real + un DataFrame sintético con la forma
exacta de `curated_salud.egresos_features` (+ variables sensibles de staging aparte)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from salud.config import cargar_config


@pytest.fixture
def config():
    return cargar_config()


@pytest.fixture
def df_egresos() -> pd.DataFrame:
    rng = np.random.default_rng(11)
    n = 2000
    edad = rng.integers(18, 95, n)
    genero = rng.choice(["F", "M"], n)
    nivel_socio = rng.choice(["bajo", "medio", "alto"], n, p=[0.3, 0.5, 0.2])

    # El mecanismo de disparidad del caso: nivel socioeconómico bajo
    # correlaciona con menos seguimiento ambulatorio, que a su vez
    # correlaciona con más readmisión -- para que la auditoría extendida
    # tenga algo real que detectar.
    tiene_seguimiento = rng.binomial(1, np.where(nivel_socio == "bajo", 0.3, 0.7))
    prob_readmision = 0.15 + 0.1 * (1 - tiene_seguimiento) + 0.05 * (edad > 75)
    readmision = rng.binomial(1, np.clip(prob_readmision, 0, 0.9))

    df = pd.DataFrame(
        {
            "paciente_id": [f"PAC-{i:05d}" for i in range(n)],
            "edad": edad,
            "genero": genero,
            "tipo_admision": rng.choice(["urgencia", "programada"], n),
            "especialidad_tratante": rng.choice(["medicina_interna", "cardiologia", "cirugia"], n),
            "num_diagnosticos": rng.integers(1, 10, n),
            "diabetes": rng.binomial(1, 0.3, n),
            "hipertension": rng.binomial(1, 0.4, n),
            "enfermedad_renal_cronica": rng.binomial(1, 0.15, n),
            "enfermedad_cardiaca": rng.binomial(1, 0.2, n),
            "num_medicamentos": rng.integers(0, 15, n),
            "num_visitas_urgencias_12m": rng.integers(0, 8, n),
            "num_hospitalizaciones_previas_12m": rng.integers(0, 5, n),
            "tiene_cuidador_identificado": rng.binomial(1, 0.6, n),
            "tiene_seguimiento_ambulatorio_programado": tiene_seguimiento,
            "dias_hospitalizacion": rng.integers(1, 20, n),
            "readmision_30_dias": readmision,
            # Solo para el fixture de auditoría -- no viven en curated_salud real.
            "nivel_socioeconomico": nivel_socio,
            "seguro_medico": rng.choice(["publico", "privado"], n),
        }
    )
    return df


@pytest.fixture
def df_variables_sensibles(df_egresos) -> pd.DataFrame:
    """Simula lo que devolvería `cargar_variables_sensibles_auditoria` (steward)."""
    return df_egresos[["paciente_id", "nivel_socioeconomico", "seguro_medico"]].copy()


@pytest.fixture
def df_egresos_curated(df_egresos) -> pd.DataFrame:
    """Simula lo que devolvería `cargar_egresos` (data_scientist) -- SIN las
    columnas sensibles, tal como las excluye `curated_salud.egresos_features`."""
    return df_egresos.drop(columns=["nivel_socioeconomico", "seguro_medico"])
