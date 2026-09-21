"""CLI del proyecto analítico del Caso D -- el mismo punto de entrada que usa el DAG.

Uso:
    pip install -e .
    python cli.py cargar
    python cli.py entrenar --estrategia c --registrar
    python cli.py validar
    python cli.py monitorear-drift
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from salud.config import RUTA_CONFIG_DEFAULT, cargar_config
from salud.data.loader import cargar_egresos, cargar_variables_sensibles_auditoria
from salud.features.build_features import columnas_features, construir_matriz_features
from salud.models.train import entrenar as entrenar_modelo, entrenar_modelo_base
from salud.monitoring.drift import evaluar_drift, guardar_reporte_html, particionar_referencia_actual
from salud.validation.checks import (
    auditar_equidad_extendida,
    auditar_por_banda_edad_y_genero,
    verificar_sin_leakage,
)

app = typer.Typer(help=__doc__)


@app.command()
def cargar(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> None:
    """Lee `curated_salud.egresos_features` y muestra un resumen."""
    config = cargar_config(config_path)
    df = cargar_egresos(config)
    typer.echo(f"{len(df)} egresos leídos de curated_salud.egresos_features")
    typer.echo(f"Tasa de readmisión a 30 días: {df['readmision_30_dias'].mean():.2%}")


@app.command()
def entrenar(
    estrategia: str = typer.Option("c", help="a (logística) o c (gradient boosting)"),
    tracking_uri: Optional[str] = typer.Option(None),
    registrar: bool = typer.Option(False),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Entrena una estrategia y la loguea en MLflow."""
    config = cargar_config(config_path)
    resumen = entrenar_modelo(config, estrategia=estrategia, tracking_uri=tracking_uri, registrar=registrar)
    typer.echo(resumen)
    return resumen


@app.command()
def validar(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> dict:
    """Corre los tres chequeos de `validation.checks`, incluida la auditoría de
    equidad extendida (requiere DATA_STEWARD_SALUD_PASSWORD -- ver README)."""
    config = cargar_config(config_path)
    verificar_sin_leakage(columnas_features(config), config)

    from sklearn.model_selection import train_test_split

    df = cargar_egresos(config)
    X, y = construir_matriz_features(df, config)
    X_train, X_test, y_train, y_test, df_train, df_test = train_test_split(
        X, y, df, test_size=0.25, random_state=42, stratify=y
    )
    modelo = entrenar_modelo_base("a", X_train, y_train, config)
    df_test = df_test.copy()
    df_test["prediccion"] = modelo.predict(X_test)
    df_test["score_predicho"] = modelo.predict_proba(X_test)[:, 1]

    resultado_auditoria = auditar_por_banda_edad_y_genero(df_test, "readmision_30_dias", "prediccion", config)
    typer.echo(f"Recall por banda de edad: {dict(resultado_auditoria['recall_por_banda_edad'])}")
    typer.echo(f"Recall por género: {dict(resultado_auditoria['recall_por_genero'])}")
    typer.echo(
        f"Brechas -- edad: {resultado_auditoria['brecha_edad']:.4f}, "
        f"género: {resultado_auditoria['brecha_genero']:.4f} "
        f"(máxima aceptable: {resultado_auditoria['brecha_maxima_aceptable']})"
    )

    variables_sensibles = cargar_variables_sensibles_auditoria(config)
    resultado_equidad = auditar_equidad_extendida(
        df_test, variables_sensibles, "readmision_30_dias", "score_predicho"
    )
    typer.echo(f"Tasa real por nivel socioeconómico: {dict(resultado_equidad['tasa_real_por_nivel_socioeconomico'])}")
    typer.echo(f"Score promedio por nivel socioeconómico: {dict(resultado_equidad['score_promedio_por_nivel_socioeconomico'])}")
    if resultado_equidad["disparidad_persiste"]:
        typer.echo("ALERTA: la disparidad socioeconómica persiste en el score aunque la variable nunca fue feature.")

    resultado = {
        "brechas_edad_genero_aceptables": resultado_auditoria["brechas_aceptables"],
        "disparidad_socioeconomica_persiste": resultado_equidad["disparidad_persiste"],
    }
    typer.echo(f"Validación completa: {resultado}")
    return resultado


@app.command("monitorear-drift")
def monitorear_drift(
    guardar_html: Optional[Path] = typer.Option(None),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Corre Evidently sobre una partición 50/50 (ver docstring de `monitoring.drift`)."""
    config = cargar_config(config_path)
    df = cargar_egresos(config)
    df_referencia, df_actual = particionar_referencia_actual(df)

    resultado = evaluar_drift(df_referencia, df_actual, config)
    if guardar_html:
        ruta = guardar_reporte_html(resultado["reporte"], guardar_html)
        typer.echo(f"Reporte guardado en {ruta}")

    resumen = {
        "share_of_drifted_columns": resultado["share_of_drifted_columns"],
        "dataset_drift_detectado": resultado["dataset_drift_detectado"],
        "alerta_disparada": resultado["alerta_disparada"],
    }
    typer.echo(resumen)
    return resumen


if __name__ == "__main__":
    app()
