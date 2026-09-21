# Exhibit 3 — Variables clínicas asociadas a la readmisión (insumo del Sprint 1)

Fuente: `readmision_hospitalaria.csv`, correlación de Pearson entre
cada variable numérica/binaria y `readmision_30_dias`.

| Variable | Correlación | Dirección |
|---|---:|---|
| `num_visitas_urgencias_12m` | +0.121 | Más visitas a urgencias en el último año → más riesgo |
| `num_hospitalizaciones_previas_12m` | +0.118 | Más hospitalizaciones previas → más riesgo |
| `tiene_seguimiento_ambulatorio_programado` | **−0.117** | Tener seguimiento programado → **protege** contra readmisión |
| `diabetes` | +0.102 | Comorbilidad de riesgo |
| `num_diagnosticos` | +0.096 | Mayor complejidad clínica → más riesgo |
| `edad` | +0.084 | Efecto moderado (ver Exhibit 1 para el detalle por banda) |
| `tiene_cuidador_identificado` | −0.079 | Tener cuidador identificado → protege |
| `num_medicamentos` | +0.078 | Polifarmacia asociada a más riesgo |
| `enfermedad_cardiaca` | +0.073 | Comorbilidad de riesgo |
| `hipertension` | +0.046 | Efecto menor |
| `enfermedad_renal_cronica` | +0.041 | Efecto menor en este dataset |
| `dias_hospitalizacion` | +0.029 | Efecto casi nulo |

## Lectura para el caso

- `tiene_seguimiento_ambulatorio_programado` es, en magnitud, tan
  importante como las comorbilidades clínicas clásicas — y es
  precisamente la variable que el Exhibit 2 muestra que se asigna de
  forma desigual según nivel socioeconómico y tipo de seguro, no según
  necesidad clínica.
- `edad` tiene un efecto moderado en esta correlación simple, pero el
  Exhibit 1 muestra que su relación real no es lineal (el salto más
  fuerte ocurre después de los 75 años) — un motivo más para preferir
  un modelo que capture esa no linealidad en vez de tratar la edad como
  un simple número.
- Estas variables —utilización previa de servicios, comorbilidades,
  seguimiento programado— son el conjunto que un modelo de la
  Estrategia A o C debería usar como top-3 a top-5 factores explicables
  por predicción, en vez de exponer directamente variables sensibles
  como `nivel_socioeconomico`.
