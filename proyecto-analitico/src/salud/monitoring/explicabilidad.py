"""Reporte de explicabilidad (SHAP) del modelo de riesgo de readmisión.

En este caso la explicabilidad no es un extra: el modelo "ayuda a
decidir, no decide solo" (Acto I), y el Comité de Ética exige poder ver
qué pesa en la priorización. Este módulo genera un reporte Markdown con:

1. Los factores globales que más pesan en el riesgo estimado.
2. Las "tres razones" de los casos de mayor riesgo -- sin
   identificadores de paciente: el reporte circula fuera del equipo
   clínico, y `paciente_id` no aporta a la explicación.
3. La posición de `tiene_seguimiento_ambulatorio_programado` en el
   ranking de importancia: es la variable que el caso identifica como
   posible proxy de la disparidad socioeconómica (Sprint 2). Este
   reporte solo muestra **cuánto pesa**; medir si hay disparidad real es
   trabajo de `validation.checks.auditar_equidad_extendida`.

Funciona con la Estrategia A (`LogisticRegression`, vía
`shap.LinearExplainer`) y con la C (`GradientBoostingClassifier`, vía
`shap.TreeExplainer`), sin importar cuál esté vigente.

Se conecta con `monitoring.drift`: ese módulo responde "¿cambió la
población de egresos?", este responde "¿por qué el modelo vigente
prioriza como prioriza?".
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import shap
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

from salud.data.loader import cargar_egresos
from salud.features.build_features import columnas_features, construir_matriz_features

RUTA_REPORTES = Path(__file__).resolve().parent.parent.parent.parent / "reportes"

VARIABLE_PROXY_EQUIDAD = "tiene_seguimiento_ambulatorio_programado"

NOMBRES_LEGIBLES = {
    "genero_cod": "Género",
    "edad": "Edad",
    "dias_hospitalizacion": "Días de hospitalización",
    "diabetes": "Diabetes",
    "hipertension": "Hipertensión",
    "enfermedad_renal_cronica": "Enfermedad renal crónica",
    "enfermedad_cardiaca": "Enfermedad cardiaca",
    "num_diagnosticos": "Número de diagnósticos",
    "num_medicamentos": "Número de medicamentos",
    "num_visitas_urgencias_12m": "Visitas a urgencias (12 meses)",
    "num_hospitalizaciones_previas_12m": "Hospitalizaciones previas (12 meses)",
    "tiene_cuidador_identificado": "Tiene cuidador identificado",
    "tiene_seguimiento_ambulatorio_programado": "Tiene seguimiento ambulatorio programado",
}


def _construir_explainer(modelo, X_background: pd.DataFrame):
    """Devuelve el explainer de SHAP adecuado según el tipo de modelo.

    `LogisticRegression` -> `shap.LinearExplainer(modelo, X_background)`.
    Cualquier otro modelo (ej. `GradientBoostingClassifier`) ->
    `shap.TreeExplainer(modelo)`.
    """
    # TODO: implementa el if/else documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def _top_features_individuales(
    shap_row: np.ndarray, features: list[str], n: int = 3
) -> list[tuple[str, float]]:
    """Devuelve las `n` features con mayor |valor SHAP| de una fila, como (nombre, valor).

    Usa `np.argsort(-np.abs(shap_row))[:n]` para el orden.
    """
    # TODO: implementa según lo documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def generar_reporte(
    modelo,
    version_modelo: str,
    config: dict[str, Any],
    n_muestra: int = 200,
    n_casos_individuales: int = 3,
) -> Path:
    """Genera el reporte de explicabilidad en Markdown y lo guarda en `reportes/`.

    Explica la partición de prueba de `models.train.entrenar` (misma
    semilla y estratificación): egresos que el modelo no vio al entrenar.

    Pasos:
    1. `cargar_egresos(config)` + `construir_matriz_features(df, config)`;
       reproduce `train_test_split(X, y, test_size=0.25, random_state=42,
       stratify=y)` y quédate con `X_test`. Nombres de columnas con
       `columnas_features(config)`.
    2. Toma una muestra de `X_test` (`n_muestra`, `random_state=42`),
       construye el explainer con `_construir_explainer` y calcula los
       valores SHAP.
    3. Si `shap_values.values` tiene 3 dimensiones (muestras, features,
       clases), quédate con la clase positiva (índice 1).
    4. Importancia global: media de `|valores|` por columna, descendente
       (guarda el ranking COMPLETO; el reporte muestra el top 5).
    5. `proba_riesgo = modelo.predict_proba(muestra)[:, 1]`; toma los
       `n_casos_individuales` con mayor riesgo.
    6. Arma el Markdown con tres secciones: "Factores globales",
       "Casos de mayor riesgo -- tres razones por caso" (SIN
       identificadores de paciente: usa el índice de la muestra) y
       "Variable proxy de equidad": la posición de
       `VARIABLE_PROXY_EQUIDAD` en el ranking completo y su peso
       promedio |SHAP|, aclarando que solo muestra cuánto pesa y que la
       disparidad real la mide `validation.checks.auditar_equidad_extendida`.
    7. Guarda en `RUTA_REPORTES / f"reporte_explicabilidad_{fecha}.md"`
       (fecha UTC `%Y-%m-%d`; crea `RUTA_REPORTES` si no existe) y
       devuelve la ruta.

    Returns
    -------
    La ruta (`Path`) del archivo Markdown generado.
    """
    # TODO: implementa los 7 pasos documentados arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
